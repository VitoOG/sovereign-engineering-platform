# Инструменты репозитория

Тип артефакта: ENGINEERING REFERENCE

Статус зрелости: DESIGN

Документ описывает утилиты уровня репозитория, используемые для сопровождения модели содержимого Sovereign Engineering Platform (SEP) и публикации статического Engineering Portal. Эти утилиты подготавливают и проверяют документацию. Они не предоставляют runtime приложения, runtime инфраструктуры, полномочия записи в OT или полномочия управления физическими исполнительными механизмами.

## Ответственность инструментов

| Утилита | Ответственность |
|---|---|
| `tools/build_wiki_source.py` | Подготавливает каноническую документацию репозитория и явно разрешённые публичные источники в игнорируемом входном каталоге `.wiki-src/`. Разрешает точные source commits, проверяет Git blob hashes, применяет фильтры публикации, нормализует исходные ссылки и создаёт provenance внешних источников. |
| `tools/stage_portal_content.py` | Преобразует staged canonical Markdown и проверенные редакции `translations/ru/` в Astro content collections; копирует разрешённые assets; переписывает внутренние ссылки с учётом локали; создаёт manifest документов и provenance; сохраняет неизвестные метаданные как неизвестные. |
| `tools/validate_portal_links.py` | Проверяет локальные `href` и `src` в сгенерированном HTML относительно GitHub Pages base path и реально созданных файлов. |
| `tools/validate_portal_mermaid.py` | Проверяет, что исходные Mermaid-блоки сохраняются после Markdown rendering и локально подключённый Mermaid runtime входит в сгенерированные JavaScript assets. |
| `tools/validate_portal_locales.py` | Проверяет наличие русского маршрута для каждого канонического документа и явного состояния translated или English fallback; сверяет значения manifest и покрытие переводом. |
| `tools/validate_portal_routes.py` | Проверяет, что для каждой Markdown-цели старой навигации MkDocs существует маршрут Portal. Это проверка совместимости при миграции, а не production-сборка MkDocs. |
| `frontend/src/layouts/PortalLayout.astro` | Определяет адаптивную трёхколоночную оболочку reader, контекстную панель документа, интеграцию Mermaid renderer и локализованные состояния источников/ошибок. |
| `frontend/src/content.config.ts` | Определяет канонические английскую и русскую content collections. Локализованные редакции используют общие ID документов, сохраняя отдельные записи источников и provenance. |
| `.github/workflows/pages.yml` | Запускает тесты, собирает статический Astro Portal, проверяет ссылки, Mermaid, локали и совместимость старых маршрутов, затем публикует `frontend/dist` в GitHub Pages из `main`. |
| `.github/workflows/portal-preview.yml` | Выполняет те же проверки Portal для pull requests и загружает статический preview artifact без публикации production. |

## Последовательность сборки

Production workflow является авторитетным. Его эквивалентная локальная последовательность из корня репозитория:

```bash
python3 -m unittest discover -s tests -p 'test_portal_*.py' -v
npm ci --prefix frontend
npm --prefix frontend run build
python3 tools/validate_portal_links.py
python3 tools/validate_portal_mermaid.py
python3 tools/validate_portal_locales.py
python3 tools/validate_portal_routes.py
```

Frontend использует закреплённый runtime Node.js и lockfile npm-зависимостей, объявленные для проекта Astro. Этап подготовки контента требует Python 3.12. При обновлении внешних публичных источников требуется доступ к GitHub API и исходным публичным файлам. Импортируются только репозитории, явно зарегистрированные в `wiki-sources.json`; видимость источника проверяется во время сборки.

Production-статический сайт генерируется в `frontend/dist/`. GitHub Pages публикует этот каталог под base path репозитория. Mermaid включён в локальный frontend bundle; обычное отображение документов не требует runtime-запроса к Mermaid CDN.

## Владение источниками и результатами

- `.wiki-src/` является генерируемым входным staging для канонических Markdown и Markdown из allowlisted public sources.
- `frontend/src/content/docs/` и `frontend/src/content/ru/` являются генерируемыми content collections. Изменяйте канонические исходные документы и проверенные переводы, а не staged-копии.
- `frontend/public/assets/` является генерируемым staging для assets.
- `frontend/src/data/portal-source-manifest.json` содержит генерируемые метаданные идентичности и provenance.
- `frontend/dist/` является сгенерированным статическим Portal.
- Эти каталоги являются удаляемыми результатами сборки. Не редактируйте их вручную и не добавляйте в commit.

## Управление изменениями

Изменения канонических документов, переводов, политики внешних источников, генерации маршрутов или нормализации содержимого должны обновлять соответствующие staging tests и validation gates в рамках одного проверяемого изменения. Изменения обязательных публичных маршрутов должны сопровождаться обновлением route smoke tests. Изменения Mermaid integration должны сохранять source fallback и обновлять Mermaid validation. Изменения staging локализации должны сохранять общую идентичность документа, внутренние ссылки с учётом локали и явный fallback state.

Сгенерированный Portal является read-only слоем представления. Канонические документы репозитория и явно разрешённые публичные source repositories остаются источниками истины.
