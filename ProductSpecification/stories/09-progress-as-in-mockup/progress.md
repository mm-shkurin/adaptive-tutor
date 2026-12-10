# Story 9: Прогресс как в мокапе — Progress

AFK started 2026-12-10 ~22:21 (+06). Branch `features/progress-as-mockup`.
Blockers parked: `afk-blockers.md` (merge / optional skeptic / hazard / live Docker poke).

## Spec

- [x] interview (2026-12-10; confirmed «все»)
- [x] story (`09_ProgressAsInMockup.md` + Notes)
- [x] api-spec (`endpoints.md` + `progress.yaml` weak threshold)
- [x] test-spec (Tier 1 below; provisional tiers)
- [ ] hazard-scan formal — parked optional → `afk-blockers.md`
- [x] spec-skeptic 2026-12-10 — block folded: interview+story align on «Экзаменатор»; guest/partial/formula in AC

## Tier 1 — Backend

- [x] weak threshold &lt;70 in domain + API tests
- [x] examiner series → topic «Экзаменатор» on progress
- [x] sessions still ≤7 / distinct days (existing test stays green)
- [x] commit behavior + this progress
- [x] refactor — extract graph layout/SVG; domain unit tests for weak/examiner

## Tier 1 — Frontend

- [x] weak list/count uses API (&lt;70); stop client &lt;40 refilter
- [x] decorative knowledge graph (edges) + legend without «опора»
- [x] lead copy closer to mockup
- [x] vitest for weak &lt;70 + graph smoke
- [x] selenium weak band updated to &lt;70
- [x] commit / refactor
- [x] weak list band colors (mid vs bad) + empty copy &lt;70%

## AFK queue (AC gaps) — 2026-12-10 ~22:21

- [x] Postgres examiner `finished_at` = 3rd grade line stamp (not read-time `_now()`)
- [x] Newer finished examiner series replaces prior on same material (API + storage)
- [x] Activity emits examiner only after finished series; omit when incomplete
- [x] Quiz topic + «Экзаменатор» coexist on same material
- [x] Ordinary chat does not change mastery
- [x] `pick_latest` unit coverage
- [x] CountingChatStore delegates `examiner_topic_finishes` (AcceptanceServer)
- [x] Selenium: lead + empty copy + graph edges + legend without «опора»
- [x] Vitest: bandFill medium/weak + weakScoreClass + empty view
- [x] commit behavior + this progress
- [x] refactor — extract `tests/examiner_flow.py`

## Human later

- [ ] Merge `features/progress-as-mockup` → `dev` → `afk-blockers.md`
- [ ] Optional `/spec-skeptic 9 spec`
- [ ] Selenium progress against live stack when Docker is on
