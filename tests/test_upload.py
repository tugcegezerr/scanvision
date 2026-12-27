from __future__ import annotations

from io import BytesIO
from urllib.parse import quote

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from app import main


client = TestClient(main.app)


def post_upload(filename: str, content: bytes, content_type: str):
    return client.post(
        "/api/upload",
        content=content,
        headers={
            "Content-Type": content_type,
            "X-File-Name": quote(filename, safe=""),
        },
    )


def make_image_bytes(
    image_format: str = "PNG",
    size: tuple[int, int] = (64, 32),
    orientation: int | None = None,
) -> bytes:
    image = Image.new("RGB", size, color=(220, 230, 240))
    output = BytesIO()
    save_options = {}
    if orientation is not None:
        exif = image.getexif()
        exif[274] = orientation
        save_options["exif"] = exif
    image.save(output, format=image_format, **save_options)
    return output.getvalue()


@pytest.mark.parametrize(
    ("image_format", "filename", "content_type"),
    [
        ("PNG", "notes.png", "image/png"),
        ("JPEG", "notes.jpg", "image/jpeg"),
    ],
)
def test_upload_reports_image_metadata(image_format, filename, content_type):
    content = make_image_bytes(image_format=image_format)
    response = post_upload(filename, content, content_type)

    assert response.status_code == 200
    assert response.json() == {
        "filename": filename,
        "format": image_format,
        "width": 64,
        "height": 32,
        "size_bytes": len(content),
        "orientation_applied": False,
    }


def test_upload_applies_exif_orientation_to_reported_dimensions():
    content = make_image_bytes("JPEG", (64, 32), orientation=6)
    response = post_upload("rotated.jpg", content, "image/jpeg")

    assert response.status_code == 200
    assert response.json()["width"] == 32
    assert response.json()["height"] == 64
    assert response.json()["orientation_applied"] is True


def test_upload_rejects_unsupported_extension():
    response = post_upload("notes.gif", b"GIF89a", "image/gif")

    assert response.status_code == 415


def test_upload_rejects_extension_content_mismatch():
    response = post_upload("notes.jpg", make_image_bytes("PNG"), "image/png")

    assert response.status_code == 415


def test_upload_rejects_declared_content_type_mismatch():
    response = post_upload("notes.png", make_image_bytes("PNG"), "image/jpeg")

    assert response.status_code == 415


def test_upload_returns_only_the_filename_basename():
    response = post_upload(r"C:\fakepath\notes.png", make_image_bytes("PNG"), "image/png")

    assert response.status_code == 200
    assert response.json()["filename"] == "notes.png"


def test_upload_rejects_corrupt_image():
    response = post_upload("broken.png", b"not an image", "image/png")

    assert response.status_code == 400
    assert "bozuk" in response.json()["detail"]


def test_upload_rejects_empty_image():
    response = post_upload("empty.png", b"", "image/png")

    assert response.status_code == 400


def test_upload_rejects_file_over_byte_limit(monkeypatch):
    monkeypatch.setattr(main, "MAX_UPLOAD_BYTES", 8)
    response = post_upload("large.png", b"x" * 9, "image/png")

    assert response.status_code == 413


def test_upload_rejects_image_over_pixel_limit(monkeypatch):
    monkeypatch.setattr(main, "MAX_IMAGE_PIXELS", 100)
    response = post_upload("large.png", make_image_bytes(size=(11, 10)), "image/png")

    assert response.status_code == 413


def test_homepage_and_static_styles_are_served():
    page = client.get("/")
    styles = client.get("/static/styles.css")
    script = client.get("/static/app.js")

    assert page.status_code == 200
    assert 'lang="tr"' in page.text
    assert styles.status_code == 200
    assert "--color-navy" in styles.text
    assert script.status_code == 200
    assert "uploadFile" in script.text
