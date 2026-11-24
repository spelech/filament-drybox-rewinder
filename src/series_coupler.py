"""Floating Series Coupler Disc Connecting Two McMaster 9271K635 Springs in Series (v6.2)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_series_coupler() -> bd.Part:
    # Flush, heavy-duty cylindrical coupler (39.6 mm OD x 9.8 mm tall, Z = -4.9 to +4.9 mm)
    # with ZERO protruding side lugs or raised fork tabs:
    # - 0.70 mm radial running clearance inside rewinder_drum's 41.0 mm clutch chamber bore.
    # - Rides concentrically on the stationary 8.0 mm steel dowel pin via a 5.4 mm long 8.25 mm ID journal.
    # - Both ends have recessed 14.8 mm ID coil pockets (2.2 mm deep) that clear the 12.9 mm OD spring coils.
    # - Both radial spring-leg slots (1.45 mm wide, X = 7.0..16.5 mm) are sunk directly inside the thick
    #   12.4 mm wide solid annular flange (r = 7.4..19.8 mm), leaving >= 3.3 mm solid outer rim on both faces.
    # - Sequential straight-chord bridge shelf at Z = -3.10..-2.70 mm eliminates floating bridge anchors.
    r_outer = 19.8                         # 39.6 mm OD (0.70 mm radial clearance inside 41.0 mm bore)
    r_bore = p.AXLE_PIN_DIA / 2.0 + 0.125  # 4.125 mm (8.25 mm ID journal)
    r_mean = (p.TORSION_SPRING_OD - p.TORSION_WIRE_DIA) / 2.0  # 5.944 mm
    r_coil_pocket = 7.4                    # 14.8 mm ID pocket clearing 12.9 mm OD spring coils

    with bd.BuildPart() as bp:
        # 1. Main 39.6 mm OD solid disc core + upper wall (Z = -2.30 to +4.90 mm)
        with bd.Locations((0.0, 0.0, 1.30)):
            bd.Cylinder(radius=r_outer, height=7.20)

        # 2. Lower (-Z) annular skirt (r = 7.4..19.8 mm, Z = -4.90 to -2.70 mm = 2.20 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(-4.90)):
            bd.Circle(r_outer)
            bd.Circle(r_coil_pocket, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=2.20)

        # 3. 2-step sequential straight-chord bridge converting Ø14.8 mm recess to Ø8.25 mm bore
        #    (Every span is a straight chord anchored directly on solid material below!)
        with bd.BuildSketch(bd.Plane.XY.offset(-2.70)):
            bd.Circle(r_outer)
            bd.Rectangle(2.0 * r_bore, 16.0, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=0.20)

        with bd.BuildSketch(bd.Plane.XY.offset(-2.50)):
            bd.Circle(r_outer)
            bd.Rectangle(2.0 * r_bore, 2.0 * r_bore, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=0.20)

        # Chamfer outer rims cleanly
        bd.chamfer(
            bp.edges().filter_by(bd.GeomType.CIRCLE).filter_by(lambda e: e.radius > 19.0),
            length=0.5,
        )

        # 4. Subtract central 8.25 mm smooth running bore (from Z = -2.30 mm upward)
        with bd.Locations((0.0, 0.0, 1.40)):
            bd.Cylinder(radius=r_bore, height=7.6, mode=bd.Mode.SUBTRACT)

        # 5. Subtract +Z Spring #2 coil clearance pocket (Ø14.8 mm, Z = +2.60 to +4.90 mm)
        with bd.Locations((0.0, 0.0, 3.85)):
            bd.Cylinder(radius=r_coil_pocket, height=2.5, mode=bd.Mode.SUBTRACT)

        # 6. Sunk -Z closed-end wire pocket (Spring #1 Leg #2 at Y = +5.944 mm, X = 3.4..16.5 mm, Z = -4.90..-3.05)
        #    Stops 0.35 mm below the Z = -2.70 bridge plane so bridge chords sit on a 100% unbroken ring!
        with bd.Locations((9.95, r_mean, -4.125)):
            bd.Box(13.1, 1.45, 2.15, mode=bd.Mode.SUBTRACT)

        # 7. Sunk +Z closed-end wire pocket (Spring #2 Leg #1 at Y = -5.944 mm, X = 3.4..16.5 mm, Z = +2.60..+4.90)
        with bd.Locations((9.95, -r_mean, 3.90)):
            bd.Box(13.1, 1.45, 2.60, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "series_coupler"
    part.color = bd.Color(0.88, 0.42, 0.22)
    return part


@step(out="../STEP/series_coupler.step")
@stl(out="../STL/series_coupler.stl")
def series_coupler() -> bd.Part:
    return make_series_coupler()


if __name__ == "__main__":
    series_coupler()
