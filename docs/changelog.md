# Changelog

All notable changes follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.9.6] - 2026-12-01

### Added
- [Step-by-Step Illustrated Assembly Manual](/assembly) with 6 HUD-annotated progressive CAD renders and 2 loopable animated `.gif` sequences.
- [Recorded Design for Assembly (DFA) Analysis](/dfa) backed by computational 3D B-Rep verification (`15/15` soldering-iron conical tip clearances = `0.000 mm³` clash, fastener stackup audit, and poka-yoke interference proofs).
- Dedicated [Bill of Materials](/bom) and integrated 3-hole pour-spout bulkhead drill template + `L`/Hex keeper markers on `drill_jig_sidewall`.

### Changed
- Consolidated `100%` of `M3` fasteners from 4 sizes down to **only 2 sizes**: `12x M3 x 8 mm` (all fixed mounts) and `3x M3 x 12 mm` SHCS (all thumbwheels).
- Added pull-against-shoulder insert steps on `spool_cone_clamp` (`11.2 mm` jaws) and `lid_ptfe_bulkhead_inner`, blind double-shear pin stops in both trunnion pucks, and `Ø44.60 mm` `360°` anti-inversion keys on `clutch_ring`.

## [0.9.5] - 2026-12-01

### Added
- Keyed Left (`8.36 mm` U-slot, `L` mark, `dx = +6.0 mm`) and Right (`13.10 mm` Hex-slot, Hex mark, `dx = -6.0 mm`) sidewall trunnion pucks with captive external `M3` keeper thumb-bolts.
- Full Design for Assembly (DFA / poka-yoke) keying across the reversible PVC sleeve (`±18.725 mm` holes), self-gauging inner-race-clamped `5/16"-18` axle (`76.20 mm`), planar `45°` `clutch_ring` anti-inversion tabs, and stepped blind-hex `clutch_drive_disc` cap.
- Tactile rim notches (`1, 2, 3, 2`) on the 4-stage PETG spiral spring pack (`Stage 2` and `Stage 4` identical).
- Reusable `90°` PVC hacksaw miter/drill box (`drill_jig_pvc`) and chiral sidewall drill jig (`drill_jig_sidewall`).
- Conformance against the caliper-measured 4L Skroam / Wildone container STEP (`Printables #1560430`).
- Multi-object `.3mf` and Prusa MK3.5S Input Shaper `.bgcode` single-plate kit (`Plate 1`, 16 parts) and shop-jig plate (`Plate 2`).
- VitePress living documentation site with embedded Three.js WebGL 3D viewer, interactive explode slider, and download hub.

## [0.8.1] - 2026-11-29

### Changed
- Restored wider upside-down lid-recess envelope with 4-stage Pareto-optimal PETG spiral springs.

## [0.8.0] - 2026-11-28

### Added
- Closed-loop MMU3 `450 mm` retraction physics simulation (`sim/spool_dynamics.py`, `sim/spring_mechanics.py`) and 4-stage PETG spring optimization suite.

## [0.7.0] - 2026-11-25

### Added
- Home Depot `5/16"-18` threaded rod + hex nut stationary spindle and flat-printable PETG spiral spring pack.

## [0.6.2] - 2026-11-22

### Added
- Calibrated 4-pawl slipping clutch carrier and Prusa MK3.5S Input Shaper build plates.

## [0.1.0] - 2026-11-15

### Added
- Initial SolidWorks prototype models and `build123d` parametric rewinder baseline.
