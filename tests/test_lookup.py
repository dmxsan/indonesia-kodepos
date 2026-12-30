"""Check village joins against both published postcode formats."""

import csv
import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


class PostcodeLookup(unittest.TestCase):
    def test_village_lookup(self):
        lookup = json.loads((DATA / "kodepos.json").read_text(encoding="utf-8"))
        self.assertEqual(lookup["11.01.01.2001"]["postcode"], "23773")
        self.assertEqual(
            lookup["12.06.04.2034"],
            {"postcode": None, "postcode_source": "relocated_unconfirmed"},
        )
        self.assertIsNone(lookup.get("00.00.00.0000"))

        with (DATA / "kodepos.csv").open(encoding="utf-8", newline="") as source:
            for row in csv.DictReader(source):
                code = row["KDEPUM"]
                self.assertIn(code, lookup, f"Missing or duplicate village code {code}")
                self.assertEqual(
                    lookup.pop(code),
                    {"postcode": row["postcode"] or None, "postcode_source": row["postcode_source"]},
                    code,
                )
        self.assertFalse(lookup.keys(), "JSON contains village codes absent from CSV")
