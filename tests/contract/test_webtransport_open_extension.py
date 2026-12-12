import json
from pathlib import Path

from jsonschema import Draft202012Validator
from tigr_asgi_contract.models import WebTransportScopeExt


def test_open_extension_requires_correlation_and_one_result():
    path = Path(__file__).resolve().parents[2] / "contract/schemas/webtransport-open-v1.schema.json"
    validator = Draft202012Validator(json.loads(path.read_text()))
    request = dict(type="webtransport.stream.open", request_id="r", stream_id="work",
                   stream_direction="server_to_client")
    validator.validate(request)
    opened = dict(request, type="webtransport.stream.opened", session_id="s", physical_stream_id=3)
    validator.validate(opened)
    failed = dict(request, type="webtransport.stream.open_failed", session_id="s", error="already_open")
    validator.validate(failed)
    assert not validator.is_valid(dict(opened, error="already_open"))
    assert not validator.is_valid(dict(failed, physical_stream_id=3))
    assert not validator.is_valid(dict(request, request_id=""))


def test_old_scope_defaults_and_new_offers():
    legacy = WebTransportScopeExt()
    assert legacy.offered_protocols == [] and legacy.selected_protocol is None
    assert not legacy.supports_server_uni_open
    value = WebTransportScopeExt(offered_protocols=["Chat.v1"], selected_protocol="Chat.v1")
    assert value.selected_protocol in value.offered_protocols
