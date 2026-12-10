import asyncio
from io import BytesIO
from uuid import uuid4

from PIL import Image, ImageDraw, ImageFont

from adapters.presentation.tesseract_ocr import TesseractOcr


def main() -> None:
    image = Image.new("RGB", (400, 100), (255, 255, 255))
    draw = ImageDraw.Draw(image)
    draw.text((20, 30), "HELLO OCR", fill=(0, 0, 0), font=ImageFont.load_default())
    buffer = BytesIO()
    image.save(buffer, format="JPEG")
    text = asyncio.run(TesseractOcr(languages="eng", timeout=20).read(uuid4(), buffer.getvalue()))
    print(repr(text))
    if "HELLO" not in text.upper() or "OCR" not in text.upper():
        raise SystemExit(f"unexpected ocr text: {text!r}")
    print("OCR_SMOKE_OK")


if __name__ == "__main__":
    main()
