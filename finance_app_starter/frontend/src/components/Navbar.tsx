import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../auth'

export default function Navbar({ onAuthChange }: { onAuthChange: () => void }) {
  const { token, setToken } = useAuth()
  const nav = useNavigate()

  function logout() {
    setToken(undefined)
    onAuthChange()
    nav('/login')
  }

  return (
    <div className="flex items-center justify-between card">
      <div className="font-semibold">Finance App</div>
      <div className="space-x-3">
        <Link className="btn" to="/">Dashboard</Link>
        <Link className="btn" to="/reports">Reports</Link>
        {!token ? (
          <>
            <Link className="btn" to="/login">Login</Link>
            <Link className="btn" to="/signup">Signup</Link>
          </>
        ) : (
          <button className="btn" onClick={logout}>Logout</button>
        )}
      </div>
    </div>
  )
}
