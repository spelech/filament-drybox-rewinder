# Download Print & CAD Files (`v0.9.5`)

Download complete release bundles or individual `.3mf`, `.bgcode`, `.stl`, and `.step` files below.

---

## Release Archive Bundles (Recommended)

<div class="download-cards-grid">
  <div class="download-card">
    <div>
      <h3>📦 Print Plates Bundle (.3mf + .stl)</h3>
      <p>Includes multi-object PrusaSlicer Plate 1 (16-part drybox kit), Plate 2 (reusable shop jigs), and all 16 flat-oriented STL meshes.</p>
    </div>
    <a class="dl-btn" href="https://github.com/spelech/filament-drybox-rewinder/releases/download/v0.9.5/filament-drybox-rewinder-v0.9.5-print-plates.zip" data-testid="dl-bundle-plates">
      Download Print Plates (.zip)
    </a>
  </div>

  <div class="download-card">
    <div>
      <h3>⚡ Prusa MK3.5S IS G-Code (.bgcode)</h3>
      <p>Pre-sliced PETG Binary G-code for Prusa MK3.5S Input Shaper (0.20 mm Structural, 3 perimeters, zero slicer warnings).</p>
    </div>
    <a class="dl-btn" href="https://github.com/spelech/filament-drybox-rewinder/releases/download/v0.9.5/filament-drybox-rewinder-v0.9.5-mk35s-bgcode.zip" data-testid="dl-bundle-bgcode">
      Download MK3.5S G-Code (.zip)
    </a>
  </div>

  <div class="download-card">
    <div>
      <h3>📐 Parametric CAD Bundle (.step)</h3>
      <p>Complete ISO-10303-21 STEP assemblies, cutaway/exploded views, individual part STEPs, and backup v9.3 snap-detent pucks.</p>
    </div>
    <a class="dl-btn" href="https://github.com/spelech/filament-drybox-rewinder/releases/download/v0.9.5/filament-drybox-rewinder-v0.9.5-step-cad.zip" data-testid="dl-bundle-step">
      Download STEP CAD (.zip)
    </a>
  </div>
</div>

---

## Multi-Object Build Plates

| Build Plate | Slicer Plate | Merged Mesh | MK3.5S IS G-Code | Print Specs |
| :--- | :---: | :---: | :---: | :--- |
| **Plate 1: Complete 1-Box Kit** (16 parts) | [`.3mf`](https://github.com/spelech/filament-drybox-rewinder/raw/main/3MF/plate1_complete_drybox_v9.3mf) | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/plate1_complete_drybox_v9.stl) | [`.bgcode`](https://github.com/spelech/filament-drybox-rewinder/raw/main/GCODE/plate1_complete_drybox_v9_mk35_is.bgcode) | `83.0 g` · `3h 59m` |
| **Plate 2: Reusable Shop Jigs** (2 parts) | [`.3mf`](https://github.com/spelech/filament-drybox-rewinder/raw/main/3MF/plate2_reusable_drill_jigs.3mf) | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/plate2_reusable_drill_jigs.stl) | [`.bgcode`](https://github.com/spelech/filament-drybox-rewinder/raw/main/GCODE/plate2_reusable_drill_jigs_mk35_is.bgcode) | `59.1 g` · `2h 21m` |

---

## Individual Parts (Flat `.stl` & Parametric `.step`)

| Part Name | Qty | Files | Key Feature |
| :--- | :---: | :---: | :--- |
| **Left U-Slot Trunnion Puck** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/trunnion_puck_left_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/spool_arm_left.step) | `8.36 mm` U-slot, `L` mark, `dx = +6 mm` |
| **Right Hex-Slot Trunnion Puck** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/trunnion_puck_right_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/spool_arm_right.step) | `13.10 mm` Hex-slot, Hex mark, `dx = -6 mm` |
| **Fixed Clutch & Cone Cap** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/pvc_cap_fixed_clutch_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/rewinder_drum.step) | Stepped anti-flip bore + `+Z` `608RS` pocket |
| **Tangential Spool Cone Clamp** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/spool_cone_clamp_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/spool_nut.step) | Centers `50–75 mm` spool bores |
| **PVC Bearing End-Plug** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/pvc_bearing_plug_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/pvc_bearing_plug.step) | `Ø16.4 mm` self-gauging hex-nut bore |
| **4-Pawl Slipping Clutch Ring** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/clutch_ring_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/torsion_spring.step) | `120 N·mm` slip torque, `-Z` `45°` keys |
| **Clutch Drive Cap** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/clutch_drive_disc_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/clutch_drive_disc.step) | Blind-hex anti-inversion socket |
| **PETG Spiral Spring Stage 1** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/petg_spring_stage1_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/petg_spring_stage1.step) | `1` rim notch (`5/16-18` hex anchor) |
| **PETG Spiral Spring Stage 2 / 4** | `2` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/petg_spring_stage2_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/petg_spring_stage2.step) | `2` rim notches (`Stage 2` & `4` identical) |
| **PETG Spiral Spring Stage 3** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/petg_spring_stage3_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/petg_spring_stage3.step) | `3` rim notches |
| **Spout PTFE Bulkhead (Inner)** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/lid_ptfe_bulkhead_inner_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/base_cradle.step) | Smooth entry funnel + `2x M3` inserts |
| **Spout PTFE Bulkhead (Outer)** | `1` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/lid_ptfe_bulkhead_outer_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/lid_ptfe_bulkhead_outer.step) | `4 mm` OD PTFE tube collet |
| **Knurled M3 Thumbwheel** | `3` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/m3_thumbwheel_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/m3_thumbwheel.step) | `2x` keeper pins + `1x` spool clamp |
| **Sidewall M3 Drill Jig** | `1*` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/drill_jig_sidewall_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/drill_jig_sidewall.step) | Reusable chiral `+6 mm` wall drill guide |
| **PVC Hacksaw Miter & Drill Box** | `1*` | [`.stl`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STL/print_ready/drill_jig_pvc_flat.stl) · [`.step`](https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/drill_jig_pvc.step) | Reusable `44.45 mm` cut + `±18.725 mm` drill |
