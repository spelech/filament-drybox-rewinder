"""Threadless Split-Collar Spool Centering Cone + Knurled M3 Thumbwheel for 1-1/2" PVC Hub (v0.9.6 DFA).

Slides smoothly along the 48.26 mm OD PVC pipe to clamp any spool width (40-68 mm) and bore (50-75 mm ID)
with a quick finger-twist of an M3 x 12 mm SHCS into a pull-against-shoulder M3 brass heat-set insert.
"""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_nut() -> bd.Part:
    # Total height = 18.0 mm (z_local in [-9.0, +9.0]):
    # - -Z wide outer end (z = -9.0..-3.0 mm) carries the 56.0 mm OD split clamping collar + tangential M3 lugs at +Y
    # - +Z narrow inner end (z = -9.0..+9.0 mm) carries 5 skeletal centering fins tapering 76.0 -> 50.8 mm OD
    # - DFA v0.9.6: 11.2 mm clamp block (X = -5.8..+5.4 mm) with internal Ø3.4 mm pull-stop shoulder (-2.2..-1.2 mm)
    #   and Ø4.0 mm brass insert pressed from -X (-5.8..-1.8 mm) so an M3 x 12 mm SHCS engages 100% of threads!
    h_cone = 18.0
    half_h = h_cone / 2.0                # 9.0 mm
    r_bore = p.PVC_OUTER_DIA / 2.0 + 0.20  # 24.33 mm (48.66 mm ID -> smooth slide on 48.26 mm PVC OD)
    r_sleeve_out = 26.20                 # 1.87 mm compliant inner C-sleeve
    r_collar_out = 28.00                 # 56.0 mm OD clamping collar at -Z

    with bd.BuildPart() as cone_bp:
        with bd.Locations((0.0, 0.0, -half_h)):
            bd.Cone(
                bottom_radius=p.CONE_MAX_DIA / 2.0,
                top_radius=25.40,
                height=h_cone,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
            )
    with bd.BuildPart() as mask_bp:
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.5)):
            for ang_deg in (0.0, 90.0, 180.0, 240.0, 300.0):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((20.0, 0.0)):
                        bd.Rectangle(42.0, 4.8)
        bd.extrude(amount=h_cone + 1.0)
    fins_part = cone_bp.part & mask_bp.part

    with bd.BuildPart() as bp:
        # 1. Inner sliding sleeve (full height) + -Z clamping collar band (z = -9.0..-3.0 mm)
        bd.Cylinder(radius=r_sleeve_out, height=h_cone)
        with bd.Locations((0.0, 0.0, -half_h + 3.0)):
            bd.Cylinder(radius=r_collar_out, height=6.0)

        # 2. Add 5-Point Conical Centering Fins (30..150 deg open on +-X for unobstructed thumbwheel access!)
        bd.add(fins_part)

        # 3. Tangential M3 Split-Clamp Lugs at +90 deg (+Y = 25.0..36.4 mm, X = -5.8..+5.4 mm, Z = -9.0..-1.0 mm)
        with bd.Locations((-0.2, 30.7, -half_h + 4.0)):
            bd.Box(11.2, 11.4, 8.0)

        # 4. Central 48.66 mm sliding bore + full-height 2.4 mm C-split slit through +Y
        bd.Cylinder(radius=r_bore, height=h_cone + 2.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, 21.0, 0.0)):
            bd.Box(2.4, 36.0, h_cone + 2.0, mode=bd.Mode.SUBTRACT)

        # 5. Tangential M3 through-clearance hole (Ø3.4 mm across both jaws -> leaves Ø3.4 mm pull-stop shoulder at X=-1.8..-1.2!)
        #    and 4.0 mm deep Ø4.0 mm M3 brass heat-set insert pocket pressed cleanly from -X = -5.8 mm (X = -5.8..-1.8 mm)
        z_lug = -half_h + 4.0
        with bd.Locations((0.0, 32.4, z_lug)):
            bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=16.0, rotation=(0.0, 90.0, 0.0), mode=bd.Mode.SUBTRACT)
        with bd.Locations((-3.85, 32.4, z_lug)):
            bd.Cylinder(radius=p.M3_INSERT_BORE_DIA / 2.0, height=4.10, rotation=(0.0, 90.0, 0.0), mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "spool_cone_clamp"
    part.color = bd.Color(0.88, 0.54, 0.16)
    return part


def make_m3_thumbwheel() -> bd.Part:
    """Press-fit Ø11mm knurled thumbwheel cap for an M3 x 12 mm SHCS (1.2 mm bottom web for full thread reach)."""
    h_cap = 5.0
    with bd.BuildPart() as bp:
        bd.Cylinder(radius=5.5, height=h_cap)
        for i in range(12):
            ang = math.radians(i * 30.0)
            with bd.Locations((5.7 * math.cos(ang), 5.7 * math.sin(ang), 0.0)):
                bd.Cylinder(radius=0.85, height=h_cap + 1.0, mode=bd.Mode.SUBTRACT)
        # Through M3 shank clearance + 3.8 mm deep Ø5.64 mm socket-head pocket on +Z (leaves 1.2 mm solid bottom web!)
        bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=h_cap + 2.0, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, 0.0, h_cap / 2.0 - 1.9)):
            bd.Cylinder(radius=2.82, height=3.9, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "m3_thumbwheel"
    part.color = bd.Color(0.90, 0.62, 0.18)
    return part


@step(out="../STEP/spool_nut.step")
@stl(out="../STL/spool_nut.stl")
def spool_nut() -> bd.Part:
    return make_spool_nut()


@step(out="../STEP/m3_thumbwheel.step")
@stl(out="../STL/m3_thumbwheel.stl")
def m3_thumbwheel() -> bd.Part:
    return make_m3_thumbwheel()


if __name__ == "__main__":
    spool_nut()
    m3_thumbwheel()
