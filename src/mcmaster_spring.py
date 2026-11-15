"""Off-The-Shelf McMaster-Carr 9271K635 / 9271K912 360-Deg Helical Torsion Spring."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl


def make_mcmaster_spring() -> bd.Part:
    # Models McMaster-Carr 9271K635 / 9271K912 360-Degree Deflection Helical Torsion Spring:
    # - Wire diameter: 1.10 mm (0.040"-0.045" ASTM A228 Music Wire)
    # - Coil ID: 9.0 mm (r_in = 4.5 mm -> clears 8.0 mm dowel shaft with 1.0 mm clearance)
    # - Coil OD: 12.4 mm (r_out = 6.2 mm)
    # - Active coils: 9.5 turns over 11.4 mm axial length (Z = -5.7 to +5.7 mm)
    # - Two tangential drive legs extending to r = 11.2 mm to engage the Inner Anchor Hub and Outer Clutch Ring
    coil_h = 11.4

    with bd.BuildPart() as bp:
        # 1. Close-wound coil body with 8 coil-turn V-grooves on the outer diameter
        bd.Cylinder(radius=6.2, height=coil_h)
        for i in range(8):
            z_g = -4.2 + i * 1.2
            with bd.Locations((0.0, 0.0, z_g)):
                bd.Cylinder(radius=6.5, height=0.45, mode=bd.Mode.SUBTRACT)
                bd.Cylinder(radius=5.75, height=0.50)

        # 2. Tangential leg #1 at Z = -5.1 mm (anchors into Inner Hub +Y tangential slot at X = +5.6 mm)
        with bd.Locations((5.6, 3.5, -5.1)):
            bd.Box(1.2, 6.0, 1.2)

        # 3. Tangential leg #2 at Z = +5.1 mm (drives Outer 4-Pawl Slipping Clutch Ring -X tangential slot at Y = +5.6 mm)
        with bd.Locations((-5.5, 5.6, 5.1)):
            bd.Box(8.0, 1.2, 1.2)

        # 4. Central 9.0mm ID coil bore (r = 4.5 mm -> clears 8.0 mm McMaster 97355A439 steel shaft)
        bd.Cylinder(radius=4.5, height=coil_h + 2.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "mcmaster_9271K912_spring"
    part.color = bd.Color(0.32, 0.35, 0.40)
    return part


@step(out="../STEP/mcmaster_spring.step")
@stl(out="../STL/mcmaster_spring.stl")
def mcmaster_spring() -> bd.Part:
    return make_mcmaster_spring()


if __name__ == "__main__":
    mcmaster_spring()
