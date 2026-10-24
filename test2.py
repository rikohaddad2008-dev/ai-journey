from google import genai
from google.genai import types
import dotenv
dotenv.load_dotenv()
prompt=f'create a story about a little lamb in about a paragragh'
def jawabai(prompt,temperature):
 client=genai.Client(api_key='AQ.Ab8RN6ID28mil_T7oDa--hDO3UW21Teim-Qnwjp2W3Poz7Foog')
 answer=client.models.generate_content(model='gemini-3.8-flash',contents=prompt,config=types.GenerateContentConfig(temperature=temperature))
 print(answer.text)
jawabai(prompt=prompt,temperature=1.5)




