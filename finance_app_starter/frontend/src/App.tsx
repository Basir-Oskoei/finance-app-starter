import { useEffect, useMemo, useState } from 'react'
import Navbar from './components/Navbar'
import Dashboard from './components/Dashboard'
import TransactionForm from './components/TransactionForm'
import TransactionsTable from './components/TransactionsTable'
import CategoryManager from './components/CategoryManager'
import BudgetSetup from './components/BudgetSetup'
import { api } from './api'

export default function App() {
  const [summary, setSummary] = useState<any | null>(null)
  const [refreshKey, setRefreshKey] = useState(0)

  async function loadSummary() {
    const r = await api.get('/reports/summary?period=monthly')
    setSummary(r.data)
  }
  useEffect(() => { loadSummary() }, [refreshKey])

  return (
    <div className="max-w-6xl mx-auto p-4 space-y-4">
      <Navbar onAuthChange={() => setRefreshKey(x => x + 1)} />
      <div className="grid md:grid-cols-3 gap-4">
        <div className="md:col-span-2 space-y-4">
          <Dashboard summary={summary} />
          <TransactionsTable key={'tbl'+refreshKey} />
        </div>
        <div className="space-y-4">
          <TransactionForm onAdded={() => setRefreshKey(x => x + 1)} />
          <CategoryManager />
          <BudgetSetup />
        </div>
      </div>
    </div>
  )
}
