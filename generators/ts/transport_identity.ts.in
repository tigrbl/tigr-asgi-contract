/** Server transport identity v1 validation and legacy WT ownership checks. */
export interface TransportIdentityV1 {
  version: 1;
  connection_id: string;
  request_id?: string;
  transport_session_id?: string;
  http_stream_id?: string;
}

const idFields = ["connection_id", "request_id", "transport_session_id"] as const;
const fields = new Set<string>(["version", ...idFields, "http_stream_id"]);

export function validateTransportIdentity(
  scopeType: string,
  identity: unknown,
  legacySessionId?: string | null,
  event?: Record<string, unknown> | null,
): TransportIdentityV1 {
  if (typeof identity !== "object" || identity === null || Array.isArray(identity)) {
    throw new Error("identity_payload");
  }
  const value = identity as Record<string, unknown>;
  if (value.version !== 1) throw new Error("identity_version");
  if (Object.keys(value).some((key) => !fields.has(key))) throw new Error("identity_payload");
  for (const field of idFields) {
    if (field !== "connection_id" && !Object.hasOwn(value, field)) continue;
    const id = value[field];
    if (typeof id !== "string" || !id.trim()) throw new Error("identity_payload");
  }
  if (Object.hasOwn(value, "http_stream_id")) {
    const streamId = value.http_stream_id;
    if (typeof streamId !== "string" || !/^(0|[1-9][0-9]*)(?![\s\S])/.test(streamId)) {
      throw new Error("identity_payload");
    }
  }
  switch (scopeType) {
    case "http":
      if (!value.request_id || value.transport_session_id) throw new Error("identity_scope");
      break;
    case "websocket":
    case "webtransport":
      if (!value.transport_session_id) throw new Error("identity_scope");
      break;
    default:
      throw new Error("identity_scope");
  }
  if (scopeType === "webtransport") {
    if (legacySessionId != null && legacySessionId !== value.transport_session_id) {
      throw new Error("identity_owner");
    }
    if (event) {
      if (Object.hasOwn(event, "session_id") && event.session_id !== value.transport_session_id) {
        throw new Error("identity_owner");
      }
      if (typeof event.type === "string" && event.type.startsWith("webtransport.datagram.") &&
          (Object.hasOwn(event, "stream_id") || Object.hasOwn(event, "stream_direction"))) {
        throw new Error("identity_lane");
      }
    }
  }
  return value as unknown as TransportIdentityV1;
}
