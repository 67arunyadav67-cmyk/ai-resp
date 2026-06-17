from fastapi import FastAPI
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

app = FastAPI()

@app.get("/")
def home():
    return {
        "status": "AI Receptionist Running"
    }

@app.get("/chat")
def chat(query: str):

    query_lower = query.lower()

    transfer_words = [
        "urgent",
        "connect arun",
        "talk to arun",
        "human",
        "representative"
    ]

    if any(word in query_lower for word in transfer_words):
        return {
            "action": "transfer",
            "reply": "Ji, aapki call Arun ko transfer ki ja rahi hai. Kripya line par bane rahiye."
        }

    prompt = f"""
    You are Arun's AI Receptionist.

    Rules:
    - Speak only in Hinglish.
    - Be polite.
    - Keep answers short.
    - Do not use English unless necessary.

    User: {query}
    """

    response = model.generate_content(prompt)

    return {
        "action": "chat",
        "reply": response.text
    }