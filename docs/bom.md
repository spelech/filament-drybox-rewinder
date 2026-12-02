# Bill of Materials (`v0.9.6`)

Complete hardware and printed-parts manifest for one **4L Cereal Container Auto-Rewinding Filament Drybox** (see [Illustrated Assembly Manual](/assembly) and [DFA Analysis](/dfa)).

---

## 1. Off-the-Shelf Hardware (Per Drybox)

All `M3` fasteners consolidate into **only two standard screw lengths** (`12x M3 x 8 mm` fixed screws and `3x M3 x 12 mm` thumbwheel screws).

| Item | Qty | Specification | Exact Cut / Size | Role |
| :--- | :---: | :--- | :--- | :--- |
| **4L Cereal Container** | `1` | Wildone or Skroam `4L` dispenser | Calipered `#1560430` profile | Inverted drybox enclosure |
| **Schedule 40 PVC Pipe** | `1` | `1-1/2"` nominal (`48.26 mm` OD) | **`44.45 mm` (`1-3/4"`)** | Reversible rotating drum sleeve |
| **Threaded Steel Rod** | `1` | `5/16"-18` zinc-plated steel | **`76.20 mm` (`3.00"`)** | Stationary spindle (`12` per `36"` rod) |
| **Steel Hex Nuts** | `2` | `5/16"-18` (`1/2"` = `12.70 mm` AF) | `6.75 mm` thick | Spring anchor + Right Hex-slot key |
| **608RS Ball Bearings** | `2` | `8 x 22 x 7 mm` sealed radial | Standard skate size | Dual low-friction drum bearings |
| **M3 Brass Inserts** | `15` | `M3 x 4.0 mm` L x `4.5 mm` OD | `Ø4.0 mm` pilot bores | `8x` pucks, `4x` PVC ends, `1x` clamp, `2x` spout |
| **M3 x 8 mm BHCS/SHCS** | `12` | Button or socket head cap screws | `8.0 mm` thread length | **All fixed mounts:** `6x` wall + `4x` PVC + `2x` spout |
| **M3 x 12 mm SHCS** | `3` | Socket-head cap screws (`Ø5.5 mm` head) | `12.0 mm` shank length | **All thumbwheels:** `2x` keepers + `1x` clamp |
| **PTFE Tubing** | `1` | `4.0 mm` OD x `2.5 mm` ID | Length to MMU3 | Downward filament feed path |

---

## 2. Printed PETG Parts (`Plate 1` — `83 g`, `3h 59m` on Prusa MK3.5S IS)

Print **PETG** (`0.20 mm STRUCTURAL`, `3` perimeters, `25%` gyroid infill, `0` supports).

| Part | Qty | Files | Inserts | Key DFA Feature |
| :--- | :---: | :---: | :---: | :--- |
| `trunnion_puck_left` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/trunnion_puck_left_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/spool_arm_left.step) | `4` | `8.36 mm` U-slot, `L` mark, `dx = +6 mm` |
| `trunnion_puck_right` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/trunnion_puck_right_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/spool_arm_right.step) | `4` | `13.10 mm` Hex-slot, Hex mark, `dx = -6 mm` |
| `pvc_cap_fixed_clutch` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/pvc_cap_fixed_clutch_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/rewinder_drum.step) | `2` | Fixed cone + `12`-detent clutch bore |
| `spool_cone_clamp` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/spool_cone_clamp_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/spool_nut.step) | `1` | `11.2 mm` pull-against-step C-clamp |
| `pvc_bearing_plug` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/pvc_bearing_plug_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/pvc_bearing_plug.step) | `2` | `Ø16.4 mm` self-gauging nut clearance bore |
| `clutch_ring` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/clutch_ring_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/torsion_spring.step) | `0` | `120 N·mm` clutch + `Ø44.6 mm` `360°` keys |
| `clutch_drive_disc` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/clutch_drive_disc_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/clutch_drive_disc.step) | `0` | Blind-hex anti-inversion cap |
| `petg_spring_stage1` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/petg_spring_stage1_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/petg_spring_stage1.step) | `0` | `1` rim notch (`5/16-18` hex anchor) |
| `petg_spring_stage2` / `4` | `2` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/petg_spring_stage2_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/petg_spring_stage2.step) | `0` | `2` rim notches (`Stage 2` & `4` identical) |
| `petg_spring_stage3` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/petg_spring_stage3_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/petg_spring_stage3.step) | `0` | `3` rim notches |
| `lid_ptfe_bulkhead_inner` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/lid_ptfe_bulkhead_inner_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/base_cradle.step) | `2` | Top-pressed pull-against-step funnel |
| `lid_ptfe_bulkhead_outer` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/lid_ptfe_bulkhead_outer_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/lid_ptfe_bulkhead_outer.step) | `0` | Counterbored `4 mm` PTFE collet |
| `m3_thumbwheel` | `3` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/m3_thumbwheel_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/m3_thumbwheel.step) | `0` | `1.2 mm` web for all `3x M3 x 12 mm` SHCS |

---

## 3. Reusable Shop Jigs (`Plate 2` — Print Once for All `5+` Dryboxes)

| Jig | Qty | Files | Role |
| :--- | :---: | :---: | :--- |
| `drill_jig_pvc` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/drill_jig_pvc_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/drill_jig_pvc.step) | `90°` hacksaw miter box (`44.45 mm` cut) + `4x Ø3.25 mm` drill bushings |
| `drill_jig_sidewall` | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/drill_jig_sidewall_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/drill_jig_sidewall.step) | Chiral wall drill guide (`L` & Hex marks) + integrated 3-hole spout template |
