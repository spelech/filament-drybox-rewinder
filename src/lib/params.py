"""Shared parametric dimensions and helpers for the Wildone 4L Cereal Drybox Rewinder."""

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

# --- Reworked Base Tray & A-Frame Towers ---
BASE_RIM_HEIGHT = 12.0
BASE_FLOOR_THICK = 4.0
TOWER_SPACING_OUTER = 80.0     # Matches outer width inside lid well
TOWER_THICK = 5.5              # 5.5mm thick A-frame walls (clear inside spacing = 69.0mm)
TOWER_CLEAR_SPAN = TOWER_SPACING_OUTER - 2 * TOWER_THICK  # 69.0 mm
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

# --- Torsion Spring & Slipping Clutch Hub ---
SPRING_HUB_LEN = 58.0          # Fits inside 64mm clear span between towers
CLUTCH_RING_OD = 46.0          # Inside 48mm inner wall of drum
DRUM_INNER_DIA = 48.0
DRUM_OUTER_DIA = 52.0          # Fits 52mm to 75mm spools
DRUM_FLANGE_DIA = 82.0         # Fixed stop flange on one side
SPOOL_NUT_OD = 82.0            # Quick-turn wing nut on other side
THREAD_MAJOR_DIA = 51.5        # Coarse external thread on drum for universal spool nut
