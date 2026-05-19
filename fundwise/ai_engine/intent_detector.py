from .transformer_models.bert_classifier import predict_intent_bert
from .transformer_models.sentence_bert import semantic_intent_match
from .analytics import log_intent_confidence, tfidf_match_intent

def detect_intent(user_input):
    # Step 1: BERT classifier
    intent, confidence = predict_intent_bert(user_input)
    log_intent_confidence(user_input, intent, confidence)

    if confidence >= 0.7:
        return intent

    # Step 2: Sentence-BERT fallback
    intent_sbert = semantic_intent_match(user_input)
    if intent_sbert:
        return intent_sbert

    # Step 3: TF-IDF fallback
    return tfidf_match_intent(user_input)
