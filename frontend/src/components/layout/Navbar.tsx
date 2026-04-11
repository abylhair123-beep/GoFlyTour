import { Link } from 'react-router-dom'
import { useAuthStore } from '../../app/authStore'

export default function Navbar() {
  const { user, logout } = useAuthStore()
  return <nav className='nav'><Link to='/'>GoFlyTour</Link><Link to='/tours'>Tours</Link>{user && <Link to='/bookings'>My bookings</Link>}{user && <Link to='/favorites'>Favorites</Link>}{user?.role==='manager'&&<Link to='/manager'>Manager</Link>}{user?.role==='admin'&&<Link to='/admin'>Admin</Link>}{user?<button onClick={logout}>Logout</button>:<Link to='/login'>Login</Link>}</nav>
}
