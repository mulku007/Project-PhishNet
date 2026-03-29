import torch
import torch.nn as nn
from transformers.models.bert.modeling_bert import BertModel


class PhishNetModel(nn.Module):
    def __init__(self, num_features):
        super().__init__()

        self.bert = BertModel.from_pretrained(
            "bert-base-multilingual-cased"
        )

        # MLP pour les features tabulaires
        self.feature_net = nn.Sequential(
            nn.Linear(num_features, 64),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(64, 64),
            nn.ReLU()
        )

        self.fc = nn.Linear(
            self.bert.config.hidden_size + 64,
            1
        )

        self.dropout = nn.Dropout(0.3)

    def forward(self, input_ids, attention_mask, features):
        bert_out = self.bert(
            input_ids=input_ids,
            attention_mask=attention_mask
        )

        cls_embedding = bert_out.last_hidden_state[:, 0, :]  # (batch, 768)

        feat_embedding = self.feature_net(features)         # (batch, 64)

        combined = torch.cat((cls_embedding, feat_embedding), dim=1)
        combined = self.dropout(combined)

        return self.fc(combined).squeeze()
