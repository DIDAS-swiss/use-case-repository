# 2026-12-21: Demand from the issues, observed scope of the registry checks, schema attributes

## Changed

- **Demand per credential.** `scripts/demand_sync.py` counts, for each
  credential, the open use-case issues that list it as reused or new, and
  rewrites the gap board and the column *Needed by* in `credentials/README.md`.
  A credential a use case excludes is not counted. The federation-sync workflow
  runs it. The hand-kept board had drifted: vehicle leasing (#123) still counted
  the vehicle registration and the liability insurance confirmation it
  excludes, and the claims entry (#83) still counted credentials it no longer
  presents. The *Demand* sections of the affected entries follow the issues.
- **swiyu registry checks.** Each environment carries the date it was last read
  (`observed`). The registries page and the credential pages state what is
  checked (signature, assertion key in the current DID log, validity period) and
  what is not (DID history, root trust anchor, status lists). For the trust
  statements carried in issuer metadata, a statement that does not verify and
  one that is not found in the registries read are reported apart, with the
  environments read.
- **Mirrored schemas.** The README of each mirror lists the issuer
  configurations that name the files and, for each JSON Schema, its attributes
  with path, type and whether they are required. It states that the SHA-256 shows
  an unchanged file, not a signature of the publisher.
- **Swiss e-ID.** The supply status separates the start of the trust
  infrastructure (expected in the first half of 2027) from the postponed
  introduction of the e-ID (no new date).

## Why

The DIDAS Ecosystem Reviewer's report for week 51 (2026-12-14 to 2026-12-20)
raised these points, together with the
[comment on #123](https://github.com/DIDAS-swiss/use-case-repository/issues/123#issuecomment-7729075235).
