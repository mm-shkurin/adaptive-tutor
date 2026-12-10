# Story 9 — AFK blockers (parked)

Items that stop the delivery loop. Do **not** wait on these mid-AFK; resume code on non-blocked AC gaps.

| Blocker | Why parked | Owner |
|---------|------------|-------|
| Merge `features/progress-as-mockup` → `dev` | Explicit human gate; second session may still touch tree | Human |
| Optional `/spec-skeptic 9 spec` | Parked optional in Notes | Human |
| Formal `/hazard-scan` | Parked optional | Human |
| Selenium poke vs live Docker stack | Docker may be off; AcceptanceServer Selenium remains runnable | Human when infra up |

Unblocked work continues in `progress.md` under **AFK queue (AC gaps)**.
