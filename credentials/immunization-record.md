---
id: immunization-record
title: Immunization record
title_de: Impfeintrag
title_fr: Vaccination
title_it: Vaccinazione
stage: signal
supply: emerging
schema_status: emerging
ambition_level: AL3
likely_issuer: The vaccinator that administered the dose (GP practice, pharmacy with a vaccination permit, company medical service)
issuer_type: private
schema_refs: [https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/docs/credentials/immunization.md, https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/config/praxis/credentials/health-immunization-sd-jwt/schema.json, http://fhir.ch/ig/ch-vacd/StructureDefinition/ch-vacd-immunization]
claims: [target_disease, occurrence_date, dose_number, doses_in_series, vaccine_code, vaccine_name, lot_number, route, site, next_dose_due, patient_given_name, patient_family_name, patient_birth_date, performer_name, performer_gln, organization_name, country, immunization_id]
used_by: []
demand_issues: []
created: 2026-11-05
updated: 2026-12-19
---

# Immunization record

## What it attests

That one dose of a vaccine against one or more diseases was administered to a
person on a date, as dose *n* of a series, by a named practitioner and
organisation. **One credential per dose**, so each dose keeps its own author and
each issuer can revoke only its own assertion. It replaces the entry in the paper
vaccination booklet.

## Issuer and mandate

The party that administered the dose. Who may vaccinate follows from the
Epidemics Act (EpG/LEp) together with professional, therapeutic-products and
cantonal law: GP practices, pharmacies with a vaccination permit, company
medical services. No governing authority yet grants the vaccinator role on the
trust infrastructure (see the use case).

## Claims (indicative)

From the showcase's [definition](https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/docs/credentials/immunization.md)
(label, type and constraint, code system from its *Semantic binding* column),
read on 19 December 2026. The showcase is DIDAS's own and unreviewed by the
standards bodies.

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `target_disease` | array of strings, SNOMED CT codes | Protects against | showcase definition | vaccination record (travel clinic) |
| `occurrence_date` | string, date | Date given | showcase definition | vaccination record (travel clinic) |
| `dose_number` | integer, 1 to 20 | Dose number | showcase definition | vaccination record (travel clinic) |
| `doses_in_series` | integer, 1 to 20 | Doses in series | showcase definition | vaccination record (travel clinic) |
| `vaccine_code` | string, `^[0-9]{6,18}$`, SNOMED CT code | Vaccine code | showcase definition | practice, pharmacy |
| `vaccine_name` | string, ≤ 300 chars | Vaccine | showcase definition | practice, pharmacy |
| `lot_number` | string, ≤ 64 chars | Lot number | showcase definition | practice, pharmacy |
| `route` | string, one of IM, SC, ID, PO, NASINHL | Route | showcase definition | practice, pharmacy |
| `site` | string, ≤ 100 chars | Site | showcase definition | practice, pharmacy |
| `next_dose_due` | string, date | Next dose due | showcase definition | practice, pharmacy |
| `patient_given_name` | string, ≤ 200 chars | Given name(s) | showcase definition | practice |
| `patient_family_name` | string, ≤ 200 chars | Surname | showcase definition | practice |
| `patient_birth_date` | string, date | Date of birth | showcase definition | practice |
| `performer_name` | string, ≤ 200 chars | Administered by | showcase definition | practice |
| `performer_gln` | string, `^[0-9]{13}$`, GLN | GLN | showcase definition | practice |
| `organization_name` | string, ≤ 200 chars | Location | showcase definition | practice |
| `country` | string, `^[A-Z]{2}$`, ISO 3166-1 alpha-2 | Country | showcase definition | practice |
| `immunization_id` | string, ≤ 64 chars | Record number | showcase definition | practice |
18 claims in all, every one selectively disclosable under the Swiss Profile.

## Schema and semantic references

- **Not published on [I14Y](https://www.i14y.admin.ch/)** (checked 2026-11-05).
- **Showcase definition**: credential type `urn:vct:ch.didas.health.immunization:1.0`,
  SD-JWT VC under `swiss-profile-vc:1.0.0`, with
  [definition](https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/docs/credentials/immunization.md),
  [JSON Schema](https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/config/praxis/credentials/health-immunization-sd-jwt/schema.json),
  [Type Metadata](https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/config/praxis/credentials/health-immunization-sd-jwt/vct.json) and
  [OCA bundle](https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/config/praxis/credentials/health-immunization-sd-jwt/oca.json).
- **Clinical models**: HL7 FHIR `Immunization`, profile
  [CH VACD](http://fhir.ch/ig/ch-vacd/StructureDefinition/ch-vacd-immunization);
  openEHR `openEHR-EHR-ACTION.medication.v1`. The mappings are the showcase's own
  and unreviewed by the standards bodies.

## Supply status

`emerging`: implemented and tested in the showcase against a mock of the swiyu
components, Sandbox only. No vaccinator issues it in production.

## Demand

Needed by [vaccination record](https://github.com/DIDAS-swiss/use-case-repository/issues/122), requested by
practices, pharmacies and travel clinics, later by research and coverage
monitoring.

## Sources

- [Immunization Record credential definition](https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/docs/credentials/immunization.md), digital-health_swiyu at commit `6636357`
- [F-02](https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/flows/F-02-immunization-issuance.md) and [F-03](https://github.com/DIDAS-swiss/digital-health_swiyu/blob/main/flows/F-03-immunization-minimal-disclosure.md)
