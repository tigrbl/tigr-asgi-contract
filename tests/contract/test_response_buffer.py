import pytest
from tigr_asgi_contract import HTTP_RESPONSE_BUFFER
from tigr_asgi_contract.schema_registry import (
    validate_event_payload_schema,
    validate_frame_payload_schema,
)


@pytest.mark.parametrize("value", [True, False, None, "false", 0, 1, [], {}])
def test_response_buffer(value):
    event = {"type": "http.response.start", "status": 200}
    frame = {"frame": "http-response-start-frame", "status": 200}
    assert validate_event_payload_schema(event["type"], event)
    assert validate_frame_payload_schema(frame["frame"], frame)
    event[HTTP_RESPONSE_BUFFER] = frame[HTTP_RESPONSE_BUFFER] = value
    assert validate_event_payload_schema(event["type"], event) == (type(value) is bool)
    assert validate_frame_payload_schema(frame["frame"], frame) == (type(value) is bool)
