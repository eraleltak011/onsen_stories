# Brief: make the Blender clay rooms match the original paintings, richly

Repo: `~/workspace/develop_workspace/onsen_stories` (branch `feat/blender-all-rooms-claude`). A small browser game
("こね土の湯") whose rooms are pre-rendered clay dioramas made by Blender Python scripts in `blender/`.
Each room script builds the scene, renders `public/art/<room>.webp`, writes `public/maps/<room>.json`
(walk grid, spots, tap boxes) and `out/meta/<room>.json`.

The original painted art for each room is `out/<room>-orig.png` (900x507). **Goal: rebuild your rooms so
they look as close as possible to the original painting — same objects in the same places, same
materials and colours, same density of small props — modelled richly in soft clay.** The current
renders are sparse: missing props, flat boxes where the original has detailed furniture, opaque glass,
plain walls. Study the original closely (zoom into it with Read on crops you make with PIL in the
scratchpad) and add everything you see: shelves full of individually modelled goods, signage, lamps,
plants, posters, trim, textures (planks, tiles, battens), interiors visible through glass, etc.

## Round 2 focus (2026-12-08): completeness + finish
- **Empty floors are the #1 problem.** The walk grid cannot change, so fill walkable floor with *flat*
  detail only: rugs/mats, worn paths, tile/plank variation, floor inlays, drain grates, shadows of
  overhead things, low edge trims. Fill every *blocked* area, wall, back wall, ceiling edge and window
  densely (shelves full of individual goods, posters, notices, clocks, lamps, plants, crates, bins).
- **Finish = clay shapes + distinct materials + warm light + reflections.** Varnished wood with coat,
  glazed ceramic/enamel, metal, cloth with sheen, matte plaster. Floors should catch soft reflections
  of lamps. Avoid blown-out whites (mall-food was washing out): keep highlights below clipping.
- Silhouettes must read at game distance (~45 px per cell): exaggerate identifying features.
- **Prop library** `blender/assets/konetsuchi-props/` (produce, produce displays, records, clothes; see
  its README and JSON manifests). Use via `blender/kit.py`: call `kit.preload(group, ids...)` at the top
  of the script, then `kit.put(group, id, (x,y,z), units=<width in cells>, heading=<rad>)`. Assets are
  metric; size them against neighbouring old models. Use them where they read better than our own.
- The bathhouse interior rooms (entry, hallway, changing, bath, sauna) are the modelling standard for
  scale, proportions and finish; originals (`out/<room>-orig.png`, where present) are the inventory.

## Hard rules (the game depends on these)
- Keep every spot id, its `at` cell, `room` link and notes exactly. Keep every `R.block(...)` id and keep
  the resulting walkable cells the same (it's fine to change the model, not the grid). Keep the same
  `R.opening(...)` / `R.hit(...)` ids (move the boxes to wherever the object now is).
- Keep `Room(...)` cols/rows. Keep the `R.camera(...)` call/target unless the projection test fails; the
  printed `PROJECTION` corners must all stay inside 0..1.
- Edit only your own room scripts. You may create new helper modules named `blender/<yourroom>_parts.py`
  or a module named in your assignment. **Do not edit** `clay.py`, `room_kit.py`, `props.py`, `goods.py`,
  `apply_meta.py`, `build.sh`, anything in `src/`, `tests/`, `public/` by hand. (Reading them is fine;
  `goods.py` has ready clay models of vegetables, bread, milk bottles, crates, a cash register, paper
  bags; `modern.py` has mall/station pieces; `props.py` has bench/basket/plant/vending/stool.)
- Do NOT run `./build.sh` or `blender/apply_meta.py`, do not git commit/push. The lead integrates.
- Do not touch characters/hero art.

## API cheat sheet (read `blender/room_kit.py`, `blender/clay.py` for details)
- Coordinates: x = column (0..cols), y = depth (0 = front edge, rows = back wall), z = up, 1 unit = 1 cell.
  Cell (col c, row r) covers x in [c, c+1], y in [rows-1-r, rows-r] (row 0 is at the BACK).
- `rbox(name, x0,y0,z0, x1,y1,z1, mat, r=bevel)`, `blob(name, x,y,z, sx,sy,sz, mat, rot=)` (sizes are
  diameters), `cyl(name, x,y,z0,z1, radius, mat, verts=, rot=, r_top=)`, `torus(...)`, `clay.text(...)`,
  `clay.sign(...)`, `clay.noren(...)`, `clay.kawara_back/side(...)`, `clay.glass()` (real transparent
  glass), `clay.point_light(...)`. Object names must be unique.
- `R.mat(name, '#hex', rough=, coat=, bump=, scale=, sss=, sheen=, metallic=, emit=clay.hexrgb(..), emit_strength=)`.
  `R.M[...]` is the shared palette (wood, wood_light, wood_dark, plaster, stone, roof, paper, brass, ...).
- Emissive "glass" panels look like blank white boards — use `clay.glass()` with a lit interior behind.
- Outdoor/flat-camera rooms: the level camera is high, so a far sky falls off-frame. Put a vertical
  "stage backdrop" sky panel ~9 units behind the back edge with flat hills/clouds in front of it (see
  `blender/lanes.py`, which was just redone this way and is the quality bar for outdoor rooms).

## Workflow per room
1. Look at `out/<room>-orig.png` and the current `out/<room>.png`; list what is missing.
2. Edit `blender/<room>.py` (script names use underscores: mall_food.py etc.).
3. Preview: `/Applications/Blender.app/Contents/MacOS/Blender --background --python blender/<room>.py -- --preview 2>&1 | grep -E "Error|Traceback|line [0-9]+|PROJECTION|BLOCKED"`
   then Read `out/<room>-preview.png` (720x405). For detail checks render full and crop.
4. Iterate until it reads like the original. Check the BLOCKED list still matches the original rects
   (compare with `git show HEAD:public/maps/<room>.json`).
5. Final full render: same command without `--preview` (takes a few minutes; writes public/art + map).
   Then Read `out/<room>.png` to confirm.
6. Report: per room, what you added, final PROJECTION, and confirm spots/blocks unchanged.

Blender runs on 10 cores shared with other agents: render one room at a time.
