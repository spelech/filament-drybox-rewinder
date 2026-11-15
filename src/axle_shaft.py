"""Stationary 8mm Central Axle with Keyed Anti-Rotation Trunnion Ends."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_axle_shaft() -> bd.Part:
    # Build along Z then orient, or build directly along Z for clean printing/revolve
    # In assembly, axle axis is along Y; for single part, Z axis is standard.
    half_len = p.AXLE_TOTAL_LEN / 2.0        # 44.0 mm
    tower_inner_y = p.TOWER_CLEAR_SPAN / 2.0  # 32.0 mm
    tower_outer_y = p.TOWER_SPACING_OUTER / 2.0  # 40.0 mm

    with bd.BuildPart() as bp:
        # Main 7.85mm shaft for 608 bearing ID (8.0mm)
        bd.Cylinder(radius=p.AXLE_SHAFT_DIA / 2.0, height=p.AXLE_TOTAL_LEN)

        # Central spring anchor core (14mm OD with drive key spline at z=0)
        bd.Cylinder(radius=7.0, height=18.0)
        bd.Box(18.0, 5.0, 16.0)

        # Inner thrust shoulders for the 608 bearings (at z = -23.5mm and +18.5mm)
        for z_pos in (-23.5, 18.5):
            with bd.Locations((0.0, 0.0, z_pos)):
                bd.Cylinder(radius=5.8, height=1.5)

        # Outer retention collars outside the A-frame towers (z = +/- 42.0mm)
        for z_sign in (-1, 1):
            with bd.Locations((0.0, 0.0, z_sign * 42.0)):
                bd.Cylinder(radius=p.AXLE_FLANGE_DIA / 2.0, height=4.0)

        # Anti-rotation key flats where the shaft sits inside the A-frame trunnion slots
        # Slot span: z in [34.5, 40.0] and [-40.0, -34.5]
        # Cut flats in X so width across X is TRUNNION_KEY_FLATS - 0.2 (7.0 mm)
        flat_half = (p.TRUNNION_KEY_FLATS - 0.2) / 2.0  # 3.5 mm
        for z_sign in (-1, 1):
            for x_sign in (-1, 1):
                with bd.Locations((x_sign * (flat_half + 5.0), 0.0, z_sign * 37.25)):
                    bd.Box(10.0, 16.0, 6.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "axle_shaft"
    part.color = bd.Color(0.85, 0.55, 0.15)
    return part


@step(out="../STEP/axle_shaft.step")
@stl(out="../STL/axle_shaft.stl")
def axle_shaft() -> bd.Part:
    return make_axle_shaft()


if __name__ == "__main__":
    axle_shaft()
