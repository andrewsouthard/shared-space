---
name: tristore
slug: tristore
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [rust, database, triplestore, s3, datalog]
---
# tristore

## What it is
A triple store with Datalog-style queries whose only durable state is an object-storage bucket
(S3 / R2 / GCS / MinIO). Any number of Lambdas can read/write at once; the only other moving
part is one scheduled compaction job. Snapshot isolation with first-committer-wins,
Datalog `find`/`where` queries, Rust engine + Lambda binary + Node.js bindings.

## Where things live
- Repo: `~/repos/al-collab/tristore/`
- Engine: `src/` (Rust); Node bindings `bindings/node/`; example todo app; `docs/design.html`
- Build: `cargo lambda build --release --arm64 --features lambda --bin lambda`

## Decisions
- Facts are `(entity, attribute, value)` triples; attributes declared before use.
- One database per tenant/user/workspace; per-DB log commits independently.
- Format number in log/checkpoints (currently 2); format 1 refused with a clear error.

## Open threads
- [ ] Not yet run against real AWS S3 / R2 / GCS (tested on moto / local S3 only)

## Known limits
- ~15–30 commits/sec/db on S3 Standard; cold-start grows with log size; no negation/or/serializable isolation.

## Log
- 2026-11-28 — Filed into shared space as an active project.