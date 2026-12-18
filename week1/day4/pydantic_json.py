import os
import pathlib
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel



load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key nhi hai")

client = Groq(api_key=my_api_key)

class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema = Ticket.model_json_schema()
response_format ={
    "type":"json_object"

}

system_prompt =f"""
Extract the personal information from the ticket strictly based on this schema and give me a json output. {schema}
"""

model = "openai/gpt-oss-120b"
role = "user"
ticket = "Hello my name is saurabh. I have an iphone which is not working at all. My address is delhi. My email is abc@gmail.com. My. contact is 85111 "

prompt = f"""
This ia the customer ticket. Please extract the perdonal information from this {ticket}
"""

messages = [
    {"role": "system", "content": system_prompt},  # instructions + schema
    {"role": "user", "content": prompt},           # the ticket
]

response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
raw = response.choices[0].message.content
print(raw)
ticket_obj = Ticket.model_validate_json(raw)  # checks fields and types
print(ticket_obj)