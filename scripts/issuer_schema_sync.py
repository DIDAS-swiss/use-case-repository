#!/usr/bin/env python3
"""Mirror the schemas that credential issuers publish themselves.

I14Y schemas are federated by i14y_sync.py. Some credentials have no I14Y
dataset but a schema the issuer or a standards body publishes: a JSON Schema
and SD-JWT VC Type Metadata at the issuer, or an XML Schema. A credential entry
names them in `schema_refs`; the swiyu sync adds the `schema_uri` and
`vct_metadata_uri` it found in the issuer's Credential Issuer Metadata
(_data/swiyu-issuer-metadata.csv).

For every credential, this fetches those URLs and writes them, unchanged in
content, under federation/issuers/<credential-id>/, byte for byte as published,
so that the stored file keeps the publisher's checksum. The README lists the
SHA-256 of each file. Other URLs in `schema_refs` (web pages, documents compared with) are
not mirrored. A README.md lists each file with its source URL. A URL that does
not answer keeps its earlier file; a file whose URL is no longer named is
removed. Nothing here is edited by hand: the issuer stays the authoritative
source, and a change reaches the repository as a pull request from the
federation-sync workflow.

check_data.py compares the claims of each entry with the attribute names of
these schemas and of the I14Y structures.

Run from the repository root:  python3 scripts/issuer_schema_sync.py
"""

import csv
import hashlib
import json
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "federation" / "issuers"
METADATA = ROOT / "_data" / "swiyu-issuer-metadata.csv"
USER_AGENT = "didas-use-case-repository issuer-schema-sync"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json, */*"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def credentials():
    """{credential id: front matter} for every entry in credentials/."""
    out = {}
    for path in sorted((ROOT / "credentials").glob("*.md")):
        if path.name.startswith(("_", "README")):
            continue
        out[path.stem] = yaml.safe_load(path.read_text(encoding="utf-8").split("---")[1]) or {}
    return out


def metadata_urls():
    """{credential id: [schema_uri and vct_metadata_uri]} from the swiyu sync."""
    out = {}
    if not METADATA.exists():
        return out
    with open(METADATA, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            for key in ("schema_uri", "vct_metadata_uri"):
                if (row.get(key) or "").startswith("https://"):
                    out.setdefault(row["credential"], []).append(row[key])
    return out


def file_name(url):
    """A stable file name from the URL path: …/schema.xsd -> schema.xsd,
    …/json-schema/mdl -> json-schema-mdl.json (a last segment without extension is JSON)."""
    parts = [p for p in urllib.parse.urlparse(url).path.split("/") if p] or ["index"]
    if re.search(r"\.[A-Za-z0-9]+$", parts[-1]):
        return re.sub(r"[^A-Za-z0-9._-]+", "-", parts[-1])
    return re.sub(r"[^A-Za-z0-9._-]+", "-", "-".join(parts[-2:])) + ".json"


def render(name, body):
    """The bytes to store for a schema, exactly as published, so that the mirror keeps the
    publisher's checksum: a JSON Schema or SD-JWT VC Type Metadata, or an XML Schema.
    None for anything else (a web page, a document), which `schema_refs` may also name
    and which is not mirrored."""
    if name.endswith(".xsd"):
        return body if b"XMLSchema" in body[:2000] else None
    try:
        data = json.loads(body)
    except ValueError:
        return None
    if not isinstance(data, dict) or not ({"$schema", "properties", "vct"} & set(data)):
        return None
    return body


def sync(cred, urls, fetcher=fetch):
    """Write the files for one credential. Returns (written, kept, removed) file names."""
    folder = OUT / cred
    wanted = {}
    for url in urls:
        wanted.setdefault(file_name(url), url)
    written, kept = [], []
    for name, url in sorted(list(wanted.items())):
        try:
            text = render(name, fetcher(url))
        except (OSError, urllib.error.URLError) as exc:
            if (folder / name).exists():
                print(f"::warning::{cred}: could not read {url} ({exc}); earlier file kept")
                kept.append(name)
            else:
                del wanted[name]
            continue
        if text is None:
            del wanted[name]
            continue
        folder.mkdir(parents=True, exist_ok=True)
        (folder / name).write_bytes(text)
        written.append(name)
    removed = []
    if folder.exists():
        for path in sorted(folder.iterdir()):
            if path.name != "README.md" and path.name not in wanted:
                path.unlink()
                removed.append(path.name)
        if wanted:
            rows = "\n".join(
                f"| `{n}` | <{u}> | `{hashlib.sha256((folder / n).read_bytes()).hexdigest()}` |"
                for n, u in sorted(wanted.items()) if (folder / n).exists())
            (folder / "README.md").write_text(
                f"# {cred}: published schemas\n\n"
                "Mirrored by `scripts/issuer_schema_sync.py`; do not edit. The publisher stays the\n"
                "authoritative source. Files are stored byte for byte as published; SHA-256 of\n"
                "each file as last fetched.\n\n| File | Source | SHA-256 |\n|---|---|---|\n" + rows + "\n", encoding="utf-8")
        else:
            for path in folder.iterdir():
                path.unlink()
            folder.rmdir()
    return written, kept, removed


def main():
    meta = metadata_urls()
    creds = credentials()
    for cred, fm in creds.items():
        urls = [u for u in (fm.get("schema_refs") or []) if str(u).startswith("https://")]
        urls += [u for u in meta.get(cred, []) if u not in urls]
        if not urls and not (OUT / cred).exists():
            continue
        written, kept, removed = sync(cred, urls)
        print(f"{cred}: {len(written)} file(s) written, {len(kept)} kept, {len(removed)} removed")
    if OUT.exists():
        for folder in sorted(OUT.iterdir()):
            if folder.is_dir() and folder.name not in creds:
                for path in folder.iterdir():
                    path.unlink()
                folder.rmdir()
                print(f"{folder.name}: no longer a credential entry, removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
