import dotenv
import os
from google import genai
dotenv.load_dotenv()
from google.genai import types
#
question='5x+18=30,find x.'
student_answer='x=2'
promt1=f'we have a question:{question} and the answer of a student:{student_answer},first solve the question and show your work then compare your answer to the answer of the student.use the format inside the double quotations "question={question}\n answer of student={student_answer} \n AI answer=[insert your work and show your answer here]\n [add here a comparison between you answer and the students answer and why you think yours is the correct one]"'
#
text='seals are carnivorous marine mammals belonging to the pinniped group. They are divided into true (earless) seals and eared seals (like sea lions and fur seals). Known for their streamlined, round bodies and fin-shaped flippers, seals are graceful swimmers adapted to cold ocean waters. They stay warm thanks to a thick layer of fat called blubber. Most seals eat fish, squid, and crustaceans, though some species like the leopard seal also hunt penguins or other seabirds'
prompt2=f'translate {text} into french as step one,in step 2 chnage the tone of {text} so it is more cheerful as the targeted audience is children and also use more simple language.do steps 1 and 2 in the format that is inside the brackets(Translation:[insert the translation here]\n cheerful version:[insert the cheerful version here])'
#
prompt3=f'my name is Rakan'
prompt4=f'what is my name'
t1=f'1 explain Platos cave in one paragraph.'
t2=f'2give me code in python for comparing 3 random numbers input by the user  and sorting them form smallest to largest.'
t3=f'3.The Puzzle: You approach two identical doors. One leads to safety, and the other leads to danger. Guarding the doors are two identical twins. One twin always tells the truth, and the other always lies. You do not know which twin is which, and you do not know which door leads where.You are allowed to ask one question to one twin to figure out which door leads to safety. What exact question should you ask?'
t4=f'4 Give me 5 study tips as a JSON list.'
t5=f'5 What is the latest version of Python?'
prompt5=f'answer these five questions {t1} {t2} {t3} {t4} {t5}'



#                         temp is how out off the box you want the response to be 0=strict 1=< more creative 
def get_completion(prompt,temperature=1.0):
    client=genai.Client(api_key='AQ.Ab8RN6JJUbTsbffcKPXqypxO2nkO2Vi2-CsK8-RXU7a_hzPNuw')
    response=client.models.generate_content(model='gemini-3.8-flash',contents=prompt,config=types.GenerateContentConfig(temperature=temperature))
    return response.text
# token counter
def token_count():
    client=genai.Client(api_key='AQ.Ab8RN6JJUbTsbffcKPXqypxO2nkO2Vi2-CsK8-RXU7a_hzPNuw')
    number=client.models.count_tokens(model='gemini-3.8-flash',contents=prompt5)
    print(number.total_tokens)
#---------------lesson8/history--------------------------------
pirate="you are a friendly pirate who answers in 2 or 3 sentences"
history=''
def chat_turn(user_msg):
    global history
    history += f"User: {user_msg}\n"        # write the user's line on the paper
    reply = get_completion(history)             # send the WHOLE paper
    history += f"AI: {reply}\n"  
    print(f"AI: {reply}\n")
   # write the AI's line on the paper
#chat_turn(prompt3)
#chat_turn(prompt4)
#chat_turn('my favorite color is blue')
#chat_turn('i am 20 years old')
#chat_turn('do you remember my favorite color')
get_completion(prompt5)
token_count()

