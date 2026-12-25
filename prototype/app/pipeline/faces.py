"""Face detection with MTCNN and cropping with a margin."""
from unittest.mock import patch

import cv2
import numpy as np
import torch
from facenet_pytorch import MTCNN


def _load_mtcnn(device: str) -> MTCNN:
    # facenet-pytorch 2.6.0 ships its own weights in an old file format that
    # torch.load rejects by default since PyTorch 2.6. The files come with the
    # pinned package, so they are trusted; the exception covers this call only.
    original = torch.load

    def load_bundled(*args, **kwargs):
        kwargs["weights_only"] = False
        return original(*args, **kwargs)

    with patch("torch.load", load_bundled):
        return MTCNN(keep_all=False, select_largest=True, device=device)


def crop_square(image: np.ndarray, box, margin: float) -> np.ndarray:
    """Square crop centred on the box; black padding where it leaves the image."""
    x1, y1, x2, y2 = box
    side = max(2, int(round(max(x2 - x1, y2 - y1) * margin)))
    left = int(round((x1 + x2) / 2 - side / 2))
    top = int(round((y1 + y2) / 2 - side / 2))
    h, w = image.shape[:2]
    out = np.zeros((side, side, 3), dtype=np.uint8)
    sx1, sy1, sx2, sy2 = max(left, 0), max(top, 0), min(left + side, w), min(top + side, h)
    if sx2 > sx1 and sy2 > sy1:
        out[sy1 - top:sy2 - top, sx1 - left:sx2 - left] = image[sy1:sy2, sx1:sx2]
    return out


class FaceCropper:
    """Used by both the web application and the training script, so that the
    model sees faces prepared in the same way in both."""

    def __init__(self, size: int, margin: float, device: str = "cpu", min_prob: float = 0.9):
        self.mtcnn = _load_mtcnn(device)
        self.size, self.margin, self.min_prob = size, margin, min_prob

    def crop(self, frame: np.ndarray) -> np.ndarray | None:
        """Largest face in an RGB frame as a size x size crop, or None."""
        boxes, probs = self.mtcnn.detect(frame)
        if boxes is None or probs[0] is None or probs[0] < self.min_prob:
            return None
        face = crop_square(frame, boxes[0], self.margin)
        interp = cv2.INTER_AREA if face.shape[0] > self.size else cv2.INTER_LINEAR
        return cv2.resize(face, (self.size, self.size), interpolation=interp)
