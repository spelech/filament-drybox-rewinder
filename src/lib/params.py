"""Shared parametric dimensions for the Wildone 4L Right-Side-Up Drybox Auto-Rewinder (v8.0)."""

from __future__ import annotations

# --- Upside-Down Wildone 4L Cereal Box Lid-Recess Interface (v8.1: Non-Destructive + Thread1 Cap) ---
COLLAR_OUTER_LEN = 211.8       # Exact Wildone 4L lid recess outer length (measured from Full_Design_v2.3mf)
COLLAR_OUTER_WID = 84.5        # Exact Wildone 4L lid recess outer width (wider end of container!)
COLLAR_OUTER_RAD = 18.0
COLLAR_WALL = 5.0
COLLAR_INNER_LEN = COLLAR_OUTER_LEN - 2 * COLLAR_WALL  # 201.8 mm
COLLAR_INNER_WID = COLLAR_OUTER_WID - 2 * COLLAR_WALL  # 74.5 mm
COLLAR_INNER_RAD = COLLAR_OUTER_RAD - COLLAR_WALL      # 13.0 mm
BASE_FLOOR_THICK = 4.0
BASE_RIM_HEIGHT = 12.0         # 12.0 mm stiffened lid-collar frame (stepped arm lap-joint shelf at Z = 7.0 mm)

# --- Rigid Flat-Printable Arms with Bayonet J-Hook Anti-Lift-Off Saddles (0 Top Clips/Screws!) ---
ARM_OUTER_Y = 42.25            # Outer face at Y = +-42.25 mm (84.5 mm full lid width -> 76.5 mm inner span!)
ARM_WEB_THICK = 4.0            # 4.0 mm structural web
AXLE_HEIGHT_Z = 122.0          # Spool bottom: 22.0mm (Ø200) / 19.5mm (Ø205); top: 222-224.5mm (15.5-18mm headroom!)
TOWER_TOP_Z = 135.0            # Solid 6.5mm anti-lift-off roof directly above the Bayonet J-hook axle pocket!

# --- Off-The-Shelf Local Hardware Store Components (v8.1: Home Depot + User's 608RS Bearings) ---
# 1. User's 608RS Double-Sealed Ball Bearings (8mm ID x 22mm OD x 7mm Wide, Qty 2)
BEARING_ID = 8.0
BEARING_OD = 22.0
BEARING_WID = 7.0
BEARING_FIT_CLEARANCE = 0.20   # Bore = 22.2 mm diameter

# 2. Home Depot Everbilt 5/16"-18 x 36" Zinc-Plated Threaded Rod (cut to 80.0 mm long -> 11 axles per rod!)
AXLE_PIN_DIA = 7.9375          # 5/16 in. (7.9375 mm) -> 0.06 mm slip fit in 608RS (8.00 mm ID)
AXLE_PIN_LEN = 80.0            # Y = -40.0 to +40.0 mm (enclosed inside 84.5 mm lid-base width!)

# 3. Home Depot Everbilt 5/16"-18 Zinc Hex Nuts (Qty 2; replaces both McMaster 9506T4 shaft collars!)
HEX_NUT_AF = 12.70             # 1/2 in. (12.70 mm) across flats
HEX_NUT_THICK = 6.75           # Standard ASME B18.2.2 5/16"-18 finished hex nut thickness
HEX_NUT_POCKET_AF = 13.05      # Printed hex pocket across flats (0.175 mm/side clearance for crisp lock)

# 4. Simulation-Optimized v8 4-Stage Flat-Printable PETG Series Spiral Spring Pack (8/8 PASS Fresh & 30d Creep!)
#    - Inside Ø41.8 mm drum chamber (r = 20.9 mm): 4 stages in series -> k_pack = 7.57 N*mm/rad (47.6 N*mm/turn)
#    - At Tc = 120 N*mm clutch slip (2.52 spool turns): strain = 1.80% (78.8% PETG yield), bind_margin = +0.06 t/stg!
PETG_SPRING_OUTER_R = 20.05    # 40.1 mm OD (0.85 mm radial running clearance inside 41.8 mm chamber bore)
PETG_SPRING_RIM_IN_R = 18.45   # 1.60 mm solid outer rim wall
PETG_SPRING_BLADE_T = 1.70     # 1.70 mm radial blade thickness (4 solid perimeters, 3.26 mm air gap between coils!)
PETG_SPRING_BLADE_H = 6.60     # 6.60 mm active blade axial width
PETG_SPRING_TURNS = 2.25       # 2.25 free turns per stage (zero coil binding before clutch slip!)
PETG_STAGE1_H = 8.0            # Stage 1 height (accommodates 6.75mm 5/16"-18 hex nut + 0.90mm roof)
PETG_STAGE_H = 7.3             # Stages 2, 3, 4 height (6.6mm blade recessed 0.7mm below rim -> zero rub!)

# 5. Optional Backup: McMaster 9271K635 (LH) 360-Deg Music-Wire Helical Torsion Springs (2x in series)
#    OR Harbor Freight Bauer #56197 6ft Keychain Tape Measure Flat Steel Clock Spring ($2.49 local!)
TORSION_SPRING_ID = 10.87
TORSION_SPRING_OD = 12.90
TORSION_WIRE_DIA = 1.016
TORSION_COIL_COUNT = 10.5
TORSION_COIL_LEN_MAX = 11.94
TORSION_LEG_TRIM_LEN = 14.8

# --- Universal Threaded Rewinder Drum & Calibrated 4-Pawl Slipping Clutch (v8.0) ---
SPRING_HUB_LEN = 64.0          # 64.0 mm drum (centered at z_axle = +1.80 mm -> Y = -33.80..+30.20 mm)
DRUM_CHAMBER_LEN = 45.6        # 45.6 mm internal spring + clutch chamber (z_drum = -22.80..+22.80 mm)
DRUM_INNER_DIA = 41.8          # 41.8 mm chamber bore (r = 20.9 mm) inside 46.0 mm barrel
DRUM_OUTER_DIA = 46.0          # 46.0 mm barrel (49.3 mm thread major OD -> fits >= 50 mm ID spools incl. Prusament 51mm!)
THREAD_PITCH = 6.0             # Coarse 6 mm pitch fast-spin thread
CONE_MIN_DIA = 46.0
CONE_MAX_DIA = 78.0            # Centers spools up to 76 mm ID (cardboard, Hatchbox, Ultimaker, Bambu, etc.)
CONE_HEIGHT = 22.0
CONE_FINGER_COUNT = 6          # 6 interleaving conical fingers with micro-grip ribs (SF = 2.0-6.2x against slip!)
DRUM_FLANGE_DIA = 82.0
SPOOL_NUT_OD = 84.0
