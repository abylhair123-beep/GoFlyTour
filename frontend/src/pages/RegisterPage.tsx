import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { register } from '../api/auth'

export default function RegisterPage(){const nav=useNavigate();const [form,setForm]=useState({first_name:'',last_name:'',email:'',phone:'',password:''});return <form onSubmit={async e=>{e.preventDefault();await register(form);nav('/login')}}><h1>Register</h1>{Object.keys(form).map((k)=><input key={k} placeholder={k} value={(form as any)[k]} onChange={e=>setForm({...form,[k]:e.target.value})} />)}<button>Create account</button></form>}
