import pytest
from fastapi.testclient import TestClient

from app import config
from app.main import app
from app.pipeline.model import build_model, save_checkpoint


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "UPLOAD_DIR", tmp_path / "uploads")
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "results.db")
    monkeypatch.setattr(config, "MODEL_PATH", tmp_path / "none.pt")
    with TestClient(app) as c:
        yield c


def post(client, name, content):
    return client.post("/api/detect", files={"file": (name, content)})


def stored():
    return list(config.UPLOAD_DIR.iterdir())


def test_untrained_model_gives_scores_but_no_verdict(client, face_video):
    r = post(client, face_video.name, face_video.read_bytes())
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["label"] is None
    assert body["frames_sampled"] == len(body["frame_scores"]) == config.NUM_FRAMES
    assert body["score"] == pytest.approx(sum(f["score"] for f in body["frame_scores"]) / config.NUM_FRAMES)
    page = client.get(f"/results/{body['id']}")
    assert page.status_code == 200 and "No verdict" in page.text


def test_no_face(client, no_face_video):
    r = post(client, "plain.mp4", no_face_video.read_bytes())
    assert r.status_code == 422 and "No face" in r.json()["detail"]


def test_wrong_extension_is_not_stored(client):
    before = stored()
    assert post(client, "virus.exe", b"MZ").status_code == 415
    assert stored() == before


def test_not_a_video(client):
    r = post(client, "fake.mp4", b"this is not a video" * 100)
    assert r.status_code == 422 and "could not be read" in r.json()["detail"]


def test_empty_file(client):
    assert post(client, "empty.mp4", b"").status_code == 400


def test_too_large_is_not_stored(client, monkeypatch):
    monkeypatch.setattr(config, "MAX_UPLOAD_BYTES", 1000)
    before = stored()
    assert post(client, "big.mp4", b"x" * 1001).status_code == 413
    assert stored() == before


def test_client_filename_does_not_choose_the_path(client):
    post(client, "../../escape.mp4", b"x")
    assert all(p.parent == config.UPLOAD_DIR and "escape" not in p.name for p in stored())


def test_filename_is_escaped_on_the_page(client, face_video):
    body = post(client, "<img src=x>" + face_video.suffix, face_video.read_bytes()).json()
    assert "<img src=x>" not in client.get(f"/results/{body['id']}").text


def test_unknown_result(client):
    assert client.get("/results/nope").status_code == 404


@pytest.mark.parametrize("bias, label", [(5.0, "FAKE"), (-5.0, "REAL")])
def test_trained_checkpoint_gives_a_verdict(tmp_path, monkeypatch, face_video, bias, label):
    model = build_model()
    model.classifier[1].weight.data.zero_()
    model.classifier[1].bias.data.fill_(bias)
    save_checkpoint(tmp_path / "m.pt", model, {"epoch": 1})
    monkeypatch.setattr(config, "MODEL_PATH", tmp_path / "m.pt")
    monkeypatch.setattr(config, "UPLOAD_DIR", tmp_path / "uploads")
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "results.db")
    with TestClient(app) as c:
        body = post(c, face_video.name, face_video.read_bytes()).json()
        assert body["label"] == label
        page = c.get(f"/results/{body['id']}").text
        assert f"Likely {label.lower()}" in page and "99.3%" in page
