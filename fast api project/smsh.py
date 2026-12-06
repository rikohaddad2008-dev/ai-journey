# pip install "fastapi[standard]"
#pip install uvicorn
#uvicorn smsh:app --reload
#http://127.0.0.1:8000/docs 
from google import genai
import os
from dotenv import load_dotenv
from pydantic import BaseModel
from fastapi import FastAPI
load_dotenv()
client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
app=FastAPI()

@app.get('/')
def greet(name):
    return f'hello {name}'

class question(BaseModel):
    text:str
class answer(BaseModel):
    name:str
    age:int
    salary:float
@app.post('/ai',response_model=answer)
def jawab(prompt:question):
    reply=client.models.generate_content(model='gemini-3.8-flash',contents=prompt.text,config={'response_mime_type':"application/json",'response_schema':answer})
    return answer.model_validate_json(reply.text)
