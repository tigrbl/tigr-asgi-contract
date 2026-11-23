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
