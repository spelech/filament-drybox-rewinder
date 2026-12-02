# System Architecture & Physics Simulation (`v0.9.5`)

<script setup lang="ts">
import { withBase } from 'vitepress';
</script>

This page documents the mechanical architecture, closed-loop Prusa MMU3 retraction simulation, and Design for Assembly (DFA) invariants.

---

## 1. Mechanical Topology

```mermaid
flowchart TD
    subgraph Container["Inverted 4L Airtight Container"]
        WallL["Left Sidewall (-Y)<br>Chiral dx = +6.0 mm Bolt"]
        WallR["Right Sidewall (+Y)<br>Chiral dx = -6.0 mm Bolt"]
        Spout["Inverted Spout Flap<br>4 mm PTFE Collet"]
    end

    subgraph Spindle["Stationary Steel Spindle"]
        PuckL["Left U-Slot Puck (8.36 mm)<br>+ Captive M3 Keeper Pin"]
        PuckR["Right Hex-Slot Puck (13.10 mm)<br>+ Captive M3 Keeper Pin"]
        Rod["5/16-18 Steel Rod (76.2 mm)<br>+ Inner-Race-Clamped Nuts"]
    end

    subgraph Core["Rotating PVC Rewinder Core"]
        Brg["Dual 608RS Bearings"]
        Springs["4-Stage PETG Spiral Springs<br>k = 7.55 N*mm/rad"]
        Clutch["4-Pawl Slipping Clutch<br>Tc = 120 N*mm"]
        PVC["Reversible 1-1/2 in Sch 40 PVC<br>44.45 mm Length"]
        Clamp["Tangential M3 Spool Clamp"]
    end

    WallL --> PuckL
    WallR --> PuckR
    PuckL & PuckR --> Rod
    Rod --> Brg & Springs
    Springs --> Clutch --> PVC
    Brg --> PVC --> Clamp --> Spout
```

---

## 2. Closed-Loop MMU3 Retraction Simulation

The simulation suite in `sim/spring_mechanics.py` and `sim/spool_dynamics.py` models Euler-Bernoulli spiral blade bending, 4-stage series coupling, 4-pawl ratcheting slip torque, PTFE capstan friction, and dynamic rotational inertia across full (`1000 g`) and near-empty (`150 g`) spools.

| Parameter | Value | Engineering Margin |
| :--- | :--- | :--- |
| **PVC Inner Bore (`ID`)** | `40.64 mm` (`1-1/2"` Sch 40) | `0.72 mm` radial clearance around `Ø39.20 mm` springs |
| **4-Stage Series Stiffness (`k_total`)** | `7.55 N·mm/rad` | Smooth linear torque build across `>2.5` turns |
| **Calibrated Slip Torque (`Tc`)** | `120.0 N·mm` | `< 1.8 N` peak filament pull at extruder gears |
| **MMU3 Unload Length** | `450 mm` | `100%` slack uptake on both full and empty spools |
| **PETG Bending Stress at Slip** | `< 28 MPa` | `> 1.8x` yield safety factor below PETG yield (`~50 MPa`) |
| **Steel Keeper Pin Shear/Bending SF** | `> 50x` | `M3` alloy steel bolt spans `8.36 / 13.10 mm` slot |

<figure class="render-card" style="max-width: 680px; margin: 1.5rem 0;">
  <img :src="withBase('/images/sim_v9_pvc_validation.png')" alt="MMU3 Physics Simulation Validation Curves" loading="lazy" />
  <figcaption>Closed-loop simulation trajectories verifying spring torque, clutch slip ceiling, and 450 mm MMU3 retraction uptake.</figcaption>
</figure>

---

## 3. Poka-Yoke Mistake-Proofing Matrix

| Assembly Step | Potential Human Error | Physical Poka-Yoke Barrier |
| :--- | :--- | :--- |
| **Sidewall Puck Mounting** | Swapping Left and Right pucks | Upper `M3` hole shifts `+6.0 mm` vs `-6.0 mm` (`12 mm` bolt mismatch) + `L` and Hex face marks |
| **Spindle Drop-In** | Loading spool/springs `180°` backwards | `12.70 mm` hex nut fits `13.10 mm` Right slot but collides by `4.34 mm` with `8.36 mm` Left U-slot |
| **Spool Retention** | Losing small pins or snapping plastic latches | External `M3 x 16 mm` thumb-bolts stay captive inside outer brass heat-set inserts |
| **PVC Pipe Cut** | Inserting drilled PVC sleeve backwards | Radial `M3` holes sit symmetrically `3.50 mm` (`±18.725 mm`) from both ends (`0.0 mm³` asymmetry) |
| **Hex Nut Positioning** | Mis-measuring nut position on threaded rod | Both `5/16"-18` nuts clamp directly against opposite faces of right `608RS` inner race |
| **Clutch & Spring Stack** | Flipping `clutch_ring` or `clutch_drive_disc` | `-Z` `45°` keys (`Ø43.1 mm`) and blind-hex-to-round bore physically block inverted seating |
