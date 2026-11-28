---
name: Longhorn Tree Service
slug: longhorn-tree-service
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [website, wayback, cloudflare-pages, recovery]
---
# Longhorn Tree Service

## What it is
A self-contained, offline-capable one-page site rebuilt for a friend whose tree-service company
lost its source files. Recovered from a Wayback capture: original brand art, testimonials, phone,
hours, service area, and live social links. Single `index.html` + local assets; no CDN/build step.

## Where things live
- Production: https://longhorn.andrewsouthard.com/ (Cloudflare Pages, custom domain)
- Backup: https://longhorn-epf.pages.dev/
- Repo (al-collab copy): `~/repos/al-collab/longhorn/`; standalone: `~/repos/longhorn-tree-service/`

## Decisions
- Use the ACTUAL recovered asset CDNs (original Duda art still live) rather than placeholders.
- Brand color #e27222 recovered from original Duda CSS.

## Known limitation
- The 5 service subpages were never archived by Wayback (CDX 0 captures) and aren't live either — consolidated into a one-pager.

## Log
- 2026-11-28 — Filed into shared space as an active project.