"""Upside-Down Flat-Printable Left (-Y) A-Frame Arm with Bayonet J-Hook Anti-Lift Saddle (v8.1)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_left() -> bd.Part:
    # Flat-printable Left (-Y) A-frame for Upside-Down Wildone 4L Lid-Base (84.5 mm wide):
    # - Outer flat face at Y = -42.25 mm (prints 100% flat on bed with ZERO supports!).
    # - 8.0 mm thick bottom foot (X = -30..+30 mm, Y = -42.25..-34.25 mm, Z = 7..14 mm) with coaxial M3 nut pockets.
    # - Bayonet J-Hook Axle Saddle at Z = 122.0 mm (solid top roof above X = 0 prevents lift/fall-out, ZERO clips!).
    y_outer = -p.ARM_OUTER_Y    # -42.25 mm
    web_thick = p.ARM_WEB_THICK # 4.0 mm (Y = -42.25..-38.25 mm)
    foot_thick = 8.0            # Y = -42.25..-34.25 mm (centered at Y = -38.25 mm!)
    z_bot = 7.0                 # Sits on Z = 7.0 mm shelf of base_cradle
    z_foot_top = 14.0
    z_top = p.TOWER_TOP_Z       # 135.0 mm

    with bd.BuildPart() as bp:
        # 1. 4.0 mm thick main A-frame web (Y = -42.25..-38.25 mm)
        with bd.BuildSketch(bd.Plane.XZ):
            with bd.BuildLine():
                pts = [
                    (-30.0, z_bot),
                    (30.0, z_bot),
                    (15.0, z_top),
                    (-22.0, z_top),
                    (-30.0, z_bot),
                ]
                bd.Polyline(pts)
            bd.make_face()
            bd.fillet(bd.vertices(), radius=2.0)

            # Dual A-frame truss windows starting at z_foot_top = 14.0 mm (exposes M3 nut pockets at X = +-20.0 mm!)
            with bd.BuildLine():
                w_r = [(5.5, z_foot_top), (24.5, z_foot_top), (10.5, 102.0), (5.5, 102.0), (5.5, z_foot_top)]
                bd.Polyline(w_r)
            bd.make_face(mode=bd.Mode.SUBTRACT)
            with bd.BuildLine():
                w_l = [(-5.5, z_foot_top), (-24.5, z_foot_top), (-15.5, 102.0), (-5.5, 102.0), (-5.5, z_foot_top)]
                bd.Polyline(w_l)
            bd.make_face(mode=bd.Mode.SUBTRACT)

        bd.extrude(amount=web_thick)
        bp.part = bd.Pos(0.0, y_outer + web_thick, 0.0) * bp.part

        # 2. 8.0 mm thick x 7.0 mm tall bottom mounting foot (X = -30..+30 mm, Y = -42.25..-34.25 mm, Z = 7..14 mm)
        with bd.Locations((0.0, y_outer + foot_thick / 2.0, (z_bot + z_foot_top) / 2.0)):
            bd.Box(60.0, foot_thick, z_foot_top - z_bot)

        # 3. Coaxial Vertical M3 Screw Holes (d=3.4mm) + Top-Loading M3 Hex-Nut Pockets at (X = +-20.0, Y = -38.25)
        for x_hole in (-20.0, 20.0):
            with bd.Locations((x_hole, -38.25, 9.0)):
                bd.Cylinder(radius=1.7, height=5.0, mode=bd.Mode.SUBTRACT)
            with bd.BuildSketch(bd.Plane.XY.offset(11.0)):
                with bd.Locations((x_hole, -38.25)):
                    bd.RegularPolygon(radius=3.18, side_count=6, major_radius=True)
            bd.extrude(amount=3.5, mode=bd.Mode.SUBTRACT)

        # 4. Top Bayonet J-Hook Axle Boss (Y = -42.25..-36.5 mm -> 5.75 mm thick, Z = 110.0..135.0 mm)
        with bd.Locations((-3.75, -39.375, 122.5)):
            bd.Box(37.5, 5.75, 25.0)

        # 5. Blind 8.4mm Bayonet J-Hook Axle Slot (cuts Y = -40.5..-36.0 mm, leaving 1.75mm solid outer wall)
        slot_w = p.AXLE_PIN_DIA + 0.46  # 8.40 mm
        with bd.Locations((0.0, -38.25, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(radius=slot_w / 2.0, height=4.6, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
        with bd.Locations((-15.5, -38.25, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(radius=slot_w / 2.0, height=4.6, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
        with bd.Locations((-7.75, -38.25, p.AXLE_HEIGHT_Z)):
            bd.Box(15.5, 4.6, slot_w, mode=bd.Mode.SUBTRACT)
        with bd.Locations((-15.5, -38.25, (p.AXLE_HEIGHT_Z + z_top) / 2.0 + 1.0)):
            bd.Box(slot_w, 4.6, z_top - p.AXLE_HEIGHT_Z + 4.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "spool_arm_left"
    part.color = bd.Color(0.26, 0.29, 0.34)
    return part


@step(out="../STEP/spool_arm_left.step")
@stl(out="../STL/spool_arm_left.stl")
def spool_arm_left() -> bd.Part:
    return make_spool_arm_left()


if __name__ == "__main__":
    spool_arm_left()
