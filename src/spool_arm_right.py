"""Draft-Compensated Rigid Right (+Y) Sidewall Hex-Slot Puck + Captive External M3 Keeper Bolt Bore (v9.4).

Solid, non-flexing 5/16"-18 Hex-Slot trunnion conformed to the caliper-measured 4L bin draft at X = +2.0 mm.
An external M3x16mm thumb-bolt threads through a captive M3 brass heat-set insert in the 4.0mm outer puck
wall at (xc - 4.20, Z = 115.25 mm), passing directly beneath the lower-left 30-deg flat of the steel hex nut.
"""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_right() -> bd.Part:
    xc = p.AXLE_X                        # +2.0 mm
    zc = p.AXLE_HEIGHT_Z                 # 122.0 mm
    hex_w = p.HEX_NUT_POCKET_AF + 0.05   # 13.10 mm across vertical flats
    hex_r_major = hex_w / math.sqrt(3.0)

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

    # Smooth flared 13.10mm vertical-flat Hex-Nut U-slot cutter (cuts Y = +31.80..+38.22 mm -> leaves 4.0mm outer wall!)
    with bd.BuildPart() as slot_bp:
        with bd.BuildSketch(bd.Plane.XZ.offset(-38.22)):
            with bd.Locations((xc, zc)):
                with bd.Locations(bd.Rot(0.0, 0.0, 30.0)):
                    bd.RegularPolygon(radius=hex_r_major, side_count=6, major_radius=True)
            pts = [
                (xc - 9.25, 99.0),
                (xc + 9.25, 99.0),
                (xc + hex_w / 2.0, 108.5),
                (xc + hex_w / 2.0, zc),
                (xc - hex_w / 2.0, zc),
                (xc - hex_w / 2.0, 108.5),
            ]
            bd.Polygon(*pts, align=None)
        bd.extrude(amount=6.50)  # Extrudes -Y from +38.22 to +31.72 mm
    slot_cutter = slot_bp.part

    with bd.BuildPart() as bp:
        # 1. Rigid solid puck body (48.0 x 44.0 mm, X = [-22..+26] mm, Z = [100..144] mm, Y = +35.50..+44.50 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(-44.50)):
            with bd.Locations((xc, 122.0)):
                bd.RectangleRounded(48.0, 44.0, 7.0)
        bd.extrude(amount=9.00)

        # 2. Rigid central hex-saddle boss (24.0 mm wide, Z = 100.0..133.5 mm, Y = +32.30..+44.50 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(-44.50)):
            with bd.Locations((xc, 116.75)):
                bd.RectangleRounded(24.0, 33.5, 3.5)
        bd.extrude(amount=12.20)

        # 3. Trim outer back surface cleanly to exact caliper-measured container draft plane
        bp.part = bp.part - wall_trim

        # 4. Subtract rigid flared 5/16"-18 Hex U-slot
        bp.part = bp.part - slot_cutter

        # 5. Chiral 3x Sidewall M3 Bores at (xc +- 17.5, 126.0) & (xc - 6.0, 137.5) -> 12mm offset blocks swapping L/R walls!
        for dx, zh in [(-17.5, 126.0), (17.5, 126.0), (-6.0, 137.5)]:
            xh = xc + dx
            with bd.Locations((xh, 40.0, zh)):
                bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=12.0, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
            with bd.Locations((xh, 35.50 + 1.85, zh)):
                bd.Cylinder(radius=p.M3_INSERT_BORE_DIA / 2.0, height=3.80, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
            with bd.Locations((xh, 35.50 + 3.75, zh)):
                bd.Cone(
                    bottom_radius=p.M3_INSERT_BORE_DIA / 2.0,
                    top_radius=p.M3_CLEAR_DIA / 2.0,
                    height=0.50,
                    rotation=(-90.0, 0.0, 0.0),
                    align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                    mode=bd.Mode.SUBTRACT,
                )

        # Recessed 'R' / Hex indicator mark on inboard flange (X = xc + 15.5, Z = 136.5)
        with bd.BuildSketch(bd.Plane.XZ.offset(-36.20)):
            with bd.Locations((xc + 15.5, 137.0)):
                bd.RegularPolygon(radius=3.2, side_count=6, major_radius=True)
        bd.extrude(amount=1.2, mode=bd.Mode.SUBTRACT)

        # 6. Captive External M3x12mm Keeper Bolt Bore at (xc - 4.20, Z = 115.25 mm):
        #    - Ø4.00mm brass heat-set insert bore in the 4.0mm outer wall (Y = +38.22..+42.24 mm)
        #    - Blind Ø3.40mm double-shear receiver bore stopping at Y = +33.00 mm (zero inboard bolt protrusion!)
        xk, zk = xc - 4.20, 115.25
        with bd.Locations((xk, 38.80, zk)):
            bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=10.80, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
        with bd.Locations((xk, 33.40, zk)):
            bd.Cone(
                bottom_radius=p.M3_CLEAR_DIA / 2.0,
                top_radius=0.20,
                height=1.50,
                rotation=(90.0, 0.0, 0.0),
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                mode=bd.Mode.SUBTRACT,
            )
        with bd.Locations((xk, 40.50, zk)):
            bd.Cylinder(radius=p.M3_INSERT_BORE_DIA / 2.0, height=4.80, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "trunnion_puck_right"
    part.color = bd.Color(0.36, 0.44, 0.52)
    return part


@step(out="../STEP/spool_arm_right.step")
@stl(out="../STL/spool_arm_right.stl")
def spool_arm_right() -> bd.Part:
    return make_spool_arm_right()


if __name__ == "__main__":
    spool_arm_right()
