# Numbering Our Days

*"Teach us to number our days, that we may gain a heart of wisdom."* (Psalm 90:12)

Numbering Our Days is a free contemplative practice app adapting Judaic wisdom for healing, growth and resilience, for anyone facing aging, illness, trauma or loss. It is offered by **Meyer ben Leah**, and it lives at:

**https://numberingourdays.github.io/**

It is a living work, tended as long as its author is able, and made to remain freely available beyond that. This file is for whoever tends it next.

## What is here

| Path | What it is |
| --- | --- |
| `index.html` | The whole app: every page, practice, prayer and song text, in one file. |
| `media/` | Songs (`.mp3`), song videos (`.mp4`) and images (`.jpg`). |
| `fonts/` | The app's two typefaces, kept with the app so it never depends on an outside service. |
| `icons/`, `manifest.webmanifest`, `sw.js` | What lets people install the app on a phone or computer and open it without a connection. |
| `tools/add-pwa.py` | Re-adds the install lines to `index.html` after it is replaced. |

There is no server, database, build step or account. Nothing is collected from the people who use it: their city, remembered names and tzedakah stay only on their own device (in the browser's local storage).

## How to make a change

1. Edit `index.html` (or add a file to `media/`).
2. If you replaced `index.html` with a fresh copy, run `python3 tools/add-pwa.py` once.
3. Commit and push to the `main` branch. GitHub Pages publishes the change within a few minutes.

Practices and prayers are written as data inside `index.html`: search for a practice's title to find it. Songs are wired in a few places; search for an existing song's short name (for example `withme`) to see every place a song is listed.

## Keeping it alive

- **Hosting** is free through GitHub Pages. Keep at least two owners on the `numberingourdays` GitHub organization so the app never depends on one person.
- **A second home:** anyone may save a copy to the Internet Archive (https://web.archive.org/save/https://numberingourdays.github.io/) or host it elsewhere, as the license allows.
- **The voice of the practices:** directions never speak as "I"; they invite ("→ Light the candles…"). Blessings use "Fountain of Being" or "All Beingness". Hebrew appears in Hebrew letters, with transliteration in italics and English beneath.

## License

The app, its texts, songs, images and videos are © Meyer ben Leah, shared under the **Creative Commons Attribution-NonCommercial 4.0 International** license (CC BY-NC 4.0). They may be freely shared, copied and hosted again by anyone, with credit to Meyer ben Leah. It is a gift, and it may not be sold. See `LICENSE`.

The fonts, Atkinson Hyperlegible and Frank Ruhl Libre, are under the SIL Open Font License; their licenses are in `fonts/`.
