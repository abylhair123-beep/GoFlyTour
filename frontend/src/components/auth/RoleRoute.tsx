import { Navigate } from 'react-router-dom'
import { UserRole } from '../../types'
import { useAuthStore } from '../../app/authStore'
export default function RoleRoute({children, roles}:{children:JSX.Element;roles:UserRole[]}){const u=useAuthStore(s=>s.user);if(!u)return <Navigate to='/login'/>;return roles.includes(u.role)?children:<Navigate to='/'/>}
