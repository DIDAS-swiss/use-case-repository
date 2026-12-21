import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import demand_sync as ds  # noqa: E402

KNOWN = {"swiss-e-id", "residence-confirmation", "vehicle-registration", "salary-employment-confirmation"}

BODY = """### Short id

vehicle-leasing

### Credentials needed (optional)

- Swiss e-ID (reused, emerging)

- **Reused**: [Swiss e-ID](https://x/credentials/swiss-e-id.md)
- **New**: `salary-employment-confirmation`, `income-band-credential`
- **Excluded**: [Vehicle registration](https://x/credentials/vehicle-registration.md)

### Credentials described in this repository (optional)

swiss-e-id · Swiss e-ID, residence-confirmation · Residence confirmation

### Credentials already on I14Y (optional)

_No response_
"""


class Demand(unittest.TestCase):
    def test_reused_new_and_described_count(self):
        ids, unknown = ds.credential_ids(BODY, KNOWN)
        self.assertEqual(set(ids), {"swiss-e-id", "residence-confirmation", "salary-employment-confirmation"})
        self.assertEqual(unknown, ["income-band-credential"])

    def test_excluded_credential_is_not_demand(self):
        ids, _ = ds.credential_ids(BODY, KNOWN)
        self.assertNotIn("vehicle-registration", ids)

    def test_gap_board_rewritten_and_empty_row_dropped(self):
        text = ("## Gap board\n\n| Credential | Supply | Likely issuer | Blocks |\n|---|---|---|---|\n"
                "| [Swiss e-ID](swiss-e-id.md) | emerging | fedpol | 2: [old](x) |\n"
                "| [Vehicle registration](vehicle-registration.md) | missing | RTO | 2: [old](x) |\n"
                "\n## All credentials\n\n"
                "| [Vehicle registration](vehicle-registration.md) | AL2 | cantonal | missing | signal | 2 | none |\n")
        new, notes = ds.rewrite(text, {"swiss-e-id": [(123, "vehicle-leasing")]})
        self.assertIn("| 1: [vehicle-leasing](" + ds.ISSUE_URL + "123) |", new)
        self.assertNotIn("| missing | RTO |", new)
        self.assertIn("| signal | 0 | none |", new)
        self.assertTrue(any("vehicle-registration" in n for n in notes))


if __name__ == "__main__":
    unittest.main()
