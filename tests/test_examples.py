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

    def test_worked_cantilever_udl(self):
        example = runpy.run_path(str(ROOT / "examples/cantilever-beam/deflection.py"))
        udl = example["tip_deflection_udl"]
        point = example["tip_deflection_point_load"]
        tip = udl(2500, 2, 200e9, 8e-6)
        self.assertAlmostEqual(tip * 1000, 3.125, places=6)  # README worked example
        # The same total load w*L spread along the beam gives 3/8 of the end-load tip deflection.
        self.assertAlmostEqual(tip / point(2500 * 2, 2, 200e9, 8e-6), 3 / 8)
        self.assertAlmostEqual(udl(2500, 4, 200e9, 8e-6), 16 * tip)  # L**4 scaling

    def test_udl_matches_moment_area_integration(self):
        # Independent check: tip deflection = integral of M(x) * x / (E I) over the span,
        # with x from the free end and M(x) = w x**2 / 2 (moment-area theorem).
        example = runpy.run_path(str(ROOT / "examples/cantilever-beam/deflection.py"))
        w, length, e, i, n = 2500.0, 2.0, 200e9, 8e-6, 20000
        dx = length / n
        integral = sum((w * x**2 / 2) * x * dx for x in ((k + 0.5) * dx for k in range(n)))
        self.assertAlmostEqual(example["tip_deflection_udl"](w, length, e, i), integral / (e * i),
                               places=9)

    def test_protected_paths(self):
        lines = (ROOT / "protected-deliverables.txt").read_text(encoding="utf-8").splitlines()
        paths = [line.strip() for line in lines if line.strip() and not line.lstrip().startswith("#")]
        self.assertTrue(paths)
        for name in paths:
            with self.subTest(path=name):
                target = (ROOT / name).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file())
                self.assertGreater(target.stat().st_size, 0)
