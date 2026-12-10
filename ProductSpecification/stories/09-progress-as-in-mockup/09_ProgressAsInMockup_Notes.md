# Прогресс как в мокапе — Notes

## Warnings

### Functional Warnings
- Мокап показывает 12 сессий — продукт оставляет ≤7 (D4). Не копировать число из HTML.
- Тема экзаменатора названа **«Экзаменатор»** (нет topic на examiner Q в домене). Не изобретать NLP по тексту вопроса в этой истории.
- pick_latest между quiz topic и «Экзаменатор» — разные ключи; викторина по «Интегралы» не затирается серией экзаменатора.

### UI/UX Warnings
- Рёбра декоративные: layout может быть фиксированным/эвристическим; не обещать семантику связей.
- Убрать четвёртый цвет «опора» из легенды, даже если мокап его рисует.

### Technical Warnings
- Postgres chat lines должны отдавать examiner series finishes; memory store — тот же порт.
- FE не должен повторно фильтровать weak к &lt;40 после того, как API отдаёт &lt;70.

## Suggestions

- Позже: реальные рёбра по co-occurrence; topic из examiner citation → quiz topic.

## Hazard fold (AFK)

- IDOR material filter already guarded — keep.
- No new PII in progress payload.
- Formal `/hazard-scan` / `/spec-skeptic` parked optional (same as story 3 AFK).
