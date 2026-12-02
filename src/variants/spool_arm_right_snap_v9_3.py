"""Draft-Compensated One-Piece Snap-Detent Right (+Y) Sidewall Hex-Nut Puck (v9.3: Zero Moving Parts).

Conformed to the exact 1.80-deg vertical x 0.71-deg lengthwise wall draft of the caliper-measured 4L bin
at X = +2.0 mm (X in [-23..+27] mm, clear of the X < -24 mm grip grooves).
Features a wide 19mm self-centering V-funnel with full 3.1mm jaw walls leading tangentially through a
13.36mm snap throat into a crisp zero-stress 5/16"-18 anti-rotation hex socket.
"""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_right() -> bd.Part:
    xc = p.AXLE_X                        # +2.0 mm
    zc = p.AXLE_HEIGHT_Z                 # 122.0 mm
    hex_af = p.HEX_NUT_POCKET_AF         # 13.05 mm across horizontal top/bottom flats
    hex_r = hex_af / math.sqrt(3.0)      # 7.534 mm across X corners (0.20mm/side clear of 7.332mm steel nut)
    half_throat = 6.68                   # 13.36 mm snap throat (0.65mm/side interference on +-7.332mm hex corners!)
    # Exact Z where |dx| = half_throat meets the lower 30-deg hex flat:
    z_meet = (zc - hex_af / 2.0) + (half_throat - 0.5 * hex_r) * math.sqrt(3.0)  # 120.52 mm!

    # Outward normal on +Y wall: (-d|Y|/dX, +1.0, -d|Y|/dZ) = (-0.01243, +1.0, +0.03138)
    nx, ny, nz = -p.WALL_DRAFT_DX, 1.0, -p.WALL_DRAFT_DZ
    n_len = math.sqrt(nx * nx + ny * ny + nz * nz)
    cut_plane = bd.Plane(
        origin=(xc, p.WALL_CENTER_Y, zc),
        x_dir=(1.0, p.WALL_DRAFT_DX, 0.0),
        z_dir=(nx / n_len, ny / n_len, nz / n_len),
    )
    with bd.BuildPart() as trim_bp:
        with bd.BuildSketch(cut_plane):
            bd.Rectangle(90.0, 90.0)
        bd.extrude(amount=25.0)
    wall_trim = trim_bp.part

    # Blind 5-flat Hex Socket + smooth tangential V-funnel cutter (cuts Y = +32.00..+40.40 mm)
    with bd.BuildPart() as sock_bp:
        with bd.BuildSketch(bd.Plane.XZ.offset(-40.40)):
            with bd.Locations((xc, zc)):
                bd.RegularPolygon(radius=hex_r, side_count=6, major_radius=True)
            funnel_pts = [
                (xc - 9.50, 99.0),
                (xc + 9.50, 99.0),
                (xc + half_throat, 118.20),
                (xc + half_throat, z_meet + 0.15),
                (xc - half_throat, z_meet + 0.15),
                (xc - half_throat, 118.20),
            ]
            bd.Polygon(*funnel_pts, align=None)
        bd.extrude(amount=8.50)
    socket_cutter = sock_bp.part

    # Through-Y compliant jaw relief slots at |dx| in [12.60, 14.60] mm (keeps >=3.10mm solid jaw wall everywhere!)
    with bd.BuildPart() as flex_bp:
        for sgn in (-1.0, 1.0):
            x_mid = xc + sgn * 13.60
            with bd.Locations((x_mid, 39.0, 115.50)):
                bd.Box(2.00, 16.0, 33.00)
            with bd.Locations((x_mid, 39.0, 132.00)):
                bd.Cylinder(radius=1.00, height=16.0, rotation=(90.0, 0.0, 0.0))
    flex_cutter = flex_bp.part

    with bd.BuildPart() as bp:
        # 1. Compact solid puck body (50.0 x 44.0 mm, X = [-23..+27] mm, Z = [100..144] mm, Y = +35.60..+44.50 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(-44.50)):
            with bd.Locations((xc, 122.0)):
                bd.RectangleRounded(50.0, 44.0, 7.0)
        bd.extrude(amount=8.90)

        # 2. Raised central hex-saddle boss (25.20 mm wide -> matches jaw outer wall cleanly, Z = 100.0..134.5 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(-44.50)):
            with bd.Locations((xc, 117.25)):
                bd.RectangleRounded(25.20, 34.5, 2.0)
        bd.extrude(amount=12.00)

        # 3. Trim outer back surface cleanly to exact caliper-measured container draft plane
        bp.part = bp.part - wall_trim

        # 4. Subtract snap-detent 5/16"-18 hex socket + V-funnel and flanking compliant jaw relief slots
        bp.part = bp.part - socket_cutter
        bp.part = bp.part - flex_cutter

        # 5. 3x X-Symmetric Sidewall Mounting M3 Heat-Set Bores at (xc +- 19.0, 126.0) & (xc, 137.5)
        for dx, zh in [(-19.0, 126.0), (19.0, 126.0), (0.0, 137.5)]:
            xh = xc + dx
            with bd.Locations((xh, 40.0, zh)):
                bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=12.0, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
            with bd.Locations((xh, 35.60 + 2.05, zh)):
                bd.Cylinder(radius=p.M3_INSERT_BORE_DIA / 2.0, height=4.20, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "trunnion_puck_right"
    part.color = bd.Color(0.38, 0.46, 0.54)
    return part


@step(out="../STEP/spool_arm_right.step")
@stl(out="../STL/spool_arm_right.stl")
def spool_arm_right() -> bd.Part:
    return make_spool_arm_right()


if __name__ == "__main__":
    spool_arm_right()
