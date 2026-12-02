"""Flush Internal 608RS Bearing & M3 Heat-Set End-Plug for 1-1/2" Sch 40 PVC Drum Sleeve (v9.0)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_pvc_bearing_plug() -> bd.Part:
    # Presses flush into the -Z end of the 1-1/2" Sch 40 PVC sleeve (z_hub = -32.00 to -24.00 mm, centered at -28.00 mm):
    # - 8.00 mm tall (z_local = -4.00..+4.00 mm), 40.48 mm OD (clears 40.64 mm PVC ID with snug fit)
    # - Houses Right 608RS bearing pocket (22.20 mm ID x 7.40 mm deep from z_local = -4.00..+3.40 mm)
    # - 2x radial M3 brass heat-set insert pockets at 0 & 180 deg (z_local = -0.25 mm -> z_hub = -28.25 mm)
    # - Prints 100% flat on +Z face in ~6 minutes with ZERO supports!
    h_plug = 8.00
    half_h = h_plug / 2.0
    r_out = p.PVC_PLUG_OD / 2.0          # 20.24 mm
    r_brg = (p.BEARING_OD + p.BEARING_FIT_CLEARANCE) / 2.0  # 11.10 mm

    with bd.BuildPart() as bp:
        bd.Cylinder(radius=r_out, height=h_plug)

        # Through clearance bore (Ø16.4 mm -> clears 5/16"-18 spring hex nut so nut bottoms directly on 608RS inner race!)
        bd.Cylinder(radius=8.20, height=h_plug + 2.0, mode=bd.Mode.SUBTRACT)

        # 608RS bearing pocket from -Z face (z_local = -4.00..+3.40 mm -> 7.40 mm deep)
        with bd.Locations((0.0, 0.0, -half_h + 3.70)):
            bd.Cylinder(radius=r_brg, height=7.40, mode=bd.Mode.SUBTRACT)

        # 2x radial M3 brass heat-set insert bores at z_local = -0.50 mm (z_hub = -28.50 -> exact 3.50mm from PVC end!)
        for x_sign in (-1, 1):
            with bd.Locations((x_sign * (r_out - 2.50), 0.0, -0.50)):
                bd.Cylinder(
                    radius=p.M3_INSERT_BORE_DIA / 2.0,
                    height=5.40,
                    rotation=(0.0, 90.0, 0.0),
                    mode=bd.Mode.SUBTRACT,
                )

    part = bp.part
    part.label = "pvc_bearing_plug"
    part.color = bd.Color(0.28, 0.32, 0.38)
    return part


@step(out="../STEP/pvc_bearing_plug.step")
@stl(out="../STL/pvc_bearing_plug.stl")
def pvc_bearing_plug() -> bd.Part:
    return make_pvc_bearing_plug()


if __name__ == "__main__":
    pvc_bearing_plug()
