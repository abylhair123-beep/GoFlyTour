import { create } from 'zustand'
import { Tokens, User } from '../types'

interface AuthState {
  user: User | null
  accessToken: string | null
  refreshToken: string | null
  setTokens: (tokens: Tokens) => void
  logout: () => void
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  accessToken: localStorage.getItem('accessToken'),
  refreshToken: localStorage.getItem('refreshToken'),
  setTokens: (tokens) => {
    localStorage.setItem('accessToken', tokens.access_token)
    localStorage.setItem('refreshToken', tokens.refresh_token)
    set({ accessToken: tokens.access_token, refreshToken: tokens.refresh_token, user: tokens.user })
  },
  logout: () => {
    localStorage.removeItem('accessToken'); localStorage.removeItem('refreshToken')
    set({ user: null, accessToken: null, refreshToken: null })
  }
}))
