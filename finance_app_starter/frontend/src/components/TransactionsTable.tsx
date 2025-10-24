import { useEffect, useState } from 'react'
import { api } from '../api'

export default function TransactionsTable() {
  const [rows, setRows] = useState<any[]>([])
  const [total, setTotal] = useState(0)
  const [page, setPage] = useState(1)
  const [pageSize, setPageSize] = useState(10)
  const [search, setSearch] = useState('')
  const [sort, setSort] = useState('date_desc')

  async function load() {
    const r = await api.get('/transactions', { params: { page, page_size: pageSize, search, sort } })
    setRows(r.data.items); setTotal(r.data.total)
  }
  useEffect(() => { load() }, [page, pageSize, sort])

  return (
    <div className="card">
      <div className="flex items-center gap-2 mb-2">
        <input className="input" placeholder="Search description" value={search} onChange={e=>setSearch(e.target.value)} />
        <button className="btn" onClick={()=>{ setPage(1); load() }}>Search</button>
        <select className="input" value={sort} onChange={e=>setSort(e.target.value)}>
          <option value="date_desc">Date newest</option>
          <option value="date_asc">Date oldest</option>
          <option value="amount_desc">Amount high</option>
          <option value="amount_asc">Amount low</option>
        </select>
      </div>
      <table className="w-full text-sm">
        <thead>
          <tr className="text-left text-gray-600">
            <th className="py-2">Date</th>
            <th className="py-2">Category</th>
            <th className="py-2">Description</th>
            <th className="py-2 text-right">Amount</th>
          </tr>
        </thead>
        <tbody>
          {rows.map(r=> (
            <tr key={r.id} className="border-t">
              <td className="py-2">{r.date}</td>
              <td className="py-2">{r.category_name || 'Uncategorized'}</td>
              <td className="py-2">{r.description || ''}</td>
              <td className="py-2 text-right">£{r.amount.toFixed(2)}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <div className="flex items-center justify-between mt-3">
        <div>{total} total</div>
        <div className="space-x-2">
          <button className="btn" disabled={page<=1} onClick={()=>setPage(p=>p-1)}>Prev</button>
          <span>Page {page}</span>
          <button className="btn" disabled={page*pageSize>=total} onClick={()=>setPage(p=>p+1)}>Next</button>
        </div>
      </div>
    </div>
  )
}
