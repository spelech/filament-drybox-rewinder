"""Quick-Lock Conical Spool Centering Nut (50mm to 76mm Spool Bore)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_nut() -> bd.Part:
    # Slides onto rewinder_drum (52mm OD) and self-centers spool bores from 52.5mm up to 76mm.
    # Features 6 ergonomic finger grip wings and 3 internal bayonet lugs matching the drum ridges.
    height = 16.0
    bore_r = p.DRUM_OUTER_DIA / 2.0 + 1.8  # 27.8 mm (clears 27.5mm bayonet ridges in open slots)
    lug_r = p.DRUM_OUTER_DIA / 2.0 + 0.35  # 26.35 mm (0.35mm radial clearance on 26.0mm drum OD)

    with bd.BuildPart() as bp:
        # Conical centering body tapering from 78mm at top (+z) down to 58mm at bottom (-z)
        bd.Cone(
            bottom_radius=29.0,
            top_radius=39.0,
            height=height,
        )
        # Outer knurled/winged flange at top (z = +height/2 - 4 to +height/2)
        with bd.Locations((0.0, 0.0, height / 2.0 - 2.5)):
            bd.Cylinder(radius=p.SPOOL_NUT_OD / 2.0, height=5.0)
            # 6 finger cutouts around the perimeter for easy grip
            for i in range(6):
                ang = math.radians(i * 60.0)
                cx = (p.SPOOL_NUT_OD / 2.0 + 4.0) * math.cos(ang)
                cy = (p.SPOOL_NUT_OD / 2.0 + 4.0) * math.sin(ang)
                with bd.Locations((cx, cy, 0.0)):
                    bd.Cylinder(radius=10.0, height=8.0, mode=bd.Mode.SUBTRACT)

        # Subtract central clearance bore
        bd.Cylinder(radius=bore_r, height=height + 2.0, mode=bd.Mode.SUBTRACT)

        # Add 3 internal bayonet locking lugs recessed inside the top face (+z)
        for i in range(3):
            ang = i * 120.0
            with bd.Locations(bd.Pos(0.0, 0.0, height / 2.0 - 2.0) * bd.Rot(0.0, 0.0, ang)):
                lug = bd.Cylinder(
                    radius=bore_r + 0.5,
                    height=4.0,
                    arc_size=40.0,
                    align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER),
                ) - bd.Cylinder(
                    radius=lug_r,
                    height=6.0,
                )
                bd.add(lug)

    part = bp.part
    part.label = "spool_nut"
    part.color = bd.Color(0.85, 0.55, 0.15)
    return part


@step(out="../STEP/spool_nut.step")
@stl(out="../STL/spool_nut.stl")
def spool_nut() -> bd.Part:
    return make_spool_nut()


if __name__ == "__main__":
    spool_nut()
