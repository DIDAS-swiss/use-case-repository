---
id: digital-driving-licence
title: Digital driving licence
title_de: Digitaler Führerausweis
title_fr: Permis de conduire numérique
title_it: Licenza di condurre digitale
stage: signal
supply: emerging
schema_status: emerging   # the issuer publishes a schema; not on I14Y
ambition_level: AL2
likely_issuer: Cantonal road traffic office (Strassenverkehrsamt); federal coordination by FEDRO (ASTRA)
issuer_type: cantonal
vct_values: ["urn:vct:ch.admin.astra.vz.mdl"]
schema_refs: ["https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl", "https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl1"]
credential_issuer:
  url: https://vz-api.astra.admin.ch/public/issuer/oid4vci
  source: https://vz-api.astra.admin.ch/public/issuer/oid4vci/.well-known/openid-credential-issuer
claims: [lastName, firstName, dateOfBirth, hometown, photoImage, signatureImage, licenceCategories, restrictionsA, restrictionsB, dlNumber, issuerEntity, issuerEntityDate, dateOfExpiration, policeQRImage, vct, iss, sub, iat, nbf, exp, cnf, status]
used_by: []
demand_issues: []
created: 2026-11-10
updated: 2026-12-19
---

# Digital driving licence

## What it attests

That the holder is entitled to drive vehicles of the listed categories, with
any restrictions, as recorded by the issuing road traffic office. It is the
digital counterpart of the driving licence card; the paper licence is to be
kept.

## Issuer and mandate

Driving licences are issued by the road traffic office of the canton of
residence (SVG Art. 22). Motion 25.4402, asking for a digital driving licence,
was transferred to the Federal Council on 3 June 2026.

## Claims

From the issuer's published JSON Schema (draft 2020-12) and the claim labels
of its Credential Issuer Metadata (configuration `mdl1-sdjwt`, English and
German label), both read on 19 December 2026. *Required* and *optional* follow
the schema's `required` list.

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `lastName` | string | Family name · de: Name | ASTRA schema `mdl`, required | all |
| `firstName` | string | First name · de: Vorname | ASTRA schema `mdl`, required | all |
| `dateOfBirth` | string | Date of birth · de: Geburtsdatum | ASTRA schema `mdl`, required | all |
| `hometown` | string | Place of origin · de: Heimatort | ASTRA schema `mdl`, required |  |
| `photoImage` | string | Photo · de: Foto | ASTRA schema `mdl`, required | all |
| `signatureImage` | string | Signature · de: Unterschrift | ASTRA schema `mdl`, required |  |
| `licenceCategories` | array of objects: `categoryCode` (string), `categoryIcon` (string), `categoryRestrictions` (string), `categoryDateOfExpiration` (string) | Licence categories; the issuer metadata labels it "TODO" | ASTRA schema `mdl`, required | traffic control, carsharing, rental, fleet |
| `restrictionsA` | string | Additional information (A) · de: Zusatzangaben (A) | ASTRA schema `mdl`, required | traffic control, carsharing, rental, fleet |
| `restrictionsB` | string | Additional information (B) · de: Zusatzangaben (B) | ASTRA schema `mdl`, required | traffic control, carsharing, rental, fleet |
| `dlNumber` | string | Permit number · de: Nummer des Führerausweises | ASTRA schema `mdl`, required |  |
| `issuerEntity` | string | Issuing authority · de: Ausstellende Behörde | ASTRA schema `mdl`, required |  |
| `issuerEntityDate` | string | Date of issue · de: Ausstelldatum | ASTRA schema `mdl`, required |  |
| `dateOfExpiration` | string | Expiry date · de: Ablaufdatum | ASTRA schema `mdl`, required | all |
| `policeQRImage` | string | Police control, QR code · de: Polizeikontrolle, QR-Code | ASTRA schema `mdl`, optional |  |
| `vct` | string | Credential type | SD-JWT VC registered claim, in the issuer's schema, required |  |
| `iss` | string | Issuer identifier | SD-JWT VC registered claim, in the issuer's schema, required |  |
| `sub` | string | Subject identifier | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `iat` | number | Time of issuance | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `nbf` | number | Not valid before | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `exp` | number | Not valid after | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `cnf` | object | Holder key binding (confirmation method) | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `status` | object | Status list reference | SD-JWT VC registered claim, in the issuer's schema, optional |  |

What the schema means for the use cases:

- There is **no claim for the date of first issue** of a category. An item of
  `licenceCategories` carries the category code, pictogram, additional
  information and `categoryDateOfExpiration` only. A rental check on how long
  the holder has held a category cannot be answered from these claims.
- There is **no claim for the licence status**. Whether the credential is
  valid is carried by its status list reference (`status`), not by a claim
  value.
- There is **no age-over claim**; a verifier that needs only an age threshold
  receives `dateOfBirth`
  ([#52](https://github.com/DIDAS-swiss/use-case-repository/issues/52)).
- The issuer metadata lists seven configurations for
  `urn:vct:ch.admin.astra.vz.mdl` (`mdl1-sdjwt` to `mdl7-sdjwt`).
  `mdl5-sdjwt` to `mdl7-sdjwt` also list `faberPin`, which the schema `mdl`
  does not define. The label of `licenceCategories` is "TODO" in all seven.
- The Type Metadata describes the credential as "a digital representation of a
  driving licence according to ISO/IEC 18013-5". The claim names are ASTRA's
  own (`lastName`, `dlNumber`, `licenceCategories`); they are not the ISO/IEC
  18013-5 data element identifiers.
- The schema gives types only; dates are strings without a stated format. The
  descriptions are the issuer's own labels. The issuer's documentation is
  authoritative.

## Schema and semantic references

- **Published by the issuer:** [JSON Schema for the mDL](https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl)
  at ASTRA's OpenID4VCI issuer endpoint, the same endpoint that issues the
  [eLFA](learner-permit-elfa.md). The
  [Credential Issuer Metadata](https://vz-api.astra.admin.ch/public/issuer/oid4vci/.well-known/openid-credential-issuer)
  points through `vct_metadata_uri` to Type Metadata, for example
  [`vct/mdl1`](https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl1),
  which names the schema and an
  [OCA bundle](https://vz-api.astra.admin.ch/public/issuer/oid4vci/oca/mdl)
  (read on 19 December 2026). This repository keeps the references, not
  copies.
- **Not on [I14Y](https://www.i14y.admin.ch/)** (checked 2026-11-10). So
  `schema_status` is `emerging`: a schema is published, but not on the national
  catalogue.

## Supply status

`emerging`: announced as "soon available" on swiyu.admin.ch ("Strassenverkehrsämter
stellen den Führerausweis jetzt auch digital aus"), with traffic control,
carsharing and car rental as the federal use-case examples. No issuance to
licence holders is confirmed yet. The issuer endpoint publishes configurations
for the type (above), and the swiyu production registry holds verification
query statements that ask for it ([swiyu registries](../registries.md)); neither
confirms issuance to licence holders.

## Demand

Needed by the candidates for traffic control
([#40](https://github.com/DIDAS-swiss/use-case-repository/issues/40)), carsharing
registration ([#45](https://github.com/DIDAS-swiss/use-case-repository/issues/45)),
car rental ([#23](https://github.com/DIDAS-swiss/use-case-repository/issues/23)),
corporate carsharing ([#55](https://github.com/DIDAS-swiss/use-case-repository/issues/55)),
fleet management ([#63](https://github.com/DIDAS-swiss/use-case-repository/issues/63)),
the age-proof option ([#52](https://github.com/DIDAS-swiss/use-case-repository/issues/52))
and, for the accompanying driver, learner-driver carsharing
([#76](https://github.com/DIDAS-swiss/use-case-repository/issues/76)).

## Sources

- [swiyu – Ökosystem](https://swiyu.admin.ch/de/oekosystem), accessed 2026-11-10: "Bald verfügbar: Digitaler Führerausweis"
- [swiyu – Anwendungsbeispiele](https://swiyu.admin.ch/de/anwendungsbeispiele), accessed 2026-11-10: traffic control, carsharing, car rental
- ASTRA, [Credential Issuer Metadata](https://vz-api.astra.admin.ch/public/issuer/oid4vci/.well-known/openid-credential-issuer), [JSON Schema `mdl`](https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/mdl) and [Type Metadata `mdl1`](https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/mdl1), read on 2026-12-19
