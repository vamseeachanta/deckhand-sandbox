"""Demo-clip specs carry the numbers of a real run (deckhand-sandbox #16).

Each grounded spec has a run folder under ``marketing/gif-pipeline/specs/runs/``
with the input and the result CSV the workflow wrote. The test recomputes the
headline figures from that CSV and checks the spec shows the same values.
"""

import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIPELINE = ROOT / "marketing" / "gif-pipeline"
SPECS = PIPELINE / "specs"
REQUIRED = ("channel", "title", "turns", "report", "closing")


class SpecShape(unittest.TestCase):
    def test_every_spec_is_json_with_the_engine_sections(self):
        for path in sorted(SPECS.glob("*.json")):
            with self.subTest(spec=path.name):
                spec = json.loads(path.read_text(encoding="utf-8"))
                for key in REQUIRED:
                    self.assertIn(key, spec)
                for part in ("inputs", "methodology", "outputs"):
                    self.assertIn(part, spec["report"])
                for part in ("headline", "tryThis", "route"):
                    self.assertIn(part, spec["closing"])


class ManufacturingSpec(unittest.TestCase):
    """specs/manufacturing.json against the digitalmodel weld-fatigue run."""

    RUN = SPECS / "runs" / "manufacturing"

    def setUp(self):
        self.spec_path = SPECS / "manufacturing.json"
        self.assertTrue(self.spec_path.is_file(), "specs/manufacturing.json missing")
        self.spec = json.loads(self.spec_path.read_text(encoding="utf-8"))
        with (self.RUN / "weld_fatigue_result.csv").open(newline="") as handle:
            self.rows = list(csv.DictReader(handle))

    def text(self):
        return json.dumps(self.spec, ensure_ascii=False)

    def test_damage_and_life_match_the_recorded_run(self):
        # Input: design_life_years 25.0, block_years 1.0 (run/weld_fatigue.yml).
        block_damage = sum(float(row["damage"]) for row in self.rows)
        damage = block_damage * 25.0 / 1.0
        life_years = 25.0 / damage
        self.assertAlmostEqual(damage, 0.101044, places=6)
        text = self.text()
        self.assertIn(f"{damage:.4f}", text)
        self.assertIn(f"{life_years:.0f}&nbsp;yr", text)
        self.assertIn(f"{1.0 / damage:.1f}×", text)

    def test_per_bin_values_match_the_recorded_run(self):
        outputs = self.spec["report"]["outputs"]
        for row in self.rows:
            with self.subTest(bin=row["nominal_stress_range"]):
                self.assertIn(f"{float(row['applied_stress_range']):.1f}", outputs)
                self.assertIn(f"{float(row['allowable_cycles']):,.0f}", outputs)

    def test_report_names_class_environment_and_standard(self):
        text = self.text()
        for needle in ("class&nbsp;F", "cathodic protection", "DNV-RP-C203",
                       "40&nbsp;mm", "25&nbsp;mm"):
            self.assertIn(needle, text)

    def test_clip_labels_the_result_illustrative_with_limits(self):
        # AGENTS.md (Publication): label illustrative results, state limits.
        for part in (self.spec["turns"][-1]["html"], self.spec["report"]["outputs"]):
            self.assertIn("Illustrative", part)
            self.assertIn("synthetic", part)
        self.assertIn("edition", self.spec["report"]["outputs"])

    def test_run_record_names_the_engine_commit(self):
        record = (self.RUN / "README.md").read_text(encoding="utf-8")
        self.assertIn("digitalmodel", record)
        self.assertIn("48796ee8", record)
        self.assertTrue((self.RUN / "weld_fatigue.yml").is_file())


class CadSpec(unittest.TestCase):
    """specs/cad.json against the digitalmodel demo 10 plate-buckling run."""

    RUN = SPECS / "runs" / "cad"

    def setUp(self):
        spec_path = SPECS / "cad.json"
        self.assertTrue(spec_path.is_file(), "specs/cad.json missing")
        self.spec = json.loads(spec_path.read_text(encoding="utf-8"))
        name = "demo_10_cad_plate_buckling_verification_results.json"
        self.data = json.loads((self.RUN / name).read_text(encoding="utf-8"))

    def test_matrix_counts_match_the_recorded_run(self):
        results = self.data["results"]
        passed = sum(1 for row in results if row["verdict"] == "PASS")
        text = json.dumps(self.spec, ensure_ascii=False)
        self.assertEqual((len(results), passed), (96, 52))
        self.assertIn(f"{len(results)} cases", text)
        self.assertIn(f"{passed} PASS", text)
        self.assertIn(f"{len(results) - passed} FAIL", text)

    def test_deck_panel_rows_match_the_recorded_run(self):
        outputs = self.spec["report"]["outputs"]
        rows = [row for row in self.data["results"]
                if row["geometry"] == "deck panel" and row["material"] == "Steel S355"]
        self.assertEqual(len(rows), 8)
        for row in rows:
            with self.subTest(t=row["t_mm"], boundary=row["boundary"]):
                self.assertIn(f"{row['sigma_cr_MPa']:.1f}", outputs)
                self.assertIn(f"{row['usage']:.3f}", outputs)

    def test_clip_labels_the_result_illustrative_with_limits(self):
        # AGENTS.md (Publication): label illustrative results, state limits.
        for part in (self.spec["turns"][-1]["html"], self.spec["report"]["outputs"]):
            self.assertIn("Illustrative", part)
            self.assertIn("not a design load", part)
        self.assertIn("plasticity", self.spec["report"]["outputs"])

    def test_run_record_names_the_engine_commit(self):
        record = (self.RUN / "README.md").read_text(encoding="utf-8")
        self.assertIn("48796ee8", record)
        self.assertIn("demo_10_cad_plate_buckling_verification.py", record)


if __name__ == "__main__":
    unittest.main()
