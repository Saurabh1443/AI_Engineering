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
content1 = "Hi"
content2 = "Write a 1000 word essay on Machine Learning"
content3 = "Explain time travel in detail"

contents = [content1, content2, content3]

for content in contents:
    message = {
        "role":role,
        "content": content
    }
    messages = [message]

    response = client.chat.completions.create(model=model, messages=messages, max_completion_tokens=50)
    usage = response.usage
    choice = response.choices[0]
    print(
        f"Prompt: {content} ---> prompt_tokens: {usage.prompt_tokens} "
        f"completion_tokens: {usage.completion_tokens} "
        f"total_tokens: {usage.total_tokens} "
        f"finish_reason: {choice.finish_reason}"
    )
    #print(response.choices[0].message.content)