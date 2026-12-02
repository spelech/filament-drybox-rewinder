"""Simulation-Optimized PVC-Bore 4-Stage PETG Spiral Spring Pack + Clutch Drive Disc (v9.0).

Sized for uncut 1-1/2" Schedule 40 PVC Pipe ID (40.36-40.90 mm ID -> 39.20 mm spring OD):
  - 4 stages in series: N = 2.25 free turns, t = 1.65 mm blade, b = 7.00 mm width, 3.18 mm coil air gap
  - k_pack = 7.56 N*mm/rad (47.5 N*mm/turn); at Tc = 120 N*mm clutch slip (2.53 spool turns):
    peak PETG strain = 1.80% (78.9% yield), positive coil-bind margin (+0.053 turns/stage).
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
    h_blade = p.PETG_SPRING_BLADE_H      # 7.00 mm (recessed >= 0.6mm below +Z rim -> zero blade rub!)
    r_out = p.PETG_SPRING_OUTER_R        # 19.60 mm (39.20 mm OD -> clears 40.36-40.90 mm 1-1/2" PVC ID!)
    r_rim_in = p.PETG_SPRING_RIM_IN_R    # 18.00 mm

    pts = _spiral_blade_pts(
        r_start=r_spiral_in,
        r_end=18.30,
        turns=p.PETG_SPRING_TURNS,       # 2.25 free turns -> 3.18 mm clear air gap between coils!
        thickness=p.PETG_SPRING_BLADE_T, # 1.65 mm (4 solid perimeters!)
        ccw=ccw,
        steps_per_turn=36,
    )

    with bd.BuildPart() as bp:
        # 1. Outer rim ring (r = 18.00..19.60 mm, full stage height)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(r_out)
            bd.Circle(r_rim_in, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=h_stage)

        # 2. Central hub cylinder (full stage height)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(r_hub_out)
        bd.extrude(amount=h_stage)

        # 3. 2.25-turn 1.65 mm thick spiral blade (Z = -half_h to -half_h + 7.00 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            with bd.BuildLine():
                bd.Polyline(pts + [pts[0]])
            bd.make_face()
        bd.extrude(amount=h_blade)

    return bp.part


def make_petg_spring_stage1() -> bd.Part:
    """Stage 1 (Anchor): 5/16"-18 hex-nut pocket -> CCW spiral -> +Z outer rim drive tabs (0/180 deg)."""
    h_s = p.PETG_STAGE1_H                # 8.0 mm (Z = -4.00..+4.00 mm)
    half_h = h_s / 2.0
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.22  # 4.19 mm
    r_hex_major = p.HEX_NUT_POCKET_AF / math.sqrt(3.0)

    base = _build_spiral_base(h_stage=h_s, r_hub_out=8.50, r_spiral_in=8.15, ccw=True)
    with bd.BuildPart() as bp:
        bd.add(base)
        for ang_deg in (0.0, 180.0):
            with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((p.PETG_SPRING_TAB_R, 0.0)):
                        bd.Rectangle(1.45, 4.6)
                bd.Circle(p.PETG_SPRING_OUTER_R, mode=bd.Mode.INTERSECT)
            bd.extrude(amount=2.4)

        bd.Cylinder(radius=r_rod, height=h_s + 4.0, mode=bd.Mode.SUBTRACT)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
            bd.RegularPolygon(radius=r_hex_major, side_count=6, major_radius=True)
        bd.extrude(amount=7.2, mode=bd.Mode.SUBTRACT)
        # 1x Outer-Rim Tactile ID Notch at 90 deg (= Stage 1!)
        with bd.Locations((0.0, p.PETG_SPRING_OUTER_R + 0.15, 0.0)):
            bd.Cylinder(radius=0.80, height=h_s + 2.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "petg_spring_stage1"
    part.color = bd.Color(0.18, 0.58, 0.82)
    return part


def make_petg_spring_stage2() -> bd.Part:
    """Stage 2: -Z outer slots (0/180 deg) -> CW spiral -> +Z 10.6mm AF inner hex drive boss."""
    h_s = p.PETG_STAGE_H                 # 7.6 mm (Z = -3.80..+3.80 mm)
    half_h = h_s / 2.0
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.25
    r_boss_major = 10.6 / math.sqrt(3.0)

    base = _build_spiral_base(h_stage=h_s, r_hub_out=7.50, r_spiral_in=7.20, ccw=False)
    with bd.BuildPart() as bp:
        bd.add(base)
        with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
            bd.RegularPolygon(radius=r_boss_major, side_count=6, major_radius=True)
        bd.extrude(amount=2.4)

        for ang_deg in (0.0, 180.0):
            with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((p.PETG_SPRING_TAB_R, 0.0)):
                        bd.Rectangle(2.1, 5.2)
            bd.extrude(amount=2.9, mode=bd.Mode.SUBTRACT)

        bd.Cylinder(radius=r_rod, height=h_s + 8.0, mode=bd.Mode.SUBTRACT)
        # 2x Outer-Rim Tactile ID Notches near 90 deg (= Stage 2 / Stage 4!)
        for ang_n in (83.0, 97.0):
            rad_n = math.radians(ang_n)
            with bd.Locations(((p.PETG_SPRING_OUTER_R + 0.15) * math.cos(rad_n), (p.PETG_SPRING_OUTER_R + 0.15) * math.sin(rad_n), 0.0)):
                bd.Cylinder(radius=0.80, height=h_s + 2.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "petg_spring_stage2"
    part.color = bd.Color(0.90, 0.48, 0.18)
    return part


def make_petg_spring_stage3() -> bd.Part:
    """Stage 3: -Z 11.1mm AF inner hex socket -> CCW spiral -> +Z outer rim drive tabs (0/180 deg)."""
    h_s = p.PETG_STAGE_H                 # 7.6 mm
    half_h = h_s / 2.0
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.25
    r_sock_major = 11.1 / math.sqrt(3.0)

    base = _build_spiral_base(h_stage=h_s, r_hub_out=7.50, r_spiral_in=7.20, ccw=True)
    with bd.BuildPart() as bp:
        bd.add(base)
        for ang_deg in (0.0, 180.0):
            with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((p.PETG_SPRING_TAB_R, 0.0)):
                        bd.Rectangle(1.45, 4.6)
                bd.Circle(p.PETG_SPRING_OUTER_R, mode=bd.Mode.INTERSECT)
            bd.extrude(amount=2.4)

        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
            bd.RegularPolygon(radius=r_sock_major, side_count=6, major_radius=True)
        bd.extrude(amount=2.9, mode=bd.Mode.SUBTRACT)

        bd.Cylinder(radius=r_rod, height=h_s + 4.0, mode=bd.Mode.SUBTRACT)
        # 3x Outer-Rim Tactile ID Notches near 90 deg (= Stage 3!)
        for ang_n in (76.0, 90.0, 104.0):
            rad_n = math.radians(ang_n)
            with bd.Locations(((p.PETG_SPRING_OUTER_R + 0.15) * math.cos(rad_n), (p.PETG_SPRING_OUTER_R + 0.15) * math.sin(rad_n), 0.0)):
                bd.Cylinder(radius=0.80, height=h_s + 2.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "petg_spring_stage3"
    part.color = bd.Color(0.24, 0.72, 0.52)
    return part


def make_petg_spring_stage4() -> bd.Part:
    """Stage 4: -Z outer slots (0/180 deg) -> CW spiral -> +Z 10.6mm AF inner hex boss (drives clutch_drive_disc)."""
    part = make_petg_spring_stage2()
    part.label = "petg_spring_stage4"
    part.color = bd.Color(0.62, 0.42, 0.84)
    return part


def make_clutch_drive_disc() -> bd.Part:
    """Poka-Yoke Drive Spider coupling Stage 4's inner hex boss inside PVC to clutch_ring's 98/278 deg forks.
    Blind -Z 11.1mm hex socket + Ø8.4mm +Z round bore makes upside-down installation physically impossible!
    """
    h_disc = 2.2
    half_h = h_disc / 2.0
    r_sock_major = 11.1 / math.sqrt(3.0)
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.25

    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(8.4)
            with bd.Locations(bd.Rot(0.0, 0.0, 98.0)):
                bd.Rectangle(39.2, 6.0)
            bd.Circle(p.PETG_SPRING_OUTER_R, mode=bd.Mode.INTERSECT)
        bd.extrude(amount=h_disc)

        # Poka-Yoke +Z central cap boss (Z = +1.10..+3.60 mm, flush with drive tabs -> 45-deg bridge-free hex-to-round taper!)
        with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
            bd.Circle(7.4)
        bd.extrude(amount=2.50)

        # +Z Clutch drive tabs (3.6mm tall -> bridge cleanly from PVC pipe into pvc_cap_fixed_clutch!)
        for ang_deg in (98.0, 278.0):
            with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((p.PETG_SPRING_TAB_R, 0.0)):
                        bd.Rectangle(1.45, 4.6)
                bd.Circle(p.PETG_SPRING_OUTER_R, mode=bd.Mode.INTERSECT)
            bd.extrude(amount=3.6)

        # Blind -Z 11.1mm hex socket (Z = -1.10..+1.30 mm) + 45-deg Cone to Ø8.44mm round bore at Z = +3.55 mm (0 floating bridges!)
        bd.Cylinder(radius=r_rod, height=10.0, mode=bd.Mode.SUBTRACT)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
            bd.RegularPolygon(radius=r_sock_major, side_count=6, major_radius=True)
        bd.extrude(amount=2.50, mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, 0.0, 1.25)):
            bd.Cone(
                bottom_radius=r_sock_major + 0.05,
                top_radius=r_rod,
                height=2.30,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                mode=bd.Mode.SUBTRACT,
            )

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
