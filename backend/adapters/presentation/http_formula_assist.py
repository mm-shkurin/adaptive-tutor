import base64
import json
import re
from uuid import UUID

import httpx

_SYSTEM = (
    "You help recover math from a lecture slide when OCR is weak. "
    "Reply with one JSON object only — no markdown fences. "
    'Required shape: {"phrase":"...","latex":"..."}. '
    "phrase is a short readable description of the formula in the slide language. "
    "latex is the compact LaTeX for that formula, or empty string if none."
)


class HttpFormulaAssist:
    def __init__(
        self,
        base_url: str,
        api_key: str,
        model: str = "auto",
        timeout: float = 30,
        transport=None,
    ):
        self._url = base_url.rstrip("/") + "/chat/completions"
        self._api_key = api_key
        self._model = model
        self._timeout = timeout
        self._transport = transport

    async def enrich(
        self, slide_id: UUID, content: bytes, ocr_text: str
    ) -> tuple[str, str] | None:
        del slide_id
        if not self._api_key:
            return None
        try:
            body = await self._completion(content, ocr_text)
        except httpx.HTTPError as error:
            raise TimeoutError("formula assist refused") from error
        return _phrase_latex(body)

    async def _completion(self, content: bytes, ocr_text: str) -> dict:
        response = await self._post(_vision_body(self._model, content, ocr_text))
        if not _ok(response):
            response = await self._post(_text_body(self._model, ocr_text))
        if not _ok(response):
            raise TimeoutError("formula assist refused")
        return _json_object(_assistant_text(response.json()))

    async def _post(self, body: dict) -> httpx.Response:
        async with httpx.AsyncClient(timeout=self._timeout, transport=self._transport) as client:
            return await client.post(
                self._url,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self._api_key}",
                },
                json=body,
            )


def _ok(response: httpx.Response) -> bool:
    return 200 <= response.status_code < 300


def _vision_body(model: str, content: bytes, ocr_text: str) -> dict:
    mime = _mime(content)
    encoded = base64.b64encode(content).decode("ascii")
    return {
        "model": model,
        "max_tokens": 400,
        "messages": [
            {"role": "system", "content": _SYSTEM},
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "OCR text was weak. Recover the formula from the slide image.\n"
                            f"OCR text:\n{ocr_text or '(empty)'}"
                        ),
                    },
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:{mime};base64,{encoded}"},
                    },
                ],
            },
        ],
    }


def _text_body(model: str, ocr_text: str) -> dict:
    return {
        "model": model,
        "max_tokens": 400,
        "messages": [
            {"role": "system", "content": _SYSTEM},
            {
                "role": "user",
                "content": (
                    "OCR text was weak. Recover the formula from this OCR text only.\n"
                    f"OCR text:\n{ocr_text or '(empty)'}"
                ),
            },
        ],
    }


def _mime(content: bytes) -> str:
    if content.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if content.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if content[:4] == b"RIFF" and content[8:12] == b"WEBP":
        return "image/webp"
    return "image/jpeg"


def _assistant_text(body: dict) -> str:
    return body["choices"][0]["message"]["content"]


def _json_object(text: str) -> dict:
    stripped = text.strip()
    fenced = re.search(r"```(?:json)?\s*([\s\S]*?)```", stripped)
    raw = fenced.group(1).strip() if fenced else stripped
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        start = raw.find("{")
        end = raw.rfind("}")
        if start < 0 or end <= start:
            raise ValueError("json")
        parsed = json.loads(raw[start : end + 1])
    if not isinstance(parsed, dict):
        raise ValueError("object")
    return parsed


def _phrase_latex(body: dict) -> tuple[str, str] | None:
    phrase = body.get("phrase")
    latex = body.get("latex")
    if not isinstance(phrase, str) or not isinstance(latex, str):
        return None
    cleaned_phrase = phrase.strip()
    cleaned_latex = latex.strip()
    if not cleaned_phrase and not cleaned_latex:
        return None
    return cleaned_phrase, cleaned_latex
