import { useEffect, useState } from 'react'
import { api } from '../api'

export default function CategoryManager() {
  const [list, setList] = useState<any[]>([])
  const [name, setName] = useState('')
  const [type, setType] = useState<'income'|'expense'>('expense')

  async function load() { const r = await api.get('/categories'); setList(r.data) }
  useEffect(()=>{ load() }, [])

  async function add(e: React.FormEvent) {
    e.preventDefault()
    await api.post('/categories', { name, type })
    setName(''); setType('expense'); load()
  }

  return (
    <div className="card space-y-2">
      <div className="font-medium">Categories</div>
      <form onSubmit={add} className="space-y-2">
        <input className="input" placeholder="Name" value={name} onChange={e=>setName(e.target.value)} required />
        <select className="input" value={type} onChange={e=>setType(e.target.value as any)}>
          <option value="expense">Expense</option>
          <option value="income">Income</option>
        </select>
        <button className="btn" type="submit">Add</button>
      </form>
      <ul className="text-sm text-gray-700">
        {list.map(c=> <li key={c.id}>{c.name} · {c.type}</li>)}
      </ul>
    </div>
  )
}
