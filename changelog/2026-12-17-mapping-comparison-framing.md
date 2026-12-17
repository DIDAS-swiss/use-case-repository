# 2026-12-17: Mappings name a comparison, not a target

## Changed

- `credentials/beta-id.md`, `credentials/residence-confirmation.md` and
  `credentials/_template.md`: the mapping tables no longer call the EU PID a
  "target concept" and no longer introduce it with "Target:". The column is
  "Comparison concept (EU PID, SD-JWT VC)" and the lead-in reads "Compared
  with:". The rows, relationships and sources are unchanged.
- `credentials/_template.md`, mapping method: states that the Swiss source stays
  authoritative and an EU or other foreign claim set is a comparative reference
  only, never a target the Swiss credential maps towards or takes authority
  from (EDITORIAL_POLICY.md, section 8).
- `EDITORIAL_POLICY.md`, sections 8 and 10: adds the rule that a mapping or
  comparison table names a comparison, not a target; the Swiss source stays
  authoritative and a foreign claim set is a comparative reference only.
- `AGENTS.md`: adds the same rule for automated contributors, so the framing is
  prevented at authoring time rather than caught after the fact.

## Why

Calling the EU PID the "target concept" framed it as the authority a Swiss
credential maps towards. Section 8 of the editorial policy admits EU material as
a comparative reference only and forbids deriving Swiss obligations from it. The
Beta-ID and the residence confirmation stay authoritative in their I14Y
structure; the PID column compares the same facts. A repository-wide check on
17 December 2026 found no other place with this framing.
