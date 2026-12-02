"""Draft-Compensated Rigid Left (-Y) Sidewall Trunnion Puck + Captive External M3 Keeper Bolt Bore (v9.4).

Solid, non-flexing U-slot trunnion conformed to the caliper-measured 4L bin draft at X = +2.0 mm.
An external M3x16mm thumb-bolt threads through a captive M3 brass heat-set insert in the 4.0mm outer puck
wall at (xc - 1.80, Z = 116.70 mm), passing directly beneath the seated 5/16"-18 steel axle rod.
"""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_left() -> bd.Part:
    xc = p.AXLE_X                        # +2.0 mm
    zc = p.AXLE_HEIGHT_Z                 # 122.0 mm
    slot_w = p.AXLE_PIN_DIA + 0.42       # 8.36 mm smooth zero-force drop slot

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

    # Smooth flared U-slot cutter (cuts Y = -38.22..-33.00 mm -> clears Y=-38.10mm 3.00" rod end & leaves 4.0mm outer wall!)
    with bd.BuildPart() as slot_bp:
        with bd.BuildSketch(bd.Plane.XZ.offset(38.22)):
            with bd.Locations((xc, zc)):
                bd.Circle(radius=slot_w / 2.0)
            pts = [
                (xc - 7.50, 101.0),
                (xc + 7.50, 101.0),
                (xc + slot_w / 2.0, 110.0),
                (xc + slot_w / 2.0, zc),
                (xc - slot_w / 2.0, zc),
                (xc - slot_w / 2.0, 110.0),
            ]
            bd.Polygon(*pts, align=None)
        bd.extrude(amount=-5.30)  # Extrudes +Y from -38.22 to -32.92 mm
    slot_cutter = slot_bp.part

    with bd.BuildPart() as bp:
        # 1. Rigid solid puck body (48.0 x 42.0 mm, X = [-22..+26] mm, Z = [102..144] mm, Y = -44.50..-35.50 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(44.50)):
            with bd.Locations((xc, 123.0)):
                bd.RectangleRounded(48.0, 42.0, 7.0)
        bd.extrude(amount=-9.00)

        # 2. Rigid central axle-saddle boss (20.0 mm wide, Z = 102.0..133.5 mm, Y = -44.50..-34.00 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(44.50)):
            with bd.Locations((xc, 117.75)):
                bd.RectangleRounded(20.0, 31.5, 3.5)
        bd.extrude(amount=-10.50)

        # 3. Trim outer back surface cleanly to exact caliper-measured container draft plane
        bp.part = bp.part - wall_trim

        # 4. Subtract rigid flared U-slot
        bp.part = bp.part - slot_cutter

        # 5. Chiral 3x Sidewall M3 Bores at (xc +- 17.5, 126.0) & (xc + 6.0, 137.5) -> physically blocks swapping L/R walls!
        for dx, zh in [(-17.5, 126.0), (17.5, 126.0), (6.0, 137.5)]:
            xh = xc + dx
            with bd.Locations((xh, -40.0, zh)):
                bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=12.0, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
            with bd.Locations((xh, -35.50 - 1.85, zh)):
                bd.Cylinder(radius=p.M3_INSERT_BORE_DIA / 2.0, height=3.80, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
            with bd.Locations((xh, -35.50 - 3.75, zh)):
                bd.Cone(
                    bottom_radius=p.M3_INSERT_BORE_DIA / 2.0,
                    top_radius=p.M3_CLEAR_DIA / 2.0,
                    height=0.50,
                    rotation=(90.0, 0.0, 0.0),
                    align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                    mode=bd.Mode.SUBTRACT,
                )

        # Recessed 'L' orientation mark on inboard flange (X = xc - 15.5, Z = 136.5)
        with bd.Locations((xc - 16.5, -35.50, 136.5)):
            bd.Box(1.4, 1.4, 6.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((xc - 15.0, -35.50, 139.0)):
            bd.Box(4.2, 1.4, 1.4, mode=bd.Mode.SUBTRACT)

        # 6. Captive External M3x12mm Keeper Bolt Bore at (xc - 1.80, Z = 116.70 mm):
        #    - Ø4.00mm brass heat-set insert bore in the 4.0mm outer wall (Y = -42.20..-38.22 mm)
        #    - Blind Ø3.40mm double-shear receiver bore stopping at Y = -34.60 mm (zero inboard bolt protrusion!)
        xk, zk = xc - 1.80, 116.70
        with bd.Locations((xk, -39.60, zk)):
            bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=9.60, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
        with bd.Locations((xk, -34.80, zk)):
            bd.Cone(
                bottom_radius=p.M3_CLEAR_DIA / 2.0,
                top_radius=0.20,
                height=1.50,
                rotation=(-90.0, 0.0, 0.0),
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                mode=bd.Mode.SUBTRACT,
            )
        with bd.Locations((xk, -40.50, zk)):
            bd.Cylinder(radius=p.M3_INSERT_BORE_DIA / 2.0, height=4.80, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "trunnion_puck_left"
    part.color = bd.Color(0.36, 0.44, 0.52)
    return part


@step(out="../STEP/spool_arm_left.step")
@stl(out="../STL/spool_arm_left.stl")
def spool_arm_left() -> bd.Part:
    return make_spool_arm_left()


if __name__ == "__main__":
    spool_arm_left()
