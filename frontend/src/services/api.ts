import axios, { type AxiosAdapter } from 'axios'
import { Capacitor } from '@capacitor/core'
import { LocalBackend } from './localBackend'

export const DEFAULT_CLOUD_URL = 'https://volt-rand-scenario-august.trycloudflare.com'
export const DEFAULT_LOCAL_IP = '192.168.11.140'

export const isStandaloneMode = (): boolean => {
  // Web browsers MUST authenticate against the real backend and database
  if (!Capacitor.isNativePlatform()) {
    return false
  }
  if (typeof localStorage === 'undefined') return true
  const saved = localStorage.getItem('codekid_standalone_mode')
  if (saved === 'false') return false
  if (saved === 'true') return true
  return true
}

export const setStandaloneMode = (enabled: boolean): void => {
  if (typeof localStorage === 'undefined') return
  if (!Capacitor.isNativePlatform()) {
    localStorage.removeItem('codekid_standalone_mode')
    return
  }
  localStorage.setItem('codekid_standalone_mode', enabled ? 'true' : 'false')
}

export const parseServerInput = (input: string): string => {
  const clean = input.trim().replace(/\/api\/?$/, '').replace(/\/+$/, '')
  if (clean.startsWith('http://') || clean.startsWith('https://')) {
    return `${clean}/api`
  }
  // Check if it's an IPv4 address
  const parts = clean.split(':')
  const host = parts[0]
  const port = parts[1] || '8000'
  const isIp = host.split('.').length === 4 && host.split('.').every(p => !isNaN(Number(p)))
  if (isIp) {
    return `http://${host}:${port}/api`
  }
  // Domain / cloud tunnel
  return `https://${clean}/api`
}

export const getBaseURL = () => {
  const saved = typeof localStorage !== 'undefined' ? localStorage.getItem('codekid_server_ip') : null
  if (saved && saved.trim()) {
    return parseServerInput(saved)
  }

  // Inside native Android APK container: never use localhost/127.0.0.1 dev env URLs
  if (Capacitor.isNativePlatform()) {
    const envApiUrl = (import.meta as any).env?.VITE_API_URL
    if (
      envApiUrl &&
      typeof envApiUrl === 'string' &&
      envApiUrl.trim() &&
      !/(127\.0\.0\.1|localhost)/i.test(envApiUrl)
    ) {
      return parseServerInput(envApiUrl)
    }
    return `${DEFAULT_CLOUD_URL}/api`
  }

  // Environment variable support for configurable deployments (Docker, Staging, LAN)
  const envApiUrl = (import.meta as any).env?.VITE_API_URL
  if (envApiUrl && typeof envApiUrl === 'string' && envApiUrl.trim()) {
    return parseServerInput(envApiUrl)
  }

  // Inside browser: dynamically adapt to host
  if (typeof window !== 'undefined' && window.location) {
    const host = window.location.hostname || 'localhost'
    const protocol = window.location.protocol || 'http:'
    // If running behind standard web ports or reverse proxy
    if (!window.location.port || window.location.port === '80' || window.location.port === '443') {
      return `${protocol}//${host}/api`
    }
    return `${protocol}//${host}:8000/api`
  }

  return 'http://localhost:8000/api'
}

export const getDisplayServer = () => {
  if (isStandaloneMode()) {
    return 'On-Device Mobile Engine (Standalone)'
  }
  const base = getBaseURL()
  return base.replace(/^https?:\/\//, '').replace(/\/api\/?$/, '')
}

export const testConnection = async (target?: string): Promise<{ success: boolean; message: string; ms?: number }> => {
  if (isStandaloneMode()) {
    return { success: true, message: 'On-Device Engine Active (Instant)', ms: 1 }
  }
  const url = target ? parseServerInput(target) : getBaseURL()
  const testUrl = url.replace(/\/api\/?$/, '') + '/up'
  const start = Date.now()
  try {
    const res = await fetch(testUrl, { method: 'GET', mode: 'cors', signal: AbortSignal.timeout(15000) })
    const ms = Date.now() - start
    if (res.ok || res.status < 400) {
      return { success: true, message: `Connected! (${ms}ms)`, ms }
    }
    return { success: false, message: `Server error (${res.status})` }
  } catch (err: any) {
    return { success: false, message: err?.message?.includes('timeout') ? 'Connection timed out' : 'Cannot reach server' }
  }
}

// Native Axios adapter resolution
const defaultAdapter = axios.getAdapter(axios.defaults.adapter || ['xhr', 'http', 'fetch'])

const toAxiosResult = (localRes: { status: number; data: any }, config: any) => {
  const response = {
    data: localRes.data,
    status: localRes.status,
    statusText: localRes.status >= 400 ? 'Error' : 'OK',
    headers: { 'content-type': 'application/json' },
    config,
    request: {}
  }
  if (localRes.status >= 400) {
    const err: any = new Error(localRes.data?.message || `Request failed with status code ${localRes.status}`)
    err.isAxiosError = true
    err.config = config
    err.response = response
    throw err
  }
  return response
}

const AUTH_OR_PRIVILEGED_PATHS = ['/login', '/register', '/forgot-password', '/reset-password', '/admin', '/teacher']

const hybridAdapter: AxiosAdapter = async (config) => {
  const method = config.method || 'get'
  const url = config.url || ''
  let data = config.data
  if (typeof data === 'string') {
    try {
      data = JSON.parse(data)
    } catch {
      // Keep as string if not JSON
    }
  }

  // 1. Standalone on-device engine is strictly limited to the native mobile app when enabled
  if (Capacitor.isNativePlatform() && isStandaloneMode()) {
    const localRes = LocalBackend.handleRequest(method, url, data)
    if (localRes) {
      return toAxiosResult(localRes, config)
    }
  }

  // 2. Authenticate and fetch directly from the real Laravel backend + database
  try {
    return await defaultAdapter(config)
  } catch (err: any) {
    // NEVER fall back when the server actually responded (e.g. 401/403/422/429/500)
    if (err?.response) {
      throw err
    }

    // NEVER fall back to an offline mock for auth or privileged routes, or in web browsers
    const cleanPath = url.replace(/^https?:\/\/[^/]+/, '').replace(/^\/api/, '').split('?')[0]
    const isSensitive = AUTH_OR_PRIVILEGED_PATHS.some(p => cleanPath.startsWith(p))
    if (Capacitor.isNativePlatform() && !isSensitive) {
      const localRes = LocalBackend.handleRequest(method, url, data)
      if (localRes) {
        console.warn(`[CodeKid Offline Cache] Server unreachable (${err.message}); serving cached curriculum data.`)
        return toAxiosResult(localRes, config)
      }
    }
    throw err
  }
}

const api = axios.create({
  baseURL: getBaseURL(),
  timeout: 30000,
  adapter: hybridAdapter,
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
  }
})

api.interceptors.request.use((config) => {
  config.baseURL = getBaseURL()
  const token = typeof localStorage !== 'undefined' ? localStorage.getItem('token') : null
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export default api
