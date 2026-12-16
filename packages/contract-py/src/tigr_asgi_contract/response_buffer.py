from typing import TypedDict

HTTP_RESPONSE_BUFFER = "tigr.http.response.buffer"
HTTPResponseBuffer = TypedDict(
    "HTTPResponseBuffer", {"tigr.http.response.buffer": bool}, total=False
)

HTTP_BODY_VIEW = "tigr.http.body.view"
WEBSOCKET_SEGMENTS = "tigr.websocket.segments"
ImmutableBody = bytes | memoryview
BinarySegments = tuple[bytes, ImmutableBody]
