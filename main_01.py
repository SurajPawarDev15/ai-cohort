from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
import os
import anthropic

app=FastAPI()
load_dotenv()

client=anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

#get request to check if the server is running
@app.get("/")
def home():
    return {"message":"Let's grow together with FastAPI and AI"}

#Pydantic model for request body
class Question(BaseModel):
    question:str

@app.post("/ask")    
def ask(data:Question):
    response=client.messages.create(
        model=os.getenv("ANTHROPIC_MODEL"),
        max_tokens=1024,
        messages={
            "role":"user",
            "content":data.question
        }
    )
    print(response.model_dump_json(indent=4,exclude_none=True))
    return {"question": data.question}