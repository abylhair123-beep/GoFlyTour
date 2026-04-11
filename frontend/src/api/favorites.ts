import api from './client'
export const addFavorite = (tourId:number) => api.post(`/favorites/${tourId}`)
export const removeFavorite = (tourId:number) => api.delete(`/favorites/${tourId}`)
export const listFavorites = () => api.get('/favorites')
