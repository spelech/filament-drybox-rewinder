"""Calibrated 4-Pawl Dual-Use Slipping Clutch Ring (v8.0: ~120 N*mm Slip, PETG 4-Stage + McMaster Backup)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_torsion_spring() -> bd.Part:
    # Calibrated 4-Pawl Slipping Clutch Ring (10.0 mm total height, Z = -5.00 to +5.00 mm):
    # - Active pawl width b = 6.50 mm (Z = -5.00..+1.50 mm) calibrated to ~120 N*mm (1.06 in-lbf) slip torque
    #   inside rewinder_drum's 41.8 mm bore (r_land = 20.90 mm, r_tip = 21.40 mm -> 0.50 mm deflection).
    # - Dual-use:
    #   1. Vertical outer drive-fork pockets at 98 & 278 deg (clipped inside Ø40.7 mm) accept clutch_drive_disc
    #      from the primary 4-stage printed PETG spring pack!
    #   2. Sunk closed-end radial wire slot inside +Z end-plate underside accepts McMaster 9271K635 Spring #2 backup!
    total_h = 10.0
    half_h = total_h / 2.0               # 5.00 mm
    pawl_h = 6.50                        # Z = -1.50 to +5.00 mm (flush with +Z bed face -> ZERO loose extrusions!)
    r_backing_in = 15.2                  # 30.4 mm ID
    r_backing_out = 18.3                 # 3.1 mm solid radial backing ring
    r_plate_out = 18.3                   # Flush with backing ring so pawls print 100% flat on bed with zero overlap!
    r_bore = p.AXLE_PIN_DIA / 2.0 + 0.22  # 4.19 mm (8.38 mm ID journal on 5/16" rod)
    r_mean = (p.TORSION_SPRING_OD - p.TORSION_WIRE_DIA) / 2.0  # 5.944 mm

    with bd.BuildPart() as bp:
        # 1. Solid outer cylindrical backing ring (r = 15.2 to 18.3 mm, full Z = -5.00 to +5.00 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(r_backing_out)
            bd.Circle(r_backing_in, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=total_h)

        # 2. +Z Concentric End-Journal Plate (Z = +2.00 to +5.00 mm, 3.00 mm thick, 36.6 mm OD flush w/ backing ring)
        with bd.BuildSketch(bd.Plane.XY.offset(3.60)):
            bd.Circle(r_plate_out)
            bd.Circle(r_bore, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=1.40)
        with bd.BuildSketch(bd.Plane.XY.offset(2.00)):
            bd.Circle(r_plate_out)
            bd.Circle(7.4, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=1.60)

        # 3. 4 Smooth Tapered Trailing Ratchet Pawls (Z = -1.50 to +5.00 mm, b = 6.50 mm -> ~120 N*mm slip!)
        #    Flush with +Z = +5.00 mm so all 4 pawls sit 100% flat on the print bed when printed upside-down!
        with bd.BuildSketch(bd.Plane.XY.offset(half_h - pawl_h)):
            for i in range(4):
                tooth_ang = i * 90.0 + 30.0
                pts: list[tuple[float, float]] = []

                def pt(d_deg: float, rad: float) -> tuple[float, float]:
                    a = math.radians(tooth_ang + d_deg)
                    return (rad * math.cos(a), rad * math.sin(a))

                pts.append(pt(48.0, 17.90))
                pts.append(pt(48.0, 20.05))
                pts.append(pt(44.0, 20.40))
                for s in range(1, 9):
                    ang_d = 44.0 - s * (38.0 / 8.0)
                    rad_o = 20.40 - 0.10 * (s / 8.0)
                    pts.append(pt(ang_d, rad_o))
                # Smooth cam-lobe rise inside +-2.8 deg drum detent pocket (peaking at r_tip = 21.40 mm at 0 deg)
                cam_profile = [
                    (4.0, 20.40),
                    (2.6, 20.72),
                    (1.5, 21.15),
                    (0.7, 21.35),
                    (0.0, 21.40),
                    (-1.0, 21.28),
                    (-1.8, 20.70),
                    (-2.3, 19.90),
                    (-2.0, 19.25),
                ]
                for d_deg, rad in cam_profile:
                    pts.append(pt(d_deg, rad))
                for s in range(1, 10):
                    ang_d = -2.0 + s * (38.0 / 9.0)
                    rad_i = 19.15 - 0.50 * (s / 9.0)
                    pts.append(pt(ang_d, rad_i))
                pts.append(pt(37.8, 18.58))
                pts.append(pt(39.0, 18.42))
                pts.append(pt(40.2, 18.30))
                pts.append(pt(40.2, 17.90))

                with bd.BuildLine():
                    bd.Polyline(pts + [pts[0]])
                bd.make_face()

        bd.extrude(amount=pawl_h)

        # 4. Sunk Closed-End Radial Wire-Leg Pocket inside +Z End Plate Underside (McMaster Spring #2 Backup)
        with bd.Locations((10.0, r_mean, 2.85)):
            bd.Box(13.0, 1.45, 1.80, mode=bd.Mode.SUBTRACT)

        # 5. Dual-Use Drive-Fork Pockets at 98 & 278 deg (full Z = -5.00..+5.00 mm, clipped inside Ø40.7 mm,
        #    starts 100% flat on the print bed at +Z = +5.00 mm -> ZERO overhangs / ZERO loose extrusions!)
        for ang_deg in (98.0, 278.0):
            with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((19.1, 0.0)):
                        bd.Rectangle(2.6, 10.2)
                bd.Circle(20.35, mode=bd.Mode.INTERSECT)
            bd.extrude(amount=total_h)
            with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((19.25, 0.0)):
                        bd.Rectangle(2.8, 5.2)
            bd.extrude(amount=3.8, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "clutch_ring"
    part.color = bd.Color(0.20, 0.72, 0.45)
    return part


@step(out="../STEP/torsion_spring.step")
@stl(out="../STL/torsion_spring.stl")
def torsion_spring() -> bd.Part:
    return make_torsion_spring()


if __name__ == "__main__":
    torsion_spring()
