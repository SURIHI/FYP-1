"""Frame sampling with OpenCV."""
import cv2
import numpy as np


class VideoReadError(Exception):
    """The file could not be decoded as a video."""


def uniform_indices(total: int, n: int) -> list[int]:
    """Middle frame of each of n equal segments (every frame if total <= n)."""
    if total <= n:
        return list(range(total))
    return [int((i + 0.5) * total / n) for i in range(n)]


def _count_frames(path: str) -> int:
    cap = cv2.VideoCapture(path)
    try:
        count = 0
        while cap.grab():
            count += 1
        return count
    finally:
        cap.release()


def sample_frames(path, n: int) -> list[tuple[int, np.ndarray]]:
    """Return up to n uniformly spaced (frame index, RGB image) pairs.

    Frames are read in order instead of seeking, because seeking is not
    frame-accurate for every codec.
    """
    path = str(path)
    cap = cv2.VideoCapture(path)
    try:
        if not cap.isOpened():
            raise VideoReadError("cannot open video")
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if total <= 0:  # some files have no frame count in the header
            total = _count_frames(path)
        wanted = set(uniform_indices(total, n))
        frames = []
        for i in range(max(wanted, default=-1) + 1):
            if not cap.grab():
                break
            if i in wanted:
                ok, bgr = cap.retrieve()
                if ok:
                    frames.append((i, cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)))
    except cv2.error as exc:
        raise VideoReadError("decoding failed") from exc
    finally:
        cap.release()
    if not frames:
        raise VideoReadError("no frames decoded")
    return frames
