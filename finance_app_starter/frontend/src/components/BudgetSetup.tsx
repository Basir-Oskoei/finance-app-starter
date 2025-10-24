import { useEffect, useState } from 'react'
import { api } from '../api'

export default function BudgetSetup() {
  const [categories, setCategories] = useState<any[]>([])
  const [budgets, setBudgets] = useState<any[]>([])
  const [categoryId, setCategoryId] = useState<number | ''>('')
  const [month, setMonth] = useState<number>(new Date().getMonth()+1)
  const [year, setYear] = useState<number>(new Date().getFullYear())
  const [amount, setAmount] = useState<string>('')

  useEffect(() => { api.get('/categories').then(r=> setCategories(r.data)); api.get('/budgets').then(r=> setBudgets(r.data)) }, [])

  async function save(e: React.FormEvent) {
    e.preventDefault()
    await api.post('/budgets', { category_id: categoryId || null, month, year, amount: Number(amount) })
    const r = await api.get('/budgets'); setBudgets(r.data)
    setAmount('')
  }

  return (
    <div className="card space-y-2">
      <div className="font-medium">Budgets</div>
      <form onSubmit={save} className="space-y-2">
        <select className="input" value={categoryId} onChange={e=>setCategoryId(e.target.value? Number(e.target.value): '')}>
          <option value="">Overall</option>
          {categories.filter(c=>c.type==='expense').map(c=> <option key={c.id} value={c.id}>{c.name}</option>)}
        </select>
        <div className="grid grid-cols-2 gap-2">
          <input className="input" type="number" min="1" max="12" value={month} onChange={e=>setMonth(Number(e.target.value))} />
          <input className="input" type="number" value={year} onChange={e=>setYear(Number(e.target.value))} />
        </div>
        <input className="input" type="number" step="0.01" placeholder="Amount" value={amount} onChange={e=>setAmount(e.target.value)} required />
        <button className="btn" type="submit">Save budget</button>
      </form>
      <ul className="text-sm">
        {budgets.map((b: any) => (
          <li key={b.id}>
            {b.category_id ? `Category ${b.category_id}` : 'Overall'} · {b.month}/{b.year} · £{b.amount.toFixed(2)}
          </li>
        ))}
      </ul>
    </div>
  )
}
