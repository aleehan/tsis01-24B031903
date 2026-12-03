---
id: 5
date: 2026-12-02
tool: Claude Code (Claude desktop app, Code tab) with the built-in browser pane
model: Claude Opus 5.5 (claude-opus-5-5)
stage: testing
---
## Prompt summary

Same request as exchange 06 ("do these two in order": record the debugging exchange, then run the agentic review). This file records the testing half: how the main agent verified each review finding, applied fixes, caught a regression its own fix introduced, and proved the new automated checks work. The review itself (prompt to the reviewer and its full report) is in `exchange-06.md`.

## Exact prompt

```
Давай тогда эти 2 сделай пока по порядку
```

## Complete response

Agent messages in order (verbatim), tool work in brackets.

> Начинаю с первого пункта: оформляю обмен 04 (debugging).

[Wrote `ai/exchange-04.md`, commit e667e88.]

> Обмен 04 закоммичен. Теперь запускаю отдельного агента-ревьюера. По заданию нужен «context engineering», поэтому даю ему требования, карту репозитория, ограничения и список файлов, а не размытый запрос. Код он только читает и ничего не меняет.

> Агент-ревьюер запущен и работает в фоне. Пока он проверяет код, я ничего не меняю в `src/`, чтобы ревью шло по зафиксированной версии: последний коммит `e667e88`. Как только он пришлёт находки, проверю каждую сам, приму решения (принять, исправить или отклонить), внесу исправления и заполню `docs/05_ai_review.md` и обмены 05–06.

[Review report received: F-01…F-12, see exchange-06.]

> Отчёт ревьюера получен: 12 находок. Прежде чем что-то менять, проверяю каждую сам по коду и расчётами. Сначала контраст и точки перелома меню.

[Node contrast script: ink/coral 4.46, ink/#e8683f 5.31, coral-ink/paper 5.26, coral-ink/card 5.84, text-3/paper 5.19; grep confirmed 860 vs 761 breakpoints, nav before the menu button in the DOM, `interest-cohort`, runtime `og:` updates, `var keys`, unguarded `.top`.]

> Все 12 утверждений ревьюера подтвердились, ни одно не выдумано: контраст 4,46:1, расхождение точек перелома 860 и 761, порядок кнопки меню после навигации в DOM, устаревший `interest-cohort`, мёртвый код для `og:` в JS.
>
> Мои решения:
> - **Принимаю:** F-01, F-02, F-03, F-04, F-05, F-06, F-09, F-12.
> - **Принимаю с исправлением:**
>   - F-08: беру все пункты, кроме (d). Проверку на непустой `alt` оставляю строгой, потому что гайд требует alt-текст у каждой картинки.
>   - F-10: мёртвый JS убираю сейчас, а абсолютный `og:image` добавлю после деплоя, когда будет известен адрес.
>   - F-11: метку меню делаю постоянной, но alt у аватарки оставляю, а ссылке даю явное имя.
> - **Отклоняю:** F-07 (HSTS). На бесплатном InfinityFree SSL-сертификат нужно продлевать. Если с HSTS на год сертификат хоть раз истечёт, браузеры посетителей вообще не пустят их на сайт. Редирект 301 и `upgrade-insecure-requests` для этого сайта достаточно.
>
> Начинаю исправления.

[Rewrote `src/js/app.js`.]

> Теперь HTML, тексты, CSS и `.htaccess` одним скриптом:

> Проверки проходят. Одно уточнение от себя: в русском меню я написал «Приватность», а заголовок раздела называется «Конфиденциальность». Задание требует единой терминологии в переводах, поэтому ставлю в меню то же слово. Потом проверю, помещается ли оно в шапку. Теперь переделываю `tools/check.mjs` по F-08.

> Скрипт не нашёл место вставки (строку с `\n` в шаблонной строке). Записываю его в файл и запускаю оттуда, чтобы не возиться с экранированием.

> Все 28 проверок проходят. Но проверка, которая всегда проходит, ничего не доказывает. Поэтому на копии в черновой папке ломаю сайт нарочно и смотрю, ловят ли новые проверки поломки:

[Scratch copy with 5 injected faults → S-11, S-15, S-19, S-21, S-22, S-24 FAIL.]

> Все пять подброшенных поломок пойманы. Теперь привожу документацию к одной точке перелома (F-04) и проверяю исправления в браузере.

> Порт 8080 занят, судя по всему, вашим сервером, поэтому мой запустился на 8081. Проверяю, помещается ли меню с длинным словом «Конфиденциальность» на разных ширинах:

> Новый адрес `localhost:8081` браузерная панель не открыла, ему нужно отдельное разрешение. Ваш сервер на 8080 раздаёт те же файлы прямо с диска, и к нему у меня уже есть доступ, поэтому проверяю через него. Свой сервер останавливаю.

[At 880 px in Russian: scrollWidth 1026, nav overlapping the name.]

> Регрессию поймал до коммита. После добавления седьмого пункта «Конфиденциальность» русское меню на ширине 880 px не помещается: страница шире экрана (1026 px при 880) и налезает на имя. Чтобы все семь пунктов на русском уместились в строку, нужно около 1100 px. Поднимаю точку перехода на меню-кнопку до 1120 px в CSS, JS и документации.

> Чтобы точки перелома снова не разошлись, добавляю автопроверку: число в CSS и в JS должно совпадать.

> Теперь проверяю в браузере ширины 880, 1130 и 1300 на русском:

> На всех трёх ширинах всё помещается: на 880 включается меню-кнопка, на 1130 и 1300 семь пунктов стоят в строку, ничего не налезает. Проверяю F-01, то есть телефон без JavaScript:

> Без JavaScript мёртвой кнопки больше нет, все 7 ссылок видны во второй строке шапки. Проверяю F-03 и F-11 с клавиатуры на телефонной ширине:

> Клавиатура работает: Enter на кнопке переводит фокус на первую ссылку «Білім», Esc закрывает меню и возвращает фокус на кнопку, метка постоянная («Мәзір»). На скриншоте меню выглядит полупрозрачным. Похоже, кадр снят посреди анимации появления, но проверяю, что меню действительно непрозрачное:

> Меню полностью непрозрачное. Полупрозрачность на скриншоте была кадром посреди анимации появления: в скрытой панели анимации идут медленно. Возвращаю обычную ширину и коммичу исправления по ревью.

[Commit 3e7bd05.]

> Исправления закоммичены (`3e7bd05`). Заполняю `docs/05_ai_review.md`: таблица в формате гайда, у каждой находки решение, причина и доказательство.

> Теперь тесты T-26–T-30, дефект D-08 и новый вывод автопроверок в `04_testing.md`.

> Записываю обмены 06 (review: промпт ревьюеру и его полный отчёт) и 05 (testing: проверка находок и исправлений).

Closing message (verbatim):

> Оба пункта готовы и закоммичены.
>
> **Обмен 04 (debugging):** история с пропавшими иконками и вопросы про страницу 404 записаны в `ai/exchange-04.md`.
>
> **Агентное ревью (T7):** отдельный агент нашёл 12 проблем, и все подтвердились при моей проверке. Итог в `docs/05_ai_review.md`: 7 предложений принято, 4 принято с исправлением, 1 отклонено. Задание требует минимум 3, 1 и 1.
>
> Что изменилось на сайте:
> - Без JavaScript на телефоне теперь видны ссылки разделов. Раньше там была кнопка меню, которая ничего не делала.
> - Коралловая кнопка стала чуть светлее: контраст текста на ней был 4,46:1, ниже нормы 4,5:1.
> - Меню удобно открывать с клавиатуры: фокус сразу попадает на ссылки, Esc закрывает меню.
> - В меню добавлен пункт «Конфиденциальность». Из-за него русская шапка на ширине 880 px вылезала за экран. Я поймал это при проверке и поднял переход на меню-кнопку до 1120 px.
> - После передеплоя браузеры не возьмут старые CSS и JS из кеша (метка `?v=` в ссылках). CSP стал строже.
> - Автопроверок теперь 28. Я убедился, что они ловят поломки, нарочно сломав копию сайта.
>
> HSTS отклонил: если бесплатный SSL-сертификат InfinityFree когда-нибудь истечёт, сайт станет полностью недоступен для тех, кто уже на нём был.
>
> Обмены 05 (testing) и 06 (review) тоже записаны, так что все шесть этапов AI-обменов теперь покрыты.
>
> После деплоя нужно будет вписать полный адрес сайта в `og:image`, чтобы в Telegram показывалось фото в превью ссылки. Этот пункт есть в чек-листе `docs/06_deployment.md`.
>
> Дальше нужны ваши шаги: репозиторий на GitHub и аккаунт на InfinityFree.

## Output used

- Code: commit 3e7bd05 (`src/js/app.js`, `src/index.html`, `src/js/content.js`, `src/css/style.css`, `src/.htaccess`, `tools/check.mjs`).
- Tests T-26…T-30 and defect D-08 in `docs/tests.csv` and `docs/04_testing.md`; decisions in `docs/05_ai_review.md`.

## Problems found

- D-08: the agent's own application of review finding F-05 broke the Russian header between 861 and ~1100 px; found by measuring before committing.
- Two tooling hiccups (a Python heredoc that would not match a marker; a new localhost port the browser pane was not allowed to open), worked around and stated openly.
- Counting error in the closing message: it says "28" checks. That was the number of result lines before S-25 was added in the same exchange; the final script has 25 checks (S-01…S-25) that print 29 result lines, because S-04 and S-08 run once per language. Corrected in later documents.
- A screenshot made the open menu look semi-transparent; checked with computed styles that this was a frame in the middle of the fade-in, not a bug.

## Changes made

- Breakpoint 1120 px with check S-25 to keep CSS and JS equal.
- Russian menu term made consistent with the section title.

## Verification sources

- `node tools/check.mjs`: all PASS on the repo (25 checks, 29 result lines after S-25 was added); deliberate faults on a scratch copy all reported.
- Browser pane measurements at 375, 880, 1130 and 1300 px; real Tab / Enter / Esc key presses; sandboxed no-JS iframe.
- Node WCAG contrast calculation.
