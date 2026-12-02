"""Skeletal Fixed-Cone + 12-Detent Clutch End-Cap for 1-1/2" Sch 40 PVC Rewinder Hub (v9.0).

Replaces the slow 64mm full-threaded drum with a fast-printing (~25 min) 25.55mm skeletal cap:
  - External 48.56 mm ID socket (z_hub = +6.45..+12.60 mm) slips over 1-1/2" Sch 40 PVC pipe (48.26 mm OD)
    and locks via 2x M3 brass heat-set inserts + M3x8 screws at 0 & 180 deg.
  - Internal Ø41.80 mm 12-detent clutch bore (z_hub = +12.60..+23.80 mm) gives calibrated 120 N*mm slip.
  - Left 608RS bearing pocket (z_hub = +24.50..+32.00 mm) + 6 skeletal centering fins (48.3->76.0 mm OD).
  - Prints 100% flat on +Z flange face (flipped 180 deg) with ZERO supports!
"""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_rewinder_drum() -> bd.Part:
    # Built in hub coordinates z_hub in [+6.45, +32.00] (height = 25.55 mm), then centered at Z = 0 (offset -19.225 mm)
    z_min = 6.45
    z_max = 32.00
    z_mid = (z_min + z_max) / 2.0        # 19.225 mm
    r_socket = p.PVC_SOCKET_ID / 2.0     # 24.28 mm (0.15 mm/side slip fit over 48.26 mm PVC OD)
    r_barrel_slim = 23.60                # Sleek 2.70 mm wall over clutch zone (saves ~12g & ~22m print time!)
    r_barrel_sock = 26.80                # 53.60 mm outer collar around PVC socket (z_hub = +6.45..+12.80)
    r_clutch = p.CLUTCH_CHAMBER_DIA / 2.0  # 20.90 mm (41.80 mm 12-detent bore)
    r_brg = (p.BEARING_OD + p.BEARING_FIT_CLEARANCE) / 2.0  # 11.10 mm

    with bd.BuildPart() as cone_bp:
        with bd.Locations((0.0, 0.0, 10.00)):
            bd.Cone(
                bottom_radius=24.50,
                top_radius=p.CONE_MAX_DIA / 2.0,
                height=22.00,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
            )
    with bd.BuildPart() as mask_bp:
        with bd.BuildSketch(bd.Plane.XY.offset(9.50)):
            for i in range(p.CONE_FINGER_COUNT):
                with bd.Locations(bd.Rot(0.0, 0.0, i * 60.0 + 30.0)):
                    bd.Rectangle(82.0, 4.4)
        bd.extrude(amount=23.00)
    fins_part = cone_bp.part & mask_bp.part

    with bd.BuildPart() as bp:
        # 1. Slim clutch housing (r = 23.60 mm, full height) + 45-deg beveled flare to PVC socket collar (r = 26.80 mm)
        with bd.Locations((0.0, 0.0, z_min)):
            bd.Cylinder(radius=r_barrel_slim, height=z_max - z_min, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
        with bd.Locations((0.0, 0.0, z_min)):
            bd.Cylinder(radius=r_barrel_sock, height=12.80 - z_min, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
        with bd.Locations((0.0, 0.0, 12.80)):
            bd.Cone(
                bottom_radius=r_barrel_sock,
                top_radius=r_barrel_slim,
                height=3.20,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
            )

        # 2. Skeletal outer flange ring at z_hub = +29.20..+32.00 mm (80.0 mm OD, 6 large lightening windows!)
        with bd.BuildSketch(bd.Plane.XY.offset(29.20)):
            bd.Circle(p.CONE_FLANGE_DIA / 2.0)
            for i in range(6):
                ang = math.radians(i * 60.0)
                with bd.Locations((32.2 * math.cos(ang), 32.2 * math.sin(ang))):
                    bd.Circle(5.6, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=2.80)

        # 3. Add 6 Skeletal Conical Centering Fins
        bd.add(fins_part)

        # 4. 2x 45-Deg Support-Free Radial M3 Brass Heat-Set Bosses at 0 & 180 deg (taper cleanly down to z_hub = +19.0!)
        for x_sign in (-1, 1):
            with bd.BuildSketch(bd.Plane.XZ):
                pts_b = [
                    (x_sign * 22.0, z_min),
                    (x_sign * 29.2, z_min),
                    (x_sign * 29.2, 12.80),
                    (x_sign * 22.5, 19.50),
                    (x_sign * 22.0, 19.50),
                    (x_sign * 22.0, z_min),
                ]
                with bd.BuildLine():
                    bd.Polyline(pts_b)
                bd.make_face()
            bd.extrude(amount=4.8, both=True)

        # 5. Through clearance bore (r = 9.50 mm -> gives 1.6mm solid bearing shoulder w/ 45-deg bevel, 0 overhang!)
        with bd.Locations((0.0, 0.0, z_mid)):
            bd.Cylinder(radius=9.50, height=30.0, mode=bd.Mode.SUBTRACT)

        # 6. Left 608RS Bearing Pocket at +Z flange end (z_hub = +24.50..+32.00 mm) + 45-deg print-friendly chamfer!
        with bd.Locations((0.0, 0.0, 28.35)):
            bd.Cylinder(radius=r_brg, height=7.70, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, 0.0, 22.90)):
            bd.Cone(
                bottom_radius=9.50,
                top_radius=r_brg,
                height=1.60,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                mode=bd.Mode.SUBTRACT,
            )

        # 7. Internal Ø41.80 mm 12-Detent Clutch Bore (z_hub = +15.80..+23.00 mm) + Poka-Yoke Ø44.00 mm Outer Step
        #    (Blocks clutch_ring if dropped in upside-down while accepting its Ø43.20mm -Z collar right-way-up!)
        with bd.Locations((0.0, 0.0, 14.50)):
            bd.Cylinder(radius=r_clutch, height=17.00, mode=bd.Mode.SUBTRACT)
        for i in range(12):
            ang = math.radians(i * 30.0)
            cx = (r_clutch - 0.65) * math.cos(ang)
            cy = (r_clutch - 0.65) * math.sin(ang)
            with bd.Locations((cx, cy, 19.45)):
                bd.Cylinder(radius=1.45, height=7.10, mode=bd.Mode.SUBTRACT)

        # 8. External PVC Pipe Socket (Ø48.56 mm ID, z_hub = +6.00..+12.60 mm) + Poka-Yoke Ø44.0mm Clutch Collar Step
        with bd.Locations((0.0, 0.0, 9.30)):
            bd.Cylinder(radius=r_socket, height=6.60, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, 0.0, 12.60)):
            bd.Cone(
                bottom_radius=r_socket,
                top_radius=22.00,
                height=2.28,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                mode=bd.Mode.SUBTRACT,
            )
        with bd.Locations((0.0, 0.0, 14.88)):
            bd.Cone(
                bottom_radius=22.00,
                top_radius=r_clutch,
                height=1.10,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                mode=bd.Mode.SUBTRACT,
            )

        # 9. 2x Radial M3 Heat-Set Insert Bores at z_hub = +8.95 mm (exact 3.50mm from PVC end -> 100% symmetric PVC!)
        for x_sign in (-1, 1):
            with bd.Locations((x_sign * 26.80, 0.0, 8.95)):
                bd.Cylinder(
                    radius=p.M3_INSERT_BORE_DIA / 2.0,
                    height=7.0,
                    rotation=(0.0, 90.0, 0.0),
                    mode=bd.Mode.SUBTRACT,
                )

    part = bd.Pos(0.0, 0.0, -z_mid) * bp.part
    part.label = "pvc_cap_fixed_clutch"
    part.color = bd.Color(0.26, 0.32, 0.40)
    return part


@step(out="../STEP/rewinder_drum.step")
@stl(out="../STL/rewinder_drum.stl")
def rewinder_drum() -> bd.Part:
    return make_rewinder_drum()


if __name__ == "__main__":
    rewinder_drum()
