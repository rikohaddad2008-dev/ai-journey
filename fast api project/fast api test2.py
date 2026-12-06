# pip install "fastapi[standard]"
#pip install uvicorn
#uvicorn fast api test2:app --reload
#http://127.0.0.1:8000/docs 
#http://127.0.0.1:8000/
from google import genai
from dotenv import load_dotenv
import os
from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
load_dotenv()
client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))


class TextInput(BaseModel):
    text: str
@app.post('/ai')
async def ai_answer(text:str):
    
    response=client.models.generate_content(model='gemini-3.8-flash',contents=text)
    return(response.text)