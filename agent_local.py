from openai import OpenAI

MODEL = "llama3.2:1b"
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

system_command = [{"role": "system", "content": "When a user asks for multiplication respond only with CALC: number1*number2 , example: user:whats 10 times 7 you: CALC: 10*7. DO NOT ADD ANY = or answer. simply CALC: x*y"}]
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
    if response.__contains__("CALC"):
        try:
            start_position = response.find("CALC")
            asterisk_location = response.find("*")
            num1 = float(response[5:asterisk_location])
            num2 = float(response[asterisk_location+1:])
            response = str(num1*num2)
        except:
            print("error")
            


        

    message_list.append({"role": "assistant", "content": response})
    print("\033[92m" + response + "\033[0m")