# deckhand-sandbox

## Objective

The open tier where anyone tries Deckhand: the on-ramp from outreach to paid support.

- Serves: Reach
- Measure: Sandbox users who become support conversations.
- Ecosystem objective: watch real-world work, help with the Deckhand MCP, reach people, do the work, offer paid support, and improve every cycle.
- Seamless rule: each repository states what it hands to the next layer and one measure. Work that moves neither this repository's measure nor an ecosystem objective's measure waits.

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

## Rules
The 10 standing rules: fleet-ops `harness/AGENTS.md`.
