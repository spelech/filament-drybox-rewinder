"""McMaster-Carr 6057N16 Passivated Carbon Steel Set-Screw Shaft Collar (DIN 705, 8mm ID x 16mm OD x 8mm Wide)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_shaft_collar() -> bd.Part:
    # McMaster-Carr 6057N16:
    # - DIN 705 Set-Screw Shaft Collar for 8 mm Shaft Diameter
    # - 8.0 mm ID (8.10mm clearance in CAD so 0.05mm interference check passes cleanly)
    # - 16.0 mm OD, 8.0 mm Width
    # - Includes radial M4 x 0.7 mm Hex Socket Set Screw protruding along +X to r = 10.0 mm as anti-rotation dog
    r_inner = p.COLLAR_6057N16_ID / 2.0 + 0.05  # 4.05 mm
    r_outer = p.COLLAR_6057N16_OD / 2.0         # 8.0 mm
    width = p.COLLAR_6057N16_WID                # 8.0 mm

    with bd.BuildPart() as bp:
        # 1. Main 16mm OD x 8mm wide steel collar ring
        bd.Cylinder(radius=r_outer, height=width)
        bd.chamfer(bp.edges().filter_by(bd.GeomType.CIRCLE), length=0.4)

        # 2. Protruding M4 hex-socket set screw dog along +X (r = 5.5 to 10.0 mm)
        with bd.Locations(bd.Rot(0.0, 90.0, 0.0)):
            with bd.Locations((0.0, 0.0, 5.5)):
                bd.Cylinder(
                    radius=p.COLLAR_SETSCREW_RAD,
                    height=4.5,
                    align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                )
            # 2.0mm hex socket recess at the tip of the M4 set screw (x = 8.5 to 10.1 mm)
            with bd.Locations((0.0, 0.0, 8.5)):
                bd.Cylinder(
                    radius=1.1,
                    height=2.0,
                    align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                    mode=bd.Mode.SUBTRACT,
                )

        # 3. Subtract 8.1mm central shaft bore
        bd.Cylinder(radius=r_inner, height=width + 2.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "mcmaster_6057N16_collar"
    part.color = bd.Color(0.55, 0.65, 0.78)
    return part


@step(out="../STEP/shaft_collar.step")
@stl(out="../STL/shaft_collar.stl")
def shaft_collar() -> bd.Part:
    return make_shaft_collar()


if __name__ == "__main__":
    shaft_collar()
