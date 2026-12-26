#!/bin/bash
# Render the 60 stories (blk45-blk104) one after another with ./run.sh.
# Finished videos go to queue4/2026-12-26_NN.mp4. Safe to run again: finished ones are skipped.
# Usage: ./render_b4.sh [story numbers...]   (default: 1 to 60)
cd "$(dirname "$0")" || exit 1
Q=queue4; P=beta-version-blox-studio/kit/projects; fails=0
export BLOX_PROCS="${BLOX_PROCS:-1}"
[ $# -eq 0 ] && set -- $(seq 1 60)
for i in "$@"; do
  slot=$i; case $i in 46) slot=14;; 14) slot=46;; 1) slot=18;; 18) slot=1;; esac  # New Year stories post around New Year
  n=$(printf %02d "$slot"); p="blk$((44+i))"; D="$P/$p"; out="$Q/2026-12-26_$n.mp4"
  [ -f "$out" ] && { echo "$p already done"; continue; }
  s=$(date +%s)
  if ./run.sh "projects/$p" all > "$D/full.log" 2>&1 && [ -f "$D/out/$p.mp4" ] && [ -f "$D/vo.wav" ]; then
    cp "$D/out/$p.mp4" "$out.part" && mv "$out.part" "$out" && rm -rf "$D/frames" "$D/comp" "$D/scene.blend" "$D/scene.blend1"
    fails=0; echo "$(date '+%d %b %H:%M') $p done in $(( $(date +%s)-s )) s"
  else
    fails=$((fails+1)); echo "$(date '+%d %b %H:%M') $p FAILED: $(tail -1 "$D/full.log")"
    [ $fails -ge 3 ] && { echo "STOPPED: 3 failures in a row"; exit 1; }
  fi
done
echo ALL DONE
