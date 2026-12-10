# Carryover — Story 9

## Unsigned progress is absent-shaped (2026-12-10)

**Quirk:** Unsigned `GET /api/v1/progress` returns 404 `progress_not_found`, same as a foreign `material` filter.
**Where:** `adapters/http/progress.py`
**Implication:** Guest tests assert the progress missing body, not 401.
**From:** discussion (discussion)

## OpenChat reuses newest chat (2026-12-10)

**Quirk:** A second examiner series on the same material needs `POST /api/v1/chats`, not `/chats/open`.
**Where:** `usecase/chat/open_chat.py` + `examiner_turn.py`
**Implication:** Replace-series / restart-after-stop flows create a new chat id.
**From:** AFK AC gaps (discussion)

## Examiner finished_at from third grade (2026-12-10)

**Quirk:** Postgres progress uses the third grade line `created_at` as examiner `finished_at`.
**Where:** `adapters/storage/chat_store.py`
**Implication:** Do not stamp finishes at progress-read time.
**From:** AFK AC gaps (discussion)

## CountingChatStore port pass-through (2026-12-10)

**Quirk:** New `ChatStore` methods must be forwarded on `CountingChatStore`.
**Where:** `acceptance/support/counting_chat_store.py`
**Implication:** Missing delegates break AcceptanceServer progress.
**From:** AFK AC gaps (discussion)
