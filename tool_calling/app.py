import requests
from dotenv import load_dotenv
from openai import OpenAI 
import os 
import json 

# SETUP THE ENVIRONMENT
load_dotenv()
client = OpenAI()

f = open("getweather_description.txt","r")
weather_tool_description = f.read()
f.close()

# CREATE THE TOOL / FUNCTION
def get_weather(zipcode):
    countrycode = "in"
    openweathermap_api_key = os.getenv("OPENWEATHERMAP_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?zip={zipcode},{countrycode}&appid={openweathermap_api_key}"
    response = requests.get(url)
    result = response.json()
    return result 

# TOOL SCHEMA / TOOL BLUEPRINT
openai_tools = [
    {
        "type": "function",
        "name": "get_weather",
        "strict": False,
        "description": weather_tool_description,
        "parameters": {
            "type": "object",
            "properties": {
                "zipcode": {
                    "type": "string",
                    "description": "The zipcode of the location to get the weather of."
                },
            },
            "required": ["zipcode"],
            "additionalProperties": False,
        },
    },
]

# ASK CUSTOMER FOR QUERY AND MAKE FIRST LLM CALL
human_query = input("Enter query: ")

first_response = client.responses.create(
    model="gpt-6-luna",
    input=human_query,
    tools=openai_tools
)

# LOGIC TO EXECUTE THE TOOL 
tool_output = []

for item in first_response.output:
    if item.type == "function_call":
        arguments = json.loads(item.arguments)
        if item.name == "get_weather":
            result = get_weather(arguments['zipcode'])
            print("="*25,"RAW FUNCTION OUTPUT","="*25)
            print(result)

        tool_output.append({
            "type": "function_call_output",
            "call_id": item.call_id,
            "output": json.dumps({"result": result})
        })
        # SECOND LLM CALL
        second_response = client.responses.create(
            model="gpt-6-luna",
            input=tool_output,
            previous_response_id=first_response.id
        )
        print("="*25,"AI ENHANCED OUTPUT","="*25)
        print(second_response.output_text)
    else:
        print(first_response.output_text)