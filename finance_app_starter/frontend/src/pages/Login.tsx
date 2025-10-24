import { useState } from 'react'
import { login, useAuth } from '../auth'
import { useNavigate } from 'react-router-dom'

export default function Login() {
  const [email, setEmail] = useState('demo@example.com')
  const [password, setPassword] = useState('password')
  const { token } = useAuth()
  const nav = useNavigate()

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault()
    await login(email, password)
    nav('/')
  }

  return (
    <div className="max-w-md mx-auto p-4">
      <form className="card space-y-3" onSubmit={onSubmit}>
        <div className="text-lg font-semibold">Login</div>
        <label className="label">Email</label>
        <input className="input" value={email} onChange={e=>setEmail(e.target.value)} required />
        <label className="label">Password</label>
        <input className="input" type="password" value={password} onChange={e=>setPassword(e.target.value)} required />
        <button className="btn" type="submit">Login</button>
      </form>
    </div>
  )
}
