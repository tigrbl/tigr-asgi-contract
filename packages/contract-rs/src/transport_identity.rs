//! Server transport identity v1 validation and legacy WT ownership checks.
use serde::{Deserialize, Serialize};
use serde_json::{Map, Value};

#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct TransportIdentityV1 {
    pub version: u8,
    pub connection_id: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub request_id: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub transport_session_id: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub http_stream_id: Option<String>,
}

pub fn validate_transport_identity(
    scope_type: &str,
    identity: &Value,
    legacy_session_id: Option<&str>,
    event: Option<&Map<String, Value>>,
) -> Result<TransportIdentityV1, &'static str> {
    let fields = identity.as_object().ok_or("identity_payload")?;
    if fields.get("version").and_then(Value::as_f64) != Some(1.0) {
        return Err("identity_version");
    }
    let mut normalized = fields.clone();
    normalized.insert("version".into(), Value::from(1));
    let value: TransportIdentityV1 =
        serde_json::from_value(Value::Object(normalized)).map_err(|_| "identity_payload")?;
    for field in ["connection_id", "request_id", "transport_session_id"] {
        if let Some(id) = fields.get(field) {
            if id.as_str().is_none_or(|text| text.trim().is_empty()) {
                return Err("identity_payload");
            }
        }
    }
    if let Some(id) = fields.get("http_stream_id") {
        let id = id.as_str().ok_or("identity_payload")?;
        if id != "0" && (id.is_empty() || id.starts_with('0') || !id.bytes().all(|c| c.is_ascii_digit())) {
            return Err("identity_payload");
        }
    }
    match scope_type {
        "http" if value.request_id.is_some() && value.transport_session_id.is_none() => (),
        "websocket" | "webtransport" if value.transport_session_id.is_some() => (),
        _ => return Err("identity_scope"),
    }
    if scope_type == "webtransport" {
        if legacy_session_id.is_some() && legacy_session_id != value.transport_session_id.as_deref() {
            return Err("identity_owner");
        }
        if let Some(event) = event {
            if let Some(session) = event.get("session_id") {
                if session.as_str() != value.transport_session_id.as_deref() {
                    return Err("identity_owner");
                }
            }
            if event.get("type").and_then(Value::as_str)
                .is_some_and(|kind| kind.starts_with("webtransport.datagram."))
                && (event.contains_key("stream_id") || event.contains_key("stream_direction"))
            {
                return Err("identity_lane");
            }
        }
    }
    Ok(value)
}
