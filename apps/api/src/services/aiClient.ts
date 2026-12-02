import { config } from "../config";

export async function callAI<T>(path: string, payload: unknown): Promise<T> {
  const res = await fetch(`${config.aiServiceUrl}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`AI service error ${res.status}: ${text}`);
  }

  return (await res.json()) as T;
}
