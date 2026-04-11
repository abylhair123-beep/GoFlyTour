import axios from 'axios'
import { useAuthStore } from '../app/authStore'

const api = axios.create({ baseURL: import.meta.env.VITE_API_URL || 'http://localhost/api/v1' })

api.interceptors.request.use((config) => {
  const token = useAuthStore.getState().accessToken
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

api.interceptors.response.use((r) => r, async (error) => {
  if (error.response?.status === 401 && useAuthStore.getState().refreshToken) {
    try {
      const { data } = await axios.post(`${import.meta.env.VITE_API_URL || 'http://localhost/api/v1'}/auth/refresh`, { refresh_token: useAuthStore.getState().refreshToken })
      useAuthStore.getState().setTokens(data)
      error.config.headers.Authorization = `Bearer ${data.access_token}`
      return axios.request(error.config)
    } catch {
      useAuthStore.getState().logout()
    }
  }
  return Promise.reject(error)
})

export default api
