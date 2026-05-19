from ..db.mongo import get_chat_logs_collection

def log_chat(user_input, bot_response):
    logs = get_chat_logs_collection()
    logs.insert_one({
        "user": user_input,
        "bot": bot_response
    })

def log_intent_confidence(user_input, intent, confidence):
    logs = get_chat_logs_collection()
    logs.insert_one({
        "type": "intent_check",
        "user_input": user_input,
        "intent": intent,
        "confidence": confidence
    })

# TF-IDF fallback (simple static match)
INTENT_KEYWORDS = {
    "greeting": ["hi", "hello", "hey"],
    "general_help": ["help", "assist", "support"],
    "about_bot": ["who are you", "what can you do"],
    "thank_you": ["thanks", "thank you"]
}

def tfidf_match_intent(text):
    text = text.lower()
    for intent, keywords in INTENT_KEYWORDS.items():
        if any(kw in text for kw in keywords):
            return intent
    return "unknown"
