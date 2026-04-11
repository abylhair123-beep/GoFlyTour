import { Navigate } from 'react-router-dom'
import { useAuthStore } from '../../app/authStore'
export default function ProtectedRoute({children}:{children:JSX.Element}){return useAuthStore(s=>s.accessToken)?children:<Navigate to='/login'/>}
