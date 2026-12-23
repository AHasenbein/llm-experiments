from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
openrouter_key = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(base_url="https://openrouter.ai/api/v1",api_key=openrouter_key)
first_chat = client.chat.completions.create(model="openrouter/auto",messages=[{"role":"user","content":"hi this is my first AI interaction"}])
print(first_chat.choices[0].message.content)