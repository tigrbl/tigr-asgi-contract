from typing import TypedDict

HTTP_RESPONSE_BUFFER = "tigr.http.response.buffer"
HTTPResponseBuffer = TypedDict(
    "HTTPResponseBuffer", {"tigr.http.response.buffer": bool}, total=False
)
