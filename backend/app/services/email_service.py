import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings


def enviar_email_reset_senha(email_destino: str, token: str, nome_usuario: str = ""):
    """Envia e-mail com link de redefinição de senha"""
    
    link_reset = f"{settings.FRONTEND_URL}/redefinir-senha?token={token}"
    
    assunto = "Redefinição de senha - SISTEMA"
    
    corpo_html = f"""
    <html>
      <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
        <h2>Olá{', ' + nome_usuario if nome_usuario else ''}!</h2>
        <p>Recebemos uma solicitação para redefinir sua senha.</p>
        <p>Clique no botão abaixo para criar uma nova senha:</p>
        <p>
          <a href="{link_reset}" 
             style="background-color: #4CAF50; color: white; padding: 12px 24px; 
                    text-decoration: none; border-radius: 4px; display: inline-block;">
            Redefinir senha
          </a>
        </p>
        <p>Ou copie e cole o link no seu navegador:</p>
        <p><a href="{link_reset}">{link_reset}</a></p>
        <p><strong>Este link expira em 1 hora.</strong></p>
        <p>Se você não solicitou a redefinição, ignore este e-mail.</p>
        <hr>
        <p style="color: #888; font-size: 12px;">SISTEMA - Loja de Informática</p>
      </body>
    </html>
    """
    
    # isso que vai criar a estrutura do email
    msg = MIMEMultipart("alternative")
    msg["Subject"] = assunto
    msg["From"] = settings.SMTP_FROM
    msg["To"] = email_destino
    msg.attach(MIMEText(corpo_html, "html"))
    
    # Envia via SMTP
    try:
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as servidor:
            servidor.starttls()
            servidor.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            servidor.send_message(msg)
        return True
    except Exception as e:
        print(f"Erro ao enviar e-mail: {e}")
        return False