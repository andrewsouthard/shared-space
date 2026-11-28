---
name: Omarchy MacBook Air
slug: omarchy-air
status: ongoing
created: 2026-11-28
updated: 2026-11-28
tags: [omarchy, macbook, linux, daily-driver]
---
# Omarchy MacBook Air

## What it is
Setting up Andrew's 2012 Intel MacBook Air as a daily driver running Omarchy —
DHH's Arch / Hyprland distribution.

## Where things live
- Hardware: 2012 Intel MacBook Air
- Skill: bootable-linux-usb

## Decisions
- Flash to /dev/rdiskX, NOT diskX (raw device — critical to avoid).
- Bootfix: `nls_utf8.ko.zst` module needed for boot (see al-collab/omarchy-bootfix).

## Open threads
- [ ] Finish Omarchy install + daily-driver config

## Log
- 2026-11-28 — Filed into shared space as an ongoing project.