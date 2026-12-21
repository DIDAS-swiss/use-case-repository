---
title: swiyu registries
description: Weekly snapshot of the swiyu trust and base registries, production and sandbox, per credential and organisation.
---

# swiyu registries

The federal trust infrastructure (swiyu) publishes two registries that anyone
can query without authentication, in a production and a sandbox environment
with the same paths:

| Registry | Production | Sandbox |
|---|---|---|
| Trust registry: signed trust statements ([Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/), status: draft) | `trust-reg.trust-infra.swiyu.admin.ch` | `trust-reg.trust-infra.swiyu-int.admin.ch` |
| Base registry (identifier registry): DID logs, `did:webvh` | `identifier-reg.trust-infra.swiyu.admin.ch` | `identifier-reg.trust-infra.swiyu-int.admin.ch` |

The *Sync federated sources* workflow queries both every week
(`scripts/swiyu_sync.py`) and proposes any change as a pull request. The figures
below are those of the last merged sync; the
[history of the snapshot](https://github.com/{{ site.repository }}/commits/main/_data/swiyu-registry-totals.csv)
shows when each was taken. The registries remain the authoritative source.

A verification query statement is a verifier's published request: its purpose
and the credentials and claims it asks for. A DID counts as active when its log
resolves in the base registry and is not deactivated.

A statement counts only when its signature verifies with the key its `kid`
names, the key is in the `assertionMethod` of the signing DID's current log
entry in the base registry, and the statement is within its validity period
(`nbf`, `exp`); the algorithm is ES256 or Ed25519
([Swiss Profile Anchor](https://swiyu-admin-ch.github.io/specifications/swiss-profile-anchor/)).
Statements that fail are counted as unverified and left out of every other
figure. Not checked: the integrity proofs of the DID logs, the status lists the
statements refer to, and whether the signing DID is a root trust anchor of
[Swiss Profile Trust](https://swiyu-admin-ch.github.io/specifications/swiss-profile-trust/).
The figures are evidence for curators, not a trust decision.

Scope of the check: for each statement, the signature, the assertion key of the
signing DID in its current DID log, and the validity period (`nbf`, `exp`). A
DID counts as active when its current state can be rebuilt from its log and it
is not deactivated. Not checked: the history of a DID log, the root trust anchor
and status lists. *Observed* is the date of the last successful read of each
environment; when a read fails, the earlier rows and their date are kept.

## Totals

<table>
<thead><tr><th>Environment</th><th>Observed (UTC)</th><th>Identity trust statements</th><th>Active DIDs</th><th>Verification query statements</th><th>Verifiers</th><th>Protected verification authorizations</th><th>Protected issuance authorizations</th><th>Unverified statements</th></tr></thead>
<tbody>
{%- for t in site.data["swiyu-registry-totals"] %}
<tr><td>{{ t.environment }}</td><td>{{ t.observed }}</td><td>{{ t.identity_trust_statements }}</td><td>{{ t.active_identity_dids }}</td><td>{{ t.verification_query_statements }}</td><td>{{ t.verifiers }}</td><td>{{ t.protected_verification_authorizations }}</td><td>{{ t.protected_issuance_authorizations }}</td><td>{{ t.unverified_statements }}</td></tr>
{%- endfor %}
</tbody>
</table>

## Credentials of this repository

For each credential whose entry names its credential types (`vct_values`): the
verification query statements that ask for one of them, the verifiers behind
those, and whether a type is on the protected issuance trust list. The data
check compares this with the entry's `supply`.

{% assign credentials = site.pages | where: "kind", "credential" %}
<table>
<thead><tr><th>Credential</th><th>Supply (entry)</th><th>Environment</th><th>Verification queries</th><th>Verifiers</th><th>Protected issuance trust list</th></tr></thead>
<tbody>
{%- for r in site.data["swiyu-registry"] %}
{%- assign c = credentials | where_exp: "p", "p.id == r.credential" | first %}
<tr><td>{% if c %}<a href="{{ c.url | relative_url }}">{{ c.title }}</a>{% else %}{{ r.credential }}{% endif %}</td><td>{{ c.supply }}</td><td>{{ r.environment }}</td><td>{{ r.verification_query_statements }}</td><td>{{ r.verifiers }}</td><td>{{ r.protected_issuance_trust_list }}</td></tr>
{%- endfor %}
</tbody>
</table>

## Authorised issuers

A protected issuance authorisation names a DID that the governing actor
authorises to issue a protected credential type (`can_issue`,
[Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/)).
For each credential of this repository whose types appear there: the
authorised organisations, grouped by the name and UID of their identity trust
statements ("unnamed" for a DID without one), the number of authorised DIDs,
the type's published name per language, and the earliest `nbf`. The data check
compares the production organisations with the entry's `likely_issuer` and notes
a difference for review.

<table>
<thead><tr><th>Credential</th><th>Environment</th><th>Organisation</th><th>UID</th><th>DIDs</th><th>Name of the type</th><th>Since</th></tr></thead>
<tbody>
{%- for a in site.data["swiyu-issuers"] %}
{%- assign c = credentials | where_exp: "p", "p.id == a.credential" | first %}
<tr><td>{% if c %}<a href="{{ c.url | relative_url }}">{{ c.title }}</a>{% else %}{{ a.credential }}{% endif %}</td><td>{{ a.environment }}</td><td>{{ a.organisation }}</td><td>{{ a.uid }}</td><td>{{ a.dids }}</td><td>{{ a.vct_names }}</td><td>{{ a.since }}</td></tr>
{%- endfor %}
</tbody>
</table>

{% if site.data["swiyu-issuer-metadata"].size > 0 %}
### Issuer metadata

For entries that name their issuer's credential issuer URL (`credential_issuer`):
what the Credential Issuer Metadata and the Type Metadata it points to publish
([Swiss Profile Issuance](https://swiyu-admin-ch.github.io/specifications/swiss-profile-issuance/),
section 12.2; [Swiss Profile VC](https://swiyu-admin-ch.github.io/specifications/swiss-profile-vc/),
sections 5 and 7), and whether the trust statements the metadata carries verify (same scope as
above) and are in the Trust Registry of the environments read. A statement that
does not verify and one that is not found are reported apart.

<table>
<thead><tr><th>Credential</th><th>Type</th><th>Metadata signature</th><th>Type Metadata</th><th>Schema</th><th>OCA bundle</th><th>Trust statements</th></tr></thead>
<tbody>
{%- for m in site.data["swiyu-issuer-metadata"] %}
<tr><td>{{ m.credential }}</td><td><code>{{ m.vct }}</code></td><td>{{ m.metadata_signature }}</td><td>{{ m.vct_metadata_uri }}</td><td>{{ m.schema_uri }}</td><td>{{ m.oca_uri }}</td><td>{{ m.trust_statements }}</td></tr>
{%- endfor %}
</tbody>
</table>
{% endif %}

## Organisations

Every identity trust statement of both environments, with name and UID exactly
as the trust registry publishes them. An entry in the sandbox shows that an
organisation tests on swiyu, not that it runs a service.
Credentials are those of this repository that the organisation's verification
query statements ask for.

{% for env in site.data["swiyu-registry-totals"] %}
### {{ env.environment | capitalize }}

<table>
<thead><tr><th>Organisation</th><th>UID</th><th>State actor</th><th>DIDs (active)</th><th>Verification queries</th><th>Credentials</th></tr></thead>
<tbody>
{%- for o in site.data["swiyu-organisations"] %}{% if o.environment == env.environment %}
<tr><td>{{ o.organisation }}</td><td>{{ o.uid }}</td><td>{{ o.state_actor }}</td><td>{{ o.dids }} ({{ o.active_dids }})</td><td>{{ o.verification_query_statements }}</td><td>{{ o.credentials }}</td></tr>
{%- endif %}{% endfor %}
</tbody>
</table>
{% endfor %}

## Trust infrastructure services

Beyond the two registries, the trust infrastructure publishes further services
under `*.trust-infra.swiyu.admin.ch`. The table records a reachability check of
the production hosts, done by hand with read-only GET requests on 17 December
2026. It is not part of the weekly sync, and it is reachability and published
API metadata only, not a security assessment or a trust decision. The
registries remain the authoritative source.

| Host | Reachable | What responds |
|---|---|---|
| `trust-reg` | yes | The signed trust statements under `/api/v2/`, as above. |
| `identifier-reg` | yes | DID logs under `/api/v1/did/{uuid}/`. No list or search endpoint; any other path returns a JSON 404. |
| `status-reg` | yes | Status lists under `/api/v1/statuslist/{uuid}`. No other open path. |
| `identifier-reg-api`, `status-reg-api`, `trust-reg-api` | yes | The authenticated core business APIs. No path answered without a token; health and API documentation were not reachable without one. |
| `attestations` | yes | The `swiyu-attestation-service`. OpenAPI at `/api-docs`: app, key and verifier attestation endpoints for Android and iOS, a `challenge` endpoint and one-time-password endpoints. |
| `versioning` | yes | The `swiyu-versioning-service`, with one `GET /api/versioning` endpoint. |
| `auth`, `portal`, `push-api`, `noncompliance`, `wallet-ve` | no | Returned HTTP 503 on every path at the time of the check; either not publicly reachable or not available then. |

The sandbox hosts `trust-reg` and `identifier-reg` under
`*.trust-infra.swiyu-int.admin.ch` behave as their production counterparts; the
sandbox core business APIs are authenticated in the same way.

Sources: swiyu, [introduction](https://swiyu-admin-ch.github.io/introduction/)
and the service repositories under
[github.com/swiyu-admin-ch](https://github.com/swiyu-admin-ch); the service
names and endpoints are those each host's published OpenAPI document and build
information returned on 17 December 2026.
