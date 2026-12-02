# Parametric CAD Source Modules (`v0.9.5`)

Run all scripts from the repository root with `src` on `PYTHONPATH`.

| Script | STEP Output | Purpose |
| :--- | :--- | :--- |
| [spool_arm_left.py](spool_arm_left.py) | `STEP/spool_arm_left.step` | Keyed Left (`-Y`) sidewall `8.36 mm` U-slot trunnion puck (`L` mark, `dx = +6.0 mm` chiral bolt, captive `M3` keeper pin) |
| [spool_arm_right.py](spool_arm_right.py) | `STEP/spool_arm_right.step` | Keyed Right (`+Y`) sidewall `13.10 mm` Hex-slot trunnion puck (Hex mark, `dx = -6.0 mm` chiral bolt, captive `M3` keeper pin) |
| [base_cradle.py](base_cradle.py) | `STEP/base_cradle.step`, `STEP/lid_ptfe_bulkhead_outer.step` | Airtight `M3` heat-set downward spout PTFE bulkhead funnel and `4 mm` PTFE split-collet clamp |
| [pvc_pipe.py](pvc_pipe.py) | `STEP/pvc_pipe.step` | Reversible `1-1/2"` Schedule 40 PVC sleeve (`48.26 mm` OD / `40.64 mm` ID, cut to `44.45 mm` with symmetric `±18.725 mm` holes) |
| [pvc_bearing_plug.py](pvc_bearing_plug.py) | `STEP/pvc_bearing_plug.step` | Flush `-Z` `608RS` bearing end-plug with `Ø16.4 mm` self-gauging hex-nut clearance bore |
| [rewinder_drum.py](rewinder_drum.py) | `STEP/rewinder_drum.step` | Fixed centering flange, stepped `Ø44.0 -> Ø41.8 mm` anti-inversion clutch housing, and `+Z` `608RS` pocket |
| [spool_nut.py](spool_nut.py) | `STEP/spool_nut.step`, `STEP/m3_thumbwheel.step` | Tangential `M3` split-collar spool clamp (`50–75 mm` ID) and knurled press-fit `M3` thumbwheel |
| [petg_spring.py](petg_spring.py) | `STEP/petg_spring_stage1..4.step`, `STEP/clutch_drive_disc.step` | Flat-printable `Ø39.2 mm` 4-stage PETG spiral spring pack (`1, 2, 3, 2` tactile rim notches) and stepped blind-hex drive cap |
| [torsion_spring.py](torsion_spring.py) | `STEP/torsion_spring.step` | Calibrated `120 N·mm` 4-pawl slipping clutch ring with `-Z` planar `45°` anti-inversion keys |
| [drill_jigs.py](drill_jigs.py) | `STEP/drill_jig_sidewall.step`, `STEP/drill_jig_pvc.step` | Reusable chiral sidewall `M3` drill jig and `90°` PVC hacksaw miter/drill box |
| [drybox_rewinder_assembly.py](drybox_rewinder_assembly.py) | `STEP/drybox_rewinder_assembly.step`, `3MF/drybox_rewinder_assembly.3mf` | Assembled rewinder core, trunnions, and spout bulkhead |
| [render_full_showcase.py](render_full_showcase.py) | `STEP/full_drybox_with_box_and_spool.step`, `STEP/drybox_cutaway_section.step`, `STEP/drybox_exploded_view.step` | Full 4L container, cutaway, and exploded STEP assemblies |
| [export_plates.py](export_plates.py) | `3MF/plate1_complete_drybox_v9.3mf`, `3MF/plate2_reusable_drill_jigs.3mf` | Print-oriented `.stl` and multi-object `.3mf` build plates |
