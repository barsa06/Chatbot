import json
import random

try:
    with open("responses.json", "r") as file:
        responses= json.load(file)
except FileNotFoundError:
    print("File not found.")
except json.JSONDecodeError:
    print("Invalid JSON format.")

while True:
    user = input("You: ").lower()
    if user == "bye":
        print("Bot:", random.choice(responses["bye"]))
        break
    found = False
    
    for key in responses:
        if key in user:
            print("Bot:", random.choice(responses[key]))
            found = True
            break

    if not found:
        print("Bot: I don't understand that yet.")