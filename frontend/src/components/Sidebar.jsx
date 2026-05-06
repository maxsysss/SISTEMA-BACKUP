import { useNavigate, useLocation } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import LogoutButton from './LogoutButton'
import styles from './Sidebar.module.css'

const NAV_ITEMS = [
  { label: 'Dashboard',      path: '/painel/dashboard' },
  { label: 'Vendas',         path: '/painel/vendas' },
  { label: 'Relatórios',     path: '/painel/relatorios' },
  { label: 'Configurações',  path: '/painel/configuracoes' },
]

export default function Sidebar() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()
  const location = useLocation()

  async function handleLogout() {
    await logout()
    navigate('/login')
  }

  return (
    <aside className={styles.sidebar}>
      <div className={styles.top}>
        <span className={styles.logo}>SIGIT</span>
      </div>

      <nav className={styles.nav}>
        {NAV_ITEMS.map(({ label, path }) => (
          <button
            key={path}
            className={`${styles.navItem} ${location.pathname === path ? styles.navItemActive : ''}`}
            onClick={() => navigate(path)}
          >
            {label}
          </button>
        ))}
      </nav>

      <div className={styles.footer}>
        <div className={styles.userBlock}>
          <span className={styles.userName}>{user?.nome ?? '—'}</span>
          <span className={styles.userRole}>{user?.perfil ?? '—'}</span>
        </div>
        <div className={styles.divider} />
        <LogoutButton onLogout={handleLogout} />
      </div>
    </aside>
  )
}
