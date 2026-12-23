import subprocess
import sys

from openai import APIConnectionError, OpenAI
MODEL = "llama3.2:latest"
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

try:
    installed = [m.id for m in client.models.list()]
except APIConnectionError:
    sys.exit("Ollama isn't running. Start it with:  open -a Ollama")

print("You are now talking with a local LLM, type quit to quit")
message_list = []
while True:
    current_message = input("text: ")
    if current_message == "quit":
        break

    message_list.append({"role": "user", "content": current_message})
    
    current_output = client.chat.completions.create(model=MODEL, messages=message_list)
    message_list.append({"role": "assistant", "content": current_output.choices[0].message.content})
    print("\033[92m"+ current_output.choices[0].message.content+ "\033[0m")