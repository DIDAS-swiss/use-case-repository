---
id: swiss-e-id
title: Swiss e-ID
title_de: E-ID
title_fr: e-ID
title_it: Id-e
stage: candidate
supply: emerging
schema_status: none
ambition_level: AL1
likely_issuer: Federal Office of Police (fedpol)
issuer_type: federal
vct_values: ["urn:vct:ch.admin.sid.eid"]
schema_refs: []
claims: [family_name, given_name, birth_date, age_over_18]
used_by: []
demand_issues: []
created: 2026-10-30
updated: 2026-12-21
---

# Swiss e-ID

## What it attests

The state-issued electronic proof of identity of a person under the e-ID Act
(BGEID). It is the trust anchor of ambition level 1 and the identity credential
most other use cases build on.

## Issuer and mandate

fedpol issues the e-ID under the BGEID, on the federal trust infrastructure
swiyu, which the Federal Office of Justice (FOJ) is building.

## Claims (indicative)

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `family_name` | string | Surname | Beta-ID I14Y structure 1.0.0, concept personOfficialName 1.0.0 | vehicle leasing, motor vehicle claims |
| `given_name` | string | Given name(s) | Beta-ID I14Y structure 1.0.0, concept personFirstName 1.0.0 | vehicle leasing, motor vehicle claims |
| `birth_date` | date | Date of birth | Beta-ID I14Y structure 1.0.0, concept dateOfBirth 1.0.0 | vehicle leasing, motor vehicle claims |
| `age_over_18` | string (`true`, `false`) | Over the age of 18 | Beta-ID I14Y structure 1.0.0, concept PID_AGE_OVER_18 1.0.0 | age checks |

The e-ID has no dataset of its own on I14Y yet. The swiyu documentation states
that the Beta-ID "is a blueprint of the coming e-ID credential. All attribute
definitions are equal to the e-ID credential"
([How to use the Beta-ID](https://swiyu-admin-ch.github.io/cookbooks/how-to-use-beta-id/),
read on 19 December 2026). The types and concepts above are therefore those of
the [Beta-ID](beta-id.md) structure. Only the claims the use cases need are
listed; the full set is the Beta-ID's.

The authoritative attribute set is defined by the BGEID and its ordinance.

## Schema and semantic references

No e-ID dataset on [I14Y](https://www.i14y.admin.ch/) yet (checked
2026-11-05). The [Beta-ID](beta-id.md), the e-ID's test credential, carries the
same attributes and is published on I14Y as
[`urn:vct:ch.admin.bcs.betaid`](https://www.i14y.admin.ch/de/catalog/datasets/urn:vct:ch.admin.bcs.betaid/description); its schema is federated in
[`federation/i14y/beta-id/`](../federation/i14y/beta-id/). Reference the e-ID's
own I14Y dataset here once it is published.

## Supply status

`emerging`. Two dates are to be kept apart (both from
[swiyu, 30 June 2026](https://swiyu.admin.ch/de/20260630-neuer-zeitplan-fuer-die-einfuehrung-der-e-id-und-der-vertrauensinfrastruktur),
checked 2026-12-21):

- **E-ID:** the introduction was postponed on 30 June 2026 for further security
  work. No new date is announced.
- **Trust infrastructure (swiyu):** expected to start operating in the first
  half of 2027, independently of the e-ID.

The start of the trust infrastructure does not make the e-ID available. This
entry becomes `available` with a reference to the start of e-ID issuance in
production. The current status of both is kept on the
[dependencies page](../dependencies.md#e-id-and-trust-infrastructure).

## Demand

Used by every seeded use case. It is reused, not newly requested, in each of them.

## Sources

- [Pre-Study: Swiss Ecosystem Discovery Catalog](https://www.amministrazionedigitalesvizzera.ch/application/files/8317/8999/7309/Pre-Study_Swiss_Ecosystem_Discovery_Catalog_DPSS_June_2026.pdf), DPSS iSVC / Accelerate.swiss, June 2026: §1, §9.6
- [swiyu – e-ID](https://swiyu.admin.ch/de/elektronische-identitaet), the federal site for the e-ID and the trust infrastructure since 27 October 2026 (eid.admin.ch is no longer maintained)
