from types import SimpleNamespace

from application.context_build import _live_formulas, _live_ocr


def test_production_wires_tesseract_ocr():
    ocr = _live_ocr()
    assert ocr.__class__.__name__ == "TesseractOcr"


def test_production_wires_http_formula_assist():
    settings = SimpleNamespace(
        free_llm_chat_url="http://chat/v1",
        free_llm_api_key="key",
    )
    formulas = _live_formulas(settings)
    assert formulas.__class__.__name__ == "HttpFormulaAssist"
