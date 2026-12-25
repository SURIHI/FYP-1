"""Version 1 prototype: upload a video, run the detection pipeline, show the result.

Login, sessions and history are added in Version 2; the remaining security
features in Version 3 (Section 3.4.3 of the report). Until then, run this on
127.0.0.1 only.
"""
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request, UploadFile
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from . import config, db
from .pipeline.detector import Detector, NoFaceError
from .pipeline.sampling import VideoReadError

APP_DIR = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init()
    app.state.detector = Detector(config.MODEL_PATH, config.NUM_FRAMES, config.FACE_MARGIN, config.THRESHOLD)
    yield


app = FastAPI(title="Deepfake Video Detection", version="1.0", lifespan=lifespan)
app.mount("/static", StaticFiles(directory=APP_DIR / "static"), name="static")
templates = Jinja2Templates(directory=APP_DIR / "templates")


def save_upload(file: UploadFile) -> Path:
    """Check the type and size, then store the file under a random name."""
    ext = Path(file.filename or "").suffix.lower()
    if ext not in config.ALLOWED_EXTENSIONS:
        raise HTTPException(415, "Only MP4, MOV and AVI videos are accepted.")
    path = config.UPLOAD_DIR / f"{uuid.uuid4().hex}{ext}"
    size = 0
    try:
        with path.open("wb") as out:
            while chunk := file.file.read(1024 * 1024):
                size += len(chunk)
                if size > config.MAX_UPLOAD_BYTES:
                    raise HTTPException(413, "The video is larger than 100 MB.")
                out.write(chunk)
        if size == 0:
            raise HTTPException(400, "The file is empty.")
    except HTTPException:
        path.unlink(missing_ok=True)
        raise
    return path


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(request, "index.html", {"trained": request.app.state.detector.trained})


# A plain 'def' endpoint: FastAPI runs it in a worker thread, so a long
# detection does not block other requests.
@app.post("/api/detect")
def detect(request: Request, file: UploadFile):
    path = save_upload(file)
    try:
        det = request.app.state.detector.detect(path)
    except VideoReadError:
        raise HTTPException(422, "The file could not be read as a video.")
    except NoFaceError:
        raise HTTPException(422, "No face was found in the video, so it cannot be checked.")
    result_id = db.save(Path(file.filename).name[:200], det)
    return db.get(result_id)


@app.get("/api/results/{result_id}")
def result_json(result_id: str):
    result = db.get(result_id)
    if result is None:
        raise HTTPException(404, "Result not found.")
    return result


@app.get("/results/{result_id}")
def result_page(request: Request, result_id: str):
    return templates.TemplateResponse(request, "result.html", {"r": result_json(result_id)})
