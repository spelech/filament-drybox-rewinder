"""Stationary Collar Anchor Hub for McMaster 9506T4 M3 Clamp Collar & Spring #1 Leg #1 (v6.2)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spring_anchor_hub() -> bd.Part:
    # Flush, heavy-duty cylindrical anchor hub (39.6 mm OD x 11.2 mm tall, Z = -4.5 to +6.7 mm)
    # with ZERO protruding side lugs or raised forks:
    # - 0.70 mm radial running clearance inside rewinder_drum's 41.0 mm clutch chamber bore.
    # - Full-depth 18.3 mm (r = 9.15 mm) collar bore + tangential M3 pocket (Z = -4.5..+3.1 mm)
    #   captures McMaster 9506T4 and its M3 clamping screw with >= 4.9 mm solid radial wall around the corners.
    # - Radial Spring #1 Leg #1 pocket (1.45 mm wide, X = 7.2..16.5 mm, Z = +3.5..+6.7 mm) is sunk
    #   directly into the massive 39.6 mm OD solid annular body, leaving a 3.3 mm solid outer rim.
    h_total = 11.2                            # Z = -4.5 to +6.7 mm
    r_outer = 19.8                            # 39.6 mm OD (0.70 mm radial clearance inside 41.0 mm bore)
    r_bore = p.COLLAR_9506T4_OD / 2.0 + 0.15  # 9.15 mm (18.3 mm bore)
    r_wire_y = -(p.TORSION_SPRING_OD - p.TORSION_WIRE_DIA) / 2.0  # -5.944 mm

    with bd.BuildPart() as bp:
        # 1. Single full-diameter 39.6 mm OD x 11.2 mm tall solid hub cylinder (Z = -4.5 to +6.7 mm)
        with bd.Locations((0.0, 0.0, 1.1)):
            bd.Cylinder(radius=r_outer, height=h_total)
        bd.chamfer(bp.edges().filter_by(bd.GeomType.CIRCLE), length=0.5)

        # 2. Subtract full-through 18.3 mm collar bore + tangential M3 screw pocket (open at -Z = -4.5..+3.1 mm)
        bd.Cylinder(radius=r_bore, height=h_total + 4.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, -p.COLLAR_SCREW_OFFSET, -0.95)):
            bd.Box(22.6, 6.4, 8.1, mode=bd.Mode.SUBTRACT)

        # 3. Subtract sunk closed-end radial spring-leg slot at +Z face (X = 6.0..16.5 mm, Z = +3.5..+6.7 mm)
        #    Leaves >= 3.3 mm solid outer rim (X = 16.5..19.8 mm) completely flush inside the 39.6 mm cylinder!
        with bd.Locations((11.25, r_wire_y, 5.25)):
            bd.Box(10.5, 1.45, 3.5, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "spring_anchor_hub"
    part.color = bd.Color(0.18, 0.55, 0.78)
    return part


@step(out="../STEP/spring_anchor_hub.step")
@stl(out="../STL/spring_anchor_hub.stl")
def spring_anchor_hub() -> bd.Part:
    return make_spring_anchor_hub()


if __name__ == "__main__":
    spring_anchor_hub()
