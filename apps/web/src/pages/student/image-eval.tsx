import { FormEvent, useState } from "react";

export default function ImageEvalPage() {
  const [message, setMessage] = useState("");

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = new FormData(e.currentTarget);
    const res = await fetch("http://localhost:4000/api/v1/evaluations/image", {
      method: "POST",
      body: form,
    });
    const data = await res.json();
    setMessage(`Score: ${data.score}, confidence: ${data.confidence}`);
  }

  return (
    <main className="mx-auto max-w-4xl p-6">
      <h1 className="text-2xl font-bold">Handwritten Image Evaluation</h1>
      <form className="mt-4 space-y-3" onSubmit={onSubmit}>
        <input type="file" name="image" accept="image/*" required />
        <button className="rounded-lg bg-accent px-4 py-2 text-white" type="submit">Upload & Evaluate</button>
      </form>
      {message && <p className="mt-3">{message}</p>}
    </main>
  );
}
