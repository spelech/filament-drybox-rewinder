"""Stiff 4-Arm Torsion Spring & Cantilevered Flexure-Pawl Slipping Clutch (v3: Keys to McMaster 6057N16 Collar)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_torsion_spring() -> bd.Part:
    # Fits inside the 41.0mm ID clutch chamber of the 46mm OD threaded drum.
    # Directly keys onto the central McMaster-Carr 6057N16 Set-Screw Shaft Collar (16mm OD x 8mm wide + M4 set screw dog).
    # - 4 heavy-duty 2.1mm thick involute spiral torsion arms (4.5x stiffer than v2)
    # - 4 cantilevered arcuate flexure-pawl clutch shoes with relief slots and directional ratchet teeth
    outer_r = p.DRUM_INNER_DIA / 2.0 - 0.35  # 20.15 mm nominal outer ring radius
    inner_r = 11.4                           # 22.8 mm OD beefy inner hub around the 16mm steel collar pocket
    stage_h = p.SPRING_STAGE_HEIGHT          # 19.0 mm
    half_h = stage_h / 2.0                   # 9.5 mm

    with bd.BuildPart() as bp:
        # 1. Main 2D compliant profile extruded to 19.0mm height
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            # First: Outer clutch carrier ring (r = 16.8 to 20.15 mm)
            bd.Circle(outer_r)
            bd.Circle(16.8, mode=bd.Mode.SUBTRACT)

            # Second: Beefy solid inner hub cylinder (r = 11.4 mm, added AFTER subtracting r=16.8!)
            bd.Circle(inner_r)

            # Third: 4 Heavy-duty 2.1mm thick spiral torsion blades connecting inner hub (r=10.8) to outer ring (r=17.4)
            for i in range(p.SPRING_BLADE_COUNT):
                base_ang = i * 90.0
                pts_outer = []
                pts_inner = []
                steps = 28
                for s in range(steps + 1):
                    t = s / steps
                    r_mid = 10.8 + t * (17.4 - 10.8)
                    theta = math.radians(base_ang + t * 105.0)
                    thick = p.SPRING_BLADE_THICK  # 2.1 mm
                    nx = -math.sin(theta)
                    ny = math.cos(theta)
                    mx = r_mid * math.cos(theta)
                    my = r_mid * math.sin(theta)
                    pts_outer.append((mx + 0.5 * thick * nx, my + 0.5 * thick * ny))
                    pts_inner.append((mx - 0.5 * thick * nx, my - 0.5 * thick * ny))
                with bd.BuildLine():
                    bd.Spline(pts_outer)
                    bd.Line(pts_outer[-1], pts_inner[-1])
                    bd.Spline(list(reversed(pts_inner)))
                    bd.Line(pts_inner[0], pts_outer[0])
                bd.make_face()

            # Fourth: 4 Directional Ratchet Clutch Teeth + Cantilevered Flexure Relief Slots on the outer ring
            for i in range(4):
                tooth_ang = i * 90.0 + 48.0
                rad_t = math.radians(tooth_ang)
                tx = (outer_r - 0.2) * math.cos(rad_t)
                ty = (outer_r - 0.2) * math.sin(rad_t)
                with bd.Locations((tx, ty)):
                    bd.Circle(1.35)

                # Arcuate flexure relief slot behind each pawl (from tooth_ang - 24 deg to tooth_ang + 4 deg at r = 18.2mm)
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

                # Radial release slit at the free tip of the cantilevered pawl (at tooth_ang + 7 deg, r = 17.6 to 21.0mm)
                with bd.Locations(bd.Rot(0.0, 0.0, tooth_ang + 7.5) * bd.Pos(19.3, 0.0)):
                    bd.Rectangle(3.6, 1.5, mode=bd.Mode.SUBTRACT)

        bd.extrude(amount=stage_h)

        # 2. Central 14.4mm (r = 7.2mm) chamber to house the McMaster 9271K635 / 9271K912 360-Deg Helical Torsion Spring
        #    coiled around the 8.0mm McMaster 97355A439 steel dowel pin (leaves a beefy 4.2mm hub wall out to r = 11.4mm)
        bd.Cylinder(radius=7.2, height=stage_h + 2.0, mode=bd.Mode.SUBTRACT)

        # 2b. Tangential wire-leg anchor slots (1.8mm wide) for the McMaster torsion spring legs
        with bd.Locations((5.6, 5.0, 0.0)):
            bd.Box(2.0, 6.0, stage_h + 2.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((-7.5, 5.6, 0.0)):
            bd.Box(8.0, 2.0, stage_h + 2.0, mode=bd.Mode.SUBTRACT)

        # 3. Symmetrical Counterbores + Set-Screw Dog Keyways on BOTH ends (-Z and +Z, 4.3mm deep)
        #    so Stage 1 and Stage 2 both slip over the central McMaster 6057N16 Shaft Collar (16mm OD x 8mm wide)
        #    and lock onto its M4 set-screw dog in the EXACT same rotational orientation!
        collar_pocket_r = p.COLLAR_6057N16_OD / 2.0 + 0.20  # 8.20 mm (clears 8.00mm collar by 0.20mm/side)
        pocket_depth = 4.3                                  # Captures 3.7mm of the 8.0mm collar on each stage
        for z_sign in (-1, 1):
            z_center = z_sign * (half_h - pocket_depth / 2.0 + 0.1)
            with bd.Locations((0.0, 0.0, z_center)):
                bd.Cylinder(radius=collar_pocket_r, height=pocket_depth + 0.2, mode=bd.Mode.SUBTRACT)
            # Radial keyway slot along +X (x = 5.0 to 10.4mm, y = -2.25 to +2.25mm) for the M4 set screw dog
            with bd.Locations((7.6, 0.0, z_center)):
                bd.Box(5.6, 4.5, pocket_depth + 0.2, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "torsion_spring"
    part.color = bd.Color(0.20, 0.72, 0.45)
    return part


@step(out="../STEP/torsion_spring.step")
@stl(out="../STL/torsion_spring.stl")
def torsion_spring() -> bd.Part:
    return make_torsion_spring()


if __name__ == "__main__":
    torsion_spring()
