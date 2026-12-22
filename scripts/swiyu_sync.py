#!/usr/bin/env python3
"""Take a snapshot of the swiyu Trust Registry and base registry as evidence for the entries.

The swiyu Trust Registry publishes signed trust statements (read endpoints of
Trust Protocol 2.0) without authentication, in two
environments with the same paths:

  production  https://trust-reg.trust-infra.swiyu.admin.ch
  sandbox     https://trust-reg.trust-infra.swiyu-int.admin.ch

Signatures. A statement counts only when its signature verifies: the header
names the algorithm (ES256 or Ed25519, Swiss Profile Anchor) and, in `kid`, a
key of a DID in the base registry (did:webvh, or did:tdw 0.3, which some
issuers still use). The key must be in the
`assertionMethod` of the DID's current log entry, the DID must not be
deactivated, and `nbf` and `exp` must hold at the time of the sync. A statement
that fails is counted as unverified (`unverified_statements`) and is otherwise
left out. Not checked: the integrity proofs of the DID log, the status lists the
statements refer to, and whether the signing DID is a root trust anchor of
Swiss Profile Trust.

This script counts, per environment, the identity trust statements, the
verification query public statements (vqPS), the distinct verifiers behind
them, the protected verification authorizations and the protected issuance
authorizations, and writes them to _data/swiyu-registry-totals.csv. For every
credential in credentials/ that names its credential types (`vct_values`), it
counts the vqPS that ask for one of those types and the distinct verifiers that
publish them, and whether a type is on the protected issuance trust list; one
row per credential and environment in _data/swiyu-registry.csv.

The organisations with an identity trust statement go to
_data/swiyu-organisations.csv, with the name and UID as the registry publishes
them, the number of their verification query statements and the credentials of
this repository those ask for. Every identity of both environments is listed,
with its name exactly as published.

The protected issuance authorizations (`can_issue`) name the DIDs authorised to
issue a credential type. For every credential of this repository whose types
appear there, _data/swiyu-issuers.csv holds one row per environment and
organisation: the organisation's name and UID from its identity trust
statements ("unnamed" for a DID without one), the number of its authorised
DIDs, the published `vct_name` per language and the earliest `nbf`.

A credential entry may name its issuer's credential issuer URL
(`credential_issuer`, taken from a source the issuer publishes). The script then
reads the Credential Issuer Metadata from the well-known URI (Swiss Profile
Issuance, section 12.2), verifies it where it is signed, and follows the
`vct_metadata_uri` of each configuration whose `vct` the entry names to the
Type Metadata (Swiss Profile VC, sections 5 and 7), from which it takes
`schema_uri` and the OCA bundle URI. It also compares the trust statements the
metadata carries with those in the Trust Registry. One row per credential and
type in _data/swiyu-issuer-metadata.csv. Nothing is generated.

For every identity, the script also resolves its DID in the base registry
(identifier registry, did:webvh or did:tdw 0.3):
https://<host>/api/v1/did/<uuid>/did.jsonl.
A DID counts as active when its log resolves, its current state can be
rebuilt and its last entry is not deactivated (`active_dids` per organisation, `active_identity_dids` in total).

Not kept: DIDs, and credential types that no entry names. The registry stays
the authoritative source. A change reaches the repository as a pull request
from the federation-sync workflow.

If an environment cannot be read, its earlier rows are kept and a warning is
printed; the script does not fail, because Trust Protocol 2.0 is a draft and
its endpoints may change.

Run from the repository root:  python3 scripts/swiyu_sync.py
Needs PyYAML and cryptography.
"""

import base64
import csv
import datetime
import json
import pathlib
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import yaml
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, ed25519, utils

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENVIRONMENTS = {
    "production": "https://trust-reg.trust-infra.swiyu.admin.ch/api/v2",
    "sandbox": "https://trust-reg.trust-infra.swiyu-int.admin.ch/api/v2",
}
USER_AGENT = "didas-use-case-repository swiyu-sync"
TOTALS = ROOT / "_data" / "swiyu-registry-totals.csv"
BY_CREDENTIAL = ROOT / "_data" / "swiyu-registry.csv"
ORGANISATIONS = ROOT / "_data" / "swiyu-organisations.csv"
ISSUERS = ROOT / "_data" / "swiyu-issuers.csv"
ISSUER_METADATA = ROOT / "_data" / "swiyu-issuer-metadata.csv"
TOTAL_FIELDS = ["environment", "observed", "identity_trust_statements", "verification_query_statements",
                "verifiers", "protected_verification_authorizations", "protected_issuance_authorizations",
                "active_identity_dids", "unverified_statements"]
ORGANISATION_FIELDS = ["environment", "organisation", "uid", "state_actor", "dids", "active_dids",
                       "verification_query_statements", "credentials"]
CREDENTIAL_FIELDS = ["credential", "environment", "verification_query_statements", "verifiers",
                     "protected_issuance_trust_list"]
ISSUER_FIELDS = ["credential", "environment", "organisation", "uid", "dids", "vct_names", "since"]
METADATA_FIELDS = ["credential", "vct", "metadata_signature", "vct_metadata_uri", "schema_uri", "oca_uri",
                   "trust_statements"]
ALGORITHMS = ("ES256", "Ed25519")   # Swiss Profile Anchor: JWS algorithm MUST be ES256 or Ed25519
MAX_PAGES = 1000


def get(url, attempts=6, sleep=time.sleep):
    """JSON from the registry, retried with a growing pause (2, 4, 8, 16, 32 s) when the
    connection or name resolution fails."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for n in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read())
        except (OSError, ValueError):
            if n == attempts - 1:
                raise
            sleep(2 ** (n + 1))


def get_text(url, accept="*/*"):
    """The body of a URL as text. An HTTP error status raises urllib.error.HTTPError."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8")


def b64d(part):
    return base64.urlsafe_b64decode(part + "=" * (-len(part) % 4))


def payload(jwt):
    """The claims of a signed statement (the JWT's middle part), without any check."""
    return json.loads(b64d(jwt.split(".")[1]))


def json_patch(doc, ops):
    """`doc` with the RFC 6902 operations add, replace and remove applied; None for
    any other operation or a path that does not resolve."""
    doc = json.loads(json.dumps(doc))
    try:
        for op in ops:
            keys = [k.replace("~1", "/").replace("~0", "~") for k in op["path"].split("/")[1:]]
            if not keys:
                if op["op"] not in ("add", "replace"):
                    return None
                doc = op["value"]
                continue
            parent = doc
            for k in keys[:-1]:
                parent = parent[int(k)] if isinstance(parent, list) else parent[k]
            last = keys[-1]
            if isinstance(parent, list):
                i = len(parent) if last == "-" else int(last)
                if op["op"] == "add":
                    parent.insert(i, op["value"])
                elif op["op"] == "replace":
                    parent[i] = op["value"]
                elif op["op"] == "remove":
                    del parent[i]
                else:
                    return None
            elif op["op"] in ("add", "replace"):
                if op["op"] == "replace" and last not in parent:
                    return None
                parent[last] = op["value"]
            elif op["op"] == "remove":
                del parent[last]
            else:
                return None
    except (KeyError, IndexError, ValueError, TypeError):
        return None
    return doc


def log_entries(lines):
    """DID log entries in one shape: {"versionId", "parameters", "state"}.
    did:webvh 1.0 writes an object per line. did:tdw 0.3 writes an array
    [versionId, versionTime, parameters, {"value": document} or {"patch": [...]}, proof];
    a patch applies to the previous state, and a state that cannot be rebuilt is None."""
    entries, state = [], None
    for raw in lines:
        if isinstance(raw, dict):
            entries.append(raw)
            continue
        if not isinstance(raw, list) or len(raw) < 4 or not isinstance(raw[3], dict):
            raise ValueError("unknown DID log entry")
        data = raw[3]
        if "value" in data:
            state = data["value"]
        elif "patch" in data and state is not None:
            state = json_patch(state, data["patch"])
        else:
            state = None
        entries.append({"versionId": raw[0], "versionTime": raw[1],
                        "parameters": raw[2] if isinstance(raw[2], dict) else {}, "state": state})
    return entries


class DidLogs:
    """did:webvh and did:tdw 0.3 logs from the base registry, read once per DID.
    A DID whose log does not resolve (HTTP error, malformed log, a host name that does
    not exist) has no entries; a dropped connection raises, so that the environment
    keeps its earlier rows. The production registry holds an identity trust statement
    (2026-09-09, entity name "default") whose subject DID names a host that public DNS
    does not know; before 2026-12-22 that one DID stopped the whole production read."""

    def __init__(self, fetch_text=get_text):
        self.fetch_text = fetch_text
        self.cache = {}

    def entries(self, did):
        if did not in self.cache:
            url = did_log_url(did)
            entries = []
            if url:
                try:
                    text = self.fetch_text(url)
                    entries = log_entries(json.loads(ln) for ln in text.splitlines() if ln.strip())
                except (urllib.error.HTTPError, ValueError):
                    entries = []
                except urllib.error.URLError as e:
                    if not isinstance(e.reason, socket.gaierror):
                        raise
                    entries = []
            self.cache[did] = entries
        return self.cache[did]

    def active(self, did):
        entries = self.entries(did)
        # A log whose current state cannot be rebuilt (an unsupported patch) is not
        # evidence of an active DID, even though it resolves.
        return (bool(entries) and isinstance(entries[-1].get("state"), dict)
                and not (entries[-1].get("parameters") or {}).get("deactivated"))


def assertion_key(kid, logs):
    """The public JWK that `kid` (an absolute DID URL) names, if it is in the `assertionMethod`
    of the DID's current log entry and the DID is active; else None."""
    did, _, fragment = (kid or "").partition("#")
    if not fragment or not logs.active(did):
        return None
    state = logs.entries(did)[-1].get("state") or {}

    def absolute(ref):
        return did + ref if ref.startswith("#") else ref

    methods = {absolute(m.get("id", "")): m for m in state.get("verificationMethod") or [] if isinstance(m, dict)}
    for ref in state.get("assertionMethod") or []:
        if isinstance(ref, dict):
            if absolute(ref.get("id", "")) == kid:
                return ref.get("publicKeyJwk")
        elif absolute(ref) == kid and kid in methods:
            return methods[kid].get("publicKeyJwk")
    return None


def public_key(jwk):
    jwk = jwk or {}
    try:
        if jwk.get("kty") == "EC" and jwk.get("crv") == "P-256":
            return ec.EllipticCurvePublicNumbers(int.from_bytes(b64d(jwk["x"]), "big"),
                                                 int.from_bytes(b64d(jwk["y"]), "big"),
                                                 ec.SECP256R1()).public_key()
        if jwk.get("kty") == "OKP" and jwk.get("crv") == "Ed25519":
            return ed25519.Ed25519PublicKey.from_public_bytes(b64d(jwk["x"]))
    except (KeyError, ValueError):
        return None
    return None


def verify(token, logs, now):
    """The claims of a JWT whose signature, key and validity period hold; None otherwise.
    `now` is a Unix time."""
    try:
        head, body, sig = token.split(".")
        header, claims, signature = json.loads(b64d(head)), json.loads(b64d(body)), b64d(sig)
    except (ValueError, AttributeError):
        return None
    if not isinstance(header, dict) or not isinstance(claims, dict):
        return None
    alg = header.get("alg")
    if alg not in ALGORITHMS:
        return None
    key = public_key(assertion_key(str(header.get("kid") or ""), logs))
    signed = f"{head}.{body}".encode()
    try:
        if alg == "ES256" and isinstance(key, ec.EllipticCurvePublicKey) and len(signature) == 64:
            der = utils.encode_dss_signature(int.from_bytes(signature[:32], "big"),
                                             int.from_bytes(signature[32:], "big"))
            key.verify(der, signed, ec.ECDSA(hashes.SHA256()))
        elif alg == "Ed25519" and isinstance(key, ed25519.Ed25519PublicKey):
            key.verify(signature, signed)
        else:
            return None
    except InvalidSignature:
        return None
    try:
        if "nbf" in claims and now < float(claims["nbf"]):
            return None
        if "exp" in claims and now >= float(claims["exp"]):
            return None
    except (TypeError, ValueError):
        return None
    return claims


def statements(base, kind, fetch=get):
    """Every statement of one kind, as compact JWTs. Pages are read until one comes back
    empty: the server caps the page size and computes totalPages from the size asked for,
    so totalPages cannot be trusted."""
    out = []
    for page in range(MAX_PAGES):
        content = fetch(f"{base}/{kind}/?page={page}").get("content") or []
        if not content:
            return out
        out += content
    raise RuntimeError(f"{kind}: more than {MAX_PAGES} pages")


def checked(tokens, logs, now):
    """(claims of the verified statements, number of unverified ones)."""
    good = [c for c in (verify(t, logs, now) for t in tokens) if c is not None]
    return good, len(tokens) - len(good)


def queried_types(vqps):
    """The credential types a verification query public statement asks for."""
    out = set()
    for cred in ((vqps.get("request") or {}).get("query") or {}).get("credentials") or []:
        out |= set((cred.get("meta") or {}).get("vct_values") or [])
    return out


def front_matter():
    """{credential id: front matter} of credentials/*.md."""
    out = {}
    for path in sorted((ROOT / "credentials").glob("*.md")):
        if path.name.startswith(("_", "README")):
            continue
        out[path.stem] = yaml.safe_load(path.read_text(encoding="utf-8").split("---")[1]) or {}
    return out


def credential_types(fms=None):
    """{credential id: set of vct values} from the front matter of credentials/*.md."""
    fms = front_matter() if fms is None else fms
    return {c: {str(v) for v in fm["vct_values"]} for c, fm in fms.items() if fm.get("vct_values")}


def credential_issuers(fms=None):
    """{credential id: credential issuer URL} where an entry names one."""
    fms = front_matter() if fms is None else fms
    out = {}
    for c, fm in fms.items():
        ci = fm.get("credential_issuer")
        url = ci.get("url") if isinstance(ci, dict) else None
        if url:
            out[c] = str(url).strip()
    return out


def name(statement):
    """The entity name of an identity trust statement; a localised name in German, else any."""
    if statement.get("entity_name"):
        return str(statement["entity_name"]).strip()
    names = {k.split("#", 1)[1]: v for k, v in statement.items() if k.startswith("entity_name#")}
    return str(names.get("de-CH") or names.get("de") or next(iter(names.values()), "")).strip()


def uid(statement):
    return next((str(r.get("value")) for r in statement.get("registry_ids") or [] if r.get("type") == "UID"), "")


def did_log_url(did):
    """did:webvh:<scid>:<host>:<path…> -> https://<host>/<path…>/did.jsonl (did:webvh 1.0);
    did:tdw (0.3) resolves the same way."""
    parts = (did or "").split(":")
    if len(parts) < 4 or parts[0] != "did" or parts[1] not in ("webvh", "tdw"):
        return None
    return "https://" + "/".join([parts[3].replace("%3A", ":")] + parts[4:]) + "/did.jsonl"


def did_active(did, fetch_text=None):
    """True when the DID log resolves in the base registry and its last entry is not deactivated."""
    try:
        return DidLogs(fetch_text or get_text).active(did)
    except Exception:
        return False


def organisations(env, identity, vqps, types, active):
    """One row per organisation (name and UID), over all its DIDs.
    `active` is the set of DIDs that resolve as active in the base registry."""
    by_sub = {}
    for s in vqps:
        by_sub.setdefault(s.get("sub"), []).append(s)
    orgs = {}
    for s in identity:
        key = (name(s), uid(s))
        o = orgs.setdefault(key, {"subs": set(), "state": False})
        o["subs"].add(s.get("sub"))
        o["state"] = o["state"] or bool(s.get("is_state_actor"))
    rows = []
    for (org, u), o in orgs.items():
        asked = [q for sub in o["subs"] for q in by_sub.get(sub, [])]
        creds = sorted(c for c, vcts in types.items() if any(queried_types(q) & vcts for q in asked))
        rows.append({"environment": env, "organisation": org, "uid": u, "state_actor": "yes" if o["state"] else "no",
                     "dids": len(o["subs"]), "active_dids": len(o["subs"] & active),
                     "verification_query_statements": len(asked), "credentials": "; ".join(creds)})
    return sorted(rows, key=lambda r: r["organisation"].lower())


def authorised(statement):
    """The `can_issue` objects of a protected issuance authorization (one object or a list)."""
    ci = statement.get("can_issue")
    return [c for c in (ci if isinstance(ci, list) else [ci]) if isinstance(c, dict)]


def day(ts):
    return datetime.datetime.fromtimestamp(float(ts), datetime.timezone.utc).date().isoformat()


def issuers(env, piats, identity, types):
    """One row per credential and authorised organisation. DIDs are grouped by the name and
    UID of their identity trust statements; a DID without one is "unnamed"."""
    who = {}
    for s in identity:
        who.setdefault(s.get("sub"), (name(s), uid(s)))
    rows = []
    for cred, vcts in sorted(types.items()):
        orgs = {}
        for s in piats:
            for ci in authorised(s):
                if str(ci.get("vct")) not in vcts:
                    continue
                o = orgs.setdefault(who.get(s.get("sub"), ("unnamed", "")), {"subs": set(), "names": {}, "since": None})
                o["subs"].add(s.get("sub"))
                for k, v in ci.items():
                    if k.startswith("vct_name#"):
                        o["names"][k.split("#", 1)[1]] = str(v)
                    elif k == "vct_name":
                        o["names"].setdefault("", str(v))
                nbf = s.get("nbf")
                if isinstance(nbf, (int, float)):
                    o["since"] = nbf if o["since"] is None else min(o["since"], nbf)
        for (org, u), o in sorted(orgs.items(), key=lambda kv: kv[0][0].lower()):
            localised = [f"{lang}: {n}" for lang, n in sorted(o["names"].items()) if lang]
            rows.append({"credential": cred, "environment": env, "organisation": org, "uid": u,
                         "dids": len(o["subs"]), "vct_names": "; ".join(localised) or o["names"].get("", ""),
                         "since": day(o["since"]) if o["since"] is not None else ""})
    return rows


def snapshot(env, base, types, fetch=get, logs=None, now=None):
    """(totals row, [credential rows], [organisation rows], [issuer rows], {jti of verified
    statements}) for one environment."""
    logs = logs or DidLogs()
    now = time.time() if now is None else now
    unverified = 0
    read = {}
    for kind in ("identity-trust-statement", "verification-query-public-statement",
                 "protected-verification-authorization-trust-statement",
                 "protected-issuance-authorization-trust-statement", "protected-issuance-trust-list-statement"):
        read[kind], bad = checked(statements(base, kind, fetch), logs, now)
        unverified += bad
    identity = read["identity-trust-statement"]
    vqps = read["verification-query-public-statement"]
    piats = read["protected-issuance-authorization-trust-statement"]
    trust_list = set()
    for s in read["protected-issuance-trust-list-statement"]:
        trust_list |= set(s.get("vct_values") or [])
    totals = {"environment": env,
              "observed": datetime.datetime.fromtimestamp(now, datetime.timezone.utc).date().isoformat(),
              "identity_trust_statements": len(identity),
              "verification_query_statements": len(vqps),
              "verifiers": len({s.get("sub") for s in vqps}),
              "protected_verification_authorizations": len(read["protected-verification-authorization-trust-statement"]),
              "protected_issuance_authorizations": len(piats),
              "unverified_statements": unverified}
    active = {d for d in {s.get("sub") for s in identity} if logs.active(d)}
    totals["active_identity_dids"] = len(active)
    orgs = organisations(env, identity, vqps, types, active)
    rows = []
    for cred, vcts in sorted(types.items()):
        asking = [s for s in vqps if queried_types(s) & vcts]
        rows.append({"credential": cred, "environment": env, "verification_query_statements": len(asking),
                     "verifiers": len({s.get("sub") for s in asking}),
                     "protected_issuance_trust_list": "yes" if trust_list & vcts else "no"})
    jtis = {s.get("jti") for statements_ in read.values() for s in statements_ if s.get("jti")}
    return totals, rows, orgs, issuers(env, piats, identity, types), jtis


def metadata_urls(issuer):
    """Where the Credential Issuer Metadata of `issuer` can be read: the well-known path
    appended (OIDC style) and inserted before the path (RFC 5785 style); Swiss Profile
    Issuance, section 12.2.2, with the OpenID4VCI well-known name."""
    u = urllib.parse.urlsplit(issuer.rstrip("/"))
    appended = f"{issuer.rstrip('/')}/.well-known/openid-credential-issuer"
    inserted = f"{u.scheme}://{u.netloc}/.well-known/openid-credential-issuer{u.path}"
    return [appended] if appended == inserted else [appended, inserted]


def issuer_metadata(issuer, fetch_text, logs, now):
    """(metadata dict or None, signature: "verified" or "unsigned"). Signed Metadata (Swiss
    Profile Issuance, section 12.2.3) is asked for first; signed metadata whose signature
    does not verify is not used."""
    for url in metadata_urls(issuer):
        try:
            text = fetch_text(url, "application/jwt, application/json").strip()
        except (urllib.error.HTTPError, ValueError):
            continue
        if text.startswith("{"):
            try:
                return json.loads(text), "unsigned"
            except ValueError:
                continue
        claims = verify(text, logs, now)
        if claims is not None:
            return claims, "verified"
    return None, ""


def statement_check(meta, config, jtis, logs, now):
    """Whether the trust statements the metadata carries verify and are in the Trust Registry.
    `jtis` maps each statement id read to its environment. Checked: signature, assertion key
    of the signing DID, validity period, presence in the registry. Not checked: DID history,
    root trust anchor, status list."""
    carried = [meta.get("credential_issuer_identity_trust_statement"),
               config.get("protected_issuance_authorization_trust_statement")]
    carried = [t for t in carried if isinstance(t, str) and t.count(".") == 2]
    if not carried:
        return "none"
    claims = [verify(t, logs, now) for t in carried]
    unverified = sum(1 for c in claims if c is None)
    found = sorted({jtis[c.get("jti")] for c in claims if c is not None and c.get("jti") in jtis})
    absent = len(claims) - unverified - sum(1 for c in claims if c is not None and c.get("jti") in jtis)
    if not unverified and not absent:
        return f"in registry ({', '.join(found)})"
    parts = []
    if unverified:
        parts.append(f"signature, key or validity not verified: {unverified} of {len(carried)}")
    if absent:
        read = ", ".join(sorted(set(jtis.values()))) or "none"
        parts.append(f"not found in the registries read ({read}): {absent} of {len(carried)}")
    return "; ".join(parts)


def type_metadata(uri, fetch_text):
    """(schema_uri, OCA bundle URI) from the Type Metadata at `uri` (Swiss Profile VC, 5.2 and 7.1)."""
    try:
        tm = json.loads(fetch_text(uri, "application/json"))
    except (urllib.error.HTTPError, ValueError):
        return "", ""
    oca = next((str(((d.get("rendering") or {}).get("oca") or {}).get("uri") or "")
                for d in tm.get("display") or [] if isinstance(d, dict)
                and ((d.get("rendering") or {}).get("oca") or {}).get("uri")), "")
    return str(tm.get("schema_uri") or ""), oca


def metadata_rows(cred, issuer, vcts, jtis, fetch_text, logs, now):
    meta, signature = issuer_metadata(issuer, fetch_text, logs, now)
    if meta is None:
        print(f"::warning::{cred}: no readable or verifiable Credential Issuer Metadata at {issuer}")
        return []
    rows = []
    for config in (meta.get("credential_configurations_supported") or {}).values():
        if not isinstance(config, dict) or str(config.get("vct")) not in vcts:
            continue
        uri = str(config.get("vct_metadata_uri") or "")
        schema, oca = type_metadata(uri, fetch_text) if uri else ("", "")
        rows.append({"credential": cred, "vct": config.get("vct"), "metadata_signature": signature,
                     "vct_metadata_uri": uri, "schema_uri": schema, "oca_uri": oca,
                     "trust_statements": statement_check(meta, config, jtis, logs, now)})
    return rows


def read_csv(path):
    if not path.exists():
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(path, fields, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n", restval="")
        w.writeheader()
        w.writerows(rows)


def read_environment(env, base, types, logs, now, read=None, tries=2, pause=180, sleep=time.sleep):
    """snapshot() of one environment; on failure the whole read is repeated after `pause` seconds.
    On 2026-12-21 every run on GitHub failed to resolve the production host while the sandbox
    host resolved, so a second attempt minutes later is cheaper than a week with old rows."""
    read = read or snapshot
    for n in range(tries):
        try:
            return read(env, base, types, logs=logs, now=now)
        except Exception as e:
            if n == tries - 1:
                raise
            print(f"swiyu {env}: read failed ({e}); trying again in {pause} s")
            sleep(pause)


def keep_checks(meta, old_meta, failed):
    """When an environment could not be read, its statement ids are unknown, so a statement that
    is in that registry would show as not found. Keep the earlier result for those rows."""
    if not failed:
        return meta
    earlier = {(r["credential"], r["vct"], r["vct_metadata_uri"]): r["trust_statements"] for r in old_meta}
    out = []
    for row in meta:
        key = (row["credential"], row["vct"], row["vct_metadata_uri"])
        if "not found in the registries read" in row["trust_statements"] and key in earlier:
            row = {**row, "trust_statements": earlier[key]}
        out.append(row)
    return out


def main():
    fms = front_matter()
    types = credential_types(fms)
    old = {p: read_csv(p) for p in (TOTALS, BY_CREDENTIAL, ORGANISATIONS, ISSUERS, ISSUER_METADATA)}
    totals, rows, orgs, auth, jtis, failed = [], [], [], [], {}, []
    logs, now = DidLogs(), time.time()
    for env, base in ENVIRONMENTS.items():
        try:
            t, r, o, a, j = read_environment(env, base, types, logs, now)
        except Exception as e:  # keep the earlier snapshot of this environment
            failed.append(env)
            print(f"::warning::swiyu {env}: could not read the Trust Registry ({e}); earlier rows kept")
            totals += [x for x in old[TOTALS] if x["environment"] == env]
            rows += [x for x in old[BY_CREDENTIAL] if x["environment"] == env and x["credential"] in types]
            orgs += [x for x in old[ORGANISATIONS] if x["environment"] == env]
            auth += [x for x in old[ISSUERS] if x["environment"] == env and x["credential"] in types]
            continue
        totals.append(t)
        rows += r
        orgs += o
        auth += a
        jtis.update({jti: env for jti in j})
        print(f"swiyu {env}: {t['identity_trust_statements']} identity, {t['verification_query_statements']} "
              f"verification query statements from {t['verifiers']} verifier(s), "
              f"{t['protected_issuance_authorizations']} protected issuance authorization(s), "
              f"{t['unverified_statements']} unverified statement(s)")
    meta = []
    for cred, issuer in sorted(credential_issuers(fms).items()):
        try:
            meta += metadata_rows(cred, issuer, types.get(cred, set()), jtis, get_text, logs, now)
        except Exception as e:  # keep the earlier rows of this credential
            print(f"::warning::{cred}: could not read the issuer metadata ({e}); earlier rows kept")
            meta += [x for x in old[ISSUER_METADATA] if x["credential"] == cred]
    meta = keep_checks(meta, old[ISSUER_METADATA], failed)
    write(TOTALS, TOTAL_FIELDS, totals)
    write(BY_CREDENTIAL, CREDENTIAL_FIELDS, sorted(rows, key=lambda x: (x["credential"], x["environment"])))
    write(ORGANISATIONS, ORGANISATION_FIELDS, orgs)
    write(ISSUERS, ISSUER_FIELDS, sorted(auth, key=lambda x: (x["credential"], x["environment"], x["organisation"].lower())))
    write(ISSUER_METADATA, METADATA_FIELDS, meta)
    return 0


if __name__ == "__main__":
    sys.exit(main())
