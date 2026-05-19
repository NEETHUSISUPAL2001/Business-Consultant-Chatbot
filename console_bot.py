# console_bot.py

from gpt4all import GPT4All
import datetime
import time

model_name = "mistral-7b-openorca.Q4_0.gguf"
model = GPT4All(model_name)

def get_time_based_greeting():
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        return "Good morning! How can I assist you today?"
    elif 12 <= hour < 17:
        return "Good afternoon! How can I help you?"
    elif 17 <= hour < 21:
        return "Good evening! What can I do for you?"
    else:
        return "Hello! How can I help you tonight?"

def main():
    print("🧠 FundWise Assistant - AI Chatbot (Local Only)")
    print("Type 'exit' to quit\n")
    print("Bot:", get_time_based_greeting())

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            print("Bot: Goodbye! 👋")
            break

        print("Bot is typing...", end="\r")
        time.sleep(0.5)

        try:
            response = model.generate(user_input, max_tokens=250, temp=0.7)
            print("Bot:", response.strip())
        except Exception as e:
            print("Bot: Sorry, something went wrong while thinking.")
            print("Error:", e)

if __name__ == "__main__":
    main()
