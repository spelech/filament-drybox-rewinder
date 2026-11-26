"""Stationary Hex-Nut Anchor Hub for Optional McMaster 9271K635 Backup Spring #1 on 5/16"-18 Axle (v7)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spring_anchor_hub() -> bd.Part:
    # Flush, heavy-duty cylindrical anchor hub (39.6 mm OD x 11.2 mm tall, Z = -4.5 to +6.7 mm)
    # for the optional McMaster 9271K635 backup spring pack on the Home Depot 5/16"-18 threaded rod axle:
    # - 13.05 mm AF hex pocket (Z = -4.5..+4.3 mm, 8.8 mm deep) locks onto a standard 5/16"-18 hex nut
    #   (or 5/16"-18 nylon-insert locknut) with >= 12.2 mm solid radial wall around the hex corners!
    # - Radial Spring #1 Leg #1 pocket (1.45 mm wide, X = 6.0..16.5 mm, Z = +3.5..+6.7 mm) is sunk
    #   directly into the 39.6 mm OD solid annular body, leaving a 3.3 mm solid outer rim.
    h_total = 11.2                            # Z = -4.5 to +6.7 mm
    r_outer = 19.8                            # 39.6 mm OD (0.70 mm radial clearance inside 41.0 mm bore)
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.20       # 4.17 mm (8.34 mm through-bore for 5/16"-18 rod)
    r_hex_major = p.HEX_NUT_POCKET_AF / math.sqrt(3.0)  # 7.534 mm
    r_wire_y = -(p.TORSION_SPRING_OD - p.TORSION_WIRE_DIA) / 2.0  # -5.944 mm

    with bd.BuildPart() as bp:
        # 1. Single full-diameter 39.6 mm OD x 11.2 mm tall solid hub cylinder (Z = -4.5 to +6.7 mm)
        with bd.Locations((0.0, 0.0, 1.1)):
            bd.Cylinder(radius=r_outer, height=h_total)
        bd.chamfer(bp.edges().filter_by(bd.GeomType.CIRCLE), length=0.5)

        # 2. Subtract 8.34 mm through-bore for 5/16"-18 rod + 8.8 mm deep 5/16"-18 hex-nut pocket (Z = -4.5..+4.3 mm)
        bd.Cylinder(radius=r_rod, height=h_total + 4.0, mode=bd.Mode.SUBTRACT)
        with bd.BuildSketch(bd.Plane.XY.offset(-4.6)):
            with bd.Locations(bd.Rot(0.0, 0.0, 30.0)):
                bd.RegularPolygon(radius=r_hex_major, side_count=6, major_radius=True)
        bd.extrude(amount=8.9, mode=bd.Mode.SUBTRACT)

        # 3. Subtract sunk closed-end radial spring-leg slot at +Z face (X = 6.0..16.5 mm, Z = +3.5..+6.7 mm)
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
