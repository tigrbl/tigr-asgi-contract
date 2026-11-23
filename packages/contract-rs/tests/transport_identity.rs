use serde_json::Value;
use tigr_asgi_contract_rs::transport_identity::validate_transport_identity;

#[test]
fn shared_identity_contract() {
    let cases: Vec<Value> =
        serde_json::from_str(include_str!("../../../tests/parity/transport_identity_cases.json"))
            .expect("valid corpus");
    for case in cases {
        let result = validate_transport_identity(
            case["scope"].as_str().expect("scope"),
            &case["identity"],
            case["legacy"].as_str(),
            case["event"].as_object(),
        );
        if let Some(error) = case["error"].as_str() {
            assert_eq!(result, Err(error), "case {}", case["name"]);
        } else {
            let actual = serde_json::to_value(result.expect("valid identity")).expect("serialize");
            assert_eq!(actual, case["identity"], "case {}", case["name"]);
        }
    }
}
