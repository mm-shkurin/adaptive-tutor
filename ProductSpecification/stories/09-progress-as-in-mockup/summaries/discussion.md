## discussion (2026-12-10)

**Decision:** Examiner mastery attaches to synthetic topic «Экзаменатор» per material after exactly 3 grades (`round(100×correct/3)`), not citation→quiz-topic routing from story 3.
**Why:** Examiner questions have no topic label; inventing NLP blocked delivery and contradicted the shipped AFK path.
**Where applied:** `progress_math.examiner_topic_finish`, interview + `09_ProgressAsInMockup.md`, skeptic fold.

## discussion (2026-12-10)

**Decision:** Weak list/counter use mastery &lt;70%; graph edges are decorative FE-only; sessions stay distinct days ≤7.
**Why:** Align mockup weak medium rows without inventing a graph edge model or inflating sessions past D4.
**Where applied:** `progress.yaml`, `progress_math.weak_topics`, `TopicNodesCard` / `KnowledgeGraphSvg`.

## discussion (2026-12-10)

**Quirk:** Unsigned `GET /api/v1/progress` returns 404 `progress_not_found` (same body as foreign material), not 401.
**Where:** `adapters/http/progress.py` raises `ProgressNotFound` from `Unauthorized`.
**Implication:** Guest and IDOR tests both assert the absent-shape, not an auth challenge.
