import { Link } from 'react-router-dom'
import { Tour } from '../../types'
export default function TourCard({tour}:{tour:Tour}){return <article className='card'><img src={tour.cover_image} alt={tour.title}/><h3>{tour.title}</h3><p>{tour.short_description}</p><p>${tour.price}</p><Link to={`/tours/${tour.id}`}>Details</Link></article>}
