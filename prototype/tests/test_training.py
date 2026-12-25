"""Runs the training scripts on a tiny made-up copy of the FaceForensics++ layout."""
import csv
import json
import sys

import cv2

from app.pipeline import model as model_module
from app.pipeline.model import load_checkpoint
from tests.conftest import write_video
from training import prepare_ffpp, train


def test_prepare_then_train(tmp_path, monkeypatch, face_image):
    root, splits = tmp_path / "ff", tmp_path / "splits"
    splits.mkdir()
    blurred = cv2.GaussianBlur(face_image, (9, 9), 0)
    for split, (a, b) in {"train": ("000", "001"), "val": ("002", "003"), "test": ("004", "005")}.items():
        (splits / f"{split}.json").write_text(json.dumps([[a, b]]))
        for path, img in [(root / "original_sequences/youtube/c23/videos" / f"{i}.mp4", face_image) for i in (a, b)] + [
            (root / "manipulated_sequences" / m / "c23/videos" / f"{x}_{y}.mp4", blurred)
            for m in prepare_ffpp.METHODS for x, y in ((a, b), (b, a))]:
            path.parent.mkdir(parents=True, exist_ok=True)
            write_video(path, img, frames=8)

    faces, out = tmp_path / "faces", tmp_path / "m.pt"
    monkeypatch.setattr(sys, "argv", ["x", "--root", str(root), "--splits", str(splits), "--out", str(faces),
                                      "--train-videos", "4", "--eval-videos", "4", "--frames", "2"])
    prepare_ffpp.main()
    rows = list(csv.DictReader((faces / "manifest.csv").open()))
    assert {(r["split"], r["label"]) for r in rows} == {(s, y) for s in ("train", "val", "test") for y in "01"}

    # No download in tests: start from random weights.
    monkeypatch.setattr(train, "build_model", lambda pretrained: model_module.build_model())
    monkeypatch.setattr(sys, "argv", ["x", "--faces", str(faces), "--out", str(out), "--epochs", "1",
                                      "--batch-size", "4", "--workers", "0"])
    train.main()
    _, info = load_checkpoint(out)
    assert info["epoch"] == 1 and "test" in json.loads(out.with_suffix(".json").read_text())


def test_video_metrics_average_frames():
    m = train.video_metrics(["a", "a", "b"], [1, 1, 0], [0.9, 0.3, 0.1])
    assert m == {"auc": 1.0, "f1": 1.0, "accuracy": 1.0, "videos": 2}
