from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# request format
class ChatRequest(BaseModel):
    message: str

# test API
@app.get("/")
def home():
    return {"message": "Backend is running"}

# chatbot API
@app.post("/chat")
def chat(req: ChatRequest):
    user_message = req.message

    # Temporary reply (later we connect AI)
    reply = f"You said: {user_message}"

    return {"reply": reply}