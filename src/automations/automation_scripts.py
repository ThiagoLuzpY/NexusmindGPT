# automations/automation_scripts.py
import requests

def enviar_alerta_slack(mensagem: str, webhook_url: str):
    payload = {"text": mensagem}
    response = requests.post(webhook_url, json=payload)
    if response.status_code == 200:
        print("✅ Alerta enviado para Slack com sucesso.")
    else:
        print(f"❌ Falha ao enviar alerta para Slack. Status: {response.status_code}")
