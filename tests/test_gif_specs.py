"""Demo-clip specs carry the numbers of a real run (deckhand-sandbox #16).

Each grounded spec has a run folder under ``marketing/gif-pipeline/specs/runs/``
with the input and the result CSV the workflow wrote. The test recomputes the
headline figures from that CSV and checks the spec shows the same values.
"""

import csv
import json
import struct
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


def png_size(path):
    """Width and height from a PNG IHDR chunk."""
    head = path.read_bytes()[:24]
    assert head[:8] == b"\x89PNG\r\n\x1a\n", path
    return struct.unpack(">II", head[16:24])


def mp4_video_size(path):
    """Width and height of the first track header (tkhd) with a non-zero size."""
    data = path.read_bytes()
    start = 0
    while True:
        at = data.find(b"tkhd", start)
        if at < 0:
            raise AssertionError(f"no video tkhd in {path}")
        body = at + 4
        version = data[body]
        offset = body + 4 + (32 if version == 1 else 20) + 8 + 8 + 36
        width, height = struct.unpack(">II", data[offset:offset + 8])
        if width and height:
            return width >> 16, height >> 16
        start = at + 4


class PortraitVariant(unittest.TestCase):
    """9:16 versions of the cad and manufacturing demos (#16 remaining item)."""

    def test_template_switches_to_a_675_by_1200_stage(self):
        html = (PIPELINE / "template-anim.html").read_text(encoding="utf-8")
        self.assertIn("get('o')==='portrait'", html)
        self.assertIn("html.portrait,html.portrait body{width:675px;height:1200px}", html)

    def test_render_scripts_take_orient(self):
        for name in ("frame-one.sh", "render-anim.sh", "render-posters.sh"):
            with self.subTest(script=name):
                text = (PIPELINE / name).read_text(encoding="utf-8")
                self.assertIn("portrait", text)
                self.assertIn("675,1200", text if name != "render-anim.sh"
                              else (PIPELINE / "frame-one.sh").read_text(encoding="utf-8"))

    def test_portrait_artifacts_are_1350_by_2400(self):
        for slug in ("cad", "manufacturing"):
            with self.subTest(slug=slug):
                poster = PIPELINE / "demos" / f"{slug}-9x16.poster.png"
                clip = PIPELINE / "demos" / f"{slug}-9x16.mp4"
                self.assertEqual(png_size(poster), (1350, 2400))
                self.assertEqual(mp4_video_size(clip), (1350, 2400))

    def test_landscape_master_is_unchanged_in_size(self):
        self.assertEqual(mp4_video_size(PIPELINE / "demos" / "cad.mp4"), (2400, 1350))


if __name__ == "__main__":
    unittest.main()
