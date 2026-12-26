#!/usr/bin/env bash
# Render one frame of $TARGET (html) at index $1 -> $FRAMEDIR. Sandbox-safe one-shot
# screenshot (no debug port). Called by render-anim.sh with TARGET/FRAMEDIR/FPS in env.
idx="$1"
t=$(( idx * 1000 / ${FPS:-24} ))
# ORIENT=portrait renders the 9:16 variant (675x1200 CSS px, 1350x2400 at scale 2)
if [ "${ORIENT:-landscape}" = "portrait" ]; then size=675,1200; q="&o=portrait"; else size=1200,675; q=""; fi
ud=$(mktemp -d "${TMPDIR:-/tmp}/cr.XXXXXX")
google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=2 --window-size=$size --user-data-dir="$ud" \
  --screenshot="${FRAMEDIR}/f$(printf '%05d' "$idx").png" \
  "file://${TARGET}?t=$t$q" >/dev/null 2>&1
rm -rf "$ud"
