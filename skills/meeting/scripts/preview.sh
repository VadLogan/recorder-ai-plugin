#!/bin/sh
# Write the meeting preview page: sh preview.sh <out.html> < data.json
# Copies references/preview.html up to its data block (the last thing in it), then the
# JSON from stdin with every "<" written as \u003c, so meeting text can't close the
# script block. Never overwrites a file.
set -eu
[ $# -eq 1 ] || { echo "usage: sh preview.sh <out.html> < data.json" >&2; exit 2; }
tpl="$(dirname "$0")/../references/preview.html"
if [ -e "$1" ]; then echo "$1 exists: not overwriting it" >&2; exit 1; fi
{ sed '/id="data">/q' "$tpl"; sed 's/</\\u003c/g'; printf '\n</script>\n</body>\n</html>\n'; } > "$1"
echo "$1"
