---
name: Transcribe-Text Worker
slug: transcribe-text
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [cloudflare, email, transcription, voxtral, resend]
---
# Transcribe-Text Worker

## What it is
Cloudflare Email Worker: email a voice memo to **transcribe@andrewsouthard.com** → Mistral
Voxtral transcribes → Mistral Small summarizes → transcript + summary emailed back via Resend.

## Where things live
- Repo: `~/repos/transcribe-text/` (wrangler.toml, deploy.sh)
- Migrated from Val Town (`@amsouthard/Transcribe-Text`, shut down 2027-01-10)
- Inbound: CF Email Routing `email()` handler; MIME via `postal-mime`

## Decisions
- Move off Val Town → Cloudflare (Worker + Email Routing), keeping the same transcribe→summarize→reply flow.

## Log
- 2026-11-28 — Filed into shared space as an active project.