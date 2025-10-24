import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, PieChart, Pie, Cell } from 'recharts'

export default function Charts({ summary }: { summary: any | null }) {
  const trend = summary?.trend ?? []
  const byCategory = summary?.by_category ?? []
  return (
    <div className="grid md:grid-cols-2 gap-4">
      <div className="h-64 card">
        <div className="font-medium mb-2">Trend</div>
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={trend}>
            <XAxis dataKey="period" />
            <YAxis />
            <Tooltip />
            <Bar dataKey="income" />
            <Bar dataKey="expense" />
          </BarChart>
        </ResponsiveContainer>
      </div>
      <div className="h-64 card">
        <div className="font-medium mb-2">By category</div>
        <ResponsiveContainer width="100%" height="100%">
          <PieChart>
            <Pie data={byCategory} dataKey="total" nameKey="category" outerRadius={80} label />
          </PieChart>
        </ResponsiveContainer>
      </div>
    </div>
  )
}
