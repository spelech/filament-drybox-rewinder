# Step-by-Step Illustrated Assembly Manual (`v0.9.6`)

<script setup lang="ts">
import { withBase } from 'vitepress';
</script>

Complete bench-to-shelf build manual for the **4L Cereal Container Auto-Rewinding Filament Drybox** (see [Bill of Materials](/bom) for sourcing and [Design for Assembly Analysis](/dfa) for fastener stackup & poka-yoke proofs).

<figure class="render-card" style="max-width: 760px; margin: 1.5rem 0;">
  <img :src="withBase('/assembly_assets/gif_01_spring_core_stackup.gif')" alt="Animated Poka-Yoke Core Stack-Up" data-testid="asm-gif-core" />
  <figcaption>Animated core stack-up: self-gauging inner-race axle nuts, 1-2-3-2 notched PETG spiral springs, anti-inversion clutch pair, and reversible 1-1/2 in PVC sleeve.</figcaption>
</figure>

---

## 1. Bench Tools Required

| Tool | Specification | Purpose During Assembly |
| :--- | :--- | :--- |
| **Soldering Iron + M3 Tip** | `220–240 °C` (`PETG`) | Pressing all `15x` `M3 x 4.0 x 4.5 mm` brass heat-set inserts flush into open pilot bores |
| **Hex / Allen Key** | **`2.5 mm`** (`or 2.0 mm` BHCS) | Tightening all `12x` fixed `M3 x 8 mm` mounting screws |
| **Drill + Two Bits** | **`1/8"` (`3.2 mm`)** & **`11/64"` (`4.2–4.5 mm`)** | Drilling guided `M3` holes (`3.2 mm`) and the spout PTFE port (`4.2 mm`) |
| **Hacksaw** | Standard `12"` frame (`24–32 TPI`) | Cutting `44.45 mm` (`1-3/4"`) PVC sleeve inside `drill_jig_pvc` + `76.20 mm` (`3.00"`) rod |
| **Open-End Wrenches** | **`1/2"` (`12.7 mm`)** (`x2`) | Snugging both `5/16"-18` hex nuts directly across the right `608RS` inner race |

---

## 2. Pre-Assembly Check: Only Two `M3` Screw Lengths

::: tip Zero Fastener Guesswork
Every fixed joint in the entire drybox uses **`M3 x 8 mm`** (`12` total), and every thumbwheel joint uses **`M3 x 12 mm` SHCS** (`3` total). Separate your screws into those two piles before starting.
:::

- **`12x` `M3 x 8 mm` Screws:** `6x` sidewall trunnion pucks + `4x` radial PVC sleeve + `2x` pour-spout PTFE bulkhead.
- **`3x` `M3 x 12 mm` SHCS + `3x` `m3_thumbwheel` Knobs:** `2x` captive trunnion keeper pins + `1x` tangential `spool_cone_clamp`.

---

## 3. Progressive Assembly Sequence

### Step 1 — Cut & Drill the Reversible `1-1/2"` PVC Sleeve

<figure class="render-card" style="max-width: 780px; margin: 1.25rem 0;">
  <img :src="withBase('/assembly_assets/step_01_pvc_cut_and_drill.png')" alt="Step 1 Cut and Drill Reversible PVC Sleeve" data-testid="asm-step-01" />
  <figcaption>Step 1: Seat 1-1/2 in Schedule 40 PVC pipe against the -Y stop wall in drill_jig_pvc, drill 4x Ø3.25 mm holes, and saw flush.</figcaption>
</figure>

1. Clamp `drill_jig_pvc` to your workbench or hold its parallel `64 mm` side cheeks in a bench vise.
2. Push `1-1/2"` Schedule 40 PVC pipe (`48.26 mm` OD) forward until its squared end contacts the `-Y` stop wall (check flush contact through the rear U-arch window).
3. Run a **`1/8"` (`3.2 mm`) drill bit** through all **`4` side bushings** (`±18.725 mm` = `3.50 mm` from both ends).
4. Saw straight down through the `90°` kerf slot until the blade clears the pipe bottom, then deburr lightly. Because the radial holes sit symmetrically from both ends, the `44.45 mm` (`1-3/4"`) sleeve is **100% reversible**.

---

### Step 2 — Press `15x` `M3` Heat-Set Inserts & `3x` Thumbwheels

<figure class="render-card" style="max-width: 780px; margin: 1.25rem 0;">
  <img :src="withBase('/assembly_assets/step_02_heatset_inserts_and_thumbwheels.png')" alt="Step 2 Press Heat-Set Inserts and Thumbwheels" data-testid="asm-step-02" />
  <figcaption>Step 2: All 15 brass insert bores open onto unobstructed exterior faces (0.000 mm³ soldering-iron tip clash) and load against internal shoulders.</figcaption>
</figure>

Set your soldering iron to **`225 °C`** and press `M3 x 4.0 x 4.5 mm` brass inserts flush:

1. **Left (`L`) & Right (Hex) Trunnion Pucks (`4` per puck = `8` total):**
   - Press **`3x` inserts into the inboard face** of each puck (`Y = ±35.5 mm`). External wall screws pull these inserts *against* a `2.73 mm` solid internal step so they cannot pull out.
   - Flip each puck over and press **`1x` insert into the outer wall-facing keeper bore**.
2. **PVC End Caps (`4` total):** Press **`2x` radial inserts** (`0°` & `180°`) into `pvc_cap_fixed_clutch` and **`2x` radial inserts** into `pvc_bearing_plug`.
3. **Spool Clamp & Spout Funnel (`3` total):** Press **`1x` insert** into the outer `-X` jaw of `spool_cone_clamp` and **`2x` inserts** into the **top funnel side** of `lid_ptfe_bulkhead_inner`.
4. **Thumb-Bolts (`3` total):** Press the **`3x` `M3 x 12 mm` SHCS** heads into the `3x` `m3_thumbwheel` caps until seated against the `1.2 mm` internal web.

---

### Step 3 — Self-Gauging Axle Clamp & `1-2-3-2` Spring Stack

<figure class="render-card" style="max-width: 780px; margin: 1.25rem 0;">
  <img :src="withBase('/assembly_assets/step_03_axle_gauge_and_spring_pack.png')" alt="Step 3 Self-Gauging Axle and Spring Stack" data-testid="asm-step-03" />
  <figcaption>Step 3: Both 5/16-18 hex nuts tighten directly across the right 608RS inner race (zero ruler measurement), followed by springs 1-2-3-2.</figcaption>
</figure>

1. Press one **`608RS` bearing** into `pvc_bearing_plug` and one **`608RS` bearing** into `pvc_cap_fixed_clutch`.
2. **Self-Gauging Axle Clamp:** Thread `nut_spring` (`5/16"-18` hex nut) `~28 mm` onto one end of the `76.20 mm` (`3.00"`) rod, slide `pvc_bearing_plug` against `nut_spring`, thread `nut_trunnion` onto the short `~6.8 mm` end, and **snug both `1/2"` wrenches against each other** across the stationary `608RS` inner race.
3. **Load Springs by Tactile Rim Notches:** Slide **`Stage 1` (`1` notch)** onto `nut_spring`, then stack **`Stage 2` (`2` notches) -> `Stage 3` (`3` notches) -> `Stage 4` (`2` notches)**, aligning the outer rim tabs.
4. **Seat Anti-Inversion Clutch Pair:** Press **`clutch_drive_disc`** onto `Stage 4` (blind hex cap blocks inversion) and seat **`clutch_ring`** into `pvc_cap_fixed_clutch` (`Ø44.6 mm` `45°` keys block inversion across all `360°`).

---

### Step 4 — Fasten Reversible PVC Core & Slide On `spool_cone_clamp`

<figure class="render-card" style="max-width: 780px; margin: 1.25rem 0;">
  <img :src="withBase('/assembly_assets/step_04_pvc_core_closure.png')" alt="Step 4 Close PVC Rewinder Core" data-testid="asm-step-04" />
  <figcaption>Step 4: Fasten the reversible 44.45 mm PVC sleeve with 4x M3 x 8 mm radial screws and slip on spool_cone_clamp.</figcaption>
</figure>

1. Slip the `44.45 mm` PVC sleeve over the spring stack into `pvc_cap_fixed_clutch` and over `pvc_bearing_plug`.
2. Fasten **`4x` `M3 x 8 mm` radial screws** (`2` at each end).
3. Slide `spool_cone_clamp` onto the smooth `48.26 mm` PVC OD (cone fins facing inward) and start one **`M3 x 12 mm` thumbwheel** `2–3` turns.

---

### Step 5 — Drill Chiral Container Holes & Bolt Keyed Pucks

<figure class="render-card" style="max-width: 780px; margin: 1.25rem 0;">
  <img :src="withBase('/assembly_assets/step_05_container_drill_and_pucks.png')" alt="Step 5 Drill Chiral Container Walls and Mount Pucks" data-testid="asm-step-05" />
  <figcaption>Step 5: Hook drill_jig_sidewall on -Y ('L' keeper) and +Y (Hex keeper), drill the spout flap with the stem pad, and bolt pucks with M3 x 8 mm screws.</figcaption>
</figure>

1. **Left (`-Y`) Wall:** Hook `drill_jig_sidewall` onto the `-Y` outside rim (rear edge flush past the finger grooves) and drill the **`3x` mounting bushings** plus the **`L`-marked keeper bushing** (`3.2 mm` bit).
2. **Right (`+Y`) Wall:** Flip `drill_jig_sidewall` onto the `+Y` outside rim and drill the **`3x` mounting bushings** plus the **Hex-marked keeper bushing**. Flipping mirrors the `+6.0 mm` upper hole (`12 mm` mismatch blocks swapping pucks).
3. **Spout PTFE Bulkhead:** Center the `34 x 20 mm` stem pad on the circular pour-spout flap, drill the `2x` `M3` holes (`3.2 mm`) and center PTFE hole (`4.2–4.5 mm`), and bolt `lid_ptfe_bulkhead_inner` and `lid_ptfe_bulkhead_outer` together with **`2x` `M3 x 8 mm` screws** clamping your `4 mm` PTFE tube.
4. **Mount Pucks:** Bolt `trunnion_puck_left` (`L`) and `trunnion_puck_right` (Hex) inside the walls with **`6x` `M3 x 8 mm` screws** (`0.28 mm` recessed flush). Start both external **`M3 x 12 mm` keeper thumbwheels** `3–4` turns captive.

---

### Step 6 — Drop Spool Into Keyed Trunnions & Lock Keeper Pins

<figure class="render-card" style="max-width: 760px; margin: 1.25rem 0;">
  <img :src="withBase('/assembly_assets/gif_02_spool_drop_and_keeper_lock.gif')" alt="Animated Spool Drop and Captive Keeper Lock" data-testid="asm-gif-drop" />
  <figcaption>Animated spool load & swap: straight vertical drop into keyed Hex/U pucks followed by 5.2 mm captive double-shear thumbwheel lock.</figcaption>
</figure>

<figure class="render-card" style="max-width: 780px; margin: 1.25rem 0;">
  <img :src="withBase('/assembly_assets/step_06_spool_load_and_keeper_lock.png')" alt="Step 6 Completed Upside-Down 4L Auto-Rewinding Drybox" data-testid="asm-step-06" />
  <figcaption>Step 6: Completed upside-down 4L drybox with external M3 x 12 mm keeper knobs spun snug and downward PTFE feed to MMU3.</figcaption>
</figure>

1. Slide your `1 kg` filament spool onto the PVC core (`filament unwinding toward +X spout`), snug `spool_cone_clamp`, and tighten its thumbwheel `1/2` turn.
2. Thread filament through the spout funnel into the PTFE tube, drop the spindle into the pucks (`1/2"` hex nut into Right Hex-slot; bare rod into Left U-slot — `8.36 mm` Left slot rejects backwards insertion), clip the 4L lid latches closed, and **spin both external keeper thumbwheels snug (`~4–5` turns)**.

---

## 4. 10-Second Tool-Less Spool Swap

1. Unclip the 4L bin from the base lid and set the bin upright on your bench (`open mouth UP`).
2. Back both external keeper thumbwheels out **`~5 mm` (`8–10` finger flicks)** — they stay **captive on `7.5` threads** inside the brass inserts while clearing both slots `100%`.
3. Lift the spindle out, loosen `spool_cone_clamp` `1/2` turn, swap spools, drop back in, and spin both external knobs snug.
