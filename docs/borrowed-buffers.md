# Borrowed response buffers

Advertise each optional feature independently with an empty mapping in scope extensions. Middleware must forward a capability only if it supports the representation. Without the relevant key use ordinary ASGI bytes. Wire framing stays unchanged.

* With tigr.http.body.view the body of http.response.body may be a contiguous immutable byte view.
* With tigr.websocket.segments the bytes of binary websocket.send may be a two-element tuple of a bytes prefix and a bytes payload or immutable byte view. They form one message. Limits, compression, trace lengths and ordering apply to the combined message.

Python views must be one-dimensional C-contiguous read-only memoryviews with format B backed by immutable bytes. A read-only alias of mutable storage does not qualify. Keep every segment valid until send returns, fails or is cancelled. The sender may then release its views. Receivers retaining data must first acquire an independent view of immutable storage or copy the bytes. Retained storage counts against buffer budgets including pinned parent allocations. Other language bindings must provide equivalent immutability and lifetime guarantees.

Reject malformed segments. Receivers may coalesce segments for compression or contiguous transports. Normal completion, cancellation and backpressure rules apply.
