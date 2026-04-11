import { useState } from 'react'
import TourCard from '../components/tours/TourCard'
import TourFilters from '../components/tours/TourFilters'
import TourSearch from '../components/tours/TourSearch'
import { useTours } from '../hooks/useTours'

export default function ToursPage(){const [country,setCountry]=useState('');const [search,setSearch]=useState('');const {data}=useTours({country,search});return <div><h1>Tours</h1><TourFilters setCountry={setCountry}/><TourSearch setSearch={setSearch}/><div className='grid'>{data.map(t=><TourCard key={t.id} tour={t} />)}</div></div>}
