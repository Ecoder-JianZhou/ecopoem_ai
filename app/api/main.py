from fastapi import FastAPI
from pydantic import BaseModel
from app.services.chat_service import chat_with_knowledge

app = FastAPI(title="EcoPOEM AI API")

class ChatRequest(BaseModel):
    question: str
    model_name: str = "gpt-4.1-mini"

@app.get("/")
def root():
    return {"message": "EcoPOEM AI API is running"}

@app.post("/chat")
def chat(req: ChatRequest):
    answer = chat_with_knowledge(req.question, model_name=req.model_name)
    return {"answer": answer}