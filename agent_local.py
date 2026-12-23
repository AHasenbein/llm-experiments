import subprocess
import sys

from openai import APIConnectionError, OpenAI
MODEL = "llama3.2:latest"
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

try:
    installed = [m.id for m in client.models.list()]
except APIConnectionError:
    sys.exit("Ollama isn't running. Start it with:  open -a Ollama")

message_list = []

message_list.append({"role": "system", "content": "When a user asks for multiplication respond only with CALC: number1*number2 , example: user:whats 10 tims 7 you: CALC: 10*7"})

while True:
    current_message = input("text: ")
    if current_message == "quit":
        break

    message_list.append({"role": "user", "content": current_message})
    
    current_output = client.chat.completions.create(model=MODEL, messages=message_list)
    response = str(current_output.choices[0].message.content)
    if response[0:4] == "CALC":
        asterisk_location = response.find("*")
        num1 = int(response[6:asterisk_location])
        num2 = int(response[asterisk_location+1:len(response)])
        response = str(num1*num2)
    

    message_list.append({"role": "assistant", "content": response})
    print("\033[92m"+ response + "\033[0m")