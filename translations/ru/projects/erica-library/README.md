# ERICA Library — подсистема знаний и доказательств

Тип артефакта: ERICA OS SUBSYSTEM PROFILE. Статус проекта: MIXED MATURITY. Статус зрелости: MIXED (текущий срез Go Library исторически проходил локальные тесты; исторические Python-кандидаты не верифицированы). Публичный репозиторий: архитектура и provenance; исходники Library runtime здесь не опубликованы.

## Роль системы

ERICA Library — подсистема знаний, источников, извлечения, provenance и доказательств, связанная с ERICA OS. Профиль фиксирует одну линию развития подсистемы. Он не создаёт вторую платформу, конкурирующее приложение документов или независимую авторитетную базу данных.

Предполагаемый конвейер:

SOURCE REGISTRY → READ-ONLY COLLECTION → ORIGINAL OBJECT PRESERVATION → FORMAT-AWARE EXTRACTION / SHREDDER → SQLITE METADATA + FTS5 → EVIDENCE REVIEW → APPROVED KNOWLEDGE / RETRIEVAL

## Связанные поколения и компоненты

| Название | Роль | Историческое решение / граница зрелости |
|---|---|---|
| Smart Library | Более ранний кандидат реализации библиотеки знаний | Предварительное решение ADAPT от 2026-11-13; поведение источника, схема и безопасность требуют сравнения |
| ERICA Library v1 | Спецификация подсистемы знаний и целевая архитектура | Спецификация существует; это не доказывает развёртывание каждого этапа |
| Shredder | Компонент извлечения с учётом формата и обработки типизированных блоков | Использовать существующий субстрат Go Library/object store/SQLite; первый срез ограничен read-only, последующие адаптеры вводятся поэтапно |
| Knowledge Forge | Кандидат последующей консолидации/каталогизации | Наблюдавшаяся реализация использует существующую выходную директорию ingestion; это не сборщик исходных источников |
| Knowledge Graph | Слой отношений и прослеживаемости | Целевая архитектура; связи графа должны сохранять привязку к источникам и быть проверяемыми |
| Knowledge Graph Navigator | Отдельный исторический кандидат навигации/инструментов | См. [профиль](../knowledge-graph-navigator/README.md); не считать текущим runtime графа |

## Текущая линия Go Library

Отчёт о функциональном состоянии ERICA от 2026-11-13 фиксировал локально протестированный целевой срез Go с:

- регистрацией источников и ограниченным извлечением текста;
- content-addressed object storage;
- SQLite metadata и FTS5 search;
- состояниями проверки Evidence и Knowledge;
- HTTP API для источников, ingestion, поиска и проектных записей;
- долговременным состоянием workflow/task и локальными механизмами backup/restore в более широкой целевой версии Go.

В отчёте это описано как локальная/частная реализация. Код не включён в публичный SEP, поэтому публичная воспроизводимость не установлена. Это датированная историческая запись статуса, а не утверждение о текущем работающем runtime.

## Архитектурные правила

- Хранить исходные байты отдельно от извлечённого текста, нормализованных записей, AI summaries и одобренных знаний.
- Сохранять идентичность источника, версию, hash и стабильные locators через этапы extraction/retrieval.
- Отделять авторитет SQLite metadata от пересобираемых FTS5 projections.
- В дизайне Go Library исходное object store остаётся авторитетным хранилищем байтов источников.
- Вывод ИИ не становится авторитетным только потому, что его проиндексировали.
- Review/approval — это переход состояния, а не синоним verification.
- Публичный SEP документирует контракты и границы доказательств; он не владеет состоянием runtime ERICA OS.

## Связанная поверхность обнаружения и чтения

[Engineering Knowledge Hub](../engineering-knowledge-hub/README.md) — отдельный интерфейс обнаружения репозиториев и чтения. Он сохраняет commit/tree/blob provenance для явно указанных публичных snapshots, однако изученная версия не реализует private vault, полнотекстовую индексацию каждого snapshot или канонический semantic graph. Его нельзя смешивать с object store ERICA Library или конвейером одобренных знаний. Сводная модель данных: [Knowledge Provenance Architecture](../../architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md).

## Связь с каталогом CEA Local Server

[CEA Local Server Runtime](../cea-local-server/README.md) содержит отдельный Markdown scanner и прототип SQLite/FTS5 catalog. Это линия приложения CEA, а не Go-реализация ERICA Library. Изученный CEA HTTP server напрямую вызывает свой scanner; отдельный SQLite index engine не показан подключённым к этим маршрутам. Общая база, source root или runtime-интеграция не предполагаются.

## Интеграция и недопущение дублирования

- Go Library является доменом ERICA OS, а не второй базой данных/приложением, конкурирующим с ERICA.
- Shredder — процессор извлечения, который должен использовать существующие storage/state contracts Library.
- Knowledge Forge находится после ingestion; не объединяйте collection, extraction, consolidation и graph construction в один непрозрачный этап.
- Knowledge Graph Navigator — отдельный исторический кандидат и должен пройти сравнение schema/provenance до повторного использования.
- Smart Library не считается автоматически тем же поколением кода, что ERICA Library v1 или текущая Go Library.

## Следующие этапы верификации

1. Закрепить каждое поколение Python/Go за точным source root, ревизией и идентичностью источника.
2. Сравнить схемы и поля provenance до адаптации Smart Library.
3. Изучить и протестировать upstream ingestion dependency, которую использует Knowledge Forge.
4. Проверить контракты Shredder processor, безопасность archive/path, idempotency, cancellation и output validation.
5. Проверить сквозной путь source → extraction → search → evidence review → approved knowledge.
6. Независимо проверить backup/restore.
7. Экспортировать санитизированное воспроизводимое подмножество до присвоения статуса PUBLIC-VERIFIED.

Публичное развёртывание, полный knowledge graph или end-to-end production pipeline не заявляются.
