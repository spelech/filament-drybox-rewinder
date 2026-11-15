"""Off-The-Shelf McMaster-Carr 9271K912 / 9271K635 360-Deg Helical Torsion Spring (True 3D Helical Wire Sweep)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl


def make_mcmaster_spring() -> bd.Part:
    # True 3D helical wire model of McMaster-Carr 9271K912 / 9271K635 360-Deg Helical Torsion Spring:
    # - Wire diameter: 1.14 mm (0.045" ASTM A228 Music Wire, r_wire = 0.57 mm)
    # - Mean coil radius: 5.60 mm -> 10.06 mm ID (clears 8.0mm steel dowel shaft), 12.34 mm OD
    # - 7.5 active coils over 10.5 mm axial length (Z = -5.25 to +5.25 mm)
    # - Tangential Leg #1 at Z = -5.25 mm: anchors into the Collar Anchor Hub (X = +5.6 mm, Y = -10.5 to 0.0 mm)
    # - Tangential Leg #2 at Z = +5.25 mm: drives the Outer 4-Pawl Slipping Clutch Ring lug (X = +5.6 mm, Y = 0.0 to +15.0 mm)
    r_wire = 0.57
    with bd.BuildPart() as bp:
        with bd.BuildLine() as bl:
            helix = bd.Helix(pitch=1.50, height=10.5, radius=5.6, center=(0.0, 0.0, -5.25))
        with bd.BuildSketch(bd.Plane(origin=helix @ 0, z_dir=helix % 0)):
            bd.Circle(r_wire)
        bd.sweep(path=bl.wires()[0])

        # Tangential Leg #1 at start of helix (X = +5.6, Y = 0.0, Z = -5.25) extending to Y = -10.5 mm
        with bd.Locations((5.6, 0.0, -5.25)):
            bd.Sphere(r_wire)
        with bd.Locations(bd.Pos(5.6, -5.25, -5.25) * bd.Rot(90.0, 0.0, 0.0)):
            bd.Cylinder(radius=r_wire, height=10.5)

        # Tangential Leg #2 at end of helix (X = -5.6, Y = 0.0, Z = +5.25 after 7.5 turns, or X = +5.6 after 7.0 turns)
        # Wait: 10.5 / 1.50 = 7.0 turns -> ends at (X = +5.6, Y = 0.0, Z = +5.25)!
        with bd.Locations((5.6, 0.0, 5.25)):
            bd.Sphere(r_wire)
        with bd.Locations(bd.Pos(5.6, 7.5, 5.25) * bd.Rot(90.0, 0.0, 0.0)):
            bd.Cylinder(radius=r_wire, height=15.0)

    part = bp.part
    part.label = "mcmaster_9271K912_spring"
    part.color = bd.Color(0.75, 0.78, 0.82)
    return part


@step(out="../STEP/mcmaster_spring.step")
@stl(out="../STL/mcmaster_spring.stl")
def mcmaster_spring() -> bd.Part:
    return make_mcmaster_spring()


if __name__ == "__main__":
    mcmaster_spring()
