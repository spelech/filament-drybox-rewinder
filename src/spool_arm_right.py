"""Upside-Down Flat-Printable Right (+Y) A-Frame Arm with Bayonet J-Hook 5/16"-18 Hex-Nut Saddle (v8.1)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_right() -> bd.Part:
    # Flat-printable Right (+Y) A-frame for Upside-Down Wildone 4L Lid-Base (84.5 mm wide):
    # - Outer flat face at Y = +42.25 mm (prints 100% flat on bed with ZERO supports!).
    # - 8.0 mm thick bottom foot (X = -30..+30 mm, Y = +34.25..+42.25 mm, Z = 7..14 mm) with coaxial M3 nut pockets.
    # - Bayonet J-Hook 5/16"-18 Hex-Nut Saddle (Y = +31.0..+42.25 mm, Z = 108.0..135.0 mm):
    #   Drop hex nut down rear chute (X = -15.5 mm), slide +X into 13.05 mm tall horizontal hex channel to X = 0.0!
    #   Captive horizontal flats lock rotation (zero shaft collars!) and solid 6.5 mm top roof retains spool (0 clips!).
    y_outer = p.ARM_OUTER_Y     # +42.25 mm
    web_thick = p.ARM_WEB_THICK # 4.0 mm (Y = +38.25..+42.25 mm)
    foot_thick = 8.0            # Y = +34.25..+42.25 mm (centered at Y = +38.25 mm!)
    z_bot = 7.0
    z_foot_top = 14.0
    z_top = p.TOWER_TOP_Z       # 135.0 mm

    with bd.BuildPart() as bp:
        # 1. 4.0 mm thick main A-frame web (Y = +38.25..+42.25 mm)
        with bd.BuildSketch(bd.Plane.XZ):
            with bd.BuildLine():
                pts = [
                    (-30.0, z_bot),
                    (30.0, z_bot),
                    (15.0, z_top),
                    (-26.0, z_top),
                    (-30.0, z_bot),
                ]
                bd.Polyline(pts)
            bd.make_face()
            bd.fillet(bd.vertices(), radius=2.0)

            # Dual A-frame truss windows exposing M3 hex-nut pockets at X = +-20.0 mm
            with bd.BuildLine():
                w_r = [(5.5, z_foot_top), (24.5, z_foot_top), (10.5, 102.0), (5.5, 102.0), (5.5, z_foot_top)]
                bd.Polyline(w_r)
            bd.make_face(mode=bd.Mode.SUBTRACT)
            with bd.BuildLine():
                w_l = [(-5.5, z_foot_top), (-24.5, z_foot_top), (-18.5, 102.0), (-5.5, 102.0), (-5.5, z_foot_top)]
                bd.Polyline(w_l)
            bd.make_face(mode=bd.Mode.SUBTRACT)

        bd.extrude(amount=web_thick)
        bp.part = bd.Pos(0.0, y_outer, 0.0) * bp.part

        # 2. 8.0 mm thick x 7.0 mm tall bottom mounting foot (X = -30..+30 mm, Y = +34.25..+42.25 mm, Z = 7..14 mm)
        with bd.Locations((0.0, y_outer - foot_thick / 2.0, (z_bot + z_foot_top) / 2.0)):
            bd.Box(60.0, foot_thick, z_foot_top - z_bot)

        # 3. Coaxial Vertical M3 Screw Holes (d=3.4mm) + Top-Loading M3 Hex-Nut Pockets at (X = +-20.0, Y = +38.25)
        for x_hole in (-20.0, 20.0):
            with bd.Locations((x_hole, 38.25, 9.0)):
                bd.Cylinder(radius=1.7, height=5.0, mode=bd.Mode.SUBTRACT)
            with bd.BuildSketch(bd.Plane.XY.offset(11.0)):
                with bd.Locations((x_hole, 38.25)):
                    bd.RegularPolygon(radius=3.18, side_count=6, major_radius=True)
            bd.extrude(amount=3.5, mode=bd.Mode.SUBTRACT)

        # 4. Top Bayonet J-Hook Hex Boss (Y = +31.0..+42.25 mm -> 11.25 mm thick, Z = 108.0..135.0 mm)
        with bd.Locations((-5.75, 36.625, 121.5)):
            bd.Box(41.5, 11.25, 27.0)

        # 5. Blind Bayonet J-Hook 5/16"-18 Hex-Nut Channel (cuts Y = +30.8..+40.5 mm, leaving 1.75mm solid outer wall)
        hex_af = p.HEX_NUT_POCKET_AF              # 13.05 mm
        hex_r_major = hex_af / math.sqrt(3.0)     # 7.534 mm
        with bd.BuildSketch(bd.Plane.XZ.offset(-40.5)):
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z)):
                bd.RegularPolygon(radius=hex_r_major, side_count=6, major_radius=True)
        bd.extrude(amount=9.8, mode=bd.Mode.SUBTRACT)
        with bd.Locations((-7.75, 35.65, p.AXLE_HEIGHT_Z)):
            bd.Box(15.5, 9.8, hex_af, mode=bd.Mode.SUBTRACT)
        with bd.Locations((-15.5, 35.65, (p.AXLE_HEIGHT_Z + z_top) / 2.0 + 1.0)):
            bd.Box(15.2, 9.8, z_top - p.AXLE_HEIGHT_Z + 4.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((-15.5, 35.65, p.AXLE_HEIGHT_Z)):
            bd.Box(15.2, 9.8, hex_af, mode=bd.Mode.SUBTRACT)

        # 6. 3.4 mm inspection / push-out port through +Y outer wall at (X = 0.0, Z = 122.0 mm)
        with bd.Locations((0.0, 41.2, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(radius=1.7, height=4.0, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "spool_arm_right"
    part.color = bd.Color(0.26, 0.29, 0.34)
    return part


@step(out="../STEP/spool_arm_right.step")
@stl(out="../STL/spool_arm_right.stl")
def spool_arm_right() -> bd.Part:
    return make_spool_arm_right()


if __name__ == "__main__":
    spool_arm_right()
