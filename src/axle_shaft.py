"""Stationary 8mm Central Axle with Keyed Anti-Rotation Trunnion Ends (v2: 73mm Clear Span)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_axle_shaft() -> bd.Part:
    # Drum is 66mm long (centered at local Z = -1.5mm -> z in [-34.5, +31.5]).
    # 608 bearings sit at the two ends of the 66mm drum:
    # Left bearing center: -34.5 + 3.75 = -30.75 (inner face at -27.25)
    # Right bearing center: +31.5 - 3.75 = +27.75 (inner face at +24.25)
    with bd.BuildPart() as bp:
        # Main 7.85mm shaft for 608 bearing ID (8.0mm)
        bd.Cylinder(radius=p.AXLE_SHAFT_DIA / 2.0, height=p.AXLE_TOTAL_LEN)

        # Central spring anchor core (12.8mm OD with 16x4.5mm drive key spline around z=-1.5mm)
        with bd.Locations((0.0, 0.0, -1.5)):
            bd.Cylinder(radius=6.4, height=28.0)
            bd.Box(16.0, 4.5, 26.0)

        # Inner thrust shoulders for the 608 bearings (at z = -26.5mm and +23.5mm)
        for z_pos in (-26.5, 23.5):
            with bd.Locations((0.0, 0.0, z_pos)):
                bd.Cylinder(radius=5.6, height=1.5)

        # Outer retention collars outside the A-frame towers (z = +/- 42.0mm)
        for z_sign in (-1, 1):
            with bd.Locations((0.0, 0.0, z_sign * 42.0)):
                bd.Cylinder(radius=p.AXLE_FLANGE_DIA / 2.0, height=4.0)

        # Anti-rotation key flats where the shaft sits inside the A-frame trunnion slots
        # Tower clear span = 73.0mm -> towers occupy z in [36.5, 40.0] and [-40.0, -36.5]
        flat_half = (p.TRUNNION_KEY_FLATS - 0.2) / 2.0  # 3.5 mm
        for z_sign in (-1, 1):
            for x_sign in (-1, 1):
                with bd.Locations((x_sign * (flat_half + 5.0), 0.0, z_sign * 38.25)):
                    bd.Box(10.0, 16.0, 4.2, mode=bd.Mode.SUBTRACT)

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
