# pip install "fastapi[standard]"
#pip install uvicorn
#uvicorn test_api:app --reload
#http://127.0.0.1:8000/docs 
#http://127.0.0.1:8000/ai?prompt=hello
from google import genai
from dotenv import load_dotenv
import os
from fastapi import FastAPI
from fastapi import Path
from fastapi import HTTPException #added
import types
from pydantic import BaseModel
app=FastAPI()
load_dotenv()


class TextInput(BaseModel):
    text: str
@app.post('/ai')
async def ai_answer(text:str):
    client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
    response=client.models.generate_content(model='gemini-3.8-flash',contents=text)
    return(response.text)