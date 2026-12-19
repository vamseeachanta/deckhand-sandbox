# Deckhand public sandbox (Open Deck)

Public repo of illustrative, standards-traceable engineering reports. Each `report.html` is what a Deckhand `POST /api/run` call returns: deterministic, built on code mapped to industry codes and standards. Same input, same output.

- API catalog and spec: https://vamseeachanta.github.io/deckhand-sandbox/api/
- Live API paths: https://aceengineer.com/api-catalog.html
- Worked example: `examples/cantilever-beam/README.md`

## What this is

The public sandbox for **Open Deck**, the free tier of **Deckhand** (by Digital Model). Open Deck is for known industry contacts trying Deckhand on open, MIT-licensed, standards-based engineering work. The Open Deck agent can touch only this repo. Everything else returns `404`.

| Allowed | Not allowed |
|---------|-------------|
| Reads, analysis, documentation drafts, reviews | Force-push, history rewrite, deletes (denied by the engine) |
| Changes as pull requests (writes are PR-only) | Proprietary or client data |

## Layout

| Path | Holds |
|------|-------|
| `api/` | API catalog, OpenAPI spec |
| `domains/` | Reports by domain |
| `examples/` | Self-contained worked examples |
| `protected-deliverables.txt` | URLs that must keep working. Leave a redirect and update the list if one moves |

## Check

```
python3 examples/cantilever-beam/deflection.py
python3 -m unittest discover -s tests
```

## Join

Scan the Open Deck Telegram QR (or ask your Deckhand contact), join the group, say hello, and ask the bot to work here once you are authorized.
