"""from gpt4all import GPT4All
import os
os.environ["LLAMA_CUBLAS"] = "0"

model = GPT4All("mistral-7b-openorca.Q4_0.gguf", allow_download=False)
def query_llm(user_input):
    prompt = f"You are FundWise, an AI assistant. Answer this like a human:\nUser: {user_input}\nBot:"
    response = model.generate(prompt, max_tokens=200)
    return response.strip()"""
def query_llm(prompt: str) -> str:
    from gpt4all import GPT4All

    model = GPT4All("mistral-7b-openorca.Q4_0.gguf")  # Adjust your model name
    with model.chat_session():
        reply = model.generate(prompt=prompt, max_tokens=150)
    return reply.strip()
