import json
import random

from preprocess import clean_text
from retrieval import RetrievalBot

with open("data/intents.json") as f:
    intents = json.load(f)

retrieval_bot = RetrievalBot(
    "data/knowledge.json"
)


def detect_intent(user_input):

    user_input = clean_text(user_input)

    for intent in intents["intents"]:

        for pattern in intent["patterns"]:

            if pattern in user_input:
                return intent

    return None


print("=== Simple Chat AI ===")
print("Type quit to exit\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "quit":

        print("Bot: Goodbye!")
        break

    intent = detect_intent(
        user_input
    )

    if intent:

        response = random.choice(
            intent["responses"]
        )

        print("Bot:", response)

        continue

    answer = retrieval_bot.get_response(
        user_input
    )

    if answer:

        print("Bot:", answer)

        continue

    print(
        "Bot: Sorry, I don't know about that yet."
    )