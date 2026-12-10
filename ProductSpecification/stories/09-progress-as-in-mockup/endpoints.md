# Progress mockup fidelity — API

## Changed

### `GET /api/v1/progress`

- `weak_topics` / `weak_topic_count`: mastery **&lt; 70** (was &lt; 40).
- `topics` may include topic name `Экзаменатор` after a finished examiner series on that material.
- Sessions / materials / activity kinds unchanged; no required `edges` field (decorative edges are FE-only).

## Observable examiner effect

After `EXAMINER_SERIES` (3) grades on a chat for material M, progress for the owner shows a topic `{ name: "Экзаменатор", material_id: M, mastery: round(100 * correct/3) }` (or updates it if newer than prior examiner finish on M).
