# deckhand-sandbox

Public sandbox for Open Deck, the free tier of Deckhand (by Digital Model). It holds the public deliverables of Deckhand API paths. Each `report.html` is what a `POST /api/run` call returns: a deterministic HTML report that traces to codes and standards. The same input gives the same output.

- API catalog and spec: https://vamseeachanta.github.io/deckhand-sandbox/api/
- Live API paths: https://aceengineer.com/api-catalog.html

## Objective

The open tier where anyone tries Deckhand: the on-ramp from outreach to paid support.

- Serves: Reach
- Measure: Sandbox users who become support conversations.
- Ecosystem objective: watch real-world work, help with the Deckhand MCP, reach people, do the work, offer paid support, and improve every cycle.
- Seamless rule: each repository states what it hands to the next layer and one measure. Work that moves neither this repository's measure nor an ecosystem objective's measure waits.

## What the agent may do here

Open Deck is for known industry contacts who try Deckhand on open, MIT-licensed, standards-based work.

| Allowed | Not allowed |
|---|---|
| Read, analyse, draft documentation, review | Force-push, history rewrite, deletes (the engine denies them) |
| Propose changes as pull requests (writes are PR-only) | Touch any other repo (it returns `404`) |

## Layout

| Path | Contents |
|---|---|
| `api/` | API catalog, OpenAPI spec, index page |
| `domains/` | Published reports, one folder per domain |
| `examples/` | Worked, self-contained examples (start with `cantilever-beam`) |
| `marketing/` | Demo video and poster pipeline |
| `protected-deliverables.txt` | Live links that CI keeps in place |

## Check

CI uses Python 3.12 and the standard library. Every PR checks protected paths.
Changes to examples or shared code, pushes to main and nightly runs also reproduce the worked example.

```sh
python3 examples/cantilever-beam/deflection.py
python3 -m unittest discover -s tests
```

## Join

Ask your Deckhand contact for the Open Deck Telegram group. Once you are authorised, ask the bot to work here.

## Content rules

Content is illustrative and MIT-licensed. Do not add client data, private URLs or proprietary standards text.
