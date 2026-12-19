# 2026-12-19: Claims are typed data elements from a source

## Changed

- `CONTRIBUTING.md`, new section *Claims*: a claim is one data element with a
  defined type, taken from a source (issuer schema, I14Y, a standard or the law
  that defines the document). Bundles of facts, alternatives, free-text
  summaries and whole documents are not claims. Where no source defines the
  data elements, the table stays empty and the entry says so.
- `credentials/_template.md`: the «Claims» table has the columns Claim, Type,
  Description, Source and Needed by.
- `EDITORIAL_POLICY.md`, section 10, and `AGENTS.md`, rule 7: the same rule.
- Claims tables rebuilt from their sources:
  - `learner-permit-elfa`, `digital-driving-licence`: the issuer's published
    JSON Schemas and Type Metadata (read 2026-12-19). The driving licence
    entry now lists the issuer's 22 claims instead of 7 that were not in its schema.
  - `beta-id`, `swiss-e-id`, `residence-confirmation`: type and source per
    attribute from the I14Y structures, coded attributes with their code list.
  - `immunization-record`: types and code systems from the showcase definition.
  - `accident-report`: fields of the FEDRO accident recording form UAP 2018 and
    the ISUV annex. The free-text account and the sketch are not claims.
  - `vehicle-registration`: data elements named in IVZV Annex 1 and VVV Annex
    1 A Ziff. 3. No published field list of the document itself was found.
  - `motor-vehicle-liability-insurance-confirmation`: the data fields of VVV
    Annex 1 A Ziff. 1 and 2.
  - `debt-enforcement-extract`: elements of the eSchKG 2.2.01 debt record
    message (`DrType`) and Weisung Nr. 4; `schema_status` is now `emerging`.
  - `salary-employment-confirmation`: elements of Swissdec ELM 6.0.1 and the
    salary certificate (form 11). No source defines an income band.
  - `repair-assessment`: no source found; the table is empty.

## Why

Several entries listed bundles such as "date and place", "parties and
vehicles" or "summary of what happened" as claims. These are not attributes:
they have no type, cannot be disclosed selectively and do not match any
schema. No published use case referred to the replaced claim ids.
