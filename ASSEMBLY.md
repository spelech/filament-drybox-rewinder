# 4L Drybox Auto-Rewinder — Step-by-Step Illustrated Assembly Manual (`v0.9.6`)

Complete bench-to-shelf assembly manual for the **4L Cereal Container Auto-Rewinding Filament Drybox** (see [`BOM.md`](BOM.md) for hardware specifications and [`DFA.md`](DFA.md) for the recorded Design for Assembly analysis).

![Animated Poka-Yoke Core Stack-Up — 4-Stage PETG Springs, Clutch & Reversible PVC Sleeve](docs/assembly_assets/gif_01_spring_core_stackup.gif)

---

## 1. Bench Tools Required

| Tool | Specification | Purpose During Assembly |
| :--- | :--- | :--- |
| **Soldering Iron + M3 Heat-Set Tip** | `220–240 °C` (`PETG` temperature) | Pressing all `15x` `M3 x 4.0 x 4.5 mm` brass heat-set inserts flush into open pilot bores |
| **Hex / Allen Key** | **`2.5 mm`** (`or 2.0 mm` for `M3` BHCS) | Tightening all `12x` fixed `M3 x 8 mm` mounting screws |
| **Drill + Two Bits** | **`1/8"` (`3.2 mm`)** and **`11/64"` (`4.2–4.5 mm`)** | Drilling guided `M3` sidewall/PVC/spout holes (`3.2 mm`) and the spout PTFE port (`4.2 mm`) |
| **Hacksaw** | Standard `12"` frame (`24–32 TPI` blade) | Cutting exact `44.45 mm` (`1-3/4"`) PVC sleeve inside `drill_jig_pvc` + `76.20 mm` (`3.00"`) steel rod |
| **Open-End Wrenches / Socket** | **`1/2"` (`12.7 mm`)** (`x2`) | Snugging both `5/16"-18` hex nuts directly against the right `608RS` bearing inner race |

---

## 2. Pre-Assembly Check: Only Two `M3` Screw Lengths

> [!TIP]
> **Zero Fastener Guesswork:** Every fixed joint in the entire drybox uses **`M3 x 8 mm`** (`12` total), and every thumbwheel joint uses **`M3 x 12 mm` SHCS** (`3` total). Separate your screws into those two piles before starting.

- **`12x` `M3 x 8 mm` Screws:** `6x` sidewall trunnion pucks + `4x` radial PVC drum sleeve + `2x` pour-spout PTFE bulkhead.
- **`3x` `M3 x 12 mm` SHCS + `3x` Printed `m3_thumbwheel` Caps:** `2x` external captive trunnion keeper pins + `1x` tangential `spool_cone_clamp`.

---

## 3. Step-by-Step Illustrated Assembly Sequence

### Step 1 — Cut & Drill the Reversible `1-1/2"` Schedule 40 PVC Sleeve

![Step 1 — Cut & Drill Reversible 1-1/2 in Schedule 40 PVC Sleeve](docs/assembly_assets/step_01_pvc_cut_and_drill.png)

1. Clamp `drill_jig_pvc` to your workbench or hold its flat `64 mm` side cheeks in a bench vise.
2. Slide `1-1/2"` Schedule 40 PVC pipe (`48.26 mm` OD) in until its squared end seats flush against the `-Y` stop wall (verify contact through the rear U-arch window).
3. Run a **`1/8"` (`3.2 mm`) drill bit** through all **`4` side drill bushings** (`±18.725 mm`, exact `3.50 mm` from both ends).
4. Saw straight down through the `90°` vertical kerf guide slot until the blade clears the bottom of the pipe (`Z = 6.0 mm`), then deburr the cut edges lightly.
   - **Poka-Yoke Check:** Because both radial hole pairs sit `3.50 mm` from either end, the finished `44.45 mm` (`1-3/4"`) PVC sleeve is **100% reversible** (`0.0 mm³` end-to-end asymmetry).

---

### Step 2 — Press `15x` `M3` Brass Heat-Set Inserts & `3x` Thumbwheels

![Step 2 — Press 15x M3 Heat-Set Inserts & 3x M3x12 Thumbwheels](docs/assembly_assets/step_02_heatset_inserts_and_thumbwheels.png)

Set your soldering iron to **`225 °C`** and press `M3 x 4.0 x 4.5 mm` brass inserts flush into each `Ø4.0 mm` pilot bore:

1. **Left (`L`) & Right (Hex) Trunnion Pucks (`4` inserts per puck = `8` total):**
   - Press **`3x` inserts into the inboard face** of each puck (`Y = ±35.5 mm`). Tightening the external wall screws pulls these inserts *against* a `2.73 mm` solid internal shoulder so they can never pull out.
   - Flip each puck over and press **`1x` insert into the outer wall-facing keeper bore** (`Y = ±42.2 mm`).
2. **PVC End Components (`4` inserts total):**
   - Press **`2x` radial inserts** (`0°` & `180°`) into the angled side bosses of `pvc_cap_fixed_clutch`.
   - Press **`2x` radial inserts** (`0°` & `180°`) into the outer rim of `pvc_bearing_plug`.
3. **Spool Clamp & Spout Funnel (`3` inserts total):**
   - Press **`1x` insert** into the `-X` jaw of `spool_cone_clamp` (from the outer `-X` side so it seats against the internal `Ø3.4 mm` pull-stop step).
   - Press **`2x` inserts** into the **top funnel side** of `lid_ptfe_bulkhead_inner` (so under-lid screws pull the inserts downward against the `1.50 mm` solid step).
4. **Assemble Thumb-Bolts (`3` total):**
   - Press the **`3x` `M3 x 12 mm` socket-head cap screws** firmly into the hex-head pockets of the `3x` printed `m3_thumbwheel` knobs until seated against the `1.2 mm` internal web.

---

### Step 3 — Self-Gauging Axle Clamp & `1-2-3-2` Keyed Spring Stack

![Step 3 — Self-Gauging Axle Inner-Race Clamp & 4-Stage PETG Spring Stack](docs/assembly_assets/step_03_axle_gauge_and_spring_pack.png)

1. Press one **`608RS` bearing** flush into `pvc_bearing_plug` and the second **`608RS` bearing** into the `+Z` flange pocket of `pvc_cap_fixed_clutch`.
2. **Self-Gauging Axle Assembly (Zero Ruler Required):**
   - Thread the first `5/16"-18` hex nut (`nut_spring`) roughly `28 mm` onto one end of your `76.20 mm` (`3.00"`) `5/16"-18` steel rod.
   - Slide `pvc_bearing_plug` (`Ø16.4 mm` clearance side toward `nut_spring`) onto that short end until its `608RS` inner race touches `nut_spring`.
   - Thread the second `5/16"-18` hex nut (`nut_trunnion`) onto the protruding short stub (`~6.8 mm` flush with the rod end) and **snug both `1/2"` wrenches against each other**. Both hex nuts now clamp directly across the stationary `608RS` inner race with zero axial play and zero measurement error.
3. **Load the 4-Stage PETG Spiral Spring Pack (`1 -> 2 -> 3 -> 2` Rim Notches):**
   - Slide **`Stage 1` (`1` rim notch)** over the long rod end until its hex bore captures `nut_spring`.
   - Stack **`Stage 2` (`2` rim notches)** -> **`Stage 3` (`3` rim notches)** -> **`Stage 4` (`2` rim notches — identical to `Stage 2`)**, engaging the twin outer-rim drive tabs at each interface.
4. **Seat the Anti-Inversion Clutch Pair:**
   - Press **`clutch_drive_disc`** onto `Stage 4`'s central hex boss. *(Poka-Yoke: its blind hex socket tapers to an `Ø8.44 mm` round top hole—if flipped upside-down, it physically blocks by `37.9 mm³`.)*
   - Seat **`clutch_ring`** into `pvc_cap_fixed_clutch`. *(Poka-Yoke: its `-Z` `Ø44.6 mm` `45°` keys enter the stepped outer socket right-way-up with `0.0 mm³` clash, but collide across all `360°` against the `Ø41.8 mm` clutch bore if inverted.)*

---

### Step 4 — Close the PVC Rewinder Core & Slide On `spool_cone_clamp`

![Step 4 — Close Reversible PVC Sleeve & Slide On Spool Cone Clamp](docs/assembly_assets/step_04_pvc_core_closure.png)

1. Slide the drilled `44.45 mm` PVC sleeve over the spring stack until it seats inside the `Ø48.56 mm` socket collar of `pvc_cap_fixed_clutch` and flush over `pvc_bearing_plug`.
2. Align the `4` radial holes and thread in **`4x` `M3 x 8 mm` screws** (`2` at each end). All `4` screw heads sit outside the spring sweep (`3.5 mm` radial clearance).
3. Spread `spool_cone_clamp` slightly, slip it onto the smooth `48.26 mm` PVC OD (cone fins facing `pvc_cap_fixed_clutch`), and thread in one **`M3 x 12 mm` thumbwheel** lightly (`2–3` turns).

---

### Step 5 — Drill Chiral Container Holes & Bolt Keyed Trunnion Pucks

![Step 5 — Drill Chiral Container Sidewalls & Spout Bulkhead](docs/assembly_assets/step_05_container_drill_and_pucks.png)

1. **Left (`-Y`) Container Wall:**
   - Invert the empty 4L bin (`open rim down`). Hook `drill_jig_sidewall` onto the `-Y` outside rim with its rear edge aligned against the smooth wall edge just forward of the three ergonomic finger grooves (`X = -20 mm`).
   - Drill the **`3x` large `M3` mounting bushings** (`1/8"` / `3.2 mm` bit) PLUS the **`L`-marked keeper bushing** only.
2. **Right (`+Y`) Container Wall:**
   - Move `drill_jig_sidewall` across to the `+Y` outside rim (lip hooked inward, rear edge aligned against the finger-groove boundary).
   - Drill the **`3x` large `M3` mounting bushings** PLUS the **Hex-marked keeper bushing** only.
   - **Poka-Yoke Check:** Flipping the single jig automatically mirrors the `+6.0 mm` upper bushing to `dx = +6.0 mm` on Left and `dx = -6.0 mm` on Right (`12.0 mm` bolt mismatch makes swapping Left and Right pucks impossible).
3. **Spout PTFE Bulkhead (`Integrated Stem Template`):**
   - Center the `34 x 20 mm` stadium pad on the stem of `drill_jig_sidewall` over the circular pour-spout flap (`X = +68 mm`), drill the `2x` outer `M3` holes (`3.2 mm` bit) and center PTFE port (`4.2–4.5 mm` bit), and bolt `lid_ptfe_bulkhead_inner` (inside) to `lid_ptfe_bulkhead_outer` (outside) using **`2x` `M3 x 8 mm` screws** with your `4 mm` PTFE tube inserted.
4. **Bolt Both Trunnion Pucks Inside the Bin:**
   - Fasten `trunnion_puck_left` (`L` mark) and `trunnion_puck_right` (Hex mark) inside the walls using **`6x` `M3 x 8 mm` screws** from outside (`0.28 mm` recessed inside the inboard puck face—zero spool rub).
   - Thread the remaining **`2x` `M3 x 12 mm` thumbwheels** into the external keeper holes **`3–4` turns** so they stay captive without entering the drop slots.

---

### Step 6 — Load Filament Spool & Lock Captive Double-Shear Keeper Pins

![Animated Spool Drop-In & Captive External M3x12 Keeper Lock](docs/assembly_assets/gif_02_spool_drop_and_keeper_lock.gif)

![Step 6 — Completed Upside-Down 4L Auto-Rewinding Drybox](docs/assembly_assets/step_06_spool_load_and_keeper_lock.png)

1. Slide your `1 kg` filament spool onto the PVC core against the fixed cone flange (`filament feeding off the +X spout side`), push `spool_cone_clamp` snug into the spool bore, and tighten its `M3 x 12 mm` thumbwheel `1/2` turn.
2. Feed the `1.75 mm` filament tip down through the `lid_ptfe_bulkhead_inner` funnel into your MMU3 PTFE tube.
3. Lower the inverted 4L bin over the lid (or invert and drop the spindle straight into the pucks):
   - **`1/2"` (`12.70 mm`) Hex Nut -> Right (`13.10 mm`) Hex-Slot Puck**
   - **Bare `5/16"` (`7.94 mm`) Steel Rod -> Left (`8.36 mm`) U-Slot Puck** *(physically blocks backwards `180°` spindle insertion by `4.34 mm`!)*
4. Snap the 4L lid latches closed and **spin both external `M3 x 12 mm` keeper thumbwheels snug (`~4–5` turns)**. Each steel screw bridges across the slot into a blind double-shear receiver pocket directly beneath the axle and hex nut.

---

## 4. 10-Second Tool-Less Spool Swap Procedure

1. Unclip the 4L container from its base lid and set the bin upright on your bench (`open mouth UP`).
2. Spin both external gold keeper thumbwheels counter-clockwise **`~5 mm` (`8–10` quick finger flicks)**—**do not remove them** (`3.75 mm` / `7.5` threads remain captive inside the outer brass inserts while opening both slots `100%`).
3. Lift the spindle + empty spool straight out vertically, loosen the orange `spool_cone_clamp` thumbwheel `1/2` turn, swap spools, drop back in, and spin both external keeper knobs snug.
