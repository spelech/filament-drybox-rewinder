"""Calibrated 4-Pawl Slipping Clutch Ring for Series McMaster 9271K635 Torsion Springs (v6.2)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_torsion_spring() -> bd.Part:
    # Flush, fatigue-resistant 4-Pawl Slipping Clutch Ring (12.5 mm total height, Z = -6.25 to +6.25 mm):
    # - Zero cantilevered/protruding rectangular wire boxes! Spring #2 Leg #2 drops cleanly into a radial
    #   slot sunk directly into the solid annular end-plate underside (r = 7.4..16.5 mm, Z = +2.50..+4.70 mm).
    # - 4 smooth, tapered trailing ratchet pawls (b = 8.0 mm at Z = -6.25..+1.75 mm, separated from +Z plate by
    #   a 0.75 mm axial relief gap at Z = +1.75..+2.50 mm):
    #     - Inner wall sweeps cleanly from r_backing_out (17.90) around a rounded 0.425 mm semicircular U-root
    #       (zero sharp 90-deg stress riser!) out to r = 18.75 mm, tapering from 1.75 mm root thickness to 1.35 mm
    #       near the smooth tangential cam-lobe tip (r_tip = 21.00 mm at 30, 120, 210, 300 deg).
    #     - Drawn as a single smooth closed polyline/spline contour per pawl -> zero overlapping seams or facet bugs!
    total_h = 12.5
    half_h = total_h / 2.0               # 6.25 mm
    pawl_h = 8.0                         # Z = -6.25 to +1.75 mm (active cantilever width b = 8.0 mm)
    r_backing_in = 14.8                  # 29.6 mm ID
    r_backing_out = 17.9                 # 3.1 mm solid radial backing ring
    r_plate_out = 20.1                   # 40.2 mm OD (+Z journal plate)
    r_bore = p.AXLE_PIN_DIA / 2.0 + 0.125  # 4.125 mm (8.25 mm ID journal on 8mm shaft)
    r_mean = (p.TORSION_SPRING_OD - p.TORSION_WIRE_DIA) / 2.0  # 5.944 mm

    with bd.BuildPart() as bp:
        # 1. Solid outer cylindrical backing ring (r = 14.8 to 17.9 mm, full Z = -6.25 to +6.25 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(r_backing_out)
            bd.Circle(r_backing_in, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=total_h)

        # 2. +Z Concentric End-Journal Plate (Z = +2.50 to +6.25 mm, 3.75 mm thick, 40.2 mm OD)
        #    - Upper Z = +4.65..+6.25 mm: 8.25 mm ID shaft bore (smooth journal on 8 mm steel dowel)
        #    - Lower Z = +2.50..+4.65 mm: 14.8 mm ID coil clearance + sunk wire slot (zero protruding lugs!)
        with bd.BuildSketch(bd.Plane.XY.offset(4.65)):
            bd.Circle(r_plate_out)
            bd.Circle(r_bore, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=1.60)
        with bd.BuildSketch(bd.Plane.XY.offset(2.50)):
            bd.Circle(r_plate_out)
            bd.Circle(7.4, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=2.15)

        # 3. 4 Smooth Tapered Trailing Ratchet Pawls (Z = -6.25 to +1.75 mm, b = 8.0 mm)
        #    Each pawl is a single clean closed profile with rounded U-root fillet and smooth cam lobe tip.
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            for i in range(4):
                tooth_ang = i * 90.0 + 30.0
                # Tapered outer contour: root pedestal at +46..+40 deg (r = 17.5 -> 20.0), tapering smoothly to
                # r = 20.0 at +8 deg, swelling into smooth tangential cam lobe peaking at r = 21.00 at 0 deg,
                # returning to r = 18.75 at -3 deg.
                pts: list[tuple[float, float]] = []

                def pt(d_deg: float, rad: float) -> tuple[float, float]:
                    a = math.radians(tooth_ang + d_deg)
                    return (rad * math.cos(a), rad * math.sin(a))

                # Root anchor submerged cleanly 0.4 mm into backing ring (r = 17.50)
                pts.append(pt(48.0, 17.50))
                pts.append(pt(48.0, 19.65))
                pts.append(pt(44.0, 20.00))
                # Outer arm arc (+44 deg down to +6 deg, slight taper outer radius 20.00 -> 19.90)
                for s in range(1, 9):
                    ang_d = 44.0 - s * (38.0 / 8.0)
                    rad_o = 20.00 - 0.10 * (s / 8.0)
                    pts.append(pt(ang_d, rad_o))
                # Smooth cam-lobe rise inside +-2.8 deg drum detent pocket (peaking at r_tip = 21.00 mm at 0 deg)
                cam_profile = [
                    (4.0, 20.00),
                    (2.6, 20.32),
                    (1.5, 20.75),
                    (0.7, 20.95),
                    (0.0, 21.00),
                    (-1.0, 20.88),
                    (-1.8, 20.30),
                    (-2.3, 19.50),
                    (-2.0, 18.85),
                ]
                for d_deg, rad in cam_profile:
                    pts.append(pt(d_deg, rad))
                # Inner beam arc back toward root (tapering thickness: inner r = 18.65 at tip -> 18.25 near root)
                for s in range(1, 10):
                    ang_d = -2.0 + s * (38.0 / 9.0)
                    rad_i = 18.75 - 0.50 * (s / 9.0)
                    pts.append(pt(ang_d, rad_i))
                # Rounded semicircular U-root fillet back into backing ring (r = 17.50 at +38 deg)
                pts.append(pt(37.8, 18.18))
                pts.append(pt(39.0, 18.02))
                pts.append(pt(40.2, 17.90))
                pts.append(pt(40.2, 17.50))

                with bd.BuildLine():
                    bd.Polyline(pts + [pts[0]])
                bd.make_face()

        bd.extrude(amount=pawl_h)

        # 4. Sunk Closed-End Radial Wire-Leg Pocket inside the +Z End Plate Underside (McMaster Spring #2 Backup)
        #    X = 3.5..16.5 mm, Y = +5.944 mm, Z = +2.45..+4.75 mm -> completely buried inside r = 7.4..20.1 mm!
        with bd.Locations((10.0, r_mean, 3.60)):
            bd.Box(13.0, 1.45, 2.30, mode=bd.Mode.SUBTRACT)

        # 5. Dual-Use Drive-Fork Pockets at 98 deg & 278 deg (dead-center in clear zones between pawl roots!)
        #    Two vertical drive-fork cheeks per side (clipped cleanly inside Ø40.0 mm, Z = -6.25..+2.55 mm) rise
        #    straight from the +Z end plate (zero overhang when printed upside-down!) to capture petg_spring_stage3!
        for ang_deg in (98.0, 278.0):
            with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((18.7, 0.0)):
                        bd.Rectangle(2.6, 10.2)
                bd.Circle(19.95, mode=bd.Mode.INTERSECT)
            bd.extrude(amount=total_h - 3.70)
            # Cut crisp 5.2 mm wide central drive slot (leaves sturdy cheek walls on both sides of each tab!)
            with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((18.85, 0.0)):
                        bd.Rectangle(2.8, 5.2)
            bd.extrude(amount=4.2, mode=bd.Mode.SUBTRACT)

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
