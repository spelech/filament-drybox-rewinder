"""Flat-Printable Wildone 4L Cereal Box Base Collar with M3 Lap-Joint Pockets (v5: Separate Bolted Arms)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_base_cradle() -> bd.Part:
    # Prints flat on the bed (211.8 x 84.5 x 12.0 mm, ~20 min print time):
    # - Open 5.0mm-wall perimeter collar leaving both +X and -X bays (|X| > 30.2 mm) 100% open
    #   for the user's reused Thread1 pour-spout cap (60.2mm plug / 72.2mm flange).
    # - Central 12.0mm-wide mounting pads (X = -30.2 to +30.2 mm, Y = +-30.25 to +-42.25 mm)
    #   with a 60.4mm wide x 5.0mm deep stepped lap-joint shelf at Z = 7.0 mm where the
    #   flat-printed Left and Right A-Frame Arms drop in.
    # - 4x M3 vertical clearance holes (d = 3.4 mm, Z = 0..7.0 mm) + bottom counterbores
    #   (d = 6.4 mm, Z = 0..3.0 mm) at X = +-20.0 mm, Y = +-38.25 mm (matching original Lid_Base.SLDPRT).
    with bd.BuildPart() as bp:
        # 1. Outer 5.0mm perimeter frame (211.8 x 84.5 x 12.0 mm)
        with bd.BuildSketch(bd.Plane.XY):
            bd.RectangleRounded(p.COLLAR_OUTER_LEN, p.COLLAR_OUTER_WID, p.COLLAR_OUTER_RAD)
            bd.RectangleRounded(
                p.COLLAR_INNER_LEN, p.COLLAR_INNER_WID, p.COLLAR_INNER_RAD,
                mode=bd.Mode.SUBTRACT,
            )
        bd.extrude(amount=p.BASE_RIM_HEIGHT)

        # 2. Central 12.0mm-wide mounting pads (X = -34.0 to +34.0 mm, Y = +-30.25 to +-42.25 mm, Z = 0..12.0 mm)
        for y_sign in (-1, 1):
            with bd.Locations((0.0, y_sign * 36.25, 6.0)):
                bd.Box(68.0, 12.0, 12.0)

        # 3. Two lower cross-ties at X = -25.0 and +25.0 mm (Z = 0..7.0 mm) tying left and right mounting pads
        for x_brace in (-25.0, 25.0):
            with bd.Locations((x_brace, 0.0, 3.5)):
                bd.Box(10.0, 62.0, 7.0)

        # 4. Stepped Lap-Joint Pockets (X = -30.2 to +30.2 mm -> 60.4mm wide, Z = 7.0 to 12.0 mm -> 5.0mm deep)
        #    The 60.0mm wide x 12.0mm thick feet of the flat-printed Left & Right Arms drop into these pockets!
        for y_sign in (-1, 1):
            with bd.Locations((0.0, y_sign * 36.25, 9.5)):
                bd.Box(60.4, 13.0, 5.2, mode=bd.Mode.SUBTRACT)

        # 5. 4x M3 Clearance Through-Holes (d = 3.4 mm) + Bottom Socket-Head Counterbores (d = 6.4 mm, depth = 3.0 mm)
        #    at X = +-20.0 mm, Y = +-38.25 mm (exact coordinates from original Full_Design_v2.3mf Obj 2)
        for x_hole in (-20.0, 20.0):
            for y_sign in (-1, 1):
                yh = y_sign * 38.25
                with bd.Locations((x_hole, yh, 3.5)):
                    bd.Cylinder(radius=1.7, height=10.0, mode=bd.Mode.SUBTRACT)
                with bd.Locations((x_hole, yh, 1.5)):
                    bd.Cylinder(radius=3.2, height=3.2, mode=bd.Mode.SUBTRACT)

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
