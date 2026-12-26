# Run record: manufacturing demo (weld-fatigue quick-check)

`specs/manufacturing.json` shows the numbers of this run, not mock data.

- Engine: digitalmodel `main` at commit `48796ee8` (26 Dec 2026),
  `digitalmodel.fatigue.weld_fatigue_quickcheck` (digitalmodel #818, #7014).
- Input: `weld_fatigue.yml`, a copy of digitalmodel
  `examples/manufacturing/weld_fatigue.yml` (synthetic two-bin spectrum).
- Command, from the digitalmodel root on Python 3.12:

  ```sh
  PYTHONPATH=src python -m digitalmodel.fatigue.weld_fatigue_quickcheck \
      examples/manufacturing/weld_fatigue.yml --out-dir <dir>
  ```

- Output: `weld_fatigue_result.csv`, unchanged. It is byte-identical to the
  `examples/manufacturing/weld_fatigue_result.csv` committed in digitalmodel.
  The run printed `Weld class F (seawater_cp) | design life 25.0 yr |
  Miner damage 0.1010 -> PASS`.

Derived figures in the spec: Miner damage over 25 years is 0.1010 (sum of the
per-bin damage for one year, times 25), the life factor is 1 / 0.1010 = 9.9,
and the fatigue life is 25 / 0.1010 = 247 years. `tests/test_gif_specs.py`
recomputes these from the CSV.

Limits: the spectrum is illustrative. The S-N parameters are the DNV-RP-C203
values verified against the 2011 edition (digitalmodel #2165); which edition
governs is open in digitalmodel #1588.
