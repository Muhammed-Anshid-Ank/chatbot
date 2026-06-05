from core.database import Database
from core.retrieval import RetrievalBot
from core.memory import Memory
from core.context import ContextResolver

db = Database("data/knowledge.db")

knowledge = db.get_all_knowledge()

bot = RetrievalBot(knowledge)

memory = Memory()

resolver = ContextResolver()


print("\n=== Chat AI V2 ===")

print("Type quit to exit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        break

    query = resolver.resolve(user_input, memory.get_topic())

    result = bot.search(query)

    if result:
        print(f"Bot: {result['answer']}")

        memory.set_topic(result["topic"])

        memory.add_history(user_input, result["answer"])

    else:
        print("Bot: I don't know that.")

        teach = input("Teach me? (y/n): ")

        if teach.lower() == "y":
            topic = input("Topic: ")

            answer = input("Answer: ")

            db.add_knowledge(topic, user_input, answer)

            bot.reload(db.get_all_knowledge())

            print("Bot: Learned successfully.")
