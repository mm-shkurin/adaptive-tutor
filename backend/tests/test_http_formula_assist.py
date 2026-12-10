import asyncio
import json
from uuid import uuid4

import httpx

from adapters.presentation.http_formula_assist import HttpFormulaAssist


def _transport(handler):
    return httpx.MockTransport(handler)


def test_http_formula_assist_parses_vision_json():
    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content.decode())
        assert body["messages"][0]["role"] == "system"
        user = body["messages"][1]["content"]
        assert isinstance(user, list)
        assert any(part.get("type") == "image_url" for part in user)
        return httpx.Response(
            200,
            json={
                "choices": [
                    {
                        "message": {
                            "content": json.dumps(
                                {"phrase": "x equals question", "latex": "x=?"}
                            )
                        }
                    }
                ]
            },
        )

    assist = HttpFormulaAssist(
        "http://formula.test/v1",
        "key",
        transport=_transport(handler),
    )
    result = asyncio.run(assist.enrich(uuid4(), b"\xff\xd8\xff" + b"\x00" * 8, "x=?"))
    assert result == ("x equals question", "x=?")


def test_http_formula_assist_falls_back_to_text_when_vision_refused():
    calls = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        body = json.loads(request.content.decode())
        user = body["messages"][1]["content"]
        if isinstance(user, list):
            return httpx.Response(400, json={"error": "vision unsupported"})
        return httpx.Response(
            200,
            json={
                "choices": [
                    {"message": {"content": '{"phrase":"sum","latex":"\\\\sum"}'}}
                ]
            },
        )

    assist = HttpFormulaAssist(
        "http://formula.test/v1",
        "key",
        transport=_transport(handler),
    )
    result = asyncio.run(assist.enrich(uuid4(), b"\xff\xd8\xffabc", "∑"))
    assert result == ("sum", "\\sum")
    assert calls["n"] == 2


def test_http_formula_assist_timeout_raises():
    def handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("slow")

    assist = HttpFormulaAssist(
        "http://formula.test/v1",
        "key",
        transport=_transport(handler),
    )
    try:
        asyncio.run(assist.enrich(uuid4(), b"\xff\xd8\xff", "x"))
        assert False, "expected TimeoutError"
    except TimeoutError:
        pass
