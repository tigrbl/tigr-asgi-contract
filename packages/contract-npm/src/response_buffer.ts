export const HTTP_RESPONSE_BUFFER = "tigr.http.response.buffer" as const;
export interface HTTPResponseBuffer {
  [HTTP_RESPONSE_BUFFER]?: boolean;
}
export function validResponseBuffer(value: Record<string, unknown>): boolean {
  return !(HTTP_RESPONSE_BUFFER in value) || typeof value[HTTP_RESPONSE_BUFFER] === "boolean";
}

export const HTTP_BODY_VIEW = "tigr.http.body.view" as const;
export const WEBSOCKET_SEGMENTS = "tigr.websocket.segments" as const;
export type BinarySegments = readonly [Readonly<Uint8Array>, Readonly<Uint8Array>];
