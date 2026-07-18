import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()
groq_api_key = os.getenv('GROQ_API_KEY')

if not groq_api_key:
    raise ValueError('Groq Api Key not found!')

client = Groq(api_key=groq_api_key)

model = "llama-3.3-70b-versatile"

role = "user"


#Structure the response received from LLM
class Ticket(BaseModel):
    name: str
    email: str
    address: str

schema = Ticket.model_json_schema()

response_format = {
    "type": "json_object"
}

system_prompt=f"""
Extract the personal information strictly based on this json schema : {schema}"""

system_message={
    "role":"system",
    "content": system_prompt
}

text = "Hello, my name is Akhand. I have bought an iPhone 15 Pro Max. This is not working at all. My address is Delhi, India. My email is abc@gmail.com. My contact number is 9876543210. Please help me to resolve this issue."

prompt = f"""
You are a customer support agent. You have to extract the personale information from the given text:{text}"""

user_message = {"role": role, "content": prompt}

messages = [system_message, user_message]

response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)

answer = response.choices[0].message.content

# print(answer)

import json

raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

print(ticket.name)
print(ticket.address)
print(ticket.email)