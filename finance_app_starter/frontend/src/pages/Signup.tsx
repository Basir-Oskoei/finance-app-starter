import { useState } from 'react'
import { signup } from '../auth'
import { useNavigate } from 'react-router-dom'

export default function Signup() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const nav = useNavigate()

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault()
    await signup(email, password)
    nav('/login')
  }

  return (
    <div className="max-w-md mx-auto p-4">
      <form className="card space-y-3" onSubmit={onSubmit}>
        <div className="text-lg font-semibold">Signup</div>
        <label className="label">Email</label>
        <input className="input" value={email} onChange={e=>setEmail(e.target.value)} required />
        <label className="label">Password</label>
        <input className="input" type="password" value={password} onChange={e=>setPassword(e.target.value)} required />
        <button className="btn" type="submit">Create account</button>
      </form>
    </div>
  )
}
