import torch
import torch.nn as nn
from transformers import BertTokenizer, BertModel
from torch.optim import AdamW  # ✅ Corrected import
from torch.utils.data import Dataset, DataLoader
import os



# Define the path to save the trained model
MODEL_PATH = "fundwise/ai_engine/transformer_models/bert_intent_model.pt"

# Dummy dataset
INTENT_DATA = [
    ("How to get seed funding?", "funding_query"),
    ("Tell me about investors.", "investor_query"),
    ("Show me startup growth stats", "analytics_request"),
    ("Hello there!", "greeting"),
    ("Bye for now", "goodbye"),
    ("What’s your name?", "bot_info"),
    ("I need series A funding.", "funding_query"),
    ("Give me funding suggestions", "funding_query"),
    ("Can you help me?", "general_help"),
    ("Show analytics for startups", "analytics_request"),
]

INTENT_LABELS = list(set([label for _, label in INTENT_DATA]))
LABEL2ID = {label: idx for idx, label in enumerate(INTENT_LABELS)}
ID2LABEL = {idx: label for label, idx in LABEL2ID.items()}

class IntentDataset(Dataset):
    def __init__(self, data, tokenizer, max_len=32):
        self.data = data
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        text, label = self.data[idx]
        enc = self.tokenizer.encode_plus(
            text,
            add_special_tokens=True,
            max_length=self.max_len,
            padding='max_length',
            truncation=True,
            return_attention_mask=True,
            return_tensors='pt'
        )
        input_ids = enc['input_ids'].squeeze()
        attention_mask = enc['attention_mask'].squeeze()
        label_id = LABEL2ID[label]
        return input_ids, attention_mask, torch.tensor(label_id)

class BERTClassifier(nn.Module):
    def __init__(self, num_classes):
        super(BERTClassifier, self).__init__()
        self.bert = BertModel.from_pretrained("bert-base-uncased")
        self.dropout = nn.Dropout(0.3)
        self.classifier = nn.Linear(self.bert.config.hidden_size, num_classes)

    def forward(self, input_ids, attention_mask):
        output = self.bert(input_ids=input_ids, attention_mask=attention_mask)
        cls_output = output.last_hidden_state[:, 0, :]
        cls_output = self.dropout(cls_output)
        return self.classifier(cls_output)

def train_and_save():
    tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
    dataset = IntentDataset(INTENT_DATA, tokenizer)
    dataloader = DataLoader(dataset, batch_size=4, shuffle=True)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = BERTClassifier(num_classes=len(LABEL2ID)).to(device)

    optimizer = AdamW(model.parameters(), lr=2e-5)
    criterion = nn.CrossEntropyLoss()

    model.train()
    for epoch in range(5):
        total_loss = 0
        for input_ids, attention_mask, labels in dataloader:
            input_ids, attention_mask, labels = input_ids.to(device), attention_mask.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(input_ids, attention_mask)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
        print(f"Epoch {epoch+1} Loss: {total_loss:.4f}")

    torch.save(model.state_dict(), MODEL_PATH)
    print(f"✅ BERT model saved to {MODEL_PATH}")

# Optional inference wrapper
def predict_intent(text, model, tokenizer, device='cpu'):
    model.eval()
    enc = tokenizer.encode_plus(
        text,
        add_special_tokens=True,
        max_length=32,
        padding='max_length',
        truncation=True,
        return_attention_mask=True,
        return_tensors='pt'
    )
    input_ids = enc['input_ids'].to(device)
    attention_mask = enc['attention_mask'].to(device)
    with torch.no_grad():
        output = model(input_ids, attention_mask)
        predicted = torch.argmax(output, dim=1).item()
        return ID2LABEL[predicted]

if __name__ == "__main__":
    train_and_save()
# Wrapper used in intent_detector.py
def predict_intent_bert(text: str):
    """ Loads the trained model (if not already loaded) and predicts intent. Returns (predicted_label, confidence_score) """
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
    model = BERTClassifier(num_classes=len(LABEL2ID))
    model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
    model.to(device)
    model.eval()
    enc = tokenizer.encode_plus(
        text,
        add_special_tokens=True,
        max_length=32,
        padding='max_length',
        truncation=True,
        return_attention_mask=True,
        return_tensors='pt'
    )
    input_ids = enc['input_ids'].to(device)
    attention_mask = enc['attention_mask'].to(device)
    with torch.no_grad():
        outputs = model(input_ids, attention_mask)
        probs = torch.softmax(outputs, dim=1)
        confidence, predicted = torch.max(probs, dim=1)
        label = ID2LABEL[predicted.item()]
        return label, confidence.item()
