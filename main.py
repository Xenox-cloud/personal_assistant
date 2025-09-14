# app.py
import os
from fastapi import FastAPI
from pydantic import BaseModel
import openai
from dotenv import load_dotenv

# Load API key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# Initialize FastAPI
app = FastAPI(title="Personal AI Assistant (Base Model)")

# Define request body
class ChatRequest(BaseModel):
    message: str

# Define response endpoint
@app.post("/chat")
def chat(req: ChatRequest):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",   # you can swap with gpt-4, gpt-3.5-turbo
            messages=[
                {"role": "system", "content": "You are a helpful personal AI assistant."},
                {"role": "user", "content": req.message}
            ],
            max_tokens=200,
            temperature=0.7
        )
        answer = response["choices"][0]["message"]["content"]
        return {"answer": answer}
    except Exception as e:
        return {"error": str(e)}
