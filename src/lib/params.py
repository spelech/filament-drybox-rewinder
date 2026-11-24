"""Shared parametric dimensions for the Wildone 4L Cereal Drybox Rewinder (v6: Series 9271K635 Springs + Calibrated Clutch)."""

from __future__ import annotations

# --- Wildone 4L Cereal Box Lid Interface (measured from Full_Design_v2.3mf) ---
COLLAR_OUTER_LEN = 211.8
COLLAR_OUTER_WID = 84.5
COLLAR_OUTER_RAD = 18.0
COLLAR_WALL = 5.0
COLLAR_INNER_LEN = COLLAR_OUTER_LEN - 2 * COLLAR_WALL  # 201.8 mm
COLLAR_INNER_WID = COLLAR_OUTER_WID - 2 * COLLAR_WALL  # 74.5 mm
COLLAR_INNER_RAD = COLLAR_OUTER_RAD - COLLAR_WALL      # 13.0 mm

# --- Reworked Base Tray & A-Frame Towers (73.0mm Clear Span + Open +-X Bays for Reused Lid Cap) ---
BASE_RIM_HEIGHT = 12.0
BASE_FLOOR_THICK = 4.0
TOWER_SPACING_OUTER = 83.0     # Outer span across towers (Y = -41.5 to +41.5 mm)
TOWER_THICK = 5.0              # 5.0mm structural A-frame web -> 73.0mm clear span (Y = -36.5 to +36.5 mm)
TOWER_CLEAR_SPAN = TOWER_SPACING_OUTER - 2 * TOWER_THICK  # 73.0 mm
AXLE_HEIGHT_Z = 122.0          # Axle centerline Z above bottom of base (z=0)
TOWER_TOP_Z = 131.0            # Top of A-frame cradle ears
TOWER_BASE_LEN = 64.0          # Confined to X = -32..+32mm so X = +-32..+-100.9mm bays are 100% open for Thread1 cap!
TOWER_TOP_LEN = 28.0           # Width of cradle head at top

# --- Off-The-Shelf McMaster-Carr Hardware ---
# 1. McMaster 5972K222: 608 Double-Shielded Ball Bearing (8mm ID x 22mm OD x 7mm Wide)
BEARING_ID = 8.0
BEARING_OD = 22.0
BEARING_WID = 7.0
BEARING_FIT_CLEARANCE = 0.20   # Bore = 22.2 mm diameter

# 2. McMaster 97355A439: Pull-Out Dowel Pin, 1050-1095 Spring Steel, 8mm Dia x 80mm Long, M5x0.8 Tapped End
AXLE_PIN_DIA = 8.0
AXLE_PIN_LEN = 80.0            # Y = -40.0 to +40.0 mm (enclosed inside 83.0mm A-frame outer width)
AXLE_TAPPED_DIA = 5.0          # M5 x 0.8 mm internal thread on one end (10mm deep)

# 3. McMaster 9506T4: 2024 Aluminum One-Piece Clamping Shaft Collar (8mm ID x 18mm OD x 9mm Wide)
#    Uses a stock M3 x 0.5 mm socket-head cap screw (2.5mm hex key) whose tangential head/tip serve directly as a steel key.
COLLAR_9506T4_ID = 8.0
COLLAR_9506T4_OD = 18.0
COLLAR_9506T4_WID = 9.0
COLLAR_SCREW_OFFSET = 6.5      # Radial offset of tangential M3 clamping screw centerline from shaft axis
COLLAR_SCREW_SPAN = 22.0       # Full tangential span across protruding M3 head & threaded tip (-11.0 to +11.0 mm)

# 4. McMaster 9271K635 (Left-Hand) / 9271K698 (Right-Hand): 360-Deg Music-Wire Helical Torsion Spring
#    2x in SERIES on the 8mm shaft -> 720-deg capacity at 1.50 in-lbf (0.170 N-m) max torque, k_eff = 0.235 N-mm/deg
TORSION_SPRING_ID = 10.87      # Free ID = 0.428" (10.87 mm); Min shaft clearance ID = 0.343" (8.71 mm > 8.0 mm shaft)
TORSION_SPRING_OD = 12.90      # 0.508" (12.90 mm) coil OD
TORSION_WIRE_DIA = 1.016       # 0.040" (1.016 mm) ASTM A228 music wire diameter
TORSION_COIL_COUNT = 10.5
TORSION_COIL_LEN_MAX = 11.94   # 0.470" (11.94 mm) Spring Length @ Max Torque
TORSION_LEG_TRIM_LEN = 14.8    # Trim 2.0" (50.8mm) stock legs to ~14.8mm past coil center (inside 16.0mm closed pocket)

# --- Series Spring Drivetrain & Calibrated 4-Pawl Slipping Clutch (v6) ---
SPRING_HUB_LEN = 64.0          # 64.0mm long drum (centered at Y = -1.0mm in world coords)
DRUM_CHAMBER_LEN = 44.5        # 44.5mm internal clutch & spring chamber (z = -22.25 to +22.25 mm)
DRUM_INNER_DIA = 41.0          # 41.0mm internal clutch bore inside 46mm OD barrel (r = 20.5 mm)
CLUTCH_RING_OD = 40.5          # 20.25mm outer clutch ring radius (0.25mm running clearance inside 20.5mm bore)
CLUTCH_STAGE_HEIGHT = 12.0     # 12.0mm axial height of 4-pawl slipping clutch ring (8.0mm active pawl width)
ANCHOR_HUB_LEN = 9.0           # 9.0mm wide stationary anchor hub around 9506T4 collar
COUPLER_THICK = 5.4            # 5.4mm thick floating series coupler web (8.25mm ID journal on 8mm shaft)

# --- Option A: Coarse Continuous Thread + Deep Interleaving Cones (48-76mm ID, 35-71mm Width) ---
DRUM_OUTER_DIA = 46.0          # 46mm root cylinder clears even small 48-50mm spool bores
THREAD_PITCH = 6.0             # Coarse 6mm pitch trapezoidal/diamond thread for fast spin-on
CONE_MIN_DIA = 46.0            # Matches 46mm barrel so 48mm bores slide right onto cone taper
CONE_MAX_DIA = 78.0            # Centers spools up to 76mm ID (cardboard, Hatchbox, Ultimaker, etc.)
CONE_HEIGHT = 22.0             # Deep 22mm cone taper on both fixed flange and threaded nut
CONE_FINGER_COUNT = 6          # 6 interleaving conical fingers so cones intermesh on narrow spools!
DRUM_FLANGE_DIA = 82.0         # Fixed stop flange on one side
SPOOL_NUT_OD = 84.0            # Winged nut outer grip diameter
