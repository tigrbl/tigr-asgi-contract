# HTTP response buffering

Servers advertise support by including "tigr.http.response.buffer" in scope["extensions"] with an empty mapping. Applications requiring this behavior check membership before starting the response. If absent, choose a fallback or fail before sending headers.

The optional Boolean field "tigr.http.response.buffer" on the final http.response.start requests collection of the complete response before delivery when true. False and omission retain default delivery. Other values are invalid. This applies to HTTP/1.1, HTTP/2 and HTTP/3. No additional messages or chunk flags are required.

Servers enforce configured limits and may spool to disk. Whole-response processing can compute representation metadata when applicable. No particular ETag, compression algorithm or storage strategy is required. Applications should use finite responses and handle cancellation and resource limits.
