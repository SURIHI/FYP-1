"""Settings for the Version 1 prototype."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get("DATA_DIR", BASE_DIR / "data"))
UPLOAD_DIR = DATA_DIR / "uploads"  # not served by the web server
DB_PATH = DATA_DIR / "results.db"
MODEL_PATH = Path(os.environ.get("MODEL_PATH", BASE_DIR / "models" / "efficientnet_b0.pt"))

ALLOWED_EXTENSIONS = {".mp4", ".mov", ".avi"}
MAX_UPLOAD_BYTES = 100 * 1024 * 1024  # 100 MB (FR-03)

NUM_FRAMES = 16  # frame budget; 8, 16 and 32 are compared in Version 2
FACE_MARGIN = 1.3  # enlargement of the MTCNN face box (Section 3.7)
THRESHOLD = 0.5  # fake if the video-level score is at or above this
