import { useEffect, useState } from 'react'
import { api } from '../api'

export default function TransactionForm({ onAdded }: { onAdded: () => void }) {
  const [date, setDate] = useState<string>('')
  const [amount, setAmount] = useState<string>('')
  const [description, setDescription] = useState<string>('')
  const [categoryId, setCategoryId] = useState<number | undefined>(undefined)
  const [categories, setCategories] = useState<any[]>([])

  useEffect(() => { api.get('/categories').then(r => setCategories(r.data)) }, [])

  async function submit(e: React.FormEvent) {
    e.preventDefault()
    await api.post('/transactions', { date, amount: Number(amount), description, category_id: categoryId || null })
    setDate(''); setAmount(''); setDescription(''); setCategoryId(undefined)
    onAdded()
  }

  return (
    <form onSubmit={submit} className="card space-y-2">
      <div className="font-medium">Add transaction</div>
      <label className="label">Date</label>
      <input className="input" type="date" value={date} onChange={e=>setDate(e.target.value)} required />
      <label className="label">Amount</label>
      <input className="input" type="number" step="0.01" value={amount} onChange={e=>setAmount(e.target.value)} required />
      <label className="label">Description</label>
      <input className="input" value={description} onChange={e=>setDescription(e.target.value)} />
      <label className="label">Category</label>
      <select className="input" value={categoryId ?? ''} onChange={e=>setCategoryId(e.target.value? Number(e.target.value): undefined)}>
        <option value="">Uncategorized</option>
        {categories.map(c=> <option key={c.id} value={c.id}>{c.name}</option>)}
      </select>
      <button className="btn" type="submit">Save</button>
    </form>
  )
}
