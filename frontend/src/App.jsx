import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { AuthProvider } from './context/AuthContext'
import Layout from './components/Layout'
import Login from './pages/Login'
import RecuperarSenha from './pages/RecuperarSenha'
import RecuperarSenhaSucesso from './pages/RecuperarSenhaSucesso'
import RedefinirSenha from './pages/RedefinirSenha'
import Painel from './pages/Painel'
import LogoutButtonDemo from './__preview__/LogoutButtonDemo'

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          {/* Rotas públicas */}
          <Route path="/" element={<Login />} />
          <Route path="/login" element={<Login />} />
          <Route path="/recuperar-senha" element={<RecuperarSenha />} />
          <Route path="/recuperar-senha/sucesso" element={<RecuperarSenhaSucesso />} />
          <Route path="/redefinir-senha" element={<RedefinirSenha />} />

          {/* Rotas autenticadas */}
          <Route path="/painel" element={<Layout><Painel /></Layout>} />
          <Route path="/desempenho" element={<Layout><div style={{fontFamily:'Poppins',color:'#1e293b'}}>Painel de Desempenho — em breve</div></Layout>} />
          <Route path="/cadastros" element={<Layout><div style={{fontFamily:'Poppins',color:'#1e293b'}}>Cadastros — em breve</div></Layout>} />
          <Route path="/operacoes" element={<Layout><div style={{fontFamily:'Poppins',color:'#1e293b'}}>Operações — em breve</div></Layout>} />
          <Route path="/estoque" element={<Layout><div style={{fontFamily:'Poppins',color:'#1e293b'}}>Estoque — em breve</div></Layout>} />
          <Route path="/financeiro" element={<Layout><div style={{fontFamily:'Poppins',color:'#1e293b'}}>Financeiro — em breve</div></Layout>} />
          <Route path="/lembretes" element={<Layout><div style={{fontFamily:'Poppins',color:'#1e293b'}}>Lembretes — em breve</div></Layout>} />

          {/* Preview isolado — não vai para produção */}
          <Route path="/preview/logout" element={<LogoutButtonDemo />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  )
}

export default App