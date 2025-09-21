from fastapi import FastAPI, HTTPException
from pydantic import BaseModel # For data validation and settings management(base for request/response validation.)
import os
from dotenv import load_dotenv
# LangChain imports
from langchain.chat_models import ChatOpenAI # For interacting with OpenAI's chat models
from langchain.chains import ConversationChain # For managing conversation flow (wires an LLM + memory and a simple input/output flow)
from langchain.memory import ConversationBufferMemory # For storing conversation history

app = FastAPI(title="FastAPI Smart Chatbot using LLM", description="A simple chatbot using FastAPI and LangChain", version="1.0.0")

os.environ["LLM_API_KEY"] = LLM_API_KEY

llm = ChatOpenAI(temperature=0.2, model_name="gpt-5")
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=False)
conversation = ConversationChain(llm=llm, memory=memory, verbose=False)



@app.post("/chat")
async def chat(req: ChatRequest):
    try:
        reply = conversaton.run(input=req.message)
        return {"reply": reply}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



@app.get("/")
def root():
    return {"message": "Hello from FastAPI Chatbot!"}
