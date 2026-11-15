"""McMaster-Carr 97355A439 Off-The-Shelf Axle: 8mm x 80mm Spring Steel Pull-Out Dowel Pin (DIN 7979D)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_axle_shaft() -> bd.Part:
    # McMaster-Carr 97355A439:
    # - 1050-1095 Spring Steel, Rockwell C52, 10,400 lbf double-shear breaking strength
    # - 8.0 mm Diameter x 80.0 mm Long (DIN 7979D-m6)
    # - M5 x 0.8 mm internal tapped hole (10.0mm deep) at the -Z end for pull-out / anti-rotation lock
    r_shaft = p.AXLE_PIN_DIA / 2.0  # 4.0 mm
    half_len = p.AXLE_PIN_LEN / 2.0  # 40.0 mm

    with bd.BuildPart() as bp:
        # 1. Precision ground 8.0mm x 80.0mm steel cylinder with 0.8mm end chamfers
        bd.Cylinder(radius=r_shaft, height=p.AXLE_PIN_LEN)
        bd.chamfer(bp.edges().filter_by(bd.GeomType.CIRCLE), length=0.6)

        # 2. M5 x 0.8 mm internal tapped hole at the -Z end (10.0 mm deep, 4.2 mm minor bore)
        with bd.Locations((0.0, 0.0, -half_len)):
            bd.Cylinder(
                radius=2.1,
                height=10.5,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                mode=bd.Mode.SUBTRACT,
            )

    part = bp.part
    part.label = "mcmaster_97355A439_dowel_pin"
    part.color = bd.Color(0.76, 0.78, 0.82)
    return part


@step(out="../STEP/axle_shaft.step")
@stl(out="../STL/axle_shaft.stl")
def axle_shaft() -> bd.Part:
    return make_axle_shaft()


if __name__ == "__main__":
    axle_shaft()
