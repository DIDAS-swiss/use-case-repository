---
id: what-it-attests
title: What it attests
title_de:
title_fr:
title_it:
stage: signal
supply: missing
schema_status: none   # i14y: published on I14Y · emerging: a schema exists or is in preparation elsewhere · none
ambition_level: AL2
likely_issuer:
issuer_type:
vct_values: []   # credential types (vct) as the swiyu Trust Registry knows them; counted by scripts/swiyu_sync.py
credential_issuer:   # optional; only from a source the issuer publishes, never derived
  url:               # the credential issuer URL (OpenID4VCI), https
  source:            # where the issuer publishes it
i14y_dataset:   # I14Y dataset identifier, usually the vct, e.g. urn:vct:ch.admin.bcs.betaid
i14y_id:        # the dataset's I14Y id (uuid); the federation-sync workflow federates its schema
schema_refs: []
claims: []      # stable claim ids, the first column of «Claims (indicative)»; where a published schema exists, its attribute names, otherwise snake_case
used_by: []
demand_issues: []
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

<!-- Structure: CONTRIBUTING.md. Language and wording: EDITORIAL_POLICY.md. -->

# What it attests

## What it attests

One paragraph: the facts the credential proves about its subject, and what it
replaces today.

## Issuer and mandate

Who holds the authoritative data or the mandate to attest it, and on what basis.
For a `missing` credential, say who could plausibly issue it.

## Claims (indicative)

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `claim_id` | | | | |

One row per claim, and one data element per claim: one value of one type, taken
from a source (CONTRIBUTING.md, *Claims*). Two facts in one row, an
alternative, a free-text summary or a whole document is not a claim. Where no
source defines the data elements, leave the table empty and say so here.

The first column is the claim's stable id, the same as in `claims:` above; use
cases refer to it as `<credential-id>#<claim-id>`. Where the credential has a
published schema (I14Y or the issuer's), the id is the schema's attribute name.

These claims are indicative. The authoritative schema is defined in I14Y, eCH or
a sectoral repository, not here.

## Schema and semantic references

Where the credential is published on I14Y, name the dataset and link it, and
set `i14y_dataset` and `i14y_id` so its schema is federated into
`federation/i14y/<id>/`. Otherwise link eCH standards or sectoral schemas, or
write "Not published on I14Y (checked YYYY-MM-DD)".

A comparison with another claim set (e.g. the EU PID, OpenID Connect, an eCH
standard) uses this table. The I14Y structure, or the Swiss source named above,
stays authoritative; an EU or other foreign claim set is a comparative
reference only, never a target the Swiss credential maps towards or takes
authority from (EDITORIAL_POLICY.md, section 8). Matching names do not
establish semantic equivalence; name the version of the comparison
specification.

| Source concept | Comparison concept | Relationship | Transformation | Source reference |
|---|---|---|---|---|
| | | equivalent · partially equivalent · different representation · transformation required · no equivalent | | |

## Supply status

Why the status is `available`, `emerging` or `missing`, with a source.

## Demand

The use cases that rely on it, and any `credential-need` issues. For each:
the fact the relying party needs, the minimum data to establish it, the
freshness required, and what the credential cannot prove alone. Requirements
derived from automated mapping stay unconfirmed until the relying party or an
authoritative source confirms them.

List separately the use cases in which the credential is an output (issued as
a result), not a demand.

## Sources

-
