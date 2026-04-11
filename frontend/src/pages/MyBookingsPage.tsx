import { useEffect, useState } from 'react'
import { cancelBooking, myBookings } from '../api/bookings'

export default function MyBookingsPage(){const [items,setItems]=useState<any[]>([]);const load=()=>myBookings().then(r=>setItems(r.data));useEffect(load,[]);return <div><h1>My bookings</h1>{items.map(b=><div key={b.id}>#{b.id} {b.status} <button onClick={()=>cancelBooking(b.id).then(load)}>Cancel</button></div>)}</div>}
