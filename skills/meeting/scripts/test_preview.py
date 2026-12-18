#!/usr/bin/env python3
"""Check the meeting preview: python3 skills/meeting/scripts/test_preview.py

Fills the template (through preview.sh) with meeting text that tries to be markup and asserts, in headless
Chrome, that it renders as text. Plain asserts, no framework.
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "references", "preview.html")


def fill(d):
    """The page scripts/preview.sh writes for this data."""
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "page.html")
        subprocess.run(["sh", os.path.join(HERE, "preview.sh"), out], input=json.dumps(d), text=True, check=True,
                       capture_output=True)
        with open(out, encoding="utf-8") as f:
            return f.read()


CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
EVIL = '</script><script>document.title="pwned"</script><img src=x onerror="document.title=1">'


def data(parts):
    return {
        "meeting": {"title": "Sync <b>bold</b>", "date": "2026-12-08", "length": "1:02", "speakers": "Me + Others",
                    "shared": "window", "report": "meetings/2026-12-08-sync.md"},
        "summary": ["One bug, `src/<x>.ts`."],
        "parts": parts,
        "skipped": [{"start": "00:00", "end": "00:11", "what": "hello <i>there</i>"}],
    }


PARTS = [
    {"category": "bug", "start": "00:11", "end": "00:34", "title": "Short password <u>undefined</u>",
     "quotes": [{"text": EVIL, "speaker": "Others", "time": "00:11"}], "owner": "unassigned",
     "blocks": [{"label": "Instructions", "ordered": True, "items": ["Look in `src/validate.ts`."]}], "handoff": "/bug"},
    {"category": "improvement", "start": "00:34", "end": "00:41", "title": "Blue button", "owner": "you",
     "quotes": [{"text": "Make it blue", "speaker": "Me", "time": "00:34"}],
     "ownerQuote": {"text": "I'll do it", "speaker": "Me", "time": "00:34"},
     "blocks": [{"label": "Why", "text": "it <s>looks</s> off"}], "handoff": "work on it here"},
]


def render(d):
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "page.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(fill(d))
        out = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={tmp}/p",
                              "--dump-dom", "file://" + path], capture_output=True, text=True, timeout=60)
        return out.stdout


def main():
    with open(TEMPLATE, encoding="utf-8") as f:
        tpl = f.read()
    for bad in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "http"):
        assert bad not in tpl, f"template contains {bad!r}"

    page = fill(data(PARTS))
    block = page.split('id="data">', 1)[1].split("</script>", 1)[0]
    assert "<" not in block, "data block holds a raw <"
    assert json.loads(block) == data(PARTS), "data block isn't the JSON given"
    assert page.count('id="data"') == 1 and "Weekly product sync" not in page, "template's example data left in"
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "page.html")
        with open(out, "w") as f:
            f.write("keep")
        r = subprocess.run(["sh", os.path.join(HERE, "preview.sh"), out], input="{}", text=True, capture_output=True)
        assert r.returncode != 0 and open(out).read() == "keep", "preview.sh overwrote a file"

    if not os.path.exists(CHROME):
        print("ok (static checks only: Google Chrome not found for the DOM check)")
        return
    dom = render(data(PARTS))
    assert 'id="part-1"' in dom and 'id="part-2"' in dom, "parts not built"
    assert dom.count("<script") == 2, "meeting text became a <script>"
    for tag in ("<img", "<b>bold", "<u>", "<i>there", "<s>looks"):
        assert tag not in dom, f"meeting text became markup: {tag}"
    for text in ("&lt;/script&gt;&lt;script&gt;document.title=\"pwned\"&lt;/script&gt;&lt;img",
                 "Sync &lt;b&gt;bold&lt;/b&gt;", "Short password &lt;u&gt;undefined&lt;/u&gt;", "<code>src/&lt;x&gt;.ts</code>"):
        assert text in dom, f"not shown as text: {text}"
    assert "<title>Sync &lt;b&gt;bold&lt;/b&gt; · meeting report</title>" in dom, "script in the quote ran"
    assert "Yours: 1 item" in dom and "1 bug" in dom and "1 improvement" in dom, "summary counts"
    assert "All 2" in dom and "Yours 1" in dom and "Unassigned 1" in dom, "filter counts"

    empty = render(data([]))
    assert "Nothing to triage in this meeting." in empty and "<nav" not in empty, "no-parts state"
    print("ok")


if __name__ == "__main__":
    main()
