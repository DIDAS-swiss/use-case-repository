# Instructions for automated contributors

This file is for tools and automated workflows that write to this repository.
People follow the same rules through [CONTRIBUTING.md](CONTRIBUTING.md).

## Read first

- [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md): language and editorial rules for
  all text, common to the DIDAS repositories.
- [CONTRIBUTING.md](CONTRIBUTING.md): structure of entries, front matter,
  anchors, sources.
- [GOVERNANCE.md](GOVERNANCE.md): lifecycle stages, roles and review.
- [intake/README.md](intake/README.md): how intake batches become issues.

## Rules

1. Apply EDITORIAL_POLICY.md to every contribution: files, generated text,
   commit messages, issues, pull requests and comments. Review the text against
   section 13 of the policy before submitting it.
2. Do not refer to the tool or model that produced a contribution in its text
   (policy, section 12).
3. Keep corrections of wording and changes of technical, semantic, legal or
   normative meaning in separate pull requests (policy, section 14).
4. Keep identifiers, names, quotations and machine-readable values as they are,
   including the option values of the issue forms, which
   `scripts/use_case_form.py` parses.
5. Do not present a proposal as a DIDAS position (policy, section 12).
6. In a credential or semantic mapping, the Swiss source (Swiss legislation, an
   official swiyu specification, a Swiss Profile, or the Swiss data structure
   cited, such as the I14Y structure) is authoritative. Name a European or other
   foreign claim set as a comparison, never as the target or the authority the
   Swiss credential maps towards (policy, sections 8 and 10).
7. A credential claim is one data element with a defined type, taken from a
   source: the issuer's schema, I14Y, a standard or the law that defines the
   document. Never write a bundle of facts, an alternative or a free-text
   summary as a claim, and never invent claims where no source defines them;
   leave the table empty and say so (CONTRIBUTING.md, *Claims*).
8. Do not merge or approve pull requests. Curators decide (GOVERNANCE.md).
9. A merge to `main` that touches `intake/` runs the intake live and changes
   issues. Before proposing such a change, run
   `python3 scripts/intake.py --reconcile --write DIR` and report the plan in
   the pull request.

## Checks before a pull request

```sh
python3 scripts/check_data.py
python3 -m unittest discover -s tests
python3 scripts/editorial_check.py --changed origin/main
```

After a change to `_data/` or the issue forms, regenerate the choice lists with
`python3 scripts/build_issue_form.py`.
