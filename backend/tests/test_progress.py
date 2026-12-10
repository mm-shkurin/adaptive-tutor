from uuid import uuid4

from tests.presentation_flow import PROGRESS_MISSING
from tests.quiz_flow import ada, advance, answer, neighbour, post_quiz, ready_pdf, valid_body
from tests.test_presentation_chat import open_chat, send_question
from tests.support import bearer, build


def read(bundle, token, material=None):
    params = {} if material is None else {"material": str(material)}
    return bundle.client.get("/api/v1/progress", headers=bearer(token), params=params)


def send_chat(bundle, token, chat_id, text):
    bundle.tutor.script("По материалу.")
    return bundle.client.post(
        f"/api/v1/chats/{chat_id}/messages",
        headers={**bearer(token), "Idempotency-Key": str(uuid4())},
        json={"text": text, "mode": "professor", "model": "auto"},
    )


def finish_named(bundle, token, document_id, topic, count, correct):
    bundle.quiz_tutor.script(valid_body(count))
    quiz_id = post_quiz(bundle, token, document_id, count, topic=topic).json()["id"]
    from tests.quiz_flow import read as read_quiz

    detail = read_quiz(bundle, token, quiz_id).json()
    answered = 0
    while detail["status"] == "take":
        pick = 0 if answered < correct else 1
        chosen = detail["questions"][detail["current_index"]]["choices"][pick]["id"]
        answer(bundle, token, quiz_id, chosen)
        detail = advance(bundle, token, quiz_id).json()
        answered += 1
    assert detail["status"] == "result"
    return detail


def test_progress_foreign_material_filter():
    bundle = build()
    token, _ = ada(bundle)
    _, neighbour_owner = neighbour(bundle)
    foreign = ready_pdf(bundle, neighbour_owner, "secret.pdf")
    response = read(bundle, token, foreign.id)
    assert response.status_code == 404
    assert response.json() == PROGRESS_MISSING


def test_progress_guest_is_absent():
    bundle = build()
    response = bundle.client.get("/api/v1/progress")
    assert response.status_code == 404
    assert response.json() == PROGRESS_MISSING


def test_incomplete_examiner_series_skips_examiner_topic():
    bundle = build()
    token, owner = ada(bundle)
    document = ready_pdf(bundle, owner, "half.pdf")
    chat_id = open_chat(bundle, token, str(document.id)).json()["id"]
    started = _examiner_start(bundle, token, chat_id, "half-start")
    assert started.status_code == 200
    graded = _examiner_grade(bundle, token, chat_id, "c1", "half-grade")
    assert graded.status_code == 200
    body = read(bundle, token).json()
    assert all(row["name"] != "Экзаменатор" for row in body["topics"])


def test_progress_weak_topics_and_count():
    bundle = build()
    token, owner = ada(bundle)
    low = ready_pdf(bundle, owner, "a.pdf")
    mid = ready_pdf(bundle, owner, "b.pdf")
    high = ready_pdf(bundle, owner, "c.pdf")
    finish_named(bundle, token, low.id, "weak topic", 8, 2)
    finish_named(bundle, token, mid.id, "mid topic", 8, 4)
    finish_named(bundle, token, high.id, "strong topic", 5, 4)
    body = read(bundle, token).json()
    assert body["weak_topic_count"] == 2
    assert len(body["weak_topics"]) == 2
    names = {row["name"] for row in body["weak_topics"]}
    assert names == {"weak topic", "mid topic"}
    assert {row["mastery"] for row in body["weak_topics"]} == {25, 50}
    assert len(body["topics"]) == 3
    assert "edges" not in body


def _examiner_start(bundle, token, chat_id, key):
    bundle.tutor.script("Вопрос экзаменатора")
    return bundle.client.post(
        f"/api/v1/chats/{chat_id}/messages",
        headers={**bearer(token), "Idempotency-Key": key},
        json={"mode": "examiner", "model": "auto"},
    )


def _examiner_grade(bundle, token, chat_id, choice_id, key):
    return bundle.client.post(
        f"/api/v1/chats/{chat_id}/messages",
        headers={**bearer(token), "Idempotency-Key": key},
        json={"choice_id": choice_id, "mode": "examiner", "model": "auto"},
    )


def _finish_examiner(bundle, token, chat_id, choices, prefix):
    for index, choice in enumerate(choices):
        started = _examiner_start(bundle, token, chat_id, f"{prefix}-start-{index}")
        assert started.status_code == 200
        graded = _examiner_grade(bundle, token, chat_id, choice, f"{prefix}-grade-{index}")
        assert graded.status_code == 200


def test_examiner_series_feeds_progress_topic():
    bundle = build()
    token, owner = ada(bundle)
    document = ready_pdf(bundle, owner, "exam.pdf")
    chat_id = open_chat(bundle, token, str(document.id)).json()["id"]
    _finish_examiner(bundle, token, chat_id, ("c1", "c1", "c2"), "ex")
    body = read(bundle, token).json()
    examiner = next(row for row in body["topics"] if row["name"] == "Экзаменатор")
    assert examiner["mastery"] == 67
    assert examiner["material_id"] == str(document.id)
    assert any(row["name"] == "Экзаменатор" for row in body["weak_topics"])
    assert any(row["kind"] == "examiner" for row in body["activity"])


def test_incomplete_examiner_series_omits_examiner_activity():
    bundle = build()
    token, owner = ada(bundle)
    document = ready_pdf(bundle, owner, "half-act.pdf")
    chat_id = open_chat(bundle, token, str(document.id)).json()["id"]
    started = _examiner_start(bundle, token, chat_id, "half-act-start")
    assert started.status_code == 200
    graded = _examiner_grade(bundle, token, chat_id, "c1", "half-act-grade")
    assert graded.status_code == 200
    body = read(bundle, token).json()
    assert all(row["kind"] != "examiner" for row in body["activity"])


def _create_chat(bundle, token, document_id):
    return bundle.client.post(
        "/api/v1/chats",
        headers=bearer(token),
        json={"document_id": str(document_id)},
    )


def test_newer_examiner_series_replaces_prior_on_same_material():
    bundle = build()
    token, owner = ada(bundle)
    document = ready_pdf(bundle, owner, "replace.pdf")
    first = _create_chat(bundle, token, document.id)
    assert first.status_code == 201
    _finish_examiner(bundle, token, first.json()["id"], ("c1", "c1", "c2"), "first")
    assert next(row["mastery"] for row in read(bundle, token).json()["topics"] if row["name"] == "Экзаменатор") == 67
    bundle.clock.advance(60)
    second = _create_chat(bundle, token, document.id)
    assert second.status_code == 201
    assert second.json()["id"] != first.json()["id"]
    _finish_examiner(bundle, token, second.json()["id"], ("c1", "c1", "c1"), "second")
    body = read(bundle, token).json()
    examiners = [row for row in body["topics"] if row["name"] == "Экзаменатор"]
    assert len(examiners) == 1
    assert examiners[0]["mastery"] == 100
    assert examiners[0]["material_id"] == str(document.id)


def test_quiz_topic_and_examiner_coexist_on_same_material():
    bundle = build()
    token, owner = ada(bundle)
    document = ready_pdf(bundle, owner, "both.pdf")
    finish_named(bundle, token, document.id, "Интегралы", 5, 4)
    chat_id = open_chat(bundle, token, str(document.id)).json()["id"]
    _finish_examiner(bundle, token, chat_id, ("c1", "c1", "c2"), "coexist")
    names = {row["name"] for row in read(bundle, token).json()["topics"]}
    assert names == {"Интегралы", "Экзаменатор"}


def test_ordinary_chat_does_not_change_mastery():
    bundle = build()
    token, owner = ada(bundle)
    document = ready_pdf(bundle, owner, "chat-only.pdf")
    finish_named(bundle, token, document.id, "Матрицы", 5, 4)
    before = read(bundle, token).json()
    chat_id = open_chat(bundle, token, str(document.id)).json()["id"]
    send_chat(bundle, token, chat_id, "просто вопрос")
    send_chat(bundle, token, chat_id, "ещё вопрос")
    after = read(bundle, token).json()
    assert after["topics"] == before["topics"]
    assert after["average_mastery"] == before["average_mastery"]
    assert after["weak_topic_count"] == before["weak_topic_count"]


def test_progress_sessions_count_distinct_days():
    bundle = build()
    token, owner = ada(bundle)
    document = ready_pdf(bundle, owner, "study.pdf")
    bundle.clock.advance(-86400)
    chat_id = open_chat(bundle, token, str(document.id)).json()["id"]
    send_chat(bundle, token, chat_id, "yesterday")
    bundle.clock.advance(86400)
    finish_named(bundle, token, document.id, "today", 5, 5)
    send_chat(bundle, token, chat_id, "today one")
    send_chat(bundle, token, chat_id, "today two")
    body = read(bundle, token).json()
    assert body["sessions_this_week"] == 2