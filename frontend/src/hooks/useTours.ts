import { useEffect, useState } from 'react'
import { listTours } from '../api/tours'
import { Tour } from '../types'

export const useTours = (params:any={}) => {
  const [data, setData] = useState<Tour[]>([])
  const [loading, setLoading] = useState(false)
  useEffect(() => { setLoading(true); listTours(params).then(r => setData(r.data)).finally(()=>setLoading(false)) }, [JSON.stringify(params)])
  return { data, loading }
}
