import { ChangeEvent, useState } from "react";
import { apiPost } from "../../lib/api";

export default function SubmitAnswerPage() {
  const [answer, setAnswer] = useState("");
  const [feedback, setFeedback] = useState("");

  async function evaluate() {
    const res = await apiPost<{ feedback: string; score: number }>("/api/v1/evaluations/typed", {
      questionId: 1,
      questionType: "descriptive",
      classLevel: 8,
      subjectId: 1,
      medium: "bangla",
      answer,
    });
    setFeedback(`Score: ${res.score}. ${res.feedback}`);
  }

  return (
    <main className="mx-auto max-w-4xl p-6">
      <h1 className="text-2xl font-bold">Typed Answer Evaluation</h1>
      <textarea className="mt-3 w-full rounded-xl border p-3" rows={7} value={answer} onChange={(e: ChangeEvent<HTMLTextAreaElement>) => setAnswer(e.target.value)} />
      <button className="mt-3 rounded-lg bg-accent px-4 py-2 text-white" onClick={evaluate}>Evaluate</button>
      {feedback && <p className="mt-4">{feedback}</p>}
    </main>
  );
}
