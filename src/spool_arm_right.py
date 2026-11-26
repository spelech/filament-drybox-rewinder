"""Flat-Printable Right (+Y) A-Frame Spool Arm with Tool-Less Snap-Clip Detents & Keyed Collar Pocket (v6)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_right() -> bd.Part:
    # - Flat outer face at Y = +42.25 mm (prints 100% flat on the print bed with zero supports).
    # - 4.0mm thick structural A-frame struts (Y = +38.25 to +42.25 mm, Z = 7.0 to 131.0 mm).
    # - 8.0mm thick x 7.0mm tall bottom crossbar foot (Y = +34.25 to +42.25 mm, X = -30.0 to +30.0 mm, Z = 7.0 to 14.0 mm)
    #   sitting on the Z = 7.0 mm shelf of base_cradle with 2x M3 hex-nut counterbores.
    # - Top boss (Y = +31.0 to +42.25 mm, Z = 104.0 to 131.5 mm, 36.0mm wide) has a keyed 9506T4 collar pocket
    #   and symmetric +-X snap-clip detent grooves (Z = 111.0 to 115.5 mm) for the tool-less snap-on axle keeper clip.
    y_outer = 42.25
    web_thick = 4.0      # Y = +38.25 to +42.25 mm
    foot_thick = 8.0     # Y = +34.25 to +42.25 mm (centered at Y = +38.25 mm!)
    z_bot = 7.0          # Sits on Z = 7.0 mm shelf of base_cradle
    z_foot_top = 14.0    # 7.0 mm tall bottom crossbar
    z_top = p.TOWER_TOP_Z  # 131.0 mm

    # 4. Top Trunnion Collar Saddle Boss (Y = +31.0 to +42.25 mm, Z = 104.0 to 131.5 mm, 36.0mm wide)
    #    Built in an independent BuildPart BEFORE the main BuildPart so nested builder context never duplicates it at Y=0.
    with bd.BuildPart() as boss_bp:
        with bd.BuildSketch(bd.Plane.XZ):
            pts = [
                (-18.0, 104.0),
                (18.0, 104.0),
                (18.0, 111.0),
                (17.0, 112.0),
                (17.0, 114.5),
                (18.0, 115.5),
                (18.0, 130.0),
                (16.5, 131.5),
                (-16.5, 131.5),
                (-18.0, 130.0),
                (-18.0, 115.5),
                (-17.0, 114.5),
                (-17.0, 112.0),
                (-18.0, 111.0),
                (-18.0, 104.0),
            ]
            bd.Polygon(pts, align=None)
        bd.extrude(amount=11.25)
    boss_bb = boss_bp.part.bounding_box()
    top_boss = bd.Pos(0.0, 42.25 - boss_bb.max.Y, 0.0) * boss_bp.part

    with bd.BuildPart() as bp:
        # 1. 4.0mm thick main A-frame web (Y = +38.25 to +42.25 mm)
        with bd.BuildSketch(bd.Plane.XZ):
            with bd.BuildLine():
                p1 = (-30.0, z_bot)
                p2 = (30.0, z_bot)
                p3 = (14.0, z_top)
                p4 = (-14.0, z_top)
                bd.Polyline([p1, p2, p3, p4, p1])
            bd.make_face()
            bd.fillet(bd.vertices(), radius=2.0)

            # Dual A-frame truss windows starting right at z_foot_top = 14.0 mm (X = +-6.0 to +-25.0 mm)
            for x_sign in (-1, 1):
                with bd.BuildLine():
                    w1 = (x_sign * 6.0, z_foot_top)
                    w2 = (x_sign * 25.0, z_foot_top)
                    w3 = (x_sign * 9.5, 98.0)
                    w4 = (x_sign * 6.0, 98.0)
                    bd.Polyline([w1, w2, w3, w4, w1])
                bd.make_face(mode=bd.Mode.SUBTRACT)

        bd.extrude(amount=web_thick)
        bp.part = bd.Pos(0.0, y_outer, 0.0) * bp.part

        # 2. 8.0mm thick x 7.0mm tall bottom mounting foot (X = -30.0 to +30.0 mm, Y = +34.25 to +42.25 mm, Z = 7.0 to 14.0 mm)
        with bd.Locations((0.0, y_outer - foot_thick / 2.0, (z_bot + z_foot_top) / 2.0)):
            bd.Box(60.0, foot_thick, z_foot_top - z_bot)

        # 3. Coaxial Vertical M3 Screw Holes (d = 3.4 mm, Z = 7.0 to 11.0 mm)
        #    + Vertical M3 Hex-Nut Pockets (circumradius = 3.18 mm -> 5.51 mm across flats, Z = 11.0 to 14.0 mm)
        #    at (X = +-20.0 mm, Y = +38.25 mm) — 100% coaxial with base_cradle in assembly!
        for x_hole in (-20.0, 20.0):
            with bd.Locations((x_hole, 38.25, 9.0)):
                bd.Cylinder(radius=1.7, height=5.0, mode=bd.Mode.SUBTRACT)
            with bd.BuildSketch(bd.Plane.XY.offset(11.0)):
                with bd.Locations((x_hole, 38.25)):
                    bd.RegularPolygon(radius=3.18, side_count=6, major_radius=True)
            bd.extrude(amount=3.5, mode=bd.Mode.SUBTRACT)

        # 4. Add Top Trunnion Collar Saddle Boss (Y = +31.0 to +42.25 mm)
        bd.add(top_boss)

        # 5a. Blind 8.3mm Drop-In Axle U-Slot (Y = +30.8 to +40.5 mm, leaving 1.75mm solid outer wall at Y = +42.25mm)
        pin_slot_w = p.AXLE_PIN_DIA + 0.30  # 8.30 mm
        with bd.Locations((0.0, 35.65, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(
                radius=pin_slot_w / 2.0, height=9.7,
                rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT,
            )
        with bd.Locations((0.0, 35.65, (p.AXLE_HEIGHT_Z + z_top) / 2.0 + 1.25)):
            bd.Box(pin_slot_w, 9.7, z_top - p.AXLE_HEIGHT_Z + 4.5, mode=bd.Mode.SUBTRACT)

        # 5b. Drop-In 5/16"-18 Hex Nut Anti-Rotation Pocket (Y = +31.0 to +40.5 mm, 13.05 mm across flats!)
        #     Flat vertical side walls at X = +-6.525 mm capture the 12.70 mm AF hex nut (or nyloc locknut)
        #     dropped straight down from +Z, locking the 5/16"-18 threaded rod against rotation with zero collars!
        hex_af = p.HEX_NUT_POCKET_AF              # 13.05 mm
        hex_r_major = hex_af / (3.0 ** 0.5)       # 7.534 mm
        with bd.BuildSketch(bd.Plane.XZ.offset(-40.5)):
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z)):
                with bd.Locations(bd.Rot(0.0, 0.0, 30.0)):
                    bd.RegularPolygon(radius=hex_r_major, side_count=6, major_radius=True)
        bd.extrude(amount=9.6, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, 35.75, (p.AXLE_HEIGHT_Z + z_top) / 2.0 + 1.25)):
            bd.Box(hex_af, 9.6, z_top - p.AXLE_HEIGHT_Z + 4.5, mode=bd.Mode.SUBTRACT)

        # 5c. 3.4mm inspection / push-out port through +Y outer wall (Z = 122.0mm) sized for any M3 screw or 2.5mm Allen key
        with bd.Locations((0.0, 41.0, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(
                radius=1.7, height=4.0,
                rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT,
            )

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
