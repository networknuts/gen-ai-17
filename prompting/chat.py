from dotenv import load_dotenv
from openai import OpenAI 

# STEP 1: LOAD THE .ENV FILE
load_dotenv()
human_query = input("Enter query: ")

f = open("simple_instructions.txt","r")
system_instructions = f.read()
f.close()

# STEP 2: MAKE THE LLM REQUEST
client = OpenAI()
response = client.responses.create(
    model="gpt-6-luna",
    #instructions=system_instructions,
    input=human_query
)

# STEP 3: PRINT OUTPUT
print(response.output_text)