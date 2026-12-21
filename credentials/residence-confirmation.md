---
id: residence-confirmation
title: Residence confirmation
title_de: Wohnsitzbestätigung
title_fr: Attestation de domicile
title_it: Attestazione di domicilio
stage: signal
supply: emerging
schema_status: i14y
ambition_level: AL2
likely_issuer: Municipal residents' registration office (Einwohnerkontrolle)
issuer_type: municipal
i14y_dataset: urn:vct:ch.egovernment.residency-permit-simple
i14y_id: 49ad2ad8-6792-4902-bc0c-c2c3b41fb909
schema_refs: [https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/6d8f7f8422e5bf6c48186005b6835c078f762a67/rulebooks/pid/pid-rulebook.md, https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims]
claims: [dwelling_address, move_data.arrival_date]
used_by: []
demand_issues: [183]
created: 2026-10-30
updated: 2026-12-21
---

# Residence confirmation

## What it attests

The registered residence of a person in a municipality, including the
registered dwelling address and the date of arrival in that municipality.

The credential is intended as a digital equivalent of the municipal residence
confirmation. Registered residence, legal domicile, household membership and
immigration status are distinct facts and may require separate evidence.

## Issuer and mandate

The competent municipal authority attests residence information from the
residents' register, under cantonal and municipal law. The residents'
registration office (Einwohnerkontrolle) keeps the register.

A cantonal or shared issuance service may issue credentials on behalf of the
competent authority, where a mandate exists. Three roles are to be kept apart:
the authoritative data source (the residents' register), the legally competent
authority, and the technical issuer. Which of them signs the credential is open.

## Claims (indicative)

| Claim | Type | Description | Source | Needed by |
|---|---|---|---|---|
| `dwelling_address` | structured, I14Y type `dwellingAddressType` | Registered dwelling address: street, house number, postcode, locality; building and dwelling identifiers (EGID, EWID) where known | I14Y structure 1.0.0 | vehicle leasing (address check) |
| `move_data.arrival_date` | date | Date of arrival in the registering municipality (I14Y concept *residenceArrivalDate*, characteristic no. 531 of the official catalogue for register harmonisation). It is not the date of moving into the current dwelling (characteristic no. 622, *Umzugsdatum*, which the structure does not contain); for persons registered since birth it is the date of birth. Where the real arrival date is unknown, the catalogue admits the fictitious date 9999-12-31 | I14Y structure 1.0.0, concept residenceArrivalDate 1.0.0 | not confirmed: vehicle leasing (#123) documents an address check, no need for the arrival date |
The claim ids are the attribute paths of the I14Y schema below.

## Schema and semantic references

Published on I14Y as **Einfache Wohnsitzbestätigung**, dataset
[`urn:vct:ch.egovernment.residency-permit-simple`](https://www.i14y.admin.ch/de/catalog/datasets/urn:vct:ch.egovernment.residency-permit-simple/description),
published by Digital Public Services Switzerland (DVS), registration status
*Candidate*. The schema is federated into this repository:
[`federation/i14y/residence-confirmation/`](../federation/i14y/residence-confirmation/).

I14Y publishes a candidate data structure for the municipal residence
confirmation. The pre-study's mockup used the illustrative identifier
`ch.schema.residence.simple.v1`. Whether the dataset identifier
`urn:vct:ch.egovernment.residency-permit-simple` is used as the SD-JWT VC type
identifier (`vct`), which credential encoding applies, and which issuance and
verification rules apply, is to be confirmed. A dataset identifier on I14Y is
not yet a specified credential profile.

### Why international semantic interoperability matters

Facts:

- Switzerland is not legally obliged to adopt the eIDAS Regulation. Given its
  close economic and social ties with most EU member states, it has an interest
  in designing its electronic identity system to be interoperable with that of
  the EU ([Botschaft 23.073](https://www.fedlex.admin.ch/eli/fga/2023/2842/de), section 3).
- BGEID Art. 32 allows the Federal Council to conclude international treaties to
  facilitate the use of the Swiss E-ID, its legal recognition abroad and the
  recognition of foreign E-IDs in Switzerland. The message names mutual
  recognition, in particular with the EU, as the aim.
- The message requires the ordinance to ensure the interoperability of all
  communicating systems and to set data formats and interfaces precisely. BGEID
  Art. 33 lit. a and b assign the format of electronic proofs and the standards
  and protocols to the Federal Council.
- In the EU, the same facts are already defined twice: as address claims of the
  PID (table below) and as the evidence type *Proof of domicile* of the
  Once-Only Technical System (see Sources).

Assessment:

- A relying party that accepts residence evidence from Swiss and EU wallets, for
  example a bank onboarding clients who live in Switzerland and in the EU
  ([digital bank onboarding](https://github.com/DIDAS-swiss/use-case-repository/issues/49)),
  needs one mapping per differing schema. Matching names and structures remove
  that work on the verifier side.
- A signature proves origin, not meaning. Recognition under a treaty is only
  usable if the receiving side can read the attributes without a bilateral
  mapping table.
- Names are cheapest to change while the structure has status *Candidate*. Once
  credentials are issued in production, every change needs a new version and
  verifiers must support both.

Open questions:

- BGEID Art. 32 names the E-ID. Whether a treaty would also cover other
  electronic proofs such as the residence confirmation is open.
- Which international claim set DVS should align to (PID, OOTS *Proof of
  domicile* or both) is open.

### Mapping method

A mapping distinguishes five relationships: equivalent, partially equivalent
(same fact, different scope or representation), different representation only,
transformation required, and no equivalent. Matching attribute names do not
establish semantic equivalence. Each row names the source definition and the
version of the comparison specification; datatype, cardinality and value constraints
are those of the federated I14Y structure and of the comparison specification.

### Mapping to international claim sets

State 2026-12-15. Source: the I14Y structure (version 1.0.0). Compared with: the EU
Person Identification Data (PID) in the SD-JWT VC encoding of the
[PID Rulebook](https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/6d8f7f8422e5bf6c48186005b6835c078f762a67/rulebooks/pid/pid-rulebook.md), version 1.7 of 17 July 2026, section 4.1.1, which takes
most names from the standard claims of
[OpenID Connect Core 1.0, section 5.1](https://openid.net/specs/openid-connect-core-1_0.html#AddressClaim).
The PID is an identity credential, not a residence confirmation; the table
compares only the same facts.

| Source concept (I14Y) | Comparison concept (EU PID, SD-JWT VC) | Relationship | Transformation | Source reference |
|---|---|---|---|---|
| `dwelling_address.street` | `address.street_address` | partially equivalent | OIDC allows house number and further address lines in `street_address`; a composition rule is needed | OIDC 5.1.1; PID 4.1.1 |
| `dwelling_address.house_number` | `address.house_number` | equivalent | none | PID 4.1.1 (extension of OIDC `address`) |
| `dwelling_address.zip_code` | `address.postal_code` | equivalent | none | OIDC 5.1.1 |
| `dwelling_address.locality` | `address.locality` | equivalent | none | OIDC 5.1.1 |
| – | `address.country` | no equivalent in the source | the source implies Switzerland; set `CH` | OIDC 5.1.1 |
| `dwelling_address.EGID`, `dwelling_address.EWID` | – | no equivalent | – | I14Y concepts EGID, EWID |
| `issuing_municipality.municipality_id`, `.municipality_name` | – | no equivalent | – | I14Y |
| `move_data.arrival_date` | – | no equivalent | – | I14Y concept residenceArrivalDate |
| `move_data.departure_date`, `.comesFrom`, `.goes_to` | – | no equivalent | – | I14Y |
| `person_Information.official_name` | `family_name` | partially equivalent | the Swiss official name against the PID's current last name(s); scope to be checked | PID 2.2, 4.1.1 |
| `person_Information.first_name` | `given_name` | partially equivalent | the PID includes middle names; whether `first_name` holds all first names is to be checked | PID 2.2, 4.1.1 |
| `person_Information.date_of_birth` | `birthdate` | equivalent | ISO 8601 date in both | OIDC 5.1; PID 4.1.1 |
| `person_Information.place_of_origin` | – | no equivalent | the Swiss place of origin (Heimatort) is not the place of birth (`place_of_birth`) | I14Y concept placeOfOriginName |
| `person_Information.nationality` | `nationalities` | partially equivalent, source conflict | the I14Y property refers to the code list ISO 3166-1 alpha-2 but describes a three-character country code (finding 16); scalar to array, so the reverse mapping loses all but one nationality | PID 3.1.3 and 4.1.1 |
| `simple_Proof_Of_Residence.issuing_date` | `date_of_issuance` | equivalent | none | PID 4.1.1 |
| `simple_Proof_Of_Residence.issuing_authority` | `issuing_authority` | partially equivalent | the PID value is the authority that issued the PID, or a country code; here the municipal authority that issued the confirmation | PID 2.4, 4.1.1 |

Findings:

1. The dataset declares no conformity with an external standard: in the record
   of the I14Y API `conformsTo` is empty, in the Linked Data record it names only
   the dataset's own structure. This does not mean that no standardised concepts
   are used: 15 attributes refer to I14Y concepts, several of them defined by the
   official catalogue of characteristics for register harmonisation. Of these,
   only the nationality code list (`ST_ISO_3166_ALPHA_2_2024`) follows an
   international standard (ISO 3166-1 alpha-2).
2. Attribute names mix snake_case and camelCase (`person_Information`,
   `simple_Proof_Of_Residence`, `comesFrom` next to `goes_to`). SD-JWT VC sets no
   naming convention for application-specific claims. The PID and OpenID Connect
   use snake_case; DIDAS recommends it as a convention, not as a conformity
   requirement.
3. The type identifier uses the URN namespace `vct`, which is not in the
   [IANA register of URN namespaces](https://www.iana.org/assignments/urn-namespaces/urn-namespaces.xhtml)
   (checked 2026-12-15). The
   [SD-JWT VC draft 28](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-sd-jwt-vc-28)
   requires `vct` to be a collision-resistant name (RFC 7515, section 2). The
   registration of the namespace and the collision resistance of the identifier
   are separate questions; the missing registration alone does not show
   non-conformity with SD-JWT VC. The draft is not yet an RFC.
4. **Risk of confusion.** The identifier contains "residency-permit", the
   content is a residence confirmation of the municipality (title on I14Y:
   *Einfache Wohnsitzbestätigung*). In Swiss federal usage, "residence permit"
   is the migration permit for foreign nationals (permit B, *Aufenthaltsbewilligung*),
   issued under migration law by the canton (SEM). That is a different document,
   with a different issuer and a different verifier question: the residence
   confirmation attests where a person is registered, a residence permit attests
   a foreign national's right to stay. The backlog already holds a separate
   *Residence permit credential* ([cross-border residence-status check](https://github.com/DIDAS-swiss/use-case-repository/issues/29))
   and an *S permit (Ausweis S) credential* ([protection status S](https://github.com/DIDAS-swiss/use-case-repository/issues/53)).
   A verifier who selects a credential type by its `vct` can request the wrong
   credential, and a wallet or a catalogue that shows the identifier rather than
   the title can mislead the holder. Whether DVS will change the identifier
   before the structure leaves status *Candidate* is open.
5. The I14Y structure does not state which attributes are selectively
   disclosable. For a general data schema this is not a defect; for a credential
   profile it is a gap (see *Credential profile dependencies*).
6. The dataset record declares the languages German, French, Italian and
   English, but title and description exist only in German.
7. The record is published (`publicationLevel`: Public) with the access right
   *Restricted*; it lists no documentation, landing page or distribution.
8. I14Y publishes version 1.0.0 in two forms whose property names differ. The
   structure export of the I14Y API uses
   `dwelling_address`, `issuing_municipality`, `move_data`, `person_Information`,
   `simple_Proof_Of_Residence` and `issuing_date`. The Linked Data form on
   `register.ld.admin.ch` uses `dwellingAddress`, `issuingMunicipality`,
   `moveData`, `personInformation`, `simpleProofOfResidence` and `issue_date`
   (identifier `issueance_date`); `comesFrom` has the identifier `comes_from`.
   Which names an issuer uses in the credential is open. The table above uses the
   names of the API export. Both forms are federated in this repository
   (`structure.ttl` and `structure-lindas.nt`); `scripts/i14y_sync.py` lists the
   differing paths in the schema section below at every sync.
9. In the Linked Data form, nine `rdfs:comment` texts tagged as German
   (`@de`) are in French, e.g. for `issue_date`: "Date de délivrance de
   l'attestation".
10. The structure's comments on `EGID` and `EWID` both read "gesamtschweizerisch
    eindeutige Identifikationsnummer". The referenced I14Y concept EWID says that
    only the combination of EGID and EWID identifies a dwelling uniquely
    throughout Switzerland; the EWID is assigned within the building.
11. `place_of_origin` has the cardinality 1..100, so it is mandatory. The
    referenced concept (catalogue characteristic no. 42) covers persons of Swiss
    nationality only. How the structure applies to foreign residents is open.
12. A mapping to the Swiss standards eCH-0010 (postal address), eCH-0011 (person
    data) and to the Federal Register of Buildings and Dwellings (GWR) is missing.
    It is to be examined in addition to the international mapping.
13. Data protection: EGID, EWID, nationality, place of origin and the previous
    and next places of residence (`comesFrom`, `goes_to`) are to be assessed for
    their necessity in each use case.
14. **Duration at the address.** The dataset description says the confirmation
    states how long a person has lived in the municipality at a particular
    address. The structure holds the arrival date in the municipality
    (`move_data.arrival_date`, catalogue characteristic no. 531), not the date
    of moving into the current dwelling (no. 622, *Umzugsdatum*), which the
    catalogue keeps apart for a move within the municipality. For no. 531 the
    catalogue admits the fictitious date 9999-12-31 where the real arrival date
    is unknown. The structure can therefore not attest the duration at the
    address as described. A verifier who needs the date from which the current
    address applies needs a field defined for it, with its provenance.
15. **Municipality of residence.** `issuing_municipality.municipality_id` is
    described as the identifier of the issuing authority, and
    `municipality_name` as derived from it. The structure has no attribute for
    the municipality of residence. Reading it from the issuing municipality
    needs a profile rule that ties the issuer to the competent residents'
    register, also where a cantonal or shared service issues on the
    municipality's behalf. The postal locality of `dwelling_address` is not a
    municipality either; it would need its own mapping.
16. **Nationality encoding.** `person_Information.nationality` refers to the
    code list `ST_ISO_3166_ALPHA_2_2024` (ISO 3166-1 alpha-2, two letters), but
    its description reads "Code pays à 3 caractères". Which code list applies is
    to be confirmed with DVS before any conversion is defined. The attribute is
    optional (0..1) and scalar: it cannot hold several nationalities, and a
    profile has to keep apart a missing value, an unknown nationality and
    statelessness.

The EU Once-Only Technical System published a data model *Proof of domicile*
(release 0.0.1), based on the public documents of Regulation (EU) 2016/1191 and on
the INSPIRE address representation. The published address of release 0.0.1 no
longer resolves (HTTP 404, checked 2026-12-21), so its properties cannot be
checked here. A mapping is open; it is a comparison only (EDITORIAL_POLICY.md,
section 8).

### Credential profile dependencies

The following need a specification, or a reference to an existing profile,
before the structure can be used as a credential:

- credential type identifier and namespace governance
- authoritative attribute definitions and encoding
- issuer authorisation and trust resolution
- subject identification and holder binding
- selective disclosure
- issuance date, validity period and verifier-specific freshness
- status, revocation and reissuance after a change of registered residence
- schema versioning and compatibility
- conformance requirements and test cases, including a move within the
  municipality, an unknown arrival date (9999-12-31), issuance by a service on
  behalf of the municipality, several nationalities, unknown nationality and
  statelessness (findings 14 to 16)

## Supply status

`emerging`: a schema is published on I14Y (status *Candidate*), but no production
issuance is confirmed in this repository yet. The pre-study's illustrative
mapping shows it with a cantonal issuer.

## Demand

Demand signal: [#183](https://github.com/DIDAS-swiss/use-case-repository/issues/183)
(`credential-need`), filed by DIDAS from automated mapping suggestions. Each
use case below is to be verified and confirmed with a comment on #183.

A demand signal names the fact the relying party needs, the minimum data to
establish it, the freshness required and the accepted sources of evidence.
Requirements derived from automated mapping remain unconfirmed until the relying
party validates them or an authoritative source documents them.

| Use case | Fact needed | Limits of the residence confirmation |
|---|---|---|
| [GA Familia or Duo](https://github.com/DIDAS-swiss/use-case-repository/issues/107) | The listed persons live in the same household; confirmed by the residents' office, at most 30 days old | The same address does not prove the same household |
| [Vehicle leasing](https://github.com/DIDAS-swiss/use-case-repository/issues/123) | The applicant lives at the declared address | A need for the arrival date is not documented |
| [Digital bank onboarding](https://github.com/DIDAS-swiss/use-case-repository/issues/49) | Residential address | Registered address, an address verified by the bank and legal domicile are different facts |
| [Bank re-KYC](https://github.com/DIDAS-swiss/use-case-repository/issues/91) | Address compared with the bank's records | As for onboarding |
| [KYC update and KYC credential](https://github.com/DIDAS-swiss/use-case-repository/issues/104) | Current address | As for onboarding |
| [Insurance application](https://github.com/DIDAS-swiss/use-case-repository/issues/74) | Applicant's address | |
| [Childcare voucher](https://github.com/DIDAS-swiss/use-case-repository/issues/26) | Residence in the deciding municipality | |
| [Local-resident tariff](https://github.com/DIDAS-swiss/use-case-repository/issues/79) | Residence in a shareholder municipality | Not sufficient alone: full tax liability there is also required |
| [Benefit-eligibility check](https://github.com/DIDAS-swiss/use-case-repository/issues/19) | Residence in the competent municipality | |
| [Protection status S](https://github.com/DIDAS-swiss/use-case-repository/issues/53) | Assignment to a canton or municipality | Residence and the official assignment to a canton or municipality are different facts |

Use cases in which the residence confirmation is an output, not a demand:

- [Moving: prove tenancy when registering a new residence](https://github.com/DIDAS-swiss/use-case-repository/issues/84):
  the municipality could issue the confirmation as a result of the registration;
  it is not evidence required beforehand.
- [Residence evidence for an external check](https://github.com/DIDAS-swiss/use-case-repository/issues/41):
  the issuer side.

## Sources

- [Pre-Study: Swiss Ecosystem Discovery Catalog](https://www.amministrazionedigitalesvizzera.ch/application/files/8317/8999/7309/Pre-Study_Swiss_Ecosystem_Discovery_Catalog_DPSS_June_2026.pdf), DPSS iSVC / Accelerate.swiss, June 2026
- [I14Y dataset urn:vct:ch.egovernment.residency-permit-simple](https://www.i14y.admin.ch/de/catalog/datasets/urn:vct:ch.egovernment.residency-permit-simple/description), retrieved through the public I14Y API on 2026-11-05 and 2026-12-15
- [PID Rulebook](https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/6d8f7f8422e5bf6c48186005b6835c078f762a67/rulebooks/pid/pid-rulebook.md), EUDI attestation rulebooks catalog, version 1.7, 17 July 2026 (commit 6d8f7f8)
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims), section 5.1 Standard Claims and 5.1.1 Address Claim
- [SD-JWT-based Verifiable Credentials, draft-ietf-oauth-sd-jwt-vc-28](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-sd-jwt-vc-28), 30 November 2026
- [I14Y Linked Data: structure of urn:vct:ch.egovernment.residency-permit-simple](https://register.ld.admin.ch/i14y/dataset/urn:vct:ch.egovernment.residency-permit-simple/structure), LINDAS, retrieved 2026-12-15
- [Bundesgesetz über den elektronischen Identitätsnachweis und andere elektronische Nachweise (BGEID)](https://www.fedlex.admin.ch/eli/fga/2025/20/de), BBl 2025 20, Art. 32 and 33
- [Botschaft zum Bundesgesetz über den elektronischen Identitätsnachweis und andere elektronische Nachweise (23.073)](https://www.fedlex.admin.ch/eli/fga/2023/2842/de), 22 November 2023, sections 3 and 7.2 and the comments on Art. 31 and 32 of the draft
- [Residence permit (B permit), EU/EFTA nationals](https://www.sem.admin.ch/sem/en/home/themen/aufenthalt/eu_efta/ausweis_b_eu_efta.html), State Secretariat for Migration SEM, retrieved 2026-12-15
- OOTS data model Proof of domicile 0.0.1, formerly at `https://data-models-oots-tdd-8b6791fd33fcb1f29c7d6ad9c6173ba55d28c0a5f9.pages.code.europa.eu/Evidence/ProofOfDomicile/releases/0.0.1/index.html`; HTTP 404 on 2026-12-21
- I14Y concepts [residenceArrivalDate](https://www.i14y.admin.ch/de/catalog/concepts/394d39ea-7922-43d2-9a06-3a23c85dd174/description), [EWID](https://www.i14y.admin.ch/de/catalog/concepts/08da6fdd-4701-50a2-8fd7-29137b5cb91f/description) and [placeOfOriginName](https://www.i14y.admin.ch/de/catalog/concepts/61397a31-cfae-4e8a-bc8b-44227ea4f6cc/description), retrieved through the public I14Y API on 2026-12-15
- [eCH-0010 Datenstandard Postadresse für natürliche Personen, Firmen, Organisationen und Behörden](https://www.ech.ch/de/ech/ech-0010), version 8.1.0
- [eCH-0011 Datenstandard Personendaten](https://www.ech.ch/de/ech/ech-0011), version 9.0.0
- [Amtlicher Katalog der Merkmale, Harmonisierung amtlicher Personenregister](https://dam-api.bfs.admin.ch/hub/api/dam/assets/36757411/master), Federal Statistical Office, 2026, characteristics no. 531 *Zuzugsdatum* and no. 622 *Umzugsdatum*
