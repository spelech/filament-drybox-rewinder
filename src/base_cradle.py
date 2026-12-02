"""Downward Lid PTFE Bulkhead Port with Pull-Against-Shoulder M3 Inserts & 4mm PTFE Collet (v0.9.6 DFA).

Mounts through the Wildone/Skroam 4L pour-spout flap using 2x standard M3 x 8 mm screws:
  1. `lid_ptfe_bulkhead_inner`: Smooth bell-mouth entry funnel inside the spout + 2x top-pressed M3 brass inserts
     backed by a solid 1.5 mm pull-stop shoulder (zero pull-out risk under screw tension!).
  2. `lid_ptfe_bulkhead_outer`: External clamping flange underneath the spout with 2.1 mm socket counterbores
     so standard M3 x 8 mm screws engage 3.0 mm of brass threads without protruding inside the drybox.
"""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_base_cradle() -> bd.Part:
    """Inner Lid Bell-Mouth PTFE Funnel Flange (prints flat on Z = 0 sealing face, 0 supports)."""
    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XY):
            bd.RectangleRounded(34.0, 20.0, 8.0)
        bd.extrude(amount=5.5)

        with bd.Locations((0.0, 0.0, 4.0)):
            bd.Cylinder(radius=7.5, height=8.0)

        # Through filament guide bore (Ø2.5 mm) + top wide bell-mouth funnel (Ø12.4 -> Ø2.5 mm)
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

        # 2x Pull-Against-Shoulder M3 Brass Insert Bores at X_local = +-11.5 mm:
        #   - Ø3.40 mm screw clearance through Z = 0.0..1.5 mm
        #   - 45-deg transition cone Z = 1.4..1.8 mm (zero print overhang!)
        #   - Ø4.00 mm brass insert pocket pressed from top Z = 1.6..5.5 mm
        for xs in (-11.5, 11.5):
            with bd.Locations((xs, 0.0, 2.75)):
                bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=6.5, mode=bd.Mode.SUBTRACT)
            with bd.Locations((xs, 0.0, 1.35)):
                bd.Cone(
                    bottom_radius=p.M3_CLEAR_DIA / 2.0,
                    top_radius=p.M3_INSERT_BORE_DIA / 2.0,
                    height=0.35,
                    align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                    mode=bd.Mode.SUBTRACT,
                )
            with bd.Locations((xs, 0.0, 3.65)):
                bd.Cylinder(radius=p.M3_INSERT_BORE_DIA / 2.0, height=3.95, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "lid_ptfe_bulkhead_inner"
    part.color = bd.Color(0.22, 0.26, 0.32)
    return part


def make_lid_ptfe_bulkhead_outer() -> bd.Part:
    """External Under-Lid PTFE Clamp Flange (prints flipped 180 deg on Z = +9.0 flat face, 0 supports)."""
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

        # 2x M3 x 8 mm screw clearance holes + 1.8 mm deep Ø6.2 mm socket-head counterbores with 45-deg print bevel!
        for xs in (-11.5, 11.5):
            with bd.Locations((xs, 0.0, 7.0)):
                bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=6.0, mode=bd.Mode.SUBTRACT)
            with bd.Locations((xs, 0.0, 5.85)):
                bd.Cylinder(radius=3.10, height=1.80, mode=bd.Mode.SUBTRACT)
            with bd.Locations((xs, 0.0, 6.75)):
                bd.Cone(
                    bottom_radius=3.10,
                    top_radius=p.M3_CLEAR_DIA / 2.0,
                    height=1.40,
                    align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                    mode=bd.Mode.SUBTRACT,
                )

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
