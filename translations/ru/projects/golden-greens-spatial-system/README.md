# Golden Greens Spatial Product System

Тип артефакта: PUBLIC APPLICATION PROFILE. Этап проекта: MVP 0.1. Статус зрелости: IMPLEMENTATION / EXPERIMENT, ограниченный публичным браузерным приложением и зафиксированными автоматизированными проверками.

Публичный источник: https://github.com/VitoOG/golden-greens-spatial-system. Проверенная ревизия: ad81004a91e2499b81a9c109e45f51a859a52f67 (2026-11-24). Наблюдаемое CI-доказательство: [GitHub Actions run 45381051231](https://github.com/VitoOG/golden-greens-spatial-system/actions/runs/45381051231), успешно завершившийся 2026-11-24 для проверенной ревизии. Живое приложение: https://vitoog.github.io/golden-greens-spatial-system/.

## Роль системы

Spatial Product System — отдельно сопровождаемое браузерное приложение конфигурации продуктов и концептуальной пространственной визуализации для домена Golden Greens CEA. Оно представляет семейства продуктов, настраиваемые размеры и модули, повторно используемые концепции оборудования и ранние компоновки объектов.

Это поверхность проектирования/конфигурации до физической реализации. Она отделена от Smart Greenhouse Controller, детерминированной embedded firmware, SCADA/PLC runtime и ERICA OS. У неё нет полномочий физического управления.

## Реализованный scope

Проверенный публичный репозиторий содержит 11 семейств продуктов: небольшие системы выращивания, growrooms, многокамерные конфигурации, container facilities, теплицы и концепцию интегрированного кампуса; браузерный каталог и модель компонентов; WebGL scene с перемещением камеры, выбором объектов и управлением видимостью слоёв; редактирование размеров, камер/модулей, racks/beds, уровней и расчётных входов; процедурную концептуальную геометрию каркасов, зон выращивания, освещения, баков/насосов, орошения, климатических блоков, шкафов автоматизации, edge/server equipment, лабораторных и логистических зон; предварительные геометрические показатели площади пола, gross volume, площади выращивания, оценочной LED нагрузки/энергии и объёма воздуха по заданному воздухообмену; browser-side export паспортов конфигурации (JSON), предварительных BOM (CSV) и геометрии сцены (OBJ/MTL); исходники компонентов OpenSCAD, стартовую FreeCAD macro, схемы, примеры и повторно используемые OBJ/MTL assets.

MVP является статическим браузерным проектом. Рендеринг и расчёты выполняются на клиенте; server-side backend в проверенной реализации отсутствует.

## Публичные доказательства верификации

Успешный workflow выполнял custom catalog validation, calculation/scene tests, Spanish-localization tests и проверки entry points GitHub Pages. Расчётный набор проверяет семейства продуктов и отдельные expected-value cases.

Это поддерживает утверждение о реализации ограниченного браузерного приложения и экспериментально подтверждённых программных проверках в указанной ревизии. Это не устанавливает независимую валидацию инженерных допущений или физического поведения. Workflow не выполнял JSON Schema validation как отдельный gate.

## Инженерные границы и исключения из утверждений

MVP не устанавливает photometric uniformity, fixture optics, thermal balance, HVAC/psychrometrics или sizing dehumidification; crop transpiration, полный water balance, hydraulic losses, pump duty/NPSH или process safety; electrical distribution/protection, structural capacity, foundations, fire design или соответствие строительным нормам; координаты site survey, georeferencing, проверенные точки подключения оборудования или constraint-driven assembly; готовую к закупке BOM с валидированными vendor part numbers, quantities, pricing, lead times и provenance datasheets; геометрию CAD, пригодную для fabrication или manufacturing release.

Browser/WebGL end-to-end поведение в целевом браузере и выполнение FreeCAD macro внутри FreeCAD не установлены указанным CI run. Технический аудит выявил концептуальную геометрию с возможными пересекающимися или non-manifold solids. Сгенерированные assets нельзя напрямую направлять на изготовление.

Физическая приёмка прототипа, commissioning, результат выращивания, измеренная производительность объекта или интеграция с control system не заявляются.

## Связь с инженерной экосистемой

- Golden Greens Crop — прикладной домен CEA / AgTech.
- Spatial Product System — отдельное публичное приложение проектирования/конфигурации в этом домене.
- Smart Greenhouse Controller и deterministic controller остаются отдельными профилями control-oriented проектов.
- ERICA OS — повторно используемая инженерная runtime-среда и среда знаний/workflow.
- SEP предоставляет межпроектную архитектуру, контракты слоёв, правила доказательств и управление зрелостью.

Любая будущая передача в control или физические инженерные системы требует отдельных версионируемых интерфейсов, валидированных инженерных данных и верификации. Компоненты визуализации или ИИ не должны напрямую управлять физическим оборудованием.

## Следующие этапы верификации

1. Установить один авторитетный версионируемый источник каталога и автоматические проверки паритета.
2. Добавить JSON Schema validation в CI, включая отрицательные фикстуры.
3. Определить units, tolerances, coordinate frames, стабильные component identities и project-instance identities как версионируемые контракты.
4. Добавить geometric placement constraints, collision checks и validation representative exports.
5. Заменить seed equipment values на vendor records с источниками и явной неопределённостью.
6. Разработать отдельные детерминированные инженерные расчётные модули с прослеживаемыми допущениями и test vectors.
7. Проверить browser behavior и CAD handoff в целевых инструментах, сохраняя logs и generated artifacts.
8. Определить и проверить будущую интеграцию с CEA runtime, PLC/I/O mapping, SCADA topology и telemetry contracts.

## Доказательства и ссылки

- [Публичный репозиторий исходников](https://github.com/VitoOG/golden-greens-spatial-system)
- [Проверенный commit](https://github.com/VitoOG/golden-greens-spatial-system/commit/ad81004a91e2499b81a9c109e45f51a859a52f67)
- [Успешный CI run](https://github.com/VitoOG/golden-greens-spatial-system/actions/runs/45381051231)
- [README проекта](https://github.com/VitoOG/golden-greens-spatial-system#readme)
- [Архитектура и поток данных](https://github.com/VitoOG/golden-greens-spatial-system/blob/main/docs/ARCHITECTURE.md)
- [Инженерная методика и границы расчётов](https://github.com/VitoOG/golden-greens-spatial-system/blob/main/docs/ENGINEERING_METHOD.md)
- [Технический аудит](https://github.com/VitoOG/golden-greens-spatial-system/blob/main/docs/TECHNICAL_AUDIT_EN.md)
- [Определение CI workflow](https://github.com/VitoOG/golden-greens-spatial-system/blob/main/.github/workflows/pages.yml)
