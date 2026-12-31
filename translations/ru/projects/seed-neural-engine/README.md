# Seed NN — инженерия нейронных моделей

Тип артефакта: NEURAL MODEL ENGINEERING SUBSYSTEM PROFILE. Статус зрелости: MIXED. Контракты и пакет метаданных/provenance реализованы и проверялись через CI; нейронное численное ядро, обучение и inference engine не реализованы в проверенном источнике.

## Роль системы

Seed NN — специализированный компонент инженерии нейронных моделей: датасеты, идентичность моделей, записи обучения, checkpoint, оценка, inference contracts, model lifecycle и воспроизводимые release artifacts.

Seed NN отличается от Algorithmic Seed Kernel (ASK). ASK исследует детерминированный вычислительный субстрат; Seed NN относится к обучаемым/вероятностным моделям. Они могут взаимодействовать через явные контракты, но не должны смешиваться в одну реализацию или одну зрелость.

## Проверенная реализация

Проверенный пакет включает Python-контракты и helpers для DatasetManifest, ModelManifest и EvaluationReport; SHA-256 helpers для байтов/файлов; явные переходы жизненного цикла кандидата модели с требованиями к digest-ссылкам.

Для закреплённой ревизии CI завершил 22 теста на Python 3.11 и 22 теста на Python 3.12. Проверки охватывали валидацию metadata, раздельные ID split, конечность метрик оценки, SHA-256 helpers и переходы lifecycle.

## Не реализовано в проверенном источнике

Не заявляются neural numerical engine, tensor operators, autodiff, optimizer, training loop, inference server/adapter, model registry service, benchmark качества модели или автономное продвижение/развёртывание модели.

Отдельный RFC архитектурной интеграции от 2026-12-28 имел статус DRAFT / PROPOSED / NOT IMPLEMENTED / NOT RATIFIED.

## Архитектурные границы

- Seed NN владеет артефактами/контрактами модели и её жизненного цикла.
- ERICA OS владеет маршрутизацией задач, контекстом, workflow и orchestration.
- ERICA Library владеет источниками, retrieval и одобренными знаниями.
- ASK остаётся отдельным исследованием детерминированных вычислений.
- CPS-контроллеры сохраняют физическое состояние и полномочия исполнительных механизмов.

Вывод модели является оценкой или предложением, а не измеренным фактом, политическим решением или физической командой. Прямой путь LLM/модели к GPIO, relay, pump или dosing запрещён.

## Следующие этапы

1. Выбрать ограниченную задачу обучения и закрепить версию датасета/split.
2. Реализовать минимальный CPU backend после фиксации numerical contracts.
3. Сохранить TrainingRun, checkpoint и evaluation provenance.
4. Ввести независимые эталонные задачи и анализ неопределённости.
5. Определить inference adapter и error/resource semantics.
6. Ввести human/policy gate для продвижения модели.
7. Проверить воспроизводимость по точному digest артефактов.

Связанные документы: [Контракт жизненного цикла модели и инференса](../../architecture/intelligence/MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md), [Архитектура вычислений и интеллектуального слоя](../../architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md).
