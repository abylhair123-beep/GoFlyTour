import api from './client'
export const createBooking = (payload:any) => api.post('/bookings', payload)
export const myBookings = () => api.get('/bookings/my')
export const cancelBooking = (id:number) => api.patch(`/bookings/${id}/cancel`)
export const allBookings = () => api.get('/bookings')
export const updateBookingStatus = (id:number, payload:any) => api.patch(`/bookings/${id}/status`, payload)
export const pendingBookings = () => api.get('/manager/bookings/pending')
