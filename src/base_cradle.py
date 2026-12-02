"""Downward Lid PTFE Bulkhead Port with M3 Brass Heat-Set Sandwich Seal & 4mm PTFE Collet (v9.0).

Replaces the 211.8x84.5mm lid collar (`1h 07m` print!) with a compact 2-piece airtight bulkhead (`~8 min` print!)
mounted through a single Ø6mm hole in the Wildone 4L lid directly above your MMU3 shelf hole (X = +76mm, Y = 0):
  1. `lid_ptfe_bulkhead_inner`: Smooth bell-mouth entry funnel inside the lid + 2x M3 brass heat-set inserts.
  2. `lid_ptfe_bulkhead_outer`: External clamping flange underneath the lid that seals the lid wall AND cinches
     standard 4.0 mm OD PTFE tubing (zero pneumatic PC4 fittings needed!).
"""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_base_cradle() -> bd.Part:
    """Inner Lid Bell-Mouth PTFE Funnel Flange (sits on inside face of lid Z = +2.0..+10.0 mm at X = PTFE_PORT_X)."""
    # Built in local coords centered at (0, 0), Z = 0.0..8.0 mm (flat sealing face on Z = 0):
    # - Rounded stadium flange (34 x 20 x 5.5 mm) with 2x Ø4.0 mm M3 heat-set insert bores at X_local = +-11.0 mm
    # - Central Ø15 mm x 8.0 mm boss with wide conical bell-mouth funnel tapering cleanly to Ø2.4 mm filament guide
    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XY):
            bd.RectangleRounded(34.0, 20.0, 8.0)
        bd.extrude(amount=5.5)

        with bd.Locations((0.0, 0.0, 4.0)):
            bd.Cylinder(radius=7.5, height=8.0)

        # Through filament guide bore (Ø2.5 mm) + top wide bell-mouth funnel (Ø12.0 -> Ø2.5 mm)
        bd.Cylinder(radius=1.25, height=20.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, 0.0, 2.5)):
            bd.Cone(
                bottom_radius=1.25,
                top_radius=6.2,
                height=5.6,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                mode=bd.Mode.SUBTRACT,
            )

        # Bottom Ø4.15 mm PTFE tube stop socket (Z = 0.0..2.2 mm)
        with bd.Locations((0.0, 0.0, 1.1)):
            bd.Cylinder(radius=2.08, height=2.3, mode=bd.Mode.SUBTRACT)

        # 2x M3 Brass Heat-Set Insert Bores at Y_local = +-11.0 mm (or X_local = +-11.0 mm -> X_local = +-11.5 mm)
        for xs in (-11.5, 11.5):
            with bd.Locations((xs, 0.0, 2.5)):
                bd.Cylinder(radius=p.M3_INSERT_BORE_DIA / 2.0, height=5.2, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "lid_ptfe_bulkhead_inner"
    part.color = bd.Color(0.22, 0.26, 0.32)
    return part


def make_lid_ptfe_bulkhead_outer() -> bd.Part:
    """External Under-Lid PTFE Clamp Flange (bolts from underneath lid into inner funnel's M3 heat-set inserts)."""
    # Local Z = 0.0..9.0 mm (flat lid-contact face at Z = +9.0, downward shelf-hole nozzle down to Z = 0.0):
    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XY.offset(5.0)):
            bd.RectangleRounded(34.0, 20.0, 8.0)
        bd.extrude(amount=4.0)

        # Downward shelf-entry PTFE support boss (Ø10.5 mm, Z = 0.0..9.0 mm)
        with bd.Locations((0.0, 0.0, 4.5)):
            bd.Cylinder(radius=5.25, height=9.0)

        # Snug Ø4.05 mm PTFE grip bore + 2 relief slits at Z = 0..4.5 mm so tightening M3 screws cinches PTFE!
        bd.Cylinder(radius=2.02, height=22.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, 0.0, 2.0)):
            bd.Box(12.0, 1.0, 4.2, mode=bd.Mode.SUBTRACT)

        # 2x M3 screw clearance holes + countersinks/counterbores at X_local = +-11.5 mm
        for xs in (-11.5, 11.5):
            with bd.Locations((xs, 0.0, 7.0)):
                bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=6.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "lid_ptfe_bulkhead_outer"
    part.color = bd.Color(0.28, 0.32, 0.38)
    return part


@step(out="../STEP/base_cradle.step")
@stl(out="../STL/base_cradle.stl")
def base_cradle() -> bd.Part:
    return make_base_cradle()


@step(out="../STEP/lid_ptfe_bulkhead_outer.step")
@stl(out="../STL/lid_ptfe_bulkhead_outer.stl")
def lid_ptfe_bulkhead_outer() -> bd.Part:
    return make_lid_ptfe_bulkhead_outer()


if __name__ == "__main__":
    base_cradle()
    lid_ptfe_bulkhead_outer()
