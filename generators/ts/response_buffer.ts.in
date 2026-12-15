export const HTTP_RESPONSE_BUFFER = "tigr.http.response.buffer" as const;
export interface HTTPResponseBuffer {
  [HTTP_RESPONSE_BUFFER]?: boolean;
}
export function validResponseBuffer(value: Record<string, unknown>): boolean {
  return !(HTTP_RESPONSE_BUFFER in value) || typeof value[HTTP_RESPONSE_BUFFER] === "boolean";
}
