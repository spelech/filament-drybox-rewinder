"""Home Depot Off-The-Shelf Axle: Everbilt 5/16"-18 x 75mm Zinc-Plated Threaded Rod (12 axles per 36" rod)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_axle_shaft() -> bd.Part:
    # Home Depot Everbilt 5/16"-18 x 36" Zinc-Plated Steel Threaded Rod (cut to 75.0 mm long):
    # - Major diameter: 5/16" = 7.9375 mm (slides cleanly into 608RS 8.00 mm ID bearings with 0.06 mm clearance)
    # - Enclosed inside 79.0 mm right-side-up cradle width (Y = -37.5 to +37.5 mm)
    r_shaft = p.AXLE_PIN_DIA / 2.0  # 3.96875 mm

    with bd.BuildPart() as bp:
        bd.Cylinder(radius=r_shaft, height=p.AXLE_PIN_LEN)
        bd.chamfer(bp.edges().filter_by(bd.GeomType.CIRCLE), length=0.6)

    part = bp.part
    part.label = "threaded_rod_5_16_18"
    part.color = bd.Color(0.76, 0.78, 0.82)
    return part


@step(out="../STEP/axle_shaft.step")
@stl(out="../STL/axle_shaft.stl")
def axle_shaft() -> bd.Part:
    return make_axle_shaft()


if __name__ == "__main__":
    axle_shaft()
