---
name: URL Archiver
slug: url-archiver
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [cloudflare, queues, rpi, yt-dlp, archivebox, archiving]
---
# URL Archiver

## What it is
Always-on service on the media Pi: takes a URL from a Cloudflare queue, classifies it,
downloads with the right tool (`yt-dlp` / `gallery-dl` / ArchiveBox / `curl`), stores it
under `/srv/url-archiver/archive/` with a `manifest.json`, and publishes the result back to
a second queue — so Andrew can "save a link" from phone/browser and never lose it. The Pi
opens **no inbound port** (egress-only pull-consumer pattern).

## Where things live
- Repo: `~/repos/al-collab/url-archiver/` (deployed from there to `/srv/url-archiver/repo` on the Pi)
- Queues: `url-archiver-ingest` (A, HTTP pull) + `url-archiver-results` (B)
- Worker: `POST /api/save` → ingest; results consumer → D1; `GET /api/results`
- Install: `deploy/install.sh` (idempotent, systemd `url-archiver.service`)

## Decisions
- No inbound HTTP on the Pi; pull-consumer over Cloudflare Queues (egress-only). [user directive]
- Don't rebuild downloaders — glue existing tools; HTML/JS-heavy → ArchiveBox. [user directive]
- ArchiveBox runs from Docker (ARM Chromium; pip build has no linux-arm64 Chrome).
- IG public posts free; logged-in saves manual-only (dedicated secondary account).

## Open threads
- [ ] Phase 2: producer Worker + bookmarklet/PWA phone save front-end
- [ ] Notifications (email/push) on results (not built yet)

## Log
- 2026-11-28 — Filed into shared space as an active project.