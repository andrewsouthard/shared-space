---
name: ATProto Bookmarks
slug: atproto-bookmarks
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [bluesky, atproto, workers, durable-objects, cloudflare]
---
# ATProto Bookmarks

## What it is
A serverless bookmark app where users log in with their ATProto identity and read/write
bookmarks in the `community.lexicon.bookmarks.bookmark` collection. Runs on Cloudflare
Workers + Durable Objects (per-user DO) + KV; keeps bookmarks fresh via a per-user 4×/day
DO alarm + Open Graph enrichment.

## Where things live
- Implementation plan (al-collab): `~/repos/al-collab/atproto-bookmarks/` + `atproto-bookmarks-worker.md`
- App repo: `~/repos/atproto-bookmarks-app`
- Reference impl: Kipclip (https://kipclip.com, github.com/tijs/kipclip-appview)
- Stack: TypeScript, `@tijs/atproto-oauth`, DO alarms, KV — no CAR parsing

## Decisions
- Scope locked: `atproto repo:community.lexicon.bookmarks.bookmark` (least privilege, CRUD on only the bookmarks collection).
- Backfill via `listRecords`; incremental sync = `getLatestCommit` rev change + rkey-set diff (correct against a shared collection).
- JetStream deliberately excluded (forward-only, can't backfill).
- App key/JWKS never in git — Worker secrets/KV only.

## Open threads
- [ ] Decide which PDSes users join (self-hosted only vs any)
- [ ] Confirm prod origin before generating OAuth client metadata/JWKS

## Log
- 2026-11-28 — Filed into shared space as an active project.