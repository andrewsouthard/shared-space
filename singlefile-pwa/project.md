---
name: SingleFile PWA
slug: singlefile-pwa
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [pwa, singlefile, archiving, service-worker]
---
# SingleFile PWA

## What it is
A pure client-side PWA that saves web pages as single-file HTML archives using SingleFile core,
running entirely in the browser — **no backend server needed**. Fetch via CORS proxy → sanitize
into a same-origin `srcdoc` iframe → inject core → save. Service Worker only caches the PWA shell.

## Where things live
- Repo: `~/repos/al-collab/singlefile-pwa/`
- Deployed: GitHub Pages at https://andrewsouthard.github.io/al-collab/ (auto-deploys from `singlefile-pwa/` on push to main)
- Build: `node build-bundle.js` (esbuild → `core-bundle.js`)

## Decisions
- No server-side proxy — just static files; `srcdoc` iframe is always same-origin so postMessage/DOM access works.
- Site's own scripts/handlers stripped before injecting into the iframe (security).

## Known limits
- Relies on a third-party CORS proxy (public proxies may only work from localhost; deploy your own Worker proxy for a live copy).
- JS-rendered content won't be captured (scripts stripped); large pages give large base64 output.

## Log
- 2026-11-28 — Filed into shared space as an active project.