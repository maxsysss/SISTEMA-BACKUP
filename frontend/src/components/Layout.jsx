import { useNavigate, useLocation } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import LogoutButton from './LogoutButton'

const menuItems = [
  {
    label: 'Visão Geral',
    path: '/painel',
    icon: (cor) => (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <path d="M3 9.5L12 3l9 6.5V20a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9.5z"/>
        <path d="M9 21V12h6v9"/>
      </svg>
    )
  },
  {
  label: 'Painel de Desempenho',
  path: '/desempenho',
  icon: (cor) => (
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d="M12 16v5"/>
      <path d="M16 14v7"/>
      <path d="M20 10v11"/>
      <path d="m22 3-8.646 8.646a.5.5 0 0 1-.708 0L9.354 8.354a.5.5 0 0 1-.707 0L2 15"/>
      <path d="M4 18v3"/>
      <path d="M8 14v7"/>
    </svg>
  )
},
  {
    label: 'Cadastros',
    path: '/cadastros',
    icon: (cor) => (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/>
        <circle cx="9" cy="7" r="4"/>
        <line x1="19" y1="8" x2="19" y2="14"/>
        <line x1="22" y1="11" x2="16" y2="11"/>
      </svg>
    )
  },
  {
    label: 'Operações',
    path: '/operacoes',
    icon: (cor) => (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <rect x="8" y="2" width="8" height="4" rx="1" ry="1"/>
        <path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/>
        <path d="M12 11h4"/>
        <path d="M12 16h4"/>
        <path d="M8 11h.01"/>
        <path d="M8 16h.01"/>
      </svg>
    )
  },
  {
    label: 'Estoque',
    path: '/estoque',
    icon: (cor) => (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <path d="M16.5 9.4l-9-5.19"/>
        <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>
        <polyline points="3.27 6.96 12 12.01 20.73 6.96"/>
        <line x1="12" y1="22.08" x2="12" y2="12"/>
      </svg>
    )
  },
  {
    label: 'Financeiro',
    path: '/financeiro',
    icon: (cor) => (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <line x1="12" y1="1" x2="12" y2="23"/>
        <path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>
      </svg>
    )
  },
  {
    label: 'Lembretes',
    path: '/lembretes',
    icon: (cor) => (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
        <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/>
        <path d="M13.73 21a2 2 0 0 1-3.46 0"/>
      </svg>
    )
  },
]

export default function Layout({ children }) {
  const navigate = useNavigate()
  const location = useLocation()
  const { user, logout } = useAuth()

  async function handleLogout() {
    await logout()
    navigate('/login')
  }

  return (
    <div style={s.container}>

      {/* SIDEBAR */}
      <aside style={s.sidebar}>

        {/* Logo */}
        <div style={s.logo} onClick={() => navigate('/painel')}>
          SIGIT
        </div>

        {/* Menu */}
        <nav style={s.nav}>
          {menuItems.map((item) => {
            const ativo = location.pathname === item.path
            const cor = ativo ? '#f8fafc' : '#94a3b8'
            return (
              <button
                key={item.path}
                style={{ ...s.menuItem, ...(ativo ? s.menuItemAtivo : {}) }}
                onClick={() => navigate(item.path)}
                onMouseEnter={(e) => {
                  if (!ativo) e.currentTarget.style.background = '#1e293b'
                }}
                onMouseLeave={(e) => {
                  if (!ativo) e.currentTarget.style.background = 'transparent'
                }}
              >
                <span style={s.menuIcone}>{item.icon(cor)}</span>
                {item.label}
              </button>
            )
          })}
        </nav>

        {/* Linha divisória */}
        <div style={s.divisoria} />

        {/* Perfil + Logout */}
        <div style={s.rodape}>
          <p style={s.userName}>{user?.nome || 'Usuário'}</p>
          <p style={s.userRole}>{user?.perfil || 'Técnico'}</p>
          <div style={{ ...s.divisoria, margin: '12px 0 8px' }} />
          <LogoutButton onLogout={handleLogout} />
        </div>

      </aside>

      {/* ÁREA DE CONTEÚDO */}
      <main style={s.conteudo}>

        {/* Cabeçalho */}
        <header style={s.header}>
          <div>
            <span style={s.headerTitulo}>
              {menuItems.find(m => m.path === location.pathname)?.label || 'Visão Geral'}
            </span>
          </div>
          <div style={s.headerDireita}>

            {/* Botão Venda Rápida */}
            <button style={s.vendaRapidaBtn}>
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ffffff" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" style={{ marginRight: '8px', flexShrink: 0 }}>
                <circle cx="9" cy="21" r="1"/>
                <circle cx="20" cy="21" r="1"/>
                <path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"/>
              </svg>
              Venda Rápida
            </button>

            {/* Ícone Configurações */}
            <button
              style={s.configBtn}
              title="Configurações"
              onMouseEnter={(e) => e.currentTarget.querySelector('svg').style.stroke = '#1e293b'}
              onMouseLeave={(e) => e.currentTarget.querySelector('svg').style.stroke = '#64748b'}
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#64748b" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" style={{ transition: 'stroke 0.15s' }}>
                <circle cx="12" cy="12" r="3"/>
                <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>
              </svg>
            </button>

          </div>
        </header>

        {/* Conteúdo da página */}
        <div style={s.pagina}>
          {children}
        </div>

      </main>
    </div>
  )
}

const s = {
  container: { display: 'flex', minHeight: '100vh', backgroundColor: '#f8fafc' },
  sidebar: { width: '240px', minHeight: '100vh', backgroundColor: '#0f172a', display: 'flex', flexDirection: 'column', position: 'fixed', top: 0, left: 0, bottom: 0 },
  logo: { fontFamily: 'Poppins, sans-serif', fontWeight: 800, fontSize: '20px', color: '#f8fafc', letterSpacing: '4px', padding: '28px 24px 20px', textTransform: 'uppercase', cursor: 'pointer', textAlign: 'center'},
  nav: { flex: 1, display: 'flex', flexDirection: 'column', padding: '8px 12px', gap: '4px' },
  menuItem: { background: 'transparent', border: 'none', color: '#f8fafc', fontFamily: 'Poppins, sans-serif', fontSize: '15px', fontWeight: 400, textAlign: 'left', padding: '10px 12px', borderRadius: '8px', cursor: 'pointer', transition: 'background 0.15s', width: '100%', display: 'flex', alignItems: 'center', gap: '10px' },
  menuItemAtivo: { background: '#1e293b', fontWeight: 500 },
  menuIcone: { display: 'flex', alignItems: 'center', flexShrink: 0, width: '18px' },
  divisoria: { height: '1px', backgroundColor: '#1e293b', margin: '0 12px' },
  rodape: { padding: '16px 24px 24px' },
  userName: { fontFamily: 'Poppins, sans-serif', fontSize: '15px', fontWeight: 600, color: '#f8fafc', margin: '0 0 2px' },
  userRole: { fontFamily: 'Poppins, sans-serif', fontSize: '13px', fontWeight: 400, color: '#94a3b8', margin: 0 },
  header: { height: '64px', backgroundColor: '#ffffff', borderBottom: '1px solid #e2e8f0', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 28px', position: 'sticky', top: 0, zIndex: 10 },
  headerTitulo: { fontFamily: 'Poppins, sans-serif', fontSize: '16px', fontWeight: 600, color: '#0f172a' },
  headerDireita: { display: 'flex', alignItems: 'center', gap: '12px' },
  vendaRapidaBtn: { backgroundColor: '#2563eb', color: '#ffffff', border: 'none', borderRadius: '10px', padding: '8px 16px', fontFamily: 'Poppins, sans-serif', fontWeight: 600, fontSize: '14px', cursor: 'pointer', display: 'flex', alignItems: 'center' },
  configBtn: { background: 'none', border: 'none', cursor: 'pointer', display: 'flex', alignItems: 'center', padding: '6px' },
  conteudo: { marginLeft: '240px', flex: 1, display: 'flex', flexDirection: 'column', minHeight: '100vh' },
  pagina: { flex: 1, padding: '28px' },
}