from openai import OpenAI
import subprocess
import sys
#MODELFAM = qwen3:4b-instruct
MODEL = "qwen3:4b-instruct"
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

system_command = [{"role": "system", "content": ""}]
message_list = system_command.copy()

while True:
    current_message = input("text: ")
    if current_message == "quit":
        break
    if current_message == "clear":
        message_list = system_command.copy()
        continue

    message_list.append({"role": "user", "content": current_message})

    current_output = client.chat.completions.create(model=MODEL, messages=message_list)
    response = current_output.choices[0].message.content
    if response.__contains__("```"):
        try:
            begin_position= response.find("```")
            start_code = response.find("\n",begin_position+3)
            end_code = response.find("```",start_code)
            print(response[start_code:end_code])

            code_block = response[start_code:end_code]
            go_ahead = input("would you like to run this code?")
            if go_ahead == "yes":
                code_list = [sys.executable,"-c",code_block]
                subprocess.run(code_list)
        except:
            print("error")
            
    message_list.append({"role": "assistant", "content": response})
    print("\033[92m" + repr(response) + "\033[0m")