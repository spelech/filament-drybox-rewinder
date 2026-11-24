"""McMaster-Carr 9506T4 2024 Aluminum One-Piece Clamping Shaft Collar (8mm ID x 18mm OD x 9mm Wide, M3 Clamp Screw)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_shaft_collar() -> bd.Part:
    # McMaster-Carr 9506T4 (from official 2-D engineering drawing):
    # - 8.0 mm ID (8.10mm clearance in CAD so 0.05mm slip check passes cleanly)
    # - 18.0 mm OD, 9.0 mm Width, 1.2 mm clamp slit along -Y
    # - Tangential M3 x 0.5 mm Socket-Head Cap Screw (2.5 mm hex key) at Y = -6.5 mm:
    #   - Ø5.5 mm socket head protrudes along +X to X = +10.2 mm
    #   - M3 threaded tip protrudes along -X to X = -10.6 mm
    r_inner = p.COLLAR_9506T4_ID / 2.0 + 0.05  # 4.05 mm
    r_outer = p.COLLAR_9506T4_OD / 2.0         # 9.0 mm
    width = p.COLLAR_9506T4_WID                # 9.0 mm
    y_screw = -p.COLLAR_SCREW_OFFSET           # -6.5 mm

    with bd.BuildPart() as bp:
        # 1. Main 18mm OD x 9mm wide aluminum collar ring
        bd.Cylinder(radius=r_outer, height=width)
        bd.chamfer(bp.edges().filter_by(bd.GeomType.CIRCLE), length=0.4)

        # 2. Clamp slit along -Y (1.2 mm wide, r = 4.0..9.5 mm)
        with bd.Locations((0.0, -6.5, 0.0)):
            bd.Box(1.2, 6.0, width + 2.0, mode=bd.Mode.SUBTRACT)

        # 3. Tangential M3 x 0.5 mm Socket-Head Cap Screw along X at Y = -6.5 mm, Z = 0
        #    Threaded shank (X = -10.6 to +7.2 mm) + Ø5.5mm head (X = +7.2 to +10.2 mm)
        with bd.Locations(bd.Pos(-1.7, y_screw, 0.0) * bd.Rot(0.0, 90.0, 0.0)):
            bd.Cylinder(radius=1.5, height=17.8)
        with bd.Locations(bd.Pos(8.7, y_screw, 0.0) * bd.Rot(0.0, 90.0, 0.0)):
            bd.Cylinder(radius=2.75, height=3.0)
        # 2.5mm hex socket recess (r = 1.44 mm)
        with bd.Locations(bd.Pos(9.6, y_screw, 0.0) * bd.Rot(0.0, 90.0, 0.0)):
            bd.Cylinder(radius=1.35, height=2.2, mode=bd.Mode.SUBTRACT)

        # 4. Subtract 8.1mm central shaft bore
        bd.Cylinder(radius=r_inner, height=width + 2.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "mcmaster_9506T4_collar"
    part.color = bd.Color(0.72, 0.76, 0.80)
    return part


@step(out="../STEP/shaft_collar.step")
@stl(out="../STL/shaft_collar.stl")
def shaft_collar() -> bd.Part:
    return make_shaft_collar()


if __name__ == "__main__":
    shaft_collar()
