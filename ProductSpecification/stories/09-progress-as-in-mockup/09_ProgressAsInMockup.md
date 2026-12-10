# Прогресс как в мокапе

## Brief Description

Экран «Ваш прогресс» выровнен с мокапом там, где решили в интервью: SVG-граф с декоративными рёбрами, weak = mastery &lt;70, подпись про чат+викторины. Не копируем мокапные «12 сессий» и «база/опора». Экзаменатор кормит тему «Экзаменатор» (не citation→quiz topic). Tracer-сервиса нет.

## Flow

1. Студент открывает «Прогресс»; гость не читает progress.
2. Видит фильтр материалов, четыре статы, SVG-граф с рёбрами, слабые темы, активность.
3. Кликает тему (узел/строка) → «Викторина по теме» / «Спросить в чате».
4. После серии экзаменатора (3 оценки) на материале появляется «Экзаменатор» с mastery `round(100×correct/3)`.
5. Фильтр чужого material → `progress_not_found`.

## Acceptance Criteria

- SVG-граф: узлы + декоративные рёбра; легенда три полосы без «база/опора».
- Выбор темы открывает «Викторина по теме» и «Спросить в чате».
- `weak_topic_count` и `weak_topics` = mastery &lt; 70; счётчик = длина списка.
- Сессии за неделю — отдельные активные дни ≤7.
- Серия из 3 examiner grades → topic name `Экзаменатор` на этом material_id; mastery = round(100 × correct / 3).
- Неполная серия (&lt;3) не создаёт «Экзаменатор»; новая завершённая серия заменяет предыдущую по latest finish.
- Quiz topics и «Экзаменатор» — разные ключи `(material_id, topic)`; не затирают друг друга.
- Обычные сообщения чата % не меняют.
- Lead: Knowledge Tracer собирает ответы из чата и викторин в карту тем (нет отдельного сервиса).
- Активность показывает недавние quiz / chat / examiner события.
- Гость не открывает progress (как в истории 3).

## Validation Rules

| Field | Rule |
|-------|------|
| material query | Свой материал или 404 `progress_not_found` |
| weak threshold | mastery &lt; 70 |
| sessions_this_week | 0…7 distinct active days |
| examiner series | Exactly 3 grades; mastery = round(100 × correct_count / 3) |
| auth | Unsigned → no progress body (session gate as story 3) |

## Screen States

- Progress loading / ready / error+retry
- Topic selected (detail actions)
- Empty topics / empty weak

## Core Requirements

- Пересмотр AFK D2/D3 истории 3; D4 без изменений.
- Рёбра только UI; API edges не обязателен; граф рендерится SVG.
- Mastery = last score channel: quiz finish **or** finished examiner series as topic «Экзаменатор».
- `pick_latest` per `(material_id, topic name)`.
