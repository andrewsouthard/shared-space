---
name: PicoMQ Streams on Cloudflare
slug: picomq-streams
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [cloudflare, workers, r2, streams, picomq]
---
# PicoMQ Streams on Cloudflare

## What it is
A PicoMQ-style durable streams implementation on Cloudflare **Workers + R2 only** — no D1, no
Durable Objects. A stream is a URL, method = operation, position lives in headers, consumer
owns its cursor. Tuned for a single producer per stream and client-owned consumer offsets for
effectively unlimited queue depth.

## Where things live
- Repo: `~/repos/al-collab/picomq-cloudflare/`
- Worker + R2 binding: `wrangler.toml` (STREAM_BUCKET)
- 47 unit tests pass; earlier E2E smoke passed against real `wrangler dev` R2

## Decisions
- R2 is the only durable substrate; CAS on `tail.json` via `onlyIf.etagMatches` is the linearization point.
- Consumers own offsets (no server cursor state) — `x-next-offset` / `x-stream-end` headers.
- If concurrent producers are ever needed → graduate to a per-stream Durable Object coordinator (separate scaffold).

## Open threads
- [ ] Re-run `npm run smoke` against `wrangler dev` to re-verify post-auth/validation changes
- [ ] Design A: WASM-port `s3stream` into a DO; compaction; schema/connectors

## Log
- 2026-11-28 — Filed into shared space as an active project.