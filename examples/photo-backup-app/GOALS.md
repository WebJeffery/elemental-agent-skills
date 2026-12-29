# Project Goals — Photo Backup App (example)

## Project goals

### 1. A backed-up photo can always be restored

- **Metric:** Restore success rate in weekly automated restore drills
- **Baseline:** 99.2% (measured 2026-01-10, 1,000 sampled photos)
- **Target:** ≥ 99.9% by v1 launch
- **Guardrail:** Median restore time for a single photo ≤ 5s on home Wi-Fi
- **Method:** `make restore-drill` against the staging bucket; results in
  `docs/metrics/restore-drills.md`

### 2. Backup feels invisible

- **Metric:** % of new photos with two verified copies within 24h of capture
- **Baseline:** 71% (2026-01-10, beta cohort)
- **Target:** ≥ 90% by v1 launch
- **Guardrail:** Battery drain attributable to the app ≤ 2%/day median
- **Method:** Analytics query `backup_latency_24h`, beta cohort

## Subsystem goals

### Sync engine → serves project goal #2

- **Metric:** Upload throughput on a 10 Mbps uplink, 5 MB median photo
- **Baseline:** 38 photos/hour (2026-01-10)
- **Target:** ≥ 60 photos/hour
- **Guardrail:** Zero silent failures — every failed upload surfaces in the
  activity log within 1 minute
- **Method:** `make bench-sync` on the fixture library

### On-device search → serves project goal #2

- **Metric:** Search latency p95 over a 20k-photo library
- **Baseline:** 1.4s (2026-01-10, Pixel 8)
- **Target:** ≤ 500ms
- **Guardrail:** Index size ≤ 15% of library size
- **Method:** `make bench-search`

## Met goals

- (none yet)
