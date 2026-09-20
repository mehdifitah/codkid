import { defineStore } from 'pinia'
import api from '../services/api'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null as any | null,
    token: localStorage.getItem('token') || null,
    loading: false,
    error: null as string | null
  }),
  getters: {
    isAuthenticated: (state) => !!state.token,
    role: (state) => state.user?.role || null,
    theme: (state) => state.user?.age_group || 'kids',
  },
  actions: {
    async fetchUser() {
      if (!this.token) return
      try {
        const { data } = await api.get('/me')
        this.user = data
      } catch (err: any) {
        this.token = null
        this.user = null
        localStorage.removeItem('token')
      }
    },
    async login(credentials: any) {
      this.loading = true
      this.error = null
      try {
        const { data } = await api.post('/login', credentials)
        this.token = data.token
        this.user = data.user
        localStorage.setItem('token', data.token)
      } catch (err: any) {
        this.error = err.response?.data?.message || 'Login failed'
        throw err
      } finally {
        this.loading = false
      }
    },
    async register(userData: any) {
      this.loading = true
      this.error = null
      try {
        const { data } = await api.post('/register', userData)
        this.token = data.token
        this.user = data.user
        localStorage.setItem('token', data.token)
      } catch (err: any) {
        this.error = err.response?.data?.message || 'Registration failed'
        throw err
      } finally {
        this.loading = false
      }
    },
    async logout() {
      try {
        await api.post('/logout')
      } finally {
        this.token = null
        this.user = null
        localStorage.removeItem('token')
      }
    }
  }
})
