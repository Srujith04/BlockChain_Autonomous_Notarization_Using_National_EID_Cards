# gpt_chatbot.py
import openai
import os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def chat_with_gpt(user_message, history=None):
    if history is None:
        history = []

    history.append({"role": "user", "content": user_message})

    response = openai.ChatCompletion.create(
        model="gpt-4",  # or "gpt-3.5-turbo"
        messages=[
            {"role": "system", "content": (
                "You are a helpful assistant on a blockchain-based document notarization website using EID login. "
                "You explain how to notarize, verify, login securely, and help users troubleshoot clearly and interactively."
            )},
            *history
        ],
        temperature=0.7
    )

    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})
    return reply
