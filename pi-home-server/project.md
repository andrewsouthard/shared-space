---
name: Pi Home Server
slug: pi-home-server
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [homelab, raspberry-pi, jellyfin, home-assistant, hermes]
---
# Pi Home Server

## What it is
Andrew's Raspberry Pi homelab: media, automation, and the Hermes/WebUI stack that
backs his day-to-day. The hub itself is served from here.

## Where things live
- Jellyfin: :8096, media on /mnt/media
- Hermes WebUI: ~/repos/hermes-webui, :8787 (ufw LAN-only service hermes-webui)
- Home Assistant: docker on the Pi
- Tailscale: node rex.tail2c7adb.ts.net / 100.70.141.76
- Backups: daily hermes-config commit (5am); weekly sessions DB + ~/records → R2
- DR plan doc: `~/repos/al-collab/hermes-agent-backup-plan.md`

## Open threads
- [ ] Keep services patched + healthy (hermes-webui, Jellyfin, HA)

## Log
- 2026-11-28 — Filed into shared space as an active project.