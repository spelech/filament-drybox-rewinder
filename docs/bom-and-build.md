# Bill of Materials & Assembly Guide (`v0.9.5`)

Follow this checklist to source hardware, print the PETG parts, prepare the container, and assemble the drybox without measurement errors.

---

## 1. Off-the-Shelf Hardware (Per Drybox)

| Item | Qty | Specification | Role |
| :--- | :---: | :--- | :--- |
| **4L Cereal Container** | `1` | Wildone or Skroam `4L` airtight dispenser | Inverted drybox enclosure |
| **Schedule 40 PVC Pipe** | `44.45 mm` (`1-3/4"`) | `1-1/2"` nominal (`48.26 mm` OD, `40.64 mm` ID) | Rigid rotating rewinder drum sleeve |
| **Threaded Steel Rod** | `76.20 mm` (`3.00"`) | `5/16"-18` zinc-plated steel rod (12 per `36"` rod) | Stationary spindle axle |
| **Steel Hex Nuts** | `2` | `5/16"-18` standard hex (`1/2"` = `12.70 mm` across flats) | Spring anchor + right Hex-slot trunnion key |
| **608RS Ball Bearings** | `2` | `8 x 22 x 7 mm` sealed radial bearings | Low-friction drum support |
| **M3 Brass Heat-Set Inserts** | `15` | `M3 x 4.0 mm` length x `4.5 mm` OD (Voron standard) | `4x` per puck, `4x` PVC plugs/cap, `2x` spout, `1x` cone |
| **M3 x 16 mm SHCS Bolts** | `3` | Socket head cap screws (`M3 x 16 mm`) | `2x` captive trunnion keeper pins + `1x` spool clamp |
| **M3 x 10 mm BHCS/SHCS Bolts** | `8` | `6x` sidewall puck bolts + `2x` spout bulkhead bolts | Container mounting hardware |
| **M3 x 8 mm Countersunk/BHCS** | `4` | Radial PVC sleeve fasteners | Secures fixed cap and bearing plug inside PVC |
| **PTFE Tubing** | As needed | `4.0 mm` OD x `2.5 mm` ID | Low-drag filament feed path to MMU3 |

---

## 2. Recommended Print Settings

- **Material:** PETG (mandatory for spiral spring compliance and creep resistance; do not use brittle PLA for springs).
- **Profile:** `0.20 mm STRUCTURAL` (Input Shaper enabled on Prusa MK3.5S / MK4).
- **Perimeters:** `3` perimeters (`0.4 mm` nozzle) so spiral spring blades print as continuous concentric walls without gap-fill jitter.
- **Infill:** `25%` Gyroid.
- **Supports / Brim:** None required (`0` overhangs exceed `45°`; every part sits flat on `Z = 0`).

---

## 3. Mistake-Proof Assembly Procedure

### Step 1: Cut & Drill the Reversible PVC Sleeve
1. Slide `1-1/2"` Schedule 40 PVC pipe into `drill_jig_pvc` until it bottoms against the end stop.
2. Saw flush through the `90°` kerf slot to produce an exact `44.45 mm` (`1-3/4"`) sleeve.
3. Drill all four `Ø3.2 mm` radial guide holes (`3.50 mm` from both ends). Because the holes are symmetric, the pipe is **100% reversible**.

### Step 2: Install Heat-Set Inserts
1. Press `3x` `M3` inserts into the container-facing side of each trunnion puck, plus `1x` `M3` insert into the **outer** keeper-bolt hole of each puck (`4` inserts per puck).
2. Press `2x` radial `M3` inserts into `pvc_cap_fixed_clutch` and `2x` radial `M3` inserts into `pvc_bearing_plug`.
3. Press `1x` `M3` insert into `spool_cone_clamp` and `2x` `M3` inserts into `lid_ptfe_bulkhead_inner`.
4. Press the three printed `m3_thumbwheel` caps onto the heads of the three `M3 x 16 mm` socket head cap screws.

### Step 3: Self-Gauging Axle & Spring Stack
1. Press one `608RS` bearing into `pvc_bearing_plug` and one `608RS` bearing into `pvc_cap_fixed_clutch`.
2. Thread `nut_spring` (`5/16"-18` hex nut) roughly `28 mm` onto the `76.20 mm` (`3.00"`) threaded rod, slide `pvc_bearing_plug` (`608RS` bearing) against `nut_spring`, and thread `nut_trunnion` onto the short end so **both hex nuts clamp tight against opposite faces of the `608RS` inner race**. No ruler is required.
3. Slide the 4 PETG spiral springs onto the long rod end in rim-notch order: **`1` notch (`Stage 1`) -> `2` notches (`Stage 2`) -> `3` notches (`Stage 3`) -> `2` notches (`Stage 4`)**.
4. Cap `Stage 4` with `clutch_drive_disc` (its blind hex socket blocks upside-down installation) and seat `clutch_ring` into `pvc_cap_fixed_clutch` (its `-Z` `45°` tabs block upside-down installation).
5. Slide the PVC sleeve over the spring stack and fasten the `4x` radial `M3 x 8 mm` screws.

### Step 4: Drill Container & Mount Keyed Pucks
1. Hook `drill_jig_sidewall` onto the `-Y` outside rim of the inverted 4L bin and drill the `3x` mounting holes plus the lower `-Y` keeper-bolt hole (`3.2–3.5 mm` bit).
2. Flip the same jig onto the `+Y` outside rim and drill the `3x` mounting holes plus the `+Y` keeper-bolt hole. The offset upper hole (`±6.0 mm`) physically prevents swapping the Left (`L`) and Right (Hex) pucks.
3. Bolt both pucks inside the bin using `6x` `M3 x 10 mm` screws from outside. Thread the two external `M3 x 16 mm` keeper thumb-bolts in `3–4` turns so they stay captive without blocking the slots.
4. Drill a `Ø6 mm` hole in the pour-spout flap and bolt `lid_ptfe_bulkhead_inner` and `lid_ptfe_bulkhead_outer` together with `2x` `M3 x 10 mm` screws.

### Step 5: Load Spool & Lock Keeper Pins
1. Slide your filament spool onto the PVC drum, snug `spool_cone_clamp` against the spool bore, and tighten its thumbwheel `1/2` turn.
2. Drop the spindle straight down into the trunnions (`1/2"` hex nut into the Right Hex-slot; bare rod into the Left U-slot — the narrow Left slot rejects backwards insertion).
3. Spin both external keeper thumbwheels snug (`~4` turns) to lock steel `M3` pins directly underneath the axle and hex nut.
