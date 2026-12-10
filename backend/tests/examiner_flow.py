from tests.support import bearer


def examiner_start(bundle, token, chat_id, key):
    bundle.tutor.script("Вопрос экзаменатора")
    return bundle.client.post(
        f"/api/v1/chats/{chat_id}/messages",
        headers={**bearer(token), "Idempotency-Key": key},
        json={"mode": "examiner", "model": "auto"},
    )


def examiner_grade(bundle, token, chat_id, choice_id, key):
    return bundle.client.post(
        f"/api/v1/chats/{chat_id}/messages",
        headers={**bearer(token), "Idempotency-Key": key},
        json={"choice_id": choice_id, "mode": "examiner", "model": "auto"},
    )


def finish_examiner(bundle, token, chat_id, choices, prefix):
    for index, choice in enumerate(choices):
        started = examiner_start(bundle, token, chat_id, f"{prefix}-start-{index}")
        assert started.status_code == 200
        graded = examiner_grade(bundle, token, chat_id, choice, f"{prefix}-grade-{index}")
        assert graded.status_code == 200


def create_chat(bundle, token, document_id):
    return bundle.client.post(
        "/api/v1/chats",
        headers=bearer(token),
        json={"document_id": str(document_id)},
    )
