"""Shared parametric dimensions for the Wildone 4L Cereal Drybox Rewinder (v3: McMaster Steel Axle + Stiff Clutch)."""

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

# 3. McMaster 6057N16: Passivated Carbon Steel Set-Screw Shaft Collar (DIN 705, 8mm ID x 16mm OD x 8mm Wide)
COLLAR_6057N16_ID = 8.0
COLLAR_6057N16_OD = 16.0
COLLAR_6057N16_WID = 8.0
COLLAR_SETSCREW_RAD = 2.0      # M4 hex socket set screw protruding dog key (r = 8.0 to 10.2 mm)
COLLAR_DOG_R_MAX = 10.2

# 4. McMaster 9271K635 / 9271K912: 360-Deg Deflection Music-Wire Helical Torsion Spring (2x on 8mm shaft)
TORSION_SPRING_ID = 9.0        # 0.343"-0.360" (8.7-9.1 mm) ID clears 8.0 mm dowel shaft
TORSION_SPRING_OD = 13.5       # 0.508"-0.549" (12.9-13.9 mm) coil OD
TORSION_WIRE_DIA = 1.10        # 0.040"-0.045" (1.02-1.14 mm) music wire diameter
TORSION_COIL_LEN = 12.0        # Axial length of 10.5-coil body

# --- Torsion Spring & Directional Flexure-Pawl Slipping Clutch (v4: McMaster Spring + Printed 4-Pawl Clutch) ---
SPRING_HUB_LEN = 64.0          # 64.0mm long drum (centered at Y = +0.5mm: Y = -31.5 to +32.5mm)
DRUM_INNER_DIA = 41.0          # 41.0mm internal clutch chamber inside 46mm OD barrel
CLUTCH_RING_OD = 40.6          # Flexure-pawl clutch shoes engage 41mm ID ratchet detents
SPRING_BLADE_COUNT = 4         # 4 cantilevered flexure-pawl clutch shoes + spring leg anchors
SPRING_BLADE_THICK = 2.1       # 2.1mm thick drive spokes
SPRING_STAGE_HEIGHT = 19.0     # 19.0mm axial height per stage (2 stages = 38.0mm inside 40.0mm chamber)

# --- Option A: Coarse Continuous Thread + Deep Interleaving Cones (48-76mm ID, 35-71mm Width) ---
DRUM_OUTER_DIA = 46.0          # 46mm root cylinder clears even small 48-50mm spool bores
THREAD_PITCH = 6.0             # Coarse 6mm pitch trapezoidal/diamond thread for fast spin-on
CONE_MIN_DIA = 46.0            # Matches 46mm barrel so 48mm bores slide right onto cone taper
CONE_MAX_DIA = 78.0            # Centers spools up to 76mm ID (cardboard, Hatchbox, Ultimaker, etc.)
CONE_HEIGHT = 22.0             # Deep 22mm cone taper on both fixed flange and threaded nut
CONE_FINGER_COUNT = 6          # 6 interleaving conical fingers so cones intermesh on narrow spools!
DRUM_FLANGE_DIA = 82.0         # Fixed stop flange on one side
SPOOL_NUT_OD = 84.0            # Winged nut outer grip diameter
