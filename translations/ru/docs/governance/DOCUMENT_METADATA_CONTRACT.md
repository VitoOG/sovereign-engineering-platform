# Контракт метаданных документов

Document ID: SEP-GOV-META-001

Тип артефакта: GOVERNANCE / METADATA CONTRACT

Статус зрелости: DESIGN

Статус полномочий: PROPOSED. Этот контракт дополняет, но не заменяет существующие поля Artifact Type, Maturity Status, Evidence Model и статусы уровня проекта.

## 1. Назначение

SEP использует несколько независимых вопросов для описания инженерного артефакта. Их нельзя сводить к одному составному статусу: что это за артефакт; какой тип утверждения он содержит; когда утверждение применимо; насколько зрелы артефакт или утверждение; какие доказательства подтверждают проверку; какими полномочиями обладает запись; на каком этапе жизненного цикла она находится; каково её текущее disposition.

Машиночитаемый контракт: [document-metadata.schema.json](../../schemas/document-metadata.schema.json). Начальный контролируемый реестр: [document-metadata.registry.json](document-metadata.registry.json).

## 2. Независимые оси метаданных

| Поле | Назначение | Значения / интерпретация |
|---|---|---|
| `artifact_type` | Тип записи | SPEC, MODEL, POLICY, SCHEMA, CASE STUDY, METHOD и т. д. |
| `claim_type` | Эпистемический или нормативный характер | FACT, OBSERVATION, INFERENCE, ASSUMPTION, HYPOTHESIS, DESIGN, REQUIREMENT, TARGET, MIXED. |
| `time_status` | Временная применимость | CURRENT, HISTORICAL, TARGET, SUPERSEDED. |
| `maturity_status` | Этап жизненного цикла | CONCEPT, HYPOTHESIS, DESIGN, IMPLEMENTATION, EXPERIMENT, MEASURED, VERIFIED, ENGINEERING KNOWLEDGE или NOT_APPLICABLE. См. [модель доказательств](../../architecture/evidence/EVIDENCE_MODEL.md). |
| `verification_level` | Сила доказательств инспекции или выполнения | CLAIMED, SELF-REPORTED, FILE-VERIFIED, EXECUTED / TESTED, PUBLIC-VERIFIED, UNRESOLVED. См. [модель доказательств](../../architecture/evidence/EVIDENCE_MODEL.md). |
| `authority_status` | Предложена ли запись как источник полномочий или принята в этом качестве | PROPOSED, APPROVED, CANONICAL, NOT_APPLICABLE. |
| `lifecycle_status` | Жизненный цикл документа | DRAFT, ACTIVE, SUPERSEDED, ARCHIVED. |
| `disposition` | Текущее состояние решения | OPEN, BLOCKED, REFUTED, CLOSED, NOT_APPLICABLE. |

Поля Artifact Type, Maturity Status и Verification Level остаются раздельными. Запись может быть SCHEMA со зрелостью DESIGN, иметь FILE-VERIFIED как непосредственно инспектированный файл и при этом оставаться PROPOSED, а не APPROVED или CANONICAL.

## 3. Прослеживаемость

Каждая зарегистрированная запись содержит стабильные `document_id` и относительный путь `document_path`, 40-символьную ревизию `reviewed_revision`, `source_refs` со стабильными ID из [реестра интеграции источников](../SOURCE_INTEGRATION_REGISTER.md), ссылки `supersedes` на предыдущие ID документов SEP и `evidence_refs` на записи evidence, measurements или experiments репозитория, где применимо.

Хэш или ревизия идентифицирует версию артефакта. Сам по себе он не доказывает смысловую корректность, подлинность, полноту или физическую валидность.

## 4. Доказательный gate

Записи со статусами MEASURED, VERIFIED или ENGINEERING KNOWLEDGE требуют ссылок на доказательства и соответствующего уровня выполнения/публичной верификации. Валидатор отклоняет такие утверждения о зрелости, если ссылка на доказательство отсутствует либо Verification Level ограничен CLAIMED, SELF-REPORTED, FILE-VERIFIED или UNRESOLVED.

Документам уровня DESIGN не требуется результат измерений. Однако проектные предположения, ссылки на источники и ограничения всё равно должны быть явными.

## 5. Граница валидации и принятия

`tools/validate_metadata.py` проверяет зарегистрированные записи, относительные пути репозитория и существование каждого `source_ref` в реестре источников. Набор contract tests проверяет JSON Schemas и типовые положительные/отрицательные fixtures.

Текущий реестр является начальным контролируемым подмножеством. Эта реализация не утверждает, что каждая старая Markdown-страница мигрирована или что каждый документ SEP прошёл аудит согласованности метаданных. Новые документы можно добавлять по мере их проверки; миграция старых материалов должна быть постепенной и основанной на доказательствах.

## 6. Неутверждения

Валидатор метаданных не определяет, истинно ли утверждение, подлинен ли источник, откалибровано ли измерение, безопасна ли физическая система или жизнеспособен ли проект коммерчески. Эти вопросы сохраняют собственные предметные требования к доказательствам и полномочиям.
