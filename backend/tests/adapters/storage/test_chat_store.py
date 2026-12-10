from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest

from adapters.storage.chat_store import PostgresChatStore
from domain.chat.chat import EXAMINER_SERIES, Chat
from domain.chat.choice import Choice
from domain.chat.source import Source
from domain.document.document import Document
from domain.presentation.progress_math import EXAMINER_TOPIC


class _Clock:
    def __init__(self, moment: datetime):
        self.moment = moment

    def now(self) -> datetime:
        return self.moment

    def advance(self, seconds: int) -> None:
        self.moment += timedelta(seconds=seconds)


def _complete_examiner(chat: Chat, picks: tuple[str, ...]) -> Chat:
    choices = (Choice("c1", "a"), Choice("c2", "b"), Choice("c3", "c"), Choice("c4", "d"))
    for index, pick in enumerate(picks):
        chat, _ = chat.record_examiner_question(f"Q{index}", choices, "c1")
        chat, _ = chat.record_examiner_grade(pick, 1)
    assert len(picks) == EXAMINER_SERIES
    return chat


@pytest.mark.asyncio
async def test_should_list_a_chat_bound_to_its_document(sessions, intake):
    owner_id = uuid4()
    document = Document.accepted("older.pdf", 2048).ready(1, 1)
    await intake.store(owner_id, document, b"pdf", str(uuid4()))
    chat = Chat.bound_to(document)
    created_at = datetime(2024, 5, 6, 7, 8, 9, tzinfo=timezone.utc)

    await PostgresChatStore(sessions).add(owner_id, chat, created_at)
    listed = await PostgresChatStore(sessions).list_for(owner_id)

    assert listed == (Chat.stored(chat.id, document.id, "older.pdf"),)
    assert listed[0].preview() is None
    assert listed[0].lines == ()


@pytest.mark.asyncio
async def test_should_keep_the_reply_lines_on_the_chat(sessions, intake):
    owner_id = uuid4()
    document = Document.accepted("lecture.pdf", 2048).ready(2, 2)
    await intake.store(owner_id, document, b"pdf", str(uuid4()))
    chat = Chat.bound_to(document)
    created_at = datetime(2024, 5, 6, 7, 8, 9, tzinfo=timezone.utc)
    store = PostgresChatStore(sessions)
    await store.add(owner_id, chat, created_at)
    updated, _lines = chat.record_grounded(
        "Why?",
        "qwen/qwen3-32b",
        "professor",
        (Source(page=4, text="piece-0"),),
        "Because the lecture says so.",
    )

    await store.save(owner_id, updated)
    listed = await store.list_for(owner_id)

    assert listed[0].preview() == "Why?"
    assert listed[0].lines[1].text == "Because the lecture says so."
    assert listed[0].lines[1].model == "qwen/qwen3-32b"
    assert listed[0].lines[1].mode == "professor"
    assert listed[0].lines[1].kind == "reply"
    assert listed[0].lines[1].page == 4
    assert listed[0].lines[1].sources == (Source(page=4, text="piece-0"),)


@pytest.mark.asyncio
async def test_should_return_person_send_times_for_progress(sessions, intake):
    owner_id = uuid4()
    document = Document.accepted("study.pdf", 2048).ready(1, 1)
    await intake.store(owner_id, document, b"pdf", str(uuid4()))
    chat = Chat.bound_to(document)
    created_at = datetime(2024, 5, 6, 7, 8, 9, tzinfo=timezone.utc)
    store = PostgresChatStore(sessions)
    await store.add(owner_id, chat, created_at)
    updated, _lines = chat.record_grounded(
        "hello",
        "qwen/qwen3-32b",
        "professor",
        (Source(page=1, text="piece-0"),),
        "reply",
    )
    await store.save(owner_id, updated)
    sends = await store.person_send_times(owner_id)
    assert len(sends) == 1
    assert isinstance(sends[0], datetime)


@pytest.mark.asyncio
async def test_examiner_finishes_use_third_grade_timestamp(sessions, intake):
    owner_id = uuid4()
    document = Document.accepted("exam.pdf", 2048).ready(1, 1)
    await intake.store(owner_id, document, b"pdf", str(uuid4()))
    clock = _Clock(datetime(2024, 5, 6, 7, 0, 0, tzinfo=timezone.utc))
    store = PostgresChatStore(sessions, clock)
    first = Chat.bound_to(document)
    await store.add(owner_id, first, clock.now())
    await store.save(owner_id, _complete_examiner(first, ("c1", "c1", "c2")))
    first_stamp = clock.now()
    clock.advance(120)
    second = Chat.bound_to(document)
    await store.add(owner_id, second, clock.now())
    await store.save(owner_id, _complete_examiner(second, ("c1", "c1", "c1")))
    finishes = await store.examiner_topic_finishes(owner_id)
    assert len(finishes) == 2
    by_mastery = {row.mastery: row for row in finishes}
    assert by_mastery[67].topic == EXAMINER_TOPIC
    assert by_mastery[67].finished_at.replace(tzinfo=timezone.utc) == first_stamp
    assert by_mastery[100].finished_at.replace(tzinfo=timezone.utc) == clock.now()
    assert by_mastery[100].finished_at > by_mastery[67].finished_at
