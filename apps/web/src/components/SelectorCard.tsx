type SelectorCardProps = {
  title: string;
  description: string;
};

export default function SelectorCard({ title, description }: SelectorCardProps) {
  return (
    <div className="rounded-xl border border-slate-300 bg-white/80 p-4 shadow-sm">
      <h3 className="text-lg font-semibold">{title}</h3>
      <p className="mt-2 text-sm text-slate-600">{description}</p>
    </div>
  );
}
