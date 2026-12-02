---
id: 1
date: 2026-12-02
tool: Claude Code (Claude desktop app, Code tab)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: planning
---
## Prompt summary

Gave the agent both assignment PDFs (TSIS #01 slides and the Submission Guide) and asked it to do the whole TSIS, but to ask me first about the stack, language and other details, and to use the `unslop` skill for the design.

## Exact prompt

```
@"C:\Users\lesh\Desktop\Study\KBTU\software\TSIS\Lesson 14 - Software Engineering - TSIS 01.pdf" @"C:\Users\lesh\Desktop\Study\KBTU\software\TSIS\TSIS #01 Submission Guide.pdf"
Нужно сделать данный TSIS. Ты будешь все писать, но уточняй у меня насчет стэка, языка, и других подробностях. Все нужно будет сделать по требованиям. Так же, когда будешь делать дизайн, используй скилл unslop
```

## Complete response

The agent read both PDFs (54 slides + 4 pages), then asked four multiple-choice questions in a dialog. Questions and my answers:

| Question (agent) | Options offered | My answer |
| --- | --- | --- |
| Which stack? (InfinityFree = static files + PHP, no Node) | HTML + CSS + JS (recommended) / PHP + HTML/CSS / Vite or Astro build | HTML + CSS + JS |
| How to structure the pages? | One page (recommended) / several pages | One page |
| How can people contact you without extra personal data? | Links only (recommended) / links + e-mail / feedback form on PHP | Links only |
| Login / private area? | No (recommended) / yes with real protection | No login |

Then the agent wrote (verbatim):

> Задание и гайд по сдаче я прочитал. Стек выбран: чистые HTML + CSS + JS, одностраничный сайт, переводы kk/ru/en в JSON, контакты только ссылками, без логина. Такой сайт без сборки заливается в `htdocs` на InfinityFree как есть.
>
> По правилам задания вся информация на сайте должна быть правдивой, поэтому выдумывать ничего не буду. Пришлите, пожалуйста, ответы (можно на русском, на три языка переведу сам, а вы потом проверите казахский):
>
> **Для репозитория и submission.json**
> 1. Student ID (из него получится имя репо `tsis01-<ID>` и, скорее всего, поддомен)
> 2. Полное имя, как оно будет на сайте, и группа
> 3. Есть ли уже аккаунт GitHub (ник) и InfinityFree?
>
> **Контент сайта**
> 4. Специальность в KBTU, курс и год поступления
> 5. Школа, которую вы окончили (название и город; если не хотите указывать точно, подойдёт «школа в г. X»)
> 6. Пройденные предметы: 5–8 штук с одной фразой о каждом, чему научились. Оценки не указываем.
> 7. Хобби и интересы
> 8. Достижения: олимпиады, сертификаты, хакатоны и т.п. Если их нет, так и напишите, раздел будет честным.
> 9. Внеучебная деятельность: клубы, волонтёрство, спорт
> 10. Проекты: 2–4 штуки, по каждому одна-две фразы и ссылка (если её безопасно публиковать)
> 11. Планы на учёбу и карьеру
> 12. Ссылки для контактов: GitHub, Telegram, LinkedIn и т.д.
> 13. Фото: ставим своё (тогда пришлите файл) или обходимся без фото?
>
> **Дизайн**
> 14. Есть ли пожелания по настроению или цветам, или мне выбрать направление самому? Когда дойду до дизайна, всё равно прогоню его через unslop.
>
> Несколько моментов, которые я сделать за вас не могу, их придётся выполнить самим:
> - **Ручное тестирование с другим человеком.** Оно должно быть настоящим, нужен кто-то, кто откроет сайт и даст отзыв.
> - **Чекпоинты с преподавателем.** В `08_checkpoints.md` записываем только те, что реально прошли.
> - **Регистрация на InfinityFree и загрузка файлов.** Пароли я вводить не буду, а загрузку через File Manager покажу по шагам.
>
> Этот разговор в Claude Code можно использовать как реальные AI-обмены для `ai/exchange-NN.md`, это как раз этап planning. Дедлайн 6 декабря в 23:59, осталось 4 дня. Как только пришлёте данные, начну с требований (T1) и сразу после них сделаю код.

Follow-up in the same exchange. My question: "kk — Это какой язык?" Agent's answer (verbatim):

> `kk` означает **казахский язык**. Это его код по стандарту ISO 639-1, по той же системе `ru` значит русский, а `en` английский.
>
> Этот код нужен в двух местах:
> - в атрибуте `<html lang="kk">`, когда на сайте включён казахский; по гайду автопроверка смотрит именно на это значение;
> - в `submission.json`, в поле `"languages": ["kk", "ru", "en"]`.
>
> Иногда для казахского пишут `kz`, но это код страны (Казахстан), а не языка. Для языка правильно `kk`, и гайд требует именно его.

## Output used

- Stack, page structure, contact method and "no login" decision → design decisions DD-01, DD-02, DD-04 in `docs/03_design.md`.
- The checklist of facts to collect became the content inventory in `docs/02_content_privacy.md`.
- The list of things only I can do (manual test, checkpoints, hosting account) → open items in `docs/04_testing.md` and `docs/08_checkpoints.md`.

## Problems found

- The first summary said translations would be "in JSON"; during design this changed to one `content.js` data file (DD-03), because a separate `fetch()` of JSON can fail on its own and does not work from `file://`.
- The agent did not ask about the academic group early enough; it was asked later and I chose to fill it in myself.

## Changes made

- Language storage format changed from JSON files to `content.js` (documented as DD-03 with the trade-off).

## Verification sources

- Assignment slides p. 12–13 (InfinityFree, CSS frameworks allowed), p. 24 (HTML/CSS/JS or PHP), p. 11 (authentication optional).
- Submission Guide p. 3 (required `data-testid`, `html lang` values `kk`, `ru`, `en`).
- ISO 639-1 language code list: `kk` = Kazakh.
