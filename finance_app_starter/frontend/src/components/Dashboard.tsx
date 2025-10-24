import Charts from './Charts'

export default function Dashboard({ summary }: { summary: any | null }) {
  const income = summary?.total_income ?? 0
  const expense = summary?.total_expense ?? 0
  const net = summary?.net ?? 0
  return (
    <div className="card">
      <div className="grid grid-cols-3 gap-4 mb-4">
        <Stat label="Income" value={income} />
        <Stat label="Expense" value={expense} />
        <Stat label="Net" value={net} />
      </div>
      <Charts summary={summary} />
    </div>
  )
}

function Stat({ label, value }: {label: string, value: number}) {
  return (
    <div className="p-3 rounded-xl border border-gray-200">
      <div className="text-sm text-gray-500">{label}</div>
      <div className="text-2xl font-semibold mt-1">£{value.toFixed(2)}</div>
    </div>
  )
}
