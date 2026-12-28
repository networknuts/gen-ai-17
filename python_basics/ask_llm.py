import requests
import os 
from dotenv import load_dotenv 
import json 

# READ THE .ENV FILE
load_dotenv()

def ask_llm(query):
    MY_OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_URL = "https://api.openai.com/v1/responses"
    OPENAI_HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {MY_OPENAI_API_KEY}"
    }
    OPENAI_DATA = {
    "model": "gpt-6-luna",
    "input": query
    }
    response = requests.post(OPENAI_URL,data=json.dumps(OPENAI_DATA),headers=OPENAI_HEADERS)
    return response.json()['output'][1]['content'][0]['text']