"""Open-Bore 4-Pawl Slipping Clutch Ring & Collar Anchor for McMaster 9271K912 Helical Torsion Spring (v4)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_torsion_spring() -> bd.Part:
    # Purely mechanical 4-Pawl Slipping Clutch Ring + Collar Anchor driven by the off-the-shelf
    # McMaster-Carr 9271K912 / 9271K635 360-Deg Helical Torsion Spring:
    # - NO printed spiral arms: the 33.6mm ID interior (Z = -7.3 to +9.5 mm) is completely open
    #   around the McMaster 9271K912 helical wire spring!
    # - Outer 4-Pawl Cantilevered Slipping Clutch Ring (OD = 40.3 mm, ID = 33.6 mm) engages the
    #   12 internal ratchet teeth of rewinder_drum and has an inward slotted lug at (X=+5.6, Y=+14.5)
    #   that captures the outer tangential wire leg of the McMaster 9271K912 spring.
    # - Compact Collar Anchor Ring at the -Z end (Z = -9.5 to -4.8 mm) slips over the central
    #   McMaster 6057N16 Set-Screw Shaft Collar (16.4 mm bore + M4 dog keyway) and captures the
    #   inner tangential wire leg of the McMaster 9271K912 spring at (X=+5.6, Y=-8.0).
    outer_r = p.DRUM_INNER_DIA / 2.0 - 0.35  # 20.15 mm nominal outer ring radius
    inner_ring_r = 16.8                      # 33.6 mm open interior bore around McMaster spring
    stage_h = p.SPRING_STAGE_HEIGHT          # 19.0 mm (Z = -9.5 to +9.5 mm)
    half_h = stage_h / 2.0                   # 9.5 mm

    with bd.BuildPart() as bp:
        # 1. Open-Bore Outer 4-Pawl Cantilevered Slipping Clutch Ring (Z = -9.5 to +9.5 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(outer_r)
            bd.Circle(inner_ring_r, mode=bd.Mode.SUBTRACT)

            # 4 Directional Ratchet Clutch Teeth + Cantilevered Flexure Relief Slots on the outer ring
            for i in range(4):
                tooth_ang = i * 90.0 + 48.0
                rad_t = math.radians(tooth_ang)
                tx = (outer_r - 0.2) * math.cos(rad_t)
                ty = (outer_r - 0.2) * math.sin(rad_t)
                with bd.Locations((tx, ty)):
                    bd.Circle(1.35)

                # Arcuate flexure relief slot behind each pawl
                slot_pts_out = []
                slot_pts_in = []
                for s in range(13):
                    a = math.radians(tooth_ang - 24.0 + s * (28.0 / 12.0))
                    slot_pts_out.append((18.65 * math.cos(a), 18.65 * math.sin(a)))
                    slot_pts_in.append((17.55 * math.cos(a), 17.55 * math.sin(a)))
                with bd.BuildLine():
                    bd.Spline(slot_pts_out)
                    bd.Line(slot_pts_out[-1], slot_pts_in[-1])
                    bd.Spline(list(reversed(slot_pts_in)))
                    bd.Line(slot_pts_in[0], slot_pts_out[0])
                bd.make_face(mode=bd.Mode.SUBTRACT)

                # Radial release slit at the free tip of the cantilevered pawl
                with bd.Locations(bd.Rot(0.0, 0.0, tooth_ang + 7.5) * bd.Pos(19.3, 0.0)):
                    bd.Rectangle(3.6, 1.5, mode=bd.Mode.SUBTRACT)

        bd.extrude(amount=stage_h)

        # 2. Inward Drive Lug on the Outer 4-Pawl Clutch Ring (at X = +5.6 mm, Y = +13.5 mm, Z = +2.5 to +9.5 mm)
        #    Captures the upper tangential leg (X = +5.6, Y = 0..+15.5, Z = +5.4..+6.0 mm) of the McMaster 9271K912 spring
        with bd.Locations((5.6, 14.2, 6.0)):
            bd.Box(5.2, 6.2, 7.0)
            bd.Box(1.8, 7.0, 4.2, mode=bd.Mode.SUBTRACT)

        # 3. Compact Collar Anchor Hub at the -Z end ONLY (Z = -9.5 to -4.8 mm, height = 4.7 mm)
        #    Keys onto the central McMaster 6057N16 Shaft Collar and anchors the lower leg of the McMaster spring
        with bd.Locations((0.0, 0.0, -half_h + 2.35)):
            bd.Cylinder(radius=11.4, height=4.7)
        # Lower spring-leg anchor block at (X = +5.6 mm, Y = -8.5 mm, Z = -9.5 to -3.5 mm)
        with bd.Locations((5.6, -8.5, -half_h + 3.0)):
            bd.Box(5.0, 6.4, 6.0)
            bd.Box(1.8, 7.0, 4.2, mode=bd.Mode.SUBTRACT)

        # 3b. Three thin bottom-face alignment bridges (Z = -9.5 to -7.7 mm ONLY, 1.8 mm thin)
        #     Keep the Collar Anchor Hub and Outer Clutch Ring concentric while leaving the entire coil chamber open
        for ang in (0.0, 120.0, 240.0):
            with bd.Locations(bd.Pos(0.0, 0.0, -half_h + 0.9) * bd.Rot(0.0, 0.0, ang) * bd.Pos(14.0, 0.0)):
                bd.Box(6.4, 2.6, 1.8)

        # 4. Collar Pocket & M4 Set-Screw Dog Keyway on the -Z Collar Anchor Hub (r = 8.20 mm)
        collar_pocket_r = p.COLLAR_6057N16_OD / 2.0 + 0.20  # 8.20 mm
        with bd.Locations((0.0, 0.0, -half_h + 2.35)):
            bd.Cylinder(radius=collar_pocket_r, height=6.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((8.2, 0.0, -half_h + 2.35)):
            bd.Box(6.0, 4.6, 6.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "clutch_carrier"
    part.color = bd.Color(0.20, 0.72, 0.45)
    return part


@step(out="../STEP/torsion_spring.step")
@stl(out="../STL/torsion_spring.stl")
def torsion_spring() -> bd.Part:
    return make_torsion_spring()


if __name__ == "__main__":
    torsion_spring()
