# Story 9: Прогресс как в мокапе — Progress

AFK started 2026-12-10 ~21:53 (+06). Branch `features/progress-as-mockup`. Docker off — no live poke.

## Spec

- [x] interview (2026-12-10; confirmed «все»)
- [x] story (`09_ProgressAsInMockup.md` + Notes)
- [x] api-spec (`endpoints.md` + `progress.yaml` weak threshold)
- [x] test-spec (Tier 1 below; provisional tiers)
- [ ] hazard-scan formal — parked optional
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

## AFK note 2026-12-10 ~22:00

Tier 1 closed; merged to `dev`; skeptic fold landed.

## Human later

- [ ] Merge `features/progress-as-mockup` → `dev`
- [ ] Optional `/spec-skeptic 9 spec`
- [ ] Selenium progress against live stack when Docker is on
