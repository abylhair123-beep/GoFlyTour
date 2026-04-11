import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import { getTour } from '../api/tours'
import { createBooking } from '../api/bookings'
import { addFavorite } from '../api/favorites'
import { createReview, listReviews } from '../api/reviews'
import BookingForm from '../components/bookings/BookingForm'
import ReviewForm from '../components/reviews/ReviewForm'
import ReviewList from '../components/reviews/ReviewList'

export default function TourDetailsPage(){const {id}=useParams();const [tour,setTour]=useState<any>(null);const [reviews,setReviews]=useState<any[]>([]);useEffect(()=>{if(id){getTour(+id).then(r=>setTour(r.data));listReviews(+id).then(r=>setReviews(r.data))}},[id]);if(!tour)return <div>Loading...</div>;return <div><h1>{tour.title}</h1><p>{tour.full_description}</p><button onClick={()=>addFavorite(tour.id)}>Add favorite</button><BookingForm onSubmit={(c)=>createBooking({tour_id:tour.id, persons_count:c})}/><ReviewForm onSubmit={(rating,text)=>createReview({tour_id:tour.id,rating,text}).then(()=>listReviews(tour.id).then(r=>setReviews(r.data)))}/><ReviewList items={reviews}/></div>}
