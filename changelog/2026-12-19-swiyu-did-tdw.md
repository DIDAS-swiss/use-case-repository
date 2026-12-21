# 2026-12-19: swiyu sync resolves did:tdw DIDs

## Changed

- `scripts/swiyu_sync.py`: DIDs of the method did:tdw (version 0.3) resolve in
  the base registry like did:webvh. Their logs hold one array per line
  (versionId, versionTime, parameters, `value` or `patch`, proof); a `patch`
  entry applies the JSON Patch operations add, replace and remove to the
  previous state. A DID whose state cannot be rebuilt has no usable key.
- Tests for the log URL, signatures by a did:tdw key, patch entries and
  deactivation.

## Why

Some DIDs in the base registry still use did:tdw 0.3, among them the DID that
signs the Credential Issuer Metadata of the road traffic offices' issuer. The
sync recognised only did:webvh, so these DIDs counted as inactive, statements
signed with their keys counted as unverified, and the signed issuer metadata
was not used. A live check on 19 December 2026 verified that metadata with the
change. The Swiss Profile Anchor names did:webvh 1.0; did:tdw 0.3 is supported
for reading only.
