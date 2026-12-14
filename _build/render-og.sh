#!/bin/zsh
# Usage: serve the site at http://localhost:4173 (repo root), run _build/build.py, then _build/render-og.sh

# Renders only cards whose data changed since the last render (state in _build/og-rendered.json).
SITE="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$SITE/images/og"; W="${TMPDIR:-/tmp}/trajekt-og"
mkdir -p "$OUT" $W/png
python3 - "$SITE" <<'PY' > $W/todo.txt
import json,os
import sys; S=sys.argv[1]
cards=json.load(open(S+"/_build/og-cards.json"))
try: done=json.load(open(S+"/_build/og-rendered.json"))
except Exception: done={}
for c in cards:
    if done.get(c["slug"])!=c or not os.path.exists(f'{S}/images/og/{c["slug"]}.jpg'): print(c["slug"])
PY
render() {
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=1200,630 --virtual-time-budget=8000 --user-data-dir=$W/prof-$2 --screenshot=$W/png/$1.png "http://localhost:4173/_build/og-template.html?s=$1" >/dev/null 2>&1
  sips -s format jpeg -s formatOptions 82 $W/png/$1.png --out "$OUT/$1.jpg" >/dev/null 2>&1
}
i=0
while read s; do render $s $((i%6)) & i=$((i+1)); (( i % 6 == 0 )) && wait; done < $W/todo.txt
wait
python3 -c "
import json;S='$SITE';c=json.load(open(S+'/_build/og-cards.json'));json.dump({x['slug']:x for x in c},open(S+'/_build/og-rendered.json','w'),indent=0)"
echo "rendered $i"
