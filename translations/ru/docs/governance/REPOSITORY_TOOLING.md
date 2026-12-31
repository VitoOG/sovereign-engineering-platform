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
| `tools/validate_portal_mermaid.py` | Проверяет преобразование Mermaid fences в статические SVG с intrinsic dimensions, сохранность исходного Mermaid-кода в сгенерированных страницах и разрешимость всех ссылок на SVG. |
| `tools/validate_portal_locales.py` | Проверяет наличие русского маршрута для каждого канонического документа и явного состояния translated или English fallback; сверяет значения manifest и покрытие переводом. |
| `tools/validate_portal_routes.py` | Проверяет, что для каждой Markdown-цели старой навигации MkDocs существует маршрут Portal. Это проверка совместимости при миграции, а не production-сборка MkDocs. |
| `frontend/scripts/render-mermaid.mjs` | Запускает закреплённый Mermaid CLI во время подготовки содержимого, создаёт статические SVG в `frontend/public/assets/diagrams/` и заменяет Mermaid fences на image markup с раскрываемым исходным кодом. |
| `frontend/src/layouts/PortalLayout.astro` | Определяет адаптивную трёхколоночную оболочку reader и контекстную панель документа; Mermaid в браузере не рендерится. |
| `frontend/src/content.config.ts` | Определяет канонические английскую и русскую content collections. Локализованные редакции используют общие ID документов, сохраняя отдельные записи источников и provenance. |
| `.github/workflows/pages.yml` | Запускает тесты, собирает статический Astro Portal, проверяет ссылки, статические Mermaid SVG, локали и старые маршруты, выполняет Chromium-проверки диаграмм desktop/mobile, затем публикует `frontend/dist` в GitHub Pages из `main`. |
| `.github/workflows/portal-preview.yml` | Выполняет те же проверки Portal и Chromium-проверки desktop/mobile для pull requests, затем загружает static preview и browser screenshots без публикации production. |

## Последовательность сборки

Production workflow является авторитетным. Его эквивалентная локальная последовательность из корня репозитория:

```bash
python3 -m unittest discover -s tests -p 'test_portal_*.py' -v
npm ci --prefix frontend
npm --prefix frontend run build
python3 tools/validate_portal_links.py
python3 tools/validate_portal_mermaid.py
node frontend/scripts/verify-mermaid-browser.mjs
python3 tools/validate_portal_locales.py
python3 tools/validate_portal_routes.py
```

Frontend использует закреплённый runtime Node.js и lockfile npm-зависимостей, объявленные для проекта Astro. Закреплённые Mermaid CLI и Puppeteer являются build/test dependencies: этап подготовки преобразует Mermaid fences в статические SVG до сборки страниц Astro; browser bundle не загружает Mermaid. Подготовка контента требует Python 3.12. При обновлении внешних публичных источников требуется доступ к GitHub API и исходным публичным файлам. Импортируются только репозитории, явно зарегистрированные в `wiki-sources.json`; видимость источника проверяется во время сборки.

Production-статический сайт генерируется в `frontend/dist/`. GitHub Pages публикует этот каталог под base path репозитория. Mermaid-диаграммы генерируются во время сборки как статические SVG; браузер загружает только изображения и не запускает Mermaid или Mermaid CDN.

## Владение источниками и результатами

- `.wiki-src/` является генерируемым входным staging для канонических Markdown и Markdown из allowlisted public sources.
- `frontend/src/content/docs/` и `frontend/src/content/ru/` являются генерируемыми content collections. Изменяйте канонические исходные документы и проверенные переводы, а не staged-копии.
- `frontend/public/assets/` является генерируемым staging для assets, включая предварительно отрендеренные Mermaid SVG в `assets/diagrams/`.
- `frontend/src/data/portal-source-manifest.json` содержит генерируемые метаданные идентичности и provenance.
- `frontend/dist/` является сгенерированным статическим Portal.
- Эти каталоги являются удаляемыми результатами сборки. Не редактируйте их вручную и не добавляйте в commit.

## Управление изменениями

Изменения канонических документов, переводов, политики внешних источников, генерации маршрутов или нормализации содержимого должны обновлять соответствующие staging tests и validation gates в рамках одного проверяемого изменения. Изменения обязательных публичных маршрутов должны сопровождаться обновлением route smoke tests. Изменения Mermaid build step должны сохранять раскрываемый исходный код, проверять SVG XML и intrinsic dimensions, а также проходить desktop/mobile browser checks. Изменения staging локализации должны сохранять общую идентичность документа, внутренние ссылки с учётом локали и явный fallback state.

Сгенерированный Portal является read-only слоем представления. Канонические документы репозитория и явно разрешённые публичные source repositories остаются источниками истины.
