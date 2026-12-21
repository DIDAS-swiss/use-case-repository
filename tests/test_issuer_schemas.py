"""Mirroring of issuer-published schemas, and the claims-to-schema comparison."""

import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_data   # noqa: E402
import issuer_schema_sync as iss   # noqa: E402

SCHEMA = {"$schema": "https://json-schema.org/draft/2020-12/schema",
          "properties": {"lastName": {"type": "string"},
                         "cats": {"type": "array", "items": {"properties": {"code": {}, "icon": {}}}},
                         "vct": {"type": "string"}}}


class FileNames(unittest.TestCase):
    def test_names(self):
        self.assertEqual(iss.file_name("https://x.example/oid4vci/json-schema/mdl"), "json-schema-mdl.json")
        self.assertEqual(iss.file_name("https://x.example/oid4vci/vct/elfa1"), "vct-elfa1.json")
        self.assertEqual(iss.file_name("https://x.example/uploads/2019/08/eSchKG_2.2.01.xsd"), "eSchKG_2.2.01.xsd")


class Render(unittest.TestCase):
    def test_schemas_are_stored_byte_for_byte(self):
        body = b'{"vct": "urn:x",  "a": 1}'
        self.assertEqual(iss.render("a.json", body), body)
        xsd = b'<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"/>'
        self.assertEqual(iss.render("x.xsd", xsd), xsd)

    def test_pages_and_documents_are_not_schemas(self):
        self.assertIsNone(iss.render("page.json", b"<html></html>"))
        self.assertIsNone(iss.render("x.json", b'{"title": "not a schema"}'))
        self.assertIsNone(iss.render("x.xsd", b"<html>no</html>"))
        self.assertIsNotNone(iss.render("x.xsd", b'<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"/>'))


class Sync(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old = iss.OUT
        iss.OUT = pathlib.Path(self.tmp.name)

    def tearDown(self):
        iss.OUT = self.old
        self.tmp.cleanup()

    def test_writes_skips_keeps_and_removes(self):
        bodies = {"https://x/json-schema/mdl": json.dumps(SCHEMA).encode(), "https://x/page.html": b"<html/>"}
        written, kept, removed = iss.sync("c", list(bodies), bodies.__getitem__)
        self.assertEqual((written, kept, removed), (["json-schema-mdl.json"], [], []))
        self.assertIn("https://x/json-schema/mdl", (iss.OUT / "c" / "README.md").read_text())
        import hashlib
        stored = (iss.OUT / "c" / "json-schema-mdl.json").read_bytes()
        self.assertEqual(stored, bodies["https://x/json-schema/mdl"])
        self.assertIn(hashlib.sha256(stored).hexdigest(), (iss.OUT / "c" / "README.md").read_text())

        def down(url):
            raise OSError("down")
        self.assertEqual(iss.sync("c", ["https://x/json-schema/mdl"], down), ([], ["json-schema-mdl.json"], []))
        self.assertTrue((iss.OUT / "c" / "json-schema-mdl.json").exists())

        self.assertEqual(iss.sync("c", [], down), ([], [], ["json-schema-mdl.json"]))
        self.assertFalse((iss.OUT / "c").exists())


class Drift(unittest.TestCase):
    def test_attribute_names_stop_at_claims(self):
        self.assertEqual(check_data.schema_attribute_names(SCHEMA, {"cats"}), {"lastName", "cats", "vct"})
        self.assertEqual(check_data.schema_attribute_names(SCHEMA, set()), {"lastName", "cats", "code", "icon", "vct"})

    def test_findings(self):
        orig = check_data.published_schema_names
        check_data.published_schema_names = lambda cred, claims: {"s.json": check_data.schema_attribute_names(SCHEMA, claims)}
        try:
            w, n = check_data.schema_drift_findings({"c": ("credentials/c.md", {"claims": ["lastName", "code", "nope", "iss"]})})
        finally:
            check_data.published_schema_names = orig
        self.assertEqual(len(w), 1)
        self.assertIn("nope", w[0])
        self.assertNotIn("iss", w[0])
        self.assertIn("cats, icon, vct", n[0])


class Fields(unittest.TestCase):
    def test_path_type_and_required(self):
        schema = {"type": "object", "required": ["a"], "properties": {
            "a": {"type": "string", "format": "date"},
            "b": {"type": "array", "items": {"type": "object", "required": ["c"],
                                              "properties": {"c": {"type": "integer"}}}}}}
        self.assertEqual(iss.schema_fields(schema), [
            ("a", "string (date)", "yes"), ("b", "array", "no"), ("b[].c", "integer", "yes")])


if __name__ == "__main__":
    unittest.main()
