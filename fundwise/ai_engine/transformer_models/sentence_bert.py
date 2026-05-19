from sentence_transformers import SentenceTransformer, util

# You can use a light-weight Sentence-BERT model
sbert_model = SentenceTransformer("all-MiniLM-L6-v2")

intent_examples = {
    "funding_query": [
        "how to raise money", "need funding", "startup funding amount", "get seed capital"
    ],
    "investor_query": [
        "who are the investors", "investor details", "tell me about vc", "angel investors list"
    ],
    "analytics_request": [
        "show analytics", "startup insights", "statistics", "show charts"
    ],
    "greeting": [
        "hello", "hi there", "hey", "good morning"
    ],
    "goodbye": [
        "bye", "see you later", "good night", "exit"
    ],
    "bot_info": [
        "who are you", "tell me about yourself", "what is your name", "are you a bot"
    ],
    "general_help": [
        "help me", "can you assist", "what can you do", "need support"
    ]
}

# Prepare flat list
intent_labels = list(intent_examples.keys())

def semantic_intent_match(message: str, threshold: float = 0.6) -> str:
    """
    Match user input to predefined intents using Sentence-BERT similarity.
    Returns best matching intent or None.
    """
    message_embedding = sbert_model.encode(message, convert_to_tensor=True)

    best_score = 0.0
    best_intent = None

    for intent, examples in intent_examples.items():
        example_embeddings = sbert_model.encode(examples, convert_to_tensor=True)
        similarity = util.pytorch_cos_sim(message_embedding, example_embeddings)
        max_sim = similarity.max().item()

        if max_sim > best_score:
            best_score = max_sim
            best_intent = intent

    return best_intent if best_score >= threshold else None
