def fetch_mongo_response(user_input, top_k=3):
    from ..db.mongo import get_funding_collection
    from .transformer_models.sentence_bert import semantic_intent_match

    collection = get_funding_collection()
    all_docs = list(collection.find({}, {"_id": 0, "query": 1, "answer": 1}))

    if not all_docs:
        return None

    queries = [doc["query"] for doc in all_docs]
    scores = semantic_intent_match(user_input, queries)

    top_idx = scores.argmax()
    top_score = scores[top_idx]

    if top_score >= 0.65:
        return all_docs[top_idx]["answer"]

    return None
