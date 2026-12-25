# Version 1 prototype

Upload a video, sample 16 frames uniformly, crop the face in each with MTCNN, score the crops with EfficientNet-B0 and show the averaged result (Section 3.4.3 of the report).

**No trained model is included yet.** Until you add one, the application runs the whole pipeline but shows "No verdict", because the scores of an untrained model mean nothing.

## Run it (Windows Command Prompt)

You need Python 3.11 or later. In the `prototype` folder:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install --no-deps facenet-pytorch==2.6.0
python -m uvicorn app.main:app
```

Open http://127.0.0.1:8000. On Mac or Linux, activate with `source .venv/bin/activate` instead.

`--no-deps` is needed because facenet-pytorch asks for an old PyTorch version that newer Python versions cannot install.

## Train the model

Open `training/train_colab.ipynb` in Google Colab and follow it. Put the resulting `efficientnet_b0.pt` in `models/` and restart the application.

## Test it

```
python -m pytest
```

The training test uses made-up clips. It checks that the scripts run, not that the model detects deepfakes.

## Files

| Path | Purpose |
|---|---|
| `app/main.py` | FastAPI pages, upload checks and API |
| `app/pipeline/` | Frame sampling, face cropping, model, and the detector that joins them |
| `app/db.py` | Results in SQLite (`data/results.db`) |
| `app/config.py` | Frame budget, face margin, threshold and limits |
| `training/` | Face preparation, training script and Colab notebook |

## Not in this version

| Planned for | Feature |
|---|---|
| Version 2 | Full training, random sampling, choice of 8/16/32 frames, login, sessions, history |
| Version 3 | Roles, full upload validation (including the 60-second limit), rate limiting, deletion of videos after processing, security logging, per-frame dashboard, admin panel |

Because of this, run it only on your own computer (127.0.0.1) and do not upload other people's private videos: **uploaded videos stay in `data/uploads/` until you delete them.**
