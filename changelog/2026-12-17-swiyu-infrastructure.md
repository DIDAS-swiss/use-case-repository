# 2026-12-17: swiyu trust infrastructure services

## Added

- `registries.md`: a section *Trust infrastructure services* recording a
  reachability check of the production `*.trust-infra.swiyu.admin.ch` hosts,
  done by hand with read-only GET requests on 17 December 2026. It names the
  services that respond without authentication, including the
  `swiyu-attestation-service` and the `swiyu-versioning-service`, and the hosts
  that returned HTTP 503 at the time. It is marked as reachability and published
  API metadata, not a security assessment, and separate from the weekly sync.

## Context

The page already documents the trust registry and the base registry, which the
weekly sync queries. The check confirms that neither identifier registry nor
status registry offers a list or search endpoint, which is why the swiyu data in
this repository can only resolve identifiers it already holds. The attestation
and versioning services are recorded for curators as part of the infrastructure
picture; no use case or credential entry depends on them yet.
