# Governance

This document defines how use cases and credential entries enter the repository,
mature and leave it. It adapts the governance model of the
[Ecosystem Discovery Catalog pre-study](VISION.md) (§7–§8) to a community
repository, and follows the intake model of the
[DIDAS Glossary](https://github.com/DIDAS-swiss/didas-glossary/blob/main/GOVERNANCE.md).

## Principles

1. **Issues are intake, the pull request is the governance artefact, merge to
   `main` is publication.** Every decision is recorded in issue and PR history.
2. **Low threshold to enter, stronger controls to advance.** Anyone can propose a
   use case or signal a need. Moving an entry up the lifecycle needs evidence and
   a named approver (pre-study §8.8, §9.2).
3. **Reference, don't duplicate.** Schemas, trust-registry entries and legal texts
   stay with their authoritative source. Entries link to them (pre-study §8.6).
   Credential schemas published on I14Y are federated, not copied by hand: a
   workflow caches them and brings any upstream change in as a pull request,
   so they are never updated silently. This is the federation the pre-study
   proposes for schema metadata (§6.1).
4. **The use case is the anchor.** Trust flows, Industry Function Graph patterns,
   I14Y credential datasets and implementations are maintained in their own
   places. Each use case here links to the ones that apply to it, and the
   [Anchors page](https://didas-swiss.github.io/use-case-repository/anchors.html)
   shows which of them still lack a use case.
5. **Use-case and schema lifecycles are separate.** This repository tracks how use
   cases mature. Schemas mature in I14Y, eCH or sectoral repositories, and an
   entry only records where they stand (pre-study §9.3).

## Lifecycle stages

Every use case and credential entry carries one `stage`, mirrored by a
`stage:` label on its issue. These are the stages of pre-study §8.10:

| Stage | Meaning | Criteria to reach it | Who approves |
|---|---|---|---|
| `signal` | A proposed use case or credential need has been submitted | Submitted through an issue form and accepted by triage | Catalog curator |
| `candidate` | Reviewed for clarity, completeness and duplication | All required fields filled; no duplicate entry; sources given | Catalog curator |
| `qualified` | Demand, governance context, semantic alignment and implementation relevance are clear enough to act on | At least one named relying party or issuer; legal basis or governance framework named; each credential mapped to a supply status | Domain steward (within a domain), or catalog curator (cross-domain) |
| `active` | Used in one or more pilot or operational contexts | A public reference to the pilot or deployment | Domain steward |
| `maintained` | Maintained in a recognised external pathway, such as I14Y, eCH or a sectoral body, and referenced from here | Link to the external home | Domain steward, or the standards authority where normative |
| `deprecated` | Visible for traceability but no longer recommended | Reason and successor, if any, recorded in the entry | Domain steward or catalog curator |

Transitions are judged on demonstrated demand, mandate fit, implementation
readiness, semantic consistency, governance clarity and reuse potential
(pre-study §8.10). A transition is a pull request that changes `stage`, states
which criteria are met and links the evidence.

## Roles

These are the pre-study's participation roles (§7.2), scaled to a repository.

| Role | In this repository | Pre-study equivalent |
|---|---|---|
| **Community participant** | Anyone with a GitHub account. Opens issues, comments, and adds 👍 to show demand | Community Participant |
| **Ecosystem contributor** | Someone who opens pull requests on behalf of an identified organisation (named in the entry) | Ecosystem Contributor |
| **Domain steward** | Recognised responsibility for a sector or policy domain. Approves stage transitions for that domain's entries. Listed in [STEWARDS.md](STEWARDS.md) | Domain Steward |
| **Catalog curator** (`@DIDAS-swiss/use-case-curators`) | Triages intake, checks quality and duplicates, keeps entries coherent across domains, and acts as provisional domain steward where none is named | Catalog Curator |
| **Data steward** | Not a role in this repository. Semantic stewardship stays with I14Y, eCH and sectoral bodies. Entries point to them | Data Steward |
| **Standards authority** | External (eCH, I14Y bodies, DPSS or a sectoral body). Its decisions are referenced, never made here | Standards Authority |

Where no domain steward is recognised for a sector, the catalog curator holds
provisional stewardship until one is confirmed (pre-study §7.3).

## Workflow A: use-case candidates

1. **Intake**: the proposer files a *Use-case candidate* issue (label `use-case`,
   `stage: signal`).
2. **Triage** within two weeks: a curator checks scope (does verifiable data play a
   role?), looks for duplicates, checks `verifier` and `verifier_question` (a match
   with an existing entry is a duplicate or a variant, see
   [CONTRIBUTING.md](CONTRIBUTING.md#where-one-use-case-ends)), checks the ISIC sector labels the form applied and adds
   ambition-level labels (`AL2`, `AL3`). The curator may also apply `needs-work`, `duplicate` or
   `out-of-scope`, with reasons.
3. **Drafting**: adding the label `drafting` to the issue opens a pull request
   with `use-cases/<id>.md`,
   written from the issue's form fields by the *Draft entry* workflow
   (`scripts/draft_entry.py`). The pull request does not close the issue. The
   proposer, a curator or the working group refines the draft in it; credentials
   or use cases named in the issue but not described yet stay in the body text
   until they are.
4. **Review**: one curator approval merges a `signal` or `candidate` entry. Later
   stages need the approver named in the stage table above.
5. **Publication**: the merge publishes the entry. A changelog entry is part of the
   same pull request.

## Working groups

DIDAS working groups take candidates and develop them into entries.

- **Batch intake**: a list of candidates, for example commissioned for the working
  groups, is filed as one file in [`intake/`](intake/README.md). The *Intake
  candidates* workflow opens one candidate issue per entry, labelled
  `intake-batch`, and puts them on the [project board](PROJECT.md) by sector.
- **Active and open groups**: active today are the sector groups Mobility,
  Banking, Education, Health and Public Sector (eGov), and the horizontal group
  Technology. Governance & Standards and Adoption (horizontal) and the other
  sector groups are open: planned, not set up yet. `status` in
  `_data/working-groups.csv` records which; the intake suggests only active
  groups.
- **Horizontal groups** hold no sectors. They take a candidate when its open work
  is about their topic, alongside or instead of the sector group.
- **Groups by sector**: each sector working group is responsible for one or more ISIC
  sectors. The assignment is one table,
  [`_data/working-group-sectors.csv`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/_data/working-group-sectors.csv),
  one row per group and sector code, shown in both directions on the
  [Working groups page](https://didas-swiss.github.io/use-case-repository/working-groups.html).
  Rules: a code belongs to at most one group; the most specific assignment wins
  (a division over its section, a class over its division); a code without an
  assignment inherits the group of the nearest broader code. *Check data*
  enforces them on every change, and assignment changes are pull requests that
  curators review. A batch candidate without a group names the group responsible
  for its primary sector as a suggestion.
- **Taking a candidate**: a working group adds its `wg: <group>` label and assigns
  a member, and moves the item to *Drafting*. The groups are listed in
  [`_data/working-groups.csv`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/_data/working-groups.csv); *Sync labels* creates
  their labels.
- **Detailing it**: the group fills in actors, credentials, governance and anchors
  in the issue, then drafts the entry as in Workflow A. Stage transitions follow
  the [lifecycle](#lifecycle-stages); a working group can act as domain steward for
  its sector once it is listed in [STEWARDS.md](STEWARDS.md).

## Lighthouses

A lighthouse is a use case that shows what the ecosystem can do and that others
can repeat. The criteria:

1. Visible, broad reach: many verifiers; reuse across sectors and cantons.
2. Benefit for both administration and business.
3. Builds on a building block and makes it repeatable: trust infrastructure as
   protocol, organisation identity and powers of attorney, governance of
   credentials, data minimisation.
4. Authoritative issuer confirmed; credential available or announced.
5. Feasible within about 12 months.
6. Internationally interoperable.

Anyone can **propose** a lighthouse in the use-case form. A **candidate** meets
most criteria (label `lighthouse-candidate`, front matter `lighthouse:
candidate`). **Selection** (label `lighthouse`, `lighthouse: selected`) is a
decision of DIDAS, together with the Federal Office of Justice (BJ) for cases
from its agenda. The form does not offer selection. A curator records it with the
label and a **decision record** (`lighthouse_decision_record` in the batch or the
entry). The record links to the decision and names the approver, the date and the
criteria assessed. `lighthouse_basis` summarises why, in one line. A selection recorded
before decision records were kept (backlog v2, 9 November 2026) stays as it is;
its issue comment says that the record is still to be linked. Being a lighthouse
does not change an entry's lifecycle stage.

## Upstream and downstream use cases

Use case A is **upstream** of B when A issues a credential that B verifies, for
example a residence confirmation, a debt enforcement extract, a driving licence
or an insurance confirmation; B is then **downstream** of A. The relation needs
an actual credential that A issues and B verifies, for example the learner
permit before the driving licence. A similar earlier business transaction is not
enough: a driver making a motor claim need not have leased the car, so leasing
is *related* to claims, not upstream of them. Where the issuing use case is not
itself an entry or candidate (the e-ID), no relation is recorded. Relations with no
sequence stay in `related_use_cases`. *Check data* warns when two entries
disagree about a relation.

Use case A is a **variant** of B (`variant_of: B`) when both have the same
verifier role and the same verifier question and differ only in context, for
example the age check at a tobacco kiosk (`tobacco-age-kiosk`) and at the sale of
restricted goods in general (`age-pos-alcohol-tobacco`). Curators decide
whether A stays a use case of its own or becomes part of B.

## Evidence status and editorial reviews

A use case's **evidence status** says how far the evidence for the proposed
exchange goes: `hypothesis`, `documented need`, `design`, `prototype`, `pilot` or
`production`. It is separate from the lifecycle stage: a use case can have a
working prototype and still be a `signal`, and publishing an entry does not make
it qualified, endorsed or ready for production. A hypothesis is a valid way to
file a signal, as long as it is marked as one.

An **editorial review** of the backlog is recorded in `intake/reviews/`: one row
per use case with the recommendation (retain, revise, split, merge or park), the
finding and how far its evidence was checked, and the separate scopes it proposes
for a split. The intake adds the review to the issue's comment. A recommendation
is not a decision: it does not close, open or merge issues, and it does not
change stages, working groups or lighthouse selections. Splits, merges and
parking are decided by the working group or a curator, issue by issue.

Curators review the text of a pull request against
[EDITORIAL_POLICY.md](EDITORIAL_POLICY.md) before merging. Editorial corrections
and changes that alter technical, semantic, legal or normative meaning go in
separate pull requests, so that a change of meaning is reviewed as one
(policy, section 14).

Shared dependencies, such as the timing of the state e-ID, are kept once on the
[dependencies page](dependencies.md).

## Workflow B: credential needs and supply signals

1. **Intake**: anyone files a *Credential need / supply signal* issue. A workflow
   labels it `credential-need` or `credential-supply` from the form's answer.
2. **Visibility**: the issue is the signal. It appears on the gap board (open
   `credential-need` issues) as soon as it is filed, with no approval needed (pre-study §7.1:
   demand signals are accepted automatically and only quality-checked).
3. **Aggregation**: a curator links the issue to the use cases it affects and to
   its credential file, creating the file with `supply: missing` if needed.
   Others add 👍 or comment to strengthen the signal.
4. **Matching**: when a potential issuer responds, through a comment or a
   `credential-supply` issue, the curator links both sides and updates the
   credential file's `likely_issuer`.
5. **Closing**: the issue closes when the credential becomes `available`, with a
   reference to the issuer's trust-registry entry or schema, or when it is
   rejected or superseded.

## Labels

| Label | Use |
|---|---|
| `use-case` | Use-case candidate or change |
| `credential-need` / `credential-supply` | Demand or supply signal (the gap board) |
| `stage: signal` … `stage: deprecated` | Lifecycle stage of the entry the issue concerns |
| `AL1`, `AL2`, `AL3` | Ambition level |
| `ISIC A` … `ISIC V` | Sector, as ISIC Rev. 5 section. Applied automatically from the sectors chosen in the issue form |
| `needs-work`, `duplicate`, `out-of-scope` | Triage outcomes |
| `cross-domain` | Spans more than one domain, so the curator approves |
| `wg: …` | Taken by a DIDAS working group |
| `intake-batch` | Filed through a batch in `intake/` |
| `drafting` | Opens a pull request with the entry drafted from the issue's form fields |
| `lighthouse` | Selected as a lighthouse use case (see [Lighthouses](#lighthouses)); the project's Lighthouse field shows *Lighthouse* |
| `lighthouse-candidate` | Lighthouse candidate: meets most of the criteria; the Lighthouse field shows *Candidate* |

## Escalation

When ownership of a cross-domain use case or a stage transition is contested,
the curator mediates first. If that does not resolve it, the question goes to a
GitHub Discussion or the DIDAS community call, and the decision and its rationale
are recorded in the issue. This mirrors pre-study §7.3, with the DIDAS community
in place of the orchestrator secretariat.

## Neutrality

No organisation's contribution, sponsorship or membership buys editorial influence
over entries, stages or the gap board (pre-study §8.7).

## Repository settings (admin checklist)

These are configured in GitHub settings, not in files:

- Branch protection on `main`: require a pull request and code-owner review.
- Create the `use-case-curators` team and grant it write access.
- Run the **Sync labels** workflow once from the Actions tab. It creates the labels
  listed above. The **Label credential signals** workflow then sorts credential
  issues into `credential-need` and `credential-supply`.
- Enable GitHub Discussions for escalation.
- **Project board** ([PROJECT.md](PROJECT.md)), the entry point that shows every
  item's place in Workflows A and B: store a token with project rights as the
  repository secret `PROJECT_TOKEN`, run *Sync project board* once, create the
  views, and make the board public.
- *Settings → Actions → General*: allow GitHub Actions to create pull requests,
  so the **Sync federated sources** workflow can propose updates.
- Pages: *Settings → Pages → Build and deployment*, source **Deploy from a
  branch**, branch `main`, folder `/ (root)`. The site then rebuilds on every
  merge to `main`.
