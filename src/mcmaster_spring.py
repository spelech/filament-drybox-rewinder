"""Off-The-Shelf McMaster-Carr 9271K912 / 9271K635 360-Deg Helical Torsion Spring (True 3D Helical Wire Sweep)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl


def make_mcmaster_spring() -> bd.Part:
    # True 3D helical wire model of McMaster-Carr 9271K912 / 9271K635 360-Deg Helical Torsion Spring:
    # - Wire diameter: 1.14 mm (0.045" ASTM A228 Music Wire, r_wire = 0.57 mm)
    # - Mean coil radius: 5.60 mm -> 10.06 mm ID (clears 8.0mm steel dowel shaft), 12.34 mm OD
    # - 8.0 active coils over 10.8 mm axial length (Z = -5.4 to +5.4 mm)
    # - Tangential Leg #1 at Z = -5.4 mm: anchors into the Collar Anchor Hub (X = +5.6 mm, Y = -11.0 to 0.0 mm)
    # - Tangential Leg #2 at Z = +5.4 mm: drives the Outer 4-Pawl Slipping Clutch Ring lug (X = +5.6 mm, Y = 0.0 to +15.5 mm)
    with bd.BuildPart() as bp:
        with bd.BuildLine() as bl:
            helix = bd.Helix(pitch=1.35, height=10.8, radius=5.6, center=(0.0, 0.0, -5.4))
            p0 = helix @ 0
            t0 = (helix % 0).normalized()
            p1 = helix @ 1
            t1 = (helix % 1).normalized()
            bd.Line(p0 - t0 * 11.0, p0)
            bd.Line(p1, p1 + t1 * 15.5)
        wire = bl.wires()[0]
        with bd.BuildSketch(bd.Plane(origin=wire @ 0, z_dir=wire % 0)):
            bd.Circle(0.57)
        bd.sweep(path=wire, transition=bd.Transition.ROUND)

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
