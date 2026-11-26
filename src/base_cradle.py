"""Upside-Down Wildone 4L Lid-Base Collar with 3-Rib Stiffened Bridge & Open Thread1 End Bays (v8.1)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_base_cradle() -> bd.Part:
    # Non-destructive upside-down lid-recess base (211.8 x 84.5 x 12.0 mm, R=18mm corners):
    # - Uses the WIDER lid end of the Wildone 4L container (84.5 mm outer width -> 76.5 mm clear span between arms!).
    # - Keeps BOTH +-X end bays (|X| > 34.0 mm, 66.9 x 74.5 mm clear) completely open for the reused Thread1 pour-spout cap!
    # - Stiffened 3-rib H-frame center bridge (cross-ties at X = -26.5, 0.0, +26.5 mm, Z = 0..7.0 mm) eliminates
    #   lateral flex of the open perimeter ring while keeping 4x coaxial M3 holes at (X = +-20.0, Y = +-38.25 mm).
    with bd.BuildPart() as bp:
        # 1. Outer 5.0 mm perimeter frame (211.8 x 84.5 x 12.0 mm)
        with bd.BuildSketch(bd.Plane.XY):
            bd.RectangleRounded(p.COLLAR_OUTER_LEN, p.COLLAR_OUTER_WID, p.COLLAR_OUTER_RAD)
            bd.RectangleRounded(
                p.COLLAR_INNER_LEN, p.COLLAR_INNER_WID, p.COLLAR_INNER_RAD,
                mode=bd.Mode.SUBTRACT,
            )
        bd.extrude(amount=p.BASE_RIM_HEIGHT)

        # 2. Central 8.0 mm-wide mounting pads (X = -34.0..+34.0 mm, Y = +-34.25..+-42.25 mm, Z = 0..12.0 mm)
        for y_sign in (-1, 1):
            with bd.Locations((0.0, y_sign * 38.25, 6.0)):
                bd.Box(68.0, 8.0, 12.0)

        # 3. Three full-span stiffening cross-ties at X = -26.5, 0.0, +26.5 mm (Z = 0..7.0 mm -> rigid H-frame bridge!)
        for x_brace, w_brace in ((-26.5, 7.0), (0.0, 10.0), (26.5, 7.0)):
            with bd.Locations((x_brace, 0.0, 3.5)):
                bd.Box(w_brace, 70.0, 7.0)

        # 4. Stepped Lap-Joint Pockets for Left & Right Arms (X = -30.2..+30.2 mm -> 60.4 mm wide, Z = 7.0..12.0 mm)
        for y_sign in (-1, 1):
            with bd.Locations((0.0, y_sign * 38.25, 9.5)):
                bd.Box(60.4, 9.0, 5.2, mode=bd.Mode.SUBTRACT)

        # 5. 4x Vertical M3 Clearance Holes (d=3.4mm) + Bottom Counterbores (d=6.4mm, Z=0..3.0mm) at (X=+-20, Y=+-38.25)
        for x_hole in (-20.0, 20.0):
            for y_sign in (-1, 1):
                yh = y_sign * 38.25
                with bd.Locations((x_hole, yh, 3.5)):
                    bd.Cylinder(radius=1.7, height=8.0, mode=bd.Mode.SUBTRACT)
                with bd.Locations((x_hole, yh, 1.5)):
                    bd.Cylinder(radius=3.2, height=3.0, mode=bd.Mode.SUBTRACT)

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
