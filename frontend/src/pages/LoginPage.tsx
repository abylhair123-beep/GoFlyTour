import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { login } from '../api/auth'
import { useAuthStore } from '../app/authStore'

export default function LoginPage(){const [email,setEmail]=useState('');const [password,setPassword]=useState('');const nav=useNavigate();const setTokens=useAuthStore(s=>s.setTokens);return <form onSubmit={async e=>{e.preventDefault();const {data}=await login({email,password});setTokens(data);nav('/')}}><h1>Login</h1><input value={email} onChange={e=>setEmail(e.target.value)} /><input type='password' value={password} onChange={e=>setPassword(e.target.value)} /><button>Login</button></form>}
