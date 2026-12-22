"""Tests for the swiyu registry snapshot (scripts/swiyu_sync.py) and its check (scripts/check_data.py).

No network: the registry is replaced by fixed pages.
Run from the repository root:  python3 -m unittest discover -s tests -v
"""

import base64
import json
import pathlib
import sys
import unittest

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, ed25519, utils

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_data   # noqa: E402
import swiyu_sync   # noqa: E402

NOW = 1_800_000_000
TRUST = "did:webvh:QT:reg.example:api:v1:did:trust"
KID = TRUST + "#assert-1"
EC_KEY = ec.generate_private_key(ec.SECP256R1())
ED_KEY = ed25519.Ed25519PrivateKey.generate()


def enc(data):
    raw = data if isinstance(data, bytes) else json.dumps(data).encode()
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")


def jwk(key):
    pub = key.public_key()
    if isinstance(pub, ed25519.Ed25519PublicKey):
        from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
        return {"kty": "OKP", "crv": "Ed25519", "x": enc(pub.public_bytes(Encoding.Raw, PublicFormat.Raw))}
    n = pub.public_numbers()
    return {"kty": "EC", "crv": "P-256", "x": enc(n.x.to_bytes(32, "big")), "y": enc(n.y.to_bytes(32, "big"))}


def jwt(claims, key=EC_KEY, kid=KID, alg=None):
    """A compact JWT signed as the trust registry signs its statements (ES256 by default)."""
    alg = alg or ("Ed25519" if isinstance(key, ed25519.Ed25519PrivateKey) else "ES256")
    signed = f"{enc({'alg': alg, 'kid': kid})}.{enc(claims)}"
    if isinstance(key, ed25519.Ed25519PrivateKey):
        sig = key.sign(signed.encode())
    else:
        r, s = utils.decode_dss_signature(key.sign(signed.encode(), ec.ECDSA(hashes.SHA256())))
        sig = r.to_bytes(32, "big") + s.to_bytes(32, "big")
    return f"{signed}.{enc(sig)}"


def did_log(did, methods, assertion, deactivated=False):
    """A one-entry did:webvh log whose state lists `methods` ({fragment: key}) and `assertion` fragments."""
    state = {"id": did,
             "verificationMethod": [{"id": f"{did}#{f}", "type": "JsonWebKey2020", "controller": did,
                                     "publicKeyJwk": jwk(k)} for f, k in methods.items()],
             "assertionMethod": [f"{did}#{f}" for f in assertion]}
    params = {"method": "did:webvh:1.0", **({"deactivated": True} if deactivated else {})}
    return json.dumps({"versionId": "1-x", "parameters": params, "state": state}) + "\n"


LOGS = {TRUST: did_log(TRUST, {"assert-1": EC_KEY, "auth-1": EC_KEY, "ed-1": ED_KEY}, ["assert-1", "ed-1"])}


def logs(extra=None):
    table = {**LOGS, **(extra or {})}

    def fetch_text(url):
        for did, text in table.items():
            if swiyu_sync.did_log_url(did) == url:
                return text
        raise swiyu_sync.urllib.error.HTTPError(url, 404, "not found", {}, None)
    return swiyu_sync.DidLogs(fetch_text)


def query(sub, *vcts):
    return {"sub": sub, "request": {"type": "DCQL", "query": {"credentials": [{"meta": {"vct_values": list(vcts)}}]}}}


A, B, C = ("did:webvh:Q1:reg.example:api:v1:did:a", "did:webvh:Q2:reg.example:api:v1:did:b",
           "did:webvh:Q3:reg.example:api:v1:did:c")
IDENTITY = [
    {"sub": A, "entity_name": "Road Office", "registry_ids": [], "is_state_actor": False},
    {"sub": B, "entity_name": "Example AG", "registry_ids": [{"type": "UID", "value": "CHE-000.000.001"}],
     "is_state_actor": False},
    {"sub": C, "entity_name": "Jane Tester", "registry_ids": [], "is_state_actor": False},
]
QUERIES = [query(A, "urn:vct:x.permit")] * 3 + [query(B, "urn:vct:x.permit", "other")]
TRUST_LIST = [{"vct_values": ["urn:vct:x.eid"]}]
D = "did:webvh:Q4:reg.example:api:v1:did:d"
ISSUANCE = [
    {"sub": B, "nbf": NOW - 86400 * 10, "jti": "p1",
     "can_issue": {"vct": "urn:vct:x.eid", "vct_name": "e-ID", "vct_name#de-CH": "e-ID", "vct_name#fr-CH": "e-ID"}},
    {"sub": B, "nbf": NOW - 86400 * 20, "jti": "p2", "can_issue": {"vct": "urn:vct:x.eid", "vct_name#de-CH": "e-ID"}},
    {"sub": D, "nbf": NOW - 86400, "jti": "p3", "can_issue": {"vct": "urn:vct:x.eid", "vct_name#de-CH": "e-ID"}},
    {"sub": A, "nbf": NOW - 86400, "jti": "p4", "can_issue": {"vct": "urn:vct:not.named"}},
]


def pages(kind_items, size=2):
    """A fetch that serves each kind in pages of `size` and reports a misleading totalPages.
    Items are claims (signed here) or ready-made tokens (str)."""
    def fetch(url):
        kind = url.split("/api/v2/")[1].split("/")[0]
        page = int(url.split("page=")[1])
        items = kind_items.get(kind, [])
        return {"content": [c if isinstance(c, str) else jwt(c) for c in items[page * size:(page + 1) * size]],
                "page": {"totalPages": 1}}
    return fetch


KINDS = {"identity-trust-statement": IDENTITY, "verification-query-public-statement": QUERIES,
         "protected-issuance-trust-list-statement": TRUST_LIST,
         "protected-issuance-authorization-trust-statement": ISSUANCE}
FETCH = pages(KINDS)
TYPES = {"permit": {"urn:vct:x.permit"}, "eid": {"urn:vct:x.eid"}}
ACTIVE_A = {A: did_log(A, {}, []), B: did_log(B, {}, [], deactivated=True)}


class Snapshot(unittest.TestCase):
    def snap(self, env, fetch=FETCH):
        return swiyu_sync.snapshot(env, "https://reg/api/v2", TYPES, fetch, logs=logs(ACTIVE_A), now=NOW)

    def test_reads_all_pages_whatever_total_pages_says(self):
        totals, *_ = self.snap("production")
        self.assertEqual(totals["identity_trust_statements"], 3)
        self.assertEqual(totals["verification_query_statements"], 4)
        self.assertEqual(totals["verifiers"], 2)
        self.assertEqual(totals["protected_issuance_authorizations"], 4)
        self.assertEqual(totals["unverified_statements"], 0)

    def test_counts_per_credential_and_trust_list(self):
        _, rows, *_ = self.snap("production")
        by = {r["credential"]: r for r in rows}
        self.assertEqual((by["permit"]["verification_query_statements"], by["permit"]["verifiers"]), (4, 2))
        self.assertEqual(by["eid"]["protected_issuance_trust_list"], "yes")
        self.assertEqual(by["permit"]["protected_issuance_trust_list"], "no")

    def test_every_environment_lists_all_identities(self):
        for env in ("production", "sandbox"):
            _, _, orgs, *_ = self.snap(env)
            self.assertEqual({o["organisation"] for o in orgs}, {"Road Office", "Example AG", "Jane Tester"}, env)

    def test_organisation_row(self):
        totals, _, orgs, *_ = self.snap("production")
        road = next(o for o in orgs if o["organisation"] == "Road Office")
        self.assertEqual((road["dids"], road["active_dids"], road["credentials"]), (1, 1, "permit"))
        self.assertEqual(totals["active_identity_dids"], 1)

    def test_no_dids_in_the_output(self):
        totals, rows, orgs, auth, _ = self.snap("production")
        self.assertNotIn("did:", json.dumps([totals, rows, orgs, auth]))

    def test_did_log_url(self):
        self.assertEqual(swiyu_sync.did_log_url(
            "did:webvh:Qm1:identifier-reg.trust-infra.swiyu.admin.ch:api:v1:did:dd0d"),
            "https://identifier-reg.trust-infra.swiyu.admin.ch/api/v1/did/dd0d/did.jsonl")
        self.assertIsNone(swiyu_sync.did_log_url("did:web:example.org"))

    def test_deactivated_did_is_not_active(self):
        log = ('{"parameters": {"method": "did:webvh:1.0"}, "state": {"id": "x"}}\n'
               '{"parameters": {"deactivated": true}, "state": {"id": "x"}}\n')
        self.assertFalse(swiyu_sync.did_active("did:webvh:Q:h:did:x", fetch_text=lambda u: log))
        self.assertTrue(swiyu_sync.did_active("did:webvh:Q:h:did:x", fetch_text=lambda u: log.split("\n")[0]))
        stateless = '{"parameters": {"method": "did:webvh:1.0"}}\n'
        self.assertFalse(swiyu_sync.did_active("did:webvh:Q:h:did:x", fetch_text=lambda u: stateless))


TDW = "did:tdw:QZ:reg.example:api:v1:did:tdw"


def tdw_log(did, key, assertion="assert-1", patch=None, deactivated=False):
    """A did:tdw 0.3 log: arrays [versionId, versionTime, parameters, {"value"|"patch"}, proof]."""
    doc = {"id": did, "verificationMethod": [{"id": f"{did}#{assertion}", "type": "JsonWebKey2020",
                                              "controller": did, "publicKeyJwk": jwk(key)}],
           "assertionMethod": [f"{did}#{assertion}"]}
    lines = [["1-x", "2025-06-05T08:12:21Z", {"method": "did:tdw:0.3", "scid": "QZ"}, {"value": doc}, [{}]]]
    if patch is not None:
        lines.append(["2-y", "2025-07-01T00:00:00Z", {}, {"patch": patch}, [{}]])
    if deactivated:
        lines.append(["3-z", "2025-08-01T00:00:00Z", {"deactivated": True}, {"value": doc}, [{}]])
    return "\n".join(json.dumps(x) for x in lines)


class DidTdw(unittest.TestCase):
    claims = {"sub": A, "nbf": NOW - 10, "exp": NOW + 10}

    def test_log_url(self):
        self.assertEqual(swiyu_sync.did_log_url(
            "did:tdw:QmC:identifier-reg.trust-infra.swiyu.admin.ch:api:v1:did:dd71"),
            "https://identifier-reg.trust-infra.swiyu.admin.ch/api/v1/did/dd71/did.jsonl")

    def test_statement_signed_by_tdw_did_verifies(self):
        self.assertEqual(swiyu_sync.verify(jwt(self.claims, kid=TDW + "#assert-1"),
                                           logs({TDW: tdw_log(TDW, EC_KEY)}), NOW)["sub"], A)

    def test_patch_entry_updates_the_key(self):
        other = ec.generate_private_key(ec.SECP256R1())
        patch = [{"op": "replace", "path": "/verificationMethod/0/publicKeyJwk", "value": jwk(other)}]
        table = logs({TDW: tdw_log(TDW, EC_KEY, patch=patch)})
        self.assertIsNone(swiyu_sync.verify(jwt(self.claims, kid=TDW + "#assert-1"), table, NOW))
        self.assertEqual(swiyu_sync.verify(jwt(self.claims, other, TDW + "#assert-1"), table, NOW)["sub"], A)

    def test_unsupported_patch_leaves_no_key(self):
        patch = [{"op": "move", "from": "/assertionMethod", "path": "/x"}]
        table = logs({TDW: tdw_log(TDW, EC_KEY, patch=patch)})
        self.assertFalse(table.active(TDW))   # resolves, but its state cannot be rebuilt
        self.assertIsNone(swiyu_sync.verify(jwt(self.claims, kid=TDW + "#assert-1"), table, NOW))

    def test_deactivated_tdw_did(self):
        log = tdw_log(TDW, EC_KEY, deactivated=True)
        self.assertFalse(swiyu_sync.did_active(TDW, fetch_text=lambda u: log))
        self.assertTrue(swiyu_sync.did_active(TDW, fetch_text=lambda u: tdw_log(TDW, EC_KEY)))

    def test_json_patch(self):
        doc = {"a": [1, 2], "b": {"c": 1}}
        self.assertEqual(swiyu_sync.json_patch(doc, [{"op": "add", "path": "/a/-", "value": 3},
                                                     {"op": "remove", "path": "/b/c"}]), {"a": [1, 2, 3], "b": {}})
        self.assertIsNone(swiyu_sync.json_patch(doc, [{"op": "replace", "path": "/x", "value": 1}]))
        self.assertEqual(doc, {"a": [1, 2], "b": {"c": 1}})

class Authorisations(unittest.TestCase):
    def rows(self):
        return swiyu_sync.snapshot("production", "https://reg/api/v2", TYPES, FETCH, logs=logs(), now=NOW)[3]

    def test_grouped_by_organisation_with_unnamed_dids(self):
        rows = self.rows()
        self.assertEqual([(r["credential"], r["organisation"], r["dids"]) for r in rows],
                         [("eid", "Example AG", 1), ("eid", "unnamed", 1)])
        self.assertEqual(rows[0]["uid"], "CHE-000.000.001")

    def test_names_per_language_and_earliest_nbf(self):
        ex = self.rows()[0]
        self.assertEqual(ex["vct_names"], "de-CH: e-ID; fr-CH: e-ID")
        self.assertEqual(ex["since"], swiyu_sync.day(NOW - 86400 * 20))

    def test_types_no_entry_names_are_left_out(self):
        self.assertNotIn("urn:vct:not.named", json.dumps(self.rows()))


class Signatures(unittest.TestCase):
    claims = {"sub": A, "nbf": NOW - 10, "exp": NOW + 10}

    def check(self, token, extra=None):
        return swiyu_sync.verify(token, logs(extra), NOW)

    def test_es256_and_ed25519_verify(self):
        self.assertEqual(self.check(jwt(self.claims))["sub"], A)
        self.assertEqual(self.check(jwt(self.claims, ED_KEY, TRUST + "#ed-1"))["sub"], A)

    def test_tampered_payload_fails(self):
        head, _, sig = jwt(self.claims).split(".")
        self.assertIsNone(self.check(f"{head}.{enc({**self.claims, 'sub': B})}.{sig}"))

    def test_key_outside_assertion_method_fails(self):
        self.assertIsNone(self.check(jwt(self.claims, kid=TRUST + "#auth-1")))

    def test_wrong_key_unknown_did_and_other_algorithms_fail(self):
        self.assertIsNone(self.check(jwt(self.claims, ec.generate_private_key(ec.SECP256R1()))))
        self.assertIsNone(self.check(jwt(self.claims, kid="did:webvh:QX:reg.example:api:v1:did:none#k")))
        self.assertIsNone(self.check(jwt(self.claims, ED_KEY, TRUST + "#ed-1", alg="EdDSA")))
        self.assertIsNone(self.check("not-a-jwt"))

    def test_deactivated_signer_fails(self):
        dead = {TRUST: did_log(TRUST, {"assert-1": EC_KEY}, ["assert-1"], deactivated=True)}
        self.assertIsNone(self.check(jwt(self.claims), dead))

    def test_validity_period(self):
        self.assertIsNone(self.check(jwt({**self.claims, "nbf": NOW + 1})))
        self.assertIsNone(self.check(jwt({**self.claims, "exp": NOW})))

    def test_unverified_statements_are_counted_and_left_out(self):
        forged = jwt(IDENTITY[0], ec.generate_private_key(ec.SECP256R1()))
        fetch = pages({**KINDS, "identity-trust-statement": [forged] + IDENTITY[1:]})
        totals, _, orgs, *_ = swiyu_sync.snapshot("production", "https://reg/api/v2", TYPES, fetch,
                                                  logs=logs(), now=NOW)
        self.assertEqual(totals["unverified_statements"], 1)
        self.assertEqual(totals["identity_trust_statements"], 2)
        self.assertNotIn("Road Office", {o["organisation"] for o in orgs})

    def test_dropped_connection_raises_so_earlier_rows_are_kept(self):
        def down(url):
            raise ConnectionResetError("reset")
        with self.assertRaises(OSError):
            swiyu_sync.snapshot("production", "https://reg/api/v2", TYPES, FETCH,
                                logs=swiyu_sync.DidLogs(down), now=NOW)


class IssuerMetadata(unittest.TestCase):
    ISSUER = "https://issuer.example/oid4vci"
    TM = "https://issuer.example/vct/eid.json"

    def meta(self, statements=True, statement_key=None):
        config = {"format": "dc+sd-jwt", "vct": "urn:vct:x.eid", "vct_metadata_uri": self.TM}
        meta = {"credential_issuer": self.ISSUER, "credential_configurations_supported": {"eid": config,
                "other": {"vct": "urn:vct:other"}}}
        if statements:
            sign = (lambda c: jwt(c, statement_key)) if statement_key else jwt
            meta["credential_issuer_identity_trust_statement"] = sign({"sub": B, "jti": "i1"})
            config["protected_issuance_authorization_trust_statement"] = sign({"sub": B, "jti": "p1"})
        return meta

    def fetcher(self, body):
        tm = {"vct": "urn:vct:x.eid", "schema_uri": "https://issuer.example/schema.json",
              "display": [{"locale": "de-CH", "rendering": {"oca": {"uri": "https://issuer.example/oca.json"}}}]}

        def fetch(url, accept="*/*"):
            if url == self.ISSUER + "/.well-known/openid-credential-issuer":
                return body
            if url == self.TM:
                return json.dumps(tm)
            raise swiyu_sync.urllib.error.HTTPError(url, 404, "not found", {}, None)
        return fetch

    def rows(self, body, jtis=frozenset({"i1", "p1"})):
        return swiyu_sync.metadata_rows("eid", self.ISSUER, {"urn:vct:x.eid"},
                                        {j: "production" for j in jtis}, self.fetcher(body),
                                        logs(), NOW)

    def test_signed_metadata_is_followed_to_type_metadata(self):
        [row] = self.rows(jwt(self.meta()))
        self.assertEqual((row["metadata_signature"], row["vct_metadata_uri"], row["schema_uri"], row["oca_uri"]),
                         ("verified", self.TM, "https://issuer.example/schema.json", "https://issuer.example/oca.json"))
        self.assertEqual(row["trust_statements"], "in registry (production)")

    def test_statements_not_in_the_registry_are_reported(self):
        [row] = self.rows(jwt(self.meta()), jtis={"i1"})
        self.assertEqual(row["trust_statements"],
                         "not found in the registries read (production): 1 of 2")

    def test_statements_that_do_not_verify_are_reported_apart(self):
        other = ec.generate_private_key(ec.SECP256R1())
        [row] = self.rows(jwt(self.meta(statement_key=other)))
        self.assertTrue(row["trust_statements"].startswith("signature, key or validity not verified: 2 of 2"))

    def test_unsigned_metadata_is_marked(self):
        [row] = self.rows(json.dumps(self.meta(statements=False)))
        self.assertEqual((row["metadata_signature"], row["trust_statements"]), ("unsigned", "none"))

    def test_signed_metadata_that_fails_is_not_used(self):
        self.assertEqual(self.rows(jwt(self.meta(), ec.generate_private_key(ec.SECP256R1()))), [])

    def test_well_known_urls(self):
        self.assertEqual(swiyu_sync.metadata_urls("https://h.example/issuer1"),
                         ["https://h.example/issuer1/.well-known/openid-credential-issuer",
                          "https://h.example/.well-known/openid-credential-issuer/issuer1"])
        self.assertEqual(swiyu_sync.metadata_urls("https://h.example"),
                         ["https://h.example/.well-known/openid-credential-issuer"])


class Check(unittest.TestCase):
    def creds(self, supply, vcts=("urn:vct:x.permit",)):
        return {"permit": ("credentials/permit.md", {"supply": supply, "vct_values": list(vcts)})}

    def rows(self, prod_queries, trust="no", sandbox=0):
        return {("permit", "production"): {"verification_query_statements": str(prod_queries), "protected_issuance_trust_list": trust},
                ("permit", "sandbox"): {"verification_query_statements": str(sandbox), "protected_issuance_trust_list": "no"}}

    def test_available_without_production_evidence_warns(self):
        _, w, _ = check_data.registry_findings(self.creds("available"), self.rows(0, sandbox=5))
        self.assertEqual(len(w), 1)
        self.assertIn("sandbox: 5", w[0])

    def test_available_with_queries_or_trust_list_passes(self):
        self.assertEqual(check_data.registry_findings(self.creds("available"), self.rows(3))[1], [])
        self.assertEqual(check_data.registry_findings(self.creds("available"), self.rows(0, trust="yes"))[1], [])

    def test_missing_with_production_evidence_warns(self):
        self.assertEqual(len(check_data.registry_findings(self.creds("missing"), self.rows(2))[1]), 1)

    def test_bad_vct_values_is_an_error_and_absent_row_a_note(self):
        e, _, _ = check_data.registry_findings({"p": ("x.md", {"vct_values": "urn:vct:x"})}, {})
        self.assertEqual(len(e), 1)
        _, _, n = check_data.registry_findings(self.creds("available"), {})
        self.assertEqual(len(n), 1)


class IssuerCheck(unittest.TestCase):
    ROWS = [{"credential": "eid", "environment": "production", "organisation": "Bundesamt für Polizei (fedpol)"},
            {"credential": "eid", "environment": "sandbox", "organisation": "Test AG"}]

    def find(self, likely, ci=None):
        fm = {"likely_issuer": likely, **({"credential_issuer": ci} if ci is not None else {})}
        return check_data.issuer_findings({"eid": ("credentials/eid.md", fm)}, self.ROWS)

    def test_short_name_or_full_name_agrees(self):
        self.assertEqual(self.find("Federal Office of Police (fedpol)")[2], [])
        self.assertEqual(self.find("Bundesamt für Polizei (fedpol)")[2], [])

    def test_difference_is_a_note_for_review_and_sandbox_is_ignored(self):
        e, w, n = self.find("Test AG")
        self.assertEqual((e, w, len(n)), ([], [], 1))
        self.assertIn("Bundesamt für Polizei (fedpol)", n[0])

    def test_credential_issuer_needs_https_url_and_source(self):
        self.assertEqual(self.find("fedpol", {"url": "https://i.example", "source": "https://i.example/docs"})[0], [])
        self.assertEqual(len(self.find("fedpol", {"url": "http://i.example"})[0]), 2)
        self.assertEqual(len(self.find("fedpol", "https://i.example")[0]), 2)

class ReadFailureTest(unittest.TestCase):
    """A registry that cannot be read is retried, and its absence does not degrade earlier checks."""

    def test_environment_read_is_repeated_once(self):
        calls, pauses = [], []

        def read(env, base, types, logs, now):
            calls.append(env)
            if len(calls) == 1:
                raise OSError("Name or service not known")
            return "snapshot"

        got = swiyu_sync.read_environment("production", "https://x", {}, None, NOW, read=read,
                                          pause=5, sleep=pauses.append)
        self.assertEqual(got, "snapshot")
        self.assertEqual((calls, pauses), (["production", "production"], [5]))

    def test_environment_read_gives_up_after_the_last_try(self):
        def read(env, base, types, logs, now):
            raise OSError("Name or service not known")

        with self.assertRaises(OSError):
            swiyu_sync.read_environment("production", "https://x", {}, None, NOW, read=read,
                                        sleep=lambda s: None)

    def test_earlier_check_kept_when_an_environment_failed(self):
        row = {"credential": "c", "vct": "v", "vct_metadata_uri": "u",
               "trust_statements": "not found in the registries read (sandbox): 1 of 1"}
        old = [{**row, "trust_statements": "in registry (production)"}]
        self.assertEqual(swiyu_sync.keep_checks([row], old, ["production"])[0]["trust_statements"],
                         "in registry (production)")
        self.assertEqual(swiyu_sync.keep_checks([row], old, []), [row])

    def test_unverified_result_is_not_masked(self):
        row = {"credential": "c", "vct": "v", "vct_metadata_uri": "u",
               "trust_statements": "signature, key or validity not verified: 1 of 1"}
        old = [{**row, "trust_statements": "in registry (production)"}]
        self.assertEqual(swiyu_sync.keep_checks([row], old, ["production"]), [row])

    def test_unknown_did_host_is_an_unresolved_did(self):
        import socket, urllib.error

        def fetch(url):
            raise urllib.error.URLError(socket.gaierror(-2, "Name or service not known"))

        logs = swiyu_sync.DidLogs(fetch)
        self.assertFalse(logs.active("did:tdw:abc:host.invalid:api:v1:did:x"))

    def test_dropped_connection_still_raises(self):
        import urllib.error

        def fetch(url):
            raise urllib.error.URLError(ConnectionResetError("reset"))

        with self.assertRaises(urllib.error.URLError):
            swiyu_sync.DidLogs(fetch).active("did:tdw:abc:host.example:api:v1:did:x")


if __name__ == "__main__":
    unittest.main()
