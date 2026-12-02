"""Draft-Compensated One-Piece Snap-Detent Left (-Y) Sidewall Axle Puck (v9.3: Zero Moving Parts).

Conformed to the exact 1.80-deg vertical x 0.71-deg lengthwise wall draft of the caliper-measured 4L bin
at X = +2.0 mm (X in [-23..+27] mm, clear of the X < -24 mm grip grooves).
Features a wide 13.6mm self-centering V-funnel with full 3.1mm jaw walls leading tangentially through a
6.90mm snap throat into a zero-stress Ø8.30mm cylindrical axle socket.
"""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_left() -> bd.Part:
    xc = p.AXLE_X                        # +2.0 mm
    zc = p.AXLE_HEIGHT_Z                 # 122.0 mm
    r_seat = (p.AXLE_PIN_DIA + 0.36) / 2.0  # 4.15 mm (Ø8.30 mm zero-stress seated bore)
    half_throat = 3.45                   # 6.90 mm snap throat (0.52 mm/side interference on 7.94mm rod)
    z_meet = zc - math.sqrt(r_seat * r_seat - half_throat * half_throat)  # 119.69 mm exact circle intersection!

    # Outward normal on -Y wall: (-d|Y|/dX, -1.0, -d|Y|/dZ) = (-0.01243, -1.0, +0.03138)
    nx, ny, nz = -p.WALL_DRAFT_DX, -1.0, -p.WALL_DRAFT_DZ
    n_len = math.sqrt(nx * nx + ny * ny + nz * nz)
    cut_plane = bd.Plane(
        origin=(xc, -p.WALL_CENTER_Y, zc),
        x_dir=(1.0, -p.WALL_DRAFT_DX, 0.0),
        z_dir=(nx / n_len, ny / n_len, nz / n_len),
    )
    with bd.BuildPart() as trim_bp:
        with bd.BuildSketch(cut_plane):
            bd.Rectangle(90.0, 90.0)
        bd.extrude(amount=25.0)
    wall_trim = trim_bp.part

    # Blind V-funnel + Ø8.30mm circular snap-socket cutter (cuts Y = -40.40..-33.50 mm, leaving solid back wall)
    with bd.BuildPart() as sock_bp:
        with bd.BuildSketch(bd.Plane.XZ.offset(40.40)):
            with bd.Locations((xc, zc)):
                bd.Circle(radius=r_seat)
            funnel_pts = [
                (xc - 6.80, 101.0),
                (xc + 6.80, 101.0),
                (xc + half_throat, 118.40),
                (xc + half_throat, z_meet + 0.20),
                (xc - half_throat, z_meet + 0.20),
                (xc - half_throat, 118.40),
            ]
            bd.Polygon(*funnel_pts, align=None)
        bd.extrude(amount=-7.00)
    socket_cutter = sock_bp.part

    # Through-Y compliant jaw relief slots at |dx| in [9.90, 11.90] mm (keeps >=3.10mm solid jaw wall up to funnel rim!)
    with bd.BuildPart() as flex_bp:
        for sgn in (-1.0, 1.0):
            x_mid = xc + sgn * 10.90
            with bd.Locations((x_mid, -39.0, 117.00)):
                bd.Box(2.00, 14.0, 32.00)
            with bd.Locations((x_mid, -39.0, 133.00)):
                bd.Cylinder(radius=1.00, height=14.0, rotation=(90.0, 0.0, 0.0))
    flex_cutter = flex_bp.part

    with bd.BuildPart() as bp:
        # 1. Compact solid puck body (50.0 x 42.0 mm, X = [-23..+27] mm, Z = [102..144] mm, Y = -44.50..-35.60 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(44.50)):
            with bd.Locations((xc, 123.0)):
                bd.RectangleRounded(50.0, 42.0, 7.0)
        bd.extrude(amount=-8.90)

        # 2. Raised central axle-saddle boss (19.80 mm wide -> matches jaw outer wall cleanly, Z = 102.0..135.0 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(44.50)):
            with bd.Locations((xc, 118.5)):
                bd.RectangleRounded(19.80, 33.0, 2.0)
        bd.extrude(amount=-10.30)

        # 3. Trim outer back surface cleanly to exact caliper-measured container draft plane
        bp.part = bp.part - wall_trim

        # 4. Subtract snap-detent axle socket + V-funnel and flanking compliant jaw relief slots
        bp.part = bp.part - socket_cutter
        bp.part = bp.part - flex_cutter

        # 5. 3x X-Symmetric Sidewall Mounting M3 Heat-Set Bores at (xc +- 19.0, 126.0) & (xc, 137.5)
        for dx, zh in [(-19.0, 126.0), (19.0, 126.0), (0.0, 137.5)]:
            xh = xc + dx
            with bd.Locations((xh, -40.0, zh)):
                bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=12.0, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
            with bd.Locations((xh, -35.60 - 2.05, zh)):
                bd.Cylinder(radius=p.M3_INSERT_BORE_DIA / 2.0, height=4.20, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "trunnion_puck_left"
    part.color = bd.Color(0.38, 0.46, 0.54)
    return part


@step(out="../STEP/spool_arm_left.step")
@stl(out="../STL/spool_arm_left.stl")
def spool_arm_left() -> bd.Part:
    return make_spool_arm_left()


if __name__ == "__main__":
    spool_arm_left()
