"""Shared parametric dimensions for the Wildone 4L Right-Side-Up Drybox Auto-Rewinder (v8.0)."""

from __future__ import annotations

# --- Right-Side-Up Wildone 4L Cereal Box Interior Floor & Wall Interface (v8.0) ---
# Floor interior measures ~198-205 mm long x 80-82 mm wide (tapering outward ~1.5 deg to ~84.5 mm at lid).
BASE_FLOOR_LEN = 168.0         # Compact, rigid floor platform (sits dead-flat inside ~198mm floor length)
BASE_FLOOR_WID = 79.0          # Clears narrowest ~80-82mm bottom floor width with 1-3mm margin
BASE_FLOOR_RAD = 14.0          # Matches rounded interior bottom corners of Wildone 4L container
BASE_FLOOR_THICK = 5.0         # Solid floor height (stepped arm lap-joint shelf at Z = 5.0 mm)
BASE_RIM_HEIGHT = 10.0         # Perimeter stiffening wall + arm lap-joint pocket walls (Z = 0..10.0 mm)

# --- Rigid Wall-Braced Side Frames with Bayonet J-Hook Anti-Lift-Off Saddles (0 Top Clips/Screws!) ---
ARM_OUTER_Y = 39.5             # Outer face at Y = +-39.5 mm (79.0 mm total base width)
ARM_WEB_THICK = 4.0            # 4.0 mm structural web -> 71.0 mm clear inner span (fits spools up to 70 mm wide!)
ARM_STABILIZER_Y = 41.0        # Upper wall-kiss stabilizer tabs (82.0 mm span at Z=100mm where box widens to ~83mm)
AXLE_HEIGHT_Z = 116.0          # Spool bottom: 16.0mm (Ø200) / 13.5mm (Ø205); top: 216-218.5mm (21.5mm lid headroom!)
TOWER_TOP_Z = 129.0            # Solid 6.5mm anti-lift-off roof directly above the J-hook axle pocket!

# --- Off-The-Shelf Local Hardware Store Components (v8.0: Home Depot + User's 608RS Bearings) ---
# 1. User's 608RS Double-Sealed Ball Bearings (8mm ID x 22mm OD x 7mm Wide, Qty 2)
BEARING_ID = 8.0
BEARING_OD = 22.0
BEARING_WID = 7.0
BEARING_FIT_CLEARANCE = 0.20   # Bore = 22.2 mm diameter

# 2. Home Depot Everbilt 5/16"-18 x 36" Zinc-Plated Threaded Rod (cut to 75.0 mm long -> 12 axles per rod!)
AXLE_PIN_DIA = 7.9375          # 5/16 in. (7.9375 mm) -> 0.06 mm slip fit in 608RS (8.00 mm ID)
AXLE_PIN_LEN = 75.0            # Y = -37.5 to +37.5 mm (enclosed inside 79.0 mm cradle width!)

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
