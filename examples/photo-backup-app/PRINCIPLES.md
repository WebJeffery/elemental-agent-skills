# Design Principles — Photo Backup App (example)

A worked example. This is a fictional consumer app that backs up phone photos
to the user's own storage. Principles in priority order.

## P1 — Never lose a photo

**Rule:** When storage cost or upload speed conflicts with durability, we
choose durability. A photo is not "backed up" until two verified copies exist.
**Because:** The entire product is trust. One lost baby photo ends the
relationship; a slow upload merely annoys.
**Example:** We rejected deleting the local original after a single-copy
upload, even though it would have halved storage costs.

## P2 — The user's storage, the user's keys

**Rule:** When a feature needs server-side access to photo contents, we find
a client-side way or drop the feature.
**Because:** Our differentiation is that we *can't* see your photos. Any
exception dissolves the pitch.
**Example:** Server-side face grouping was rejected; grouping runs on-device
and syncs only encrypted metadata.

## P3 — Boring technology for the core, novelty at the edges

**Rule:** Sync, storage, and crypto use proven, dull components. Experimentation
is welcome in UI and on-device ML.
**Because:** Failures in the core are catastrophic and silent; failures at the
edges are visible and fixable.
**Example:** We use SQLite + plain HTTPS resumable uploads, not a novel sync
protocol, despite it being more fun to build.

## P4 — Offline is the normal case

**Rule:** Every feature must work with no network and reconcile later. Online
is an optimization, never a requirement.
**Because:** Photos are taken in tunnels, planes, and grandparents' houses.
**Example:** The gallery, search, and albums are fully functional in airplane
mode; sync is a background concern.

## Changelog

- 2026-01-15 — Initial set.
