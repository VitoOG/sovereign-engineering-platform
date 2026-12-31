# CASE-010 — Industrial Runtime / Event-Driven Control

Тип артефакта: INDUSTRIAL RUNTIME / SOURCE INVENTORY CASE. Статус зрелости: MIXED. Полный интегрированный runtime не заявляется.

## Контекст

Industrial Runtime исследует детерминированные механизмы event-driven систем: FSM, event sourcing, ACL, типизированные контракты событий/команд, симуляцию, observability и recovery.

## Инвентаризация исходников

Историческая инвентаризация от 2026-11-13 перечисляла 31 Python module, 44 classes, 83 functions, 11 test modules и 4 347 строк статической карты кода.

Семейства исходников включали:
- runtime ACL и event/command contracts;
- FSM transitions и guards;
- event store, replay и snapshots;
- simulator devices и MQTT publisher;
- health, metrics, logging и tracing;
- database migration scaffold.

Также были обнаружены похожие на дубликаты файлы с суффиксами. Их lineage не была разрешена; удаление или выбор одной копии без provenance недопустимы.

## Зрелость

| Компонент | Классификация |
|---|---|
| Typed FSM | IMPLEMENTED — PRIVATE; сохранённый результат 8 passed относится только к tests/test_fsm.py и ограниченному срезу FSM |
| ACL | INVENTORIED; текущий результат исполнения не установлен |
| Event store / event sourcing | INVENTORIED; сквозная долговечность и replay не принимались |
| Simulator / MQTT | INVENTORIED; реальное поведение устройства и broker не проверено |
| Observability | INVENTORIED; эксплуатационная телеметрия не валидирована |
| Полный Industrial Runtime | INITIAL SCAFFOLD / UNVERIFIED |

## Архитектурная граница

Распоряжение по исходникам ERICA от 2026-11-13 классифицировало Industrial Runtime как ISOLATE до оценки домена и контрактов безопасности.

Концептуальное сходство с Go workflow ERICA не означает общую реализацию, владение состоянием или одобренную миграцию.

## Следующие этапы

1. Закрепить каноническое дерево исходников и ревизию.
2. Разрешить duplicate-suffix файлы с сохранением provenance.
3. Изучить ACL, event, command и FSM contracts.
4. Повторить FSM tests отдельно от ACL/store/replay/simulator/observability tests.
5. Проверить persistence, ordering, snapshot/replay и recovery.
6. Сохранить идентичность задач, authorisation, persistence и аудит ERICA OS в её собственном домене.

## Связанные документы

- [Industrial Runtime](../../projects/industrial-runtime/README.md)
- [Детерминированный контроллер](../../projects/deterministic-controller/README.md)
