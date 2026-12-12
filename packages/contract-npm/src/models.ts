import type { FamilyCapabilities } from "./capabilities";
import type { TransportIdentityV1 } from "./transport_identity";

export interface TlsMetadata {
  version?: string | null;
  cipher?: string | null;
  verified: boolean;
  peer_identity?: string | null;
  peer_cert?: Record<string, unknown> | null;
}

export interface TransportMetadata {
  binding: string;
  network: string;
  secure: boolean;
  alpn?: string | null;
  tls?: TlsMetadata | null;
  framing?: string | null;
}

export interface WebSocketScopeExt {
  subprotocol?: string | null;
}

export interface SseScopeExt {
  retry_ms?: number | null;
  last_event_id?: string | null;
}

export interface WebTransportScopeExt {
  session_id?: string | null;
  supports_datagrams?: boolean;
  supports_bidi_streams?: boolean;
  supports_uni_streams?: boolean;
  max_datagram_size?: number | null;
  offered_protocols?: string[];
  selected_protocol?: string | null;
  supports_server_uni_open?: boolean;
}

export interface ScopeExt {
  transport: TransportMetadata;
  family_capabilities: FamilyCapabilities;
  websocket?: WebSocketScopeExt | null;
  sse?: SseScopeExt | null;
  webtransport?: WebTransportScopeExt | null;
  transport_identity?: TransportIdentityV1 | null;
}

export interface DerivedEvent {
  family: string;
  subevent: string;
  repeated?: boolean;
}

export interface EventClassification {
  event: string;
  channel: string;
  scope_type: string;
  binding: string;
  family: string;
  exchange: string;
  direction: string;
  allowed_framings: string[];
  required_scope_fields: string[];
  required_payload_fields: string[];
  capability_gates: string[];
  stream_direction?: string | null;
}
