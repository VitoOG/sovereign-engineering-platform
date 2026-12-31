# Реестр интеграции источников

Тип артефакта: CROSS-REPOSITORY SOURCE / PROVENANCE REGISTER

Дата проверки: 2026-12-30

Этап интеграции: в SEP согласованы локальный сервер CEA и код Library, архитектура runtime/узлов ERICA, доказательства маршрутизации контекста, жизненный цикл канонических знаний, а также ранее проверенные источники CEA, intelligence, security и engineering.

Статус зрелости: INVENTORY / PARTIAL CONTENT REVIEW. Реестр фиксирует проверенные снимки источников и предполагаемый способ их интеграции в SEP. Он не утверждает, что каждый файл каждого репозитория прочитан или что каждая закрытая реализация была запущена.

## 1. Политика интеграции

SEP интегрирует архитектуру, контракты, предметные знания, инженерные методики и границы доказательств. Он не зеркалирует подключённые репозитории целиком.

Правила:

- Сохранять каждый исходный репозиторий как авторитетный источник его собственного кода и артефактов.
- Фиксировать проверенные ревизии источников и, для ключевых артефактов, blob SHA.
- Для закрытых источников использовать стабильные Source IDs. Публичный реестр намеренно не раскрывает названия частных репозиториев и URL закрытых файлов.
- Различать содержательную проверку и инвентаризацию только по README или метаданным.
- Различать статические выводы по исходникам, результаты выполненных тестов и физическую верификацию.
- Хранить исходники закрытой реализации, credentials, персональные записи и конфиденциальные доказательства security research за пределами публичного SEP.
- Не объединять идентичности проектов или поколения исходников только потому, что совпадают имена файлов или метки.
- Производная архитектура является публичной и доступной для инспекции; это не делает исходный закрытый источник публичным или независимо воспроизводимым.

## 2. Каталог источников

| Source ID | Класс источника | Проверенный baseline | Проверка содержимого | Disposition в SEP |
|---|---|---|---|---|
| SRC-CEA-ARCH-001 | Частный архив исходников CEA/CPBS | `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc` | Карта корпуса CEA, статический аудит реконструкции, карта рефакторинга, архитектура/синхронизация/команды/верификация EDF v0.1, пакет выполнения пилота Golden Greens v0.2 (G0–G5), SERVER-0001, состояние CPS Control Center и Industrial Runtime | Интегрировано как архитектура CEA/CPBS, выводы о качестве источников, Edge Data Fabric, этапы выполнения пилота и границы доказательств. Исходный код не копировался. |
| SRC-CEA-MET-001 | Частные требования к измерениям и дозированию CEA | `59c23f2fe5a950a9d5afa91d96beb397a3dc6985` | Архитектура CEA v0.2, baseline проекта и реестр решений, целевая архитектура firmware, план верификации/приёмки | Интегрировано в профиль SW_Station, Measurement/Dosing Contract и CASE-012. В проверенном дереве firmware отсутствует; дозирование не включено и не верифицировано. |
| SRC-CEA-SCADA-001 | Частный исходный код supervisory-приложения CEA | `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc` | UI React/TypeScript, сервис NestJS REST/WebSocket, контуры с разной частотой, state engine, обработка датчиков, in-memory device manager и очередь команд, simulator, модули сценариев/аудита и scaffold развёртывания | Интегрировано как отдельный профиль CEA-приложения, ориентированного на симуляцию. Статическая проверка выявила REST/WebSocket handlers без аутентификации, wildcard WebSocket origin, отсутствие физического device adapter, отсутствие интеграции с durable state и отсутствие тестовых/CI-файлов в проверенном дереве проекта. Утверждения о production или аппаратной реализации не приняты. |
| SRC-ASK-001 | Частный исследовательский архив вычислительной и knowledge-архитектуры | `c34479f165d16f3a742fd9d8c199e427beb08cb9` | Концептуальная архитектура UCKA и каноническая модель 0.1.0, семантическая информационная модель, типизированные схемы context/project/decision, структурный schema validator, системный контекст и roadmap ASK, lineage Smart Library, границы проектов и статусы зрелости | Интегрировано как отдельный публичный архитектурный профиль UCKA и самостоятельная исследовательская граница ASK. UCKA является концептуальной моделью системы систем; единый runtime или семантическая платформа не заявляются. Проверенный validator выполняет структурные проверки, а не полную валидацию экземпляров JSON Schema. В проверенном удалённом baseline нет исходной реализации ASK или исполняемых тестов. |
| SRC-EEI-001 | Частный исходный код CLI инженерных workflow | `c34479f165d16f3a742fd9d8c199e427beb08cb9` | CLI, task engine, workspace store, policy/provider adapters, требования, безопасность/полномочия, операции, верификация, unit/CLI E2E tests и CI. CI на точной main-ревизии, run `52275846318`, прошёл: 19 тестов пакета и 3 теста утилит инвентаризации на Python 3.12 | Интегрировано как отдельный профиль CLI для задач/планов/evidence/отчётов. Пакет прошёл CI, но установка на целевую систему, совместимость с provider, backup/restore, приёмка идентичности/безопасности и реальная инженерная валидация остаются открытыми. Adapter исполнения и физического управления отсутствует. |
| SRC-SEEDNN-001 | Частный архив инженерии нейросетевых моделей | `6b23992e30ddfccf44fb9c438799e1636089d90d` | README, контракты архитектуры/данных/жизненного цикла, Python-пакет контрактов/provenance/lifecycle, unit tests, конфигурация проекта и CI. CI на точной main-ревизии, run `52262017182`, прошёл: 22 теста на Python 3.11 и 22 на Python 3.12 | Интегрировано как реализованный фундамент контрактов/provenance/lifecycle и отдельная архитектура нейросетевого ядра. Обучение, численное нейросетевое ядро, inference service и registry не реализованы; SEP RFC остаётся PROPOSED / NOT RATIFIED. |
| SRC-KNOW-001 | Частное приложение обнаружения инженерных знаний | `a9d953d3c075c15569b618e7d2f2a2d8ef27fd11` | README: обнаружение репозиториев, snapshots с фиксацией commit, UI provenance и текущие ограничения | Интегрировано в границу knowledge-plane. Это не полный private vault, не семантический граф и не полноценный движок полнотекстового корпуса. |
| SRC-PROMPT-001 | Частная библиотека AI operating-core/profile и инженерных методик | `e7e8c1d1335fb459c61c0f120ce983fc39af4fde` | README, иерархия профилей, системное моделирование, измерения/инструментирование, evidence engineering, AI/ML, семантические знания, prompt/skill engineering, method engineering и черновики качества документации; просмотр на уровне отдельных файлов источника | Интегрированы самостоятельно подготовленные ссылки SEP по шести представлениям системы, процедурам/evidence gates, валидности измерений, композиции контекста и границам ролей/skills/tools. Материалы upstream остаются PROPOSED / NOT RATIFIED; полномочия runtime или policy из них не выводятся. |
| SRC-METHOD-001 | Частное руководство по методам системных и security-исследований | `8c3c1f264088a5bbc0c53970652da2344a74da26` | Documentation Quality Standard, Evidence and Execution Ledger, Experimental Design and Statistical Validation, а также карта архитектуры | Интегрированы общие принципы качества документации, provenance доказательств, независимого oracle, контроля и экспериментального дизайна. Закрытые досье целей и операционные детали исследований исключены. |
| SRC-SEC-001 | Частный архив исследований безопасности | `4b7f7b3a78fb3c85323bbeb4bdce88aa9dabb090` | README и фрагменты навигации исходников | Отдельная линия исследований безопасности; содержимое целей или findings не импортировалось. |
| SRC-SEC-002 | Частая рабочая среда bounty research | README blob `a874c72b77d65a49cbf5cffe77b0456439e476ae` | README и роль репозитория | Отдельная закрытая исследовательская среда. Данные о целях, программах, кандидатах, доказательствах и взаимодействиях исключены. |
| SRC-SEC-GOV-001 | Частные записи governance исследовательской деятельности | `d07d2abaa93a7c982ba6085c8c44363c3404260e` | Source-of-Truth Charter (DRAFT), Canonical Record Model (DRAFT), State Transition and Review Policy | Интегрирован общий неоперационный синтез governance. Исходные документы являются черновиками/материалами для рецензирования, а не ратифицированной policy SEP. Данные о целях и кандидатах не импортировались. |
| SRC-WT-001 | Частный прототип off-chain приложения | Проверенный main `45ddeea9bf3a30a3d6e2cb866f3b445cc24ed758`; тестовый predecessor `72088413835edc8cdb8c30a2210d45489fb3f314` | API, SQLAlchemy model, migration, API tests, product specification, decision register и CI workflow. CI run `49176647732` прошёл на проверенной предыдущей ревизии; для точного main head запуск не зафиксирован. | Интегрировано как отдельный профиль off-chain приложения и CASE-013. Реализация платежей, wallet или blockchain не заявляется. |
| SRC-WORK-001 | Частная рабочая среда оплачиваемых технических задач | README blob `e3d5c70c8d7399f84475446797fb6c4bff8e941c` | README: финансирование задач, scope, eligibility и платёжные этапы | Только операционная очередь работ; не компонент инженерной платформы. |
| SRC-BUS-001 | Частная система изучения бизнеса и отраслей | `0e7c56e9af62996f62e01179218b513a75529815` | README, архитектура знаний и карта пробелов бизнес-компетенций; таксономия domains/industry/topics, три кандидатные модели и принципы валидации | Интегрировано как общая методика инженерной коммерциализации и валидации. Закрытая учебная программа и планирование основателя не копировались; ни одна модель не отмечена как выбранная или валидированная. |
| SRC-DIAG-001 | Частный артефакт firmware диагностики датчиков | Main `72380ee192bd11326d24bae93283dd619411563b`; blob `62d05ae981add4cc7a01dd4a91a56a83d8050f46` | Диагностический sketch Arduino Nano Every v0.3; DHT, две шины DS18x20, обнаружение CCS811 I2C, non-blocking timing и вывод состояния каналов | Интегрировано как reference только для диагностики. Компиляция, загрузка, калибровка или выполнение на аппаратуре не заявляются. |
| SRC-WEB-001 | Публичный многоязычный инженерный сайт | `4d4583e8ee241fd680574945b515fb3ddf48409d` | README: статический многоязычный сайт, SEO, презентация услуг и экспериментальный маршрут WebGL | Внешняя публичная поверхность представления; runtime-зависимость в SEP не добавлялась. |
| SRC-SPATIAL-001 | Публичный CEA spatial configurator | `ad81004a91e2499b81a9c109e45f51a859a52f67` | Публичный профиль приложения и ограниченные CI-доказательства | Связано с приложением и CASE-011; доказательства реализации ограничены браузерными/software-проверками. |
| SRC-RESEARCH-001 | Публичная исследовательская заметка по нейронным/квантовым темам | Blob `ce796fe91b39a91f9ce38cb08f82e38e4458cf7f` | Вводная справочная заметка по AI/ML, QC, QML, PQC и математике | Вторичный исследовательский материал; каноническая модель UCKA является источником архитектуры более высокого уровня. |
| SRC-CV-001 | Публичный репозиторий профессионального профиля | Метаданные репозитория; root README отсутствовал по проверенному пути | Только метаданные репозитория и роль публикации CV | Источник профессионального профиля; не источник архитектуры. |
| SRC-STUDY-001 | Частный архив учебных и академических планов | `2a6128d6947cb0bb3a65482041e6a54357341813` | Целевая проверка основного учебного документа; прочие академические материалы, не относящиеся к платформе | Проверен, но намеренно исключён из архитектуры SEP; личные планы не копировались. |
| SRC-MIG-001 | Частные записи архитектуры runtime и миграции | `5c1974f3eafb7394d4a00ed41b62f13d34c4aad7` | Целевая проверка обнаружения источников, согласования AI-архитектуры, исторического аудита runtime/token, предложения распределённой локальной среды и предложения мобильного runtime; всё остаётся derived/partial, несколько целевых дизайнов не реализованы | Интегрированы только общая архитектура runtime/узлов ERICA, маршрутизация контекста и benchmark. Названия частных источников, идентификаторы устройств, локальные пути и сведения о поставщиках не публикуются |
| SRC-CEA-SRV-001 | Частный исходный код локального сервера CEA и каталога знаний | `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc` | Async HTTP/Unix-socket server, read-only Library routes, Markdown scanner, SQLite/FTS5 index engine, telemetry parser, control script, записи состояния/архитектуры и исходники тестов | Интегрировано как профиль CEA Local Server Runtime. Исходный код существует; wiring API/index, текущее live state, durable persistence, канонический контракт устройств и интеграция с аппаратурой не проверены |
| SRC-ERICA-ARCH-001 | Частные артефакты knowledge- и математической архитектуры ERICA | `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc` | Редактируемая схема архитектуры знаний и карта математических моделей с ограничениями источников | Интегрированы модель продвижения source/claim/canon/evidence и ограничения маршрутизации/целей. Карты и уравнения не являются доказательствами реализации или эксперимента |

Сам репозиторий SEP является целевым местом и межпроектным архитектурным источником полномочий; он не учитывается как внешний источник.

## 3. Ключевые проверенные артефакты источников

### CEA / CPBS

| Source ID | Артефакт | Blob SHA |
|---|---|---|
| SRC-CEA-ARCH-001 | Карта корпуса CEA | `ffb3300c8a6e2f30b814a8e4c9e60e704907f888` |
| SRC-CEA-ARCH-001 | Статический аудит реконструкции, 2026-12-24 | `820d241b24a06d577655c8a07bc34e26c644e295` |
| SRC-CEA-ARCH-001 | Карта рефакторинга, 2026-12-24 | `0150335bbdc1b73b7ef024541748504efa34363f` |
| SRC-CEA-ARCH-001 | План выполнения пилота Golden Greens v0.2 | `c3cee42d26985b0376c8b3065a1cf1e63b53cd6e` |
| SRC-CEA-ARCH-001 | Архитектура системы пилота Golden Greens v0.2 | `fc92650e0ccfa229634052c06a1c32b1f16c6019` |
| SRC-CEA-ARCH-001 | Требования и реестр интерфейсов Golden Greens v0.2 | `795a84c362fc1f9433b33a6b127cb9ffa1ab32e7` |
| SRC-CEA-ARCH-001 | Предварительный план отказов и верификации Golden Greens v0.2 | `c0382ee747164e358f977da2a75ab2f0ee014a2d` |
| SRC-CEA-ARCH-001 | Концепция/состояние EDF v0.1 | `508f7c7fa50808ce9a63015744476f7db79ad8a1` |
| SRC-CEA-ARCH-001 | Справочная архитектура EDF v0.1 | `e8733dfac8948b9e80016a069aba3661be0f7d24` |
| SRC-CEA-ARCH-001 | Механика синхронизации EDF | `3a02daf9d37b865ef10a4dcf76535dbe9e771be6` |
| SRC-CEA-ARCH-001 | Модель команд и безопасности EDF | `0b795373379071f20ea3e85ee67b6d52e43fa263` |
| SRC-CEA-ARCH-001 | План верификации EDF | `8535598c19124c3d622cbf70337359eb963a5632` |
| SRC-CEA-MET-001 | Baseline архитектуры системы CEA | `85f5806c7119c9cca41bf0ec384f5e7ce246567b` |
| SRC-CEA-MET-001 | Baseline проекта и решения | `d44841737eaeb77a408cb6b71fadd6471357ecfc` |
| SRC-CEA-MET-001 | Целевая архитектура firmware | `704ccd07f4a857cc6d21cf0e19b12a6bc7d1c98e` |
| SRC-CEA-MET-001 | План верификации и приёмки | `8e6c365f57ce83e177ab78e9494d43c3a2536a97` |
| SRC-DIAG-001 | Диагностическая firmware датчиков CEA v0.3 | `62d05ae981add4cc7a01dd4a91a56a83d8050f46` |

### Прототип CEA multi-loop SCADA

| Source ID | Артефакт | Blob SHA |
|---|---|---|
| SRC-CEA-SCADA-001 | README проекта | `7d66e6b2cd4a02b093021224020b8945bd00c939` |
| SRC-CEA-SCADA-001 | Архитектура | `287d05e821f6d8a615dd93d26590438df5125b24` |
| SRC-CEA-SCADA-001 | Сводка реализации | `8d3d5749e71abbfe8fc9b25760e6dd87e64e4be8` |
| SRC-CEA-SCADA-001 | Manifest backend package | `d12374884eb0cc6f58341693abeeae44be2cd0ec` |
| SRC-CEA-SCADA-001 | Основные типы и контракты состояния | `1650c3a5a3603773da47189919fa9ee8f27a86e1` |
| SRC-CEA-SCADA-001 | Контроллер контуров с разной частотой | `6ac5d4d9dcbc164215703a16314653a46df3f050` |
| SRC-CEA-SCADA-001 | Инициализация supervisory-системы | `a12c1dae3fed28b2f36c914b02aca3274bcd0316` |
| SRC-CEA-SCADA-001 | Менеджер устройств и очередь команд | `cd1c34ba03be5a308d2cd0a93ada1023250b1b7a` |
| SRC-CEA-SCADA-001 | Обработчик датчиков | `6097613c280a239cfdf45d7eda4d934f9f2507c4` |
| SRC-CEA-SCADA-001 | Движок состояния | `270889f5183a4e7b8508188ef50f9b0659c274d6` |
| SRC-CEA-SCADA-001 | Симулятор устройств | `f7f700599fff8d131cd6000439442bfcf150e080` |
| SRC-CEA-SCADA-001 | REST controller | `96886d718dbf7aa75dbf86669502c072b6a262d8` |
| SRC-CEA-SCADA-001 | WebSocket gateway | `acc2c6823db775b5818dcb5f8aa99e9b03e6d935` |
| SRC-CEA-SCADA-001 | Движок сценариев | `c67ff9f759d26b09fe316ff359b4a92bc24c5d6e` |
| SRC-CEA-SCADA-001 | Модуль аудита | `d889c7dfd4195e4cbd2c97be2975d9be36411eb4` |
| SRC-CEA-SCADA-001 | Frontend-приложение | `db52d1fe05db2732603a31c853d31b5428dee395` |
| SRC-CEA-SCADA-001 | Компонент визуальной системы frontend | `cfc6efafb81a5437388ff75e119fc1531411ed49` |
| SRC-CEA-SCADA-001 | Топология контейнеров | `dcf52589d5e9dbec97b31844abea7ea50175b1c3` |
| SRC-CEA-SCADA-001 | Конфигурация Nginx | `3c2b6c695c16cd7327359b80f4c92d4b03afeeeb` |
| SRC-CEA-SCADA-001 | Manifest frontend package | `751c259a232936ad87510bef31aab62156c597ca` |
| SRC-CEA-SCADA-001 | Шаблон примера окружения | `964bd1319f15d7ed4808d617ae8caae676d318a3` |

### Локальный сервер CEA и каталог знаний

| Source ID | Артефакт | Blob SHA |
|---|---|---|
| SRC-CEA-SRV-001 | README локального сервера / состояние проекта | `12dd5e2284a0bce918560c62420779088fe17c37` |
| SRC-CEA-SRV-001 | Архитектура локального сервера | `acec6a6d3c70400dcafc2deae623083589a9a465` |
| SRC-CEA-SRV-001 | Запись состояния локального сервера | `74b4ef9eeceee921e85c0a91fa41f8f3ca555b55` |
| SRC-CEA-SRV-001 | Топология локального сервера | `5a3215cbd92ed41038b41eefdc77ef131b0409d4` |
| SRC-CEA-SRV-001 | Async HTTP server | `0a6b3bb5cbe1112f7eded91f38b2cdd66439189f` |
| SRC-CEA-SRV-001 | Парсер telemetry | `670ced07ab1ade3a75b526e2754104cc157b9a65` |
| SRC-CEA-SRV-001 | Markdown source scanner | `21b1f2d5828f60c54d6d30444484c4ca73440c4b` |
| SRC-CEA-SRV-001 | Индекс SQLite / FTS5 Library | `5d7ca785dd7b6d4828607ce8279d2d6886eda3a7` |
| SRC-CEA-SRV-001 | Локальный reader исходников | `faaee894ac4efabf8a07c6a2d35aa8b5ac19f760` |
| SRC-CEA-SRV-001 | Скрипт управления runtime | `751af33cfee380a5def73aacf813789f7d222158` |
| SRC-CEA-SRV-001 | Исходник теста telemetry | `947d14d5c0e25bacb862ce75f89925ea9efdb205` |
| SRC-CEA-SRV-001 | Исходник теста Library index | `6485e3bef0514e1f4b815518f056f6f276035018` |

### Runtime ERICA, knowledge- и математическая архитектура

| Source ID | Артефакт | Blob SHA |
|---|---|---|
| SRC-MIG-001 | Согласование архитектуры runtime и ИИ | `7d07054df76433372c28d8340f90d59de006d156` |
| SRC-MIG-001 | Исторический аудит runtime и оптимизации токенов | `f0a13820de013bbb6cd715713cbba658f9f5d511` |
| SRC-MIG-001 | Предложение распределённой локальной инженерной среды | `b98829b99abe21e7edaeea7775fb297dd63a66fa` |
| SRC-MIG-001 | Предложение архитектуры мобильного runtime | `7a8f229687c6476f2013be8883f27b968900b194` |
| SRC-ERICA-ARCH-001 | Схема архитектуры знаний | `0e8fe91d79425378735e47e7a00c1854ccd0cea9` |
| SRC-ERICA-ARCH-001 | Карта математических моделей | `515f559f4ee14adb0eea51974ed668733f1c4f6a` |

### Концептуальная архитектура UCKA / ASK и семантическая модель

| Source ID | Артефакт | Blob SHA |
|---|---|---|
| SRC-ASK-001 | Каноническая модель UCKA 0.1.0 | `3c32067f243e8ba504ca2b88691846fd7b7b6747` |
| SRC-ASK-001 | Unified Computational Knowledge Architecture | `e1a66e41127c944173133206cac8ca6df3228a8c` |
| SRC-ASK-001 | Системный контекст ASK | `b7481a97ccdf8d8d692ef31df0f7528249bf1dda` |
| SRC-ASK-001 | Модель информации и знаний | `862173e88501b5b12bb04b636f243369f87b7b46` |
| SRC-ASK-001 | Lineage Smart Library | `202b1040daff9a99be5c9e484afe7f273c09c856` |
| SRC-ASK-001 | Roadmap реализации ASK | `5cc8a0aae7e6227253ddd8998367fd5028eeb0ca` |
| SRC-ASK-001 | Границы проектов и правила недопустимости слияния | `9ae8c6c8b4e48eb891d860c7fb5822e247d87351` |
| SRC-ASK-001 | Статус проекта | `9474db557f765bc8082a49b7caa1f57e1f6df015` |
| SRC-ASK-001 | JSON Schema записи Context v1.0.0 | `881e6b7520186194b851332e220418ed8c1f7cf4` |
| SRC-ASK-001 | JSON Schema записи Project v1.0.0 | `a6655dc83eddbae49c4ed5d54a8f8b007485dca6` |
| SRC-ASK-001 | JSON Schema записи Decision v1.0.0 | `ae28a14773613b8f5ff0a1b1d62ab7f48d10cd09` |
| SRC-ASK-001 | Структурный validator схемы/context | `4a57fb207e98dfd0cd3f381ae388a76b9e895602` |
| SRC-ASK-001 | Шаблон записи Decision | `40f62e2ac43029c9e6954d7943d5dd8157e801bb` |
| SEP | Публичный архитектурный профиль UCKA | `6e32a2cc0b68a845931a32cdb2109885a6c1b032` |

Концептуальные источники описывают отдельные предметные области и исследовательские направления. Anchor, Beacon, Matrix Indexing, custom addressing и зафиксированное комбинаторное выражение остаются открытыми исследовательскими вопросами; протокол адресации, математическая интерпретация или реализация семантического индекса не заявляются.

### Фундамент контрактов и жизненного цикла Seed NN

| Source ID | Артефакт | Blob SHA |
|---|---|---|
| SRC-SEEDNN-001 | README проекта | `aaca76d4b7871130c12c23664116f36da080c2cc` |
| SRC-SEEDNN-001 | Архитектурный контракт | `fb517283c4e942d7874ec18cf7f9f47b2c2d89f1` |
| SRC-SEEDNN-001 | Контракты dataset/model/evaluation | `9f40a7b0dee3c12171964e160e15993391924515` |
| SRC-SEEDNN-001 | Контракт жизненного цикла модели | `a21a0a43debad9f2fc75a72ff144e4148d0e83b3` |
| SRC-SEEDNN-001 | Python-контракты manifest и валидации | `9a5b150cc7070e75f982ce08fad2e4b3b9ab4989` |
| SRC-SEEDNN-001 | Реализация Python lifecycle | `f38b18eacd14d66c629f02ac628f19811e511dbf` |
| SRC-SEEDNN-001 | Python provenance helpers | `78d50bd071db0e0d4390fd5928088da8fd134547` |
| SRC-SEEDNN-001 | Contract tests | `31d616e815ae5192ddee7ac617f731bba0c083a0` |
| SRC-SEEDNN-001 | Lifecycle tests | `79af919763a5ba10ba03c5faf23ca7bf45160fa8` |
| SRC-SEEDNN-001 | Provenance tests | `923e50533d2c1f5aedf4cc5cee2aa7b185e9fce9` |
| SRC-SEEDNN-001 | CI workflow | `a81d1b7b5a1a5886c9fda597049f73e3f0ead9a2` |
| SRC-SEEDNN-001 | Integration RFC v1.0.0-DRAFT | `6473129639f8507f16fddc715fde9c2ec82b51b6` |
| SRC-SEEDNN-001 | Конфигурация Python package/build | `217a085935e1a17976fdd204d4a501368f1daf17` |

### CLI ERICAOS Engineering Intelligence

| Source ID | Артефакт | Blob SHA |
|---|---|---|
| SRC-EEI-001 | README проекта | `53ce4497584069f375cf3e02ede389a54b8bbdb0` |
| SRC-EEI-001 | Архитектура | `2c14427d0ede6b1192675fca943d4522579843ca` |
| SRC-EEI-001 | Функциональные требования и traceability | `699853380d6ae93a24688cef705a3a409f93787a` |
| SRC-EEI-001 | Модель безопасности и полномочий | `f86d4da1702eb9e07bf960fd4006c204fd1c5369` |
| SRC-EEI-001 | Операции и восстановление | `579d0a9d1b56d3bb2d81ebde2b3ef424563ec060` |
| SRC-EEI-001 | План верификации | `79c3d21cba76c453aeb7ec123068f63f1f74d915` |
| SRC-EEI-001 | Модель состояния задач | `19dc4e5e25d57ad5e63a111d651f394a308e6c4c` |
| SRC-EEI-001 | Workflow engine | `503e74518edba124b3e30465b462af407240cd81` |
| SRC-EEI-001 | Workspace store и регистрация evidence | `29d56a965b036220e0486ab16c419b7d3e97e35b` |
| SRC-EEI-001 | Модуль policy | `52cdb73cf97415b8547c9a7b257e36ab3fa784e9` |
| SRC-EEI-001 | Provider adapter | `e793c8adeeb8c8ffac0f25077f5b643105f05808` |
| SRC-EEI-001 | CLI | `a7a414f32b93b7ae8b031dae929b5cfcf36dbbb6` |
| SRC-EEI-001 | Workflow tests | `2423f3f408cfc65f52b5795363fde581d98874d1` |
| SRC-EEI-001 | Policy tests | `69223360a5cea2e37ebc608bae6ef116bedb875b` |
| SRC-EEI-001 | Provider tests | `9842ad222c2abb1eab978117949780ce5139dd69` |
| SRC-EEI-001 | CLI end-to-end test | `ecc9f2137be1219f1d91726fdac6ea8a862ec74e` |
| SRC-EEI-001 | CI workflow | `b8c9df972ab8484d95b54394d5b514ef6d96fe3b` |
| SRC-EEI-001 | Конфигурация Python package/build | `36f646592f63e5864f6d0daa1e43565076d3b53e` |
| SRC-EEI-001 | Валидация Makefile и operator targets | `6314bb5ef0c9b790fa83d00776fc52f77b3f94fb` |

### Вычислительная архитектура / knowledge / model

| Source ID | Артефакт | Blob SHA |
|---|---|---|
| SRC-ASK-001 | Каноническая модель UCKA 0.1.0 | `3c32067f243e8ba504ca2b88691846fd7b7b6747` |
| SRC-ASK-001 | Статус проекта ASK | `9474db557f765bc8082a49b7caa1f57e1f6df015` |
| SRC-ASK-001 | Границы репозитория ASK | `c7fbccf81f03cb9d06edd99e33838f6b217ee361` |
| SRC-KNOW-001 | README Engineering Knowledge Hub | `3e3e52044640164e4262aecbbfcb2e00686cac84` |
| SRC-WT-001 | Спецификация продукта v0.1 | `b6f3e66a9b8f6eab7c15b8550d4d85b6f7e4ee99` |
| SRC-WT-001 | Технический baseline v0.1 | `cb263e01da4dfeb4bda49e7d5c63845a785af3fd` |
| SRC-WT-001 | Реестр решений | `06957233cd1c35032b9cd6edc973fa86c9adb3cb` |
| SRC-WT-001 | Исходник FastAPI routes | `c223b3f940bad09d86e4d3749205ec351edca5c6` |
| SRC-WT-001 | Модели Wish / WishEvent | `bed63ce70de42a4128c54caf30109301f23e3de4` |
| SRC-WT-001 | Исходник API tests | `897ed7795df5bf04274637f8cf090b857ee22e11` |
| SRC-WT-001 | Начальная миграция базы данных | `8c3bd93e0ceeb91eb7a021be053fda4038611876` |
| SRC-BUS-001 | Архитектура знаний | `f657ed287775c6d66f27c841c79d6fbdcb2cb369` |
| SRC-BUS-001 | Карта пробелов бизнес-компетенций | `ebd1aeedae18f0f29fc9ad4962f56e8040baff3a` |
| SRC-SEC-GOV-001 | Source-of-Truth Charter | `8f36aec60245012c888948ac81fcdc7137fb6579` |
| SRC-SEC-GOV-001 | Canonical Record Model | `983b4ec90af31562bbacb56772a1a8a1afcaee05` |
| SRC-SEC-GOV-001 | Политика переходов состояний и рецензирования | `a4963f83ec857b51da11eba4f950b2914c9c6c5e` |
| SRC-PROMPT-001 | README AI operating-core/profile | `028061291ae86beee95260a96cc4b3832a5ff337` |
| SRC-METHOD-001 | Documentation Quality Standard | `9e0ee5cb05c913db02a030469e9e06b7cd0d3a48` |
| SRC-METHOD-001 | Evidence and Execution Ledger | `894c30b64d05fe6b658ad703b7b2cfef7c726d88` |
| SRC-METHOD-001 | Experimental Design and Statistical Validation | `8cad8d72170a923f6e54d8e7b5509bbca0e2cc7a` |
| SRC-METHOD-001 | Method Quality and Assurance Standard | `3ac4723d0728382b075002f0be9009e9a3752715` |

### Профили инженерных методик, системного моделирования и измерений

| Source ID | Артефакт | Blob SHA |
|---|---|---|
| SRC-PROMPT-001 | Иерархия профилей и композиция контекста | `7e776fc6c9c0e530d1e2aedde52105d302a92bed` |
| SRC-PROMPT-001 | Профиль системного моделирования и шесть взаимодополняющих представлений | `b24a4073824a5d538d68ffe19edfee5b1f8ec991` |
| SRC-PROMPT-001 | Профиль измерений и инструментирования | `706a220c7c52af4a5f9da4eae59fe1a0a6df924a` |
| SRC-PROMPT-001 | Профиль evidence engineering | `88ddd9bdb0dfbb94727d88934a0a96b9d7d4a132` |
| SRC-PROMPT-001 | Стандарт prompt и skill engineering | `f73d93deff504e9d1f3b33c1b400dbeb3d41189c` |
| SRC-PROMPT-001 | Стандарт method engineering | `762cbcc35521755bc18259033e11ca0a294b6e87` |
| SRC-PROMPT-001 | Стандарт качества документации | `3c163f4ad290c36633a54c71613560af926dc1ca` |
| SRC-PROMPT-001 | Профиль AI/ML engineering | `290fa79fa2573f5fd2678fa21d40ce6b1e1efa4c` |
| SRC-PROMPT-001 | Профиль семантического моделирования знаний | `c7686caea54512ff6a94d7dfc3fb19cfd047a4f9` |
| SEP | Справочный документ System Modeling and Method Engineering | `803137f791577259e7888288af0c0ef32edbcb3f` |
| SEP | Справочник Measurement and Instrumentation | `46fd97ee78419d18380bae5581e9c2126a4dd300` |
| SEP | Контракт Context Profile and Tool | `60209af2bb47f81c6bae7cc9ae961d9ee58b8625` |

Исходные профили и стандарты являются черновыми материалами. SEP публикует самостоятельно подготовленные инженерные справочники и сохраняет исходные границы полномочий.

## 4. Интегрированные артефакты SEP

### CEA / CPBS и физическое управление

- [Справочная архитектура CEA / CPBS](../architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md)
- [Контракт измерения и дозирования](../architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md)
- [Справочник диагностической firmware датчиков CEA](../architecture/cps/CEA_SENSOR_DIAGNOSTIC_REFERENCE.md)
- [CASE-012 — baseline измерений и дозирования жидкостей CEA](../case-studies/CASE-012/README.md)
- [Выполнение CEA-пилота и ввод в эксплуатацию](engineering/CEA_PILOT_EXECUTION_AND_COMMISSIONING.md)
- [Профиль SW_Station](../projects/sw-station/README.md)

### Данные, знания и интеллект

- [Архитектура Edge Data Fabric](../architecture/data/EDGE_DATA_FABRIC_ARCHITECTURE.md)
- [UCKA — Unified Computational Knowledge Architecture](../projects/unified-computational-knowledge-architecture/README.md)
- [Архитектура вычислений и интеллекта](../architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md)
- [Контракт жизненного цикла модели и inference](../architecture/intelligence/MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md)
- [Архитектура provenance знаний](../architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md)
- [Семантическая информационная модель](../architecture/knowledge/SEMANTIC_INFORMATION_MODEL.md)
- [Профиль ERICAOS Engineering Intelligence](../projects/ericaos-engineering-intelligence/README.md)
- [Архитектура runtime и узлов ERICA OS](../architecture/intelligence/ERICA_RUNTIME_AND_NODE_ARCHITECTURE.md)
- [Маршрутизация контекста и benchmark runtime](../architecture/intelligence/CONTEXT_ROUTING_AND_RUNTIME_BENCHMARK.md)
- [Модель продвижения Knowledge Canon](../architecture/knowledge/KNOWLEDGE_CANON_PROMOTION_MODEL.md)
- [Runtime локального сервера CEA](../projects/cea-local-server/README.md)
- [Профиль Algorithmic Seed Kernel](../projects/algorithmic-seed-kernel/README.md)
- [Профиль Seed NN](../projects/seed-neural-engine/README.md)
- [Профиль Engineering Knowledge Hub](../projects/engineering-knowledge-hub/README.md)

### Governance, методики и отдельные профили приложений

- [Инженерная методика и доказательные этапы](engineering/ENGINEERING_METHOD_AND_EVIDENCE_GATES.md)
- [Системное моделирование и инженерия методик](engineering/SYSTEM_MODELING_AND_METHOD_ENGINEERING.md)
- [Справочник по измерениям и инструментированию](../architecture/cps/MEASUREMENT_AND_INSTRUMENTATION_REFERENCE.md)
- [Контракт Context Profile and Tool](../architecture/intelligence/CONTEXT_PROFILE_AND_TOOL_CONTRACT.md)
- [Коммерциализация инженерных разработок и валидация](engineering/ENGINEERING_COMMERCIALIZATION_AND_VALIDATION.md)
- [Контракт метаданных документов](governance/DOCUMENT_METADATA_CONTRACT.md)
- [Governance исследований безопасности](../architecture/security/SECURITY_RESEARCH_GOVERNANCE.md)
- [Профиль Wishtoken](../projects/wishtoken/README.md)
- [CASE-013 — off-chain приложение Wishtoken](../case-studies/CASE-013/README.md)

## 5. Покрытие и оставшаяся работа

Это целевая проверка содержимого, а не построчный аудит каждого файла и исторической ветки во всех репозиториях. Интеграция содержимого ограничена перечисленными выше артефактами.

Пока не выполнено:

- полный обход каждого каталога/файла и исторической ветки во всех репозиториях;
- выполнение тестов или сборок внешних репозиториев;
- hardware-in-the-loop, commissioning или полевые испытания;
- полная инспекция локальных деревьев исходников и согласование поколений ASK/ERICA OS;
- полное выполнение набора тестов CEA local server и live-проверка runtime/API;
- полная сверка поколений Smart Library/ERICA Library и схем;
- проверка текущего состояния любого работающего внешнего сервиса;
- полный пофайловый аудит всех подключённых репозиториев и их исторических веток;
- проверка исходников репозиториев, внесённых только по README или всё ещё оценённых частично.

Источник, отсутствующий в интегрированной архитектуре, не считается пустым. Он либо находится за пределами архитектурного scope SEP, либо остаётся явно неоценённым.
