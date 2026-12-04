import { defineStore } from 'pinia'
import api from '../services/api'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null as any | null,
    token: (typeof localStorage !== 'undefined' ? localStorage.getItem('token') : null) || null,
    loading: false,
    error: null as string | null
  }),
  getters: {
    isAuthenticated: (state) => !!state.token,
    role: (state) => state.user?.role || null,
    theme: (state) => {
      const g = state.user?.age_group
      if (g === 'teen' || g === 'teens') return 'teen'
      if (g === 'kid' || g === 'kids') return 'kids'
      return null
    },
    ageGroup: (state): 'kid' | 'teen' | null => {
      const g = state.user?.age_group
      if (g === 'teen' || g === 'teens') return 'teen'
      if (g === 'kid' || g === 'kids') return 'kid'
      return null
    },
    isDemo: (state): boolean => {
      return Boolean(state.user?.is_demo || state.user?.email === 'demo.kid@codekid.test')
    }
  },
  actions: {
    async fetchUser() {
      if (!this.token) return
      try {
        const { data } = await api.get('/me')
        this.user = data
        if (data?.age_group) {
          const t = (data.age_group === 'teen' || data.age_group === 'teens') ? 'teen' : 'kids'
          localStorage.setItem('theme', t)
        }
      } catch (err: any) {
        this.token = null
        this.user = null
        localStorage.removeItem('token')
        localStorage.removeItem('theme')
      }
    },
    async login(credentials: any) {
      this.loading = true
      this.error = null
      this.user = null
      try {
        const { data } = await api.post('/login', credentials)
        this.token = data.token
        this.user = data.user
        localStorage.setItem('token', data.token)
        if (data.user?.age_group) {
          const t = (data.user.age_group === 'teen' || data.user.age_group === 'teens') ? 'teen' : 'kids'
          localStorage.setItem('theme', t)
        }
      } catch (err: any) {
        if (!err.response) {
          const currentUrl = api.defaults.baseURL || 'backend server'
          if (err.code === 'ECONNABORTED') {
            this.error = `Server request timed out (${currentUrl}). Please try again.`
          } else {
            this.error = `Cannot connect to server (${currentUrl}). Make sure the CodeKid backend server is running.`
          }
        } else {
          this.error = err.response?.data?.message || 'Login failed. Please check your credentials.'
        }
        throw err
      } finally {
        this.loading = false
      }
    },
    async register(userData: any) {
      this.loading = true
      this.error = null
      this.user = null
      try {
        const { data } = await api.post('/register', userData)
        this.token = data.token
        this.user = data.user
        localStorage.setItem('token', data.token)
        if (data.user?.age_group) {
          const t = (data.user.age_group === 'teen' || data.user.age_group === 'teens') ? 'teen' : 'kids'
          localStorage.setItem('theme', t)
        }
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
      } catch {
        // ignore network error during logout
      } finally {
        this.token = null
        this.user = null
        localStorage.removeItem('token')
        localStorage.removeItem('theme')
        localStorage.removeItem('user')
        sessionStorage.clear()
      }
    }
  }
})
