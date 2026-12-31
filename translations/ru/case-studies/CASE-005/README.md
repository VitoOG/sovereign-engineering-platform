# CASE-005 — Smart Greenhouse / Controlled Environment

Тип артефакта: APPLIED CEA / CPS CASE. Статус зрелости: MIXED. Статус реализации: PRIVATE, FILE-VERIFIED для ограниченных артефактов; агрономические и сквозные результаты не измерены независимо.

## Контекст

Кейс фиксирует инженерную линию Smart Greenhouse в прикладном домене Golden Greens Crop: embedded firmware, сбор данных, backend, Serial integration и концепции автоматизации процесса выращивания.

## Артефакты и свидетельства

- Историческая инвентаризация от 2026-11-13 сообщала о 98 файлах в source root Smart Greenhouse, 2 файлах, связанных с тестами, и 13 build/manifest-файлах.
- В рамках аудита изучались Python Flask/Socket.IO service, API routes, Serial parsing/reconnect logic и Arduino firmware.
- Embedded firmware IntegratedController.ino относится к общей линии deterministic-controller и не является вторым независимым firmware asset.
- Исторические API routes охватывали automation, pump, thyristor, light recipes и growth-cycle stages.

Инвентаризационные количества и наличие файлов не являются результатом тестов или доказательством работы объекта.

## Разделение ответственности

- Golden Greens Crop — прикладной R&D-домен.
- Smart Greenhouse Controller — дочерняя линия controller/backend.
- Deterministic Controller — отдельная embedded/control-возможность.
- SW_Station — ограниченная подсистема измерений и жидкостного дозирования.
- ERICA OS — повторно используемая инженерная среда, а не владелец физического управления теплицей.

## Границы доказательств

В рамках указанного аудита не были установлены HIL, commissioning, измеренная точность калибровки на установленном оборудовании, производственная доступность или независимый биологический результат. Проверка исходников не означает, что текущий runtime активен.

Не заявляются измеренное увеличение урожайности, доказанная оптимизация crop steering, сертификация, безопасность физической установки или production deployment.

## Целевой путь управления

SENSORS → VALIDATION → EXPLICIT STATE → DETERMINISTIC CONTROLLER → INTERLOCKS → ACTUATORS → PHYSICAL FEEDBACK.

ИИ может анализировать историю и рекомендовать настройки. Прямое управление насосами, дозированием, нагревом, освещением или другими физическими нагрузками через LLM запрещено.

## Следующие этапы

1. Закрепить канонические ревизии firmware и backend.
2. Воспроизвести чистую сборку и тесты.
3. Проверить Serial frame, единицы, тайм-ауты и stale-data behavior.
4. Провести стендовые проверки выходов, interlocks и watchdog.
5. Выполнить HIL до физического использования.
6. Разделить техническую приёмку и отдельный агрономический эксперимент.

## Связанные документы

- [Golden Greens Crop](../../projects/golden-greens/README.md)
- [Smart Greenhouse Controller](../../projects/smart-greenhouse/README.md)
- [Справочная архитектура CEA / CPBS](../../architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md)
