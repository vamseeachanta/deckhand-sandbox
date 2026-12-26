#!/usr/bin/env bash
# render-anim.sh — render one built demo (SLUG=<spec-slug>) to demos/<slug>.mp4
# via parallel one-shot Chrome screenshots of the in-page animation (?t timeline).
# Header stays fixed; only the chat pane scrolls. Set GIF=1 to also emit a .gif.
# ORIENT=portrait renders the 9:16 variant to demos/<slug>-9x16.mp4 (1350x2400).
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export FPS=${FPS:-24}; W=${W:-10}; GIF=${GIF:-0}; GIF_FPS=${GIF_FPS:-15}; GIF_W=${GIF_W:-760}
SLUG="${SLUG:?set SLUG=<spec-slug>}"
export ORIENT=${ORIENT:-landscape}
case "$ORIENT" in landscape) OUT="$SLUG";; portrait) OUT="$SLUG-9x16";; *) echo "ORIENT must be landscape or portrait" >&2; exit 2;; esac
export TARGET="$ROOT/demo-${SLUG}.html"
DUR=$(cat "$ROOT/demo-${SLUG}.dur")
export FRAMEDIR="$ROOT/.frames-${OUT}"
mkdir -p "$ROOT/demos"; rm -rf "$FRAMEDIR"; mkdir -p "$FRAMEDIR"
N=$(( DUR * FPS / 1000 ))
echo "[$OUT] $N frames @ ${FPS}fps x${W} workers (DUR=${DUR}ms)"
seq 0 $((N-1)) | xargs -P "$W" -I{} bash "$ROOT/frame-one.sh" {}
for i in $(seq 0 $((N-1))); do f=$(printf "$FRAMEDIR/f%05d.png" "$i"); [ -f "$f" ] || cp "$(printf "$FRAMEDIR/f%05d.png" $((i-1)))" "$f" 2>/dev/null || true; done
ffmpeg -y -framerate $FPS -i "$FRAMEDIR/f%05d.png" -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -movflags +faststart "$ROOT/demos/${OUT}.mp4" >/dev/null 2>&1
if [ "$GIF" = "1" ]; then
  ffmpeg -y -i "$ROOT/demos/${OUT}.mp4" -vf "fps=${GIF_FPS},scale=${GIF_W}:-1:flags=lanczos,palettegen=stats_mode=diff" "$FRAMEDIR/pal.png" >/dev/null 2>&1
  ffmpeg -y -i "$ROOT/demos/${OUT}.mp4" -i "$FRAMEDIR/pal.png" -lavfi "fps=${GIF_FPS},scale=${GIF_W}:-1:flags=lanczos[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=3" -loop 0 "$ROOT/demos/${OUT}.gif" >/dev/null 2>&1
fi
rm -rf "$FRAMEDIR"
echo "[$SLUG] DONE -> demos/${SLUG}.mp4 ($(ls -lh "$ROOT/demos/${OUT}.mp4" | awk '{print $5}'))"
