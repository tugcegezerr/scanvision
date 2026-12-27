"""FastAPI entry point for the local ScanVision application."""

from __future__ import annotations

import warnings
from io import BytesIO
from pathlib import Path
from typing import Any
from urllib.parse import unquote

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, ImageOps, UnidentifiedImageError


MAX_UPLOAD_BYTES = 20 * 1024 * 1024
MAX_IMAGE_PIXELS = 40_000_000

FORMAT_EXTENSIONS = {
    "JPEG": {".jpg", ".jpeg"},
    "PNG": {".png"},
}
FORMAT_CONTENT_TYPES = {
    "JPEG": {"image/jpeg", "image/jpg"},
    "PNG": {"image/png"},
}

APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"

app = FastAPI(title="ScanVision", description="Yerel Türkçe belge tarayıcı")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


def _safe_filename(filename: str | None) -> str:
    """Return a display-safe basename without accepting a client path."""
    raw_name = (filename or "gorsel").replace("\\", "/").split("/")[-1].strip()
    return raw_name or "gorsel"


def _validate_image(content: bytes, filename: str, content_type: str | None) -> dict[str, Any]:
    """Validate an in-memory JPEG/PNG and report EXIF-oriented dimensions."""
    extension = Path(filename).suffix.lower()
    if extension not in {".jpg", ".jpeg", ".png"}:
        raise HTTPException(status_code=415, detail="Yalnızca JPEG veya PNG dosyaları destekleniyor.")

    if not content:
        raise HTTPException(status_code=400, detail="Dosya boş. Bir JPEG veya PNG görüntüsü seçin.")

    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="Dosya boyutu 20 MiB sınırını aşıyor.")

    declared_type = (content_type or "").split(";", maxsplit=1)[0].strip().lower()
    if declared_type and declared_type != "application/octet-stream":
        accepted_types = {"image/jpeg", "image/jpg", "image/png"}
        if declared_type not in accepted_types:
            raise HTTPException(status_code=415, detail="Dosya türü JPEG veya PNG olmalı.")

    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(BytesIO(content)) as source:
                actual_format = (source.format or "").upper()
                allowed_extensions = FORMAT_EXTENSIONS.get(actual_format)
                if allowed_extensions is None:
                    raise HTTPException(status_code=415, detail="Yalnızca JPEG veya PNG dosyaları destekleniyor.")
                if extension not in allowed_extensions:
                    raise HTTPException(status_code=415, detail="Dosya uzantısı ile görüntü içeriği eşleşmiyor.")

                if declared_type in {"image/jpeg", "image/jpg", "image/png"}:
                    if declared_type not in FORMAT_CONTENT_TYPES[actual_format]:
                        raise HTTPException(status_code=415, detail="Dosya türü ile görüntü içeriği eşleşmiyor.")

                source_width, source_height = source.size
                if source_width < 1 or source_height < 1:
                    raise HTTPException(status_code=400, detail="Görüntü boyutları geçersiz.")
                if source_width * source_height > MAX_IMAGE_PIXELS:
                    raise HTTPException(status_code=413, detail="Görüntü 40 megapiksel sınırını aşıyor.")

                orientation = source.getexif().get(274, 1)
                oriented = ImageOps.exif_transpose(source)
                oriented.load()
                width, height = oriented.size

    except HTTPException:
        raise
    except (Image.DecompressionBombError, Image.DecompressionBombWarning):
        raise HTTPException(status_code=413, detail="Görüntü izin verilen piksel sınırını aşıyor.") from None
    except (UnidentifiedImageError, OSError, SyntaxError, ValueError):
        raise HTTPException(status_code=400, detail="Görüntü okunamadı. Dosya bozuk veya eksik olabilir.") from None

    return {
        "filename": filename,
        "format": actual_format,
        "width": int(width),
        "height": int(height),
        "size_bytes": len(content),
        "orientation_applied": orientation not in (None, 1),
    }


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/upload")
async def upload_image(request: Request) -> dict[str, Any]:
    """Validate a bounded in-memory image stream without creating a temp file."""
    filename = _safe_filename(unquote(request.headers.get("x-file-name", "gorsel")))
    content_type = request.headers.get("content-type")
    content_length = request.headers.get("content-length", "")
    if content_length.isdecimal() and int(content_length) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="Dosya boyutu 20 MiB sınırını aşıyor.")

    content = bytearray()
    async for chunk in request.stream():
        if len(content) + len(chunk) > MAX_UPLOAD_BYTES:
            raise HTTPException(status_code=413, detail="Dosya boyutu 20 MiB sınırını aşıyor.")
        content.extend(chunk)

    return _validate_image(bytes(content), filename, content_type)
