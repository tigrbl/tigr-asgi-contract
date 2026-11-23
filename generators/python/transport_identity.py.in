"""Server transport identity v1 validation and legacy WT ownership checks."""
from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, ValidationError, field_validator


class TransportIdentityV1(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)

    version: Literal[1]
    connection_id: str
    request_id: str | None = None
    transport_session_id: str | None = None
    http_stream_id: str | None = None

    @field_validator("connection_id", "request_id", "transport_session_id")
    @classmethod
    def _opaque_id(cls, value: str | None) -> str | None:
        if value is None or not value.strip():
            raise ValueError("expected a nonempty opaque ID")
        return value

    @field_validator("http_stream_id")
    @classmethod
    def _stream_id(cls, value: str | None) -> str:
        if value is None or re.fullmatch(r"0|[1-9][0-9]*", value) is None:
            raise ValueError("expected a canonical decimal string")
        return value


def validate_transport_identity(
    scope_type: str,
    identity: Mapping[str, Any],
    legacy_session_id: str | None = None,
    event: Mapping[str, Any] | None = None,
) -> TransportIdentityV1:
    """Validate an advertised transport identity and its optional WT event."""
    if not isinstance(identity, Mapping):
        raise ValueError("identity_payload")
    if type(identity.get("version")) not in {int, float} or identity["version"] != 1:
        raise ValueError("identity_version")
    try:
        value = TransportIdentityV1.model_validate(identity)
    except ValidationError as exc:
        raise ValueError("identity_payload") from exc

    if scope_type == "http":
        if value.request_id is None or value.transport_session_id is not None:
            raise ValueError("identity_scope")
    elif scope_type in {"websocket", "webtransport"}:
        if value.transport_session_id is None:
            raise ValueError("identity_scope")
    else:
        raise ValueError("identity_scope")

    if scope_type == "webtransport":
        if legacy_session_id is not None and legacy_session_id != value.transport_session_id:
            raise ValueError("identity_owner")
        if event is not None:
            if "session_id" in event and event["session_id"] != value.transport_session_id:
                raise ValueError("identity_owner")
            if str(event.get("type", "")).startswith("webtransport.datagram.") and {
                "stream_id", "stream_direction"
            } & event.keys():
                raise ValueError("identity_lane")
    return value
