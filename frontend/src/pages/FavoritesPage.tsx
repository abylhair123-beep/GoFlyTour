import { useEffect, useState } from 'react'
import { listFavorites, removeFavorite } from '../api/favorites'

export default function FavoritesPage(){const [items,setItems]=useState<any[]>([]);const load=()=>listFavorites().then(r=>setItems(r.data));useEffect(load,[]);return <div><h1>Favorites</h1>{items.map(f=><div key={f.tour_id}>Tour {f.tour_id} <button onClick={()=>removeFavorite(f.tour_id).then(load)}>Remove</button></div>)}</div>}
