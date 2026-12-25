import numpy as np
import pytest

from app.pipeline.faces import crop_square
from app.pipeline.sampling import sample_frames, uniform_indices


def test_uniform_indices():
    assert uniform_indices(100, 4) == [12, 37, 62, 87]
    assert uniform_indices(3, 8) == [0, 1, 2]
    assert uniform_indices(0, 8) == []


@pytest.mark.parametrize("n", [8, 16, 32])
def test_sampling_returns_the_requested_frames(face_video, n):
    assert [i for i, _ in sample_frames(face_video, n)] == uniform_indices(40, n)


def test_crop_square_margin_and_padding():
    img = np.full((100, 100, 3), 255, np.uint8)
    assert crop_square(img, (40, 40, 60, 60), 1.3).shape == (26, 26, 3)
    edge = crop_square(img, (-10, -10, 30, 30), 1.0)
    assert edge.shape == (40, 40, 3) and edge[0, 0].sum() == 0 and edge[-1, -1].sum() == 765
