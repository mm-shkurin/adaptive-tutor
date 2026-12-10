# Story 9: Прогресс как в мокапе — Progress

AFK continued 2026-12-10 ~22:33 (+06). Branch `features/progress-as-mockup`.
Blockers: `afk-blockers.md` (merge / optional skeptic / hazard / live Docker poke).

## Spec

- [x] interview (2026-12-10; confirmed «все»)
- [x] story (`09_ProgressAsInMockup.md` + Notes)
- [x] api-spec (`endpoints.md` + `progress.yaml` weak threshold)
- [x] test-spec (Tier 1; Tier 2 empty → n/a)
- [ ] hazard-scan formal — parked optional → `afk-blockers.md`
- [x] spec-skeptic 2026-12-10 — block folded

## Tier 1 — Backend

- [x] weak threshold &lt;70 in domain + API tests
- [x] examiner series → topic «Экзаменатор» on progress
- [x] sessions still ≤7 / distinct days
- [x] Postgres examiner `finished_at` from 3rd grade line
- [x] newer series replaces prior; incomplete keeps prior
- [x] quiz + Экзаменатор coexist; ordinary chat ≠ mastery
- [x] own `?material=` scopes topics
- [x] CountingChatStore delegates examiner finishes
- [x] commit behavior + refactor (`examiner_flow.py`)

## Tier 1 — Frontend

- [x] weak list/count uses API (&lt;70); mid/bad bands; empty &lt;70%
- [x] decorative graph edges + clickable SVG nodes + legend without «опора»
- [x] lead copy; material chip scopes topics
- [x] loading/error/expired load-state helpers + vitest
- [x] selenium: weak band, lead/empty/edges, graph→actions, material chip
- [x] commit / refactor

## Human later

- [ ] Merge `features/progress-as-mockup` → `dev` → `afk-blockers.md`
- [ ] Optional `/spec-skeptic 9 spec`
- [ ] Selenium progress against live stack when Docker is on

## Ready for merge

Tier 1 AC + screen states covered in-repo (AcceptanceServer). No Tier 2 drafted — phases use `✅/n/a`.
