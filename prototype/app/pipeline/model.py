"""EfficientNet-B0 with one output: the logit of 'fake'."""
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torchvision.models import EfficientNet_B0_Weights, efficientnet_b0

INPUT_SIZE = 224
MEAN = (0.485, 0.456, 0.406)
STD = (0.229, 0.224, 0.225)


def build_model(pretrained: bool = False) -> nn.Module:
    model = efficientnet_b0(weights=EfficientNet_B0_Weights.IMAGENET1K_V1 if pretrained else None)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, 1)
    return model


def to_tensor(faces: list[np.ndarray]) -> torch.Tensor:
    x = torch.from_numpy(np.stack(faces)).permute(0, 3, 1, 2).float() / 255
    return (x - torch.tensor(MEAN).view(1, 3, 1, 1)) / torch.tensor(STD).view(1, 3, 1, 1)


def save_checkpoint(path, model: nn.Module, info: dict) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    torch.save({"state_dict": model.state_dict(), "info": info}, path)


def load_checkpoint(path, device: str = "cpu") -> tuple[nn.Module, dict]:
    data = torch.load(path, map_location=device, weights_only=True)
    model = build_model()
    model.load_state_dict(data["state_dict"])
    return model.to(device).eval(), data["info"]
