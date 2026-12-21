---
id: repair-assessment
title: Repair assessment
title_de: Schadensgutachten
title_fr: Expertise des dommages
title_it: Perizia dei danni
stage: signal
supply: missing
schema_status: none
ambition_level: AL3
likely_issuer: Certified garage or vehicle damage expert
issuer_type: private
schema_refs: []
claims: []
used_by: []
demand_issues: []
created: 2026-10-30
updated: 2026-12-21
---

# Repair assessment

## What it attests

That a qualified assessor has inspected a damaged vehicle, and the damage and the estimated repair cost they found.

## Issuer and mandate

Garages and independent experts carry out the assessment. Which body certifies them as issuers is open.

## Claims (indicative)

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|

No source defining the data elements of a vehicle damage or repair assessment
was found: no I14Y dataset, no eCH standard, no federal form and no published
schema of the Swiss Insurance Association (SVV) or the vehicle-expert
associations (checked 2026-12-19). The only related SVV document found covers
the assessment of damaged high-voltage batteries alone. Claims are therefore
not listed. The use case needs the vehicle concerned, the damage found, the
estimated repair cost and who assessed it (*What it attests*); defining these
as data elements is open.

These claims are indicative. The authoritative schema is defined in I14Y, eCH or
a sectoral repository, not here.

## Schema and semantic references

Not published on [I14Y](https://www.i14y.admin.ch/) (checked 2026-12-19). Once a
schema is published there, set `i14y_dataset` and `i14y_id` and the schema is
federated into this repository.

## Supply status

`missing`: no issuer known. It appears in the pre-study's mockups as "to be developed" (illustrative).

## Demand

Listed by [insurance evidence by claim type](https://github.com/DIDAS-swiss/use-case-repository/issues/73) and [motor vehicle claims processing](https://github.com/DIDAS-swiss/use-case-repository/issues/83) (checked 2026-12-21).

## Sources

- [Pre-Study: Swiss Ecosystem Discovery Catalog](https://www.amministrazionedigitalesvizzera.ch/application/files/8317/8999/7309/Pre-Study_Swiss_Ecosystem_Discovery_Catalog_DPSS_June_2026.pdf), DPSS iSVC / Accelerate.swiss, June 2026
- [Anhang «Umgang mit beschädigten Hochvolt-Fahrzeugbatterien» zum BTVE-Leitfaden «Analyse von HV-Batterien»](https://svv.ch/sites/default/files/media/documents/2026-03/202600227_Anhang%20Leitfaden_HV-Batterie%20Analyse_DE.pdf), SVV, version 9
