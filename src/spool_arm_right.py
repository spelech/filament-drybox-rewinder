"""Flat-Printable Right (+Y) A-Frame Spool Arm with Captive M3 Nut Slots & Keyed Collar Pocket (v5)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_right() -> bd.Part:
    # Designed in installed world coordinates (Y = +30.25 to +42.25 mm, Z = 7.0 to 131.0 mm):
    # - Completely flat outer face at Y = +42.25 mm so it prints 100% flat on the print bed with zero supports!
    # - 5.0mm thick structural A-frame web (Y = +37.25 to +42.25 mm) with 3-strut truss cutouts.
    # - 12.0mm thick bottom mounting foot (Y = +30.25 to +42.25 mm, X = -30.0 to +30.0 mm, Z = 7.0 to 18.0 mm)
    #   with 2x vertical M3 bolt holes (X = +-20.0, Y = +38.25) and 2x horizontal captive M3 hex-nut slots
    #   (Z = 11.0 to 14.0 mm) matching the original Mirror Arm.SLDPRT.
    # - Top Trunnion Collar Saddle Boss (Y = +31.7 to +42.25 mm, Z = 107.0 to 131.0 mm) with keyed
    #   16.4mm pocket + M4 set-screw dog notch for McMaster 6057N16 Shaft Collar #1 + M5 access hole.
    y_outer = 42.25
    web_thick = 5.0      # Y = +37.25 to +42.25 mm
    foot_thick = 12.0    # Y = +30.25 to +42.25 mm
    z_bot = 7.0          # Sits on the Z = 7.0 mm stepped shelf of base_cradle
    z_top = p.TOWER_TOP_Z  # 131.0 mm

    with bd.BuildPart() as bp:
        # 1. 5.0mm thick main A-frame web (Y = +37.25 to +42.25 mm)
        with bd.BuildSketch(bd.Plane.XZ):
            with bd.BuildLine():
                p1 = (-30.0, z_bot)
                p2 = (30.0, z_bot)
                p3 = (14.0, z_top)
                p4 = (-14.0, z_top)
                bd.Polyline([p1, p2, p3, p4, p1])
            bd.make_face()
            bd.fillet(bd.vertices(), radius=2.5)

            # Dual A-frame truss windows leaving a central vertical strut
            for x_sign in (-1, 1):
                with bd.BuildLine():
                    w1 = (x_sign * 4.5, 20.0)
                    w2 = (x_sign * 21.0, 20.0)
                    w3 = (x_sign * 8.5, 96.0)
                    w4 = (x_sign * 4.5, 96.0)
                    bd.Polyline([w1, w2, w3, w4, w1])
                bd.make_face(mode=bd.Mode.SUBTRACT)

        bd.extrude(amount=web_thick)
        # Plane.XZ extrudes from Y=0 to Y=-5.0; shift to Y = +37.25..+42.25 mm
        bp.part = bd.Pos(0.0, y_outer, 0.0) * bp.part

        # 2. 12.0mm thick bottom M3 mounting foot (X = -30.0 to +30.0 mm, Y = +30.25 to +42.25 mm, Z = 7.0 to 18.0 mm)
        with bd.Locations((0.0, y_outer - foot_thick / 2.0, z_bot + 5.5)):
            bd.Box(60.0, foot_thick, 11.0)

        # 3. 2x Vertical M3 Bolt Holes (d = 3.4 mm at X = +-20.0, Y = +38.25, Z = 7.0..18.0 mm)
        #    + 2x Horizontal Captive M3 Hex-Nut Slots (5.8mm wide x 3.0mm tall at Z = 12.5mm, Y = +30.0 to +40.8 mm)
        for x_hole in (-20.0, 20.0):
            with bd.Locations((x_hole, 38.25, z_bot + 5.5)):
                bd.Cylinder(radius=1.7, height=13.0, mode=bd.Mode.SUBTRACT)
            with bd.Locations((x_hole, 35.4, z_bot + 5.5)):
                bd.Box(5.8, 10.8, 3.0, mode=bd.Mode.SUBTRACT)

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
        #     Captures McMaster 6057N16 Shaft Collar #1 (Y = +32.0 to +40.0 mm) and its downward M4 set screw dog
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
