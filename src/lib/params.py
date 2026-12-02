"""Shared parametric dimensions for Wildone/Skroam 4L Caliper-Matched PVC-Core Rewinder (v9.1)."""

from __future__ import annotations

# --- Caliper-Measured 4L Cereal Container Geometry (Matched to Printables #1560430 Fusion 360 STEP) ---
# Inverted container coordinate frame (flat lid top resting on MMU3 shelf at Z = 0.0 mm, closed floor at Z = +239.0 mm):
#   - 3 offset ergonomic grip grooves occupy X in [-95, -24] mm (pinching to 77.3 mm inner width at X = -70 mm).
#   - Flat drafted sidewall spans X in [-24, +95] mm with exact planar equation:
#       |Y_in(X, Z)| = 42.108 + 0.01243 * (X - 2.0) - 0.03138 * (Z - 122.0)   [mm]
#     (lengthwise draft = +0.712 deg widening toward +X spout; vertical draft = -1.797 deg narrowing toward +Z top).
AXLE_X = 2.0                   # +2.0 mm toward spout end -> keeps 44mm pucks (X = -20..+24mm) 100% clear of X < -24mm grip grooves!
AXLE_HEIGHT_Z = 122.0          # Spool center height above lid deck (clears 205mm spool bottom Z=19.5mm & top Z=224.5mm < 237mm!)
WALL_CENTER_Y = 41.98          # Drafted puck outer-face center Y (0.07 mm skin margin inside 42.05 mm calipered bin wall)
WALL_DRAFT_DX = 0.01243        # d|Y|/dX (+0.712 deg)
WALL_DRAFT_DZ = -0.03138       # d|Y|/dZ (-1.797 deg)
BOX_MID_INNER_WID = 2.0 * WALL_CENTER_Y  # 84.10 mm nominal center span (max outer corner span ~ 85.94 mm)

# --- M3 Hardware & Brass Heat-Set Inserts (Standard Ruthex / Voron / McMaster M3x4x4.5mm) ---
M3_CLEAR_DIA = 3.40            # M3 screw clearance hole
M3_CSK_DIA = 6.20              # 90-deg M3 flat-head countersink outer diameter
M3_INSERT_BORE_DIA = 4.00      # Standard 4.0 mm heat-set pilot bore for M3 brass inserts
M3_INSERT_DEPTH = 4.60         # Pocket depth for M3x4mm brass heat-set insert

# --- Off-The-Shelf Local Hardware Store Components (Home Depot / Lowe's / Ace + User's 608RS) ---
# 1. User's 608RS Double-Sealed Ball Bearings (8mm ID x 22mm OD x 7mm Wide, Qty 2)
BEARING_ID = 8.0
BEARING_OD = 22.0
BEARING_WID = 7.0
BEARING_FIT_CLEARANCE = 0.20   # Bore = 22.20 mm diameter

# 2. Home Depot Everbilt 5/16"-18 Zinc-Plated Threaded Rod (cut to exact 3.00 in. = 76.20 mm -> 12 axles per 36" rod!)
AXLE_PIN_DIA = 7.9375          # 5/16 in. (7.9375 mm) -> 0.06 mm slip fit in 608RS (8.00 mm ID)
AXLE_PIN_LEN = 76.20           # Exact 3.00 inches (Y = -38.10 to +38.10 mm -> leaves 4.0mm outer puck wall for M3 insert!)

# 3. Home Depot Everbilt 5/16"-18 Zinc Hex Nuts (Qty 2: 1x Trunnion Anti-Rotation Lock, 1x Spring Stage 1 Anchor)
HEX_NUT_AF = 12.70             # 1/2 in. (12.70 mm) across flats
HEX_NUT_THICK = 6.75           # Standard ASME B18.2.2 5/16"-18 hex nut thickness
HEX_NUT_POCKET_AF = 13.05      # Printed hex pocket across flats

# 4. Home Depot / Lowe's 1-1/2" Schedule 40 PVC Pipe Sleeve (ASTM D1785, cut to exact 1-3/4 in. = 44.45 mm!)
PVC_OUTER_DIA = 48.26          # 1.900 in. exact ASTM D1785 OD
PVC_INNER_DIA = 40.64          # Nominal ID (3.81 mm wall)
PVC_CUT_LEN = 44.45            # Exact 1-3/4 inches! (~13 dryboxes per $4 2-ft stick at Home Depot)
PVC_SOCKET_ID = 48.56          # 0.15 mm/side slip-fit socket in pvc_cap_fixed_clutch
PVC_PLUG_OD = 40.48            # Snug slip-fit plug for pvc_bearing_plug

# 5. Simulation-Optimized v9 PVC-Bore 4-Stage PETG Spiral Spring Pack (OD = 39.20 mm -> 0.72mm/side PVC clearance!)
PETG_SPRING_OUTER_R = 19.60    # 39.20 mm OD (clears all 1-1/2" Sch 40 PVC pipes with zero sanding!)
PETG_SPRING_RIM_IN_R = 18.00   # 1.60 mm solid outer rim wall
PETG_SPRING_TAB_R = 18.80      # Mid-radius of outer rim drive tabs & clutch drive forks
PETG_SPRING_BLADE_T = 1.65     # 1.65 mm radial blade thickness (4 solid perimeters, 3.18 mm coil air gap!)
PETG_SPRING_BLADE_H = 7.00     # 7.00 mm active blade axial width
PETG_SPRING_TURNS = 2.25       # 2.25 free turns per stage
PETG_STAGE1_H = 8.0            # Stage 1 height (houses 6.75mm 5/16"-18 hex nut)
PETG_STAGE_H = 7.6             # Stages 2, 3, 4 height (7.0mm blade recessed 0.6mm below rim -> zero rub!)

# 6. Optional McMaster 9271K635 Music-Wire Backup Dimensions
TORSION_SPRING_ID = 10.87
TORSION_SPRING_OD = 12.90
TORSION_WIRE_DIA = 1.016
TORSION_COIL_COUNT = 10.5
TORSION_COIL_LEN_MAX = 11.94
TORSION_LEG_TRIM_LEN = 14.8

# --- Hub & Skeletal Spool Centering Cones ---
SPRING_HUB_LEN = 64.0          # Total assembled hub length (z_hub = -32.0 to +32.0 mm)
CLUTCH_CHAMBER_DIA = 41.8      # 41.80 mm 12-detent bore inside pvc_cap_fixed_clutch (Tc = 120 N*mm)
CONE_MIN_DIA = 48.8
CONE_MAX_DIA = 76.0            # Centers all 50-75 mm spool bores
CONE_FLANGE_DIA = 80.0
CONE_FINGER_COUNT = 6

# --- Downward Lid / Spout-Flap PTFE Bulkhead Port (X = +68.0 mm dead-center in circular spout cap!) ---
PTFE_PORT_X = 68.0
PTFE_TUBE_OD = 4.00
