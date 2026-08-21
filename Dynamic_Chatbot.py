import random
from datetime import datetime

# Store chatbot responses
responses = {
    "greeting": [
        "Hello!",
        "Hi there!",
        "Hey! How can I help you?",
        "Nice to meet you!"
    ],

    "how_are_you": [
        "I'm doing great!",
        "I'm good, thanks!",
        "I'm fine! How about you?"
    ],

    "ai": [
        "AI stands for Artificial Intelligence.",
        "Artificial Intelligence allows computers to learn, solve problems and make decisions."
    ],

    "identity": [
        "I'm a simple Python chatbot.",
        "I'm your virtual chatbot assistant!"
    ],

    "bye": [
        "Goodbye!",
        "See you later!",
        "Bye! Take care!"
    ]
}

# Different words/phrases for each topic
keywords = {
    "greeting": ["hello", "hi", "hey", "namaste"],
    "how_are_you": ["how are you", "how are u", "how r u"],
    "ai": ["what is ai", "what is artificial intelligence", "define ai"],
    "identity": ["who are you", "what are you", "your name"],
    "bye": ["bye", "goodbye", "see you"]
}

# Variable to remember user's name
user_name = None

print("Bot: Hello! I am your chatbot.")
print("Bot: You can ask me things like 'What is AI?', 'What time is it?'")
print("Bot: You can also tell me your name.")
print("Bot: Type 'bye' to exit.")

while True:

    user = input("\nYou: ").lower().strip()

    # Exit
    if user == "bye" or user == "goodbye":
        print("Bot:", random.choice(responses["bye"]))
        break

    # Remember user's name
    if user.startswith("my name is"):
        user_name = user.replace("my name is", "").strip()

        if user_name:
            print("Bot: Nice to meet you,", user_name.title() + "!")
        else:
            print("Bot: I didn't catch your name.")

        continue

    # Ask chatbot for user's name
    if "what is my name" in user or "do you know my name" in user:

        if user_name:
            print("Bot: Your name is", user_name.title() + ".")
        else:
            print("Bot: You haven't told me your name yet.")

        continue

    # Time
    if "time" in user:
        current_time = datetime.now().strftime("%I:%M %p")
        print("Bot: The current time is", current_time)
        continue

    # Date
    if "date" in user or "today" in user:
        current_date = datetime.now().strftime("%A, %d %B %Y")
        print("Bot: Today is", current_date)
        continue

    # Simple calculator
    if user.startswith("calculate"):
        expression = user.replace("calculate", "").strip()

        try:
            answer = eval(expression)
            print("Bot:", answer)
        except:
            print("Bot: Sorry, I couldn't calculate that.")

        continue

    # Search for keywords
    found = False

    for category, words in keywords.items():

        for word in words:

            if word in user:
                print("Bot:", random.choice(responses[category]))
                found = True
                break

        if found:
            break

    # Unknown question
    if not found:
        print("Bot: I don't understand that yet.")
        print("Bot: You can teach me by typing:")
        print("Bot: learn: question = answer")

        # Learning feature
        if user.startswith("learn:"):

            data = user.replace("learn:", "").strip()

            if "=" in data:

                question, answer = data.split("=", 1)

                question = question.strip()
                answer = answer.strip()

                responses[question] = [answer]

                print("Bot: Thank you! I learned something new.")

            else:
                print("Bot: Please use this format:")
                print("Bot: learn: question = answer")