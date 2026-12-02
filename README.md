# 🧵 4L Cereal Container Auto-Rewinding Filament Drybox

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![CI Quality Gates](https://github.com/spelech/filament-drybox-rewinder/actions/workflows/ci.yml/badge.svg)](https://github.com/spelech/filament-drybox-rewinder/actions/workflows/ci.yml)
[![Docs & 3D Viewer](https://img.shields.io/badge/GitHub%20Pages-Live%203D%20Viewer%20%26%20Downloads-FF5F05)](https://spelech.github.io/filament-drybox-rewinder/)
[![Release](https://img.shields.io/github/v/release/spelech/filament-drybox-rewinder?include_prereleases)](https://github.com/spelech/filament-drybox-rewinder/releases)

> **Shelf-mounted, upside-down 4L Wildone / Skroam filament drybox with a `1-1/2"` Schedule 40 PVC core, 4-stage flat-printable PETG spiral springs, captive `M3` keeper-bolt trunnions, and full poka-yoke assembly keying for Prusa MK3.5S + MMU3 (`~450 mm` retraction).**

🌐 **[Open the Interactive 3D Viewer & Download Hub on GitHub Pages →](https://spelech.github.io/filament-drybox-rewinder/)**

![Full v0.9.5 Drybox Assembly](renders/v9_5_full_drybox_windowed.png)

---

## ✨ Key Engineering Highlights (`v0.9.5`)

- **Single-Plate Print Kit (`83.0 g` PETG, `3h 59m` on Prusa MK3.5S IS):** Print all 16 drybox parts flat on one `250 x 210 mm` bed with zero supports and zero slicer warnings.
- **Off-the-Shelf `1-1/2"` PVC + `5/16"-18` Steel Spine:** Uses a `44.45 mm` (`1-3/4"`) cut of `1-1/2"` Schedule 40 PVC pipe and a `76.20 mm` (`3.00"`) `5/16"-18` threaded rod (12 drybox axles from one `36"` hardware-store rod).
- **MMU3 `450 mm` Retraction Capture:** Four series-coupled flat PETG spiral springs (`k = 7.55 N·mm/rad`) and a calibrated `120 N·mm` 4-pawl slipping clutch rewind `>1.8` spool revolutions cleanly without over-torquing.
- **Captive `M3` Keeper-Bolt Trunnions:** Rigid Hex-slot (`13.10 mm`) and U-slot (`8.36 mm`) sidewall pucks lock the steel spindle underneath external `M3 x 16 mm` thumb-bolts that stay captive in brass heat-set inserts during spool swaps.
- **100% Poka-Yoke / DFA Mistake-Proofing:** Asymmetric slots, chiral `±6.0 mm` wall-bolt offsets, reversible PVC holes, inner-race-clamped hex nuts, and keyed clutch/spring interfaces make backwards assembly physically impossible.

| Keyed Trunnion Pucks & Steel Keeper Pins | Internal PVC & 4-Stage Spring Cutaway |
| :---: | :---: |
| ![Keyed Pucks](renders/v9_5_dfa_pucks_closeup.png) | ![Cutaway Section](renders/v9_5_dfa_cutaway_section.png) |

| Full Exploded Assembly | Plate 1: Complete 16-Part Drybox Kit |
| :---: | :---: |
| ![Exploded View](renders/v9_5_dfa_exploded_view.png) | ![Plate 1 Layout](renders/v9_5_plate1_layout.png) |

---

## 📦 Quick Downloads

| Package | File | Description |
| :--- | :--- | :--- |
| **Plate 1 (3MF)** | [`3MF/plate1_complete_drybox_v9.3mf`](3MF/plate1_complete_drybox_v9.3mf) | Multi-object PrusaSlicer plate with all 16 parts for one drybox |
| **Plate 2 (3MF)** | [`3MF/plate2_reusable_drill_jigs.3mf`](3MF/plate2_reusable_drill_jigs.3mf) | Reusable `90°` PVC hacksaw miter/drill box + sidewall drill jig |
| **Plate 1 (MK3.5S IS G-code)** | [`GCODE/plate1_complete_drybox_v9_mk35_is.bgcode`](GCODE/plate1_complete_drybox_v9_mk35_is.bgcode) | Ready-to-print PETG Binary G-code (`3h 59m`, `83.0 g`) |
| **Plate 2 (MK3.5S IS G-code)** | [`GCODE/plate2_reusable_drill_jigs_mk35_is.bgcode`](GCODE/plate2_reusable_drill_jigs_mk35_is.bgcode) | Ready-to-print shop jigs Binary G-code (`2h 21m`, `59.1 g`) |
| **Full CAD Assembly (STEP)** | [`STEP/full_drybox_with_box_and_spool.step`](STEP/full_drybox_with_box_and_spool.step) | Complete assembly with caliper-measured 4L bin and `1 kg` spool |
| **Rewinder Core (STEP)** | [`STEP/drybox_rewinder_assembly.step`](STEP/drybox_rewinder_assembly.step) | Rewinder core, keyed trunnions, and spout PTFE bulkhead |

Browse all release bundles (`.zip` archives with SHA-256 checksums) on the **[GitHub Releases](https://github.com/spelech/filament-drybox-rewinder/releases)** page or inspect models interactively on **[GitHub Pages](https://spelech.github.io/filament-drybox-rewinder/)**.

---

## 🛠️ Build & Verify from Source

```bash
# 1. Run deterministic physics & DFA invariant tests
pytest

# 2. Rebuild parametric STEP/STL/3MF models and WebGL .glb assets
PYTHONPATH=src uvx --from cadgen==0.7.21 python src/drybox_rewinder_assembly.py
PYTHONPATH=src uvx --from cadgen==0.7.21 python src/export_plates.py
PYTHONPATH=src uvx --from cadgen==0.7.21 python src/export_web_glb.py
PYTHONPATH=src uvx --from cadgen==0.7.21 python checks/verify_rewinder.py

# 3. Preview the VitePress documentation & 3D WebGL viewer locally
npm install
npm run docs:dev
```

---

## 📚 Documentation

- [**Step-by-Step Illustrated Assembly Manual (`ASSEMBLY.md`)**](ASSEMBLY.md): 6 progressive CAD build stages, animated stackup GIFs, and 10-second spool-swap procedure.
- [**Recorded Design for Assembly Analysis (`DFA.md`)**](DFA.md): Computational soldering-iron clearance audit, fastener stackups, Boothroyd-Dewhurst part-count analysis, and poka-yoke proofs.
- [**Bill of Materials (`BOM.md`)**](BOM.md): Hardware sourcing (`12x M3 x 8 mm` + `3x M3 x 12 mm` consolidated BOM) and printed PETG parts manifest.
- [**System Architecture (`ARCHITECTURE.md`)**](ARCHITECTURE.md): Mechanical topology, retraction sequence, and DFA invariants.
- [**CAD Module Reference (`src/README.md`)**](src/README.md): Parametric Python script map.
- [**Changelog (`CHANGELOG.md`)**](CHANGELOG.md): Revision history from `v0.1.0` through `v0.9.6`.
- [**Engineering Standards (`AGENTS.md`)**](AGENTS.md): Governed by [AgenticEngineeringToolbelt](https://github.com/spelech/AgenticEngineeringToolbelt).

---

## 📄 License

MIT © [Steven T. Pelech](LICENSE)
