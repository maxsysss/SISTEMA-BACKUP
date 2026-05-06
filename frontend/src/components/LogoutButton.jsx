import { useState } from "react";
import { ArrowRightFromLine } from "lucide-react";
import styles from "./LogoutButton.module.css";

/**
 * SIGIT — Componente C2: Botão de Sair
 * Branch: feat-logout-fernanda
 *
 * Props:
 *   onLogout: async () => void  — função chamada ao confirmar saída.
 *                                 Deve encerrar a sessão e redirecionar
 *                                 para /login (ou equivalente no seu router).
 *
 * Uso:
 *   <LogoutButton onLogout={async () => { await signOut(); navigate("/login"); }} />
 */
export default function LogoutButton({ onLogout }) {
  const [showModal, setShowModal] = useState(false);
  const [loading, setLoading] = useState(false);

  function handleOpenModal() {
    if (loading) return;
    setShowModal(true);
  }

  function handleCancel() {
    setShowModal(false);
  }

  async function handleConfirm() {
    setLoading(true);
    try {
      await onLogout?.();
      // Redirecionamento sem toast — a própria navegação confirma a ação.
      // O estado de loading se mantém até o unmount do componente.
    } catch {
      // Em caso de erro inesperado, libera o botão para nova tentativa.
      setLoading(false);
      setShowModal(false);
    }
  }

  return (
    <>
      {/* ── Botão Principal ─────────────────────────────────────────── */}
      <button
        className={styles.logoutBtn}
        onClick={handleOpenModal}
        disabled={loading}
        aria-label="Sair do sistema"
      >
        {loading ? (
          <>
            <span className={styles.spinner} aria-hidden="true" />
            <span>Saindo...</span>
          </>
        ) : (
          <>
            <ArrowRightFromLine size={16} aria-hidden="true" />
            <span>Sair</span>
          </>
        )}
      </button>

      {/* ── Modal de Confirmação ─────────────────────────────────────── */}
      {showModal && (
        <div
          className={styles.overlay}
          role="dialog"
          aria-modal="true"
          aria-labelledby="logout-modal-title"
        >
          <div className={styles.modal}>
            <p id="logout-modal-title" className={styles.modalText}>
              Deseja encerrar a sessão?
            </p>
            <div className={styles.modalActions}>
              <button
                className={styles.btnCancel}
                onClick={handleCancel}
                disabled={loading}
                autoFocus
              >
                Cancelar
              </button>
              <button
                className={styles.btnConfirm}
                onClick={handleConfirm}
                disabled={loading}
              >
                {loading ? (
                  <>
                    <span className={styles.spinnerModal} aria-hidden="true" />
                    Saindo...
                  </>
                ) : (
                  'Sair'
                )}
              </button>
            </div>
          </div>
        </div>
      )}
    </>
  );
}
