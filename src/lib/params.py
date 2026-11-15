"""Shared parametric dimensions and helpers for the Wildone 4L Cereal Drybox Rewinder (v2 Option A)."""

from __future__ import annotations
from cadgen import build123d as bd

# --- Wildone 4L Cereal Box Lid Interface (measured from Full_Design_v2.3mf) ---
COLLAR_OUTER_LEN = 211.8
COLLAR_OUTER_WID = 84.5
COLLAR_OUTER_RAD = 18.0
COLLAR_WALL = 1.8
COLLAR_INNER_LEN = COLLAR_OUTER_LEN - 2 * COLLAR_WALL  # 208.2 mm
COLLAR_INNER_WID = COLLAR_OUTER_WID - 2 * COLLAR_WALL  # 80.9 mm
COLLAR_INNER_RAD = COLLAR_OUTER_RAD - COLLAR_WALL      # 16.2 mm

# --- Reworked Base Tray & A-Frame Towers (v2: 73.0mm Clear Span for Wide Spools) ---
BASE_RIM_HEIGHT = 12.0
BASE_FLOOR_THICK = 4.0
TOWER_SPACING_OUTER = 80.0     # Matches outer width inside lid well
TOWER_THICK = 3.5              # 3.5mm structural A-frame web + perimeter stiffening ribs -> 73.0mm clear span!
TOWER_CLEAR_SPAN = TOWER_SPACING_OUTER - 2 * TOWER_THICK  # 73.0 mm
AXLE_HEIGHT_Z = 122.0          # Axle centerline Z above bottom of base (z=0)
TOWER_TOP_Z = 130.0            # Top of A-frame cradle ears
TOWER_BASE_LEN = 126.0         # Footprint along X at base
TOWER_TOP_LEN = 26.0           # Width of cradle head at top

# --- 608 Ball Bearing (McMaster 5972K222: 8x22x7mm) ---
BEARING_ID = 8.0
BEARING_OD = 22.0
BEARING_WID = 7.0
BEARING_FIT_CLEARANCE = 0.10   # Bore = 22.2 mm diameter

# --- Central Axle & Trunnion Cradle ---
AXLE_SHAFT_DIA = 7.85          # Smooth slip fit into 8mm 608 bearing bore
AXLE_FLANGE_DIA = 14.0
AXLE_TOTAL_LEN = 88.0          # Spans across both towers with anti-walk end caps
TRUNNION_SLOT_WIDTH = 8.2      # Drop-in slot width for 7.85mm/8.0mm axle ends
TRUNNION_KEY_FLATS = 7.2       # Anti-rotation flat across axle ends

# --- Torsion Spring & Slipping Clutch Hub (v2: Fits inside 46mm OD Drum) ---
SPRING_HUB_LEN = 66.0          # 66mm long drum fits cleanly inside 73.0mm clear span
DRUM_INNER_DIA = 41.0          # 41.0mm internal clutch chamber inside 46mm OD barrel
CLUTCH_RING_OD = 40.6          # Slipping clutch shoes engage 41mm ID chamber

# --- Option A: Coarse Continuous Thread + Deep Interleaving Cones (48-76mm ID, 35-70mm Width) ---
DRUM_OUTER_DIA = 46.0          # 46mm root cylinder clears even small 48-50mm spool bores
THREAD_PITCH = 6.0             # Coarse 6mm pitch trapezoidal/diamond thread for fast spin-on
THREAD_HEIGHT = 48.0           # Full-length continuous thread from z = -16 to +32
CONE_MIN_DIA = 46.0            # Matches 46mm barrel so 48mm bores slide right onto cone taper
CONE_MAX_DIA = 78.0            # Centers spools up to 76mm ID (cardboard, Hatchbox, Ultimaker, etc.)
CONE_HEIGHT = 22.0             # Deep 22mm cone taper on both fixed flange and threaded nut
CONE_FINGER_COUNT = 6          # 6 interleaving conical fingers so cones intermesh on narrow spools!
DRUM_FLANGE_DIA = 82.0         # Fixed stop flange on one side
SPOOL_NUT_OD = 84.0            # Winged nut outer grip diameter
