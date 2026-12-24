import requests
import os 
from dotenv import load_dotenv 
import json 

# STEP 1: READ THE .ENV FILE
load_dotenv()

# STEP 2: ASK FOR CUSTOMER QUERY
human_query = input("Enter Query: ")

# STEP 3: DECLARE THE API KEY
MY_OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# STEP 4: DECLARE OPENAI URL
OPENAI_URL = "https://api.openai.com/v1/responses"

# STEP 5: DECLARE HEADERS
OPENAI_HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {MY_OPENAI_API_KEY}"
}

# STEP 7: DECLARE DATA
OPENAI_DATA = {
    "model": "gpt-6-luna",
    "input": human_query
}

# STEP 8: MAKING THE HTTP POST REQUEST
response = requests.post(OPENAI_URL,data=json.dumps(OPENAI_DATA),headers=OPENAI_HEADERS)
print(response.json())