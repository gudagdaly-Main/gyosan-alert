import os
import requests
from bs4 import BeautifulSoup
import anthropic

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

URL = "https://apply.lh.or.kr"

client = anthropic.Anthropic(
    api_key=ANTHROPIC_API_KEY
)

def send_telegram(msg):
    telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    requests.post(
        telegram_url,
        json={
            "chat_id": CHAT_ID,
            "text": msg
        }
    )

def get_page_text():
    r = requests.get(URL)
    soup = BeautifulSoup(r.text, "html.parser")

    text = soup.get_text()

    return text[:5000]

def summarize(text):
    response = client.messages.create(
        model="claude-sonnet-4",
        max_tokens=300,
        messages=[
            {
                "role": "user",
                "content": f"""
                아래 내용에서 하남 교산 관련 청약 일정이 있는지 찾아 요약해줘.

                {text}
                """
            }
        ]
    )

    return response.content[0].text

def main():
    text = get_page_text()

    if "교산" in text:
        summary = summarize(text)

        send_telegram(summary)

if __name__ == "__main__":
    main()