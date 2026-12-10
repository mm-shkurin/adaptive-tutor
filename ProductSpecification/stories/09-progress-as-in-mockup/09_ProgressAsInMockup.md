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
- Узлы графа и строки слабых окрашены теми же тремя полосами, что легенда (≥70 / 40–69 / &lt;40).
- Четыре статы: среднее усвоение, слабые темы (счётчик &lt;70), сессии за неделю (≤7 дней), викторины пройдены.
- Выбор темы открывает «Викторина по теме» и «Спросить в чате».
- `weak_topic_count` и `weak_topics` = mastery &lt; 70; счётчик = длина списка.
- Сессии за неделю — отдельные активные дни ≤7.
- Серия из 3 examiner grades → topic name `Экзаменатор` на этом material_id; mastery = round(100 × correct / 3).
- Пока серия &lt;3 grades: topic «Экзаменатор» не создаётся и не обновляется; прежний finished row (если был) не трогается; отдельной examiner-строки в активности до завершения серии нет.
- Новая завершённая серия на том же материале заменяет предыдущую по latest finish.
- Quiz topics и «Экзаменатор» — разные ключи `(material_id, topic)`; не затирают друг друга.
- Обычные сообщения чата % не меняют.
- Lead: «Knowledge Tracer собирает ответы из чата и викторин в карту тем» (нет отдельного сервиса).
- Активность показывает недавние quiz / chat / examiner (examiner — после finished series).
- Гость: `GET /api/v1/progress` без сессии → 404 `progress_not_found` (тот же absent-shape, что чужой material).

## Validation Rules

| Field | Rule |
|-------|------|
| material query | Свой материал или 404 `progress_not_found` |
| weak threshold | mastery &lt; 70 |
| sessions_this_week | 0…7 distinct active days |
| examiner series | Exactly 3 grades; mastery = round(100 × correct_count / 3) |
| auth | No bearer / unauthorized → 404 `progress_not_found` |

## Screen States

- Progress loading / ready / error+retry
- Topic selected (detail actions)
- Empty topics / empty weak

## Core Requirements

- Пересмотр AFK D2/D3 истории 3; D4 без изменений.
- **Supersedes story 3 progress rule:** examiner finishes map to topic «Экзаменатор» only; citation→quiz-topic mastery updates do not apply in story 9.
- Рёбра только UI; API edges не обязателен; граф рендерится SVG.
- Mastery = last score channel: quiz finish **or** finished examiner series as topic «Экзаменатор».
- `pick_latest` per `(material_id, topic name)`.
