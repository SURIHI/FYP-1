"""Crop faces from a subset of FaceForensics++ for training.

Expects the folder layout made by the official download script, and the
official splits (train.json, val.json, test.json) from
https://github.com/ondyari/FaceForensics/tree/master/dataset/splits

    python -m training.prepare_ffpp --root /path/to/FaceForensics --splits /path/to/splits --out faces

Writes face crops and faces/manifest.csv. Videos already done are skipped, so
an interrupted run can be repeated.
"""
import argparse
import csv
import json
import random
from pathlib import Path

import cv2
import torch
from tqdm import tqdm

from app.config import FACE_MARGIN
from app.pipeline.faces import FaceCropper
from app.pipeline.model import INPUT_SIZE
from app.pipeline.sampling import VideoReadError, sample_frames

METHODS = ["Deepfakes", "Face2Face", "FaceSwap", "NeuralTextures"]
FIELDS = ["path", "label", "video", "split", "method"]


def list_videos(root: Path, pairs: list, compression: str, real: int, fake_per_method: int, rng) -> list:
    """(video path, label, method) for a random subset of one split."""
    ids = sorted({i for pair in pairs for i in pair})
    videos = [(root / "original_sequences/youtube" / compression / "videos" / f"{i}.mp4", 0, "original")
              for i in rng.sample(ids, min(real, len(ids)))]
    names = sorted(f"{a}_{b}" for x, y in pairs for a, b in ((x, y), (y, x)))
    for method in METHODS:
        videos += [(root / "manipulated_sequences" / method / compression / "videos" / f"{n}.mp4", 1, method)
                   for n in rng.sample(names, min(fake_per_method, len(names)))]
    return videos


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", type=Path, required=True)
    p.add_argument("--splits", type=Path, required=True)
    p.add_argument("--out", type=Path, default=Path("faces"))
    p.add_argument("--compression", default="c23", choices=["c23", "c40"])
    p.add_argument("--train-videos", type=int, default=200, help="real videos; the same number of fakes is used")
    p.add_argument("--eval-videos", type=int, default=60, help="the same, for val and for test")
    p.add_argument("--frames", type=int, default=16)
    p.add_argument("--seed", type=int, default=42)
    a = p.parse_args()

    rng = random.Random(a.seed)
    cropper = FaceCropper(INPUT_SIZE, FACE_MARGIN, "cuda" if torch.cuda.is_available() else "cpu")
    rows, missing, unusable = [], [], []
    for split in ("train", "val", "test"):
        pairs = json.loads((a.splits / f"{split}.json").read_text())
        real = a.train_videos if split == "train" else a.eval_videos
        for video, label, method in tqdm(list_videos(a.root, pairs, a.compression, real, real // 4, rng), desc=split):
            if not video.is_file():
                missing.append(video)
                continue
            name = f"{method}_{video.stem}"
            folder = a.out / a.compression / split / name
            done = folder / ".done"
            if not done.exists():
                folder.mkdir(parents=True, exist_ok=True)
                try:
                    for i, frame in sample_frames(video, a.frames):
                        face = cropper.crop(frame)
                        if face is not None:
                            cv2.imwrite(str(folder / f"{i:05d}.png"), cv2.cvtColor(face, cv2.COLOR_RGB2BGR))
                except VideoReadError:
                    unusable.append(video)
                    continue
                done.touch()
            images = sorted(folder.glob("*.png"))
            if not images:
                unusable.append(video)
            rows += [dict(path=f.relative_to(a.out).as_posix(), label=label, video=name, split=split, method=method)
                     for f in images]

    if not rows:
        raise SystemExit(f"No faces were extracted. Is --root correct? First missing file: {missing[:1]}")
    with (a.out / "manifest.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} face images from {len({(r['split'], r['video']) for r in rows})} videos.")
    print(f"Missing videos: {len(missing)}. Unreadable or without a face: {len(unusable)}.")


if __name__ == "__main__":
    main()
