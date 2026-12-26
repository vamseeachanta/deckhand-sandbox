# Marketing demo-clip generator (Option B — deterministic render)

Generates crisp, branded **animated** demo clips of a Deckhand workflow — a
realistic chat (Deckhand seeks the right inputs → runs → a report scrolls through
Inputs / Methodology / Outputs → CTA) where the header stays fixed and only the
chat pane scrolls. No computer-use, no live channel, no browser-driver deps.

Tracking: deckhand#402 · epic deckhand#389 (#397). Every demo's numbers are
grounded in a real run of its workflow.

## Data-driven: one engine, one spec per workflow
- `template-anim.html` — the engine. Builds the chat + report DOM from a `SPEC`
  object and animates it on a deterministic timeline via `window.seek(t)`.
- `specs/<slug>.json` — one per workflow: channel, title, the chat `turns[]`
  (ask → probe → reply → restate → result), the `report` (inputs/methodology/
  outputs), and the locked `closing` CTA. HTML fields use single-quoted
  attributes so the file stays valid JSON.
- `demos/<slug>.mp4` — the rendered clip (2400×1350, ~37 s, H.264). MP4 is the
  master; for Telegram it autoplays inline like a GIF. (GIFs optional —
  re-render with `GIF=1`.)

## Build & render
```bash
bash build-demo.sh <slug>          # specs/<slug>.json -> demo-<slug>.html (+ .dur)
SLUG=<slug> bash render-anim.sh     # -> demos/<slug>.mp4   (GIF=1 also emits .gif)
bash render-all.sh                  # build + render every spec in specs/
bash build-teaser.sh <slug>        # ~15 s teaser variant (TEASER_SPEED=2.3)
SLUG=<slug>-teaser bash render-anim.sh   # -> demos/<slug>-teaser.mp4
bash render-posters.sh             # one branded poster/thumbnail per demo (close card)
SLUG=<slug> ORIENT=portrait bash render-anim.sh   # 9:16 -> demos/<slug>-9x16.mp4 (1350x2400)
SLUGS=<slug> ORIENT=portrait bash render-posters.sh  # -> demos/<slug>-9x16.poster.png
node build-web.mjs                 # in-browser live gallery -> web/ (deckhand#420)
bash view.sh                       # gallery at http://localhost:8777/ (loopback)
```
Tunables (env): `FPS` (24), `W` parallel workers (10), `GIF`/`GIF_FPS`/`GIF_W`,
`ORIENT` (`landscape` default, or `portrait`). The portrait variant uses the same
spec and timeline on a 675×1200 stage (the template switches on `?o=portrait`);
the channel tags are hidden and the report window is taller, so it needs no scroll.
Pacing lives in each spec's per-turn `hold` ms; the engine derives the timeline.
Optional spec field `"speed": <n>` scales the whole timeline (teasers use it).

## Hosting & distribution
See **HOSTING.md** (deckhand#420). Canonical viewing link = the in-browser live
gallery (`build-web.mjs` → `web/`, published to aceengineer.com); MP4s are the
binary master for Telegram/LinkedIn native upload.

## How it captures (sandbox-safe)
`render-anim.sh` drives the page with a `?t=<ms>` URL param and captures one PNG
per frame via `google-chrome --headless --screenshot`, fanned across `W` parallel
workers, then `ffmpeg` assembles them. No DevTools/debug port needed.

Requirements: `google-chrome` (headless), `ffmpeg`, `python3`, `bc`.

## Adding a workflow
Copy an existing `specs/*.json`, swap in the real workflow's probe/inputs/result
numbers (run the workflow first — keep it truthful) and the locked CTA, then
`build-demo.sh` + `render-anim.sh`. Operator-only; never wire into a client or
Open Deck channel.
