import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from statements.quiz_browser_statements import valid_quiz_body
from tests.frontend.abstract_ui_test import AbstractUiTest


def _finish_with_correct(quizzes, token, quiz_id, correct_count):
    detail = quizzes.get(token, quiz_id).body
    answered = 0
    while detail["status"] == "take":
        pick = 0 if answered < correct_count else 1
        chosen = detail["questions"][detail["current_index"]]["choices"][pick]["id"]
        assert quizzes.answer(token, quiz_id, chosen).status_code == 200
        advanced = quizzes.advance(token, quiz_id)
        assert advanced.status_code == 200
        detail = advanced.body
        answered += 1
    return detail


def _finish_topic(quiz_browser, document_id, topic, count, correct):
    token = quiz_browser.signed_in.token
    quizzes = quiz_browser.quizzes
    scripted = quizzes.script_tutor(token, valid_quiz_body(count))
    assert scripted.status_code == 204
    created = quizzes.create(token, document_id, topic, count)
    assert created.status_code == 201, created.body
    return _finish_with_correct(quizzes, token, created.body["id"], correct)


@pytest.mark.frontend
class TestMaterialChipScopesTopics(AbstractUiTest):
    """UI: material chip scopes progress topics

    Given topics on two materials
    When the person picks one material chip
    Then only that material's topics remain visible
    """

    def test_should_scope_topics_to_selected_material(self, quiz_browser, quiz_screen):
        quiz_browser.given_a_signed_in_person_with_two_ready_pdfs()
        first = quiz_browser.signed_in.ready_document.body["id"]
        listed = quiz_browser.signed_in.documents.list_documents(
            quiz_browser.signed_in.token
        )
        assert listed.status_code == 200
        second = next(
            item["id"]
            for item in listed.body["documents"]
            if item["id"] != first
        )
        _finish_topic(quiz_browser, first, "Left only", 5, 4)
        _finish_topic(quiz_browser, second, "Right only", 5, 2)
        driver = quiz_screen.driver
        driver.get(f"{quiz_screen.app_url}/progress")
        wait = WebDriverWait(driver, 20)
        wait.until(lambda d: d.find_elements(By.CSS_SELECTOR, "[data-testid='progress']"))
        wait.until(
            lambda d: d.find_elements(By.CSS_SELECTOR, f"[data-testid='prog-chip-{first}']")
        )
        driver.find_element(By.CSS_SELECTOR, f"[data-testid='prog-chip-{first}']").click()
        wait.until(
            lambda d: "Left only" in d.find_element(By.CSS_SELECTOR, "[data-testid='progress']").text
            and "Right only"
            not in d.find_element(By.CSS_SELECTOR, "[data-testid='progress']").text
        )
        page = driver.find_element(By.CSS_SELECTOR, "[data-testid='progress']").text
        assert "Left only" in page
        assert "Right only" not in page
