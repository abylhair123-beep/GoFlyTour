import api from './client'
export const listUsers = () => api.get('/admin/users')
export const toggleUser = (id:number) => api.patch(`/admin/users/${id}/toggle-active`)
export const stats = () => api.get('/admin/stats')
