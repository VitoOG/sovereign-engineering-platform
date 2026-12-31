# Security Engineering

Тип артефакта: CROSS-DOMAIN ENGINEERING PRACTICE PROFILE. Статус зрелости: MIXED — публичная архитектура и управление представлены документами; частные исследования имеют собственную разную доказательную зрелость.

## Роль направления

Security Engineering объединяет практику обеспечения безопасности программных, сетевых, Linux/edge, cloud, supply-chain, mobile/firmware, OT/CPS, reverse-engineering/DFIR и AI/agent систем.

Это инженерное направление и профиль практики, а не заявление о сертифицированной лаборатории, универсальном аудите или успешном тестировании каждого перечисленного домена.

## Область практики

- Threat modelling, архитектура доверия и моделирование полномочий.
- Application/API и identity/security boundaries.
- Linux, network, container и edge hardening.
- Supply-chain assurance и provenance.
- Firmware, mobile, embedded и OT/CPS security.
- Reverse engineering и forensic analysis.
- Security research с ограниченным scope, evidence lifecycle и responsible disclosure.
- AI/agent tool boundaries и защита от prompt injection.

Наличие домена в таксономии не доказывает, что каждая техника была применена к конкретной цели.

## Управление исследованиями

Исследования безопасности отделены от Algorithmic Seed Kernel, Seed NN, ERICA OS model execution и CPS actuation. Ни инвентаризация инструментов, ни план, ни результат модели не создают разрешение на тестирование. Активность с целью требует точной, действующей авторизации и определённого scope.

Состояния Claim, Evidence, Scope, Eligibility, Authorization, Execution, Impact, Novelty, Report и Reward должны оставаться независимыми. Непроверенная гипотеза не становится finding; модель влияния не подтверждает реальное влияние; отправленный отчёт не означает triage или reward.

## Публичные материалы

- [Security Research Governance](../../architecture/security/SECURITY_RESEARCH_GOVERNANCE.md).
- [Threat Model](../../architecture/security/THREAT_MODEL.md).
- [Sanitized Security Research Portfolio](../../docs/SECURITY_RESEARCH_PORTFOLIO.md).

Публичное портфолио — санитизированная агрегированная сводка, а не воспроизводимый список 36 подтверждённых уязвимостей. Закрытые target identifiers, evidence locators и эксплуатационные детали не публикуются.

## Граница зрелости и утверждений

Этот профиль не заявляет о юридической оценке, сертификации, аккредитации, завершённом аудите конкретного продукта или гарантии безопасности. Технические выводы относятся только к фактическому scope, ревизии и доступным доказательствам.

## Связанные контракты

- [Контракт полномочий ИИ](../../architecture/security/AI_AUTHORITY_CONTRACT.md).
- [Модель доказательств](../../architecture/evidence/EVIDENCE_MODEL.md).
- [Публикационная граница](../../docs/PUBLICATION_BOUNDARY.md).
