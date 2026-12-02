# 2026-12-02: Residence confirmation claims follow the I14Y attribute names

## Changed

- `credentials/residence-confirmation.md`: claim `dwellingAddress` is now
  `dwelling_address`, the attribute name of the I14Y dataset
  `urn:vct:ch.egovernment.residency-permit-simple`. The description names EGID
  and EWID, which the I14Y revision of December 2026 made optional (0..1).
  `arrival_date` is unchanged; its path reads `move_data/arrival_date`.
- No use case referenced `residence-confirmation#dwellingAddress`.
