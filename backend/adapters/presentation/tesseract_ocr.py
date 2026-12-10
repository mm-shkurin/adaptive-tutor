import asyncio
from io import BytesIO
from uuid import UUID

from PIL import Image
import pytesseract


class TesseractOcr:
    """Local Tesseract OCR for presentation slide images."""

    def __init__(self, languages: str = "eng+rus", timeout: float = 30):
        self._languages = languages
        self._timeout = timeout

    async def read(self, slide_id: UUID, content: bytes) -> str:
        del slide_id
        try:
            return await asyncio.wait_for(
                asyncio.to_thread(self._recognize, content),
                timeout=self._timeout,
            )
        except (asyncio.TimeoutError, TimeoutError) as error:
            raise ConnectionError("ocr timed out") from error
        except pytesseract.TesseractNotFoundError as error:
            raise ConnectionError("ocr binary missing") from error
        except pytesseract.TesseractError as error:
            raise ConnectionError("ocr refused") from error
        except OSError as error:
            raise ConnectionError("ocr refused") from error

    def _recognize(self, content: bytes) -> str:
        if not content:
            return ""
        with Image.open(BytesIO(content)) as image:
            rgb = image.convert("RGB")
            text = pytesseract.image_to_string(
                rgb,
                lang=self._languages,
                config="--oem 3 --psm 6",
                timeout=max(1, int(self._timeout)),
            )
        return text.strip()
