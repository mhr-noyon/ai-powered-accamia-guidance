import Link from "next/link";

const links = [
  { href: "/student/dashboard", label: "Student Dashboard" },
  { href: "/student/ask-ai", label: "Ask AI" },
  { href: "/student/study", label: "Chapter Study" },
  { href: "/student/test-generator", label: "Generate Test" },
  { href: "/student/submit-answer", label: "Submit Answer" },
  { href: "/student/image-eval", label: "Image Evaluation" },
  { href: "/student/voice-eval", label: "Voice Evaluation" },
  { href: "/student/results", label: "Results" },
  { href: "/student/history", label: "History" },
  { href: "/student/improvement", label: "Weak Topics" },
  { href: "/admin/upload", label: "Admin Upload" },
  { href: "/admin/ingestion-status", label: "Ingestion Status" },
  { href: "/admin/metadata", label: "Metadata Manager" },
];

export default function HomePage() {
  return (
    <main className="mx-auto max-w-6xl p-6">
      <h1 className="text-3xl font-bold text-ink">Bangladesh AI Education Platform</h1>
      <p className="mt-2 text-slate-700">
        Open MVP mode (no signup/login). Use selection context + rate-limited APIs.
      </p>
      <div className="mt-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
        {links.map((item) => (
          <Link key={item.href} href={item.href} className="rounded-xl border border-slate-300 bg-white p-4 hover:border-accent">
            {item.label}
          </Link>
        ))}
      </div>
    </main>
  );
}
