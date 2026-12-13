"""Adaptive Multi-Scale Spatio-Temporal Attention Network (AM-STTN)."""

import torch
import torch.nn as nn


class TemporalAttention(nn.Module):
    def __init__(self, input_dim=5, hidden_dim=32):
        super().__init__()
        self.encoder = nn.Linear(input_dim, hidden_dim)
        self.query = nn.Linear(hidden_dim, hidden_dim)
        self.key = nn.Linear(hidden_dim, hidden_dim)

    def forward(self, sequence, mask):
        encoded = torch.relu(self.encoder(sequence))
        query = self.query(encoded.mean(dim=1))
        keys = self.key(encoded)
        logits = torch.bmm(keys, query.unsqueeze(-1)).squeeze(-1)
        logits = logits.masked_fill(~mask, -1e9)
        weights = torch.softmax(logits, dim=1)
        context = torch.bmm(weights.unsqueeze(1), encoded).squeeze(1)
        return context, weights


class AdaptiveSpatialAggregation(nn.Module):
    def __init__(self, scale_dim=4, hidden_dim=16):
        super().__init__()
        self.score = nn.Sequential(
            nn.Linear(scale_dim, hidden_dim),
            nn.Tanh(),
            nn.Linear(hidden_dim, 1),
        )

    def forward(self, local_features, broad_features):
        scales = torch.stack([local_features, broad_features], dim=1)
        weights = torch.softmax(self.score(scales).squeeze(-1), dim=1)
        context = torch.bmm(weights.unsqueeze(1), scales).squeeze(1)
        return context, weights


class ImprovedSTTN(nn.Module):
    def __init__(self, temporal_dim=5, spatial_dim=4, hidden_dim=64):
        super().__init__()
        self.temporal_attention = TemporalAttention(temporal_dim, 32)
        self.spatial_attention = AdaptiveSpatialAggregation(spatial_dim, 16)
        base_dim = temporal_dim
        fusion_input = base_dim + spatial_dim + 32

        self.fusion_gate = nn.Sequential(
            nn.Linear(fusion_input, 3),
            nn.Sigmoid(),
        )
        self.residual = nn.Sequential(
            nn.Linear(fusion_input, hidden_dim),
            nn.ReLU(),
            nn.Dropout(0.1),
            nn.Linear(hidden_dim, hidden_dim // 2),
            nn.ReLU(),
        )
        self.output = nn.Linear(hidden_dim // 2, 1)

    def forward(self, base_features, sequence, sequence_mask, local_features, broad_features):
        temporal_context, temporal_weights = self.temporal_attention(
            sequence, sequence_mask
        )
        spatial_context, spatial_weights = self.spatial_attention(
            local_features, broad_features
        )
        fused = torch.cat([base_features, spatial_context, temporal_context], dim=1)
        gate = self.fusion_gate(fused)
        gated = torch.cat(
            [
                base_features * gate[:, 0:1],
                spatial_context * gate[:, 1:2],
                temporal_context * gate[:, 2:3],
            ],
            dim=1,
        )
        residual = self.residual(gated)
        prediction = self.output(residual)
        return prediction, {
            "temporal_attention": temporal_weights,
            "spatial_attention": spatial_weights,
            "fusion_gate": gate,
        }
