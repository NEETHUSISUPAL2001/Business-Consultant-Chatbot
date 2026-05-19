from fundwise.ai_engine.responder import generate_bot_reply

def test_bot():
    test_inputs = [
        "Hi there!",
        "Can you help me?",
        "Tell me about yourself",
        "Thanks a lot!",
        "What are some edtech startups funded recently?",
        "Has Zomato raised any funding?",
        "What's the latest fintech funding news?",
        "Give me investment details in health sector"
    ]

    for input_text in test_inputs:
        print(f"\n🧑 User: {input_text}")
        bot_response = generate_bot_reply(input_text)
        print(f"🤖 Bot: {bot_response}")

if __name__ == "__main__":
    test_bot()
