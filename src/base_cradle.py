"""One-piece Wildone 4L Cereal Box Base & Drop-In A-Frame Cradle (v4: Open End Bays for Reused Thread1 Cap)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_base_cradle() -> bd.Part:
    # 1. Open 5.0mm-wall perimeter collar matching original Lid_Base.SLDPRT (211.8 x 84.5 x 12.0 mm)
    #    Leaves both +X and -X bays (X = +-32.0 to +-100.9 mm -> 68.9 x 74.5 mm clear opening)
    #    100% open so the user's existing Thread1 pour-spout cap (60.2mm plug) drops in unobstructed!
    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XY):
            bd.RectangleRounded(p.COLLAR_OUTER_LEN, p.COLLAR_OUTER_WID, p.COLLAR_OUTER_RAD)
            bd.RectangleRounded(
                p.COLLAR_INNER_LEN, p.COLLAR_INNER_WID, p.COLLAR_INNER_RAD,
                mode=bd.Mode.SUBTRACT,
            )
        bd.extrude(amount=p.BASE_RIM_HEIGHT)

        # 2. Reinforced A-frame towers along the long walls (Y = +-36.5 to +-41.5 mm -> 73.0mm clear span)
        #    Base footprint confined to X = -32.0 to +32.0 mm (matching original 60mm Drybox1 arm footprint)
        for y_sign in (-1, 1):
            y_center = y_sign * (p.TOWER_SPACING_OUTER / 2.0 - p.TOWER_THICK / 2.0)  # +-39.0 mm
            with bd.BuildSketch(bd.Plane.XZ.offset(y_center)):
                with bd.BuildLine():
                    hw_b = p.TOWER_BASE_LEN / 2.0  # 32.0 mm
                    hw_t = p.TOWER_TOP_LEN / 2.0   # 14.0 mm
                    p1 = (-hw_b, 0.0)
                    p2 = (hw_b, 0.0)
                    p3 = (hw_t, p.TOWER_TOP_Z)
                    p4 = (-hw_t, p.TOWER_TOP_Z)
                    bd.Polyline([p1, p2, p3, p4, p1])
                bd.make_face()
                bd.fillet(bd.vertices(), radius=3.5)

                # Central A-frame truss lightening window (X = -17 to +17 mm at Z = 16 mm, tapering to Z = 86 mm)
                with bd.BuildLine():
                    t1 = (-17.0, 16.0)
                    t2 = (17.0, 16.0)
                    t3 = (6.0, 86.0)
                    t4 = (-6.0, 86.0)
                    bd.Polyline([t1, t2, t3, t4, t1])
                bd.make_face(mode=bd.Mode.SUBTRACT)

            bd.extrude(amount=p.TOWER_THICK / 2.0, both=True)

        # 3. Top Trunnion Collar Saddle Boss on +Y tower (Y = +31.7 to +41.5 mm, Z = 107.0 to 131.0 mm)
        #    Houses the McMaster 6057N16 Set-Screw Shaft Collar #1 (Y = +32.0 to +40.0 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(36.6)):
            with bd.Locations((0.0, 119.0)):
                bd.RectangleRounded(25.0, 24.0, 3.5)
        bd.extrude(amount=4.9, both=True)

        # 4. Two Cross-Braces at X = -26.0 and +26.0 mm (Z = 0..8 mm) tying the A-frame towers and perimeter frame
        #    Leaves center (X = -20..+20mm) open for 200mm spool belly AND leaves |X| > 32mm 100% open for Thread1 cap!
        for x_brace in (-26.0, 26.0):
            with bd.Locations((x_brace, 0.0, 4.0)):
                bd.Box(12.0, p.TOWER_SPACING_OUTER, 8.0)

        # 5a. Drop-in 8.3mm U-Slot on both towers (Y = -40.3 to +40.3 mm, leaving 1.2mm blind outer walls at Y = +-41.5mm!)
        pin_slot_w = p.AXLE_PIN_DIA + 0.30  # 8.30 mm
        with bd.BuildSketch(bd.Plane.XZ):
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z)):
                bd.Circle(pin_slot_w / 2.0)
            with bd.Locations((0.0, (p.AXLE_HEIGHT_Z + p.TOWER_TOP_Z) / 2.0 + 1.0)):
                bd.Rectangle(pin_slot_w, p.TOWER_TOP_Z - p.AXLE_HEIGHT_Z + 4.0)
        bd.extrude(amount=40.3, both=True, mode=bd.Mode.SUBTRACT)

        # 5b. Keyed 16.4mm Trunnion Pocket + Bottom 4.6mm Set-Screw Anti-Rotation Notch on the +Y Tower
        #     (Y = +31.5 to +40.3 mm) to capture McMaster 6057N16 Shaft Collar #1 and its downward M4 set screw dog!
        collar_slot_w = p.COLLAR_6057N16_OD + 0.40  # 16.40 mm
        with bd.BuildSketch(bd.Plane.XZ.offset(31.5)):
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z)):
                bd.Circle(collar_slot_w / 2.0)
            with bd.Locations((0.0, (p.AXLE_HEIGHT_Z + p.TOWER_TOP_Z) / 2.0 + 1.0)):
                bd.Rectangle(collar_slot_w, p.TOWER_TOP_Z - p.AXLE_HEIGHT_Z + 4.0)
            # Bottom vertical keyway notch (X = -2.3 to +2.3mm, Z = 111.4 to 116.0mm) for the M4 set screw dog
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z - 8.2)):
                bd.Rectangle(4.6, 4.8)
        bd.extrude(amount=8.8, mode=bd.Mode.SUBTRACT)

        # 5c. 5.2mm M5 access port through the +Y outer wall (Z = 122.0mm) aligned with the M5x0.8 tapped end of 97355A439
        with bd.Locations(bd.Pos(0.0, 40.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)):
            bd.Cylinder(radius=2.6, height=6.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "base_cradle"
    part.color = bd.Color(0.22, 0.24, 0.28)
    return part


@step(out="../STEP/base_cradle.step")
@stl(out="../STL/base_cradle.stl")
def base_cradle() -> bd.Part:
    return make_base_cradle()


if __name__ == "__main__":
    base_cradle()
