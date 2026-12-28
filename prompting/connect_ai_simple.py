from dotenv import load_dotenv
from openai import OpenAI 

# STEP 1: LOAD THE .ENV FILE
load_dotenv()

# STEP 2: MAKE THE LLM REQUEST
client = OpenAI()
response = client.responses.create(
    model="gpt-6-luna",
    input="what is the capital of USA?"
)

# STEP 3: PRINT OUTPUT
print(response.output_text)