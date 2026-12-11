import { expect, test } from "bun:test";
import { validateSignup } from "../src/validate";

test("rejects a bad email", () => {
  expect(validateSignup("nope", "longenough1").email).toBe("Enter a valid email address");
});

test("accepts valid input", () => {
  expect(validateSignup("a@b.co", "longenough1")).toEqual({});
});
