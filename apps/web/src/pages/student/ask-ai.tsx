import { ChangeEvent, useState } from "react";
import { apiPost } from "../../lib/api";

type AskResponse = {
  answer: string;
  references: Array<{ source: string; page?: number }>;
  confidence: number;
};

export default function AskAIPage() {
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState<AskResponse | null>(null);

  async function onAsk() {
    const data = await apiPost<AskResponse>("/api/v1/rag/ask", {
      classLevel: 8,
      subjectId: 1,
      medium: "bangla",
      chapterId: 1,
      question,
    });
    setResult(data);
  }

  return (
    <main className="mx-auto max-w-3xl p-6">
      <h1 className="text-2xl font-bold">Ask AI</h1>
      <textarea
        className="mt-4 w-full rounded-xl border p-3"
        rows={5}
        value={question}
        onChange={(e: ChangeEvent<HTMLTextAreaElement>) => setQuestion(e.target.value)}
        placeholder="Ask your chapter question..."
      />
      <button className="mt-3 rounded-lg bg-accent px-4 py-2 text-white" onClick={onAsk}>Ask</button>
      {result && (
        <section className="mt-6 rounded-xl border bg-white p-4">
          <p>{result.answer}</p>
          <p className="mt-2 text-sm text-slate-600">Confidence: {result.confidence}</p>
        </section>
      )}
    </main>
  );
}
