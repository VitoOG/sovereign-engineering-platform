# CASE-011 — Golden Greens Spatial Product System

Тип артефакта: PUBLIC APPLICATION / ENGINEERING CASE. Статус зрелости: IMPLEMENTATION / EXPERIMENT для ограниченного браузерного приложения и связанных CI checks.

## Контекст

Spatial Product System — отдельное публичное браузерное приложение проектирования/конфигурации продуктов CEA и концептуальной пространственной визуализации. Оно относится к прикладному домену Golden Greens Crop, но не является controller runtime, SCADA, PLC, производственным CAD release или эксплуатацией тепличного объекта.

## Реализованный scope

Проверенная ревизия ad81004a91e2499b81a9c109e45f51a859a52f67 содержит каталог семейств продуктов, browser-side configuration, WebGL visualization, selection/visibility controls, параметрические размеры и предварительные расчёты геометрических показателей. Приложение экспортирует конфигурации в JSON, предварительные BOM в CSV и геометрию сцены в OBJ/MTL. В репозитории также присутствуют OpenSCAD component sources, FreeCAD macro starter, schemas, examples и reusable assets.

Приложение является static browser project с client-side rendering/calculation; backend в проверенной реализации отсутствует.

## CI evidence

Успешный workflow run 45381051231 проверял custom catalog validation, calculation/scene tests, Spanish localization tests и GitHub Pages entry points для закреплённой ревизии.

Это подтверждает ограниченную реализацию приложения и перечисленные программные проверки. Это не подтверждает инженерную корректность всех расчётов, E2E поведение каждого браузера, работу macro внутри FreeCAD или соответствие геометрии производству.

## Инженерные исключения

Не установлены photometric uniformity, fixture optics, thermal/HVAC balance, psychrometrics, crop transpiration, полный water balance, hydraulic losses, pump sizing, electrical protection, structural capacity, foundations, fire design, code compliance, site survey coordinates, проверенные vendor part numbers и производственная BOM.

Возможные пересечения или non-manifold solids означают, что экспортированная геометрия не должна напрямую использоваться для fabrication.

Не заявляются физическая приёмка прототипа, commissioning, yield improvement, production throughput или интеграция с control system.

## Следующие этапы

1. Закрепить единственный source of truth каталога и JSON schema validation.
2. Определить единицы, допуски, coordinate frames и идентичность компонентов.
3. Добавить геометрические constraints, collision checks и representative export validation.
4. Связать equipment values с vendor records, provenance и неопределённостью.
5. Разработать независимые расчётные модули с test vectors.
6. Проверить browser behavior и CAD handoff в целевых инструментах.
7. Определить отдельный интерфейс интеграции CEA runtime.

## Связанные документы

- [Golden Greens Spatial Product System](../../projects/golden-greens-spatial-system/README.md)
- [Golden Greens Crop](../../projects/golden-greens/README.md)
