# Карта проектов

Каталог содержит канонические публичные профили независимо ограниченных инженерных проектов, линии подсистем, прикладные R&D-домены, исследовательские направления и отдельные смежные прототипы приложений.

## Прикладные R&D и инженерные приложения

- [Golden Greens Crop — CEA / AgTech R&D](golden-greens/README.md) — прикладной домен CEA.
  - [Smart Greenhouse Controller](smart-greenhouse/README.md) — дочернее приложение контроллера/backend.
  - [Deterministic Cyber-Physical Controller](deterministic-controller/README.md) — общая embedded/control-компетенция.
  - [SW_Station](sw-station/README.md) — ограниченная подсистема измерений pH/EC и жидкостного дозирования. Источник: прошивка отсутствует в проверенном корпусе.
  - [CEA Local Server Runtime](cea-local-server/README.md) — локальный асинхронный сервер, Markdown-каталог и прототип parser телеметрии. Текущий runtime не подтверждён.
  - [CEA Multi-Loop SCADA](cea-multi-loop-scada/README.md) — отдельный supervisory-control прототип NestJS/React с симулированным путём устройств. Проверки безопасности и аппаратная приёмка открыты.
  - [Golden Greens Spatial Product System](golden-greens-spatial-system/README.md) — отдельный публичный браузерный конфигуратор, не связанный с control runtime и CAD/CAE-релизом.
- [CAR-TWIN — Digital Twin Capture](car-twin/README.md) — приложение для захвата, движения, камер, датасетов и реконструкции.
- [Industrial Runtime](industrial-runtime/README.md) — изолированное исследование event-driven runtime / симуляции.

## Платформа ERICA OS и линии подсистем

- [ERICA OS](ericaos/README.md) — флагманская local-first инженерная runtime-среда и система оркестрации.
  - [ERICA Library](erica-library/README.md) — линия подсистемы знаний, извлечения, provenance и доказательств.
  - [ERICA Swarm](erica-swarm/README.md) — исторический кандидат advisory/orchestration; отдельные полномочия задач не предполагаются.
  - [ERICA Model Routing](ai-model-routing/README.md) — маршрутизация задач к моделям и граница specialist runtime.
  - [Knowledge Graph Navigator](knowledge-graph-navigator/README.md) — исторический кандидат навигации по знаниям.
  - [Engineering Knowledge Hub](engineering-knowledge-hub/README.md) — обнаружение репозиториев и provenance UI; не каноническое хранилище Library.
- [Observatory](observatory/README.md) — архитектурный профиль наблюдаемости; реализация не заявляется.
- [Sovereign Mesh](sovereign-mesh/README.md) — архитектура частной сети и инвентаризация инструментов.
- [Portable ARM64 Engineering Workstation](arm64-workstation/README.md) — закрытый профиль устройства и инструментария.
- [Alpine Edge Node](alpine-edge-node/README.md) — закрытый инфраструктурный узел Raspberry Pi / Alpine.

## Инструменты инженерного workflow

- [ERICAOS Engineering Intelligence](ericaos-engineering-intelligence/README.md) — реализованный локальный CLI для задач, планов, одобрений, доказательств и отчётности; CI-верифицированный справочный runtime, не execution agent и не production core ERICA OS.

## Вычислительные исследования и инженерия моделей

- [Unified Computational Knowledge Architecture (UCKA)](unified-computational-knowledge-architecture/README.md) — зонтичная модель системы систем для информации, знаний, математических вычислений, детерминированных и обучаемых методов, runtime и CPS. Статус: концептуальная модель.
- [Algorithmic Seed Kernel](algorithmic-seed-kernel/README.md) — исследование минимального детерминированного вычислительного субстрата. Исполняемый исходный код отсутствует в проверенной удалённой базовой версии.
- [Seed NN](seed-neural-engine/README.md) — контракты датасетов/моделей/оценки, provenance helpers и основа жизненного цикла с CI-проверками. Нейронный движок и backend обучения не реализованы; RFC интеграции не ратифицирован.

## Смежные прототипы приложений

- [Wishtoken](wishtoken/README.md) — отдельно ограниченный off-chain прототип приложения. Это не подсистема ERICA OS, SEP или блокчейна.

## Сквозная инженерия и исследования

- [Security Engineering](security-engineering/README.md) — DevSecOps, обеспечение IT/OT, threat modelling, управление ограниченными исследованиями и практика доказательств.
- [Offline Knowledge Archive](offline-knowledge-archive/README.md) — цифровое сохранение и доступ к знаниям без сети.
- [Experimental Game and Agent Engineering](experimental-agent-lab/README.md) — исследовательское направление ограниченной симуляции агентов и их оценки.
- [SEP Edge Data Fabric](edge-data-fabric/README.md) — архитектура data plane; отдельно от mesh identity, наблюдаемости и хранилища знаний.

## Инвентаризация и реестр допуска

[Imported Project Candidate Register](../docs/PROJECT_CANDIDATE_REGISTER.md) содержит зарегистрированные кандидатные проекты и основания их включения/исключения. Сам факт появления записи в реестре не повышает зрелость проекта.
