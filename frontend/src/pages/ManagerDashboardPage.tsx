import { useEffect, useState } from 'react'
import { pendingBookings, updateBookingStatus } from '../api/bookings'

export default function ManagerDashboardPage(){const [items,setItems]=useState<any[]>([]);const load=()=>pendingBookings().then(r=>setItems(r.data));useEffect(load,[]);return <div><h1>Pending bookings</h1>{items.map(b=><div key={b.id}>#{b.id}<button onClick={()=>updateBookingStatus(b.id,{status:'confirmed'}).then(load)}>Confirm</button></div>)}</div>}
