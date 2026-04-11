import api from './client'
export const listTours = (params:any) => api.get('/tours', { params })
export const getTour = (id:number) => api.get(`/tours/${id}`)
export const popularTours = () => api.get('/tours/popular')
export const createTour = (payload:any) => api.post('/tours', payload)
export const updateTour = (id:number, payload:any) => api.patch(`/tours/${id}`, payload)
export const deleteTour = (id:number) => api.delete(`/tours/${id}`)
