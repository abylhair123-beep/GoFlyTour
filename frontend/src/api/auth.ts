import api from './client'
export const register = (payload: any) => api.post('/auth/register', payload)
export const login = (payload: any) => api.post('/auth/login', payload)
export const me = () => api.get('/auth/me')
export const updateMe = (payload:any) => api.patch('/auth/me', payload)
export const changePassword = (payload:any) => api.post('/auth/change-password', payload)
