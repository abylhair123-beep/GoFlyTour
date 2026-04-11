import { useEffect, useState } from 'react'
import { me, updateMe } from '../api/auth'

export default function ProfilePage(){const [u,setU]=useState<any>(null);const [phone,setPhone]=useState('');useEffect(()=>{me().then(r=>{setU(r.data);setPhone(r.data.phone)})},[]);if(!u)return <div>Loading</div>;return <div><h1>{u.first_name} {u.last_name}</h1><input value={phone} onChange={e=>setPhone(e.target.value)} /><button onClick={()=>updateMe({phone}).then(r=>setU(r.data))}>Save</button></div>}
