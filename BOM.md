# Bill of Materials (`v0.9.6`)

Complete off-the-shelf hardware and 3D-printed parts manifest for one **4L Cereal Container Auto-Rewinding Filament Drybox** (see [`ASSEMBLY.md`](ASSEMBLY.md) for illustrated build instructions and [`DFA.md`](DFA.md) for fastener stackup proofs).

---

## 1. Off-the-Shelf Hardware (Per Drybox)

All `M3` fasteners consolidate into **only two standard screw lengths** (`12x M3 x 8 mm` fixed screws and `3x M3 x 12 mm` thumbwheel screws) so bolts cannot be mixed up on the workbench.

| Item | Qty | Specification | Exact Cut / Dimension | Role in Assembly |
| :--- | :---: | :--- | :--- | :--- |
| **4L Cereal Container** | `1` | Wildone or Skroam `4L` airtight dispenser | Calipered `Printables #1560430` profile | Inverted shelf-mounted drybox enclosure |
| **Schedule 40 PVC Pipe** | `1` | `1-1/2"` nominal (`48.26 mm` OD, `40.64 mm` ID) | Cut to **`44.45 mm` (`1-3/4"`)** in `drill_jig_pvc` | Reversible rotating rewinder drum sleeve (~13 per `2 ft` stick) |
| **Threaded Steel Rod** | `1` | `5/16"-18` zinc-plated steel rod | Cut to **`76.20 mm` (`3.00"`)** | Stationary spindle axle (exact `12` axles per `36"` rod) |
| **Steel Hex Nuts** | `2` | `5/16"-18` ASME hex (`1/2"` = `12.70 mm` AF) | `6.75 mm` thick | `1x` Stage 1 spring anchor + `1x` Right Hex-slot anti-rotation key |
| **608RS Ball Bearings** | `2` | `8 x 22 x 7 mm` rubber-sealed radial bearings | Standard skate bearing | Low-drag support at both ends of the PVC drum |
| **M3 Brass Heat-Set Inserts** | `15` | `M3 x 4.0 mm` L x `4.5 mm` OD (Voron / Ruthex) | `Ø4.0 mm` pilot bores | `4x` Left puck, `4x` Right puck, `2x` drum cap, `2x` plug, `1x` clamp, `2x` spout |
| **M3 x 8 mm BHCS / SHCS** | `12` | Button-head or socket-head cap screws | `8.0 mm` thread length | **All fixed mounts:** `6x` sidewall pucks + `4x` radial PVC + `2x` spout bulkhead |
| **M3 x 12 mm SHCS** | `3` | Socket-head cap screws (`Ø5.5 mm` head) | `12.0 mm` shank length | **All thumbwheels:** `2x` captive trunnion keeper pins + `1x` spool cone clamp |
| **PTFE Tubing** | `1` | `4.0 mm` OD x `2.5 mm` ID (`1.75 mm` filament) | Length to MMU3 buffer/selector | Airtight downward feed through spout collet |

---

## 2. Printed PETG Parts Manifest (`Plate 1` — `83.0 g`, `3h 59m` on Prusa MK3.5S IS)

Print **PETG** (`0.20 mm STRUCTURAL`, `3` perimeters, `25%` gyroid infill, `0` supports). Do not substitute PLA for the spiral springs.

| Printed Part | Qty | Flat Print STL | Heat-Set Inserts | Key DFA Feature |
| :--- | :---: | :--- | :---: | :--- |
| `trunnion_puck_left` | `1` | [`STL/print_ready/trunnion_puck_left_flat.stl`](STL/print_ready/trunnion_puck_left_flat.stl) | `4x M3` (`3` wall + `1` outer keeper) | `8.36 mm` U-slot, `L` mark, `dx = +6.0 mm` key, blind keeper stop |
| `trunnion_puck_right` | `1` | [`STL/print_ready/trunnion_puck_right_flat.stl`](STL/print_ready/trunnion_puck_right_flat.stl) | `4x M3` (`3` wall + `1` outer keeper) | `13.10 mm` Hex-slot, Hex mark, `dx = -6.0 mm` key, blind keeper stop |
| `pvc_cap_fixed_clutch` | `1` | [`STL/print_ready/pvc_cap_fixed_clutch_flat.stl`](STL/print_ready/pvc_cap_fixed_clutch_flat.stl) | `2x M3` (radial `0°/180°`) | Fixed cone + `12`-detent clutch bore + stepped anti-flip collar |
| `spool_cone_clamp` | `1` | [`STL/print_ready/spool_cone_clamp_flat.stl`](STL/print_ready/spool_cone_clamp_flat.stl) | `1x M3` (`-X` jaw, pull-against-step) | `11.2 mm` tangential C-clamp (`50–75 mm` spool ID) |
| `pvc_bearing_plug` | `1` | [`STL/print_ready/pvc_bearing_plug_flat.stl`](STL/print_ready/pvc_bearing_plug_flat.stl) | `2x M3` (radial `0°/180°`) | `Ø16.4 mm` self-gauging hex-nut clearance bore |
| `clutch_ring` | `1` | [`STL/print_ready/clutch_ring_flat.stl`](STL/print_ready/clutch_ring_flat.stl) | `0` | `120 N·mm` 4-pawl clutch + `Ø44.6 mm` `360°` anti-inversion keys |
| `clutch_drive_disc` | `1` | [`STL/print_ready/clutch_drive_disc_flat.stl`](STL/print_ready/clutch_drive_disc_flat.stl) | `0` | Stepped blind-hex socket blocks upside-down seating |
| `petg_spring_stage1` | `1` | [`STL/print_ready/petg_spring_stage1_flat.stl`](STL/print_ready/petg_spring_stage1_flat.stl) | `0` | **`1` rim notch** + `5/16"-18` hex anchor hub |
| `petg_spring_stage2` / `4` | `2` | [`STL/print_ready/petg_spring_stage2_flat.stl`](STL/print_ready/petg_spring_stage2_flat.stl) | `0` | **`2` rim notches** (`Stage 2` & `Stage 4` 100% interchangeable) |
| `petg_spring_stage3` | `1` | [`STL/print_ready/petg_spring_stage3_flat.stl`](STL/print_ready/petg_spring_stage3_flat.stl) | `0` | **`3` rim notches** |
| `lid_ptfe_bulkhead_inner` | `1` | [`STL/print_ready/lid_ptfe_bulkhead_inner_flat.stl`](STL/print_ready/lid_ptfe_bulkhead_inner_flat.stl) | `2x M3` (top pull-against-step) | Bell-mouth internal filament entry funnel |
| `lid_ptfe_bulkhead_outer` | `1` | [`STL/print_ready/lid_ptfe_bulkhead_outer_flat.stl`](STL/print_ready/lid_ptfe_bulkhead_outer_flat.stl) | `0` | Counterbored external `4 mm` PTFE split-collet clamp |
| `m3_thumbwheel` | `3` | [`STL/print_ready/m3_thumbwheel_flat.stl`](STL/print_ready/m3_thumbwheel_flat.stl) | `0` | Press-fits onto all `3x` `M3 x 12 mm` SHCS heads |

---

## 3. Reusable Shop Jigs (`Plate 2` — Print Once for All `5+` MMU3 Dryboxes)

| Printed Jig | Qty | Flat Print STL | Purpose |
| :--- | :---: | :--- | :--- |
| `drill_jig_pvc` | `1` | [`STL/print_ready/drill_jig_pvc_flat.stl`](STL/print_ready/drill_jig_pvc_flat.stl) | `90°` hacksaw miter box (`44.45 mm` = `1-3/4"` stop) + `4x Ø3.25 mm` symmetric radial drill guides |
| `drill_jig_sidewall` | `1` | [`STL/print_ready/drill_jig_sidewall_flat.stl`](STL/print_ready/drill_jig_sidewall_flat.stl) | Chiral `-Y` / `+Y` sidewall `M3` drill guide (`L` & Hex keeper marks) + integrated 3-hole spout-flap bulkhead template |
