import { useState } from 'react'
export default function BookingForm({onSubmit}:{onSubmit:(count:number)=>void}){const [count,setCount]=useState(1);return <form onSubmit={e=>{e.preventDefault();onSubmit(count)}}><input type='number' min={1} value={count} onChange={e=>setCount(+e.target.value)} /><button>Create booking</button></form>}
