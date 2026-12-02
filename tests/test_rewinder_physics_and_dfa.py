"""Deterministic physics simulation, DFA poka-yoke, and artifact integrity tests (zero mocks)."""

from __future__ import annotations
import math
import struct
from pathlib import Path
import pytest

from lib import params as p
from sim.spring_mechanics import PETG, PlanarSpiralSpec
from sim.spool_dynamics import ArchitectureConfig, SPOOL_MATRIX, simulate_mmu3_cycle

ROOT = Path(__file__).resolve().parent.parent


def build_v95_spring_spec() -> PlanarSpiralSpec:
    return PlanarSpiralSpec(
        name="v0.9.5 PVC-Bore 4-Stage PETG",
        material=PETG,
        r_inner_mm=7.44,
        r_outer_mm=18.30,
        turns_free=p.PETG_SPRING_TURNS,
        blade_t_mm=p.PETG_SPRING_BLADE_T,
        blade_b_mm=p.PETG_SPRING_BLADE_H,
        n_stages_series=4,
        gear_ratio_to_spool=1.0,
    )


def test_spring_pack_stiffness_and_yield_safety_margin() -> None:
    spec = build_v95_spring_spec()
    assert 6.5 <= spec.k_pack_nmm_per_rad <= 9.0
    assert spec.radial_air_gap_mm >= 2.8

    slip_turns = 120.0 / (spec.k_pack_nmm_per_rad * 2.0 * math.pi)
    metrics = spec.evaluate_spool_turns(slip_turns)
    assert metrics["stress_mpa"] < PETG.yield_stress_mpa * 0.85
    assert metrics["coil_bind_margin_turns"] > 0.04
    assert metrics["coil_bind_margin_turns"] * spec.n_stages_series > 0.20


@pytest.mark.parametrize("spool_idx", range(len(SPOOL_MATRIX)))
def test_mmu3_450mm_retraction_across_all_8_spools(spool_idx: int) -> None:
    spec = build_v95_spring_spec()
    arch = ArchitectureConfig(
        name="v0.9.5 Center-Hub PVC Rewinder",
        arch_type="hub",
        k_spring_spool_nmm_per_rad=spec.k_at_spool_nmm_per_rad,
        preload_turns_spool=1.00,
        clutch_slip_spool_nmm=120.0,
        bearing_drag_nmm=3.0,
        creep_factor=1.0,
    )
    res = simulate_mmu3_cycle(
        arch,
        SPOOL_MATRIX[spool_idx],
        ptfe_drag_n=0.55,
        extrude_mm=2200.0,
        unload_mm=450.0,
    )
    assert res.passed, f"{SPOOL_MATRIX[spool_idx].name} failed: {res.failure_reasons}"
    assert res.slack_remaining_mm <= 5.0
    assert res.max_extruder_pull_n < 3.8
    assert res.rewind_torque_margin > 1.25


def test_mmu3_retraction_under_30_day_viscoelastic_creep_disturbance() -> None:
    spec = build_v95_spring_spec()
    arch_crept = ArchitectureConfig(
        name="v0.9.5 Center-Hub (30-Day Creep)",
        arch_type="hub",
        k_spring_spool_nmm_per_rad=spec.k_at_spool_nmm_per_rad,
        preload_turns_spool=1.00,
        clutch_slip_spool_nmm=120.0,
        bearing_drag_nmm=3.0,
        creep_factor=PETG.creep_30d_retain,
    )
    res = simulate_mmu3_cycle(
        arch_crept,
        SPOOL_MATRIX[0],
        ptfe_drag_n=0.55,
        extrude_mm=2200.0,
        unload_mm=450.0,
    )
    assert res.passed, f"30-day creep disturbance failed: {res.failure_reasons}"
    assert res.slack_remaining_mm <= 8.0


def test_dfa_poka_yoke_dimensional_invariants() -> None:
    outer_wall_remaining = p.WALL_CENTER_Y - (p.AXLE_PIN_LEN / 2.0)
    assert outer_wall_remaining >= 3.80

    left_u_slot_w = 8.36
    right_hex_slot_w = 13.10
    assert p.AXLE_PIN_DIA < left_u_slot_w < p.HEX_NUT_AF < right_hex_slot_w
    assert (p.HEX_NUT_AF - left_u_slot_w) >= 4.0

    radial_clearance = (p.PVC_INNER_DIA / 2.0) - p.PETG_SPRING_OUTER_R
    assert radial_clearance >= 0.65

    assert (p.AXLE_HEIGHT_Z - 102.5) >= 18.0
    assert (p.AXLE_HEIGHT_Z + 102.5) <= 230.0


def test_exported_glb_3mf_and_bgcode_artifacts_valid() -> None:
    for glb_name in (
        "full_drybox_windowed.glb",
        "rewinder_assembly.glb",
        "cutaway_section.glb",
        "plate1_complete_drybox.glb",
        "plate2_drill_jigs.glb",
    ):
        glb_path = ROOT / "docs" / "public" / "models" / glb_name
        assert glb_path.is_file(), f"Missing WebGL model: {glb_name}"
        header = glb_path.read_bytes()[:12]
        magic, version, total_len = struct.unpack("<III", header)
        assert magic == 0x46546C67
        assert version == 2
        assert total_len == glb_path.stat().st_size

    for rel in (
        "3MF/plate1_complete_drybox_v9.3mf",
        "3MF/plate2_reusable_drill_jigs.3mf",
        "GCODE/plate1_complete_drybox_v9_mk35_is.bgcode",
        "GCODE/plate2_reusable_drill_jigs_mk35_is.bgcode",
        "STEP/drybox_rewinder_assembly.step",
        "STEP/full_drybox_with_box_and_spool.step",
        "docs/assembly_assets/step_01_pvc_cut_and_drill.png",
        "docs/assembly_assets/step_02_heatset_inserts_and_thumbwheels.png",
        "docs/assembly_assets/step_03_axle_gauge_and_spring_pack.png",
        "docs/assembly_assets/step_04_pvc_core_closure.png",
        "docs/assembly_assets/step_05_container_drill_and_pucks.png",
        "docs/assembly_assets/step_06_spool_load_and_keeper_lock.png",
        "docs/assembly_assets/gif_01_spring_core_stackup.gif",
        "docs/assembly_assets/gif_02_spool_drop_and_keeper_lock.gif",
    ):
        f_path = ROOT / rel
        assert f_path.is_file(), f"Missing deliverable: {rel}"
        assert f_path.stat().st_size > 10_000


def test_recorded_dfa_audit_report_invariants() -> None:
    import json
    report_path = ROOT / "checks" / "dfa_audit_report.json"
    assert report_path.is_file(), "Missing checks/dfa_audit_report.json"
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["version"] == "0.9.6"
    assert report["summary"]["m3_fastener_skus"] == 2
    assert report["summary"]["total_m3_x_8mm_screws"] == 12
    assert report["summary"]["total_m3_x_12mm_shcs"] == 3
    assert len(report["heatset_iron_clearances"]) == 15
    assert all(item["passed"] and item["clash_mm3"] == 0.0 for item in report["heatset_iron_clearances"])
    for row in report["fastener_stackups"]:
        assert row["engaged_thread_mm"] >= 2.80
        assert row["exit_recess_margin_mm"] >= 0.25
