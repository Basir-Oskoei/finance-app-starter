import { useEffect, useState } from 'react'
import { api } from '../api'

export default function Reports() {
  const [summary, setSummary] = useState<any | null>(null)

  async function load() {
    const r = await api.get('/reports/summary?period=monthly')
    setSummary(r.data)
  }
  useEffect(()=>{ load() }, [])

  async function downloadCsv() {
    const r = await api.get('/reports/export.csv', { responseType: 'blob' })
    const url = URL.createObjectURL(r.data)
    const a = document.createElement('a')
    a.href = url; a.download = 'report.csv'; a.click()
    URL.revokeObjectURL(url)
  }
  async function downloadPdf() {
    const r = await api.get('/reports/export.pdf', { responseType: 'blob' })
    const url = URL.createObjectURL(r.data)
    const a = document.createElement('a')
    a.href = url; a.download = 'report.pdf'; a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="max-w-4xl mx-auto p-4 space-y-3">
      <div className="card">
        <div className="font-medium mb-2">Reports</div>
        <div className="space-x-2">
          <button className="btn" onClick={downloadCsv}>Download CSV</button>
          <button className="btn" onClick={downloadPdf}>Download PDF</button>
        </div>
      </div>
      <pre className="card overflow-auto text-sm">{JSON.stringify(summary, null, 2)}</pre>
    </div>
  )
}
