# Bibliotecas:
import requests
from bs4 import BeautifulSoup
import time

# Configurações:
WEBHOOK_URL = "sua_url_webhook"
PALAVRAS_CHAVE = ["suas_tags"]
URL_BASE = "url_do_site"


def enviar_discord(mensagem):
    data = {"content": mensagem}
    try:
        requests.post(WEBHOOK_URL, json=data)
    except Exception as e:
        print(f"Erro ao enviar para o Discord: {e}")


def buscar_vagas():
    print(f"[{time.strftime('%H:%M:%S')}] Verificando vagas...")

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(URL_BASE, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')

        vagas = soup.find_all('a', class_='job__container')

        for vaga in vagas:
            titulo_tag = vaga.find('h2', class_='job__name')

            if titulo_tag:
                titulo = titulo_tag.text.strip().lower()
                link = "url_do_site" + vaga['href']

                if any(palavra in titulo for palavra in PALAVRAS_CHAVE):
                    msg = f"**Vaga Detectada!**\n\n**Título:** {titulo.title()}\n**Link:** {link}"
                    enviar_discord(msg)
                    print(f"Vaga encontrada: {titulo}")
                    time.sleep(2)

    except Exception as e:
        print(f"Erro na varredura: {e}")


if __name__ == "__main__":
    enviar_discord("**Bot Vagas Ativado!** Monitorando vagas...")

    while True:
        buscar_vagas()
        time.sleep(300)
