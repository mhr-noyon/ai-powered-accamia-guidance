import { useState } from "react";
import { apiPost } from "../../lib/api";

export default function TestGeneratorPage() {
  const [status, setStatus] = useState("");

  async function generate() {
    const res = await apiPost<{ testId: string; status: string }>("/api/v1/tests/generate", {
      classLevel: 8,
      subjectId: 1,
      chapterId: 1,
      medium: "bangla",
      difficulty: "medium",
      questionCount: 10,
      questionTypes: ["mcq", "short", "descriptive"],
    });
    setStatus(`Generated test ${res.testId} (${res.status})`);
  }

  return (
    <main className="mx-auto max-w-4xl p-6">
      <h1 className="text-2xl font-bold">Auto Test Generation</h1>
      <button className="mt-4 rounded-lg bg-accent px-4 py-2 text-white" onClick={generate}>Generate Test</button>
      {status && <p className="mt-3">{status}</p>}
    </main>
  );
}
