# ERICA OS

Тип артефакта: FLAGSHIP ARCHITECTURE. Статус зрелости: MIXED MATURITY (см. таблицу компонентов). Статус реализации: реализованные компоненты — PRIVATE (agent runtime, local inference, Arduino bridge, service supervision, tests). Публичный репозиторий: санитизированные доказательства и архитектура.

ERICA OS — активно разрабатываемая local-first киберфизическая runtime-среда и архитектура. Зрелость классифицируется отдельно для каждого компонента, а не единым ярлыком для всего проекта, согласно [Модели доказательств](../../architecture/evidence/EVIDENCE_MODEL.md). Один проект может одновременно содержать компоненты со статусами CONCEPT, ARCHITECTURE и IMPLEMENTED — PRIVATE. Отсутствие артефакта в публичном репозитории не означает CONCEPT: это означает, что он не был сюда экспортирован.

## Область системы

Слои: L0 Physical, L1 Embedded, L2 Edge, L3 Network, L4 Data/Knowledge, L5 Intelligence, L6 Evolution.

Основной цикл: Observe → State → Understand → Decide → Act → Verify → Measure → Learn → Improve.

## Реализованные компоненты

| Компонент | Статус | Уровень доказательств | Основание |
|---|---|---|---|
| Agent runtime (CoreAgent) | IMPLEMENTED — PRIVATE | FILE-VERIFIED | Исходники непосредственно изучены: core/agent.py, models/model_manager.py, models/router.py, логика provider fallback chain |
| Local inference (llama-server + Qwen2.5-0.5B GGUF) | IMPLEMENTED — PRIVATE | FILE-VERIFIED | Непосредственно изучены файл модели и systemd unit (port 8090, ctx 2048, ProtectSystem=strict) |
| Edge/Arduino bridge (Flask/SocketIO/pyserial) | IMPLEMENTED — PRIVATE | FILE-VERIFIED | Исходники reconnect logic и serial parsing непосредственно изучены |
| Service supervision (systemd units, Raspberry Pi host) | IMPLEMENTED — PRIVATE (только состояние enabled) | FILE-VERIFIED (unit files); SELF-REPORTED (список enabled) | Unit files непосредственно изучены; вывод systemctl list-unit-files отдельного хоста содержит ericaos-llm.service, flask.service, tailscaled.service со статусом enabled. enabled не означает running; работающие процессы не наблюдались |
| Automated tests (CoreAgent) | IMPLEMENTED — PRIVATE | EXECUTED / TESTED | Два pytest-файла непосредственно изучены; сохранённый bootstrap log содержит 5 passed, 8 warnings, а .pytest_cache подтверждает предыдущее выполнение |

## Архитектурные компоненты

| Компонент | Статус | Основание |
|---|---|---|
| Layer contracts (L0-L6) | ARCHITECTURE | [Контракты уровней](../../architecture/LAYER_CONTRACTS.md) |
| AI authority contract | ARCHITECTURE | [Контракт полномочий ИИ](../../architecture/security/AI_AUTHORITY_CONTRACT.md) |
| CPS control loop / deterministic actuation boundary | ARCHITECTURE | [Контур управления CPS](../../architecture/cps/CPS_CONTROL_LOOP.md); прошивка/код исполнительных механизмов в рамках этого проекта не изучались. См. связанный private firmware в [Deterministic Controller](../deterministic-controller/README.md) |
| Physical integration (sensors/actuators/dosing) | CONCEPT / R&D | [UNRESOLVED_SPEC: Requires Hardware/Code Verification]; в рамках этого проекта не изучено |
| Evolution loop | ARCHITECTURE | [Инженерная эволюция](../../architecture/evolution/README.md) |

## Связанный инструмент инженерного workflow

[ERICAOS Engineering Intelligence](../ericaos-engineering-intelligence/README.md) — отдельно ограниченный локальный CLI для задач/планов/доказательств/отчётов. Это не core runtime ERICA OS, он не исполняет сгенерированные моделью команды и не владеет оркестрацией платформы или физическим управлением.

## Архитектура runtime и интеллекта

- [Архитектура runtime и узлов ERICA OS](../../architecture/intelligence/ERICA_RUNTIME_AND_NODE_ARCHITECTURE.md) — маршрутизация задач, ответственность узлов, сессии по запросу, слои контекста, полномочия инструментов и границы восстановления.
- [Маршрутизация контекста и бенчмарк runtime](../../architecture/intelligence/CONTEXT_ROUTING_AND_RUNTIME_BENCHMARK.md) — исторические измерения неуспешного запроса и предлагаемый контролируемый benchmark; измеренное сокращение токенов не заявляется.
- Мобильный и многоузловой runtime остаётся целевой архитектурой. Это не верифицированное распределённое развёртывание.

## Доказательства

Не трактуйте IMPLEMENTED — PRIVATE выше как PARTIAL IMPLEMENTATION публичного репозитория. Это означает, что артефакт непосредственно изучался в частной инженерной среде и не был экспортирован, санитизирован или проверен на публичную воспроизводимость.

## Границы верификации

Ни один компонент не достиг RUNTIME-VERIFIED или PUBLIC-VERIFIED: во время аудита не наблюдался живой процесс или listening service ни одного компонента ERICA OS, и ни один артефакт не экспортирован в этот репозиторий с воспроизводимыми инструкциями.

## Известные пробелы

Под этим проектом не найдены private evidence физической интеграции (датчики/исполнительные механизмы/дозирование). Код enforcement границы CPS actuation не найден ни в одной из изученных сред.

## Воспроизводимость

Public Reproducibility: отсутствует (PUBLIC-VERIFIED не достигнут).

## Публичная / закрытая граница

Закрыто: CoreAgent, Arduino bridge, systemd units, test logs. Публично: эта страница проекта и связанные канонические архитектурные документы:

- [Контракты уровней](../../architecture/LAYER_CONTRACTS.md)
- [Контур управления CPS](../../architecture/cps/CPS_CONTROL_LOOP.md)
- [Контракт полномочий ИИ](../../architecture/security/AI_AUTHORITY_CONTRACT.md)
