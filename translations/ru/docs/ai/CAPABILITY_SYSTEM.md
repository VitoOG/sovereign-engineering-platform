# Краткая справка по системе возможностей (Capability System)

Тип артефакта: SPEC  
Статус зрелости: CONCEPT

## Различия

- **Capability:** атомарный контракт операции.
- **Workflow:** упорядоченная композиция capabilities.
- **Macro:** детерминированная последовательность локальной автоматизации.
- **Agent:** компонент рассуждения и оркестрации.
- **Rule:** ограничение и граница полномочий.
- **Evidence:** артефакт валидации.
- **Learning:** обновление модели или процесса на основе доказательств.
- **Evolution:** валидированное улучшение на уровне системы.

## Примитивные capabilities

- `file.search`
- `file.read`
- `file.write`
- `file.copy`
- `file.move`
- `file.rename`
- `file.archive`
- `file.convert`
- `text.rewrite`
- `markdown.normalize`
- `pdf.extract`
- `image.process`
- `diagnostics.run`
- `backup.create`
- `git.commit`
- `macro.execute`

## Протокол отсутствующей capability

Обнаружить → Спроектировать → Реализовать → Валидировать → Зарегистрировать → Повторно использовать
