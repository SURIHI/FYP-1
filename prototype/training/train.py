"""Fine-tune EfficientNet-B0 on the face crops from prepare_ffpp.py.

    python -m training.train --faces faces --out models/efficientnet_b0.pt

Keeps the epoch with the best video-level AUC on the validation split, then
reports that model once on the test split.
"""
import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms as T

from app.config import THRESHOLD
from app.pipeline.model import INPUT_SIZE, MEAN, STD, build_model, load_checkpoint, save_checkpoint


class Faces(Dataset):
    def __init__(self, root: Path, rows: list[dict], train: bool):
        self.root, self.rows = root, rows
        augment = [T.RandomHorizontalFlip(), T.ColorJitter(0.1, 0.1, 0.1)] if train else []
        self.transform = T.Compose([*augment, T.ToTensor(), T.Normalize(MEAN, STD)])

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, i):
        row = self.rows[i]
        with Image.open(self.root / row["path"]) as img:
            return self.transform(img.convert("RGB")), float(row["label"]), row["video"]


def video_metrics(videos: list[str], labels: list[float], probs: list[float]) -> dict:
    """Average the frame scores of each video, as the web application does."""
    scores, truth = defaultdict(list), {}
    for v, y, p in zip(videos, labels, probs):
        scores[v].append(p)
        truth[v] = int(y)
    y = [truth[v] for v in scores]
    s = [float(np.mean(scores[v])) for v in scores]
    pred = [int(x >= THRESHOLD) for x in s]
    return {"auc": float(roc_auc_score(y, s)), "f1": float(f1_score(y, pred, zero_division=0)),
            "accuracy": float(accuracy_score(y, pred)), "videos": len(y)}


@torch.inference_mode()
def evaluate(model, loader, device) -> dict:
    model.eval()
    videos, labels, probs = [], [], []
    for x, y, v in loader:
        probs += torch.sigmoid(model(x.to(device))[:, 0].float()).tolist()
        labels += y.tolist()
        videos += v
    return video_metrics(videos, labels, probs)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--faces", type=Path, default=Path("faces"))
    p.add_argument("--out", type=Path, default=Path("models/efficientnet_b0.pt"))
    p.add_argument("--epochs", type=int, default=5)
    p.add_argument("--batch-size", type=int, default=32)
    p.add_argument("--lr", type=float, default=1e-4)
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--seed", type=int, default=42)
    a = p.parse_args()

    random.seed(a.seed), np.random.seed(a.seed), torch.manual_seed(a.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    with (a.faces / "manifest.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    split = {s: [r for r in rows if r["split"] == s] for s in ("train", "val", "test")}
    for s, rs in split.items():
        if {r["label"] for r in rs} != {"0", "1"}:
            raise SystemExit(f"The {s} split needs both real and fake faces. Check that every video was downloaded.")
    load = {s: DataLoader(Faces(a.faces, rs, s == "train"), a.batch_size, shuffle=s == "train", num_workers=a.workers)
            for s, rs in split.items()}

    # Class weight, because the classes may be unbalanced (Section 3.7).
    fakes = sum(r["label"] == "1" for r in split["train"])
    pos_weight = torch.tensor((len(split["train"]) - fakes) / fakes, device=device)
    loss_fn = torch.nn.BCEWithLogitsLoss(pos_weight=pos_weight)
    model = build_model(pretrained=True).to(device)
    optimiser = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=1e-4)
    scaler = torch.amp.GradScaler(enabled=device == "cuda")

    best = -1.0
    for epoch in range(1, a.epochs + 1):
        model.train()
        total = 0.0
        for x, y, _ in load["train"]:
            optimiser.zero_grad()
            with torch.autocast(device, enabled=device == "cuda"):
                loss = loss_fn(model(x.to(device))[:, 0], y.to(device).float())
            scaler.scale(loss).backward()
            scaler.step(optimiser)
            scaler.update()
            total += loss.item() * len(y)
        val = evaluate(model, load["val"], device)
        print(f"epoch {epoch}: loss {total / len(split['train']):.4f}  val AUC {val['auc']:.4f}  F1 {val['f1']:.4f}", flush=True)
        if val["auc"] > best:
            best = val["auc"]
            save_checkpoint(a.out, model, {"epoch": epoch, "val": val, "input_size": INPUT_SIZE})

    model, info = load_checkpoint(a.out, device)
    test = evaluate(model, load["test"], device)
    a.out.with_suffix(".json").write_text(json.dumps({**info, "test": test}, indent=2))
    print(f"best epoch {info['epoch']}  test AUC {test['auc']:.4f}  F1 {test['f1']:.4f}  ({test['videos']} videos)")


if __name__ == "__main__":
    main()
