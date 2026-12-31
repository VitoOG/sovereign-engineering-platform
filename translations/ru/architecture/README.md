# Карта архитектуры

Каноническая межслойная архитектура описана в документе [Canonical System Architecture](CANONICAL_ARCHITECTURE.md). Эта страница является индексом доменов и не вводит альтернативное определение архитектуры.

Домены слоистой архитектуры:

- cps (справочная архитектура CEA/CPBS, диагностика датчиков, контракты измерений, дозирования и инструментирования)
- embedded
- edge
- network
- data (Edge Data Fabric, доставка событий и канал команд)
- knowledge (сохранение исходников, семантическая модель и происхождение знаний)
- intelligence (границы UCKA / ASK / Seed NN, runtime ERICA, контракты контекста и инструментов, жизненный цикл моделей)
- security (модель угроз, полномочия ИИ, управление исследованиями безопасности)
- observability
- evolution

Сквозные методики: [System Modeling and Method Engineering](../docs/engineering/SYSTEM_MODELING_AND_METHOD_ENGINEERING.md).

## Навигация по архитектуре

- [Каноническая системная архитектура](CANONICAL_ARCHITECTURE.md)
- [CPS / CEA / CPBS](cps/README.md)
- [Embedded](embedded/README.md)
- [Edge](edge/README.md)
- [Сеть](network/README.md)
- [Фабрика данных](data/README.md)
- [Интеллект](intelligence/README.md)
- [Архитектура знаний](knowledge/README.md)
- [Безопасность](security/README.md)
- [Надёжность](reliability/FAILURE_AND_RECOVERY_MODEL.md)
- [Доказательства](evidence/EVIDENCE_MODEL.md)
- [Эволюция](evolution/README.md)
