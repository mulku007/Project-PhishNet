import torch
import joblib
from transformers import BertTokenizer
from model_definition import PhishNetModel
from feature_extraction import extract_features

NUM_FEATURES = 8

tokenizer = BertTokenizer.from_pretrained("model/tokenizer")
scaler = joblib.load("model/scaler.pkl")

model = PhishNetModel(num_features=NUM_FEATURES)
model.load_state_dict(torch.load("model/phishnet_model.pt", map_location="cpu"))
model.eval()


def prepare_input(url: str):
    text_inputs = tokenizer(
        url,
        padding="max_length",
        truncation=True,
        max_length=128,
        return_tensors="pt"
    )

    features = extract_features(url)
    features = scaler.transform([features])      # (1, 8)
    features = torch.tensor(features, dtype=torch.float32)

    return text_inputs, features


import math

def predict_url(url: str):
    text_inputs, features = prepare_input(url)

    with torch.no_grad():
        logits = model(
            input_ids=text_inputs["input_ids"],
            attention_mask=text_inputs["attention_mask"],
            features=features
        )

        prob = torch.sigmoid(logits).item()

    # 🔒 Sécurité absolue
    if prob is None or math.isnan(prob) or math.isinf(prob):
        prob = 0.0

    label = "phishing" if prob > 0.5 else "legitimate"
    return label, float(prob)
