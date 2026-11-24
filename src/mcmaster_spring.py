"""Off-The-Shelf McMaster-Carr 9271K635 360-Deg Left-Hand Helical Torsion Spring (Exact Catalog Geometry)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_mcmaster_spring() -> bd.Part:
    # Exact dimensional match to McMaster-Carr 9271K635 (360-Deg Left-Hand Wound Torsion Spring):
    # - Wire diameter: 0.040" = 1.016 mm (r_wire = 0.508 mm)
    # - OD: 0.508" = 12.90 mm -> mean coil radius = 5.944 mm, free ID = 10.87 mm (clears 8.0mm shaft at all angles >= 8.71mm ID)
    # - 10.5 coils, pitch = 1.13 mm -> 11.86 mm coil body (Z = -5.93 to +5.93 mm; 0.470" = 11.94 mm max @ 360 deg)
    # - Left-hand wound:
    #   - Leg #1 (stationary anchor end) at Z = -5.93 mm, Y = -5.944 mm, pointing along +X (trimmed to 15.5 mm)
    #   - Leg #2 (winding end, 10.5 turns later) at Z = +5.93 mm, Y = +5.944 mm, pointing along +X (trimmed to 15.5 mm)
    #   - Both legs start parallel (0 deg) in the free state; rotating Leg #2 CW around +Z (-Z rotation) winds tighter!
    r_wire = p.TORSION_WIRE_DIA / 2.0
    r_mean = (p.TORSION_SPRING_OD - p.TORSION_WIRE_DIA) / 2.0  # 5.944 mm
    n_turns = p.TORSION_COIL_COUNT                             # 10.5
    coil_h = 11.86                                             # mm (free/working envelope within 12.5mm bay)
    pitch = coil_h / n_turns                                   # 1.13 mm
    leg_len = p.TORSION_LEG_TRIM_LEN                           # 15.5 mm

    with bd.BuildPart() as bp:
        # 1. Left-hand 10.5-turn helical coil (starts at X=0, Y=-r_mean, Z=-coil_h/2; ends at X=0, Y=+r_mean, Z=+coil_h/2)
        with bd.BuildLine() as bl:
            helix = bd.Helix(
                pitch=pitch,
                height=coil_h,
                radius=r_mean,
                center=(0.0, 0.0, -coil_h / 2.0),
                direction=(0.0, 0.0, 1.0),
                lefthand=True,
            )
        with bd.BuildSketch(bd.Plane(origin=helix @ 0, z_dir=helix % 0)):
            bd.Circle(r_wire)
        bd.sweep(path=bl.wires()[0])

        # Default Helix starts at (+r_mean, 0, -coil_h/2); rotating -90 deg around Z places start at (0, -r_mean)
        # and after 10.5 turns places end at (0, +r_mean), with both tangential legs pointing along +X!
        bp.part = bd.Rot(0.0, 0.0, -90.0) * bp.part

        # 2. Leg #1 at Z = -coil_h/2, Y = -r_mean, extending along +X from 0 to +leg_len
        with bd.Locations((0.0, -r_mean, -coil_h / 2.0)):
            bd.Sphere(r_wire)
        with bd.Locations(bd.Pos(leg_len / 2.0, -r_mean, -coil_h / 2.0) * bd.Rot(0.0, 90.0, 0.0)):
            bd.Cylinder(radius=r_wire, height=leg_len)

        # 3. Leg #2 at Z = +coil_h/2, Y = +r_mean (10.5 turns), extending along +X from 0 to +leg_len
        with bd.Locations((0.0, r_mean, coil_h / 2.0)):
            bd.Sphere(r_wire)
        with bd.Locations(bd.Pos(leg_len / 2.0, r_mean, coil_h / 2.0) * bd.Rot(0.0, 90.0, 0.0)):
            bd.Cylinder(radius=r_wire, height=leg_len)

    part = bp.part
    part.label = "mcmaster_9271K635_spring"
    part.color = bd.Color(0.75, 0.78, 0.82)
    return part


@step(out="../STEP/mcmaster_spring.step")
@stl(out="../STL/mcmaster_spring.stl")
def mcmaster_spring() -> bd.Part:
    return make_mcmaster_spring()


if __name__ == "__main__":
    mcmaster_spring()
