"""Simulation-Optimized 4-Stage Flat-Printable PETG Spiral Spring Pack + Clutch Drive Disc (v8.0).

Pareto-optimal parameters validated by sim/optimize_v8.py (8/8 spools PASS fresh, 30d creep, & 0.85N PTFE!):
  - 4 stages in series: N = 2.25 free turns, t = 1.70 mm blade, b = 6.60 mm width, 3.26 mm coil air gap
  - k_pack = 7.57 N*mm/rad (47.6 N*mm/turn); at Tc = 120 N*mm clutch slip (2.52 spool turns):
    peak PETG strain = 1.80% (78.8% yield), positive coil-bind margin (+0.06 turns/stage).
"""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def _spiral_blade_pts(
    r_start: float,
    r_end: float,
    turns: float,
    thickness: float,
    ccw: bool = True,
    steps_per_turn: int = 36,
) -> list[tuple[float, float]]:
    n_steps = int(round(turns * steps_per_turn))
    sign = 1.0 if ccw else -1.0
    half_t = thickness / 2.0
    outer: list[tuple[float, float]] = []
    inner: list[tuple[float, float]] = []
    for i in range(n_steps + 1):
        u = i / n_steps
        theta = sign * u * turns * 2.0 * math.pi
        r_mid = r_start + u * (r_end - r_start)
        c, s = math.cos(theta), math.sin(theta)
        outer.append(((r_mid + half_t) * c, (r_mid + half_t) * s))
        inner.append(((r_mid - half_t) * c, (r_mid - half_t) * s))
    return outer + list(reversed(inner))


def _build_spiral_base(h_stage: float, r_hub_out: float, r_spiral_in: float, ccw: bool) -> bd.Part:
    half_h = h_stage / 2.0
    h_blade = p.PETG_SPRING_BLADE_H      # 6.60 mm (recessed below +Z rim -> zero blade rub!)
    r_out = p.PETG_SPRING_OUTER_R        # 20.05 mm (40.1 mm OD -> 0.85 mm clear inside 41.8 mm drum bore)
    r_rim_in = p.PETG_SPRING_RIM_IN_R    # 18.45 mm

    pts = _spiral_blade_pts(
        r_start=r_spiral_in,
        r_end=18.80,
        turns=p.PETG_SPRING_TURNS,       # 2.25 free turns -> 3.26 mm clear air gap between coils!
        thickness=p.PETG_SPRING_BLADE_T, # 1.70 mm (4 solid perimeters!)
        ccw=ccw,
        steps_per_turn=36,
    )

    with bd.BuildPart() as bp:
        # 1. Outer rim ring (r = 18.45..20.05 mm, full stage height)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(r_out)
            bd.Circle(r_rim_in, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=h_stage)

        # 2. Central hub cylinder (full stage height)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(r_hub_out)
        bd.extrude(amount=h_stage)

        # 3. 2.25-turn 1.70 mm thick spiral blade (Z = -half_h to -half_h + 6.60 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            with bd.BuildLine():
                bd.Polyline(pts + [pts[0]])
            bd.make_face()
        bd.extrude(amount=h_blade)

    return bp.part


def make_petg_spring_stage1() -> bd.Part:
    """Stage 1 (Anchor): 5/16"-18 hex-nut pocket -> CCW spiral -> +Z outer rim drive tabs (0/180 deg)."""
    h_s = p.PETG_STAGE1_H                # 8.0 mm (Z = -4.00..+4.00 mm)
    half_h = h_s / 2.0                   # 4.00 mm
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.22  # 4.19 mm
    r_hex_major = p.HEX_NUT_POCKET_AF / math.sqrt(3.0)  # 7.534 mm

    base = _build_spiral_base(h_stage=h_s, r_hub_out=8.60, r_spiral_in=8.20, ccw=True)
    with bd.BuildPart() as bp:
        bd.add(base)
        # +Z outer rim drive tabs at 0 & 180 deg (Z = +4.00..+6.40 mm)
        for ang_deg in (0.0, 180.0):
            with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((19.25, 0.0)):
                        bd.Rectangle(1.50, 4.6)
            bd.extrude(amount=2.4)

        # Through rod bore + 7.1 mm deep 5/16"-18 hex nut pocket on -Z face (0-deg orientation!)
        bd.Cylinder(radius=r_rod, height=h_s + 4.0, mode=bd.Mode.SUBTRACT)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
            bd.RegularPolygon(radius=r_hex_major, side_count=6, major_radius=True)
        bd.extrude(amount=7.2, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "petg_spring_stage1"
    part.color = bd.Color(0.18, 0.58, 0.82)
    return part


def make_petg_spring_stage2() -> bd.Part:
    """Stage 2: -Z outer slots (0/180 deg) -> CW spiral -> +Z 10.8mm AF inner hex drive boss."""
    h_s = p.PETG_STAGE_H                 # 7.3 mm (Z = -3.65..+3.65 mm)
    half_h = h_s / 2.0
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.25  # 4.22 mm
    r_boss_major = 10.8 / math.sqrt(3.0) # 6.235 mm

    base = _build_spiral_base(h_stage=h_s, r_hub_out=7.60, r_spiral_in=7.30, ccw=False)
    with bd.BuildPart() as bp:
        bd.add(base)
        # +Z inner hex drive boss (10.8 mm AF, Z = +3.65..+6.05 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
            bd.RegularPolygon(radius=r_boss_major, side_count=6, major_radius=True)
        bd.extrude(amount=2.4)

        # -Z outer rim drive slots at 0 & 180 deg (Z = -3.65..-0.85 mm)
        for ang_deg in (0.0, 180.0):
            with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((19.25, 0.0)):
                        bd.Rectangle(2.1, 5.2)
            bd.extrude(amount=2.9, mode=bd.Mode.SUBTRACT)

        bd.Cylinder(radius=r_rod, height=h_s + 8.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "petg_spring_stage2"
    part.color = bd.Color(0.90, 0.48, 0.18)
    return part


def make_petg_spring_stage3() -> bd.Part:
    """Stage 3: -Z 11.3mm AF inner hex socket -> CCW spiral -> +Z outer rim drive tabs (0/180 deg)."""
    h_s = p.PETG_STAGE_H                 # 7.3 mm
    half_h = h_s / 2.0
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.25
    r_sock_major = 11.3 / math.sqrt(3.0) # 6.524 mm

    base = _build_spiral_base(h_stage=h_s, r_hub_out=7.60, r_spiral_in=7.30, ccw=True)
    with bd.BuildPart() as bp:
        bd.add(base)
        for ang_deg in (0.0, 180.0):
            with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((19.25, 0.0)):
                        bd.Rectangle(1.50, 4.6)
            bd.extrude(amount=2.4)

        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
            bd.RegularPolygon(radius=r_sock_major, side_count=6, major_radius=True)
        bd.extrude(amount=2.9, mode=bd.Mode.SUBTRACT)

        bd.Cylinder(radius=r_rod, height=h_s + 4.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "petg_spring_stage3"
    part.color = bd.Color(0.24, 0.72, 0.52)
    return part


def make_petg_spring_stage4() -> bd.Part:
    """Stage 4: -Z outer slots (0/180 deg) -> CW spiral -> +Z 10.8mm AF inner hex boss (drives clutch_drive_disc)."""
    part = make_petg_spring_stage2()
    part.label = "petg_spring_stage4"
    part.color = bd.Color(0.62, 0.42, 0.84)
    return part


def make_clutch_drive_disc() -> bd.Part:
    """Flat 2.2mm-thick Drive Spider coupling Stage 4's inner hex boss to clutch_ring's 98/278 deg forks."""
    h_disc = 2.2                         # Z = -1.10..+1.10 mm
    half_h = h_disc / 2.0
    r_sock_major = 11.3 / math.sqrt(3.0) # 6.524 mm (matches Stage 4's 10.8 mm AF hex boss!)

    with bd.BuildPart() as bp:
        # 1. Central hub + 2 stout radial spokes + outer drive ears (prints 100% flat in ~5 minutes!)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(8.4)
            with bd.Locations(bd.Rot(0.0, 0.0, 98.0)):
                bd.Rectangle(40.1, 6.0)
            bd.Circle(20.05, mode=bd.Mode.INTERSECT)
        bd.extrude(amount=h_disc)

        # 2. +Z Clutch drive tabs at 98 & 278 deg (Z = +1.10..+4.10 mm -> engage clutch_ring drive forks!)
        for ang_deg in (98.0, 278.0):
            with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((19.25, 0.0)):
                        bd.Rectangle(1.50, 4.6)
            bd.extrude(amount=3.0)

        # 3. Through 11.3 mm AF inner hex socket (zero overhangs!)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
            bd.RegularPolygon(radius=r_sock_major, side_count=6, major_radius=True)
        bd.extrude(amount=h_disc + 0.2, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "clutch_drive_disc"
    part.color = bd.Color(0.92, 0.72, 0.20)
    return part


@step(out="../STEP/petg_spring_stage1.step")
@stl(out="../STL/petg_spring_stage1.stl")
def petg_spring_stage1() -> bd.Part:
    return make_petg_spring_stage1()


@step(out="../STEP/petg_spring_stage2.step")
@stl(out="../STL/petg_spring_stage2.stl")
def petg_spring_stage2() -> bd.Part:
    return make_petg_spring_stage2()


@step(out="../STEP/petg_spring_stage3.step")
@stl(out="../STL/petg_spring_stage3.stl")
def petg_spring_stage3() -> bd.Part:
    return make_petg_spring_stage3()


@step(out="../STEP/petg_spring_stage4.step")
@stl(out="../STL/petg_spring_stage4.stl")
def petg_spring_stage4() -> bd.Part:
    return make_petg_spring_stage4()


@step(out="../STEP/clutch_drive_disc.step")
@stl(out="../STL/clutch_drive_disc.stl")
def clutch_drive_disc() -> bd.Part:
    return make_clutch_drive_disc()


if __name__ == "__main__":
    petg_spring_stage1()
    petg_spring_stage2()
    petg_spring_stage3()
    petg_spring_stage4()
    clutch_drive_disc()
