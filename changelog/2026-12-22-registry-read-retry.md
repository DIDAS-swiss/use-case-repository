# 2026-12-22: Production registry read again; retries and kept checks

## Corrected

- In all four sync runs on 2026-12-21 the production Trust Registry could not be read
  on GitHub (`Name or service not known`); the runs on 2026-12-17 and 2026-12-19 read
  it. Cause: since did:tdw 0.3 DIDs are resolved (2026-12-21, commit 7452dc1), the sync
  also reads the log of the DID in a production identity trust statement dated
  2026-09-09 with the entity name "default". That DID names the host
  `identifier-data-service-d.bit.admin.ch`, which public DNS does not know. The failed
  name lookup was treated like a dropped connection, so the whole production read was
  dropped and the earlier rows were kept.
- A DID whose host name does not exist is now treated like a DID whose log returns an
  HTTP error: it does not resolve and does not count as active. A dropped connection
  still stops the read of that environment.

## Changed

- `scripts/swiyu_sync.py` retries each registry request five times (pauses of 2 to
  32 s) and, if an environment still fails, reads the whole environment once more
  after 180 s.
- When an environment cannot be read, its statement ids are unknown. A statement
  carried in issuer metadata would then be reported as not found. For those rows the
  earlier result is kept; a failed signature, key or validity check is never replaced.
- The sync workflow records whether the runner resolves the four swiyu registry hosts,
  and warns for each one it does not.
- Tests in `tests/test_swiyu_registry.py`: `ReadFailureTest`, and two tests on DID logs
  whose host does not exist or whose connection drops.

## Open

- Whether the statement with the entity name "default" belongs in the production
  registry is for its operator to say; this repository only reports it.
