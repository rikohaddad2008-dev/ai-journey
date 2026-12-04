from google import genai
from google.genai import types #ADDED
import os
from dotenv import load_dotenv
CYAN = "\033[96m"
RESET = "\033[0m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MAX_CONVERSATION_TOKENS=1000  # ADDED
chat=client.chats.create(model='gemini-3.8-flash',config=types.GenerateContentConfig(system_instruction='You are a friendly co-worker,Keep answers short.'))
while True:
    print('chat with AI(type break to stop the conversation)')
    print(f"{CYAN}{'-' * 50}{RESET}")
    prompt=input(f'enter prompt:{YELLOW}')
    print(RESET, end="")
    print(f"{CYAN}{'-' * 50}{RESET}")
    if prompt=='break':
        break
    response=chat.send_message(prompt)
    token_input=response.usage_metadata.prompt_token_count
    token_output=response.usage_metadata.candidates_token_count
    print(f'{GREEN}{response.text}{RESET}')
    print('token input:',token_input)
    print('token_output:',token_output)
    input_price=0.75
    output_price=3.75
    input_cost=token_input*input_price/1000000
    output_cost=token_output*output_price/1000000
    print(f'input cost:{input_cost}$  output cost:{output_cost}$')
    if token_input+token_output>=MAX_CONVERSATION_TOKENS:  # ADDED
        print('Token limit reached. Ending chat.')  # ADDED
        break  # ADDED