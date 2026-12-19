---
id: learner-permit-elfa
title: Electronic learner's permit (eLFA)
title_de: Elektronischer Lernfahrausweis (eLFA)
title_fr: Permis d'élève conducteur électronique
title_it: Licenza per allievo conducente elettronica
stage: signal
supply: available
schema_status: emerging
ambition_level: AL2
likely_issuer: Cantonal road traffic office (Strassenverkehrsamt), in the federal pilot run with asa
issuer_type: cantonal
vct_values: ["urn:vct:ch.admin.astra.vz.elfa"]
schema_refs: ["https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/elfa", "https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa1"]
credential_issuer:
  url: https://vz-api.astra.admin.ch/public/issuer/oid4vci
  source: https://vz-api.astra.admin.ch/public/issuer/oid4vci/.well-known/openid-credential-issuer
claims: [lastName, firstName, dateOfBirth, hometown, photoImage, signatureImage, categoryCode, categoryIcon, categoryRestrictions, restrictionsA, restrictionsB, licenceNumber, faberPin, issuerEntity, issuerEntityDate, dateOfExpiration, policeQRImage, vct, iss, sub, iat, nbf, exp, cnf, status]
used_by: []
demand_issues: []
created: 2026-11-10
updated: 2026-12-19
---

# Electronic learner's permit (eLFA)

## What it attests

That the holder has a valid learner's permit for a vehicle category, issued by
the cantonal road traffic office after the theory test. It is the digital form
of the paper learner's permit and is valid in all of Switzerland and in
Liechtenstein.

## Issuer and mandate

The cantonal road traffic offices issue it into the swiyu wallet, by QR code or
SMS link, after the theory test. The eLFA is a pilot of the Confederation,
developed with the association of road traffic offices (asa) under an ASTRA
directive in effect since 1 September 2024; its evaluation runs until the end
of March 2027. Under that directive (section C) the eLFA alone proves the entitlement to
drive within Switzerland and Liechtenstein, not across other borders; the paper
permit need not be carried.

## Claims

From the issuer's published JSON Schema (draft 2020-12) and the claim labels
of its Credential Issuer Metadata (configuration `elfa1-sdjwt`, English and
German label), both read on 19 December 2026. *Required* and
*optional* follow the schema's `required` list.

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `lastName` | string | Family name · de: Name | ASTRA schema `elfa`, required | all |
| `firstName` | string | First name · de: Vorname | ASTRA schema `elfa`, required | all |
| `dateOfBirth` | string | Date of birth · de: Geburtsdatum | ASTRA schema `elfa`, required | all |
| `hometown` | string | Place of origin · de: Heimatort | ASTRA schema `elfa`, required |  |
| `photoImage` | string | Photo · de: Foto | ASTRA schema `elfa`, required | all |
| `signatureImage` | string | Signature · de: Unterschrift | ASTRA schema `elfa`, required |  |
| `categoryCode` | string | Category · de: Kategorie | ASTRA schema `elfa`, required | carsharing for learner drivers (#76) |
| `categoryIcon` | string | Category pictogram · de: Kategorie Piktogramm | ASTRA schema `elfa`, required |  |
| `categoryRestrictions` | string | Additional information for the category · de: Zusatzangaben auf der Kategorie | ASTRA schema `elfa`, required | carsharing for learner drivers (#76) |
| `restrictionsA` | string | Additional information (A) · de: Zusatzangaben (A) | ASTRA schema `elfa`, required | carsharing for learner drivers (#76) |
| `restrictionsB` | string | Additional information (B) · de: Zusatzangaben (B) | ASTRA schema `elfa`, required | carsharing for learner drivers (#76) |
| `licenceNumber` | string | Learner-driver permit number · de: Nummer des Lernfahrausweises | ASTRA schema `elfa`, required |  |
| `faberPin` | number | FABER PIN · de: FABER-PIN | ASTRA schema `elfa`, required |  |
| `issuerEntity` | string | Issuing authority · de: Ausstellende Behörde | ASTRA schema `elfa`, required |  |
| `issuerEntityDate` | string | Date of issue · de: Ausstelldatum | ASTRA schema `elfa`, required |  |
| `dateOfExpiration` | string | Expiry date · de: Ablaufdatum | ASTRA schema `elfa`, required | all |
| `policeQRImage` | string | Police control, QR code · de: Polizeikontrolle, QR-Code | ASTRA schema `elfa`, optional |  |
| `vct` | string | Credential type | SD-JWT VC registered claim, in the issuer's schema, required |  |
| `iss` | string | Issuer identifier | SD-JWT VC registered claim, in the issuer's schema, required |  |
| `sub` | string | Subject identifier | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `iat` | number | Time of issuance | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `nbf` | number | Not valid before | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `exp` | number | Not valid after | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `cnf` | object | Holder key binding (confirmation method) | SD-JWT VC registered claim, in the issuer's schema, optional |  |
| `status` | object | Status list reference | SD-JWT VC registered claim, in the issuer's schema, optional |  |

What the schema means for the use cases:

- There is **no age-over claim** (such as `age_over_18`): a verifier that needs
  only an age threshold receives the full `dateOfBirth` if it asks for age
  ([#52](https://github.com/DIDAS-swiss/use-case-repository/issues/52)).
- `categoryCode` and the restriction claims carry what a carsharing provider
  checks for a learner driver
  ([#76](https://github.com/DIDAS-swiss/use-case-repository/issues/76)); the
  accompanying driver is not part of this credential.
- The schema gives types only; dates are strings without a stated format.
  The descriptions are the issuer's own labels. The issuer's documentation is
  authoritative.

## Schema and semantic references

- **Published by the issuer:** [JSON Schema for the eLFA](https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/elfa) at ASTRA's
  OpenID4VCI issuer endpoint (`application/schema+json`). This repository keeps
  the reference, not a copy.
- **Issuer metadata:** the [Credential Issuer Metadata](https://vz-api.astra.admin.ch/public/issuer/oid4vci/.well-known/openid-credential-issuer)
  lists four configurations for `urn:vct:ch.admin.astra.vz.elfa` (`elfa1-sdjwt`
  to `elfa4-sdjwt`) with the same claims and labels in de-CH, fr-CH, it-CH,
  en-US and rm-CH. Each points through `vct_metadata_uri` to Type Metadata, for
  example [`vct/elfa1`](https://vz-api.astra.admin.ch/public/issuer/oid4vci/vct/elfa1),
  which names the schema (`schema_uri`) and an
  [OCA bundle](https://vz-api.astra.admin.ch/public/issuer/oid4vci/oca/elfa)
  for rendering. The Type Metadata calls itself "Preliminary Version" (read on
  19 December 2026).
- **Not on [I14Y](https://www.i14y.admin.ch/):** no learner's permit or driving
  licence dataset is in the I14Y catalogue (rechecked 2026-11-16, 2,673
  datasets; still only two credential datasets). So `schema_status` is
  `emerging`: a schema is published, but not on the national catalogue.
  Publication on I14Y is being clarified (noted on
  [#76](https://github.com/DIDAS-swiss/use-case-repository/issues/76),
  13 November 2026). Once it
  is on I14Y, set `i14y_dataset` and `i14y_id` and the schema is federated into
  this repository.

## Supply status

`available`: in live use in all cantons since 1 December 2025 (BJ,
participation meeting of 5 December 2025: about 27,000 issued by then). DIDAS
reports about **100,000 active eLFA** as of 10 November 2026; no public source
for that figure is linked yet. The Confederation still calls it a pilot. Anyone
can check an eLFA with ASTRA's [LicenceCheck](https://licencecheck.astra.admin.ch/).

## Demand

Needed by [learner-driver carsharing](https://github.com/DIDAS-swiss/use-case-repository/issues/76).
Checked at traffic stops through LicenceCheck; the traffic-control use case
([#40](https://github.com/DIDAS-swiss/use-case-repository/issues/40)) is about
the full driving licence and does not list the eLFA. Also considered as an
age-proof option ([#52](https://github.com/DIDAS-swiss/use-case-repository/issues/52)).

## Sources

- [eid.admin.ch – Elektronischer Lernfahrausweis (eLFA)](https://www.eid.admin.ch/de/pilotprojekte), accessed 2026-11-10 (site no longer maintained since 27 October 2026): "Der eLFA ist ein Pilotprojekt des Bundes. Er wurde zusammen mit der Vereinigung der Strassenverkehrsämter asa erarbeitet."
- [swiyu – Anwendungsbeispiele](https://swiyu.admin.ch/de/anwendungsbeispiele), accessed 2026-11-10: digital driving licence and learner's permit
- [ASTRA LicenceCheck](https://licencecheck.astra.admin.ch/)
- [ASTRA – eLFA JSON Schema](https://vz-api.astra.admin.ch/public/issuer/oid4vci/json-schema/elfa), accessed 2026-11-16
- DIDAS, 10 November 2026: about 100,000 active eLFA
