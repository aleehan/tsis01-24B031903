---
id: 2
date: 2026-12-02
tool: Claude Code (Claude desktop app, Code tab) with the unslop skill and the built-in browser pane
model: Claude Opus 5.5 (claude-opus-5-5)
stage: implementation
---
## Prompt summary

I answered the agent's content questions (student ID, name, GitHub, major, school, subjects, hobbies, achievements, work, projects, contacts, photo). Context given: both assignment PDFs from exchange 01, the course template folder `tsis01-template/`, my photo, and the earlier decisions (HTML/CSS/JS, one page, links only, no login). The agent then wrote T1-T3 documents first and the code after them, asking me two more questions on the way.

## Exact prompt

The photo was attached to the message.

```
1. 24B031903
2. Murat(surname) Alikhan(name)
3. git: [aleehan](https://github.com/aleehan) , InfinityFree нет
4. 4. Специальность, курс, год поступления
Information Systems (бакалавриат) в KBTU, 3 курс. с 2024 года, выпуск ожидается в 2028. 
5. Школа 156 Алматы
6. Пройденные предметы
   * AI-Driven Software Engineering: разработка с AI-инструментами (Bolt.new и др.), Git/GitHub, аудит кода, отчёты по заданиям.
   * Information Systems (INFT3107): как информационные системы поддерживают бизнес (по учебнику O'Brien & Marakas).
   * Cybersecurity Essentials (Cisco NetAcad): основы кибербезопасности, угрозы, защита сетей, лабораторные работы.
   * Веб-разработка (семинары MetaWatch): HTML/CSS и основы PHP на примере страницы мониторинга пациентов.
   * Базы данных: групповая презентация о том, как банки проектируют схемы БД.
   * Statistics
7. Хобби и интересы: CS2, GYM, Sking
8. Достижения
   * 3 место с командой на хакатоне в SDU (1 курс).
   * Сейчас проходите Cisco NetAcad Cybersecurity Essentials. 
9. Внеучебная деятельность
Есть работа: с сентября 2025 вы Operational Specialist в Samsung Electronics (заказы в e-commerce и консультации клиентов). Её можно указать здесь или отдельным пунктом «Опыт».
10. Проекты
   * Promptly: full-stack приложение на React, Node.js/Express и PostgreSQL. Для него вы написали тест-план, тест-кейсы и баг-репорты. Ссылка: github.com/aleehan/promptly.ai
   * Gamekeeper: десктопная программа, которая блокирует CS2, когда исчерпан дневной лимит матчей. Ссылки нет.
11. Планы не хочу разглашать 
12. Контакты
GitHub: github.com/aleehan. Telegram: @aleehan1, LinkedIn: https://www.linkedin.com/in/alikhan-murat-baurzhanuly/ 
Языки (можно добавить отдельным пунктом): казахский (родной), русский (свободно), английский (B1).
13. Фото прикрепил

14. Пока пожелании по дизайну нет, главное что бы он не был ии слопом
```

Answers I gave in the agent's question dialog during this exchange:

| Question (agent) | Options offered | My answer |
| --- | --- | --- |
| Visual direction? | "Stone and evening" (light warm, navy accent, timeline) / "Night terminal" (dark ink, mono labels, KK/RU/EN as keycaps) | Night terminal |
| The `plans` section is required but you don't want to disclose plans. What to write? | Only the fact (finish the degree in 2028) / fact + general direction | "Напиши типа устроиться фуллстжк разрабом" |
| Academic group? | Type it / I'll fill it in myself later | I'll fill it in myself later |

## Complete response

Text messages of the agent in order (verbatim), with the tool work between them summarised in brackets.

[Read the course template; copied it to `tsis01-24B031903/`, `git init`, commit "Start from course template". Wrote `docs/01_requirements.md`, `docs/requirements.csv`. Checked the photo with Pillow: no EXIF, no GPS; saved 480 px and 800 px copies without metadata. Wrote `docs/02_content_privacy.md`. Commit "T1/T2: requirements baseline, backlog and privacy review".]

> Требования (T1) и раздел о приватности (T2) записаны и закоммичены, фото уменьшено и очищено от метаданных. Дальше займусь дизайном: сначала загружаю unslop, потом пишу UML-диаграммы и сам сайт.

[Loaded the unslop skill, read its tokens and visuals references, asked the design/plans/group questions above.]

> Направление выбрано: «Ночной терминал». Тёмная чернильная палитра, моноширинные номера разделов в левой колонке-«гуттере» вместо номеров строк (это подпись сайта), клавиши KK/RU/EN в виде keycap, а единственный тёплый акцент, янтарный, взят из закатного неба на вашем фото. Сначала делаю T3: диаграммы и вайрфреймы.

[Wrote `docs/diagrams/sitemap.mmd`, `sequence-language-switch.mmd`, `class-components.mmd`, `wireframe-desktop.svg`, `wireframe-mobile.svg`, `docs/03_design.md`. Commit "T3: sitemap, wireframes, UML diagrams and design decisions".]

> Дизайн-документ и диаграммы закоммичены. Теперь пишу сам сайт: контент на трёх языках, разметку, стили и скрипт.

[Wrote `src/js/content.js`, `src/index.html`, `src/css/style.css`, `src/js/app.js`, `src/favicon.svg`, `src/404.html`, `src/.htaccess`.]

> Первая версия сайта написана, запускаю локальный сервер, чтобы посмотреть её в браузере.

> Первая версия работает. Сохраняю её как «первый пригодный результат» (по гайду это обязательно) и коммичу.

[Copied `src/` to `docs/evidence/first-output/`. Commit "T4/T5: first working one-page site in kk/ru/en (HTML, CSS, JS)". Ran a script in the page: KK sets `html lang=kk` and a Kazakh title, RU saves `lang=ru` and sets `?lang=ru`, 8 sections present, 0 images without alt, 0 `http:` links.]

> Language switching works. Now checking the mobile 375 px layout and the menu.

> It was just the moment the entrance animation started. Screenshot again, plus the menu:

> Нашёл дефект: на 375 px текст кнопки «GitHub профилі» переносится на вторую строку внутри кнопки фиксированной высоты. Исправляю.

> Второй момент: меню остаётся открытым, если адрес с якорем меняется не по клику (например, кнопкой «назад»). Добавляю закрытие меню по `hashchange`.

> Нашёл повтор в тексте: стек Promptly указан и строкой `React · Node.js…`, и ещё раз в описании. Сокращаю описания на всех трёх языках.

[While shortening, the agent first wrote "Full-stack web app for working with prompts" in English, then removed "for working with prompts" itself because I never said what Promptly does.]

> Добавляю автоматическую проверку `tools/check.mjs` на Node без зависимостей. Она сверяет требования к разметке из гайда, полноту переводов и совпадение английского текста в HTML с `content.js`.

> Все 22 проверки прошли. Коммичу исправления и прогоняю в браузере оставшиеся критерии приёмки.

[Commit "Fix mobile button wrap, close menu on hash change, trim project copy; add static checks". Scripted tests for AC-01, 02, 03, 06, 09, 10, 11.]

> AC-03 частично не прошёл: после смены языка страница сдвигается на 48 px, потому что текст выше меняет длину. Исправляю: перед переключением запоминаю видимый раздел и после переключения возвращаю его на место.

> Fixed. Now AC-04 (reload without `?lang` uses the saved choice), AC-12 (keyboard) and AC-13 (no JavaScript).

> Тест был некорректным: мой клик в середину страницы сдвинул точку начала Tab-навигации. Повторяю с чистой загрузки страницы.

> AC-12 прошёл: первым фокусируется skip-ссылка, у всех элементов виден янтарный контур фокуса. Проверяю страницу 404 и снимаю итоговые скриншоты для доказательств.

[Copied screenshots into `docs/evidence/`. Commit "Keep the visible section in place when switching language (AC-03 defect); add local test screenshots".]

> Пишу записи AI-обменов, сохраняю исходный промпт и заполняю файлы для сдачи.

[Wrote `docs/tests.csv`, `docs/04_testing.md`, `README.md`, `AGENTS.md`, `LICENSES.md`, `ai/exchange-01.md`, this file, `docs/evidence/initial-prompt.md`, `submission.json`, `submission/02_Source.txt`, `submission/04_Demo.txt`, `docs/06_deployment.md` (template, not deployed), `docs/08_checkpoints.md` (all "not held yet"). Commit.]

Closing message of the agent (verbatim):

> Сайт и документация по T1–T6 готовы и закоммичены локально в `tsis01-24B031903`. Сайт проверен в браузере на десктопе и на 375 px, на всех трёх языках.
>
> **Что сделано**
> - Сайт в `src/`: одна страница с 8 разделами, переключатель KK/RU/EN, мобильное меню, страница 404 и `.htaccess` с HTTPS и заголовками безопасности. Дизайн «Ночной терминал» сделан по методу unslop.
> - Документы: требования (11 FR, 8 NFR, 9 US, 13 AC, бэклог на две итерации), приватность и риски, дизайн с 5 решениями и trade-offs, Mermaid-диаграммы (sitemap, sequence, class) и вайрфреймы.
> - Тесты: `tools/check.mjs` (22 проверки) и 17 тестов в `docs/tests.csv`, все PASS. По ходу нашёл и исправил 4 дефекта, они описаны в `docs/04_testing.md`.
> - README, AGENTS, LICENSES, submission.json, AI-обмены 01 и 02.
>
> **Проверьте, пожалуйста**
> - Казахские тексты в `src/js/content.js`, в том числе написание имени: «Алихан Мұрат» или «Алихан Мурат».
> - Предмет «Статистика»: описания вы не давали, я написал общее «вероятность и статистические методы анализа данных». Исправьте, если это не так.
>
> **Что можете сделать только вы**
> 1. Создать на GitHub пустой публичный репозиторий `tsis01-24B031903` без README. Скажите, когда он будет готов, и я запушу коммиты; входить в GitHub будете вы.
> 2. Зарегистрироваться на InfinityFree и залить содержимое `src/` в `htdocs`. Шаги расписаны в `docs/06_deployment.md`.
> 3. Провести ручной тест с другим человеком (шаблон в `docs/04_testing.md`) и пройти чекпоинты с преподавателем.
> 4. Включить двухфакторную аутентификацию на GitHub: в оценке рисков она указана как рекомендация.
>
> Следующий шаг по заданию — агентное ревью кода (T7) с решениями accepted, corrected и rejected. Ваши следующие промпты на ревью, рефакторинг и деплой станут обменами 03–06.

## Output used

- All of `src/` (site), `tools/check.mjs`, and the documents listed above.
- First usable output: `docs/evidence/first-output/` (commit dacfa86).

## Problems found

- D-01: hero button label wrapped on 375 px in Kazakh.
- D-02: page jumped 48 px when switching language mid-page.
- D-03: mobile menu stayed open after a hash change.
- D-04: the agent added an unverified description of Promptly ("for working with prompts") and duplicated the stack line; caught in its own content review.
- The agent's own keyboard test was invalid the first time (it clicked the page before pressing Tab), noticed it and re-ran the test from a fresh load.
- "Statistics" had no description from me; the agent wrote a generic one and asked me to check it.

## Changes made

- Fixes for D-01…D-04 (commits f3c92b9, b99c9f5).
- Plans section rewritten from "only the fact" to include my goal of working as a full-stack developer, as I asked.

## Verification sources

- Browser pane screenshots in `docs/evidence/` and scripted results in `docs/tests.csv`.
- `node tools/check.mjs` output in `docs/04_testing.md`.
- Pillow (`Image.getexif()`, GPS IFD) for photo metadata.
- Submission Guide p. 3 for the checker markers; unslop `references/tokens.md` for spacing, colour and motion values.
- My own check on 2026-12-03: I read every Kazakh and Russian string on the deployed site and confirmed them, including the spelling of my name (T-41).
