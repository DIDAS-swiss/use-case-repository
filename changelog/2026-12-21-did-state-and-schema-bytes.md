# 2026-12-21: Active DIDs need a current state; schemas are mirrored byte for byte

## Changed

- `scripts/swiyu_sync.py`: a DID counts as active only when its log resolves,
  its current state can be rebuilt and it is not deactivated. Before, a did:tdw
  log ending in an unsupported patch counted as active although no key could
  be read from it.
- `scripts/issuer_schema_sync.py`: schemas are stored byte for byte as
  published instead of re-formatted, so that a stored file keeps the
  publisher's checksum. Each `federation/issuers/<credential>/README.md` lists
  the SHA-256 of each file.

## Why

The DIDAS Ecosystem Reviewer's report for week 51 found both: the resolver
from [#194](https://github.com/DIDAS-swiss/use-case-repository/pull/194)
counted a reachable log with a state it could not rebuild as active, and the
mirror from [#195](https://github.com/DIDAS-swiss/use-case-repository/pull/195)
stored files whose checksums differed from the originals.
