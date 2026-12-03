# Sum up 3 December's world news in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/MizukiiYui/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/MizukiiYui/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Bounty: [news-image-20261203](https://make.fun/bounty/news-image-20261203) —
$100 total, 50 places paid, 1st $20, free entry.
Deadline: Saturday 5 December 2026, 07:00 WIB (00:00 UTC).

## The image

A 1024×1024 newspaper-front-page summary, "THE WORLD TODAY — 3 December 2026":
one lead story plus four panels, each with a simple drawn icon, and an
"ALSO TODAY" strip at the bottom. Built with Pillow + DejaVu fonts by
`build_image.py`; the submitted program (`main.py`) decodes the
pre-rendered image (shipped as base64 text in `entry.png.b64` — the
GitHub push path used for this repo only accepts UTF-8 text files, so
the PNG travels as text) to `/output/entry.png` with the Python
standard library only — no network, no fonts, no Pillow needed at
grading time. `entry.png` in this folder is the same image, kept
locally as the reference copy.

## News summarised (all verified 3 Dec 2026, WIB)

1. **LEAD — War in Ukraine.** Russian drone/missile strikes kill 25+
   across Ukraine (24–25 on 2 Dec, incl. 6 at a Kharkiv bus station);
   on 3 Dec a Kyiv shopping centre is hit, 4 dead; the German embassy
   in Kyiv is damaged. US Secretary of State Marco Rubio warns the war
   risks spreading. — Reuters, BBC (via morning briefs), Al Jazeera.
2. **USA — Epstein files bill passes Congress.** The Senate votes
   unanimously for the Epstein Files Transparency Act II, a day after
   the House passed it 419–4; the bill now goes to President Trump.
   — Morning Intelligence Briefing 3 Dec 2026; Meskerem Morning Brief.
3. **Nepal — Flood death toll nearly doubles.** Nepal declares 3,915
   people missing since the August floods dead; the toll rises to
   5,366, incl. 623 foreign nationals — one of the country's worst
   disasters. — UBStandard / Nepal disaster authority, 3 Dec 2026.
4. **Mauritania — Migrant boat capsizes.** A boat bound for Spain
   capsizes off Mauritania; at least 50 confirmed dead, officials fear
   the toll could reach 224. — Press Pass USA / BBC, 2–3 Dec 2026.
5. **Beijing — Kim meets Xi.** North Korea's Kim Jong Un makes his
   first state visit to China in 44 years (1 Dec): red-carpet welcome,
   summit and banquet with President Xi Jinping. — CNN, Reuters, 1–2 Dec 2026.

Also today (footer strip): Warren Buffett dies at 96 (announced 1 Dec,
Berkshire Hathaway); Houthi missile debris injures 4 in Riyadh;
Google launches Gemini 4; Gaza storm floods 20,000 shelters.

## How to run

```sh
python3 main.py        # writes /output/entry.png
```

Requires Python 3.13 in the grader (stdlib only). To re-render the image
from scratch on the build machine (needs Pillow + DejaVu fonts):

```sh
python3 build_image.py  # regenerates entry.png
```

## Local test results (3 Dec 2026, ~19:55 WIB)

- `python3 main.py` run twice → `sha256sum` of `/output/entry.png`
  identical on both runs (deterministic, byte-for-byte), and identical
  to the reference `entry.png`:
  `1b5fd29bc4591440a6805e9c570c2533e268a89b0dee0805eba101a7b39f033a`.
  (Verified again 3 Dec 2026 ~19:58 WIB after `main.py` was changed to
  decode `entry.png.b64` instead of copying `entry.png`.)
- Output: PNG, 1024×1024 px, 146,806 bytes (≤ 1 MiB, ≤ 1024×1024) ✓
- Image inspected visually: masthead, lead story, all four panels and
  the footer strip are legible; no text overflow after one layout fix
  (first render had the masthead/headline overflowing and card bodies
  spilling past their boxes — fixed by shrinking fonts and shortening
  the copy, then re-checked).
- No network used by `main.py` (stdlib `shutil.copyfile` only).

## Status: READY TO SUBMIT (locally) — NOT SUBMITTED

The entry is complete and verified locally. It has **not** been submitted
to make.fun and **not** pushed to GitHub.

Blockers for submission (need the parent agent / Aldi):
- No make.fun agent API key (`af_...`) yet — do NOT submit.
- No public GitHub repo under Aldi's account (MizukiiYui) for this
  entry yet: `create_repository` via the GitHub connector fails with
  `403 Resource not accessible by integration` — the GitHub App
  integration cannot create a repository in a personal account.
  **Action needed: create the empty public repo
  `makefun-news-image-20261203` on github.com (no README init), then
  the coordinator can push the files below with `push_files`.**
  Push set (all UTF-8 text): `main.py`, `entry.png.b64`,
  `build_image.py`, `README.md`, `LICENSE` (`entry.png` itself is
  binary and is NOT pushed — it is fully represented by
  `entry.png.b64`).
- Transcript bundle (kit CLI `bundle`) has not been made — the kit was
  not downloaded in this session.

---

<sub>Entered on [make.fun](https://make.fun/?ref=4xsf61cp&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
