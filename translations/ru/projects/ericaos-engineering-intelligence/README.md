# ERICAOS Engineering Intelligence

Тип артефакта: ENGINEERING WORKFLOW CLI / REFERENCE RUNTIME PROFILE. Source ID: SRC-EEI-001 (частный источник; идентичность и приватные URL не публикуются). Проверенная ревизия источника: c34479f165d16f3a742fd9d8c199e427beb08cb9. Version: 0.1.0. Runtime: Python >=3.11; runtime package dependencies отсутствуют. Backend сборки проекта требует setuptools >=68.

## Сводка зрелости

**CI-VERIFIED:** справочная реализация CLI присутствует; приёмка целевой среды остаётся открытой.

| Область | Статус | Доказательства |
|---|---|---|
| Local workspace CLI | IMPLEMENTED | Python command-line package и entry point |
| Task contract и lifecycle | IMPLEMENTED | Версионируемая task model, проверка переходов и история |
| Offline planning | IMPLEMENTED | Детерминированный scaffold с явными unknowns |
| Optional model-provider adapter | IMPLEMENTED | Ограниченный chat-completions request/response adapter; endpoint не тестировался |
| Plan approval integrity | IMPLEMENTED | Повторная проверка SHA-256 до approval и старта задачи |
| Evidence register | IMPLEMENTED | Ограничение workspace, отказ при symlink, file digest и повторная проверка подмены |
| Reports и workspace diagnostics | IMPLEMENTED | Markdown report, workspace validator и doctor command |
| Automated tests | CI-VERIFIED | 19 package/unit/end-to-end tests и 3 inventory utility tests на Python 3.12 |
| External execution adapter | NOT IMPLEMENTED | Нет shell, произвольного code execution, изменения инфраструктуры или сети |
| Physical/OT actuation | NOT IMPLEMENTED | Нет интерфейса исполнительных механизмов или OT-протокола |
| Production deployment / security acceptance | NOT VERIFIED | Clean target install, provider, backup/restore и security review остаются открытыми |

## Роль системы

ERICAOS Engineering Intelligence — local-first CLI управления инженерными задачами, планами и доказательствами. Он преобразует запрос оператора в структурированный task contract, offline или AI-assisted plan proposal, явное принятие плана человеком, состояние работ под контролем оператора, зарегистрированные доказательства, operator acceptance attestations и Markdown report.

Это отдельно ограниченный reference runtime. Это не production runtime ERICA OS, не универсальный автономный агент, не ОС, не command executor, не security boundary для нескольких пользователей и не CPS controller.

## Реализованный workflow

NEW → PLANNED → APPROVED → IN_PROGRESS → VERIFIED.

Активную задачу можно перевести в BLOCKED; неуспешная работа в контракте v0.1.0 фиксируется как terminal state.

CLI поддерживает инициализацию workspace без перезаписи существующей конфигурации; диагностику и структурную валидацию; создание задачи с objective, scope, exclusions, constraints, risk class и acceptance criteria; offline plan generation с явными unknowns; необязательную генерацию плана моделью через chat-completions-compatible adapter; human plan approval, связанный с точным digest плана; управляемый оператором start, регистрацию evidence и запись acceptance; генерацию report и workspace validation.

Offline planning прямо указывает, что planner не инспектировал целевую систему, устройство, репозиторий или измерение. План является предложением, а не доказательством инспекции или исполнения.

## Доказательства и целостность

Реализация источника обеспечивает локальную JSON configuration/task records; запись через temporary files с последующим atomic replacement; проверки digest/size plan artifact до approval/start; workspace-relative evidence paths; отказ при path traversal, symlinks и не обычных evidence files; SHA-256 evidence registration и повторную валидацию перед acceptance; report linkage с task, acceptance criteria и evidence records.

Atomic file replacement не является multi-file transaction. В этой версии workspace рассчитан на одного writer. Backup и restore остаются операторскими процедурами.

File hash устанавливает идентичность байтов относительно записанного digest, но не доказывает подлинность evidence, калибровку, независимость происхождения или корректную интерпретацию.

## Граница AI Provider

Необязательный provider получает engineering profiles и task contract и возвращает недоверенный proposal text. Ответ не может изменить task state, approval records, permissions или evidence. Ошибки provider прекращают операцию планирования; незаметного offline или alternate-provider fallback нет.

Credentials читаются из именованной environment variable, а не хранятся в отслеживаемой workspace configuration. Размер запроса ограничен response limit адаптера. Реальный model endpoint или тест interoperability провайдера не заявляется.

Текущий URL validator принимает HTTP и HTTPS. Код не принуждает использовать только HTTPS для каждого non-loopback endpoint. Удалённое использование требует отдельно управляемой транспортной конфигурации и security review; не рассматривайте adapter как hardened remote service.

## Безопасность и граница полномочий

Risk classes A0–A4 — task metadata, а не криптографические разрешения.

В v0.1.0:
- A0 ограничен read-only policy operations.
- A1 разрешает ограниченную локальную подготовку из явного allowlist.
- Исполнение A2/A3/A4 запрещено policy module.
- Произвольный shell/code execution, destructive storage, изменение network security, external transactions, OT writes и physical actuation запрещены.
- Вывод модели не передаётся shell, tool executor, infrastructure API или actuator.

Plan approval означает только принятие задокументированного плана. Это не разрешение на исполнение. Финальный verification status — OPERATOR_ATTESTATION, а не независимая автоматическая валидация.

Будущий executor требует отдельного allowlisted interface, least-privilege enforcement, sandboxing, явного approval, привязанного к target/operation/inputs/expiry, postcondition checks, audit, recovery и независимых safety controls.

## CI Evidence

Для точной проверенной ревизии источника есть успешный CI run:
- Main source revision: c34479f165d16f3a742fd9d8c199e427beb08cb9.
- Workflow run: 52275846318, conclusion success.
- Package job: compile passed; 19 tests passed.
- Context-validation job: JSON-schema и local Markdown-link validation прошли; inventory scripts compiled; 3 inventory utility tests passed.
- Runtime environment: Python 3.12.

CI использует synthetic temporary workspaces и fixtures. Он не тестирует реальную инженерную цель, provider endpoint, deployed workspace, инфраструктуру, OT network или физическое устройство.

## Операционная приёмка остаётся необходимой

1. Установить в целевой среде и запустить eii doctor и eii validate.
2. Выполнить реальный локальный workflow с резервной копией workspace.
3. Проверить backup/restore и восстановление после прерванной записи.
4. Валидировать выбранный provider endpoint, транспорт и обработку данных, если включено AI planning.
5. Проверить workspace permissions, operator identity и retention.
6. Сохранять различие между operator attestations и независимой верификацией.
7. Повторно оценить threat model до добавления read-only repository adapter или execution extension.

## Связь с инженерным стеком

- ERICA OS владеет platform-level runtime, orchestration, context routing и recovery.
- ERICAOS Engineering Intelligence владеет ограниченным workflow задач/планов/evidence/отчётов.
- Seed NN владеет инженерией обучаемых моделей и model lifecycle artifacts.
- ASK владеет исследованием детерминированного вычислительного субстрата.
- ERICA Library владеет сохранением источников и одобренными знаниями.
- CPS controllers сохраняют все физические полномочия.

Эти границы намеренные. CLI не объединяется с runtime ERICA OS и не становится execution agent из-за использования model provider.

## Provenance

Ключевые исходные артефакты, тесты и CI evidence закреплены под SRC-EEI-001 в [Реестре интеграции источников](../../docs/SOURCE_INTEGRATION_REGISTER.md). Исходный пакет остаётся в своей инженерной рабочей среде; SEP содержит только санитизированный профиль проекта и доказательств.
