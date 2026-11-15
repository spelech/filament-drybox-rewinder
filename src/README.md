# Wildone 4L Cereal Drybox Auto-Rewinder Models

| Script | STEP Output | STL / 3MF Output | Purpose |
| --- | --- | --- | --- |
| `base_cradle.py` | `STEP/base_cradle.step` | `STL/base_cradle.stl` | One-piece Wildone 4L lid-insert base tray with rigid A-frame towers, drop-in trunnion slots, desiccant pockets, and PTFE guide port |
| `axle_shaft.py` | `STEP/axle_shaft.step` | `STL/axle_shaft.stl` | Stationary 8mm central axle with keyed anti-rotation flats, 608 bearing shoulders, and spring spline |
| `torsion_spring.py` | `STEP/torsion_spring.step` | `STL/torsion_spring.stl` | Compliant spiral torsion spring & slipping-clutch cartridge (stack 2x inside drum) |
| `rewinder_drum.py` | `STEP/rewinder_drum.step` | `STL/rewinder_drum.stl` | Universal spool hub drum with dual 608 bearing pockets, internal clutch detents, and bayonet locking ridges |
| `spool_nut.py` | `STEP/spool_nut.step` | `STL/spool_nut.stl` | Quick-lock conical spool centering nut (fits 52–76mm spool bores) |
| `bearing_608.py` | `STEP/bearing_608.step` | — | Reference 608 ball bearing (McMaster-Carr 5972K222, 8x22x7mm) |
| `drybox_rewinder_assembly.py` | `STEP/drybox_rewinder_assembly.step` | `STL/drybox_rewinder_assembly.stl`, `3MF/drybox_rewinder_assembly.3mf` | Full assembled drybox rewinder mechanism |

Build: run `PYTHONPATH=src python src/drybox_rewinder_assembly.py` from `F:\CAD\Drybox`.
