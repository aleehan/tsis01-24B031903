# My evaluation of the AI work

Tool: Claude Code in the Claude desktop app (Code tab), model Claude Opus 5.5 (`claude-opus-5-5`), used from 2 to 3 December 2026. In exchange 06 the main agent started a separate review agent (same model). For the design work the agent used the `unslop` skill (Damir Sokolovsky, CC BY 4.0). All six exchanges are real conversations from this project; the exact prompts and the agent's responses are quoted in the following pages.

## Overview

| # | Stage | What I asked | What I used | My evaluation |
| --- | --- | --- | --- | --- |
| 01 | Planning | Do the whole TSIS from the two PDFs, but ask me about stack and details first | Stack decision (HTML/CSS/JS, one page, links only, no login) and the list of facts to collect | Good start: it asked before coding and told me which parts only I can do (manual test, checkpoints, hosting account). It first said translations would be JSON files and later changed this to `content.js`, with a reason (DD-03) |
| 02 | Implementation | My real data (studies, subjects, work, projects, contacts, photo) | T1–T3 documents, the first working site, tests T-01…T-17 | The biggest and most useful exchange. It wrote requirements before code and found and fixed three defects itself. It also added an unverified detail about Promptly once and removed it on its own; I had to check every fact |
| 03 | Refactoring | Redesign in a pixel style like a reference app; check the download for viruses | Pixel design, Tiny5 font, original sprites, pixel avatar | It refused to copy the reference one to one and explained why. The font check was careful (file type, licence, every Kazakh letter). It promised a bottom tab bar but did not build it, and said so at the end |
| 04 | Debugging | Icons missing when I open `index.html`, localhost not opening, how to reach 404 | Fix D-07 (inline sprites), run command, explanation of 404 under WebStorm | It found the real cause (browsers block external `<use>` on `file://`), but only after I found the bug; its own tests had used only a local server |
| 05 | Testing | Record exchange 04, then run the agentic review (testing half) | Verification of all 12 findings, tests T-26…T-30, defect D-08 | It checked every finding before acting and caught a regression caused by one of the review suggestions. It reported a wrong number of checks in its final message; corrected in later documents |
| 06 | Review | Same request (review half): the prompt the main agent gave the reviewer and the reviewer's report | 12 findings: 7 accepted, 4 corrected, 1 rejected (`docs/05_ai_review.md`) | The reviewer found real problems my tests missed (no-JS menu, contrast 4.46:1, focus order). It was wrong or incomplete on layout width, on HSTS for free hosting and on `alt=""` versus the course rule |

## Context engineering

I did not give one vague prompt. The agent worked inside the repository with the requirements, the design document, `AGENTS.md` (scope, commands, conventions, acceptance criteria) and the course PDFs in context. For the review it wrote a prompt with a repository map, the constraints, the review areas and an exact output format (exchange 06).

## What I learned

- AI is fast at structure, code and documents, but it does not know my facts. Every sentence about me had to come from my own answers, and I had to read the Kazakh and Russian texts myself.
- Its tests only cover what it thinks of. Opening the file by double-click (D-07) and a friend's iPhone (T-40) checked things the agent did not.
- Review suggestions are not automatically right. Each one had to be checked against the code, the course rules and the hosting.
