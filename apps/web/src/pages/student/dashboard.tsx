import SelectorCard from "../../components/SelectorCard";

export default function DashboardPage() {
  return (
    <main className="mx-auto max-w-5xl p-6">
      <h1 className="text-2xl font-bold">Student Dashboard</h1>
      <p className="mt-2 text-slate-600">Select class, subject, and medium to scope all AI responses.</p>
      <div className="mt-6 grid gap-4 md:grid-cols-3">
        <SelectorCard title="Class" description="Class 6-10" />
        <SelectorCard title="Subject" description="Math, Science, Bangla, English, etc." />
        <SelectorCard title="Medium" description="Bangla or English" />
      </div>
    </main>
  );
}
