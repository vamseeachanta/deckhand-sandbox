"""Public examples must reproduce the documented result and keep stable URLs."""
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PublicExamples(unittest.TestCase):
    def test_worked_cantilever_and_length_scaling(self):
        example = runpy.run_path(str(ROOT / "examples/cantilever-beam/deflection.py"))
        deflection = example["tip_deflection_point_load"]
        tip = deflection(5000, 2, 200e9, 8e-6)
        self.assertAlmostEqual(tip * 1000, 8.33, places=2)
        self.assertAlmostEqual(deflection(5000, 4, 200e9, 8e-6), 8 * tip)

    def test_protected_paths(self):
        lines = (ROOT / "protected-deliverables.txt").read_text(encoding="utf-8").splitlines()
        paths = [line.strip() for line in lines if line.strip() and not line.lstrip().startswith("#")]
        self.assertTrue(paths)
        for name in paths:
            with self.subTest(path=name):
                target = (ROOT / name).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file())
                self.assertGreater(target.stat().st_size, 0)
