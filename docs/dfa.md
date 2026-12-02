# Recorded Design for Assembly (DFA) Analysis (`v0.9.6`)

Authoring the step-by-step [Illustrated Assembly Manual](/assembly) forced a complete physical and computational **Design for Assembly (DFA)** audit across tool clearances, fastener thread engagement, insert pull-out polarity, fastener SKU count, and poka-yoke mistake-proofing.

Every metric on this page is verified automatically by `checks/run_dfa_audit.py`.

---

## 1. Closed-Loop DFA Verification Workflow

```mermaid
flowchart LR
    S1["1. Step-by-Step Manual - Bench and Tool Walkthrough"] --> S2["2. 3D B-Rep DFA Engine - run_dfa_audit.py"]
    S2 --> C1["15x Soldering-Iron Cone Clearance Checks"]
    S2 --> C2["15x M3 Stackup and Pull-Shoulder Checks"]
    S2 --> C3["360-Deg Poka-Yoke Interference Checks"]
    C1 & C2 & C3 --> S3["3. Physical CAD Refinements - v0.9.5 to v0.9.6"]
    S3 --> S4["4. Verified Assembly Manual and 2-SKU BOM"]
```

---

## 2. Five Physical CAD Improvements Driven by This DFA Analysis (`v0.9.5 -> v0.9.6`)

Walking through each assembly step with real tool envelopes and exact screw-length stackups uncovered **five physical assembly issues** in `v0.9.5`, all resolved in `v0.9.6`:

| # | Sub-Assembly | Issue Uncovered During Manual Walkthrough (`v0.9.5`) | Permanent Physical Fix (`v0.9.6`) |
| :---: | :--- | :--- | :--- |
| **1** | `spool_cone_clamp` | `19.0 mm` clamp jaws + `1.7 mm` knob web created a `12.4 mm` dead span, leaving an outer-pressed `4.0 mm` brass insert `0.7 mm` out of screw reach. | Narrowed jaws to **`11.2 mm`** with an internal `Ø3.4 mm` pull-stop shoulder and `1.2 mm` knob web; **`M3 x 12 mm` SHCS** engages `100%` (`4.0 mm`) of threads in compression. |
| **2** | `lid_ptfe_bulkhead` | `2x` brass inserts pressed into the `Z = 0` sealing face loaded melted PETG in **pull-out** tension when tightened from below. | Inverted `lid_ptfe_bulkhead_inner` to **top-pressed pull-against-shoulder** (`1.50 mm` solid step) + `1.80 mm` outer counterbores for **`M3 x 8 mm`**. |
| **3** | Sidewall Pucks & Keepers | `M3 x 10 mm` wall screws protruded `+1.72 mm` past the `8.28 mm` wall+puck stack toward the spool flange; open keeper bores allowed over-travel. | Standardized wall screws to **`M3 x 8 mm`** (`0.28 mm` recessed flush) and added **blind double-shear pin stops** for **`M3 x 12 mm`** keeper bolts (`7.5` captive threads when open). |
| **4** | Fastener BOM | Builder had to sort **4 different `M3` screw sizes/types** (`M3x16`, `M3x10`, `M3x8 CSK`, `M3x8 BHCS`). | Consolidated **100% of `M3` hardware into ONLY 2 SKUs**: **`12x` `M3 x 8 mm`** (fixed) and **`3x` `M3 x 12 mm` SHCS** (all thumbwheels). |
| **5** | `clutch_ring` & `drill_jig_sidewall` | B-Rep check caught that inverted `r = 21.55 mm` tabs could align with the `0°/180°` `r = 21.70 mm` detent scallops (`1.15 mm³`), and spout holes lacked a drill guide. | Extended `clutch_ring` `-Z` `45°` keys to **`r = 22.30 mm` (`Ø44.60 mm`)** (`5.85 mm³` scallop / `> 15 mm³` land block across `360°`) and added an **integrated 3-hole spout drill pad + `L`/Hex labels** on `drill_jig_sidewall`. |

---

## 3. Boothroyd-Dewhurst Part-Count & Handling Audit

| Subsystem | Actual Pieces | Unique SKUs | Theoretical `N_min` | Justification |
| :--- | :---: | :---: | :---: | :--- |
| **4L Container + PTFE Spout Port** | `4` | `4` | `3` | Bin + removable lid + airtight PTFE collet sandwich |
| **Sidewall Trunnions + Captive Keepers** | `6` | `4` | `3` | Chiral Left/Right wall mounts + steel double-shear keeper pins |
| **Stationary `5/16"-18` Spindle** | `3` | `2` | `1` | Hardware-store rod + `2x` hex nuts replace custom turned stepped shaft |
| **Rotating PVC Core & Bearings** | `6` | `5` | `4` | Dual `608RS` steel races + `1-1/2"` PVC sleeve + removable `spool_cone_clamp` |
| **4-Stage PETG Springs & Clutch** | `6` | `5` | `2` | Split into `4` flat stages (`Stage 2 = Stage 4`) to stay `< 85%` PETG yield across `450 mm` retraction |
| **Consolidated `M3` Fasteners & Inserts** | `30` | `3` | `0` | Standardized to `1` insert SKU + `2` screw lengths (`12x M3x8`, `3x M3x12`) |
| **Total Assembly** | **`55` pieces** | **`23` SKUs** | **`13` theoretical** | **Bench build: `~5 min 15 s` · Spool swap: `~10 s` (`0` loose parts!)** |

---

## 4. Soldering-Iron Tip Access Audit (`15 / 15` Pockets = `0.000 mm³` Clash)

`checks/run_dfa_audit.py` places a 3D conical soldering-iron heater envelope (`Ø4.5 mm` tip flaring to `Ø11.5 mm` barrel x `38 mm` long) coaxially above every `M3` pilot bore:

| Component | Insert Sites Checked | Approach Axis | Measured Clash (`mm³`) | Retention Polarity |
| :--- | :--- | :---: | :---: | :--- |
| `trunnion_puck_left` | `3x` wall mounts + `1x` outer keeper (`4`) | `+Y` / `-Y` | **`0.0000 mm³`** | Pull-against-shoulder (`2.73 mm` step) |
| `trunnion_puck_right` | `3x` wall mounts + `1x` outer keeper (`4`) | `-Y` / `+Y` | **`0.0000 mm³`** | Pull-against-shoulder (`2.73 mm` step) |
| `pvc_cap_fixed_clutch` | `2x` radial PVC bosses (`0°` & `180°`) | `±X` | **`0.0000 mm³`** | Radial shear across `3.81 mm` PVC wall |
| `pvc_bearing_plug` | `2x` radial PVC bosses (`0°` & `180°`) | `±X` | **`0.0000 mm³`** | Radial shear across `3.81 mm` PVC wall |
| `spool_cone_clamp` | `1x` `-X` tangential clamp jaw | `-X` | **`0.0000 mm³`** | Pull-against-shoulder (`0.60 mm` step) |
| `lid_ptfe_bulkhead_inner` | `2x` spout clamp bores (`X = ±11.5 mm`) | `+Z` | **`0.0000 mm³`** | Pull-against-shoulder (`1.50 mm` step) |

---

## 5. Exact `M3` Fastener Stackup & Thread-Engagement Proof

| Joint Group | Qty | Fastener SKU | Unthreaded Stack | Engaged Thread | Exit Recess Margin |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **Sidewall Trunnion Pucks** | `6` | `M3 x 8 mm` | `4.53 mm` | **`3.47 mm` (`6.9` threads)** | **`+0.28 mm` recessed** |
| **PVC Sleeve Radial Mounts** | `4` | `M3 x 8 mm` | `3.96 mm` | **`4.00 mm` (`8.0` threads)** | **`+1.30 mm` spring clearance** |
| **Spout PTFE Bulkhead** | `2` | `M3 x 8 mm` | `5.00 mm` | **`3.00 mm` (`6.0` threads)** | **`+0.95 mm` recessed** |
| **Spool Cone Split-Clamp** | `1` | `M3 x 12 mm` + Knob | `7.80 mm` | **`4.00 mm` (`8.0` threads)** | **`+0.40 mm` recessed** |
| **Captive Trunnion Keepers** | `2` | `M3 x 12 mm` + Knob | `3.00 mm` | **`4.00 mm` locked / `3.75 mm` open** | **`+0.30 mm` to blind stop** |

---

## 6. Six-Point Poka-Yoke Mistake-Proofing Matrix

| Operation | Mistake Mode | Poka-Yoke Barrier | Measured B-Rep / Geometric Proof |
| :--- | :--- | :--- | :--- |
| **1. PVC Sleeve Insertion** | Inserting `44.45 mm` PVC flipped `180°` | Symmetric `±18.725 mm` radial `M3` holes (`3.50 mm` from both ends) | **`0.000000 mm³` asymmetry** (100% reversible) |
| **2. Axle Nut Spacing** | Mis-measuring `5/16"-18` nut position | `Ø16.4 mm` plug bore clamps both nuts directly across right `608RS` inner race | **Self-gauging metal-on-metal stop** |
| **3. `clutch_ring` Seating** | Dropping `clutch_ring` upside-down | Planar `45°` `-Z` keys (`Ø44.60 mm`) exceed `Ø41.80 mm` bore + `r = 21.70 mm` scallops | **`0.0000 mm³` normal** vs **`5.85–9.89 mm³` block** across `360°` |
| **4. `clutch_drive_disc` Cap** | Flipping `clutch_drive_disc` upside-down | Blind `11.1 mm` `-Z` hex tapers via `45°` cone to `Ø8.44 mm` `+Z` bore | **`0.0000 mm³` normal** vs **`37.9 mm³` hard block** |
| **5. Sidewall Puck Mounting** | Swapping Left & Right pucks | Flipping `drill_jig_sidewall` mirrors `+6.0 mm` top hole to `+6.0` vs `-6.0 mm` | **`12.00 mm` bolt mismatch** + `L` & Hex face marks |
| **6. Spool Spindle Drop-In** | Loading spindle `180°` backwards | `12.70 mm` (`1/2"`) hex nut fits `13.10 mm` Right slot, blocked by `8.36 mm` Left U-slot | **`+4.34 mm` solid steel-on-wall interference** |
