---
name: Hermes Companion (bud)
slug: bud
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [esp32, voice, iot, firmware, gateway]
---
# Hermes Companion (bud)

## What it is
A self-hosted, wrist-worn voice companion using the Waveshare ESP32-S3-Touch-AMOLED-1.8 V2.
Firmware (ESP32-S3) + gateway, talking over WebSocket on local Wi-Fi with JSON control + binary
PCM audio frames.

## Where things live
- Repo: `~/repos/bud/` (firmware/, gateway/, docs/, scripts/, assets/)
- Companion to the Xiaozhi ESP32 assistant stack (skill: xiaozhi-esp32-assistant)

## Decisions
- WS over local Wi-Fi; ESP32 captures/plays PCM + renders UI on the AMOLED.

## Open threads
- [ ] ESP32 firmware + gateway bring-up

## Log
- 2026-11-28 — Filed into shared space as an active project.