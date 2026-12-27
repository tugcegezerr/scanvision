# ScanVision

**Smart Document Scanner & Image Enhancer**

ScanVision is a personal project for turning photos of paper documents into readable scans. It will combine desktop camera capture, phone photo uploads, perspective correction, adaptive thresholding and multi-page PDF export.

## Project status

Planning complete. The first milestone is a single-photo workflow. The application is not yet runnable.

## Development roadmap

1. **Scan a photo.** Detect the page, adjust its four corners, correct perspective, compare global and adaptive thresholding, and export a PNG.
2. **Capture a page.** Add desktop webcam previews, manual capture and optional automatic capture when the page is steady.
3. **Organize documents.** Keep a local archive, reorder pages and export JPEG, PNG and multi-page PDF files.
4. **Add phone photos.** Send a photo from the phone gallery to an active document on the computer.

## Development notes

The planned stack uses Python, OpenCV, NumPy, FastAPI, SQLite and a browser interface. The first interface language is Turkish. See the [development plan](PROJECT_PLAN.md) for the workflow, reference experiment and acceptance tests.

Store local scans, uploads and generated documents under `data/`. Keep private documents and the legacy project outside version control.
