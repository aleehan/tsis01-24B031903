# Content, privacy and ethics

All facts below come from the author's own answers (see `ai/exchange-02.md`). Nothing was added by the AI assistant without the author's confirmation.

## Content inventory (kk, ru, en)

Every string lives in `src/js/content.js` under the keys `kk`, `ru`, `en`; English is also baked into `src/index.html` as a no-JS fallback.

| Section (`data-section`) | Content | kk | ru | en | Source / owner |
| --- | --- | --- | --- | --- | --- |
| header / nav | Section links, language buttons, menu button, skip link | ✓ | ✓ | ✓ | Author |
| page metadata | `<title>`, meta description, `og:` title/description | ✓ | ✓ | ✓ | Author |
| `intro` | Name, role (3rd-year IS student at KBTU), short introduction, photo | ✓ | ✓ | ✓ | Author; photo owned by the author |
| `education` | KBTU, Information Systems (bachelor, 2024–2028), School No. 156, Almaty | ✓ | ✓ | ✓ | Author |
| `subjects` | 6 subjects with one-line descriptions | ✓ | ✓ | ✓ | Author (course names as given by KBTU / Cisco NetAcad) |
| `activities` | Work at Samsung Electronics (since Sep 2025), hackathon 3rd place (SDU), Cisco NetAcad in progress, hobbies (CS2, gym, skiing), spoken languages | ✓ | ✓ | ✓ | Author |
| `projects` | Promptly (with GitHub link), Gamekeeper (no link) | ✓ | ✓ | ✓ | Author; code owned by the author |
| `plans` | Finish the bachelor's degree in 2028; detailed plans intentionally not published | ✓ | ✓ | ✓ | Author |
| `contact` | GitHub, LinkedIn, Telegram links | ✓ | ✓ | ✓ | Author's own public profiles |
| `privacy` | What is published and what is not, no cookies/analytics | ✓ | ✓ | ✓ | Author |
| footer | Copyright line, "built with AI assistance" note, last update | ✓ | ✓ | ✓ | Author |

External items:

| Item | Source | Owner | License / permission |
| --- | --- | --- | --- |
| Portrait photo `src/img/alikhan-*.jpg` | Author's phone | Alikhan Murat | Author's own work, published by the author |
| Pixel sprites and menu icon | `tools/sprites.py` -> inlined in `src/index.html`, written for this site | Alikhan Murat | Original pixel art; GitHub, LinkedIn and Telegram appear only as text labels, no brand logos |
| Pixel avatar `src/img/avatar-32.png` | Reduced copy of the portrait (32×32 px) | Alikhan Murat | Author's own work, no metadata |
| Fonts | Tiny5 (self-hosted subset, SIL OFL 1.1) + system font stack | The Tiny5 Project Authors; OS vendors | OFL text shipped in `src/fonts/OFL.txt` |
| Organisation names (KBTU, Samsung Electronics, SDU, Cisco NetAcad) | Plain text only, no logos | Respective organisations | Factual mention, no logos or trademarks reproduced |

## Public / private / omitted

| Personal detail | Class | Reason |
| --- | --- | --- |
| Full name (Alikhan Murat) | Public | Needed to identify the author |
| Photo (portrait in Almaty) | Public | Author's choice; metadata stripped (original had no EXIF/GPS, re-encoded copies verified empty) |
| University, major, year of study, years 2024–2028 | Public | Required content |
| Previous school (School No. 156, Almaty) | Public | Required content; school number + city only |
| Completed subjects | Public | Required content; **grades omitted** |
| Employer and role (Samsung Electronics, Operational Specialist, since Sep 2025) | Public | Author's choice; no internal details, no colleagues' names |
| Hackathon result (3rd place, SDU) | Public | Team members are not named |
| Hobbies, spoken languages | Public | Low risk |
| GitHub, LinkedIn, Telegram handles | Public | Already public profiles chosen as the contact method |
| Detailed career plans | Private | Author does not want to disclose them; site says so honestly |
| Student ID | Omitted from the page | Private identifier; it appears only in the repository name and subdomain because the course requires it |
| Group, phone number, home address, e-mail, date of birth | Omitted | Not needed; risk of spam and stalking |
| Grades, transcripts, certificates as documents | Omitted | Forbidden by the brief |
| Information about other people | Omitted | No permission was collected, so no teammates, colleagues or friends are named or shown |

Bystanders: the photo shows a few people far in the background. They are a few pixels tall in the web-sized copy and cannot be identified, so the photo was kept. If this is judged otherwise, the image will be cropped to the author only.

## Permissions

- The only person shown and described is the author, who gave the content and approved its publication.
- No information or photographs about other people are published, so no third-party permission was needed.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | What could go wrong | Measures taken |
| --- | --- | --- |
| Oversharing | Location metadata in the photo; workplace + city + school make the author easy to find; contact details used for spam | Photo re-encoded without metadata (checked with Pillow: EXIF and GPS empty); no phone/address/e-mail; plans kept private; Telegram is a username, not a number |
| Copyright | Reusing someone's template, icons, fonts or logos | Layout and CSS written for this project; icons are original inline SVG; no logos; system fonts only; full list in `LICENSES.md` |
| False claims | AI "improves" the bio with skills or awards the author does not have | Every sentence traced to the author's answers; the Cisco course is labelled "in progress", the hackathon as a team result; no percentages, ratings or invented metrics |
| Bias in generated text | AI adds clichés ("passionate", "results-driven"), gendered or culture-specific assumptions, or a Kazakh text translated from Russian that sounds unnatural | Plain factual wording; author (native Kazakh speaker) reviews kk and ru; no comparisons with other people |
| Account security | Hosting/GitHub account takeover → site defacement; leaking credentials in the public repo | 2FA recommended on GitHub (author to enable); unique password for InfinityFree stored only in a password manager; no credentials in the repo or commit history; `.htaccess` blocks access to dot-files |

## Contact method

Links only: GitHub (`github.com/aleehan`), LinkedIn and Telegram (`t.me/aleehan1`). No form (no stored personal data, nothing to spam or attack), no e-mail address or phone number on the page.
