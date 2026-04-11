import { useEffect, useState } from 'react'
import { listUsers, stats, toggleUser } from '../api/admin'

export default function AdminDashboardPage(){const [users,setUsers]=useState<any[]>([]);const [st,setSt]=useState<any>({});const load=()=>{listUsers().then(r=>setUsers(r.data));stats().then(r=>setSt(r.data))};useEffect(load,[]);return <div><h1>Admin</h1><p>Users:{st.users} Tours:{st.tours} Bookings:{st.bookings}</p>{users.map(u=><div key={u.id}>{u.email} {String(u.is_active)} <button onClick={()=>toggleUser(u.id).then(load)}>Toggle</button></div>)}</div>}
