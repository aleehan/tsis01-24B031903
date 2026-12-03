# Reflection (400-600 words)

Alikhan Murat, 3 December 2026

## From first prompt to launch

My first prompt to Claude Code was short: I attached the two assignment PDFs, asked it to build the whole TSIS and told it to check the stack and details with me first. Before any code it asked four questions, and I chose plain HTML, CSS and JavaScript, one page, contact through links only and no login. These choices fit InfinityFree, where the files in `src/` are uploaded as they are. The requirements, user stories and privacy review were written and committed before the first line of the website, which made the later tests much easier to plan.

The site changed more than I expected. The first version was a dark "night terminal" design. After seeing it working, I showed the agent a pixel-style app I liked, and we rebuilt the look as a second iteration while keeping the same content, translations and checker markers. The hardest part there was the font: the pixel font closest to my reference had no Kazakh letters, so the agent tested four fonts and we chose Tiny5, which has every letter from ә to һ. Then I opened `index.html` by double-click and all the icons were missing. That bug never appeared in the agent's tests, because they always used a local server. We moved the sprites into the page, and I recorded it as defect D-07. Finally, a separate review agent found twelve issues. I accepted seven, corrected four and rejected one, and I deployed the site to https://24b031903.freedev.app/ on 3 December.

## What I verified

Every fact on the page comes from my own answers. I read the Kazakh and Russian versions myself and confirmed the spelling of my name. A friend tested the live site on an iPhone 13 and found nothing confusing. The repository has 25 automated checks and 41 recorded tests, including checks on the deployed site: HTTPS, all three languages, the mobile menu, the 404 page and the security policy. I also learned that AI output has to be checked like any other code. The agent once described my Promptly project with a detail I never gave it, it had to ask me about the Statistics description, and one review suggestion would have broken the Russian header on medium screens. Each of these was caught because there was a requirement or a test to compare against.

## Remaining limitations

InfinityFree shows a JavaScript browser check before the first visit. Real browsers pass it, but Telegram's preview bot does not, so my link has no preview card. Without JavaScript the page is shown only in English. My manual test used one person and free exploration, not timed tasks. I also did not hold supervision checkpoints with the teacher. The teacher said they were optional, but showing the requirements earlier would still have helped.

## Next improvement

The next step is to generate a separate static page for each language, for example `/kk/`, `/ru/` and `/en/`, so that the content does not depend on JavaScript and search engines and link previews can read every language. I would also try a host without a browser check, run a usability test with a few concrete tasks and more than one person, and show my plan to the teacher at the start instead of at the end.
