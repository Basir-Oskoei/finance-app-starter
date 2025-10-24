import { create } from 'zustand'
import { api, setToken } from './api'

type AuthState = {
  token?: string
  setToken: (t?: string) => void
}

export const useAuth = create<AuthState>((set) => ({
  token: undefined,
  setToken: (t?: string) => {
    set({ token: t })
    setToken(t)
  }
}))

export async function login(email: string, password: string) {
  const r = await api.post('/auth/login', { email, password })
  const token: string = r.data.access_token
  useAuth.getState().setToken(token)
}

export async function signup(email: string, password: string) {
  await api.post('/auth/signup', { email, password })
}
