# B-roll Vault

A free b-roll library for video editors and content creators. It has **607 clips, sounds and images** picked from the [Internet Archive](https://archive.org), and every licence has been checked. **390 of them need no credit at all.**

The picks are grouped by the beat they fill in an edit: hooks, "the old way", launches, punchlines, transitions and textures.

## What's inside

- **22 shelves.**
  - Video: old offices and typing, retro tech, vintage commercials, people, cities, speed, crashes and lava, space and NASA, newsreels, skies, nature, overlays, film leaders and light leaks, glitch and static, stock-shot reels, classic cartoons, bulk CC0 packs.
  - Audio: sound effects, music, mission audio.
  - Images: photos, art and old scans.
- **Licence tag on every pick.**
  - Green: no credit needed (public domain or CC0).
  - Yellow: CC BY, so a credit line is needed. The copy button writes it for you.
  - Red: check the item page before using it.
- **Shot list.** Star a pick to save it in your browser. From the list you can copy every credit line at once or download it as a CSV.
- **Search the Archive.** A search box opens any word inside the Archive's free-to-reuse collections (Prelinger, Stock Footage, Universal Newsreels, NASA, Musopen, Flickr Commons and others).
- **20 other free libraries** (Pexels, Pixabay, Mixkit, Coverr, Unsplash, NASA, Smithsonian, The Met, Freesound, Incompetech and more), each linked to its own licence page.

## Use it

Open `index.html` in a browser. It is a single self-contained page, and the thumbnails are in `data/`.

## How it was built

The scripts in `source/` use the Internet Archive's public search and metadata APIs. No API key is needed.

1. `curate.py`, `pull.py` and `select.py` gather the candidate items and filter them by licence.
2. `final.py` sorts the picks onto the shelves.
3. `enrich.py` reads each item's metadata (licence, files and sizes) and downloads its thumbnail.
4. `build.py` writes `items.json`.

## Licence notes

- Licence fields were read from each item in December 2026.
- 111 items have no licence field, so they are labelled by their collection's rule (Prelinger, NASA, Musopen, Flickr Commons). Check the item page before using one in paid work.
- Never use the NASA logo, or imply that NASA or any real person endorses a product.
- Classic cartoon characters can still be trademarks.
- BBC Sound Effects is licensed for personal, educational and research use only.
- War, weapons and tragedy footage was left out on purpose.

Inspired by [this post](https://x.com/kalashnikovapv/status/2127774972592755056) on the Internet Archive as a goldmine for b-roll. Made with Runable.
