# 2026-12-22: Registry read retried; earlier checks kept when a registry is unreachable

## Changed

- In all four sync runs on 2026-12-21 the production Trust Registry could not be read
  on GitHub (`Name or service not known`); the runs on 2026-12-17 and 2026-12-19 read
  it. The sandbox registry was read each time.
- `scripts/swiyu_sync.py` retries each request five times (pauses of 2 to 32 s) and,
  if an environment still fails, reads the whole environment once more after 180 s.
- When an environment cannot be read, its statement ids are unknown. A statement
  carried in issuer metadata would then be reported as not found. For those rows the
  earlier result is kept; a failed signature, key or validity check is never replaced.
- The sync workflow records whether the runner resolves the four swiyu registry hosts,
  and warns for each one it does not.
- Tests: `ReadFailureTest` in `tests/test_swiyu_registry.py`.

## Open

- Why the production host did not resolve on the runner is not known. The host
  resolves through public DNS (checked 2026-12-21).
