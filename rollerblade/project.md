---
name: Rollerblade Backups
slug: rollerblade
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [backup, restic, r2, mac]
---
# Rollerblade Backups

## What it is
Automated backup of Andrew's Mac home directory to Cloudflare R2 via restic,
plus a DMS Worker health endpoint. Mac ~ is backed up nightly at 03:00.

## Where things live
- Repo: github.com/andrewsouthard/rollerblade
- Scheduling: launchd 03:00 on the Mac
- Destination: Cloudflare R2
- Status: DMS Worker /status endpoint

## Decisions
- restic → R2 for encrypted, deduped offsite backups.

## Log
- 2026-11-28 — Filed into shared space as an active project.