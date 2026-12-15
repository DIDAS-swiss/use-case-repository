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
schema_refs: [https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/main/rulebooks/pid/pid-rulebook.md, https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims]
claims: [dwelling_address, arrival_date]
used_by: []
demand_issues: [183]
created: 2026-10-30
updated: 2026-12-15
---

# Residence confirmation

## What it attests

That a person is registered as resident at an address in a municipality, and since when. It replaces the paper residence confirmation.

## Issuer and mandate

The municipal residents' registration office keeps the residents' register. Depending on the canton, a cantonal platform may issue on its behalf.

## Claims (indicative)

| Claim | Description | Needed by |
|---|---|---|
| `dwelling_address` | Current address: street, house number, postcode, locality; building and dwelling identifiers (EGID, EWID) where known (I14Y attribute dwelling_address, type dwellingAddressType) | vehicle leasing |
| `arrival_date` | Date of moving in (I14Y move_data/arrival_date) | vehicle leasing |

The attribute names in brackets are those of the I14Y schema below.

## Schema and semantic references

Published on I14Y as **Einfache Wohnsitzbestätigung**, dataset
[`urn:vct:ch.egovernment.residency-permit-simple`](https://www.i14y.admin.ch/de/catalog/datasets/urn:vct:ch.egovernment.residency-permit-simple/description),
published by Digital Public Services Switzerland (DVS), registration status
*Candidate*. The schema is federated into this repository:
[`federation/i14y/residence-confirmation/`](../federation/i14y/residence-confirmation/).

The pre-study's mockup used the illustrative identifier `ch.schema.residence.simple.v1`;
the published credential type (`vct`) is `urn:vct:ch.egovernment.residency-permit-simple`.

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

### Mapping to international claim sets

State 2026-12-15. Left: the I14Y structure (version 1.0.0). Right: the claim
names of the EU Person Identification Data (PID) in the SD-JWT VC encoding of the
[PID Rulebook](https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/main/rulebooks/pid/pid-rulebook.md)
(version 1.6, 1 July 2026), which takes most names from the standard claims of
[OpenID Connect Core 1.0, section 5.1](https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims).
The PID is an identity credential, not a residence confirmation; the table
compares only the names of the same data. "–" means: no counterpart.

| I14Y attribute | PID claim (SD-JWT VC) | Note |
|---|---|---|
| `dwelling_address.street` | `address.street_address` | OIDC |
| `dwelling_address.house_number` | `address.house_number` | extension of `address` in the PID Rulebook |
| `dwelling_address.zip_code` | `address.postal_code` | OIDC |
| `dwelling_address.locality` | `address.locality` | OIDC |
| – | `address.country` | the I14Y structure has no country |
| `dwelling_address.EGID`, `dwelling_address.EWID` | – | Swiss building and dwelling register |
| `issuing_municipality.municipality_id`, `.municipality_name` | – | Swiss municipality number |
| `move_data.arrival_date`, `.departure_date`, `.comesFrom`, `.goes_to` | – | |
| `person_Information.official_name` | `family_name` | OIDC |
| `person_Information.first_name` | `given_name` | OIDC |
| `person_Information.date_of_birth` | `birthdate` | OIDC |
| `person_Information.place_of_origin` | – | Swiss place of origin (Heimatort), 1..100; not the place of birth (`place_of_birth`) |
| `person_Information.nationality` (one ISO 3166 alpha-2 code) | `nationalities` (array of alpha-2 codes) | |
| `simple_Proof_Of_Residence.issuing_date` | `date_of_issuance` | |
| `simple_Proof_Of_Residence.issuing_authority` | `issuing_authority` | |

Findings:

1. The dataset declares no conformity with an external standard: in the record
   of the I14Y API `conformsTo` is empty, in the Linked Data record it names only
   the dataset's own structure. 15 attributes refer to I14Y concepts; of these,
   only the nationality code list (`ST_ISO_3166_ALPHA_2_2024`) follows an
   international standard (ISO 3166-1 alpha-2).
2. Attribute names mix snake_case and camelCase (`person_Information`,
   `simple_Proof_Of_Residence`, `comesFrom` next to `goes_to`). SD-JWT VC, the PID
   and OpenID Connect use snake_case.
3. The type identifier uses the URN namespace `vct`, which is not in the
   [IANA register of URN namespaces](https://www.iana.org/assignments/urn-namespaces/urn-namespaces.xhtml)
   (checked 2026-12-15). The
   [SD-JWT VC draft 25](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-sd-jwt-vc-25)
   requires a collision-resistant name (RFC 7515, section 2) for `vct`. The draft
   is not yet an RFC.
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
   disclosable. Vehicle leasing needs only `dwelling_address` and
   `move_data.arrival_date`.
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

The EU Once-Only Technical System has a data model
[*Proof of domicile*](https://data-models-oots-tdd-8b6791fd33fcb1f29c7d6ad9c6173ba55d28c0a5f9.pages.code.europa.eu/Evidence/ProofOfDomicile/releases/0.0.1/index.html)
(release 0.0.1), based on the public documents of Regulation (EU) 2016/1191 and on
the INSPIRE address representation. A mapping of its properties is open.

## Supply status

`emerging`: a schema is published on I14Y (status *Candidate*), but no production
issuance is confirmed in this repository yet. The pre-study's illustrative
mapping shows it with a cantonal issuer.

## Demand

Demand signal: [#183](https://github.com/DIDAS-swiss/use-case-repository/issues/183)
(`credential-need`), filed by DIDAS from automated mapping suggestions. Each
use case below is to be verified and confirmed with a comment on #183.

| Use case | What it needs the confirmation for |
|---|---|
| [Moving: prove tenancy when registering a new residence](https://github.com/DIDAS-swiss/use-case-repository/issues/84) | Issued by the new municipality after registration |
| [GA Familia or Duo](https://github.com/DIDAS-swiss/use-case-repository/issues/107) | Household members, confirmed by the residents' office, at most 30 days old |
| [Residence evidence for an external check](https://github.com/DIDAS-swiss/use-case-repository/issues/41) | Issuer side |
| [Vehicle leasing](https://github.com/DIDAS-swiss/use-case-repository/issues/123) | Address and arrival date |
| [Digital bank onboarding](https://github.com/DIDAS-swiss/use-case-repository/issues/49) | Residential address |
| [Bank re-KYC](https://github.com/DIDAS-swiss/use-case-repository/issues/91) | Address compared with the bank's records |
| [KYC update and KYC credential](https://github.com/DIDAS-swiss/use-case-repository/issues/104) | Current address |
| [Insurance application](https://github.com/DIDAS-swiss/use-case-repository/issues/74) | Applicant's address |
| [Childcare voucher](https://github.com/DIDAS-swiss/use-case-repository/issues/26) | Residence in the deciding municipality |
| [Local-resident tariff](https://github.com/DIDAS-swiss/use-case-repository/issues/79) | Residence; not sufficient alone, tax liability is also required |
| [Benefit-eligibility check](https://github.com/DIDAS-swiss/use-case-repository/issues/19) | Residence in the competent municipality |
| [Protection status S](https://github.com/DIDAS-swiss/use-case-repository/issues/53) | Assignment to a canton or municipality |

## Sources

- [Pre-Study: Swiss Ecosystem Discovery Catalog](https://www.amministrazionedigitalesvizzera.ch/application/files/8317/8999/7309/Pre-Study_Swiss_Ecosystem_Discovery_Catalog_DPSS_June_2026.pdf), DPSS iSVC / Accelerate.swiss, June 2026
- [I14Y dataset urn:vct:ch.egovernment.residency-permit-simple](https://www.i14y.admin.ch/de/catalog/datasets/urn:vct:ch.egovernment.residency-permit-simple/description), retrieved through the public I14Y API on 2026-11-05 and 2026-12-15
- [PID Rulebook](https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/main/rulebooks/pid/pid-rulebook.md), EUDI attestation rulebooks catalog, version 1.6, 1 July 2026
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims), section 5.1 Standard Claims
- [SD-JWT-based Verifiable Credentials, draft-ietf-oauth-sd-jwt-vc-25](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-sd-jwt-vc-25), November 2026
- [I14Y Linked Data: structure of urn:vct:ch.egovernment.residency-permit-simple](https://register.ld.admin.ch/i14y/dataset/urn:vct:ch.egovernment.residency-permit-simple/structure), LINDAS, retrieved 2026-12-15
- [Bundesgesetz über den elektronischen Identitätsnachweis und andere elektronische Nachweise (BGEID)](https://www.fedlex.admin.ch/eli/fga/2025/20/de), BBl 2025 20, Art. 32 and 33
- [Botschaft zum Bundesgesetz über den elektronischen Identitätsnachweis und andere elektronische Nachweise (23.073)](https://www.fedlex.admin.ch/eli/fga/2023/2842/de), 22 November 2023, sections 3 and 7.2 and the comments on Art. 31 and 32 of the draft
- [Residence permit (B permit), EU/EFTA nationals](https://www.sem.admin.ch/sem/en/home/themen/aufenthalt/eu_efta/ausweis_b_eu_efta.html), State Secretariat for Migration SEM, retrieved 2026-12-15
- [OOTS data model Proof of domicile 0.0.1](https://data-models-oots-tdd-8b6791fd33fcb1f29c7d6ad9c6173ba55d28c0a5f9.pages.code.europa.eu/Evidence/ProofOfDomicile/releases/0.0.1/index.html)
