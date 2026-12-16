use serde::{Deserialize, Deserializer, Serialize};

pub const HTTP_RESPONSE_BUFFER: &str = "tigr.http.response.buffer";

#[derive(Debug, Default, Serialize, Deserialize)]
pub struct HttpResponseBuffer {
    #[serde(rename = "tigr.http.response.buffer", default, deserialize_with = "strict_bool", skip_serializing_if = "Option::is_none")]
    pub buffer: Option<bool>,
}

fn strict_bool<'de, D: Deserializer<'de>>(d: D) -> Result<Option<bool>, D::Error> {
    bool::deserialize(d).map(Some)
}

#[test]
fn response_buffer_is_optional_and_strict() {
    for value in [serde_json::json!({}), serde_json::json!({"tigr.http.response.buffer":true}), serde_json::json!({"tigr.http.response.buffer":false})] {
        let policy: HttpResponseBuffer = serde_json::from_value(value.clone()).unwrap();
        assert_eq!(serde_json::to_value(policy).unwrap(), value);
    }
    for invalid in [serde_json::json!(null), serde_json::json!(1), serde_json::json!("true")] {
        assert!(serde_json::from_value::<HttpResponseBuffer>(serde_json::json!({"tigr.http.response.buffer": invalid})).is_err());
    }
}

pub const HTTP_BODY_VIEW: &str = "tigr.http.body.view";
pub const WEBSOCKET_SEGMENTS: &str = "tigr.websocket.segments";
pub type BinarySegments<'a> = (&'a [u8], &'a [u8]);
