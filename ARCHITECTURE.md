# System Architecture (`v0.9.5`)

This document defines the mechanical, kinematic, and software architecture for the **4L Cereal Container Auto-Rewinding Filament Drybox** (`v0.9.5`).

---

## 1. System Topology

The system mounts a standard `1 kg` filament spool upside-down inside a Wildone or Skroam `4L` airtight cereal container. A 4-stage PETG spiral spring pack inside a `1-1/2"` Schedule 40 PVC core absorbs `~450 mm` Prusa MMU3 retractions without tangling.

```mermaid
flowchart TD
    subgraph Container["Inverted 4L Airtight Container"]
        WallL["Left Sidewall (-Y)<br>3x M3 Bolts (dx = +6.0 mm key)"]
        WallR["Right Sidewall (+Y)<br>3x M3 Bolts (dx = -6.0 mm key)"]
        Spout["Inverted Pour Spout Cap<br>Downward 4 mm PTFE Port"]
    end

    subgraph Spindle["Stationary Spindle & Trunnions"]
        PuckL["Left U-Slot Puck (8.36 mm)<br>+ Captive M3 Keeper Pin"]
        PuckR["Right Hex-Slot Puck (13.10 mm)<br>+ Captive M3 Keeper Pin"]
        Rod["5/16-18 Threaded Steel Rod (76.2 mm)<br>+ Inner-Race-Clamped Hex Nuts"]
    end

    subgraph Hub["Rotating PVC Rewinder Core"]
        Bearings["Dual 608RS Ball Bearings"]
        Springs["4-Stage Flat PETG Spiral Springs<br>(k = 7.55 N*mm/rad)"]
        Clutch["4-Pawl Slipping Clutch Ring<br>(Tc = 120 N*mm)"]
        PVC["Reversible 1-1/2 in Sch 40 PVC Pipe<br>(44.45 mm length)"]
        SpoolClamp["Tangential M3 Spool Cone Clamp<br>(50 to 75 mm Spool ID)"]
    end

    WallL --> PuckL
    WallR --> PuckR
    PuckL & PuckR --> Rod
    Rod --> Bearings & Springs
    Springs --> Clutch --> PVC
    Bearings --> PVC
    PVC --> SpoolClamp
    SpoolClamp --> Spout
```

---

## 2. Kinematic Power & Retraction Sequence

```mermaid
sequenceDiagram
    autonumber
    participant Extruder as Prusa MK3.5S + MMU3
    participant Spool as 1 kg Filament Spool
    participant PVC as 1-1/2 in PVC Drum
    participant Clutch as 120 N*mm 4-Pawl Clutch
    participant Springs as 4-Stage PETG Springs
    participant Rod as Stationary 5/16-18 Axle

    Extruder->>Spool: Pull filament downward through spout PTFE tube
    Spool->>PVC: Rotate drum forward on dual 608RS bearings
    PVC->>Clutch: Wind 4-stage spring pack up to 120 N*mm
    Clutch->>Springs: Hold preload torque against stationary 5/16-18 axle
    Note over Clutch,Springs: Excess forward payout slips ratcheting pawls safely
    Extruder->>Spool: Unload 450 mm filament during MMU3 toolchange
    Springs->>PVC: Unwind ~1.8 turns to rewind slack onto spool
    PVC->>Rod: Transfer reaction torque into Right Hex-Slot trunnion
```

---

## 3. Design for Assembly (DFA / Poka-Yoke) Invariants

Every assembly interface enforces physical mistake-proofing:

1. **Chiral Sidewall Pucks (`12 mm` Bolt Mismatch):** The upper `M3` mounting hole shifts `dx = +6.0 mm` on the Left puck (`L` mark) and `dx = -6.0 mm` on the Right puck (Hex mark). Flipping the single sidewall drill jig (`drill_jig_sidewall`) from `-Y` to `+Y` drills both walls accurately while blocking puck swaps.
2. **Spindle Direction Keying (`4.34 mm` Hex Interference):** The `12.70 mm` (`1/2"`) steel hex nut drops only into the `13.10 mm` Right Hex-slot and cannot enter the `8.36 mm` Left U-slot. You cannot install the directional spring pack backwards relative to the `+X` PTFE spout exit.
3. **Captive External `M3 x 16 mm` Keeper Pins:** Steel `M3` thumb-bolts thread from outside the container through brass heat-set inserts in the `4.0 mm` outer puck walls, passing `~0.3 mm` below the steel rod and hex nut. Back each bolt out `5 mm` to release the spool while keeping the bolt captive.
4. **100% Reversible PVC Sleeve:** Radial `M3` fastener holes sit `3.50 mm` (`±18.725 mm`) from both ends of the `44.45 mm` (`1-3/4"`) PVC pipe. Either end mates identically with either cap.
5. **Self-Gauging Bearing Inner-Race Clamp:** Both `5/16"-18` hex nuts tighten directly against opposite faces of the right `608RS` bearing inner race through the `Ø16.4 mm` clearance bore in `pvc_bearing_plug`. You need no ruler or caliper to position the nuts on the threaded rod.
6. **Anti-Inversion Spring & Clutch Stack:** Planar `45°` keys on `clutch_ring` (`Ø43.1 mm`) and a blind-hex-to-round stepped bore on `clutch_drive_disc` physically block upside-down insertion. Rim notches (`1, 2, 3, 2`) identify spring stages (`Stage 2` and `Stage 4` are identical).

---

## 4. Repository Module Layout

- [`src/`](src/README.md): Parametric `build123d` / `cadgen` generators, build-plate packer, and WebGL `.glb` exporter.
- [`sim/`](sim/spool_dynamics.py): Closed-loop Euler-beam spiral spring mechanics and MMU3 retraction physics simulation.
- [`checks/`](checks/verify_rewinder.py): Automated solid-geometry bounding-box, volume, and zero-topology-error verification.
- [`tests/`](tests/): Deterministic `pytest` physics/geometry test suite and Playwright multi-browser WebGL verification.
- [`docs/`](docs/index.md): VitePress living documentation site, interactive Three.js 3D viewer, and download hub.
- [`3MF/`](3MF/) & [`GCODE/`](GCODE/): Multi-object PrusaSlicer `.3mf` plates and Prusa MK3.5S Input Shaper `.bgcode` files.
- [`STEP/`](STEP/) & [`STL/`](STL/): Parametric CAD exchange models and flat-oriented print meshes.
