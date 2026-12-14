from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from tigr_asgi_contract import validate_transport_identity


ROOT = Path(__file__).resolve().parents[2]
CASES = json.loads((ROOT / "tests/parity/transport_identity_cases.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["name"])
def test_transport_identity_shared_contract(case):
    args = (case["scope"], case["identity"], case.get("legacy"), case.get("event"))
    if error := case.get("error"):
        with pytest.raises(ValueError, match=f"^{error}$"):
            validate_transport_identity(*args)
    else:
        assert validate_transport_identity(*args).model_dump(exclude_none=True) == case["identity"]


def test_scope_schema_accepts_legacy_and_validates_advertised_identity():
    schemas = ROOT / "contract/schemas"
    registry = Registry().with_resources(
        (path.name, Resource.from_contents(json.loads(path.read_text(encoding="utf-8"))))
        for path in schemas.glob("*.schema.json")
    )
    validator = Draft202012Validator(json.loads((schemas / "scope.schema.json").read_text(encoding="utf-8")), registry=registry)
    scope = {
        "type": "http",
        "asgi": {},
        "scheme": "https",
        "path": "/",
        "headers": [],
        "ext": {
            "transport": {"binding": "rest", "network": "tcp", "secure": True},
            "family_capabilities": {},
        },
    }
    assert validator.is_valid(scope)
    scope["ext"]["transport_identity"] = CASES[0]["identity"].copy()
    assert validator.is_valid(scope)
    del scope["ext"]["transport_identity"]["request_id"]
    assert not validator.is_valid(scope)


def test_connection_binding_is_local_and_v1_compatible():
    from dataclasses import FrozenInstanceError
    from tigr_asgi_contract import BoundConnection

    connection = BoundConnection("c")
    first = connection.request("a", 0)
    second = connection.request("b")
    assert first.connection is second.connection is connection
    assert json.loads(json.dumps(first)) == {
        "version": 1, "connection_id": "c", "request_id": "a", "http_stream_id": "0"
    }
    assert validate_transport_identity("http", first).http_stream_id == "0"
    first.clear()
    assert second == {"version": 1, "connection_id": "c", "request_id": "b"}
    with pytest.raises(FrozenInstanceError):
        connection.connection_id = "other"
    for value in (True, -1, "0"):
        with pytest.raises(ValueError):
            connection.request("b", value)
    with pytest.raises(ValueError):
        connection.request(" ")
    with pytest.raises(ValueError):
        BoundConnection("")
