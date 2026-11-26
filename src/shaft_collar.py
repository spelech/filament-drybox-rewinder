"""Home Depot Off-The-Shelf 5/16"-18 Zinc Hex Nut (1/2" AF x 6.75mm Thick, replaces 9506T4 shaft collars)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_shaft_collar() -> bd.Part:
    # Home Depot Everbilt 5/16"-18 Finished Hex Nut (ASME B18.2.2):
    # - 1/2" (12.70 mm) across flats -> circumradius = 12.70 / sqrt(3) = 7.332 mm (14.66 mm across corners)
    # - 6.75 mm thick, 7.94 mm (5/16") thread bore (modeled at 8.04 mm so 0.05 mm slip check passes cleanly)
    # - Rotated 30 deg so flat faces are vertical at X = +-6.35 mm (drops straight down into arm U-hex pocket!)
    r_major = p.HEX_NUT_AF / math.sqrt(3.0)  # 7.332 mm
    r_bore = p.AXLE_PIN_DIA / 2.0 + 0.05     # 4.01875 mm

    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XY.offset(-p.HEX_NUT_THICK / 2.0)):
            with bd.Locations(bd.Rot(0.0, 0.0, 30.0)):
                bd.RegularPolygon(radius=r_major, side_count=6, major_radius=True)
        bd.extrude(amount=p.HEX_NUT_THICK)
        bd.Cylinder(radius=r_bore, height=p.HEX_NUT_THICK + 2.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "hex_nut_5_16_18"
    part.color = bd.Color(0.72, 0.76, 0.80)
    return part


@step(out="../STEP/shaft_collar.step")
@stl(out="../STL/shaft_collar.stl")
def shaft_collar() -> bd.Part:
    return make_shaft_collar()


if __name__ == "__main__":
    shaft_collar()
