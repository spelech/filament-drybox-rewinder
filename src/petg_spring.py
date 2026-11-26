"""3-Stage Flat-Printable PETG Series Spiral Spring Pack for Wildone 4L Drybox Rewinder (v7)."""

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
    """Return closed 2D polygon points for a constant-thickness Archimedean spiral blade."""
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


def _build_spiral_base(ccw: bool) -> bd.Part:
    """Common 39.3 mm OD x 9.2 mm tall base stage (outer rim + 3-turn 1.50 mm PETG spiral + central hub)."""
    h_stage = p.PETG_SPRING_STAGE_H      # 9.2 mm (Z = -4.60 to +4.60 mm)
    half_h = h_stage / 2.0               # 4.60 mm
    h_blade = p.PETG_SPRING_BLADE_H      # 7.6 mm (Z = -4.60 to +3.00 mm -> 1.60 mm recess below +Z rim!)
    r_out = p.PETG_SPRING_OUTER_R        # 19.65 mm
    r_rim_in = p.PETG_SPRING_RIM_IN_R    # 17.80 mm
    r_hub_out = p.PETG_SPRING_HUB_OUT_R  # 8.80 mm

    pts = _spiral_blade_pts(
        r_start=8.40,
        r_end=18.20,
        turns=3.0,
        thickness=p.PETG_SPRING_BLADE_T,  # 1.50 mm (3-4 solid perimeters, 1.77 mm air gap between turns!)
        ccw=ccw,
        steps_per_turn=36,
    )

    with bd.BuildPart() as bp:
        # 1. Outer rim ring (r = 17.80..19.65 mm, Z = -4.60..+4.60 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(r_out)
            bd.Circle(r_rim_in, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=h_stage)

        # 2. Central hub cylinder (r = 8.80 mm, Z = -4.60..+4.60 mm)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            bd.Circle(r_hub_out)
        bd.extrude(amount=h_stage)

        # 3. 3-turn 1.50 mm thick spiral blade (Z = -4.60..+3.00 mm, prints 100% flat on bed!)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h)):
            with bd.BuildLine():
                bd.Polyline(pts + [pts[0]])
            bd.make_face()
        bd.extrude(amount=h_blade)

    return bp.part


def make_petg_spring_stage1() -> bd.Part:
    """Stage 1 (Anchor Stage): 5/16"-18 hex-nut anchor hub -> CCW spiral -> +Z outer rim drive tabs."""
    half_h = p.PETG_SPRING_STAGE_H / 2.0  # 4.60 mm
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.22   # 4.19 mm (8.38 mm rod clearance bore)
    r_hex_major = p.HEX_NUT_POCKET_AF / math.sqrt(3.0)  # 7.534 mm

    base = _build_spiral_base(ccw=True)
    with bd.BuildPart() as bp:
        bd.add(base)
        # +Z Outer rim drive tabs at 0 & 180 deg (r = 17.90..19.55 mm, 4.6 mm wide, Z = +4.60..+7.20 mm)
        for ang_deg in (0.0, 180.0):
            with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((18.725, 0.0)):
                        bd.Rectangle(1.65, 4.6)
            bd.extrude(amount=2.6)

        # Through rod clearance bore + 7.4 mm deep 5/16"-18 hex nut pocket on -Z face (Z = -4.60..+2.80 mm)
        bd.Cylinder(radius=r_rod, height=p.PETG_SPRING_STAGE_H + 4.0, mode=bd.Mode.SUBTRACT)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
            with bd.Locations(bd.Rot(0.0, 0.0, 30.0)):
                bd.RegularPolygon(radius=r_hex_major, side_count=6, major_radius=True)
        bd.extrude(amount=7.5, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "petg_spring_stage1"
    part.color = bd.Color(0.18, 0.58, 0.82)
    return part


def make_petg_spring_stage2() -> bd.Part:
    """Stage 2 (Floating Middle Stage): -Z outer rim drive slots -> CW spiral -> +Z inner hex drive boss."""
    half_h = p.PETG_SPRING_STAGE_H / 2.0  # 4.60 mm
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.25   # 4.22 mm (8.44 mm free-spinning journal bore)
    r_boss_major = 11.8 / math.sqrt(3.0)  # 6.813 mm (11.8 mm AF hex drive boss)

    base = _build_spiral_base(ccw=False)
    with bd.BuildPart() as bp:
        bd.add(base)
        # +Z Inner hex drive boss (11.8 mm AF, Z = +4.60..+7.20 mm -> plugs into Stage 3 inner socket)
        with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
            with bd.Locations(bd.Rot(0.0, 0.0, 30.0)):
                bd.RegularPolygon(radius=r_boss_major, side_count=6, major_radius=True)
        bd.extrude(amount=2.6)

        # -Z Outer rim drive slots at 0 & 180 deg (5.2 mm wide, Z = -4.60..-1.60 mm -> receives Stage 1 tabs)
        for ang_deg in (0.0, 180.0):
            with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((18.725, 0.0)):
                        bd.Rectangle(2.3, 5.2)
            bd.extrude(amount=3.1, mode=bd.Mode.SUBTRACT)

        # Free-spinning central rod bore
        bd.Cylinder(radius=r_rod, height=p.PETG_SPRING_STAGE_H + 8.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "petg_spring_stage2"
    part.color = bd.Color(0.90, 0.48, 0.18)
    return part


def make_petg_spring_stage3() -> bd.Part:
    """Stage 3 (Clutch Drive Stage): -Z inner hex socket -> CCW spiral -> +Z outer clutch drive tabs (98/278 deg)."""
    half_h = p.PETG_SPRING_STAGE_H / 2.0   # 4.60 mm
    r_rod = p.AXLE_PIN_DIA / 2.0 + 0.25    # 4.22 mm (8.44 mm free-spinning journal bore)
    r_sock_major = 12.3 / math.sqrt(3.0)   # 7.101 mm (12.3 mm AF hex socket, 0.25 mm/side clearance)

    base = _build_spiral_base(ccw=True)
    with bd.BuildPart() as bp:
        bd.add(base)
        # +Z Clutch drive tabs at 98 & 278 deg (r = 17.90..19.55 mm, 4.6 mm wide, Z = +4.60..+8.60 mm)
        for ang_deg in (98.0, 278.0):
            with bd.BuildSketch(bd.Plane.XY.offset(half_h)):
                with bd.Locations(bd.Rot(0.0, 0.0, ang_deg)):
                    with bd.Locations((18.725, 0.0)):
                        bd.Rectangle(1.65, 4.6)
            bd.extrude(amount=4.0)

        # -Z Inner hex socket (12.3 mm AF, Z = -4.60..-1.60 mm -> receives Stage 2 hex boss)
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.1)):
            with bd.Locations(bd.Rot(0.0, 0.0, 30.0)):
                bd.RegularPolygon(radius=r_sock_major, side_count=6, major_radius=True)
        bd.extrude(amount=3.1, mode=bd.Mode.SUBTRACT)

        # Free-spinning central rod bore
        bd.Cylinder(radius=r_rod, height=p.PETG_SPRING_STAGE_H + 4.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "petg_spring_stage3"
    part.color = bd.Color(0.24, 0.72, 0.52)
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


if __name__ == "__main__":
    petg_spring_stage1()
    petg_spring_stage2()
    petg_spring_stage3()
