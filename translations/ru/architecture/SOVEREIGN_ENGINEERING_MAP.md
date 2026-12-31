# SOVEREIGN ENGINEERING PLATFORM

Киберфизические системы · Суверенный Edge · Детерминированное управление · Локальный ИИ · Инженерная эволюция

Тип артефакта: SPEC (сводная карта)  
Статус зрелости: DESIGN (для самой карты; зрелость компонентов указана отдельно по источникам)

> Инженерные системы, работающие в реальном мире.

Документ объединяет сведения о технологиях и зрелости подсистем. Он не переопределяет канонические контракты, а ссылается на авторитетные документы для каждого из них. Согласно [Модели доказательств](evidence/EVIDENCE_MODEL.md), повествовательное описание runtime, каким бы подробным оно ни было, само по себе не является доказательством. Каждая строка имеет фактическое основание: **file-verified** (артефакт непосредственно изучен), **public-source / CI-backed** (связаны публичная ревизия источника и workflow), **design document** (в репозитории существует каноническая спецификация) или **self-reported** (описано в предоставленном тексте, независимо не инспектировалось).

Инвентаризация — не архитектура. Архитектура — не реализация. Реализация — не эксплуатация. Эксплуатация — не верификация. Верификация требует доказательств.

---

## OUTPUT A — Аудит архитектуры

| Слой | Система | Технологии | Функция | Артефакт | Зрелость | Доказательства / верификация |
|---|---|---|---|---|---|---|
| L0 Physical | Golden Greens Crop / CEA + aquaponics | pH, TDS/EC, DHT, DS18B20, газовые датчики, насосы, свет, дозирование | CEA и управление биологическим процессом | Закрытые артефакты реализации: сервис контроллера и embedded-прошивка, исходники здесь не опубликованы | IMPLEMENTED — PRIVATE (управление/телеметрия); CONCEPT/R&D (биологический/агрономический результат) | Код управления и прошивка проверены по файлам; агрономические результаты сообщены, но не измерены независимо. См. [CASE-005](../case-studies/CASE-005/README.md) |
| L0 Physical | Использование отходящего тепла дата-центра | Концепция теплообмена | Повторное использование тепла для CEA/aquaponics | Только архитектурный текст | CONCEPT | Самоотчёт; независимая проверка отсутствует |
| L1 Embedded | Прошивка ATmega4809, IntegratedController.ino | C/C++, ADC, PWM, UART, неблокирующее планирование millis() | Сбор данных, pH/EC/VPD, управление исполнительными механизмами | Закрытая кодовая база, исходник непосредственно прочитан | IMPLEMENTED — PRIVATE | Таблица калибровки pH, Nernst-компенсация и формула VPD найдены; поведение на оборудовании и точность калибровки не проверены. См. [CASE-003](../case-studies/CASE-003/README.md) |
| L2 Edge | Raspberry Pi 4, Debian, systemd | Edge supervision | Перезапуск сервисов, восстановление, локальная оркестрация | Закрытые systemd unit-файлы | IMPLEMENTED (unit-файлы существуют) | Файлы проверены; установка, enable и работа на каком-либо хосте не подтверждены |
| L2 Edge | Arduino bridge | Python, Flask, Flask-SocketIO, pyserial | Serial-телеметрия и переподключение | Закрытые исходники bridge | IMPLEMENTED | Исходники проверены; развёртывание и связь с реальным оборудованием не подтверждены |
| L2 Edge | CoreAgent | Python, asyncio | Runtime агента, маршрутизация моделей, память, ingestion проектов | Закрытые исходники CoreAgent | IMPLEMENTED — PRIVATE; тесты существуют и запускались | Проверены исходники, .pytest_cache и сохранённый лог 5 passed / 8 warnings; production deployment и измеренная производительность не подтверждены |
| L2 Edge | Industrial Event Runtime Simulator (FSM slice) | Python, типизированная FSM | Guards переходов, история, метрики | Закрытая рабочая область; статус проекта Initial Scaffold | IMPLEMENTED — PRIVATE (только FSM slice) | Сохранённый pytest log: 8 passed для tests/test_fsm.py; event sourcing, observability и simulator вокруг FSM по README не реализованы |
| L3 Network | Sovereign mesh (WireGuard/Headscale/Tailscale) | Overlay networking | Частная связность и сегментация | Бинарные файлы headscale/tailscale/tailscaled найдены в закрытой Termux/Debian-среде; на отдельном Raspberry Pi tailscaled.service значился enabled | DESIGN / CONCEPT; конфигурация mesh и топология не найдены | Бинарные файлы подтверждены предоставленным transcript, состояние unit на Pi проверено по файлу. В Termux/Debian не найден работающий процесс или listening socket; enabled на Pi не доказывает работу. См. [CASE-004](../case-studies/CASE-004/README.md) |
| L4 Data/Knowledge | Obsidian, anchors, RAG ingestion | Markdown, embeddings | Сохранение инженерных знаний | Закрытая документация и компоненты ingestion | DESIGN (структура), IMPLEMENTED (код ingestion) | Исходники ingestion/embedding существуют; заполненность базы знаний и качество retrieval не проверены |
| L5 Intelligence | Локальный inference (llama.cpp/llama-server, Qwen2.5-0.5B GGUF) | ARM NEON, GGUF | Локальный анализ и рекомендации | Файл модели + systemd unit | IMPLEMENTED | Файл модели и unit найдены; throughput/latency и текущий запуск сервиса не подтверждены |
| L5 Intelligence | Граница полномочий ИИ | Policy gate | Предотвращение неконтролируемого AI actuation | [Контракт полномочий ИИ](security/AI_AUTHORITY_CONTRACT.md) | DESIGN | Реализация enforcement не найдена в публичном репозитории или изученных закрытых файлах |
| L6 Evolution | Engineering Evolution Loop | Observe → Knowledge → RAG → AI → Analysis → Change → Validation → Deploy | Непрерывное подтверждённое улучшение | [Инженерная эволюция](evolution/README.md) | DESIGN | Ни в одной из сред не реализовано |
| Сквозной прикладной слой | Golden Greens Spatial Product System | JavaScript, WebGL, каталог, процедурная генерация сцены, предварительное расчётное ядро, JSON/CSV/OBJ export | Браузерная параметрическая конфигурация продукта CEA и концептуальная пространственная визуализация | Отдельное публичное приложение, ревизия [ad81004](https://github.com/VitoOG/golden-greens-spatial-system/commit/ad81004a91e2499b81a9c109e45f51a859a52f67) | IMPLEMENTATION (приложение); EXPERIMENT (ограниченные автоматизированные проверки) | Публичный исходник и CI [45381051231](https://github.com/VitoOG/golden-greens-spatial-system/actions/runs/45381051231): проверки каталога, расчёта/сцены, испанской локализации и Pages entry points. Browser E2E, FreeCAD runtime, физическая корректность и готовность производства не подтверждены |
| Сквозная инфраструктура | Portable ARM64 Engineering Node (Termux + PRoot Debian 13) | clang/LLVM, radare2, nmap/tshark, nuclei/ffuf, Go, Rust, Python, solc/slither | Переносимая среда разработки, безопасности и диагностики | [ARM64 workstation](../projects/arm64-workstation/README.md) | IMPLEMENTED — PRIVATE (устройство существует); зрелость компонентов смешанная | Проверены два реальных audit report, включая фактически выполненный Nmap scan; полный список пакетов самоотчётный. Локальный Nmap и ADB вызовы проверены. По ps/ss nginx, sshd, headscale, tailscaled, named и suricata были установлены, но не работали на момент фиксации |
| Сквозное исследование | Web3 & Distributed-Protocol Security Research | Анализ исходников протоколов, авторизация/подписи, учёт активов, инварианты жизненного цикла, execution evidence, локальная/синтетическая валидация | Исследования безопасности протоколов с опорой на доказательства | Закрытые рабочие направления; санитизированное сводное портфолио в [SECURITY_RESEARCH_PORTFOLIO.md](../docs/SECURITY_RESEARCH_PORTFOLIO.md) | PRIVATE PRACTICE — MIXED MATURITY | Закрытые обзоры и валидации независимо не воспроизводятся из SEP | Снимок 2026-12-09: 36 кандидатных записей в 13 обезличенных группах; это не 36 подтверждённых уязвимостей или завершённых оценок |
| Сквозная инженерия | Cybersecurity Engineering Assurance | Application/API, identity, cloud/network, Linux/container, supply chain, mobile/firmware/OT/CPS, reverse engineering/DFIR, AI/agent | Ограниченное обеспечение безопасности, threat modelling и валидация доказательств | [Security Engineering](../projects/security-engineering/README.md), санитизированное [портфолио](../docs/SECURITY_RESEARCH_PORTFOLIO.md) | DESIGN / PRIVATE PRACTICE — MIXED MATURITY | Публичная архитектура и таксономия практики; зрелость закрытых исполнений различается | Покрытие по доменам не доказывает, что каждая техника была применена; целевые находки не публикуются |
| Сквозная наблюдаемость | Security/network observability | Suricata, Zeek, Wazuh, nmap, tcpdump | Защита сети и диагностика | Только упоминается | CONCEPT / tooling roadmap | Самоотчёт; независимо не проверено |

Отдельный Spatial Product System включён как пример публичного приложения; он не является интегрированным компонентом SEP или подсистемой полномочий управления. Другие противоречия и квалификации доказательств регулируются [COMPETENCY_EVIDENCE_MATRIX.md](../docs/evidence/COMPETENCY_EVIDENCE_MATRIX.md). Повторяющийся риск — повествовательные документы или вставленные из чата «canon» могут приписывать статус IMPLEMENTED/VERIFIED элементам без проверяемого артефакта. В этой карте зрелость повышается только при наличии открытого и прочитанного исходного файла или независимо воспроизводимого подтверждения.

---

## OUTPUT B — Сводная карта (Design)

```mermaid
flowchart TB
    subgraph L6[L6 - ИНЖЕНЕРНАЯ ЭВОЛЮЦИЯ - DESIGN]
        EVO[Наблюдение -> Знания -> RAG -> Локальный ИИ -> Анализ -> Изменение -> Валидация -> Развёртывание]
    end
    subgraph L5[L5 - ИНТЕЛЛЕКТ]
        AI[Локальный ИИ: llama-server + Qwen2.5-0.5B\nIMPLEMENTED - file-verified]
        AUTH[Граница полномочий ИИ\nDESIGN - enforcement отсутствует]
        AGENT[CoreAgent runtime\nIMPLEMENTED - file-verified, tests run]
    end
    subgraph L4[L4 - ДАННЫЕ / ЗНАНИЯ]
        KB[Obsidian / Anchors / Docs\nDESIGN structure]
        RAG[Embeddings / Ingestion code\nIMPLEMENTED - file-verified]
    end
    subgraph L3[L3 - СЕТЬ]
        MESH[Sovereign Mesh: WireGuard/Headscale/Tailscale\nDESIGN / CONCEPT - self-reported, not verified]
    end
    subgraph L2[L2 - EDGE]
        PI[Raspberry Pi 4 / systemd units\nIMPLEMENTED - file-verified unit files]
        BRIDGE[Arduino bridge - Flask/SocketIO/pyserial\nIMPLEMENTED - file-verified]
    end
    subgraph L1[L1 - EMBEDDED / ДЕТЕРМИНИРОВАННОЕ УПРАВЛЕНИЕ]
        MCU[ATmega4809 firmware\nIMPLEMENTED - PRIVATE / FILE-VERIFIED]
    end
    subgraph L0[L0 - ФИЗИЧЕСКИЙ УРОВЕНЬ]
        CEA[CEA biological / agronomic outcomes\nHYPOTHESIS - unmeasured]
    end
    subgraph ARM64[PORTABLE ARM64 ENGINEERING NODE - cross-cutting]
        TERMUX[Termux ARM64 userspace]
        DEBIAN[Nested Debian 13 via PRoot]
        DEVTOOL[Dev: clang/LLVM, Python, Rust, Go]
        NETTOOL[Network diagnostics: nmap, tshark, mtr]
        SECTOOL[Security: nuclei, ffuf, slither]
    end
    CEA -.->|physical integration / HIL unverified| MCU
    MCU -.->|serial integration not runtime-verified| BRIDGE
    PI -.->|bridge host / service runtime unverified| BRIDGE
    PI --> MESH
    PI --> AI
    AI --> AUTH
    AUTH -.->|target path; enforcement not implemented| MCU
    PI --> KB --> RAG --> AGENT --> EVO
    EVO -.->|policy-gated, not implemented| AUTH
    TERMUX --> DEBIAN
    DEBIAN --> DEVTOOL
    DEBIAN --> NETTOOL
    DEBIAN --> SECTOOL
    ARM64 -.->|manual, not automated| PI
    ARM64 -.->|manual, not automated| MESH
```

Легенда:
- Сплошная стрелка — прямая зависимость или отношение управления согласно проекту.
- Пунктирная стрелка — не реализованная, ручная или не обеспеченная enforcement связь; она явно не автоматизирована.
- IMPLEMENTED — file-verified: фактический артефакт был открыт и прочитан.
- DESIGN: спецификация существует, работающая реализация не обнаружена.
- CONCEPT / self-reported: описано только в повествовательном тексте, артефакт не проверялся.

Граница зрелости: file-verified прошивка и код контроллера в закрытом контуре не подтверждают сквозную Serial-интеграцию, поведение HIL, ввод в эксплуатацию или биологическую/агрономическую производительность. Это остаётся непроверенным или неизмеренным в [CASE-003](../case-studies/CASE-003/README.md) и [CASE-005](../case-studies/CASE-005/README.md).

## Граница полномочий ИИ (ссылка на контракт, не переопределение)

Каноническое определение: [Контракт полномочий ИИ](security/AI_AUTHORITY_CONTRACT.md). В проекте запрещён неконтролируемый путь LLM → GPIO/relay/dosing/pump. В ходе аудита в закрытой инженерной среде не найден код enforcement; на практике граница остаётся только DESIGN, а не работающей защитой.

## Граница суверенности

Согласно архитектурному намерению в [сетевой архитектуре](network/README.md), LOCAL SYSTEM не требует доступности cloud/public internet. Развёрнутая конфигурация sovereign mesh, которая независимо подтвердила бы работу этого принципа сегодня, не найдена.

## Граница доказательств

CLAIM → IMPLEMENTATION → TEST → MEASUREMENT → EVIDENCE → VERIFICATION согласно [Модели доказательств](evidence/EVIDENCE_MODEL.md). Публичный Spatial Product System достигает IMPLEMENTATION для ограниченного браузерного приложения и EXPERIMENT для упомянутых автоматизированных проверок. Эти доказательства относятся к отдельному публичному приложению, а не к интегрированному runtime SEP или физической системе CEA. Физическая производительность, производство, ввод в эксплуатацию и агрономический результат здесь не имеют статуса MEASURED или VERIFIED.

## Работа с импортированным повествовательным содержимым

Описания состояния системы, вставленные из чата или документов (какими бы подробными и уверенными они ни были), являются доказательством наличия утверждения, но не доказательством факта. Они классифицируются, и только file-verified или независимо воспроизводимое содержимое получает в этом репозитории статус IMPLEMENTED/MEASURED/VERIFIED. Правило применяется ретроспективно к этой карте и ко всем последующим согласованиям.
