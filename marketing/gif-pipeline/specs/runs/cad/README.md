# Run record: CAD demo (plate-buckling geometry verification)

`specs/cad.json` shows the numbers of this run, not mock data.

- Engine: digitalmodel `main` at commit `48796ee8` (26 Dec 2026),
  `examples/demos/gtm/demo_10_cad_plate_buckling_verification.py`
  (digitalmodel #819, #908). It calls
  `digitalmodel.infrastructure.calculations.plate_buckling`.
- Input: the matrix the script defines, recorded in
  `demo_10_plate_geometries.yml` (a copy of digitalmodel
  `examples/demos/gtm/inputs/demo_10_plate_geometries.yml`): 4 synthetic panel
  footprints, 4 thicknesses, 2 boundary conditions and 3 materials.
- Command, from the digitalmodel root on Python 3.12 with assetutilities
  from its source tree:

  ```sh
  PYTHONPATH=src:<assetutilities>/src \
      python examples/demos/gtm/demo_10_cad_plate_buckling_verification.py
  ```

- Output: `demo_10_cad_plate_buckling_verification_results.json`, unchanged.
  It is byte-identical to the results file committed in digitalmodel. The run
  printed `Total cases verified: 96 (52 PASS / 44 FAIL)`. No case raised a
  geometry-hygiene flag.

The spec's table is the eight deck-panel (2400 × 1200 mm, Steel S355) rows.
Hand check of one row: σ_cr = 4 · π² · 210,000 / (12 · (1 − 0.3²)) · (12 / 1200)²
= 75.9 MPa, and usage = 213 / 75.9 = 2.806, as in the file.
`tests/test_gif_specs.py` reads the values from the JSON.

Limits: the applied stress is the demo's representative demand (0.60 · fy for
steel), not a design load. The check is elastic buckling only (σ_cr against the
applied stress), with k = 4.0 simply supported and k = 7.0 clamped as the demo
sets them. It does not include the DNV-RP-C201 plasticity reduction or
resistance factors.
