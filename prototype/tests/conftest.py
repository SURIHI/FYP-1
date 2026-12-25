import cv2
import numpy as np
import pytest
from skimage import data


def write_video(path, image, frames=40, size=(320, 320)):
    """A short clip that pans slowly over a still image."""
    fourcc = cv2.VideoWriter_fourcc(*("MJPG" if path.suffix == ".avi" else "mp4v"))
    out = cv2.VideoWriter(str(path), fourcc, 20, size)
    assert out.isOpened()
    for i in range(frames):
        out.write(cv2.cvtColor(np.roll(image, i // 4, axis=1)[:size[1], :size[0]], cv2.COLOR_RGB2BGR))
    out.release()
    return path


@pytest.fixture(scope="session")
def face_image():
    return data.astronaut()[:320, 60:400].copy()  # public-domain NASA portrait


@pytest.fixture(scope="session", params=[".mp4", ".mov", ".avi"])
def face_video(request, tmp_path_factory, face_image):
    return write_video(tmp_path_factory.mktemp("v") / f"face{request.param}", face_image)


@pytest.fixture(scope="session")
def no_face_video(tmp_path_factory):
    return write_video(tmp_path_factory.mktemp("v") / "plain.mp4", np.full((320, 340, 3), 90, np.uint8))
