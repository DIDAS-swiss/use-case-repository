---
title: Contributing
---

# Contributing

You do not need to write an entry to contribute. A *Use-case candidate* or
*Credential need* issue is a complete contribution, and a curator will help
structure it. This guide is for anyone who opens the pull request.

## Language and editorial policy

All text in this repository follows [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md):
entries, templates, issue forms, issues, pull requests, comments and text that
scripts generate. The policy is common to the DIDAS repositories. This guide
sets the structure of an entry; the policy sets the language, the handling of
normative statements and the separation of Swiss and EU material. Where this
guide is more specific, for example on the body headings or on sources, both
apply.

`python3 scripts/editorial_check.py --changed origin/main` lists the patterns
from the policy that can be found mechanically (listed expressions, contrasts,
em dashes, `ß`, American spellings) in the files a branch changes. A finding is
a prompt for review: names, quotations and identifiers keep their original
spelling. The *Editorial check* workflow runs the same check on each pull
request and reports without failing. Tools and automated workflows follow
[AGENTS.md](AGENTS.md), which refers to the same rules.

## The form is the structure

Every use case starts as an issue in the fields of the
[use-case form](https://github.com/DIDAS-swiss/use-case-repository/issues/new?template=use-case-candidate.yml),
whether someone fills in the form or a batch in [`intake/`](intake/README.md)
files it. Everything after builds on those fields:

- **Links**: the issue gets one comment linking what its fields name: the
  credentials described here, I14Y datasets, trust flows, patterns, DIDAS
  Glossary terms and related, upstream and downstream use cases
  (`scripts/issue_links.py`).
- **Entry**: the label `drafting` turns the fields into `use-cases/<id>.md` in a
  pull request (`scripts/draft_entry.py`).

The form asks first for the six things a signal needs: the **use case** (one
decision), a **summary** of up to 70 words, the **actors**, the **facts to
prove**, the **demand and value** (measured, reported or a hypothesis) and the
**evidence status** with its **sources**. It then asks for *Proposed on behalf
of*: the **source of the use case**. This is the organisation the use case
comes from, for example DIDAS, a member organisation, an authority or a
company. The field stays empty for an individual. The backlog page publishes
it as the source and can filter by it; the use case's page also shows it. Catalogue choices, flows and
credentials follow under *Details* and can be added by a curator or the working
group later.

All scripts read the form through `scripts/use_case_form.py`. When a label
changes, the earlier label goes into its `LEGACY_LABELS`, so issues written
with the earlier form still parse; `tests/` checks bodies of both versions.

Choice fields are dynamic: sectors, trust flows, patterns, I14Y datasets,
glossary terms and the credentials described in `credentials/` are written into
the form from their lists (`scripts/build_issue_form.py`). Use cases are named by
id, from the [list of use-case ids](https://didas-swiss.github.io/use-case-repository/use-case-ids.html).

## Glossary requests

A use case that needs a term the [DIDAS Glossary](https://didas-swiss.github.io/didas-glossary/)
does not define lists it in the form field *Terms missing from the DIDAS
Glossary*, one per line, with what it means in this use case:

```
mandate — the authority a principal gives an agent to act for them
```

The *Glossary requests* workflow (`scripts/glossary_requests.py`) then:

- skips a term the glossary already defines, under its name or an alias;
- opens one `[Term] …` issue per term in the glossary, in the shape of the
  glossary's own *New term* form and with its labels, or reuses the one that
  is there; several use cases asking for the same term share one issue;
- keeps one comment on the glossary issue listing the use cases that need the
  term, and one comment on each use-case issue saying where each of its terms
  stands: requested, defined, or closed as not planned.

It runs when a use-case issue is opened, edited, closed or reopened, after
every intake run, weekly, and by hand (*Actions* → *Glossary requests*). It
never closes, reopens or deletes an issue; the glossary decides about the term
as it does for any proposal.

**One-time setup.** The workflow writes to the glossary with the existing
`PROJECT_TOKEN` (see [PROJECT.md](PROJECT.md)), extended once:

1. GitHub → *Settings* → *Developer settings* → *Personal access tokens* →
   *Fine-grained tokens* → the token stored as `PROJECT_TOKEN` → *Edit*.
2. *Repository access*: add `didas-glossary` to the selected repositories.
3. *Repository permissions* → *Issues*: **Read and write**. A fine-grained
   token's repository permissions apply to every selected repository, so this
   also lets the token write issues in `use-case-repository`.
4. *Update*. The token value does not change, so the secret stays as it is.

To keep the two apart instead, create a separate token with only
`didas-glossary` and *Issues: Read and write*, and store it as the secret
`GLOSSARY_TOKEN`; the workflow uses it in preference to `PROJECT_TOKEN`.

Issues and comments in the glossary appear under the account that owns the
token. Without either secret the workflow only warns.

## Two kinds of entry

| | Use case | Credential |
|---|---|---|
| Folder | `use-cases/` | `credentials/` |
| Template | [`use-cases/_template.md`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/use-cases/_template.md) | [`credentials/_template.md`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/credentials/_template.md) |
| Answers | What must be proven, by whom, with which credentials, under which rules | What a credential attests, who could issue it, and whether anyone does yet |
| Index | [`use-cases/README.md`](use-cases/README.md) | [`credentials/README.md`](credentials/README.md) |

A use case lists the credentials it relies on by their `id`. A credential lists
the use cases that rely on it in `used_by`. Keep both sides in step in the same
pull request.

## Where one use case ends

**Same verifier role and same verifier question = one use case.** A different
context of the same decision, for example four kinds of contract signed with a
QES, is a variant inside the entry, not a new entry. An entry whose verifiers
ask different questions is a candidate for a split.

Where a variant already exists as its own use case, it names the use case it is
a variant of in `variant_of`. The use-case page of each shows the link, and the
boundary check accepts the pair. Whether the variant stays separate or becomes
part of the other use case is a curator decision.

The verifier question says what the verifier needs to know:

| `verifier_question` | Question | Typical claims |
|---|---|---|
| `identity` | Who are you? | e-ID, re-identification |
| `qualification` | What are you capable of? | diploma, driving licence, professional licence |
| `attestation` | Is this claim true? | age threshold, vaccination, residence, bank confirmation |
| `permission` | Are you allowed to do or receive something? | ticket, voucher, access card, vehicle registration |
| `membership` | Are you part of a group? | employee card, club membership, student status |

The question set is adapted from the BJ e-ID team's credential use case
classification. The list lives in
[`_data/verifier-questions.csv`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/_data/verifier-questions.csv);
the issue form's dropdown is generated from it.

Both fields are optional at `signal` and required from `candidate` on. Existing
entries and issues are not backfilled; curators fill the fields during the
editorial follow-up.

## File names and ids

- The file name is the `id` plus `.md`, in lowercase kebab case and in English:
  `motor-vehicle-claims-processing.md`.
- Name a use case after the **outcome**, not the organisation:
  `vehicle-leasing`, not `acme-leasing-onboarding`.
- Name a credential after **what it attests**, not the paper document it
  replaces, where the two differ.

## Front matter

Each file opens with YAML front matter. GitHub renders it as a table at the top of
the page. [VISION.md](VISION.md) describes it as the part a future Catalog
would import, so keep the field names exactly as in the template. Keep values flat (text, or a list of text); the
detail belongs in the body.

### Use case

| Field | Required | Values |
|---|---|---|
| `id` | yes | same as the file name |
| `title` | yes | short English title |
| `title_de`, `title_fr`, `title_it` | no | the title in the other working languages |
| `stage` | yes | `signal` · `candidate` · `qualified` · `active` · `maintained` · `deprecated` |
| `ambition_levels` | yes | one or more of `AL1`, `AL2`, `AL3` |
| `sectors` | yes | ISIC Rev. 5 ids from [`_data/sectors.csv`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/_data/sectors.csv), for example `ISIC-65`, `ISIC-84`. See *Sectors* below |
| `domain_steward` | yes | a name from [STEWARDS.md](STEWARDS.md), or `vacant` |
| `proposed_by` | yes | person or organisation |
| `intake_issue` | no | issue number of the candidate |
| `credentials_reused` | no | credential ids taken over from another use case or from an existing issuer |
| `credentials_new` | no | credential ids this use case newly requires |
| `claims_needed` | no | the claims the verifier needs, as `<credential-id>#<claim-id>`, for example `beta-id#age_over_18`; a combination across credentials is several items. Each credential must be in `credentials_reused` or `credentials_new`, each claim id in that credential's `claims` |
| `related_use_cases` | no | use-case ids, for relations with no sequence |
| `upstream_use_cases` | no | use-case ids that must happen first, because they issue a credential this use case verifies |
| `downstream_use_cases` | no | use-case ids that reuse a credential this use case issues |
| `variant_of` | no | the use-case id this one is a variant of: same verifier role and same verifier question, another context. See *Where one use case ends* |
| `lighthouse` | no | `selected`, `candidate` or empty; see [GOVERNANCE.md](GOVERNANCE.md#lighthouses) |
| `lighthouse_basis` | with `lighthouse` | one line on why, for example "DIDAS selection" or "meets 5 of 6 criteria" |
| `verifier` | from `candidate` on (optional at `signal`) | the relying party whose decision this is, as a role, for example `retailer` or `driving school`; one value |
| `verifier_question` | from `candidate` on (optional at `signal`) | `identity` · `qualification` · `attestation` · `permission` · `membership`; one value. See *Where one use case ends* |
| `trust_flows` | no | Trust Flow ids, `<sector>/<family>/<flow>`, from [`_data/trust-flows.csv`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/_data/trust-flows.csv). See *Anchors* below |
| `ifm_patterns` | no | Industry Function Graph pattern ids from [`_data/ifm-patterns.csv`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/_data/ifm-patterns.csv) |
| `implementations` | no | `"<url> (<how far: demo, sandbox, pilot, production>)"`, one per implementation |
| `external_refs` | no | entries that describe the use case in other lists, `"<reference> (<status at the source>)"`, for example `"BJ-v41-001 (LAUNCH)"`; followed by `[variant]` where the entry describes a variant of the use case, for example `"FB-EID-E21-001 [variant]"`. Only lists in [`_data/external-sources.csv`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/_data/external-sources.csv), whose owners agreed to be named; *Check data* rejects other references. One reference may appear on several use cases |
| `contexts` | no | ids of consultation instances that take the use case over although its sectors do not match theirs, for example `bag-alterspruefung-tabak`. An instance created from the [consultation template](https://github.com/DIDAS-swiss/trust-consultation-template) syncs every use case that names its id |
| `glossary_terms` | no | DIDAS Glossary term ids from [`_data/glossary-terms.csv`](https://github.com/DIDAS-swiss/use-case-repository/blob/main/_data/glossary-terms.csv), for example `issuer`, `verifier`; linked on the entry page |
| `created`, `updated` | yes | `YYYY-MM-DD` |

### Credential

| Field | Required | Values |
|---|---|---|
| `id`, `title` | yes | as above |
| `title_de`, `title_fr`, `title_it` | no | as above |
| `stage` | yes | as above |
| `supply` | yes | `available` (issued in production) · `emerging` (announced, piloted or in build) · `missing` (no known issuer) |
| `schema_status` | yes | `i14y` (published on I14Y, at any registration status) · `emerging` (a schema exists or is in preparation elsewhere: a pilot, eCH, a sector repository) · `none` |
| `ambition_level` | yes | `AL1`, `AL2` or `AL3` |
| `likely_issuer` | yes | the organisation or kind of organisation with the mandate or the data |
| `issuer_type` | yes | `federal` · `cantonal` · `municipal` · `sectoral` · `private` |
| `vct_values` | on swiyu | the credential types (`vct`) as the swiyu Trust Registry knows them; the weekly sync reads the verification queries and the protected issuance authorisations for them |
| `credential_issuer` | no | `url`: the issuer's credential issuer URL (OpenID4VCI), https; `source`: where the issuer publishes it. Only from a source the issuer publishes. With it, the sync reads the Credential Issuer Metadata and the Type Metadata it points to (`vct_metadata_uri`, `schema_uri`, OCA bundle) |
| `i14y_dataset` | where published | the I14Y dataset identifier, usually the credential type (`vct`), for example `urn:vct:ch.admin.bcs.betaid` |
| `i14y_id` | where published | the dataset's I14Y id (a uuid, the `id` in the I14Y API). With it, the schema is federated (see *Credentials on I14Y* below) |
| `schema_refs` | no | further links: eCH standards, sectoral schemas, specifications. **Never** invent an identifier |
| `claims` | no | the credential's claim ids, snake_case, one per row of «Claims (indicative)» (its first column); where the credential is on I14Y, the schema's attribute names |
| `used_by` | yes | use-case ids |
| `demand_issues` | no | `credential-need` issue numbers |
| `created`, `updated` | yes | `YYYY-MM-DD` |

### Claims

A claim is one attribute of the credential: one data element with a defined
type. The «Claims» table of a credential has the columns *Claim*, *Type*,
*Description*, *Source* and *Needed by*.

- **One value of one type.** A date, a time, a number, an amount with its
  currency, a boolean, a string with a stated format, a code from a named code
  list, or a binary object such as an image. A structured value or a list is one
  claim only where a cited schema defines its structure, for example the I14Y
  type `dwellingAddressType` or the `driving_privileges` element of ISO/IEC
  18013-5.
- **Not a claim:** two facts in one row ("date and place", "name and
  identifier"), an alternative ("plate or vehicle identification"), a free-text
  summary, description or assessment, or a whole document.
- **From a source.** Each claim comes from the issuer's published schema, an
  I14Y dataset, an eCH or other standard, or the law that defines the document,
  with the field number where the source numbers its fields. Where no source
  defines the data elements, the table stays empty and the entry says so; the
  facts the use cases need are then described in *What it attests*, and no
  claim is invented to fill the table.
- **Its own description.** One line about this claim alone, not copied from a
  group of claims.

## Anchors

A use case links the existing DIDAS work and external sources that concern it.
Set these fields where the item exists:

| Anchor | Field | Source |
|---|---|---|
| Trust flows that model the use case or a step of it | `trust_flows` | [DIDAS Trust Flow Diagram Repository](https://github.com/DIDAS-swiss/Trust-Flow-Diagram-Repository) |
| The sector-neutral pattern it realises | `ifm_patterns` | [DIDAS Industry Function Graph](https://github.com/DIDAS-swiss/industry-function-graph) |
| The credentials it relies on, and their schemas | `credentials_*` and, on each credential, `schema_status` and `i14y_dataset` | [I14Y](https://www.i14y.admin.ch/) or, for emerging schemas, wherever they live |
| Running code, pilots, deployments | `implementations` | anywhere |
| Sectors | `sectors` | ISIC Rev. 5 via the Industry Function Graph |

The lists the ids come from are copies kept current by the **Sync federated
sources** workflow (`scripts/i14y_sync.py`, `scripts/sources_sync.py`), which
also rebuilds the choice lists in the issue forms (`scripts/build_issue_form.py`).
Never edit `_data/` or the generated option lists by hand. If a flow or pattern
is missing, add it in its own repository first; the next sync brings it here.

The site shows each use case's anchors at the end of its page, and the
[Anchors page](https://didas-swiss.github.io/use-case-repository/anchors.html)
turns them around: for each trust flow, pattern and I14Y credential dataset, the
use cases that point to it. One without a use case is a candidate for one.

## Credentials on I14Y

I14Y is the reference for credential schemas. Wherever a credential is
published there, its entry points to I14Y and nowhere else for the schema:

1. Find the dataset on [I14Y](https://www.i14y.admin.ch/de/catalog/datasets),
   usually under its credential type, for example `urn:vct:ch.admin.bcs.betaid`.
2. Set `i14y_dataset` and `i14y_id` in the credential's front matter, and link the
   dataset under *Schema and semantic references*.
3. The **Sync federated sources** workflow then federates the schema into
   `federation/i14y/<credential-id>/`: the dataset record, the structure as
   SHACL (Turtle and JSON-LD), a compact attribute list and a rendered table,
   which the site shows on the credential's page. To do it locally, run
   `python3 scripts/i14y_sync.py` (standard library only).
4. In use cases and indexes, reference the credential's I14Y dataset next to the
   credential, as the existing entries do.

Files under `federation/i14y/` and `_includes/i14y/` are generated: never edit
them by hand. Where a credential has no I14Y dataset, write "Not published on
I14Y (checked YYYY-MM-DD)", so the next reader knows someone looked.

## Sectors

Sectors use **ISIC Rev. 5**, exactly as the
[DIDAS Industry Function Graph](https://github.com/DIDAS-swiss/industry-function-graph)
does, so a use case here and a use case pattern there can be joined on the same
code.

- Use the graph's ids: `ISIC-L` for a section, `ISIC-65` for a division,
  `ISIC-6512` for a class. Divisions and classes drop the section letter,
  because letters moved between ISIC revisions while the numbers held.
- Pick the most specific level that is on the list. A section is fine where no
  division fits.
- List every sector the use case **applies to**, which can be broader than where
  it has been piloted.
- The list in `_data/sectors.csv` is a copy of the graph's `data/sectors.csv`.
  If a code is missing, propose it in the graph first, then refresh the copy here.
  Do not add codes only here.
- The same use case in two sectors stays one entry with two sector codes.

NOGA, the Swiss classification of economic activities, takes its sections and
divisions from ISIC, its groups and classes from NACE, and adds a fifth level of
its own ([BFS, NOGA FAQ](https://statistik.admin.ch/de/daten-statistiken-verstehen/nomenklaturen/noga/faq-noga)).
The ISIC division number therefore matches the NOGA division. The current
version is NOGA 2025, which the BFS introduces in its statistics from 2026
([BFS, NOGA](https://statistik.admin.ch/de/daten-statistiken-verstehen/nomenklaturen/noga)).

## The body

Use the headings in the template, in that order, so every entry reads the same
way. The core headings (Summary, Facts to prove, Actors and roles, Demand and
value, Evidence status, Credentials, Sources) stay even when empty and say "Not
yet known", so that the gaps are visible. Other headings
are left out when there is nothing to say.

Write for the decision:

- Start with who decides what and the facts they need; legal and programme
  history goes under Background.
- One decision per entry; link related steps instead of repeating the journey.
- Name the activity that would change instead of "faster" or "tamper-proof", and
  say whether a benefit is measured, reported or a hypothesis.
- Keep "proposed" and "could" where an issuer or verifier has not confirmed.
- Keep identity, authentication, signature, authority and entitlement apart,
  and integrity apart from truth, completeness, freshness and legal title.
- Do not require a wallet where a register query, an API, a signed document or an
  existing login already meets the need; say what the credential adds.
- Shared e-ID timing is on the [dependencies page](dependencies.md), not in
  each entry.

## Sources and facts

- Cite a source for legal bases, issuer mandates and supply status. A link is enough.
- Do not mark a credential `available` without a public reference to the issuer
  or the deployment.
- Statements from illustrative material, such as pre-study mockups, are labelled as
  illustrative until confirmed.
- Use the vocabulary of the [DIDAS Glossary](https://didas-swiss.github.io/didas-glossary/).
  Link a term the first time it appears:
  `[issuer](https://didas-swiss.github.io/didas-glossary/#term:issuer)`.

## Checklist for a pull request

- [ ] Front matter fields match the template
- [ ] Index row added or updated (`use-cases/README.md`, `credentials/README.md`)
- [ ] Cross-references kept in step (`credentials_*` ↔ `used_by`)
- [ ] Anchors set where they exist: `trust_flows`, `ifm_patterns`, `implementations`, and `schema_status` on each credential
- [ ] Sources given for legal bases and supply status
- [ ] Changelog entry in `changelog/`
- [ ] `Closes #N` for the intake issue
- [ ] Text reviewed against [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md), section 13
