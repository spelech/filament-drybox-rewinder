"""Multi-Stage Compliant Torsion Spring & Slipping Clutch Cartridge."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_torsion_spring() -> bd.Part:
    # A 3-stage stacked compliant S-beam / spiral torsion spring with outer slipping-clutch shoes.
    # Fits over the 18x5mm keyed axle core and engages the 48mm ID inner wall of the rewinder drum.
    outer_r = p.DRUM_INNER_DIA / 2.0 - 0.2  # 23.8 mm
    inner_r = 10.5
    stage_h = 14.0

    with bd.BuildPart() as bp:
        # 1. Inner hub sleeve that keys onto the stationary axle's 18x5mm spline
        bd.Cylinder(radius=inner_r, height=stage_h)
        # Outer slipping-clutch ring with 6 compliant friction shoes +ratchet/detent ribs
        with bd.BuildSketch(bd.Plane.XY.offset(-stage_h / 2.0)):
            bd.Circle(outer_r)
            bd.Circle(outer_r - 2.4, mode=bd.Mode.SUBTRACT)
            # 6 outer clutch friction pads
            for i in range(6):
                ang = i * 60.0
                rad = math.radians(ang)
                cx = (outer_r - 0.4) * math.cos(rad)
                cy = (outer_r - 0.4) * math.sin(rad)
                with bd.Locations((cx, cy)):
                    bd.Circle(1.4)
            # 3 curved compliant torsion blades connecting inner hub (r=10.5) to outer ring (r=21.4)
            for i in range(3):
                base_ang = i * 120.0
                pts_outer = []
                pts_inner = []
                # Spiral blade sweeping 150 degrees from r=10.0 to r=21.8
                steps = 24
                for s in range(steps + 1):
                    t = s / steps
                    r_mid = 10.0 + t * (21.8 - 10.0)
                    theta = math.radians(base_ang + t * 140.0)
                    thick = 1.6
                    nx = -math.sin(theta)
                    ny = math.cos(theta)
                    mx = r_mid * math.cos(theta)
                    my = r_mid * math.sin(theta)
                    pts_outer.append((mx + 0.5 * thick * nx, my + 0.5 * thick * ny))
                    pts_inner.append((mx - 0.5 * thick * nx, my - 0.5 * thick * ny))
                with bd.BuildLine():
                    bd.Spline(pts_outer)
                    bd.Line(pts_outer[-1], pts_inner[-1])
                    bd.Spline(list(reversed(pts_inner)))
                    bd.Line(pts_inner[0], pts_outer[0])
                bd.make_face()
        bd.extrude(amount=stage_h)

        # Subtract keyed axle slot at the center (18.4 x 5.4 mm slot + 14.4mm bore)
        bd.Cylinder(radius=7.2, height=stage_h + 2.0, mode=bd.Mode.SUBTRACT)
        bd.Box(18.4, 5.4, stage_h + 2.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "torsion_spring"
    part.color = bd.Color(0.20, 0.72, 0.45)
    return part


@step(out="../STEP/torsion_spring.step")
@stl(out="../STL/torsion_spring.stl")
def torsion_spring() -> bd.Part:
    return make_torsion_spring()


if __name__ == "__main__":
    torsion_spring()
