import asyncio
import shutil
from io import BytesIO
from uuid import uuid4

import pytest
from PIL import Image, ImageDraw, ImageFont

from adapters.presentation.tesseract_ocr import TesseractOcr

pytestmark = pytest.mark.skipif(
    shutil.which("tesseract") is None,
    reason="tesseract binary not on PATH (available in backend Docker image)",
)


def _jpeg_with_text(text: str) -> bytes:
    image = Image.new("RGB", (320, 80), color=(255, 255, 255))
    draw = ImageDraw.Draw(image)
    draw.text((12, 24), text, fill=(0, 0, 0), font=ImageFont.load_default())
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    return buffer.getvalue()


def test_tesseract_reads_plain_slide_text():
    ocr = TesseractOcr(languages="eng", timeout=20)
    content = _jpeg_with_text("HELLO OCR")
    text = asyncio.run(ocr.read(uuid4(), content))
    assert "HELLO" in text.upper()
    assert "OCR" in text.upper()


def test_tesseract_empty_bytes_return_empty_string():
    ocr = TesseractOcr(languages="eng", timeout=5)
    assert asyncio.run(ocr.read(uuid4(), b"")) == ""
