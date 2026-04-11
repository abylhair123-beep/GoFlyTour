import { useEffect, useState } from 'react'
import { popularTours } from '../api/tours'
import TourCard from '../components/tours/TourCard'
import { Tour } from '../types'

export default function HomePage(){const [tours,setTours]=useState<Tour[]>([]);useEffect(()=>{popularTours().then(r=>setTours(r.data))},[]);return <div><h1>Popular Tours</h1><div className='grid'>{tours.map(t=><TourCard key={t.id} tour={t} />)}</div></div>}
