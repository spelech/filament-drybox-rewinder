"""Calibrated 4-Pawl Slipping Clutch Ring (v9.0: ~120 N*mm Slip inside pvc_cap_fixed_clutch)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_torsion_spring() -> bd.Part:
    # Calibrated 4-Pawl Slipping Clutch Ring (10.0 mm total height, Z = -5.00 to +5.00 mm):
    # - Sits inside pvc_cap_fixed_clutch's Ø41.8 mm 12-detent bore (r_land = 20.90 mm, r_tip = 21.40 mm -> ~120 N*mm slip).
    # - Drive-fork pockets at 98 & 278 deg aligned at r = 18.80 mm to match v9.0 PVC-bore clutch_drive_disc!
    total_h = 10.0
    half_h = total_h / 2.0
    pawl_h = 6.50                        # Z = -1.50 to +5.00 mm (flush with +Z bed face -> ZERO loose extrusions!)
    r_backing_in = 15.2
    r_backing_out = 18.3
    r_plate_out = 18.3
    r_bore = p.AXLE_PIN_DIA / 2.0 + 0.22
    r_mean = (p.TORSION_SPRING_OD - p.TORSION_WIRE_DIA) / 2.0

    with bd.BuildPart() as bp:
        # 1. Solid outer cylindrical backing ring (r = 15.2 to 18.3 mm, full Z = -5.00 to +5.00 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(r_backing_out)
            bd.Circle(r_backing_in, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=total_h)

        # 2. +Z Concentric End-Journal Plate (Z = +2.00 to +5.00 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(3.60)):
            bd.Circle(r_plate_out)
            bd.Circle(r_bore, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=1.40)
        with bd.BuildSketch(bd.Plane.XY.offset(2.00)):
            bd.Circle(r_plate_out)
            bd.Circle(7.4, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=1.60)

        # 3. 4 Smooth Tapered Trailing Ratchet Pawls (Z = -1.50 to +5.00 mm, b = 6.50 mm -> ~120 N*mm slip!)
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

        # 4. Sunk Closed-End Radial Wire-Leg Pocket inside +Z End Plate Underside (McMaster Backup)
        with bd.Locations((10.0, r_mean, 2.85)):
            bd.Box(13.0, 1.45, 1.80, mode=bd.Mode.SUBTRACT)

        # 5. Drive-Fork Pockets at 98 & 278 deg aligned to r = 18.80 mm (clipped inside Ø40.2 mm)
        for ang_deg in (98.0, 278.0):
            with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((18.75, 0.0)):
                        bd.Rectangle(2.7, 10.2)
                bd.Circle(20.10, mode=bd.Mode.INTERSECT)
            bd.extrude(amount=total_h)
            with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((p.PETG_SPRING_TAB_R, 0.0)):
                        bd.Rectangle(2.6, 5.2)
            bd.extrude(amount=3.9, mode=bd.Mode.SUBTRACT)

        # 6. Support-Free 45-Deg Poka-Yoke Anti-Inversion Keys on Solid Backing Wall (0 & 180 deg, r = 18.20->22.30 mm)
        #    Exceeds even the r = 21.70 mm detent scallops across all 360 deg if inverted, while clearing r = 23.4+ mm socket right-way-up!
        for x_sign in (-1.0, 1.0):
            with bd.BuildSketch(bd.Plane.XZ):
                pts_k = [
                    (x_sign * 16.50, -0.45),
                    (x_sign * 18.00, -0.45),
                    (x_sign * 22.30, -4.75),
                    (x_sign * 22.30, -half_h),
                    (x_sign * 16.50, -half_h),
                    (x_sign * 16.50, -0.45),
                ]
                with bd.BuildLine():
                    bd.Polyline(pts_k)
                bd.make_face()
            bd.extrude(amount=1.80, both=True)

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
