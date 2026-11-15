"""608 Ball Bearing (McMaster-Carr 5972K222, 8mm ID x 22mm OD x 7mm Wide)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step
from lib import params as p


def make_bearing_608() -> bd.Part:
    with bd.BuildPart() as bp:
        # Outer race (OD 22, ID 18, W 7)
        bd.Cylinder(radius=p.BEARING_OD / 2.0, height=p.BEARING_WID)
        bd.Cylinder(radius=9.2, height=p.BEARING_WID + 1.0, mode=bd.Mode.SUBTRACT)
        # Inner race (OD 12, ID 8, W 7)
        bd.Cylinder(radius=6.0, height=p.BEARING_WID)
        # Shield / seal recessed web (W 5.5)
        bd.Cylinder(radius=9.5, height=p.BEARING_WID - 1.2)
        # 8.0mm bore (+0.05mm clearance for CAD slip-fit check)
        bd.Cylinder(radius=p.BEARING_ID / 2.0 + 0.05, height=p.BEARING_WID + 2.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "bearing_608"
    part.color = bd.Color(0.75, 0.78, 0.82)
    return part


@step(out="../STEP/bearing_608.step")
def bearing_608() -> bd.Part:
    return make_bearing_608()


if __name__ == "__main__":
    bearing_608()
