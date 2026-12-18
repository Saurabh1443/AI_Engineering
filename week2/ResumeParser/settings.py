from dotenv import load_dotenv
from groq import Groq
from pathlib import Path
import os

BASE_DIR = Path(__file__).parent


load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key nhi hai")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"
response_format ={
    "type":"json_object"
}