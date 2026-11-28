---
name: Thoreau Journals
slug: thoreau-journals
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [thoreau, database, rss, walden]
---
# Thoreau Journals

## What it is
An authoritative, date-accurate database of Henry David Thoreau's journal entries (1837–1861)
keyed by the date printed on each source page, plus a daily RSS feed of today's entry.

## Where things live
- Image-derived DB plan: `~/repos/al-collab/thoreau-journals-images/` (PLAN.md, CHECK.md)
- Preferred source: Walden Woods Project PDFs (walden.org) — clean text layer + `[JAN. 3` date headers
- RSS generator: `~/repos/thoreau-rss/generate_rss.py` (pulls today's entry from SQLite → `feed.xml`)
- Standalone repo (prior scrape source): `andrewsouthard/thoreau-journals`

## Decisions
- Use Walden Woods PDFs as authoritative source (sidesteps messy Gutenberg/Archive djvu.txt)
- Fallback: Internet Archive `_jp2.zip` page scans + OCR/vision if higher-fidelity needed

## Open threads
- [ ] Complete authoritative DB from Walden Woods PDFs
- [ ] Keep daily RSS feed running

## Log
- 2026-11-28 — Filed into shared space as an active project.