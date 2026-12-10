"""Live poke: create image slide → index → assert OCR text is not the FakeOcr default."""

from io import BytesIO
from uuid import uuid4

import httpx
from PIL import Image, ImageDraw, ImageFont

BASE = "http://127.0.0.1:8010"


def _jpeg(text: str) -> bytes:
    image = Image.new("RGB", (900, 240), (255, 255, 255))
    draw = ImageDraw.Draw(image)
    draw.rectangle((20, 20, 880, 220), outline=(0, 0, 0), width=3)
    draw.text((60, 90), text, fill=(0, 0, 0), font=ImageFont.load_default())
    buffer = BytesIO()
    image.save(buffer, format="JPEG", quality=95)
    return buffer.getvalue()


def _sign_in(client: httpx.Client) -> str:
    from urllib.parse import parse_qs, urlparse

    started = client.get("/api/v1/auth/oauth/yandex/start", follow_redirects=False)
    if started.status_code != 302:
        raise SystemExit(f"oauth start {started.status_code}: {started.text}")
    callback = client.get(started.headers["location"], follow_redirects=False)
    if callback.status_code != 302:
        raise SystemExit(f"oauth callback {callback.status_code}: {callback.text}")
    handoff = parse_qs(urlparse(callback.headers["location"]).query)["code"][0]
    exchanged = client.post("/api/v1/auth/oauth/exchange", json={"code": handoff})
    exchanged.raise_for_status()
    return exchanged.json()["access_token"]


def main() -> None:
    marker = f"MATRIX {uuid4().hex[:6].upper()}"
    with httpx.Client(base_url=BASE, timeout=120) as client:
        token = _sign_in(client)
        headers = {"Authorization": f"Bearer {token}"}
        created = client.post("/api/v1/presentations", headers=headers, json={"title": "OCR poke"})
        created.raise_for_status()
        presentation_id = created.json()["id"]
        key = uuid4().hex
        added = client.post(
            f"/api/v1/presentations/{presentation_id}/slides",
            headers={**headers, "Idempotency-Key": key},
            files=[("images", ("slide.jpg", _jpeg(marker), "image/jpeg"))],
        )
        added.raise_for_status()
        indexed = client.post(
            f"/api/v1/presentations/{presentation_id}/index",
            headers={**headers, "Idempotency-Key": f"index-{key}"},
        )
        indexed.raise_for_status()
        body = indexed.json()
        slides = body.get("slides") or []
        texts = [slide.get("text", "") for slide in slides]
        joined = "\n".join(texts).upper()
        print("status", body.get("status"), "error", body.get("error"))
        print("text_ascii", joined.encode("ascii", "replace").decode("ascii"))
        if body.get("status") != "ready":
            raise SystemExit(f"index not ready: {body}")
        if not texts or (texts[0] or "").strip().upper() == "INDEXED TEXT":
            raise SystemExit("still FakeOcr default text or empty")
        if "MATRIX" not in joined:
            raise SystemExit(f"ocr missed marker {marker}")
        print("API_OCR_SMOKE_OK")


if __name__ == "__main__":
    main()
