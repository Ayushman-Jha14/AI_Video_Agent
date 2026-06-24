import ai_client
print("===================================================")
print("          AI VIDEO AGENT STARTED")
print("===================================================")

prompt = input("enter your video idea: ")

response = ai_client.ask_ai(prompt)
print(response)