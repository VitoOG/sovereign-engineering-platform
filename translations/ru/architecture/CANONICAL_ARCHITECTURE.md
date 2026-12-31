# Каноническая системная архитектура

Тип артефакта: SPEC (справочная каноническая системная архитектура)  
Статус зрелости: DESIGN

## Основная позиция

В этом репозитории описываются инженерные компетенции и архитектурные решения на физических, цифровых и управленческих уровнях.

Основной тезис:

- Сложные системы реального мира являются кибернетическими системами, ограниченными законами физики, ресурсами, информацией, полномочиями и правом.
- ИИ является уровнем рассуждения и оркестрации, а не неконтролируемым источником физических команд.

## Канонический конвейер

Подробная авторитетная версия с таксономией телеметрии и потоком обратной связи: [architecture/cps/CPS_CONTROL_LOOP.md](cps/CPS_CONTROL_LOOP.md). Эта диаграмма является только кратким изложением и не должна рассматриваться как альтернативное определение.

Физический замкнутый контур ниже повторяет авторитетную схему CPS Control Loop. Телеметрия и рекомендательно-политический путь вынесены отдельно, чтобы обе схемы оставались компактными и читаемыми.

```mermaid
%% SEP_DIAGRAM_NATURAL_SIZE
flowchart TB
    PW[ФИЗИЧЕСКИЙ МИР] --> SN[ДАТЧИКИ]
    SN --> AQ[СБОР ДАННЫХ]
    AQ --> VA[ВАЛИДАЦИЯ]
    VA --> SE[ОЦЕНКА СОСТОЯНИЯ]
    SE --> DC[ДЕТЕРМИНИРОВАННОЕ УПРАВЛЕНИЕ]
    DC --> AC[ВОЗДЕЙСТВИЕ]
    AC -->|физическая обратная связь| PW
```

Датчики, сбор данных, валидация, оценка состояния, детерминированное управление и исполнительный уровень независимо формируют телеметрию, которую агрегирует Observatory. Локальный ИИ выполняет рекомендательную функцию: инженерное решение проходит проверку политики, и только одобренный запрос поступает в детерминированное управление. Подробная таксономия телеметрии и граница полномочий определены в [CPS Control Loop](cps/CPS_CONTROL_LOOP.md) и [AI Authority Contract](security/AI_AUTHORITY_CONTRACT.md).

```mermaid
%% SEP_DIAGRAM_NATURAL_SIZE
flowchart TB
    SOURCES[ЭТАПЫ CPS] -.телеметрия.-> OBS[OBSERVATORY]
    OBS --> KNOWLEDGE[ЗНАНИЯ]
    KNOWLEDGE --> AI[ЛОКАЛЬНЫЙ ИИ]
    AI --> DECISION[ИНЖЕНЕРНОЕ РЕШЕНИЕ]
    DECISION --> POLICY[ПРОВЕРКА ПОЛИТИКИ]
    POLICY -->|одобренный запрос| CONTROL[ДЕТЕРМИНИРОВАННОЕ УПРАВЛЕНИЕ]
```

## Стек от основ к доказательствам

```mermaid
flowchart TB
    subgraph FOUNDATION["ФУНДАМЕНТ"]
        direction LR
        F0[ОСНОВЫ] --> F1[ФУНДАМЕНТАЛЬНЫЕ ЗАКОНЫ] --> F2[МОДЕЛЬ СИСТЕМЫ]
    end

    subgraph ENGINEERING["ИНЖЕНЕРИЯ"]
        direction LR
        F3[АРХИТЕКТУРА] --> F4[ИНЖЕНЕРИЯ] --> F5[РЕАЛИЗАЦИЯ]
    end

    subgraph ASSURANCE["ПОДТВЕРЖДЕНИЕ"]
        direction LR
        F6[ИЗМЕРЕНИЯ] --> F7[ДОКАЗАТЕЛЬСТВА] --> F8[ЭВОЛЮЦИЯ]
    end

    FOUNDATION --> ENGINEERING --> ASSURANCE
```

## Разделение полномочий

Подробный контракт: [architecture/security/AI_AUTHORITY_CONTRACT.md](security/AI_AUTHORITY_CONTRACT.md).

```mermaid
flowchart TB
    subgraph DECISION["РЕКОМЕНДАЦИЯ И ПОЛИТИКА"]
        direction LR
        AI[ИИ / Агент] --> R[Рекомендация] --> V[Валидация] --> P[Политика]
    end

    subgraph EXECUTION["ДЕТЕРМИНИРОВАННОЕ ИСПОЛНЕНИЕ"]
        direction LR
        C[Детерминированное управление] --> E[Прошивка / PLC / Edge] --> A[Исполнительные механизмы]
    end

    DECISION -->|разрешённый запрос| EXECUTION
```

Критическое правило:

- Запрещён неконтролируемый путь от LLM к GPIO, реле, дозированию или насосу.

## Модель CPS runtime

Заменена документом [architecture/cps/CPS_CONTROL_LOOP.md](cps/CPS_CONTROL_LOOP.md); сохранена здесь только как краткое изложение, согласованное с ним.

```mermaid
flowchart TB
    subgraph PHYSICAL["ФИЗИЧЕСКОЕ НАБЛЮДЕНИЕ"]
        direction LR
        PW[Физический мир] --> S[Датчики] --> AQ[Сбор данных] --> VA[Валидация]
    end

    subgraph CONTROL["ЛОКАЛЬНОЕ УПРАВЛЕНИЕ"]
        direction LR
        ST[Оценка состояния] --> CT[Детерминированное управление] --> AC[Исполнительные механизмы]
    end

    subgraph KNOWLEDGE["КОНВЕЙЕР ЗНАНИЙ"]
        direction LR
        TM[Телеметрия состояния] --> KN[Знания] --> RG[RAG] --> LA[Локальный ИИ]
    end

    subgraph GOVERNANCE["РЕШЕНИЕ И ПОЛНОМОЧИЯ"]
        direction LR
        ED[Инженерное решение] --> CV[Проверка политики] --> CP[Одобренная команда]
    end

    PHYSICAL -->|проверенные измерения| CONTROL
    CONTROL -->|воздействие и обратная связь| PHYSICAL
    CONTROL -.телеметрия.-> KNOWLEDGE
    KNOWLEDGE --> GOVERNANCE
    GOVERNANCE -->|одобренная команда| CONTROL
```

## Контракты уровней

Полные контракты для каждого уровня (ответственность, входы, выходы, владение состоянием, полномочия, поведение при отказах, ответственность за восстановление и доказательства): [architecture/LAYER_CONTRACTS.md](LAYER_CONTRACTS.md).

- L0 Physical
- L1 Embedded
- L2 Edge
- L3 Network
- L4 Data/Knowledge
- L5 Intelligence
- L6 Evolution

## Контракт надёжности

Полная модель с классами отказов, источниками обнаружения и контрактами для каждого этапа: [architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md](reliability/FAILURE_AND_RECOVERY_MODEL.md).

```mermaid
flowchart LR
    D[ОБНАРУЖИТЬ] --> I[ИЗОЛИРОВАТЬ]
    I --> G[ДЕГРАДИРОВАТЬ]
    G --> R[ВОССТАНОВИТЬ]
    R --> V[ПРОВЕРИТЬ]
```

## Модель наблюдаемости

```mermaid
flowchart TB
    subgraph LOCAL["ЛОКАЛЬНАЯ ПРОСТРАНСТВЕННАЯ ИЕРАРХИЯ"]
        direction LR
        D[УСТРОЙСТВО] --> Z[КОМНАТА / ЗОНА] --> B[ЗДАНИЕ]
    end

    subgraph CIVIC["ТЕРРИТОРИАЛЬНАЯ ИЕРАРХИЯ"]
        direction LR
        F[ОБЪЕКТ] --> DI[РАЙОН] --> C[ГОРОД]
    end

    subgraph OBSERVABILITY["НАБЛЮДЕНИЕ И ВОССТАНОВЛЕНИЕ"]
        direction LR
        O[OBSERVATORY] --> SS[СОСТОЯНИЕ СИСТЕМЫ] --> W[WATCHDOG] --> FD[ОБНАРУЖЕНИЕ ОТКАЗОВ] --> RC[ВОССТАНОВЛЕНИЕ]
    end

    LOCAL --> CIVIC
    LOCAL --> OBSERVABILITY
    CIVIC --> OBSERVABILITY
```

Наблюдаемость является механизмом построения состояния системы, а не только панелью мониторинга.

## Дисциплина доказательств и утверждений

Полная модель: [architecture/evidence/EVIDENCE_MODEL.md](evidence/EVIDENCE_MODEL.md).

Допустимые значения Maturity Status (их нельзя смешивать со значениями Artifact Type, такими как POLICY, PLACEHOLDER или FLAGSHIP ARCHITECTURE):

- CONCEPT
- HYPOTHESIS
- DESIGN
- IMPLEMENTATION
- EXPERIMENT
- MEASURED
- VERIFIED
- [UNRESOLVED_SPEC: Requires Hardware/Code Verification]

Эпистемическая иерархия:

```mermaid
flowchart TB
    subgraph RESEARCH["ИССЛЕДОВАНИЕ"]
        direction LR
        I[ИДЕЯ] --> C[КОНЦЕПЦИЯ] --> H[ГИПОТЕЗА] --> D[ПРОЕКТНОЕ РЕШЕНИЕ]
    end

    subgraph DELIVERY["РЕАЛИЗАЦИЯ И ПРОВЕРКА"]
        direction LR
        IM[РЕАЛИЗАЦИЯ] --> EX[ЭКСПЕРИМЕНТ] --> M[ИЗМЕРЕНИЕ] --> E[ДОКАЗАТЕЛЬСТВО]
    end

    subgraph OUTCOME["РЕЗУЛЬТАТ"]
        direction LR
        VR[ПОДТВЕРЖДЁННЫЙ РЕЗУЛЬТАТ] --> EK[ИНЖЕНЕРНОЕ ЗНАНИЕ]
    end

    RESEARCH --> DELIVERY --> OUTCOME
```

## Навигация

- [Основы](../docs/foundations/README.md)
- [Каноническая терминология](../docs/foundations/TERMINOLOGY.md)
- [Карта доменов системной архитектуры](README.md)
- [Контракты уровней](LAYER_CONTRACTS.md)
- [CPS / CEA / CPBS](cps/README.md)
- [Архитектура Edge и данных](data/README.md)
- [Архитектура интеллектуального слоя](intelligence/README.md)
- [Архитектура знаний](knowledge/README.md)
- [Архитектура безопасности](security/README.md)
- [Надёжность и восстановление](reliability/FAILURE_AND_RECOVERY_MODEL.md)
- [Модель доказательств](evidence/EVIDENCE_MODEL.md)
- [Прослеживаемость](TRACEABILITY.md)
- [Проекты](../projects/README.md)
- [Тематические кейсы](../case-studies/README.md)
- [Записи доказательств](../evidence/README.md)
- [Машиночитаемые схемы](../schemas/README.md)
