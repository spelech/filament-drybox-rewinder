"""Generate Full Showcase, Cutaway Section, and Exploded STEP Assemblies Using Caliper-Measured 4L Container (v9.1)."""

from __future__ import annotations
import math
from pathlib import Path
from cadgen import build123d as bd, read_scene
from lib import params as p

import base_cradle as m_ptfe
import spool_arm_left as m_arm_l
import spool_arm_right as m_arm_r
import axle_shaft as m_axle
import shaft_collar as m_nut_lock
import pvc_pipe as m_pvc
import pvc_bearing_plug as m_plug
import petg_spring as m_petg
import torsion_spring as m_clutch
import rewinder_drum as m_drum
import spool_nut as m_nut
import bearing_608 as m_brg

ROOT = Path(__file__).resolve().parent.parent
STEP_DIR = ROOT / "STEP"
REF_CONTAINER_STEP = STEP_DIR / "reference_4l" / "1560430_skroam_container.step"


def load_calipered_container(cutaway_front: bool = False) -> list[bd.Shape]:
    """Load the caliper-measured Fusion 360 4L Container STEP (Printables #1560430: bin + clip-on lid + spout flap),
    invert onto Z = 0, and drill the 6x M3 sidewall trunnion holes + Ø6mm downward PTFE bulkhead port."""
    sc = read_scene(str(REF_CONTAINER_STEP))
    nodes = sc.roots[0].children if sc.roots[0].children else sc.roots
    # Invert so spout_flap wall at X = +78 sits at Z = [0.00, +1.80] mm (sandwiched by PTFE bulkhead at Z<=0 & Z>=2!)
    xf_inv = bd.Pos(0.0, 0.0, 14.15) * bd.Rot(180.0, 0.0, 0.0)

    bin_raw = xf_inv * nodes[0].shape()
    lid_raw = xf_inv * nodes[1].shape()
    flap_raw = xf_inv * nodes[2].shape()

    xc = p.AXLE_X
    # 1. Drill Chiral 6x Ø3.4mm M3 sidewall mounting holes + 2x Ø3.4mm captive keeper bolt holes through calipered bin walls
    with bd.BuildPart() as drills_bp:
        for dx, zh in [(-17.5, 126.0), (17.5, 126.0)]:
            with bd.Locations((xc + dx, 0.0, zh)):
                bd.Cylinder(radius=1.75, height=110.0, rotation=(90.0, 0.0, 0.0))
        with bd.Locations((xc + 6.0, -43.0, 137.5)):
            bd.Cylinder(radius=1.75, height=20.0, rotation=(90.0, 0.0, 0.0))
        with bd.Locations((xc - 6.0, 43.0, 137.5)):
            bd.Cylinder(radius=1.75, height=20.0, rotation=(90.0, 0.0, 0.0))
        with bd.Locations((xc - 1.80, -43.0, 116.70)):
            bd.Cylinder(radius=1.75, height=20.0, rotation=(90.0, 0.0, 0.0))
        with bd.Locations((xc - 4.20, 43.0, 115.25)):
            bd.Cylinder(radius=1.75, height=20.0, rotation=(90.0, 0.0, 0.0))
        if cutaway_front:
            # Architectural viewing windows on -Y wall away from trunnion_puck_left (X in [-22, +26])
            with bd.Locations((68.0, -32.0, 125.0)):
                bd.Box(76.0, 40.0, 205.0)
            with bd.Locations((-68.0, -32.0, 125.0)):
                bd.Box(76.0, 40.0, 205.0)

    bin_drilled = bin_raw - drills_bp.part
    bin_sols = list(bin_drilled.solids())
    bin_part = bin_sols[0] if len(bin_sols) == 1 else bd.Compound(children=bin_sols)
    bin_part.label = "calipered_4l_bin"
    bin_part.color = bd.Color(0.80, 0.89, 0.96)

    lid_sols = list(lid_raw.solids())
    lid_part = lid_sols[0] if len(lid_sols) == 1 else bd.Compound(children=lid_sols)
    lid_part.label = "calipered_4l_lid"
    lid_part.color = bd.Color(0.91, 0.93, 0.95)

    # 2. Drill Ø6.0mm PTFE pass-through + 2x Ø3.5mm M3 bulkhead holes through spout_flap at X = PTFE_PORT_X (78.0 mm)
    with bd.BuildPart() as ptfe_drill_bp:
        with bd.Locations((p.PTFE_PORT_X, 0.0, 1.0)):
            bd.Cylinder(radius=3.0, height=20.0)
        for dx in (-11.5, 11.5):
            with bd.Locations((p.PTFE_PORT_X + dx, 0.0, 1.0)):
                bd.Cylinder(radius=1.75, height=20.0)
    flap_drilled = flap_raw - ptfe_drill_bp.part
    flap_sols = list(flap_drilled.solids())
    flap_part = flap_sols[0] if len(flap_sols) == 1 else bd.Compound(children=flap_sols)
    flap_part.label = "calipered_4l_spout_flap"
    flap_part.color = bd.Color(0.70, 0.84, 0.92)

    return [bin_part, lid_part, flap_part]


def make_spool_and_filament() -> list[bd.Shape]:
    """Reference 1kg Filament Spool (Ø200mm OD x 58mm wide x Ø53mm ID) + Filament + Downward PTFE Tube."""
    r_bore = 26.5
    r_core = 42.0
    r_fil = p.PTFE_PORT_X - p.AXLE_X   # 76.0 mm wrap radius -> exact vertical tangent drop at X = PTFE_PORT_X (78.0mm)!
    r_flange = 100.0
    w_spool = 58.0

    axle_xform = bd.Pos(p.AXLE_X, -0.70, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)

    with bd.BuildPart() as sp_bp:
        bd.Cylinder(radius=r_core, height=w_spool)
        for zs in (-1, 1):
            with bd.Locations((0.0, 0.0, zs * (w_spool / 2.0 - 2.0))):
                bd.Cylinder(radius=r_flange, height=4.0)
        bd.Cylinder(radius=r_bore, height=w_spool + 2.0, mode=bd.Mode.SUBTRACT)
        for i in range(6):
            ang = math.radians(i * 60.0 + 15.0)
            with bd.Locations((71.0 * math.cos(ang), 71.0 * math.sin(ang), 0.0)):
                bd.Cylinder(radius=16.0, height=w_spool + 2.0, mode=bd.Mode.SUBTRACT)

    spool = axle_xform * sp_bp.part
    spool.label = "filament_spool_1kg"
    spool.color = bd.Color(0.18, 0.19, 0.21)

    with bd.BuildPart() as fil_bp:
        bd.Cylinder(radius=r_fil, height=w_spool - 8.0)
        bd.Cylinder(radius=r_core + 0.1, height=w_spool, mode=bd.Mode.SUBTRACT)
    fil_roll = axle_xform * fil_bp.part
    fil_roll.label = "filament_roll"
    fil_roll.color = bd.Color(0.95, 0.36, 0.12)

    with bd.BuildPart() as strand_bp:
        with bd.Locations((p.PTFE_PORT_X, 0.0, 40.0)):
            bd.Cylinder(radius=0.88, height=166.0)
    strand = strand_bp.part
    strand.label = "filament_strand_1_75mm"
    strand.color = bd.Color(0.95, 0.36, 0.12)

    with bd.BuildPart() as ptfe_bp:
        with bd.Locations((p.PTFE_PORT_X, 0.0, -23.0)):
            bd.Cylinder(radius=2.0, height=40.0)
            bd.Cylinder(radius=1.05, height=42.0, mode=bd.Mode.SUBTRACT)
    ptfe_tube = ptfe_bp.part
    ptfe_tube.label = "ptfe_tube_to_mmu3"
    ptfe_tube.color = bd.Color(0.96, 0.96, 0.98)

    return [spool, fil_roll, strand, ptfe_tube]


def make_external_m3_screws() -> bd.Part:
    """External sidewall M3 button-head screws + sealing washers seated on the calipered outer bin walls."""
    xc = p.AXLE_X
    with bd.BuildPart() as bp:
        for y_sign in (-1, 1):
            top_dx = 6.0 if y_sign == -1 else -6.0
            for dx, zh in [(-17.5, 126.0), (17.5, 126.0), (top_dx, 137.5)]:
                # Outer bin wall is ~2.03mm outside inner wall Y(X, Z)
                y_in = p.WALL_CENTER_Y + p.WALL_DRAFT_DX * dx + p.WALL_DRAFT_DZ * (zh - p.AXLE_HEIGHT_Z)
                yw = y_sign * (y_in + 2.75)
                with bd.Locations((xc + dx, yw, zh)):
                    bd.Cylinder(radius=3.5, height=1.0, rotation=(90.0, 0.0, 0.0))
                with bd.Locations((xc + dx, yw + y_sign * 1.3, zh)):
                    bd.Cylinder(radius=2.7, height=1.8, rotation=(90.0, 0.0, 0.0))
    part = bp.part
    part.label = "m3_mounting_screws"
    part.color = bd.Color(0.74, 0.77, 0.82)
    return part


def build_live_assembly_children() -> list[bd.Part]:
    ptfe_in = bd.Pos(p.PTFE_PORT_X, 0.0, 2.0) * m_ptfe.make_base_cradle()
    ptfe_in.label = "lid_ptfe_bulkhead_inner"
    ptfe_in.color = bd.Color(0.22, 0.26, 0.32)

    ptfe_out = bd.Pos(p.PTFE_PORT_X, 0.0, -9.0) * m_ptfe.make_lid_ptfe_bulkhead_outer()
    ptfe_out.label = "lid_ptfe_bulkhead_outer"
    ptfe_out.color = bd.Color(0.28, 0.32, 0.38)

    puck_left = m_arm_l.make_spool_arm_left()
    puck_right = m_arm_r.make_spool_arm_right()

    axle_xform = bd.Pos(p.AXLE_X, 0.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)
    hub_xform = axle_xform * bd.Pos(0.0, 0.0, 0.70)

    def place(xf: bd.Location, part: bd.Part, label: str) -> bd.Part:
        c = part.color
        out = xf * part
        out.label = label
        out.color = c
        return out

    with bd.BuildPart() as kpin_bp:
        bd.Cylinder(radius=1.50, height=12.00)
    kpin = kpin_bp.part
    kpin.color = bd.Color(0.75, 0.78, 0.83)

    return [
        ptfe_in,
        ptfe_out,
        puck_left,
        puck_right,
        place(bd.Pos(p.AXLE_X - 1.80, -46.85, 116.70) * bd.Rot(90.0, 0.0, 0.0), m_nut.make_m3_thumbwheel(), "m3_thumbwheel:keeper_left"),
        place(bd.Pos(p.AXLE_X - 1.80, -40.20, 116.70) * bd.Rot(90.0, 0.0, 0.0), kpin, "m3_bolt_16mm:keeper_left"),
        place(bd.Pos(p.AXLE_X - 4.20, 46.85, 115.25) * bd.Rot(-90.0, 0.0, 0.0), m_nut.make_m3_thumbwheel(), "m3_thumbwheel:keeper_right"),
        place(bd.Pos(p.AXLE_X - 4.20, 40.20, 115.25) * bd.Rot(90.0, 0.0, 0.0), kpin, "m3_bolt_16mm:keeper_right"),
        place(axle_xform, m_axle.make_axle_shaft(), "threaded_rod_5_16_18"),
        place(axle_xform * bd.Pos(0.0, 0.0, -34.70) * bd.Rot(0.0, 0.0, 30.0), m_nut_lock.make_shaft_collar(), "hex_nut_5_16_18:trunnion_lock"),
        place(hub_xform * bd.Pos(0.0, 0.0, -21.35), m_nut_lock.make_shaft_collar(), "hex_nut_5_16_18:spring_lock"),
        place(hub_xform * bd.Pos(0.0, 0.0, -9.775), m_pvc.make_pvc_pipe(), "pvc_pipe_1_5in_sch40"),
        place(hub_xform * bd.Pos(0.0, 0.0, -28.00), m_plug.make_pvc_bearing_plug(), "pvc_bearing_plug"),
        place(hub_xform * bd.Pos(0.0, 0.0, -28.25), m_brg.make_bearing_608(), "bearing_608:right"),
        place(hub_xform * bd.Pos(0.0, 0.0, 28.25), m_brg.make_bearing_608(), "bearing_608:left"),
        place(hub_xform * bd.Pos(0.0, 0.0, -19.70), m_petg.make_petg_spring_stage1(), "petg_spring_stage1"),
        place(hub_xform * bd.Pos(0.0, 0.0, -11.35), m_petg.make_petg_spring_stage2(), "petg_spring_stage2"),
        place(hub_xform * bd.Pos(0.0, 0.0, -3.20), m_petg.make_petg_spring_stage3(), "petg_spring_stage3"),
        place(hub_xform * bd.Pos(0.0, 0.0, 4.95), m_petg.make_petg_spring_stage4(), "petg_spring_stage4"),
        place(hub_xform * bd.Pos(0.0, 0.0, 10.35), m_petg.make_clutch_drive_disc(), "clutch_drive_disc"),
        place(hub_xform * bd.Pos(0.0, 0.0, 17.50), m_clutch.make_torsion_spring(), "clutch_ring"),
        place(hub_xform * bd.Pos(0.0, 0.0, 19.225), m_drum.make_rewinder_drum(), "pvc_cap_fixed_clutch"),
        place(hub_xform * bd.Pos(0.0, 0.0, -21.00), m_nut.make_spool_nut(), "spool_cone_clamp"),
        place(hub_xform * bd.Pos(12.6, 32.4, -26.00) * bd.Rot(0.0, 90.0, 0.0), m_nut.make_m3_thumbwheel(), "m3_thumbwheel"),
    ]


def build_section_cutaway(assy: bd.Compound) -> bd.Compound:
    cut_labels = {
        "pvc_pipe_1_5in_sch40",
        "pvc_cap_fixed_clutch",
        "spool_cone_clamp",
        "pvc_bearing_plug",
        "lid_ptfe_bulkhead_inner",
        "lid_ptfe_bulkhead_outer",
    }
    with bd.BuildPart() as cut_hub_bp:
        with bd.Locations((p.AXLE_X - 30.0, 0.0, 155.0)):
            bd.Box(70.0, 95.0, 66.0)
    cut_hub_box = cut_hub_bp.part

    with bd.BuildPart() as cut_ptfe_bp:
        with bd.Locations((p.PTFE_PORT_X, -15.0, 0.0)):
            bd.Box(40.0, 30.0, 30.0)
    cut_ptfe_box = cut_ptfe_bp.part

    out_children = []
    for child in assy.children:
        lbl = child.label or ""
        if lbl in cut_labels:
            cut_tool = cut_ptfe_box if "ptfe" in lbl else cut_hub_box
            raw = child - cut_tool
            sols = list(raw.solids()) if raw is not None else []
            for k, sol in enumerate(sols):
                sol.label = lbl if len(sols) == 1 else f"{lbl}_{k}"
                sol.color = child.color
                out_children.append(sol)
        else:
            out_children.append(child)
    return bd.Compound(children=out_children, label="drybox_cutaway_section")


def build_exploded_view(assy: bd.Compound) -> bd.Compound:
    offsets_y = {
        "trunnion_puck_left": -95.0,
        "m3_thumbwheel:keeper_left": -118.0,
        "m3_bolt_16mm:keeper_left": -108.0,
        "bearing_608:left": -58.0,
        "pvc_cap_fixed_clutch": -42.0,
        "clutch_ring": -18.0,
        "clutch_drive_disc": -4.0,
        "petg_spring_stage4": 8.0,
        "petg_spring_stage3": 20.0,
        "petg_spring_stage2": 32.0,
        "petg_spring_stage1": 44.0,
        "hex_nut_5_16_18:spring_lock": 56.0,
        "pvc_pipe_1_5in_sch40": 75.0,
        "spool_cone_clamp": 92.0,
        "m3_thumbwheel": 92.0,
        "pvc_bearing_plug": 112.0,
        "bearing_608:right": 124.0,
        "hex_nut_5_16_18:trunnion_lock": 136.0,
        "trunnion_puck_right": 156.0,
        "m3_bolt_16mm:keeper_right": 170.0,
        "m3_thumbwheel:keeper_right": 182.0,
        "threaded_rod_5_16_18": 35.0,
    }
    offsets_z = {"lid_ptfe_bulkhead_inner": 10.0, "lid_ptfe_bulkhead_outer": -10.0}
    out_children = []
    for child in assy.children:
        lbl = child.label or ""
        moved = bd.Pos(0.0, offsets_y.get(lbl, 0.0), offsets_z.get(lbl, 0.0)) * child
        moved.label = lbl
        moved.color = child.color
        out_children.append(moved)
    return bd.Compound(children=out_children, label="drybox_exploded_view")


def main() -> None:
    full_intact = bd.Compound(
        children=[*load_calipered_container(cutaway_front=False), make_external_m3_screws(), *make_spool_and_filament(), *build_live_assembly_children()],
        label="full_drybox_intact",
    )
    bd.export_step(full_intact, str(STEP_DIR / "full_drybox_intact.step"))
    print("wrote STEP/full_drybox_intact.step")

    full_windowed = bd.Compound(
        children=[*load_calipered_container(cutaway_front=True), make_external_m3_screws(), *make_spool_and_filament(), *build_live_assembly_children()],
        label="full_drybox_with_box_and_spool",
    )
    bd.export_step(full_windowed, str(STEP_DIR / "full_drybox_with_box_and_spool.step"))
    print("wrote STEP/full_drybox_with_box_and_spool.step")

    cutaway = build_section_cutaway(bd.Compound(children=build_live_assembly_children()))
    bd.export_step(cutaway, str(STEP_DIR / "drybox_cutaway_section.step"))
    print("wrote STEP/drybox_cutaway_section.step")

    exploded = build_exploded_view(bd.Compound(children=build_live_assembly_children()))
    bd.export_step(exploded, str(STEP_DIR / "drybox_exploded_view.step"))
    print("wrote STEP/drybox_exploded_view.step")


if __name__ == "__main__":
    main()
