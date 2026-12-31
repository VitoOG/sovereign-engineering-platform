# Реестр импортированных кандидатов проектов

Тип артефакта: SOURCE INVENTORY / RECONCILIATION REGISTER

Статус зрелости: DESIGN (реестр); приведённые ниже состояния источников являются историческими классификациями, а не утверждениями о текущем runtime.

Первичный источник записи: `ERICAOS-FUNCTIONAL-STATE-20261113T015820Z.txt`, в частности сводка инвентаризации источников, Static Code Map, Project Audit Index и Implementation Disposition Matrix. Дата снимка: 2026-11-13.

## Назначение и интерпретация

Реестр сохраняет импортированную инвентаризацию проектов и компонентов, одновременно различая:

- **Project:** инженерное приложение или прикладная R&D-область с независимыми границами.
- **Subsystem:** ограниченный компонент, принадлежащий родительской платформе.
- **Shared capability:** повторно используемая инженерная функция, применяемая несколькими проектами.
- **Infrastructure candidate:** межпроектная платформа или возможность уровня data plane.
- **Reference concept:** исследовательский/проектный материал без доказательств существования отдельного реализованного продукта.
- **Isolated candidate:** кандидат, который необходимо сохранять отдельно до проверки безопасности, предметной области, владения состоянием или safety.

Историческое количество файлов является результатом сканирования, а не количеством строк исходного кода, доказательством полноты, успешной сборки, прохождения тестов, состояния runtime или зрелости продукта. Исторические метки disposition предварительны и автоматически не описывают текущее состояние.

## A. Корни инвентаризации и количество файлов

| Историческая группа источников | Файлы | Связанные с тестами | Сборка / manifests | Интерпретация |
|---|---:|---:|---:|---|
| Продукты Golden Greens | 70 | 5 | 8 | Исходники прикладного CEA-продукта |
| Продукты Smart Greenhouse | 98 | 2 | 13 | Исходники контроллера теплицы |
| Приложения | 190 | 37 | 17 | Смешанный набор инженерных приложений |
| Инфраструктура | 9 | 0 | 3 | Исходники инфраструктуры |
| Engineering Knowledge | 121 | 31 | 8 | Материалы знаний и инструментов |
| Публичное портфолио | 4 | 0 | 0 | Артефакты публичного портфолио |
| Домены реконструкции ERICAOS | 0 | 0 | 0 | На момент сканирования пусто |
| ERICAOS 40-Implementation | 113 | 24 | — | Историческая реализация на Python |
| ERICAOS AI Router | 1 | — | — | Кандидат исходников router |
| ERICAOS Control Center | 2 | — | — | Артефакты Control Center |
| ERICAOS LLM Router | 7 | — | — | Кандидат реализации router |
| ERICAOS Unified | 66 | 24 | — | Историческая реализация Unified |
| Sovereign Platform | 24 | 6 | 3 | Исходники платформы |
| Knowledge Graph Navigator | 10 | 1 | 1 | Кандидат приложения навигации по знаниям |

Тире означает, что историческая сводка не содержала соответствующего под-счёта. Не следует трактовать его как ноль.

## B. Каталог проектов и подсистем

| Кандидат | Класс | Родитель / связь | Исторический disposition | Запись SEP |
|---|---|---|---|---|
| Golden Greens Crop / CEA-CPS | Прикладная R&D-область | Прикладной бизнес и CEA | REBUILD | [Golden Greens](../projects/golden-greens/README.md) |
| Smart Greenhouse Controller | Дочернее приложение | Golden Greens | REBUILD | [Smart Greenhouse](../projects/smart-greenhouse/README.md); существующий [CASE-005](../case-studies/CASE-005/README.md) |
| CAR-TWIN / Car Twin Capture | Инженерное приложение | Автономная система захвата и реконструкции | INVENTORIED; существует подробная карта источников | [CAR-TWIN](../projects/car-twin/README.md); [CASE-009](../case-studies/CASE-009/README.md) |
| Industrial Runtime | Экспериментальный runtime | Отдельно от полномочий ERICA OS над workflow | ISOLATE | [Industrial Runtime](../projects/industrial-runtime/README.md); [CASE-010](../case-studies/CASE-010/README.md) |
| ERICA OS 40-Implementation | Историческое поколение платформы | Линия развития ERICA OS | REFERENCE | [ERICA OS](../projects/ericaos/README.md) |
| ERICAOS Unified | Историческое поколение платформы / линия реконструкции | Линия развития ERICA OS | HISTORICAL / REFERENCE | [ERICA OS](../projects/ericaos/README.md) |
| Current Go target | Текущая линия реализации ERICA OS в историческом отчёте | ERICA OS | RETAIN; локально протестированный фрагмент | [ERICA OS](../projects/ericaos/README.md) |
| ERICA AI Router / LLM Router | Кандидаты подсистем платформы | Маршрутизация моделей ERICA | ISOLATE / REFERENCE до проверки endpoints, auth, egress и владельца состояния | Профиль ERICA OS; отдельная страница проекта не создаётся |
| ERICA Control Center | Подсистема платформы | Операционная/управляющая поверхность ERICA OS | INVENTORIED | Профиль ERICA OS; не отдельная платформа |
| ERICA Swarm | Кандидат оркестрации агентов | Рядом с ERICA OS; отдельное состояние mission/task | REFERENCE | [ERICA Swarm](../projects/erica-swarm/README.md) |
| Smart Library | Кандидат приложения знаний/библиотеки | Подсистема знаний ERICA | ADAPT | [ERICA Library](../projects/erica-library/README.md) |
| Shredder / Content Extraction | Возможность извлечения содержимого | Конвейер ingestion ERICA Library | REFERENCE | [ERICA Library](../projects/erica-library/README.md) |
| Knowledge Forge | Кандидат последующей консолидации | Конвейер знаний ERICA | INVENTORIED / связь с исходниками требует проверки | [ERICA Library](../projects/erica-library/README.md) |
| Knowledge Graph Navigator | Кандидат приложения навигации по знаниям | Потенциальная graph UI/model ERICA Library | INVENTORIED | [Knowledge Graph Navigator](../projects/knowledge-graph-navigator/README.md) |
| SEP Edge Data Fabric | Кандидат общей инфраструктуры | SEP / edge data contracts | REFERENCE | [Edge Data Fabric](../projects/edge-data-fabric/README.md) |
| Legacy Arduino Server | Исторический аппаратный bridge | Интеграция CEA / ERICA edge | REFERENCE | Общая линия реализации; отдельную страницу продукта не создавать |
| Workspace Starter | Проектный материал | Конвенции инженерного workspace | REFERENCE | Оставить только в реестре кандидатов |
| INFOFORGE | Концепция знаний | Инженерия знаний | REFERENCE | Оставить только в реестре кандидатов |
| Information Gravity | Отдельная исследовательская / предметная концепция | Независима от runtime ERICA | ISOLATE | Оставить только в реестре кандидатов |
| Funding Map | Артефакт исследовательского/бизнес-планирования | Funding intelligence | REFERENCE | Оставить только в реестре кандидатов |
| Архив SERVER-0001 | Исторический архив | Provenance не разрешён | REFERENCE | Оставить только в реестре кандидатов |
| Кандидаты SERVER-PROJECT | Археология инфраструктуры | Коллекция исходников-кандидатов | REFERENCE | Оставить только в реестре кандидатов |
| Omarchy remediation | Исправление конкретного host | За пределами продуктового scope SEP | REJECT as SEP project | Не создавать страницу проекта |
| Core-to-Swarm advisory adapter | Экспериментальный интеграционный adapter | Граница рекомендаций ERICA ↔ Swarm | REFERENCE | Документировать под ERICA Swarm; отдельного проекта нет |

## C. Доказательства по приложениям из исторической статической карты

### CAR-TWIN

- 32 Python-модуля; 24 класса; 37 функций; 4 тестовых модуля; 1 311 строк.
- Оркестрация захвата, последовательный поворотный стол, абстракция камеры, калибровка, планирование движения, конечный автомат, цифровой двойник, manifests наборов данных и интерфейсы реконструкции.
- Тестовые модули были учтены в инвентаризации; по одному факту их наличия нельзя делать вывод о PASS/FAIL.

### Industrial Runtime

- 31 Python-модуль; 44 класса; 83 функции; 11 тестовых модулей; 4 347 строк.
- ACL, контракты, FSM, event store/event sourcing, simulator/device/MQTT, миграции, health, метрики, logging и tracing.
- Ранее сохранённый результат `8 passed` относится только к тестовому фрагменту FSM; более широкий проект описывался как начальный scaffold.

### Smart Greenhouse Controller

- Python API и точки входа приложения, конфигурация, cycle/mode engines, модули crop steering, логика автоматизации, модули digital twin и событий, а также Arduino firmware.
- Существующий CASE-005 остаётся каноническим кейсом. Не создавать второй кейс теплицы.

## D. Исторический disposition 23 кандидатов реализации

| ID | Кандидат | Disposition на 2026-11-13 | Требуемая интерпретация |
|---|---|---|---|
| C-001 | Root Python Core / 40-Implementation | INVENTORIED / REFERENCE | Происхождение и несоответствие workspace не разрешены |
| C-002 | Исторический вложенный Python Unified | HISTORICAL / REFERENCE | Раздельная структура состояния и provenance допуска не разрешены |
| C-003 | Scaffold реконструкции | INVENTORIED / REFERENCE | Входные данные для evidence/governance, не целевой runtime |
| C-004 | Industrial Runtime | UNVERIFIED / ISOLATE | Предметные и safety-контракты не оценивались |
| C-005 | Smart Library | UNVERIFIED / ADAPT | Требуется сравнение схем, безопасности и тестов |
| C-006 | Инструменты извлечения содержимого | UNVERIFIED / REFERENCE | Несколько исторических версий; проверка лицензий, parser и sandbox |
| C-007 | ERICA Swarm | UNVERIFIED / REFERENCE | Отдельное JSON-состояние задач/миссий и операции не проверены |
| C-008 | Архив SERVER-0001 | HISTORICAL / REFERENCE | Provenance, лицензия и поведение не разрешены |
| C-009 | Кандидаты SERVER-PROJECT | INVENTORIED / REFERENCE | Археология не является операционным доказательством |
| C-010 | Golden Greens CEA-CPS | INVENTORIED / REBUILD | Физические контракты, оборудование и безопасность не разрешены; необходим HIL gate |
| C-011 | Smart Greenhouse Controller | INVENTORIED / REBUILD | Физические контракты, оборудование и безопасность не разрешены; необходим HIL gate |
| C-012 | Legacy Arduino Server | HISTORICAL / REFERENCE | Назначение старого hardware/protocol неизвестно |
| C-013 | Workspace Starter | INVENTORIED / REFERENCE | Только проектный материал |
| C-014 | SEP Edge Data Fabric | INVENTORIED / REFERENCE | Проект data fabric не валидирован |
| C-015 | INFOFORGE | INVENTORIED / REFERENCE | Требуется согласовать владение концепцией знаний |
| C-016 | Information Gravity | INVENTORIED / ISOLATE | Отдельная область и governance данных |
| C-017 | Funding Map | INVENTORIED / REFERENCE | Исследовательский вход, не runtime платформы |
| C-018 | Omarchy remediation | HISTORICAL / REJECT | Исправление host за пределами целевого продуктового scope SEP |
| C-019 | Current Go target | LOCALLY_TESTED / RETAIN | В историческом отчёте проверен локальный фрагмент source/evidence/workflow/operations |
| C-020 | Standalone AI Router | UNVERIFIED / ISOLATE | Потенциальный egress, вызов не наблюдался, конфликт port/auth/limit |
| C-021 | Документы control/prompt policy | DESIGNED / REFERENCE | Декларации не доказывают enforcement в runtime |
| C-022 | Knowledge-System / Hermes | UNVERIFIED / REFERENCE | Зависимости, пути и схемы не разрешены |
| C-023 | Core-to-Swarm advisory adapter | EXPERIMENTAL / REFERENCE | Inference bridge не разделяет полномочия на задачи |

## E. Правила допуска для будущих профилей проектов

Кандидат получает отдельную страницу `projects/*` только тогда, когда его владение, назначение, границы и доказательная база могут быть описаны без дублирования родительской платформы или общей возможности.

- Дочернее приложение остаётся связанным со своей родительской прикладной областью.
- Подсистема остаётся подсистемой, даже если у неё отдельный source repository.
- Исторические поколения остаются в заметках о lineage; они не становятся параллельными активными платформами.
- Кандидаты REFERENCE и ISOLATE остаются видимыми в реестре, даже если оснований для подробного профиля пока нет.
- Количество файлов, статических символов, утверждение README или исторический disposition никогда не подтверждают статус runtime VERIFIED.
- Публичные утверждения о реализации требуют очищенных артефактов и воспроизводимых инструкций в этом репозитории.

## F. Дополнительные профили доменов манифеста

Манифест ноября 2026 года описывает девять связанных доменов. Следующие профили сохраняют работы, не представленные в исходном списке из 23 импортированных кандидатов. Они добавлены как ограниченные профили, а не повышены до статуса проверенных продуктов.

| Профиль | Классификация | Граница доказательств | Запись SEP |
|---|---|---|---|
| ERICA Model Routing / Specialist Runtime | Подсистема ERICA OS | Историческая маршрутизация task-to-model и наблюдения runtime; актуальная каноническая маршрутизация не разрешена | [AI Model Routing](../projects/ai-model-routing/README.md) |
| Offline Knowledge Archive | Проект цифрового сохранения | Кандидатные коллекции и план acquisition; полнота acquisition и доступ без сети не проверены | [Offline Knowledge Archive](../projects/offline-knowledge-archive/README.md) |
| Security Engineering / DevSecOps / IT-OT | Сквозная инженерная возможность | Отдельные workstreams hardening, архитектуры и авторизованных исследований; единого security-продукта нет | [Security Engineering](../projects/security-engineering/README.md) |
| Experimental Game and Agent Engineering | Исследовательское направление | Scope на уровне манифеста; исполняемая среда и benchmark не проверены | [Experimental Agent Lab](../projects/experimental-agent-lab/README.md) |
| Alpine Edge Node | Закрытый инфраструктурный актив | Исторический Raspberry Pi / Alpine host и отдельные сервисы; актуальный runtime и публичная воспроизводимость не заявляются | [Alpine Edge Node](../projects/alpine-edge-node/README.md) |

### Дополнительные именованные компоненты, сохранённые под владением родительской системы

- **CoreAgent / Jarvis / Hermes / supervisor concepts:** lineage runtime ИИ, coding-agent и оркестрации. Эти названия не означают автоматически отдельные продукты; до создания самостоятельных профилей необходимо согласовать идентичность репозиториев, поколения реализации и полномочия над задачами.
- **CANON task routing:** предполагаемый контракт выбора модели по задаче. Конфигурация и исторические aliases не доказывают выполнение текущего маршрута.
- **Knowledge Forge:** возможность последующей консолидации в конвейере знаний ERICA; отдельная реализация и владение пока не разрешены.
- **Shredder:** подсистема извлечения внутри ERICA Library; её спецификации и ограниченные фрагменты реализации нельзя учитывать как отдельные платформы.
- **Ultima / Elite / assembly-language research:** контекст исследования исходников и игр для экспериментального агентного домена. Не заявлять завершённый emulator, игру, agent arena или benchmark без доказательств исходников и запусков.
- **Funding Map / INFOFORGE / Information Gravity:** сохраняются как исторические исследовательские/проектные кандидаты с указанными выше disposition; не повышать их молча до активных продуктов.
- **Independent R&D / engineering business:** организационная и коммерциализационная область, представленная Golden Greens Crop и позиционированием инженерных услуг, а не отдельный программный продукт.

## G. Публичное приложение, принятое после исторического снимка инвентаризации 2026-11-13

Следующий ограниченный публичный проект был рассмотрен после исторической инвентаризации 23 кандидатов. Это дополнительный профиль, а не ретроспективное изменение исходного количества источников или disposition на 2026-11-13.

| Проект | Классификация | Доказательная база | Запись SEP |
|---|---|---|---|
| Golden Greens Spatial Product System | Отдельное публичное приложение CEA-проектирования и конфигурации | Публичная ревизия источника `ad81004a91e2499b81a9c109e45f51a859a52f67`; успешный ограниченный software workflow [45381051231](https://github.com/VitoOG/golden-greens-spatial-system/actions/runs/45381051231) | [Профиль проекта](../projects/golden-greens-spatial-system/README.md); [CASE-011](../case-studies/CASE-011/README.md) |

Это приложение относится к прикладной CEA-области Golden Greens Crop. Оно не является Smart Greenhouse controller, детерминированным embedded-контроллером, ERICA OS или выпущенной CAD/CAE/fabrication-системой. Реализация ПО и CI-доказательства не устанавливают физическую корректность проектирования, готовность производства, commissioning или агрономические результаты.

## H. Происхождение

Этот реестр является согласованием исторической инвентаризации от 2026-11-13, а не новым сканированием каждого закрытого дерева исходников. Все корни источников, commits, лицензии, дублирующие копии и состояния runtime необходимо повторно инспектировать до реализации, миграции, публикации исходников или повышения статуса.
