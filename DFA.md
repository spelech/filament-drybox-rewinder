# Recorded Design for Assembly (DFA) Analysis (`v0.9.6`)

Authoring the step-by-step [`ASSEMBLY.md`](ASSEMBLY.md) build manual forced a complete physical and computational **Design for Assembly (DFA)** audit across tool clearances, fastener thread engagement, insert pull-out polarity, fastener SKU count, and poka-yoke mistake-proofing.

Every metric in this document is reproducible via [`checks/run_dfa_audit.py`](checks/run_dfa_audit.py) (output stored in [`checks/dfa_audit_report.json`](checks/dfa_audit_report.json)).

---

## 1. Closed-Loop DFA Methodology

```mermaid
flowchart LR
    S1["1. Step-by-Step Manual - Bench and Tool Walkthrough"] --> S2["2. 3D B-Rep DFA Engine - run_dfa_audit.py"]
    S2 --> C1["15x Soldering-Iron Cone Clearance Checks"]
    S2 --> C2["15x M3 Stackup and Pull-Shoulder Checks"]
    S2 --> C3["360-Deg Poka-Yoke Interference Checks"]
    C1 & C2 & C3 --> S3["3. Physical CAD Refinements - v0.9.5 to v0.9.6"]
    S3 --> S4["4. Verified ASSEMBLY.md and 2-SKU BOM"]
```

---

## 2. Concrete Design Changes Triggered by This DFA Analysis (`v0.9.5 -> v0.9.6`)

Walking through each assembly step with real tool envelopes and exact screw-length arithmetic uncovered **five physical assembly defects** in `v0.9.5`, all resolved in `v0.9.6`:

| # | Sub-Assembly Audited | Defect Uncovered During Manual Walkthrough (`v0.9.5`) | Permanent Physical Fix Implemented (`v0.9.6`) |
| :---: | :--- | :--- | :--- |
| **1** | `spool_cone_clamp` (`src/spool_nut.py`) | `19.0 mm` wide clamp jaws + `1.7 mm` thumbwheel web created a `12.4 mm` dead span, causing a standard screw to stop `0.7 mm` short of an outer-pressed `4.0 mm` brass insert. | Narrowed clamp jaws to **`11.2 mm` (`X = -5.8..+5.4 mm`)** with an internal `Ø3.4 mm` pull-stop shoulder and `1.2 mm` thumbwheel web; **`M3 x 12 mm` SHCS** now engages `100%` (`4.0 mm`) of brass threads in compression. |
| **2** | `lid_ptfe_bulkhead` (`src/base_cradle.py`) | `2x` brass inserts were pressed into the `Z = 0` sealing face, loading the melted PETG interface in **pull-out** tension when tightened from underneath. | Inverted `lid_ptfe_bulkhead_inner` to **top-pressed pull-against-shoulder** (`1.50 mm` solid step) and added `1.80 mm` counterbores in `lid_ptfe_bulkhead_outer` for flush **`M3 x 8 mm`** clamping. |
| **3** | Sidewall Pucks & Keeper Pins (`src/spool_arm_*.py`) | `M3 x 10 mm` wall screws protruded `+1.72 mm` past the `8.28 mm` wall+puck stack toward the spinning spool flange, and open keeper bores allowed over-insertion. | Standardized wall screws to **`M3 x 8 mm`** (`0.28 mm` recessed flush) and added **blind double-shear pin stops** (`|Y| = 33.0–34.6 mm`) for **`M3 x 12 mm`** keeper bolts (`7.5` captive threads when backed out `5.2 mm`). |
| **4** | Whole-System Fastener BOM (`BOM.md`) | Builder had to sort **4 different `M3` screw sizes/types** (`M3x16`, `M3x10`, `M3x8 CSK`, `M3x8 BHCS`), creating mix-up risk on the bench. | Consolidated **100% of `M3` hardware into ONLY 2 SKUs**: **`12x` `M3 x 8 mm`** (all fixed mounts) and **`3x` `M3 x 12 mm` SHCS** (all thumbwheel bolts). |
| **5** | `clutch_ring` & `drill_jig_sidewall` (`src/torsion_spring.py`, `src/drill_jigs.py`) | Computational B-Rep check caught that `r = 21.55 mm` anti-flip tabs could slip down the `0°/180°` `r = 21.70 mm` detent scallops (`1.15 mm³` overlap), and spout holes lacked a drill template. | Extended `clutch_ring` `-Z` `45°` keys to **`r = 22.30 mm` (`Ø44.60 mm`)** (`> 25 mm³` hard block across all `360°`) and added an **integrated 3-bushing spout drill pad + `L`/Hex keeper labels** onto `drill_jig_sidewall` (`0` extra parts). |

---

## 3. Boothroyd-Dewhurst Part-Count & Handling Efficiency

Per Boothroyd-Dewhurst DFA criteria, a separate part is theoretically justified (`N_min`) only when it (a) moves relative to mating parts during operation, (b) requires a different material property (steel bearing/rod vs compliant PETG spring vs airtight polypropylene bin), or (c) must separate to load/replace the filament spool:

| Subsystem | Actual Parts | Unique SKUs | Theoretical `N_min` | Justification |
| :--- | :---: | :---: | :---: | :--- |
| **4L Container + PTFE Spout Port** | `4` | `4` | `3` | Bin + removable lid + airtight PTFE collet sandwich |
| **Sidewall Trunnions + Captive Keepers** | `6` | `4` | `3` | Chiral Left/Right wall mounts + steel double-shear keeper pins |
| **Stationary `5/16"-18` Spindle** | `3` | `2` | `1` | Off-the-shelf rod + `2x` standard hex nuts replace custom machined stepped shaft |
| **Rotating PVC Core & Bearings** | `6` | `5` | `4` | Dual `608RS` steel races + `1-1/2"` PVC sleeve + removable `spool_cone_clamp` |
| **4-Stage PETG Springs & Clutch** | `6` | `5` | `2` | Split into `4` flat stages (`Stage 2 = Stage 4`) to stay below `85%` PETG yield across `450 mm` retraction |
| **Consolidated `M3` Fasteners & Inserts** | `30` (`15` inserts + `15` screws) | `3` | `0` | Standardized to `1` insert SKU + `2` screw lengths (`12x M3x8`, `3x M3x12`) |
| **Total Assembly** | **`55` pieces** | **`23` SKUs** | **`13` theoretical** | **Bench build: `~5 min 15 s` · Routine spool swap: `~10 s` (`0` loose parts!)** |

---

## 4. Computational Soldering-Iron Tip Access Audit (`15 / 15` Inserts)

`checks/run_dfa_audit.py` places a 3D conical soldering-iron heater envelope (`Ø4.5 mm` tip flaring to `Ø11.5 mm` heater barrel x `38 mm` long) coaxially above every `M3` heat-set pilot bore and computes exact B-Rep solid intersection volume:

| Component | Insert Sites Checked | Approach Axis | Measured Tool Clash (`mm³`) | Retention Polarity |
| :--- | :--- | :---: | :---: | :--- |
| `trunnion_puck_left` | `3x` wall mounts + `1x` outer keeper (`4`) | `+Y` / `-Y` | **`0.0000 mm³`** | Pull-against-shoulder (`2.73 mm` step) |
| `trunnion_puck_right` | `3x` wall mounts + `1x` outer keeper (`4`) | `-Y` / `+Y` | **`0.0000 mm³`** | Pull-against-shoulder (`2.73 mm` step) |
| `pvc_cap_fixed_clutch` | `2x` radial PVC bosses (`0°` & `180°`) | `±X` | **`0.0000 mm³`** | Radial shear across `3.81 mm` PVC wall |
| `pvc_bearing_plug` | `2x` radial PVC bosses (`0°` & `180°`) | `±X` | **`0.0000 mm³`** | Radial shear across `3.81 mm` PVC wall |
| `spool_cone_clamp` | `1x` `-X` tangential clamp jaw | `-X` | **`0.0000 mm³`** | Pull-against-shoulder (`0.60 mm` step) |
| `lid_ptfe_bulkhead_inner` | `2x` spout clamp bores (`X = ±11.5 mm`) | `+Z` | **`0.0000 mm³`** | Pull-against-shoulder (`1.50 mm` step) |

---

## 5. Exact `M3` Fastener Stackup & Thread-Engagement Proof

| Joint Group | Qty | Fastener SKU | Unthreaded Stack | Engaged Brass Thread | Exit Recess Margin |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **Sidewall Trunnion Pucks** | `6` | `M3 x 8 mm` | `4.53 mm` (`1.80` wall + `2.73` step) | **`3.47 mm` (`6.9` threads)** | **`+0.28 mm` recessed** (zero spool rub) |
| **PVC Sleeve Radial Mounts** | `4` | `M3 x 8 mm` | `3.96 mm` (`3.81` PVC + `0.15` gap) | **`4.00 mm` (`8.0` threads)** | **`+1.30 mm` clearance** to springs |
| **Spout PTFE Bulkhead** | `2` | `M3 x 8 mm` | `5.00 mm` (`1.70` c'bore + `1.80` lid + `1.50` step) | **`3.00 mm` (`6.0` threads)** | **`+0.95 mm` recessed** inside funnel flange |
| **Spool Cone Split-Clamp** | `1` | `M3 x 12 mm` + Knob | `7.80 mm` (`1.20` knob + `4.20` jaw + `2.40` slit) | **`4.00 mm` (`8.0` threads)** | **`+0.40 mm` recessed** inside `-X` jaw |
| **Captive Trunnion Keepers** | `2` | `M3 x 12 mm` + Knob | `3.00 mm` (`1.20` knob + `1.80` wall) | **`4.00 mm` locked / `3.75 mm` open** | **`+0.30 mm` clearance** to blind stop |

---

## 6. Six-Point Poka-Yoke Mistake-Proofing Verification Matrix

| Assembly Operation | Attempted Mistake Mode | Physical Poka-Yoke Mechanism | Measured B-Rep / Geometric Barrier |
| :--- | :--- | :--- | :--- |
| **1. Cut PVC Pipe Insertion** | Inserting `44.45 mm` PVC sleeve flipped `180°` | Radial `M3` holes placed symmetrically at `±18.725 mm` (`3.50 mm` from both ends) | **`0.000000 mm³` asymmetry** (100% reversible—both orientations valid!) |
| **2. Axle Nut Positioning** | Mis-measuring `5/16"-18` hex nut spacing on rod | `Ø16.4 mm` plug bore lets `nut_spring` & `nut_trunnion` clamp directly across right `608RS` inner race | **Self-gauging metal-on-metal stop** (`0` ruler measurements) |
| **3. `clutch_ring` Seating** | Dropping `clutch_ring` upside-down into `pvc_cap_fixed_clutch` | Planar `45°` `-Z` keys (`r = 22.30 mm` = `Ø44.60 mm`) exceed `Ø41.80 mm` bore + `r = 21.70 mm` scallops | **`0.0000 mm³` normal** vs **`5.85–9.89 mm³` hard block** inverted |
| **4. `clutch_drive_disc` Seating** | Flipping `clutch_drive_disc` upside-down onto `Stage 4` | Blind `11.1 mm` `-Z` hex socket tapers via `45°` cone to `Ø8.44 mm` round `+Z` hole | **`0.0000 mm³` normal** vs **`37.9 mm³` hard block** inverted |
| **5. Sidewall Puck Mounting** | Bolting Left puck onto Right wall (or vice-versa) | Flipping `drill_jig_sidewall` mirrors `+6.0 mm` top bushing to `dx = +6.0` (Left `L`) vs `dx = -6.0` (Right Hex) | **`12.00 mm` bolt hole mismatch** + `L` & Hex face marks |
| **6. Spool Spindle Drop-In** | Dropping spindle in `180°` backwards (reversing spring wind direction) | `12.70 mm` (`1/2"`) steel hex nut fits `13.10 mm` Right Hex-slot, blocked by `8.36 mm` Left U-slot | **`+4.34 mm` solid steel-on-wall interference** |
