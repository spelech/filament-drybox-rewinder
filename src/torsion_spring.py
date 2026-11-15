"""Multi-Stage Compliant Torsion Spring & Slipping Clutch Cartridge (v2: Fits 41mm ID Drum)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_torsion_spring() -> bd.Part:
    # Fits inside the 41.0mm ID clutch chamber of the 46mm OD threaded drum.
    # Keys onto the 16.0x4.5mm central axle spline.
    outer_r = p.DRUM_INNER_DIA / 2.0 - 0.2  # 20.3 mm (40.6mm OD)
    inner_r = 9.2
    stage_h = 16.0

    with bd.BuildPart() as bp:
        # 1. Inner hub sleeve that keys onto the stationary axle's 16x4.5mm spline
        bd.Cylinder(radius=inner_r, height=stage_h)

        # 2. Outer slipping-clutch ring with 6 compliant friction shoes + spiral blades
        with bd.BuildSketch(bd.Plane.XY.offset(-stage_h / 2.0)):
            bd.Circle(outer_r)
            bd.Circle(outer_r - 2.1, mode=bd.Mode.SUBTRACT)
            # 6 outer clutch friction pads
            for i in range(6):
                ang = i * 60.0
                rad = math.radians(ang)
                cx = (outer_r - 0.3) * math.cos(rad)
                cy = (outer_r - 0.3) * math.sin(rad)
                with bd.Locations((cx, cy)):
                    bd.Circle(1.2)
            # 3 curved compliant torsion blades connecting inner hub (r=8.8) to outer ring (r=18.5)
            for i in range(3):
                base_ang = i * 120.0
                pts_outer = []
                pts_inner = []
                steps = 24
                for s in range(steps + 1):
                    t = s / steps
                    r_mid = 8.8 + t * (18.6 - 8.8)
                    theta = math.radians(base_ang + t * 145.0)
                    thick = 1.4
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

        # Subtract keyed axle slot at the center (16.4 x 4.9 mm slot + 13.2mm bore)
        bd.Cylinder(radius=6.6, height=stage_h + 2.0, mode=bd.Mode.SUBTRACT)
        bd.Box(16.4, 4.9, stage_h + 2.0, mode=bd.Mode.SUBTRACT)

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
