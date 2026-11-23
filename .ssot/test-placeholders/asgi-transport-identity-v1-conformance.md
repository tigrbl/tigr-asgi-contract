# ASGI transport identity v1 conformance

Planned verification scenario.

Use a shared contract fixture matrix against generated Python, Rust, and TypeScript validators.

1. Round-trip the HTTP, WebSocket, H3 WebTransport, and H2 WebTransport scope projections. Verify field presence, the extension version, and matching normalized identities.
2. Round-trip an HTTP stream ID above JavaScript's safe integer range and compare the exact canonical decimal string in all languages.
3. Exercise matching legacy WT session fields, conflicting session identity, streams or datagrams attributed to another session, and datagrams with stream fields.
4. Verify that base ASGI without the extension remains valid and that advertised malformed or unsupported extension versions produce consistent validation results.
5. Check that the opening HTTP CONNECT stream and the WT child stream remain distinct on H2 and H3.

## Executable suite targets

- Add `tests/contract/test_transport_identity_extension_v1.py`.
- Extend `tests/parity/test_cross_language_roundtrip.py`.
- Extend `tests/contract/test_event_frame_payload_schemas.py`.

## Acceptance cases

- Add valid scopes for HTTP/1.1, H2, H3, WS, H3 WT, H2 WT fallback, and base ASGI without the extension. Exercise missing required fields, malformed and unsupported extension versions, and disagreement between scope and legacy WT event identity.
- Include a canonical stream ID of `9007199254740993`. Run the same inputs against compiled or loaded validators in all three runtimes. Compare acceptance, errors by category, and exact normalized outputs.
- Extend event fixtures with a mismatched transport-session owner, a datagram containing a stream field, and a CONNECT carrier stream that is distinct from a WT child stream. Preserve each carrier's native or capsule-backed rules.
- Exercise generated runtime behavior in each language. Source export and generated-file presence checks remain separate coverage.

## Evidence required

Link the executable cases when they land. Keep this test planned until an actual run exercises the listed assertions and produces fresh evidence for the linked claim.
