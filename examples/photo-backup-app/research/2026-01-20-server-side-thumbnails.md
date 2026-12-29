# Research: Generate thumbnails server-side to speed up gallery loading

- **Date:** 2026-01-20
- **Verdict:** reject
- **Ask from:** Growth team — gallery feels slow on new devices

## Claim

Generating thumbnails on the server will cut new-device gallery first-paint
from ~8s to under 2s, without breaking restore or battery guardrails.

## Principles check

Violates Principle 2 ("The user's storage, the user's keys"): server-side
thumbnailing requires the server to decrypt photo contents. That is a clear
violation, so no experiment is needed to reject the ask as stated.

## Goals check

- Target metric: gallery first-paint on a fresh install (not currently a
  tracked goal — itself a finding; proposed as a subsystem goal under
  G2).
- Guardrails at risk: none directly; the blocker is principle-level (P2).
- Cited: P2, P3, G2.

## Cheapest falsifying check

Desk check against PRINCIPLES.md (minutes). Additionally, measured where the
8s actually goes on a Pixel 8 fresh install: 5.1s is metadata sync, 2.2s is
thumbnail decode, 0.7s is layout. Even perfect server thumbnails only address
the 2.2s slice.

## Evidence

- Principle 2 explicitly rejects server access to photo contents; the
  face-grouping precedent (see PRINCIPLES.md) decided the same tradeoff.
- Fresh-install profile: metadata sync dominates first-paint, not thumbnails.

## Verdict and next step

**Reject** server-side thumbnails. **Adapt** the underlying ask: prioritize
metadata sync (progressive album-by-album sync, most-recent-first) and cache
thumbnails in the encrypted metadata blob so a new device downloads them with
the metadata it already fetches. Follow-up research note to measure the
metadata-sync improvement against a new gallery first-paint goal.
