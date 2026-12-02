---
id: 4
date: 2026-12-02
tool: Claude Code (Claude desktop app, Code tab) with the built-in browser pane
model: Claude Opus 5.5 (claude-opus-5-5)
stage: debugging
---
## Prompt summary

After the pixel redesign I tried to open the site myself. `localhost` did not open, and when I double-clicked `src/index.html` all pixel icons were missing. I asked how to open the site correctly. Two follow-up questions in the same thread were about the 404 page (how to reach it, and how to reach it from WebStorm's built-in server).

## Exact prompt

```
Чет у меня не открывается через локахост. Я открыл index.html, но там иконок нет. Как корректно открыть щас сайт?
```

Follow-ups:

```
Как попасть на 404?
```

```
Я открыл через вебшторм в хроме, щас там такой адрес:
http://localhost:63342/TSIS/tsis01-24B031903/src/index.html?_ijt=ms7qob6qr1n96rfjcsb84is9v4&_ij_reload=RELOAD_ON_CHANGE&lang=kk

А как тут попасть на 404
```

## Complete response

Agent messages in order (verbatim), tool work in brackets.

[Checked `git status` (no local edits) and `curl http://127.0.0.1:8080/` → no answer, server not running.]

> Нашёл две причины:
> 1. **localhost** не открывается, потому что сервер запускал я сам внутри приложения, и он уже остановлен. Ниже дам команду, чтобы вы запускали его у себя.
> 2. **Иконки пропадают при открытии `index.html` двойным кликом.** Это настоящий дефект: спрайты подключены из отдельного файла (`<use href="img/sprites.svg#...">`), а браузеры блокируют такие ссылки для страниц, открытых с диска (`file://`). Исправляю: встраиваю спрайты прямо в `index.html`. Так они будут работать и с диска, и на хостинге, и минус один запрос.

[Changed `tools/sprites.py` to write the `<symbol>`s between `<!-- sprites:start -->` / `<!-- sprites:end -->` at the top of `<body>`; rewrote 18 `<use href="img/sprites.svg#…">` to `<use href="#…">`; hid the sheet with `.sprite-sheet`; deleted `src/img/sprites.svg`; changed check S-19 and added S-20 (no external `<use>`). `node tools/check.mjs` → all passed.]

> Проверки проходят. Теперь проверяю открытие с диска, ровно как это делаете вы:

[Opened `file:///…/src/index.html` in the browser pane: 18 of 18 `<use>` rendered, but the pane served it as a static `data:` snapshot without scripts.]

> Встроенный просмотрщик открывает локальные файлы как статичную копию без скриптов, поэтому полностью воспроизвести двойной клик здесь нельзя. Но главное он показал: все 18 спрайтов теперь отрисовываются без отдельного файла. Проверяю ещё через локальный сервер:

[Started the local server, opened `/?lang=kk`: 18 of 18 sprites rendered, Tiny5 400/700 loaded, `.sprite-sheet` height 0.]

> Спрайты работают, шрифт загружается. Останавливаю свой сервер, чтобы он не занимал порт 8080, когда вы запустите свой. Записываю дефект в документы и коммичу.

[Recorded D-07 and T-25, updated design/README/AGENTS/LICENSES; commit d30fed5 "Inline pixel sprites so icons show when index.html is opened from disk (D-07)".]

Closing message (verbatim):

> Обе проблемы разобрал, иконки исправлены.
>
> **Почему не открывался localhost.** Сервер на `localhost:8080` запускал я сам внутри приложения, и к тому моменту он уже был остановлен. Запустите его у себя, это одна команда в PowerShell:
>
> ```powershell
> python -m http.server 8080 --bind 127.0.0.1 --directory "C:\Users\lesh\Desktop\Study\KBTU\software\TSIS\tsis01-24B031903\src"
> ```
>
> Пока окно с командой открыто, сайт доступен по адресу **http://127.0.0.1:8080/**. Остановить сервер можно клавишами `Ctrl+C`.
>
> **Почему при открытии `index.html` не было иконок.** Это был настоящий дефект. Иконки лежали в отдельном файле `sprites.svg`, а браузеры запрещают странице, открытой с диска, подтягивать картинки из другого SVG-файла. Через сервер всё работало, поэтому мои тесты этого не поймали.
>
> **Как исправил.** Иконки теперь встроены прямо в `index.html`, а генератор `tools/sprites.py` сам вписывает их в страницу. Отдельный файл удалил. Добавил автопроверку S-20, чтобы такая ссылка не вернулась. Через сервер все 18 иконок и пиксельный шрифт отображаются, все автопроверки проходят. В отчёте это записано как дефект D-07, обнаруженный вами, это хороший пример ручного тестирования.
>
> Настоящий двойной клик в вашем браузере после исправления я проверить не смог: встроенный просмотрщик открывает файлы с диска как статичную копию. Откройте `index.html` ещё раз. Иконки (ноутбук, кубок, гантель и другие) должны появиться, языки тоже переключаются.

Answer to "Как попасть на 404?" (verbatim):

> Зависит от того, где открыт сайт.
>
> **На хостинге (InfinityFree)** откройте любой несуществующий адрес, например `https://ваш-поддомен/abc`. Файл `.htaccess` (строка `ErrorDocument 404 /404.html`) покажет нашу страницу 404 с текстом на трёх языках. Так и проверим её после деплоя.
>
> **Локально через сервер Python** несуществующий адрес покажет стандартную страницу ошибки Python, а не нашу: этот сервер не читает `.htaccess`. Поэтому нашу страницу открываем напрямую: **http://127.0.0.1:8080/404.html**.
>
> **Двойным кликом по `404.html`** страница откроется, но без стилей. В ней пути начинаются со слеша (`/css/style.css`), а при открытии с диска это корень диска `C:\`. Я сделал это специально: на хостинге 404 показывается на любом адресе, например `/a/b/c`, и пути со слешем работают с любого уровня вложенности. Так что для проверки используйте сервер.

Answer to the WebStorm question (verbatim):

> WebStorm раздаёт файлы со своего сервера, и корень сайта у него не `src/`, а весь проект: `localhost:63342/TSIS/tsis01-24B031903/src/`. Поэтому:
>
> - **Несуществующий адрес** покажет страницу ошибки самого WebStorm, а не нашу. Наш `.htaccess` он не читает.
> - **Прямой адрес** откроет нашу страницу, но без стилей:
>   `http://localhost:63342/TSIS/tsis01-24B031903/src/404.html`
>   В `404.html` пути абсолютные (`/css/style.css`), и WebStorm ищет их в своём корне `localhost:63342/css/…`, где их нет. Ссылки «на главную» там тоже ведут в корень WebStorm.
>
> Основную страницу `index.html` в WebStorm смотреть нормально: там все пути относительные, и всё работает.
>
> Чтобы увидеть 404 со стилями, запустите сервер, у которого корень — `src/`:
>
> ```powershell
> python -m http.server 8080 --bind 127.0.0.1 --directory "C:\Users\lesh\Desktop\Study\KBTU\software\TSIS\tsis01-24B031903\src"
> ```
>
> После этого откройте **http://127.0.0.1:8080/404.html**. Так же сайт будет устроен на InfinityFree, где `src/` станет корнем `htdocs`. Там 404 будет появляться сама на любом несуществующем адресе.
>
> Пути в 404 я делать относительными не стал, и это осознанно. На хостинге эта страница показывается на любом адресе, например `/a/b/c`, и относительный `css/style.css` там бы сломался. Абсолютные пути правильны для боевого сервера, а неудобны только в WebStorm.

## Output used

- Fix for D-07: inlined sprites (`src/index.html`, `tools/sprites.py`, `src/css/style.css`), new check S-20 in `tools/check.mjs`, commit d30fed5.
- The PowerShell command to run the site locally (also in `README.md`).
- Explanation of the 404 behaviour for the testing document.

## Problems found

- Root cause of the missing icons: `<use href="img/sprites.svg#id">` is blocked by browsers for pages opened from `file://`. The agent's own tests had only used `http://localhost`, so they could not see it. I found it by opening the file the way a normal person would.
- `localhost:8080` failing was not a bug in the site: the agent's preview server had stopped.
- `404.html` looks broken under WebStorm's server and on `file://` because of absolute paths. This is a known limitation chosen on purpose (it must work on any URL on the real host), not fixed.

## Changes made

- D-07 fixed and recorded (`docs/04_testing.md`, `docs/tests.csv` T-25, design decision DD-06 updated).
- `README.md`: how to run, how to stop the server, and that double-click now works.

## Verification sources

- My own check after the fix: icons visible when opening `index.html` from disk and through WebStorm (`localhost:63342`), and the 404 page styled at `http://127.0.0.1:8080/404.html` ("Все работает").
- Browser pane: 18 of 18 `<use>` elements rendered over HTTP; fonts loaded.
- `node tools/check.mjs`: S-19 and S-20 pass.
