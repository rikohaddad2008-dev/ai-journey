import os
import dotenv
from google import genai
dotenv.load_dotenv()
from google.genai import types
question='5x+18=30,find x.'
student_answer='x=2'
promt1=f'we have a question:{question} and the answer of a student:{student_answer},first solve the question and show your work then compare your answer to the answer of the student.use the format inside the double quotations "question={question}\n answer of student={student_answer} \n AI answer=[insert your work and show your answer here]\n [add here a comparison between you answer and the students answer and why you think yours is the correct one]"'
text='seals are carnivorous marine mammals belonging to the pinniped group. They are divided into true (earless) seals and eared seals (like sea lions and fur seals). Known for their streamlined, round bodies and fin-shaped flippers, seals are graceful swimmers adapted to cold ocean waters. They stay warm thanks to a thick layer of fat called blubber. Most seals eat fish, squid, and crustaceans, though some species like the leopard seal also hunt penguins or other seabirds'
prompt2=f'translate {text} into french as step one,in step 2 chnage the tone of {text} so it is more cheerful as the targeted audience is children and also use more simple language.do steps 1 and 2 in the format that is inside the brackets(Translation:[insert the translation here]\n cheerful version:[insert the cheerful version here])'
def get_completion(prompt,temperature=1.0):
    client=genai.Client(api_key='AQ.Ab8RN6JJUbTsbffcKPXqypxO2nkO2Vi2-CsK8-RXU7a_hzPNuw')
    response=client.models.generate_content(model='gemini-3.8-flash',contents=prompt,config=types.GenerateContentConfig(temperature=temperature))
    print(response.text)
def token_count():
    client=genai.Client(api_key='AQ.Ab8RN6JJUbTsbffcKPXqypxO2nkO2Vi2-CsK8-RXU7a_hzPNuw')
    number=client.models.count_tokens(model='gemini-3.8-flash',contents=prompt2)
    print(number.total_tokens)

get_completion(prompt2)
token_count()