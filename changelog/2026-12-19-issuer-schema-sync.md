# 2026-12-19: Issuer schemas are mirrored and compared with the claims

## Added

- `scripts/issuer_schema_sync.py`: mirrors the schemas that issuers or
  standards bodies publish themselves into `federation/issuers/<credential>/`:
  the JSON Schemas and SD-JWT VC Type Metadata named in `schema_refs` or found
  in the issuer's Credential Issuer Metadata, and XML Schemas. JSON is stored
  key-sorted so that a change upstream shows as a readable diff. Web pages and
  documents named in `schema_refs` are not mirrored. First mirror: the road
  traffic offices' `elfa` and `mdl` schemas and Type Metadata, and the eSchKG
  2.2.01 XML Schema.
- `scripts/check_data.py`: compares each entry's claims with the attribute
  names of its I14Y structure and its mirrored JSON Schemas. A claim no
  published schema defines is a warning; a schema attribute the «Claims» table
  leaves out is a note. Registered SD-JWT VC claims (`vct`, `iss`, `sub`, `iat`,
  `nbf`, `exp`, `cnf`, `status`) are exempt.
- `.github/workflows/federation-sync.yml`: runs the mirror after the swiyu
  sync, weekly and on every change to entries or scripts. Changes arrive in the
  existing federation-sync pull request, with the comparison as a comment.

## Why

The claims tables are now taken from published schemas. When an issuer changes
its schema, the repository should show it as a reviewable diff and point to
the claims that no longer match, instead of drifting unnoticed.
