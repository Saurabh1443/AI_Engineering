import os
import pathlib
from dotenv import load_dotenv
from groq import Groq


load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key nhi hai")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
content = "What's today's gold rate for 22 K in sitamarhi bihar"

message = {
    "role":role,
    "content": content
}
messages = [message]

response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)