---
id: beta-id
title: Beta-ID
title_de: Beta-ID
title_fr: Bêta-ID
title_it: Beta-ID
stage: candidate
supply: available
schema_status: i14y
ambition_level: AL1
likely_issuer: Federal Office of Police (fedpol), through the Beta Credential Service (BCS)
issuer_type: federal
vct_values: ["urn:vct:ch.admin.bcs.betaid", "betaid-sdjwt"]
i14y_dataset: urn:vct:ch.admin.bcs.betaid
i14y_id: f7223759-b198-41eb-96be-3f3bd54689fb
schema_refs: [https://swiyu-admin-ch.github.io/cookbooks/how-to-use-beta-id/, https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/6d8f7f8422e5bf6c48186005b6835c078f762a67/rulebooks/pid/pid-rulebook.md, https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims]
claims: [family_name, given_name, birth_date, age_over_16, age_over_18, age_over_65, age_birth_year, sex, place_of_origin, birth_place, nationality, portrait, personal_administrative_number, additional_person_info, document_number, issuance_date, expiry_date, reference_id_type, referende_id_expiry_date, verification_type, verification_organization, issuing_authority, issuing_country]
used_by: []
demand_issues: []
created: 2026-11-05
updated: 2026-12-15
---

# Beta-ID

> **Test credential.** The Beta-ID is a pseudo-credential of the swiyu Public
> Beta. Its values are self-declared and unchecked, so it is **not a proof of
> identity** and must not be used as one in productive business cases. It is
> listed here because it carries the same attributes as the
> [Swiss e-ID](swiss-e-id.md), which makes it the credential to build and pilot
> use cases with until the e-ID is issued.

## What it attests

Nothing about the person. A verified Beta-ID presentation establishes only that
the Beta Credential Service issued it, that it is unaltered and that it has not
been revoked. Its value lies in its **structure**: the attribute set of the
coming e-ID, so that verifiers can integrate, test and simulate use cases early.

## Issuer and mandate

Issued, verified and revoked by the Beta Credential Service
([BCS](https://www.bcs.admin.ch/bcs-web)) of the e-ID implementation programme.
The I14Y dataset is published by fedpol. After issuance the BCS keeps only the
Beta-ID number, for revocation; revocation cannot be reverted.

## Claims (indicative)

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `family_name` | string | Surname | I14Y structure 1.0.0, concept personOfficialName 1.0.0 | testing the identification step of any use case |
| `given_name` | string | Given name(s) | I14Y structure 1.0.0, concept personFirstName 1.0.0 | testing the identification step of any use case |
| `birth_date` | date | Date of birth | I14Y structure 1.0.0, concept dateOfBirth 1.0.0 | testing the identification step of any use case |
| `age_over_16` | string (`true`, `false`) | Over the age of 16 | I14Y structure 1.0.0, concept PID_AGE_OVER_16 1.0.0 | testing age checks |
| `age_over_18` | string (`true`, `false`) | Over the age of 18 | I14Y structure 1.0.0, concept PID_AGE_OVER_18 1.0.0 | testing age checks |
| `age_over_65` | string (`true`, `false`) | Over the age of 65 | I14Y structure 1.0.0, concept PID_AGE_OVER_65 1.0.0 | testing age checks |
| `age_birth_year` | decimal | Year of birth | I14Y structure 1.0.0 | testing age checks |
| `sex` | code, I14Y code list concept DV_SEXE 2.0.0 | Sex | I14Y structure 1.0.0, concept DV_SEXE 2.0.0 |  |
| `place_of_origin` | string | Place of origin | I14Y structure 1.0.0, concept PID_PLACE_OF_ORIGIN 1.0.0 |  |
| `birth_place` | string | Place of birth | I14Y structure 1.0.0, concept PID_PLACE_OF_BIRTH 1.0.0 |  |
| `nationality` | string | Nationality | I14Y structure 1.0.0, concept ST_ISO_3166_ALPHA_2_2024 1.0.0 |  |
| `portrait` | base64binary | Face image | I14Y structure 1.0.0, concept PID_FACIAL_IMAGE 1.0.0 | testing the identification step of any use case |
| `personal_administrative_number` | string | AHV number (protected field) | I14Y structure 1.0.0, concept AHVN13 1.0.0 |  |
| `additional_person_info` | string | Additional information about the person | I14Y structure 1.0.0, concept PID_ADDITIONAL_PERSON_INFORMATION 1.0.0 |  |
| `document_number` | string | Beta-ID number | I14Y structure 1.0.0, concept EID_NUMBER 1.0.0 |  |
| `issuance_date` | date | Date of issuance | I14Y structure 1.0.0, concept EID_ISSUANCE_DATE 1.0.0 |  |
| `expiry_date` | date | Date of expiry | I14Y structure 1.0.0, concept EID_EXPIRY_DATE 1.0.0 |  |
| `reference_id_type` | code, I14Y code list concept EID_REFERENCE_ID_TYPE 1.0.0 | Identification document type | I14Y structure 1.0.0, concept EID_REFERENCE_ID_TYPE 1.0.0 |  |
| `referende_id_expiry_date` | date | Identification document date of expiry (I14Y spelling) | I14Y structure 1.0.0, concept EID_REFERENCE_ID_EXPIRY_DATE 1.0.0 |  |
| `verification_type` | code, I14Y code list concept EID_VERIFICATION_TYPE 1.0.0 | Identity verification process | I14Y structure 1.0.0, concept EID_VERIFICATION_TYPE 1.0.0 |  |
| `verification_organization` | string | Identity verification by | I14Y structure 1.0.0, concept GENERAL_TEXT_MEDIUM 1.0.0 |  |
| `issuing_authority` | string | Issuing authority | I14Y structure 1.0.0, concept GENERAL_TEXT_MEDIUM 1.0.0 |  |
| `issuing_country` | code, I14Y code list concept ST_ISO_3166_ALPHA_2_2024 1.0.0 | Issuing country | I14Y structure 1.0.0, concept ST_ISO_3166_ALPHA_2_2024 1.0.0 |  |
The full attribute list, with labels, types and the I14Y concepts each attribute
conforms to, is the federated schema below.

## Schema and semantic references

- **I14Y**: dataset
  [`urn:vct:ch.admin.bcs.betaid`](https://www.i14y.admin.ch/de/catalog/datasets/urn:vct:ch.admin.bcs.betaid/description),
  published by fedpol. The schema is federated into this repository:
  [`federation/i14y/beta-id/`](../federation/i14y/beta-id/).
- **Credential type** (`vct`): `urn:vct:ch.admin.bcs.betaid`, active since
  2026-06-25. The earlier value `betaid-sdjwt` remains in use during migration,
  so verifier queries list both.
- **Format**: SD-JWT VC under the Swiss Profile. The technical claims `vct`,
  `iss`, `cnf`, `iat` and `status` are not selectively disclosable and are not
  part of the I14Y structure.
- **Naming difference**: I14Y publishes the attribute as `referende_id_expiry_date`;
  the issued credential, per the swiyu cookbook, uses `reference_id_expiry_date`.
  Verifiers should query the name the credential carries. Worth reporting to
  the dataset's I14Y contact.
- **Glossary**: [Beta-ID](https://didas-swiss.github.io/didas-glossary/#term:beta-id).

### Mapping to the EU PID (for information)

The I14Y structure of the Beta-ID is authoritative. The mapping to the EU PID is
for information only: it shows where a verifier that also reads EU PIDs has to
translate. It does not ask the Beta-ID or the e-ID to adopt PID names or values.

State 2026-12-15. Source: the I14Y structure of the Beta-ID (version 1.0.0),
which has the attribute set of the coming e-ID. Compared with: the EU Person
Identification Data (PID) in the SD-JWT VC encoding of the
[PID Rulebook](https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/6d8f7f8422e5bf6c48186005b6835c078f762a67/rulebooks/pid/pid-rulebook.md), version 1.7 of 17 July 2026, section 4.1.1; definitions
from sections 2.2 to 2.5. The method is that of the
[credential template](https://github.com/DIDAS-swiss/use-case-repository/blob/main/credentials/_template.md): matching names do not establish semantic
equivalence.

| Source concept (I14Y) | Comparison concept (EU PID, SD-JWT VC) | Relationship | Transformation | Source reference |
|---|---|---|---|---|
| `family_name` (personOfficialName) | `family_name` | partially equivalent | the Swiss official name against the PID's current last name(s); scope to be checked | PID 2.2, 4.1.1 |
| `given_name` (personFirstName) | `given_name` | partially equivalent | the PID includes middle names; whether the Swiss first names match is to be checked | PID 2.2, 4.1.1 |
| `birth_date` | `birthdate` | different representation | rename only; ISO 8601 date in both | PID 2.2, 4.1.1; OIDC 5.1 |
| `birth_place` (string) | `place_of_birth` (object with `country`, `region`, `locality`) | transformation required | a string must be split into at least one of the three members | PID 2.2, 4.1.1 |
| `nationality` (string, 0..n) | `nationalities` (array of alpha-2 codes) | different representation | collect the values into an array; codes `QU` and `QS` for unknown and none exist only in the PID | PID 2.2, 3.1.3, 4.1.1 |
| `portrait` (base64binary) | `picture` (data URL, JPEG) | transformation required | wrap as a data URL; image format and the quality requirement of ISO/IEC 39794-5 to be checked | PID 2.2, 4.1.1 |
| `sex` (code list DV_SEXE, eCH-0044: 1 male, 2 female, 3 undefined) | `sex` (number: 0 not known, 1 male, 2 female, 3 other, 4 inter, 5 diverse, 6 open, 9 not applicable) | partially equivalent | codes 1 and 2 match; code 3 means *undefined* in the source and *other* in the PID, so it cannot be copied | PID 2.3, 4.1.1; I14Y DV_SEXE |
| `personal_administrative_number` (AHV number) | `personal_administrative_number` | partially equivalent | same claim name; the PID leaves the number scheme to the member state; whether a social insurance number may be disclosed in this role is a legal question | PID 2.3, 4.1.1 |
| `document_number` (Beta-ID number) | `document_number` | equivalent | none | PID 2.5, 4.1.1 |
| `issuance_date` | `date_of_issuance` | different representation | rename only | PID 2.5, 4.1.1 |
| `expiry_date` | `date_of_expiry` | different representation | rename only | PID 2.5, 4.1.1 |
| `issuing_authority` | `issuing_authority` | equivalent | none | PID 2.4, 4.1.1 |
| `issuing_country` | `issuing_country` | equivalent | none | PID 2.4, 4.1.1 |
| `age_over_16`, `age_over_18`, `age_over_65` (string `true`/`false`) | – | no equivalent | the PID Rulebook removed the age attributes in version 1.1 (CIR 2024/2977) | PID change log 1.1 |
| `age_birth_year` | – | no equivalent | as above | PID change log 1.1 |
| `place_of_origin` | – | no equivalent | the Swiss place of origin (Heimatort) is not the place of birth | I14Y |
| `additional_person_info` | – | no equivalent | – | I14Y |
| `reference_id_type`, `referende_id_expiry_date` | – | no equivalent | the identity document the e-ID was issued on | I14Y |
| `verification_type`, `verification_organization` | – | no equivalent | how and by whom the identity was verified | I14Y |
| – | `address.*` (resident address), `birth_family_name`, `birth_given_name`, `email`, `phone_number`, `issuing_jurisdiction` | no equivalent in the source | optional in the PID | PID 2.3, 2.5, 4.1.1 |

Differences for a verifier that reads both:

1. The core identity attributes have a PID counterpart; most need a rename or a
   transformation, not only a copy. The Beta-ID keeps names close to the PID data
   identifiers (`birth_date`, `nationality`, `expiry_date`), not to its SD-JWT VC
   claim names (`birthdate`, `nationalities`, `date_of_expiry`).
2. **`sex` code 3 differs in meaning.** I14Y code 3 (*unbestimmt*, eCH-0044) and PID code 3
   (*other*) are the same number with different meanings. A verifier that reads
   both must map by meaning, not by code.
3. The age attributes, which make the Beta-ID usable for age checks without the
   birth date, have no PID counterpart since PID Rulebook 1.1. Several I14Y
   concepts are named `PID_…` (e.g. `PID_AGE_OVER_18`, `PID_PLACE_OF_ORIGIN`);
   the name does not establish equivalence with the current PID.
4. All attributes except the AHV number have cardinality 0..n in the I14Y
   structure, including `birth_date` and `family_name`. The PID makes
   `family_name`, `given_name`, `birth_date`, `birth_place`, `nationality` and
   `portrait` mandatory (section 2.2).
5. The Beta-ID carries no resident address. Use cases that need an address
   need another credential, such as the [residence confirmation](residence-confirmation.md).

## Supply status

`available` in the swiyu **sandbox** (test environment): anyone can obtain a
Beta-ID from the BCS. There is no production issuance, by design.

## Demand

Not relied on by any use case as evidence. It is the test stand-in for the
[Swiss e-ID](swiss-e-id.md) in pilots of
[vehicle leasing](https://github.com/DIDAS-swiss/use-case-repository/issues/123) and
[motor vehicle claims processing](https://github.com/DIDAS-swiss/use-case-repository/issues/83).

## Sources

- [I14Y dataset urn:vct:ch.admin.bcs.betaid](https://www.i14y.admin.ch/de/catalog/datasets/urn:vct:ch.admin.bcs.betaid/description), retrieved through the public I14Y API on 2026-11-05
- [How to use Beta-ID for my business](https://swiyu-admin-ch.github.io/cookbooks/how-to-use-beta-id/), swiyu cookbook
- [swiyu release note, 2026-06-25](https://swiyu-admin-ch.github.io/2026/06/25/new-versions-released.html): `vct` activation
- [DIDAS Glossary: Beta-ID](https://didas-swiss.github.io/didas-glossary/#term:beta-id)
- [PID Rulebook](https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/6d8f7f8422e5bf6c48186005b6835c078f762a67/rulebooks/pid/pid-rulebook.md), EUDI attestation rulebooks catalog, version 1.7, 17 July 2026 (commit 6d8f7f8), sections 2.2 to 2.5, 3.1.3 and 4.1.1, change log
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims), section 5.1 Standard Claims
- [I14Y concept DV_SEXE 2.0.0](https://www.i14y.admin.ch/de/catalog/concepts/08dae1d6-4aab-d80c-96cc-4400b6cdae38/description), code list retrieved through the public I14Y API on 2026-12-15
