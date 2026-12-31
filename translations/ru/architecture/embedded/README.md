# Embedded и детерминированное управление

Тип артефакта: SPEC  
Статус зрелости: DESIGN

Канонические контракты (авторитетные, не следует выводить их заново):

- Ответственность и полномочия уровней: [architecture/LAYER_CONTRACTS.md](../LAYER_CONTRACTS.md#l1-embedded)
- Разделение полномочий ИИ: [architecture/security/AI_AUTHORITY_CONTRACT.md](../security/AI_AUTHORITY_CONTRACT.md)
- Поведение при отказах и восстановлении: [architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md](../reliability/FAILURE_AND_RECOVERY_MODEL.md)

Темы в области ответственности этого уровня:

- FSM (конечный автомат состояний)
- Watchdog
- Гистерезис
- Debouncing
- Валидация датчиков
- Обнаружение отказов
- Блокировки (interlocks)
- Безопасные состояния
- Работа в деградированном режиме
- Восстановление
- Верификация

`[UNRESOLVED_SPEC: Requires Hardware/Code Verification]` — в этом репозитории отсутствует реализация прошивки и аппаратной части.
