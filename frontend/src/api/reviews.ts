import api from './client'
export const createReview = (payload:any) => api.post('/reviews', payload)
export const listReviews = (tourId:number) => api.get(`/tours/${tourId}/reviews`)
export const updateReview = (id:number, payload:any) => api.patch(`/reviews/${id}`, payload)
export const deleteReview = (id:number) => api.delete(`/reviews/${id}`)
