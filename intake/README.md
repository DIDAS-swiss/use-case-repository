# Batch intake of use-case candidates

A list of candidates, for example collected in a workshop or commissioned for the
DIDAS working groups, is filed here as one YAML or CSV file. When the file reaches
`main`, the **Intake candidates** workflow opens one *use-case candidate* issue per
entry, in the fields of the use-case form, as if each had been submitted through
it. Each issue is labelled `use-case` and `stage: signal`, gets its ISIC section
and ambition-level labels, and is added to the
[project board](https://github.com/orgs/DIDAS-swiss/projects/6).

From there the normal funnel applies ([GOVERNANCE.md](../GOVERNANCE.md)): a
working group takes a candidate (label `wg: <group>`), details it and drafts the
entry in a pull request.

## File format

One file per batch, `intake/<yyyy-mm>-<short-name>.yml`. Only `title` is
required; everything else can be filled in later by whoever takes the candidate.

```yaml
batch: 2026-11 DIDAS working-group candidates
proposed_by: DIDAS
candidates:
  - title: Vehicle leasing                 # the outcome, not the organisation
    summary: >-                            # situation, decision, what must be proven
      A leasing company identifies a lessee and checks residence,
      creditworthiness and income before concluding the contract.
    sectors: [ISIC-64, ISIC-65]            # ISIC ids from _data/sectors.csv; the first is the primary sector
    ambition_levels: [AL2, AL3]
    working_group: mobility                # optional: a working-group id from _data/working-groups.csv
    actors: Lessee (holder); leasing company (verifier); road traffic office, insurer (issuers)
    credentials: e-ID, residence confirmation, debt enforcement extract, insurance confirmation
    trust_flows: []                        # Trust Flow ids from _data/trust-flows.csv
    ifm_patterns: [due-diligence-onboarding]
    sources: https://…
```

Free-text fields (`summary`, `actors`, `credentials`, `governance`, `demand`,
`sources`) may be as short as a line.

## CSV batches

A batch can also be a CSV file, one candidate per row, with the column names of the
use-case front matter and body: `title`, `title_de`, `title_fr`, `title_it`,
`ambition_levels`, `sectors`, `credentials_reused`, `credentials_new`,
`credentials_excluded`, `related_use_cases` (lists separated by `;`), and
`summary`, `summary_de`, `outcome`, `outcome_de`, `actors`, `process_flow`,
`design_basis`, `credentials`, `legal_basis`, `trust_frameworks`,
`verifier_governance`, `sensitive_attributes`, `relying_parties`,
`indicative_scale`, `value`, `coordination_and_open_questions`,
`coordination_and_open_questions_de`, `sources`, plus `no` and `id` as the
backlog reference. Actors and process steps separated by ` | ` become lists.

Further columns:

| Column | Values |
|---|---|
| `upstream_use_cases` | ids of use cases that must happen first, because they issue a credential this one verifies, separated by `;` |
| `downstream_use_cases` | ids of use cases that reuse a credential this one issues, separated by `;` |
| `variant_of` | id of the use case this one is a variant of: same verifier role and question, another context ([CONTRIBUTING.md](../CONTRIBUTING.md#where-one-use-case-ends)) |
| `proposed_by` | the source of the use case, for example `DIDAS` or another organisation; it fills the form field *Proposed on behalf of* (a batch-wide `proposed_by` in a YAML file does the same for every entry) |
| `verifier` | the relying party whose decision this is, as a role, for example `driving school` |
| `verifier_question` | `identity`, `qualification`, `attestation`, `permission` or `membership` ([CONTRIBUTING.md](../CONTRIBUTING.md#where-one-use-case-ends)) |
| `lighthouse` | `yes` or `selected` sets the label `lighthouse`; `candidate` sets `lighthouse-candidate`; empty leaves the labels alone |
| `lighthouse_basis` | one line on why |
| `lighthouse_decision_record` | for a selection: link to the decision (approver, date, criteria); the comment says when it is missing |
| `review_notes` | points the description has to fix, numbered `(1) … (2) …` |
| `evidence_status` | `hypothesis`, `documented need`, `design`, `prototype`, `pilot` or `production`: how far the evidence for the proposed exchange goes |
| `expected_benefit`, `benefit_basis` | the activity that would change, and whether that is a `hypothesis` (default), `reported` or `measured` |
| `open_question`, `open_question_de` | the one question that holds the use case up; rendered first under *Open questions* |
| `background`, `background_de` | legal and programme context, project-specific dates |
| `missing_terms` | terms the DIDAS Glossary does not define yet, each as `term — meaning`, separated by ` \| `; they become glossary requests (see [CONTRIBUTING.md](../CONTRIBUTING.md#glossary-requests)) |
| `external_refs` | entries in other use-case lists, `<reference> (<status>)`, followed by `[variant]` where the entry describes a variant, separated by `;`, for example `BJ-v41-001 (LAUNCH); FB-EID-E21-044 [variant]`; only lists in `_data/external-sources.csv` |
| `contexts` | ids of consultation instances that take the use case over although its sectors do not match theirs, separated by `;`, for example `bag-alterspruefung-tabak`; an instance created from the [consultation template](https://github.com/DIDAS-swiss/trust-consultation-template) syncs every use case that names its id. The column does not reach the issue |
| `dependencies` | `e-id` or `trust-infrastructure`: links the [dependencies page](../dependencies.md) instead of repeating the shared timing |

Placeholders such as "no official figure" stay in the file but are left out of
the issue.

## What happens

- A candidate whose title matches an existing use-case issue is not opened again.
  The workflow keeps its issue in step with the file instead. It updates the
  title, the description in the form's fields and the lighthouse label. It skips
  a description edited by hand, which it detects by a hidden checksum. It keeps
  one comment with the origin, the suggested working group and the points to
  fix, and one comment with links. Comments are updated, not repeated. The issue's stage, status and other
  labels are left as they are.
- A candidate that is already published in `use-cases/` (same title or id) is
  opened as an **update issue**, labelled `change`, that links the entry so the
  backlog version can be compared and merged into it.
- Unknown sector, trust-flow or pattern ids are reported in the workflow log and
  left out; the candidate is still created.
- A candidate without `working_group` gets a *Suggested working group*: the group
  responsible for its primary sector under the
  [assignment table](https://didas-swiss.github.io/use-case-repository/working-groups.html)
  (Pharma before Industry & Manufacturing for `ISIC-21`). The group still takes
  it by adding its label.
- Files whose names start with `_`, and this README, are ignored.

## Editorial reviews

Relations (`related_use_cases`, `upstream_use_cases`, `downstream_use_cases`,
`variant_of`)
may name a use case in any batch file, staged files whose names start with `_`
included. An id may appear in only one batch file.

`intake/reviews/` holds editorial reviews of the backlog; they are not batches,
and no issue is opened from them.

- `<date>-review.csv`: one row per use case: `id`, `issue`, `review_date`,
  `disposition` (Retain, Revise, Split, Merge, Park), `finding`,
  `proposed_scope`, `verification_status`, `primary_checks`, `merge_into`,
  `changes` and `translation`.
- `<date>-scopes.csv`: the separate scopes proposed for a split: `scope_id`,
  `parent_id`, `parent_issue`, `title`, `summary`, `relationship`, `status`.

The intake adds the latest review to each issue's comment, marked as a
recommendation. It closes, opens and merges nothing.

## Checking a run before it happens

A push to `main` that touches `intake/` runs the intake live. To see what it
would do first, without writing anything to GitHub:

```sh
python3 scripts/intake.py --reconcile --write /tmp/intake-plan
```

It reads the existing use-case issues (GET requests only, optionally with
`GITHUB_TOKEN`; `--issues FILE` reads a saved JSON list instead) and matches
them by short id. It writes `plan.json`. For each issue, the plan says whether
its title, body, lighthouse label, comment and links comment would change, and
shows the current and new body side by side. A description edited by hand is reported and left as it
is. `--with-comments` (or `--comments DIR` with saved `<number>.json` files)
also compares the comments. `--dry-run` only renders the batches and does not
look at existing issues.
