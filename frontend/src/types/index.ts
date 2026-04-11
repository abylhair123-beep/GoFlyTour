export type UserRole = 'user' | 'manager' | 'admin'
export interface User { id: number; first_name: string; last_name: string; email: string; phone: string; role: UserRole; is_active: boolean }
export interface Tokens { access_token: string; refresh_token: string; token_type: string; user: User }
export interface Tour { id:number; title:string; short_description:string; full_description:string; country:string; city:string; category:string; tour_type:string; price:number; rating_avg:number; departure_date:string; return_date:string; cover_image:string; seats_available:number }
export interface Booking { id:number; tour_id:number; persons_count:number; total_price:number; status:string; payment_status:string; manager_comment?:string }
export interface Review { id:number; user_id:number; tour_id:number; rating:number; text:string; created_at:string }
