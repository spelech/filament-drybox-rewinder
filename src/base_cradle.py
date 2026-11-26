"""Right-Side-Up Rigid Box-Floor Cradle Base with Integrated Desiccant Bay & M3 Arm Sockets (v8.0)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_base_cradle() -> bd.Part:
    # Right-side-up rigid floor platform for the Wildone 4L cereal container (~198x80-82mm interior floor):
    # - Outer footprint: 168.0 x 79.0 mm (R=14mm corner fillets) sits dead-flat on the container bottom!
    # - Solid 5.0mm floor slab with open perforated desiccant tray bay (112 x 50 mm) right under the spool,
    #   leaving a rigid 10.0mm tall perimeter rim and wide 80mm-long arm-mounting lap-joint pockets!
    # - 4x Coaxial Vertical M3 Screw Holes at (X = +-28.0 mm, Y = +-36.0 mm):
    #   - Bottom socket-head counterbore: d = 6.4 mm, Z = 0.0 to 2.8 mm
    #   - Shank clearance through-hole:   d = 3.4 mm, Z = 2.8 to 5.0 mm
    with bd.BuildPart() as bp:
        # 1. Outer solid perimeter rim (168.0 x 79.0 x 10.0 mm, R=14mm corners) with central floor slab (5.0mm)
        with bd.BuildSketch(bd.Plane.XY):
            bd.RectangleRounded(p.BASE_FLOOR_LEN, p.BASE_FLOOR_WID, p.BASE_FLOOR_RAD)
        bd.extrude(amount=p.BASE_FLOOR_THICK)

        # Raised 10.0 mm perimeter frame (5.0 mm wall around exterior)
        with bd.BuildSketch(bd.Plane.XY.offset(p.BASE_FLOOR_THICK)):
            bd.RectangleRounded(p.BASE_FLOOR_LEN, p.BASE_FLOOR_WID, p.BASE_FLOOR_RAD)
            bd.RectangleRounded(
                p.BASE_FLOOR_LEN - 10.0, p.BASE_FLOOR_WID - 10.0, max(2.0, p.BASE_FLOOR_RAD - 5.0),
                mode=bd.Mode.SUBTRACT,
            )
        bd.extrude(amount=p.BASE_RIM_HEIGHT - p.BASE_FLOOR_THICK)

        # 2. Wide 7.0mm-thick mounting pads along +-Y sides (X = -44..+44 mm, Y = +-32.5..+-39.5 mm, Z = 0..10.0 mm)
        for y_sign in (-1, 1):
            with bd.Locations((0.0, y_sign * 36.0, p.BASE_RIM_HEIGHT / 2.0)):
                bd.Box(88.0, 7.0, p.BASE_RIM_HEIGHT)

        # 3. Cut open desiccant tray window pockets in floor slab (X = +-45..+-72mm & X = -20..+20mm, Y = -26..+26mm)
        #    Keeping two stiff transverse floor ribs at X = +-30mm directly linking the left & right arm mounts!
        with bd.Locations((0.0, 0.0, 2.5)):
            bd.Box(44.0, 52.0, 8.0, mode=bd.Mode.SUBTRACT)
        for x_bay in (-56.0, 56.0):
            with bd.Locations((x_bay, 0.0, 2.5)):
                bd.Box(34.0, 48.0, 8.0, mode=bd.Mode.SUBTRACT)

        # 4. Stepped Lap-Joint Pockets for Left & Right Side Frames (X = -40.2..+40.2 mm -> 80.4mm wide, Z = 5.0..10.0 mm)
        for y_sign in (-1, 1):
            with bd.Locations((0.0, y_sign * 36.0, 7.5)):
                bd.Box(80.4, 7.6, 5.2, mode=bd.Mode.SUBTRACT)

        # 5. 4x Vertical M3 Clearance Holes (d = 3.4 mm) + Bottom Counterbores (d = 6.4 mm, Z = 0..2.8 mm)
        #    at (X = +-28.0 mm, Y = +-36.0 mm) — wide 56mm stance eliminates arm twist!
        for x_hole in (-28.0, 28.0):
            for y_sign in (-1, 1):
                yh = y_sign * 36.0
                with bd.Locations((x_hole, yh, 2.5)):
                    bd.Cylinder(radius=1.7, height=6.0, mode=bd.Mode.SUBTRACT)
                with bd.Locations((x_hole, yh, 1.4)):
                    bd.Cylinder(radius=3.2, height=2.9, mode=bd.Mode.SUBTRACT)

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
