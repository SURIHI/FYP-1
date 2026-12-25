"""The detection pipeline: sample, crop, classify, average."""
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path

import torch

from .faces import FaceCropper
from .model import INPUT_SIZE, build_model, load_checkpoint, to_tensor
from .sampling import sample_frames


class NoFaceError(Exception):
    """No face was found in any sampled frame (FR-09)."""


@dataclass
class Detection:
    score: float  # mean probability of 'fake' over the face frames
    label: str | None  # 'FAKE', 'REAL', or None when the model is untrained
    frame_scores: list[dict]
    frames_sampled: int
    timings: dict = field(default_factory=dict)  # seconds per stage


class Detector:
    def __init__(self, model_path: Path, num_frames: int, margin: float, threshold: float):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.num_frames, self.threshold = num_frames, threshold
        self.trained = Path(model_path).is_file()
        if self.trained:
            self.model, self.info = load_checkpoint(model_path, self.device)
        else:
            self.model, self.info = build_model().to(self.device).eval(), {}
        self.cropper = FaceCropper(INPUT_SIZE, margin, self.device)
        self._lock = threading.Lock()

    def detect(self, path) -> Detection:
        with self._lock:  # one video at a time
            return self._detect(path)

    @torch.inference_mode()
    def _detect(self, path) -> Detection:
        t0 = time.perf_counter()
        frames = sample_frames(path, self.num_frames)
        t1 = time.perf_counter()
        crops = [(i, face) for i, frame in frames if (face := self.cropper.crop(frame)) is not None]
        t2 = time.perf_counter()
        if not crops:
            raise NoFaceError
        logits = self.model(to_tensor([face for _, face in crops]).to(self.device))
        probs = torch.sigmoid(logits[:, 0]).tolist()
        t3 = time.perf_counter()

        score = sum(probs) / len(probs)
        label = ("FAKE" if score >= self.threshold else "REAL") if self.trained else None
        return Detection(
            score=score,
            label=label,
            frame_scores=[{"frame": i, "score": p} for (i, _), p in zip(crops, probs)],
            frames_sampled=len(frames),
            timings={"sampling": t1 - t0, "faces": t2 - t1, "classification": t3 - t2, "total": t3 - t0},
        )
