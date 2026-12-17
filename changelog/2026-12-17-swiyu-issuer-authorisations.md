# 2026-12-17: Authorised issuers and verified signatures from the swiyu registries

Implements issue #189.

## Added

- `scripts/swiyu_sync.py` reads the protected issuance authorisations of both
  environments. `_data/swiyu-issuers.csv` holds, per credential whose
  `vct_values` appear there, the authorised organisations (grouped by the name
  and UID of their identity trust statements, "unnamed" without one), the number
  of authorised DIDs, the type's name per language and the earliest `nbf`. DIDs
  stay out of the repository.
- Signature check: a statement counts only when its signature verifies with the
  key its `kid` names (ES256 or Ed25519, Swiss Profile Anchor), the key is in the
  `assertionMethod` of the signing DID's current log entry in the base registry,
  the DID is not deactivated and `nbf` and `exp` hold. Statements that fail are
  counted in `unverified_statements` and left out of every other figure. This
  applies to every statement kind the sync reads.
- Optional `credential_issuer` (`url`, `source`) on credential entries. Where it
  is set, the sync reads the Credential Issuer Metadata from the well-known URI
  (Swiss Profile Issuance, section 12.2), uses signed metadata only when its
  signature verifies, follows `vct_metadata_uri` to the Type Metadata for
  `schema_uri` and the OCA bundle URI (Swiss Profile VC, sections 5 and 7), and
  compares the trust statements the metadata carries with the Trust Registry.
  Result in `_data/swiyu-issuer-metadata.csv`. No entry sets the field yet.
- The *Credential need / supply signal* form asks a supplier for the credential
  issuer URL, optional.
- Credential pages show the authorised organisations next to *Likely issuer*;
  the swiyu registries page has a section *Authorised issuers* and two new
  totals.
- `scripts/check_data.py` checks `credential_issuer` and notes where
  `likely_issuer` names none of the organisations the production registry
  authorises.

## Changed

- The sync and the data check need the Python package `cryptography`; the
  *Check* and *Sync federated sources* workflows install it.
- `_data/swiyu-*.csv` refreshed on 17 December 2026 with the verified
  statements. Production authorises one organisation for the e-ID; the sandbox
  authorises two for the Beta-ID. All statements of both environments verified.

## Not checked

The integrity proofs of the did:webvh logs, the status lists the statements
refer to, and whether the signing DID is a root trust anchor of Swiss Profile
Trust.
