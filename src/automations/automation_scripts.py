# automations/automation_scripts.py
import requests
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# 🔔 Slack Integration
def enviar_alerta_slack(mensagem: str, webhook_url: str):
    payload = {"text": mensagem}
    response = requests.post(webhook_url, json=payload)
    if response.status_code == 200:
        print("✅ Alerta enviado para Slack com sucesso.")
    else:
        print(f"❌ Falha ao enviar alerta para Slack. Status: {response.status_code}")


# 📡 n8n Integration via webhook
def enviar_alerta_n8n(mensagem: str, webhook_url: str, dados_adicionais: dict = None):
    payload = {"mensagem": mensagem}
    if dados_adicionais:
        payload.update(dados_adicionais)

    response = requests.post(webhook_url, json=payload)
    if response.status_code == 200:
        print("✅ Alerta enviado para n8n com sucesso.")
    else:
        print(f"❌ Falha ao enviar alerta para n8n. Status: {response.status_code}")


# 🔥 Firebase Cloud Messaging (FCM) Integration for Flutter App
def enviar_alerta_fcm(mensagem: str, titulo: str, device_token: str, server_key: str):
    url = "https://fcm.googleapis.com/fcm/send"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"key={server_key}"
    }

    payload = {
        "to": device_token,
        "notification": {
            "title": titulo,
            "body": mensagem
        },
        "priority": "high"
    }

    response = requests.post(url, json=payload, headers=headers)
    if response.status_code == 200:
        print("✅ Alerta enviado via FCM com sucesso.")
    else:
        print(f"❌ Falha ao enviar alerta via FCM. Status: {response.status_code}, Detalhe: {response.text}")


# 📧 E-mail Integration
def enviar_email_alerta(assunto: str, mensagem: str, destinatarios: list, smtp_server: str, smtp_port: int, usuario: str, senha: str):
    msg = MIMEMultipart()
    msg['From'] = usuario
    msg['To'] = ", ".join(destinatarios)
    msg['Subject'] = assunto

    msg.attach(MIMEText(mensagem, 'plain'))

    try:
        with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
            server.login(usuario, senha)
            server.sendmail(usuario, destinatarios, msg.as_string())
        print("✅ E-mail enviado com sucesso.")
    except Exception as e:
        print(f"❌ Falha ao enviar e-mail: {e}")