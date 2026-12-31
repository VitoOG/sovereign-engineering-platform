# Observatory и Watchdog

Тип артефакта: SPEC  
Статус зрелости: DESIGN

Таксономия телеметрии, используемая этой моделью: [architecture/cps/CPS_CONTROL_LOOP.md](../cps/CPS_CONTROL_LOOP.md).

Уровни агрегации:

- Устройство
- Комната / зона
- Здание
- Объект
- Район
- Город

Поток:

Телеметрия -> Observatory -> Явное состояние системы -> Watchdog -> Обнаружение отказа -> Восстановление

Наблюдаемость является механизмом построения состояния и поддержки управления.

## Архитектура наблюдаемости (проектная модель)

```mermaid
flowchart TD
    T1[Телеметрия датчиков] --> OBS[Observatory]
    T2[Телеметрия управления] --> OBS
    T3[Обратная связь исполнительных механизмов] --> OBS
    T4[Телеметрия безопасности] --> OBS
    T5[Телеметрия ИИ/агентов] --> OBS
    OBS --> SS[Явное состояние системы]
    SS --> WD[Watchdog]
    WD -->|аномалия| FD[Обнаружение отказа]
    WD -->|штатно| SS
    FD --> RC[Процесс восстановления]
    RC -->|согласно FAILURE_AND_RECOVERY_MODEL| SS
```

Таксономия источников: [architecture/cps/CPS_CONTROL_LOOP.md](../cps/CPS_CONTROL_LOOP.md). Процесс восстановления: [architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md](../reliability/FAILURE_AND_RECOVERY_MODEL.md). В этом репозитории нет реализации runtime.
