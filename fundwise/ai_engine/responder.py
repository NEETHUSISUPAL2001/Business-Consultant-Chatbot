from datetime import datetime
from .intent_detector import detect_intent
from .analytics import log_chat
from .recommender import fetch_mongo_response
from .llm_interface import query_llm

chat_history = []
previous_qna = {}  # Stores question → answer pairs

def get_greeting():
    hour = datetime.now().hour
    if 5 <= hour < 12:
        return "Good morning! "
    elif 12 <= hour < 18:
        return "Good afternoon! "
    elif 18 <= hour < 22:
        return "Good evening! "
    else:
        return "Hello there! "

def update_history(user, bot):
    chat_history.append({"user": user, "bot": bot})
    if len(chat_history) > 10:
        chat_history.pop(0)

def get_context():
    return " ".join([f"{pair['user']} {pair['bot']}" for pair in chat_history])

def sanitize_response(response):
    if "\n" in response:
        response = response.strip()
    if response.count("1.") > 1:
        parts = response.split("1.")
        response = "1." + parts[-1]
    return response.strip()

def generate_bot_reply(user_input):
    try:
        clean_input = user_input.strip().lower()

        # 🔁 1. Repeat check: give same answer immediately
        if clean_input in previous_qna:
            return previous_qna[clean_input]

        # 🧠 2. Intent + context
        intent = detect_intent(user_input)
        context = get_context()

        # 📡 3. MongoDB first
        mongo_response = fetch_mongo_response(user_input)
        if mongo_response:
            final_response = sanitize_response(mongo_response)
            update_history(user_input, final_response)
            log_chat(user_input, final_response)
            previous_qna[clean_input] = final_response
            return final_response

        # 🙋‍♂️ 4. Greeting handler
        # 🙋‍♂️ 4. Greeting handler (only respond with greeting if it's a short greeting)
        if intent == "greeting" and len(user_input.split()) <= 3:
           greeting = get_greeting()
           update_history(user_input, greeting)
           log_chat(user_input, greeting)
           previous_qna[clean_input] = greeting
           return greeting

        # 🤖 5. LLM fallback
        llm_response = query_llm(user_input)
        clean_response = sanitize_response(llm_response)

        # 🔽 Summarize to key points
        lines = clean_response.split("\n")
        points = [line.strip("-•1234567890. ").strip() for line in lines if line.strip()]
        points = [pt for pt in points if pt]  # remove blanks
        top_points = points[:3] if points else [clean_response]  # ⬅️ Now only top 3 bullet points
  # fallback if nothing extracted

        final_response = "\n".join([f"• {pt}" for pt in top_points])
        update_history(user_input, final_response)
        log_chat(user_input, final_response)
        previous_qna[clean_input] = final_response
        return final_response

    except Exception as e:
        print(f"[Responder Error] {e}")
        fallback = "Sorry, something went wrong. Please try again later."
        previous_qna[clean_input] = fallback
        log_chat(user_input, fallback)
        return fallback
