import axios from 'axios'
import { Capacitor } from '@capacitor/core'

export const DEFAULT_CLOUD_URL = 'https://volt-rand-scenario-august.trycloudflare.com'
export const DEFAULT_LOCAL_IP = '192.168.11.140'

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

  // Inside native Android APK container: default to live Cloudflare tunnel
  if (Capacitor.isNativePlatform()) {
    return `${DEFAULT_CLOUD_URL}/api`
  }

  // Inside desktop browser
  const host = typeof window !== 'undefined' && window.location && window.location.hostname ? window.location.hostname : 'localhost'
  return `http://${host}:8000/api`
}

export const getDisplayServer = () => {
  const base = getBaseURL()
  return base.replace(/^https?:\/\//, '').replace(/\/api\/?$/, '')
}

export const testConnection = async (target?: string): Promise<{ success: boolean; message: string; ms?: number }> => {
  const url = target ? parseServerInput(target) : getBaseURL()
  const testUrl = url.replace(/\/api\/?$/, '') + '/up'
  const start = Date.now()
  try {
    const res = await fetch(testUrl, { method: 'GET', mode: 'cors', signal: AbortSignal.timeout(8000) })
    const ms = Date.now() - start
    if (res.ok || res.status < 400) {
      return { success: true, message: `Connected! (${ms}ms)`, ms }
    }
    return { success: false, message: `Server error (${res.status})` }
  } catch (err: any) {
    return { success: false, message: err?.message?.includes('timeout') ? 'Connection timed out' : 'Cannot reach server' }
  }
}

const api = axios.create({
  baseURL: getBaseURL(),
  timeout: 15000,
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
