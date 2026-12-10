# Carryover — Story 9

## Unsigned progress is absent-shaped (2026-12-10)

**Quirk:** Unsigned `GET /api/v1/progress` returns 404 `progress_not_found`, same as a foreign `material` filter.
**Where:** `adapters/http/progress.py`
**Implication:** Guest tests assert the progress missing body, not 401.
**From:** discussion (discussion)
