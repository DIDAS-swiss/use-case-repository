# 2026-12-21: Residence confirmation, three review points

## Changed

- `credentials/residence-confirmation.md`, new findings 14 to 16:
  - the dataset description promises the duration at an address, but the
    structure holds the arrival date in the municipality (catalogue
    characteristic no. 531), not the date of moving into the dwelling
    (no. 622); no. 531 admits 9999-12-31 for an unknown date;
  - `issuing_municipality` identifies the issuing authority; the structure has
    no attribute for the municipality of residence;
  - `nationality` refers to ISO 3166-1 alpha-2 but describes a three-character
    code; the mapping to the PID now marks this as a source conflict.
- The arrival-date claim names no. 622 and the fictitious date; the profile
  dependencies list the test cases these findings need.
- The OOTS *Proof of domicile* 0.0.1 link no longer resolves (HTTP 404); the
  entry says so instead of linking it.

## Why

The review comment on
[use-case-repository#183](https://github.com/DIDAS-swiss/use-case-repository/issues/183#issuecomment-7731961607)
raised the three points. Each was checked against the BFS *Amtlicher Katalog
der Merkmale* 2026 and the federated I14Y structure before it was taken up.
