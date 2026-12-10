from datetime import datetime, timezone
from uuid import uuid4

from domain.chat.chat import Chat, EXAMINER_SERIES
from domain.chat.choice import Choice
from domain.presentation.progress_math import (
    EXAMINER_TOPIC,
    TopicFinish,
    examiner_topic_finish,
    pick_latest_topics,
    weak_topics,
)


def _finish(mastery: int) -> TopicFinish:
    return TopicFinish(uuid4(), "doc", f"t{mastery}", mastery, None)


def test_weak_topics_include_medium_below_seventy():
    rows = (_finish(30), _finish(45), _finish(80))
    weak = weak_topics(rows)
    assert {row.mastery for row in weak} == {30, 45}


def test_examiner_topic_finish_needs_full_series():
    document_id = uuid4()
    chat = Chat.stored(uuid4(), document_id, "Algebra", ())
    choices = (Choice("c1", "a"), Choice("c2", "b"), Choice("c3", "c"), Choice("c4", "d"))
    for index in range(EXAMINER_SERIES - 1):
        chat, _ = chat.record_examiner_question(f"Q{index}", choices, "c1")
        chat, _ = chat.record_examiner_grade("c1" if index == 0 else "c2", 1)
    assert examiner_topic_finish(chat, datetime.now(timezone.utc)) is None
    chat, _ = chat.record_examiner_question("Qlast", choices, "c1")
    chat, _ = chat.record_examiner_grade("c1", 1)
    finished = examiner_topic_finish(chat, datetime(2024, 5, 6, tzinfo=timezone.utc))
    assert finished is not None
    assert finished.topic == EXAMINER_TOPIC
    assert finished.material_id == document_id
    assert finished.mastery == 67


def test_pick_latest_keeps_newer_finish_and_distinct_keys():
    material = uuid4()
    older = TopicFinish(
        material, "doc", EXAMINER_TOPIC, 67, datetime(2024, 5, 6, tzinfo=timezone.utc)
    )
    newer = TopicFinish(
        material, "doc", EXAMINER_TOPIC, 100, datetime(2024, 5, 7, tzinfo=timezone.utc)
    )
    quiz = TopicFinish(
        material, "doc", "Интегралы", 80, datetime(2024, 5, 8, tzinfo=timezone.utc)
    )
    picked = pick_latest_topics((older, newer, quiz))
    by_name = {row.topic: row.mastery for row in picked}
    assert by_name == {EXAMINER_TOPIC: 100, "Интегралы": 80}
