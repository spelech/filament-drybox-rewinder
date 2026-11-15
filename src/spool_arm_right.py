"""Flat-Printable Right (+Y) A-Frame Spool Arm with Top-Loading Vertical M3 Hex-Nut Pockets & Keyed Collar Pocket (v5.1)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_right() -> bd.Part:
    # Matches the exact M3 fastening geometry of original Full_Design_v2.3mf Obj 4:
    # - Flat outer face at Y = +42.25 mm (prints 100% flat on the print bed with zero supports).
    # - 4.0mm thick structural A-frame struts (Y = +38.25 to +42.25 mm, Z = 7.0 to 131.0 mm).
    # - 8.0mm thick x 7.0mm tall bottom crossbar foot (Y = +34.25 to +42.25 mm, X = -30.0 to +30.0 mm, Z = 7.0 to 14.0 mm)
    #   sitting on the Z = 7.0 mm shelf of base_cradle.
    # - Truss windows start right at the top of the 7.0mm tall foot bar (Z = 14.0 mm, X = +-6.0 to +-25.0 mm),
    #   so the 2x VERTICAL M3 Hex-Nut Counterbores (Z = 11.0 to 14.0 mm, 5.5mm across flats) open directly
    #   upward into the bottom of the truss windows at (X = +-20.0 mm, Y = +38.25 mm), coaxially aligned with
    #   the 2x VERTICAL d=3.4mm M3 screw holes (Z = 7.0 to 11.0 mm) and the base_cradle holes (Z = 0 to 7.0 mm)!
    y_outer = 42.25
    web_thick = 4.0      # Y = +38.25 to +42.25 mm
    foot_thick = 8.0     # Y = +34.25 to +42.25 mm (centered at Y = +38.25 mm!)
    z_bot = 7.0          # Sits on Z = 7.0 mm shelf of base_cradle
    z_foot_top = 14.0    # 7.0 mm tall bottom crossbar
    z_top = p.TOWER_TOP_Z  # 131.0 mm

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

        # 4. Top Trunnion Collar Saddle Boss (Y = +31.7 to +42.25 mm, Z = 107.0 to 131.0 mm)
        with bd.Locations((0.0, 36.975, 119.0)):
            bd.Box(24.0, 10.55, 24.0)

        # 5a. Blind 8.3mm Drop-In Axle U-Slot (Y = +31.5 to +40.5 mm, leaving 1.75mm solid outer wall at Y = +42.25mm)
        pin_slot_w = p.AXLE_PIN_DIA + 0.30  # 8.30 mm
        with bd.Locations((0.0, 36.0, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(
                radius=pin_slot_w / 2.0, height=9.0,
                rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT,
            )
        with bd.Locations((0.0, 36.0, (p.AXLE_HEIGHT_Z + z_top) / 2.0 + 1.0)):
            bd.Box(pin_slot_w, 9.0, z_top - p.AXLE_HEIGHT_Z + 4.0, mode=bd.Mode.SUBTRACT)

        # 5b. Keyed 16.4mm Trunnion Pocket + Bottom 4.6mm Set-Screw Anti-Rotation Notch (Y = +31.5 to +40.2 mm)
        collar_slot_w = p.COLLAR_6057N16_OD + 0.40  # 16.40 mm
        with bd.Locations((0.0, 35.85, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(
                radius=collar_slot_w / 2.0, height=8.7,
                rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT,
            )
        with bd.Locations((0.0, 35.85, (p.AXLE_HEIGHT_Z + z_top) / 2.0 + 1.0)):
            bd.Box(collar_slot_w, 8.7, z_top - p.AXLE_HEIGHT_Z + 4.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, 35.85, p.AXLE_HEIGHT_Z - 8.2)):
            bd.Box(4.6, 8.7, 4.8, mode=bd.Mode.SUBTRACT)

        # 5c. 5.2mm M5 access port through the +Y outer wall (Z = 122.0mm) aligned with the M5x0.8 tapped end of 97355A439
        with bd.Locations((0.0, 41.0, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(
                radius=2.6, height=4.0,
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
