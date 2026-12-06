# pip install "fastapi[standard]"
#pip install uvicorn
#uvicorn main:app --reload
# go to http://127.0.0.1:8000/count to see
#http://127.0.0.1:8000/docs 

from fastapi import FastAPI
from fastapi import Path
from pydantic import BaseModel

app = FastAPI()

class TextInput(BaseModel):
    text: str
@app.post("/count")
def count_words(data: TextInput):
    words = data.text.split()
    return {"word_count": len(words)}



student={
    1:{'name':'john','age':17,'class':12},
}


@app.get("/")
async def root():
    return {"message": "Hello Worldssssss"}

@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Hello {name}"}


