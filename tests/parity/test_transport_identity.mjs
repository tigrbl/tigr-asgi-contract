import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { validateTransportIdentity } from "../../packages/contract-npm/src/transport_identity.ts";

const cases = JSON.parse(readFileSync(new URL("./transport_identity_cases.json", import.meta.url), "utf8"));
for (const entry of cases) {
  test(entry.name, () => {
    const run = () => validateTransportIdentity(entry.scope, entry.identity, entry.legacy, entry.event);
    if (entry.error) assert.throws(run, { message: entry.error });
    else assert.deepEqual(run(), entry.identity);
  });
}
