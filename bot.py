import requests
import smtplib
from email.mime.text import MIMEText
import schedule
import time
from dotenv import load_dotenv
import os

# 🔧 Carrega as variáveis do arquivo .env
load_dotenv()

def buscar_cotacao():
    """Busca a cotação do dólar em uma API confiável"""
    try:
        url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
        resposta = requests.get(url)
        dados = resposta.json()
        cotacao = float(dados["USDBRL"]["bid"])
        return round(cotacao, 2)
    except Exception as erro:
        print(f"⚠️ Erro ao buscar cotação: {erro}")
        return None

def enviar_email(cotacao):
    """Envia um e-mail com a cotação"""
    remetente = os.getenv("EMAIL_REMETENTE")
    senha = os.getenv("SENHA_APP")
    destinatario = os.getenv("EMAIL_DESTINO")

    if not all([remetente, senha, destinatario]):
        print("⚠️ Falta preencher alguma variável no arquivo .env")
        return

    corpo_email = f"A cotação atual do dólar é **R$ {cotacao:.2f}** 💵"
    msg = MIMEText(corpo_email, "plain", "utf-8")
    msg["Subject"] = "Cotação do Dólar 💰"
    msg["From"] = remetente
    msg["To"] = destinatario

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
            servidor.login(remetente, senha)
            servidor.send_message(msg)
        print("✅ E-mail enviado com sucesso!")
    except Exception as erro:
        print(f"❌ Erro ao enviar e-mail: {erro}")

def tarefa():
    """Executa a rotina completa"""
    cotacao = buscar_cotacao()
    if cotacao:
        print(f"Cotação atual: R$ {cotacao:.2f}")
        enviar_email(cotacao)
    else:
        print("❌ Não foi possível obter a cotação.")

# 🔁 Agenda para rodar todo dia às 9h
# (Troque para .every(10).seconds para testar)
schedule.every().day.at("09:00").do(tarefa)

print("🤖 Bot iniciado... aguardando próxima execução ⏰")

while True:
    schedule.run_pending()
    time.sleep(60)
