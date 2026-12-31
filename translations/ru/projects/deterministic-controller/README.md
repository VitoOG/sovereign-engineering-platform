# Детерминированный киберфизический контроллер

Тип артефакта: PROJECT  
Статус зрелости: MIXED MATURITY

Статус реализации: РЕАЛИЗОВАННЫЕ КОМПОНЕНТЫ — PRIVATE (firmware, FSM test suite)  
Статус публичного репозитория: САНИТИЗИРОВАННЫЕ ДОКАЗАТЕЛЬСТВА / АРХИТЕКТУРА

## Область системы

Детерминированный контроллер с проверкой политики, в котором полномочия физического воздействия изолированы от рекомендаций ИИ. См. [Контур управления CPS](../../architecture/cps/CPS_CONTROL_LOOP.md) и [Контракт полномочий ИИ](../../architecture/security/AI_AUTHORITY_CONTRACT.md).

## Реализованные компоненты

| Компонент | Статус | Доказательства |
|---|---|---|
| Embedded firmware (IntegratedController.ino, ATmega4809) | IMPLEMENTED — PRIVATE | FILE-VERIFIED: сбор датчиков (2 x DHT11, 2 x DS18B20, pH, TDS, газ, поплавковый выключатель), неблокирующее планирование millis(), таблица калибровки pH + Nernst compensation, PWM-управление насосом и тиристором |
| Typed FSM runtime (src/runtime/fsm.py) | IMPLEMENTED — PRIVATE | EXECUTED / TESTED: сохранённый pytest log зафиксировал 8 passed для tests/test_fsm.py (guards переходов, история, метрики) |

## Архитектурные компоненты

| Компонент | Статус | Доказательства |
|---|---|---|
| Архитектура контроллера | ARCHITECTURE | Проектная документация [контрактов уровней](../../architecture/LAYER_CONTRACTS.md#l1-embedded) |
| Fault detection / interlocks | ARCHITECTURE | [Модель отказов и восстановления](../../architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md); код реализации самих interlocks не изучался |
| Degraded mode / recovery logic | ARCHITECTURE | Тот же документ; end-to-end реализация/тестирование отсутствуют |
| Граница рекомендаций ИИ | ARCHITECTURE | [Контракт полномочий ИИ](../../architecture/security/AI_AUTHORITY_CONTRACT.md); код enforcement не найден ни в одной среде |
| Физическое воздействие (hardware-in-the-loop) | HARDWARE-DEPENDENT, NOT VERIFIED | Прошивка существует; свидетельства аппаратных тестов не найдены |
| Production CPS deployment | NOT VERIFIED | Доказательства развёртывания не найдены |

## Доказательства

Исходные файлы и один сохранённый лог тестов были непосредственно открыты и прочитаны ассистентом в закрытой инженерной среде, не в этом репозитории. Полные сведения: [CASE-003](../../case-studies/CASE-003/README.md).

## Границы верификации

FILE-VERIFIED и EXECUTED/TESTED относятся только к конкретному фрагменту прошивки и тестов FSM, которые были изучены. Не наблюдались hardware-in-the-loop, fault-injection или интеграционные тесты системы прошивка+FSM.

## Известные пробелы

Пороги безопасности, timeout watchdog и пределы насыщения исполнительных механизмов обозначены как [UNRESOLVED_SPEC: Requires Hardware/Code Verification]; они не выдумываются.

## Воспроизводимость

Public Reproducibility: отсутствует (PUBLIC-VERIFIED не достигнут). Исходный код, прошивка и файлы тестов в этот репозиторий не экспортированы.

## Публичная / закрытая граница

Закрыто: полные исходники прошивки и FSM, закрытые логи тестов.  
Публично: эта архитектурная сводка и связанный кейс.
