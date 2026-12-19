# deckhand-sandbox

## Purpose
Demonstrate reproducible engineering calculations and public API deliverables for Open Deck.

## Scope
Keep self-contained examples, public reports and their provenance here.
Runtime services, restricted inputs and project-specific outputs belong with
their respective owners outside the sandbox.

## Start
Read `README.md`, then `examples/cantilever-beam/README.md` for a worked example.
Browse `api/` for the catalog and `domains/` for reports. Preserve every URL in
`protected-deliverables.txt`. If a move is essential, leave a redirect and update the list together.

## Verify
From the root with Python 3.11+, run

```sh
python3 examples/cantilever-beam/deflection.py
python3 -m unittest discover -s tests
```

Rebuild changed examples with the documented inputs and compare values, units,
assumptions and source references with the delivered report.

## Publication
Public, including Pages, files, commits and PR text. Use only synthetic or
redistributable public inputs. Cite sources and check licensing. Exclude client
details, private URLs, personal records, tokens and proprietary standards text.
Label illustrative results and state their limits.

Rules for every AI session: the 10 rules in fleet-ops `harness/AGENTS.md`.
