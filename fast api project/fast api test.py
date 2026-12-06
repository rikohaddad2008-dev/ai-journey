# pip install "fastapi[standard]"
#pip install uvicorn
#uvicorn fast api test:app --reload
#http://127.0.0.1:8000/
#http://127.0.0.1:8000/docs 

from google import genai
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
load_dotenv()
client=genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
app=FastAPI()
class recieve(BaseModel):
    text:str
class send(BaseModel):
    name:str
    age:int
    salary:float
@app.post('/ai',response_model=send)
def ai(data:recieve):
    reply=client.models.generate_content(model='gemini-3.8-flash',contents=data.text,config={'temperature':0.5,'system_instruction':'you are a friendly coworker who responds with a few words','response_mime_type':"application/json",'response_schema':send})
    return send.model_validate_json(reply.text)

































