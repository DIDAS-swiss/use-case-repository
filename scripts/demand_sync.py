#!/usr/bin/env python3
"""Count, per credential, the open use cases that rely on it.

The gap board in credentials/README.md and the column "Needed by (candidates)"
were kept by hand and drifted: a credential that a use case had moved to the
excluded list, or that a narrowed use case no longer presents, was still
counted. The count now comes from the use-case issues themselves.

A use case counts for a credential only when its issue lists the credential as
reused or new: under "Credentials described in this repository", or on the
**Reused** or **New** line of "Credentials needed". Excluded credentials are on
neither, so they can not count as demand. A slug on those lines that names no
credential entry (most name credentials not yet described here) is counted in
the output but not listed.

Only open issues labelled `use-case` count. The script rewrites, in
credentials/README.md:

- the last column of the gap board, and drops a row whose count is 0;
- the column "Needed by (candidates)" of "All credentials", where it holds a
  number.

A credential that is not available, has demand and has no gap board row is reported, not added: its
supply and likely issuer belong in the row and are written by hand.

Run from the repository root:  python3 scripts/demand_sync.py [--check]
Needs `gh` (GitHub CLI) or a GITHUB_TOKEN for the REST API.
"""

import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "credentials" / "README.md"
REPO = os.environ.get("GITHUB_REPOSITORY", "DIDAS-swiss/use-case-repository")
ISSUE_URL = f"https://github.com/{REPO}/issues/"
SECTION = "### Credentials described in this repository"
ENTRIES = {p.stem for p in (ROOT / "credentials").glob("*.md")
           if p.stem not in ("README", "_template")}


def fetch_issues():
    """Open issues labelled use-case, as (number, body, short id)."""
    out, page = [], 1
    while True:
        path = f"repos/{REPO}/issues?state=open&labels=use-case&per_page=100&page={page}"
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req = urllib.request.Request("https://api.github.com/" + path, headers={
                "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                batch = json.load(r)
        else:
            batch = json.loads(subprocess.run(["gh", "api", path], check=True,
                                              capture_output=True, text=True).stdout)
        out += [i for i in batch if "pull_request" not in i]
        if len(batch) < 100:
            return out
        page += 1


def section(body, heading):
    """The text under a `### heading` of an issue-form body, or ''."""
    lines, inside = [], False
    for line in (body or "").splitlines():
        if line.startswith("### "):
            inside = line.strip().startswith(heading)
            continue
        if inside:
            lines.append(line)
    text = "\n".join(lines).strip()
    return "" if text == "_No response_" else text


def credential_ids(body, known=None):
    """Ids of the credentials an issue relies on, and slugs that name no entry.

    Read from "Credentials described in this repository" ('id · Title, ...') and
    from the **Reused** and **New** lines under "Credentials needed", which link
    credentials/<id>.md or give a slug in backticks. Excluded credentials appear
    in neither."""
    known = set(known if known is not None else ENTRIES)
    ids = [m.group(1) for m in re.finditer(r"(?:^|,\s*)([a-z0-9][a-z0-9-]*)\s+·",
                                           section(body, SECTION))]
    unknown = []
    for line in section(body, "### Credentials needed").splitlines():
        if not re.match(r"\s*-\s*\*\*(Reused|New)\*\*", line):
            continue
        ids += re.findall(r"credentials/([a-z0-9-]+)\.md", line)
        for slug in re.findall(r"`([a-z0-9-]+)`", line):
            (ids if slug in known else unknown).append(slug)
    return list(dict.fromkeys(i for i in ids if i in known)), unknown


def demand(issues):
    """{credential id: [(number, label), ...]} in issue-number order."""
    result, unknown = {}, []
    for issue in sorted(issues, key=lambda i: i["number"]):
        label = section(issue["body"], "### Short id") or f"#{issue['number']}"
        ids, missing = credential_ids(issue["body"])
        for cid in ids:
            result.setdefault(cid, []).append((issue["number"], label))
        unknown += [f"#{issue['number']} names `{s}`, which has no credential entry" for s in missing]
    return result, unknown


def supply(cid):
    path = ROOT / "credentials" / f"{cid}.md"
    if not path.exists():
        return None
    m = re.search(r"^supply:\s*(\S+)", path.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else None


def cell(entries):
    links = ", ".join(f"[{label}]({ISSUE_URL}{n})" for n, label in entries)
    return f"{len(entries)}: {links}"


ROW = re.compile(r"^\| \[[^\]]+\]\(([a-z0-9-]+)\.md\)")


def rewrite(text, need):
    """The README text with the demand cells rewritten, and notes."""
    out, notes, board, on_board = [], [], None, set()
    for line in text.splitlines():
        if line.startswith("## "):
            board = line.strip() == "## Gap board"
        m = ROW.match(line)
        if m and board:
            cid = m.group(1)
            on_board.add(cid)
            entries = need.get(cid, [])
            if not entries:
                notes.append(f"{cid}: no open use case lists it; row removed from the gap board")
                continue
            cells = line.rstrip().rstrip("|").split(" | ")
            cells[-1] = cell(entries)
            line = " | ".join(cells) + " |"
        elif m:
            cells = line.split(" | ")
            if len(cells) >= 7 and re.fullmatch(r"\d+", cells[5].strip()):
                cells[5] = str(len(need.get(m.group(1), [])))
                line = " | ".join(cells)
        out.append(line)
    for cid in sorted(set(need) - on_board):
        if supply(cid) == "available":
            continue
        notes.append(f"{cid}: needed by {len(need[cid])} open use case(s), not on the gap board")
    return "\n".join(out) + "\n", notes


def main(argv):
    need, unknown = demand(fetch_issues())
    old = README.read_text(encoding="utf-8")
    new, notes = rewrite(old, need)
    print(f"{len(unknown)} credential slug(s) in use-case issues name no credential entry")
    for n in notes:
        print(n)
    if "--check" in argv:
        if new != old:
            print("credentials/README.md: demand differs from the open use-case issues")
            return 1
        return 0
    README.write_text(new, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
