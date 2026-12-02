"""Validation & Optimization Suite for v9.0 Upside-Down Through-Wall + 1-1/2" Sch 40 PVC Core Rewinder.

Validates:
  1. PVC-Bore 4-Stage PETG Spiral Spring (OD = 39.20 mm inside 40.64 mm ID 1-1/2" Sch 40 PVC pipe)
  2. Downward Lid PTFE Bulkhead (0.30 N low-drag straight drop) vs. 0.55 N standard vs. 0.85 N worst-case
  3. Fresh & 30-day viscoelastic creep across all 8 spools in SPOOL_MATRIX
  4. Tangential M3 split-collar cone clamping torque on smooth 48.26 mm OD PVC pipe
"""

from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from spring_mechanics import PlanarSpiralSpec, PETG, MCMASTER_9271K635_SERIES
from spool_dynamics import ArchitectureConfig, SPOOL_MATRIX, simulate_mmu3_cycle

ROOT = Path(__file__).resolve().parent.parent
RENDERS = ROOT / "renders"
SIM_OUT = ROOT / "sim"


# v9.0 4-Stage PETG Spiral Spring sized for uncut 1-1/2" Sch 40 PVC ID (40.36-40.90 mm ID -> 39.20 mm spring OD)
V9_PETG_4STAGE_PVC = PlanarSpiralSpec(
    name="v9.0 PVC-Bore PETG 4-Stage (OD 39.2mm, N=2.25, t=1.65mm, b=7.0mm)",
    material=PETG,
    r_inner_mm=7.44,
    r_outer_mm=18.30,
    turns_free=2.25,
    blade_t_mm=1.65,
    blade_b_mm=7.00,
    n_stages_series=4,
    gear_ratio_to_spool=1.0,
)


def audit_pvc_clamp_and_trunnion() -> dict:
    """Verify M3 tangential split-collar clamping torque on smooth 48.26 mm PVC + M3 sidewall shear."""
    t_clutch_nmm = 120.0
    # 1. M3 thumb-screw split collar on 48.26 mm OD PVC (mu_pvc_petg ~ 0.32)
    #    Even gentle finger torque T_thumb = 80 N*mm (0.08 N*m) on M3x0.5 screw gives axial screw force:
    #    F_screw = T / (0.20 * d) = 80 / (0.20 * 3.0) = 133 N!
    #    Band/capstan normal force around split collar ~ 2 * F_screw = 266 N -> T_slip = mu * N * R_pvc
    r_pvc = 24.13
    mu_pvc = 0.32
    f_screw_finger_n = 120.0
    t_collar_slip_nmm = mu_pvc * (2.0 * f_screw_finger_n) * r_pvc
    sf_collar = t_collar_slip_nmm / t_clutch_nmm

    # 2. Spool bore on 32-deg skeletal centering cones at F_axial = 12 N hand push before cinching collar
    theta_cone = math.radians(34.0)
    t_spool_slick_nmm = 2.0 * 0.18 * (12.0 / math.sin(theta_cone)) * 27.0
    sf_spool_bore = t_spool_slick_nmm / t_clutch_nmm

    # 3. Sidewall 3x M3 bolted trunnion puck bearing stress in 1.8 mm polypropylene container wall
    #    Max vertical load per side = (1.25 kg * 9.81 + 3.5 N pull) / 2 = 7.88 N shared across 3x M3 screws (2.63 N/screw)
    wall_t_mm = 1.8
    d_m3_mm = 3.0
    bearing_stress_mpa = (7.88 / 3.0) / (d_m3_mm * wall_t_mm)  # PP yield ~ 28-35 MPa
    sf_wall = 30.0 / bearing_stress_mpa

    rep = {
        "pvc_split_collar_slip_nmm": round(t_collar_slip_nmm, 1),
        "pvc_split_collar_sf": round(sf_collar, 2),
        "spool_cone_slick_slip_nmm": round(t_spool_slick_nmm, 1),
        "spool_cone_slick_sf": round(sf_spool_bore, 2),
        "sidewall_pp_bearing_stress_mpa": round(bearing_stress_mpa, 3),
        "sidewall_pp_sf": round(sf_wall, 1),
    }
    print("=" * 90)
    print("V9.0 PVC SPLIT-COLLAR & SIDEWALL M3 TRUNNION MECHANICAL AUDIT")
    print("=" * 90)
    for k, v in rep.items():
        print(f"  {k:36s}: {v}")
    return rep


def main() -> None:
    mech_rep = audit_pvc_clamp_and_trunnion()

    turns_at_120 = 120.0 / (V9_PETG_4STAGE_PVC.k_pack_nmm_per_rad * 2.0 * math.pi)
    sp_eval_fresh = V9_PETG_4STAGE_PVC.evaluate_spool_turns(turns_at_120, creep_factor=1.0)
    sp_eval_30d = V9_PETG_4STAGE_PVC.evaluate_spool_turns(turns_at_120, creep_factor=PETG.creep_30d_retain)
    print("\n[V9_PETG_4STAGE_PVC @ Tc = 120 N*mm]")
    print(f"  k_pack = {V9_PETG_4STAGE_PVC.k_pack_nmm_per_rad:.3f} N*mm/rad | slip_turns = {turns_at_120:.2f}")
    print(f"  strain = {sp_eval_fresh['max_strain_pct']:.2f}% ({sp_eval_fresh['yield_utilization_pct']:.1f}% PETG yield)")
    print(f"  coil_bind_margin = {sp_eval_fresh['coil_bind_margin_turns']:+.3f} turns/stage")

    archs = [
        ArchitectureConfig(
            name="v9.0 PVC + PETG 4-Stg (Fresh, 1.0t Preload)",
            arch_type="hub",
            k_spring_spool_nmm_per_rad=V9_PETG_4STAGE_PVC.k_pack_nmm_per_rad,
            preload_turns_spool=1.00,
            clutch_slip_spool_nmm=120.0,
            bearing_drag_nmm=3.0,
            creep_factor=1.0,
        ),
        ArchitectureConfig(
            name="v9.0 PVC + PETG 4-Stg (30d Creep, 1.0t Preload)",
            arch_type="hub",
            k_spring_spool_nmm_per_rad=V9_PETG_4STAGE_PVC.k_pack_nmm_per_rad,
            preload_turns_spool=1.00,
            clutch_slip_spool_nmm=120.0,
            bearing_drag_nmm=3.0,
            creep_factor=PETG.creep_30d_retain,
        ),
        ArchitectureConfig(
            name="v9.0 PVC + PETG 4-Stg (30d Creep, 0.5t Min Preload)",
            arch_type="hub",
            k_spring_spool_nmm_per_rad=V9_PETG_4STAGE_PVC.k_pack_nmm_per_rad,
            preload_turns_spool=0.50,
            clutch_slip_spool_nmm=120.0,
            bearing_drag_nmm=3.0,
            creep_factor=PETG.creep_30d_retain,
        ),
    ]

    scenarios = [
        ("Downward Lid PTFE (0.30N, Steady)", 0.30, 2200.0),
        ("Standard PTFE (0.55N, Steady)", 0.55, 2200.0),
        ("High-Drag Buffer (0.85N, Steady)", 0.85, 2200.0),
        ("Cold-Start 1st Pull (0.35N Lid Port)", 0.35, 650.0),
    ]

    print("\n" + "=" * 90)
    print("V9.0 MMU3 450mm REWIND SIMULATION MATRIX (8 SPOOLS x 4 SCENARIOS)")
    print("=" * 90)
    summary = {}
    fig, axes = plt.subplots(1, 4, figsize=(18.5, 5.5), sharey=True)
    short_names = ["v9 Fresh\n(1.0t)", "v9 30d Creep\n(1.0t)", "v9 30d Creep\n(0.5t min)"]

    for ax, (sc_label, drag_n, ext_mm) in zip(axes, scenarios):
        print(f"\n--- {sc_label} ---")
        sc_rows = []
        mat_pass = np.zeros((len(SPOOL_MATRIX), len(archs)), dtype=bool)
        annot = [["" for _ in archs] for _ in SPOOL_MATRIX]
        for ai, a in enumerate(archs):
            passes = 0
            max_pull = 0.0
            max_slack = 0.0
            for si, s in enumerate(SPOOL_MATRIX):
                r = simulate_mmu3_cycle(a, s, ptfe_drag_n=drag_n, extrude_mm=ext_mm, unload_mm=450.0)
                mat_pass[si, ai] = r.passed
                max_pull = max(max_pull, r.max_extruder_pull_n)
                max_slack = max(max_slack, r.slack_remaining_mm)
                if r.passed:
                    passes += 1
                    annot[si][ai] = f"PASS\n0mm\n({r.max_extruder_pull_n:.1f}N)"
                else:
                    annot[si][ai] = f"FAIL\n{r.slack_remaining_mm:.0f}mm"
            print(f"  {a.name:50s} => {passes}/{len(SPOOL_MATRIX)} PASS | max_slack={max_slack:5.1f}mm | max_pull={max_pull:.2f}N")
            sc_rows.append({"arch": a.name, "passes": passes, "max_slack_mm": round(max_slack, 1), "max_pull_n": round(max_pull, 2)})
        summary[sc_label] = sc_rows

        cval = np.where(mat_pass, 0.14, 0.85)
        ax.imshow(cval, cmap="RdYlGn_r", vmin=0.0, vmax=1.0, aspect="auto")
        for si in range(len(SPOOL_MATRIX)):
            for ai in range(len(archs)):
                ax.text(ai, si, annot[si][ai], ha="center", va="center", fontsize=8.0, fontweight="bold",
                        color=("black" if mat_pass[si, ai] else "white"))
        ax.set_xticks(range(len(archs)))
        ax.set_xticklabels(short_names, fontsize=8.3)
        ax.set_yticks(range(len(SPOOL_MATRIX)))
        ax.set_yticklabels([s.name for s in SPOOL_MATRIX], fontsize=8.6)
        ax.set_title(sc_label, fontsize=10.0, fontweight="bold")

    fig.suptitle("v9.0 PVC-Core + Sidewall M3 Trunnion + Downward Lid PTFE Rewinder Validation (8 Spools)", fontsize=12.8, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(RENDERS / "sim_v9_pvc_validation.png", dpi=160)
    plt.close(fig)

    out_json = {
        "spring_fresh_at_120nmm": sp_eval_fresh,
        "spring_30d_at_120nmm": sp_eval_30d,
        "mechanical_audit": mech_rep,
        "scenarios": summary,
    }
    (SIM_OUT / "v9_validation_results.json").write_text(json.dumps(out_json, indent=2), encoding="utf-8")
    print(f"\nSaved {RENDERS / 'sim_v9_pvc_validation.png'} and {SIM_OUT / 'v9_validation_results.json'}")


if __name__ == "__main__":
    main()
