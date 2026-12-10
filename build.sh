#!/bin/sh
# Re-render every Blender scene into the repo root , then regenerate src/blender-art.js.
#   ./build.sh            all rooms
#   ./build.sh street     the long town street (runs town.py + lanes.py inside it)
#   ./build.sh hallway    one scene (entry | hallway | hero)  — hero is the shelved test figure
set -e
cd "$(dirname "$0")"
BLENDER=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
for s in ${@:-entry hallway changing bath outdoor sauna lounge shop courtyard home market reuse office pachinko mall_food mall_style mall_books station street river bus}; do
  echo "== $s"
  "$BLENDER" --background --python "blender/$s.py" 2>&1 | grep -E "Error|Traceback|DONE" || true
done
python3 blender/apply_meta.py > /dev/null
echo "ok: public/art, public/maps, src/blender-art.js updated"
