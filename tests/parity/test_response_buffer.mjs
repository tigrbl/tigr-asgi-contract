import assert from "node:assert/strict";
import {test} from "node:test";
import {HTTP_RESPONSE_BUFFER, validResponseBuffer} from "../../packages/contract-npm/src/response_buffer.ts";

test("optional response buffer is strictly boolean", () => {
  assert.equal(HTTP_RESPONSE_BUFFER, "tigr.http.response.buffer");
  assert.ok(validResponseBuffer({}));
  for (const value of [true, false, null, 0, 1, "true", [], {}]) {
    assert.equal(validResponseBuffer({[HTTP_RESPONSE_BUFFER]: value}), typeof value === "boolean");
  }
});
