"""Parametric Spring, Clutch, Creep, and Spool-Slip Optimizer for v8 Right-Side-Up Drybox Rewinder.

Validates:
  1. 4-Stage In-Drum PETG Spiral Spring (fresh & after 30-day viscoelastic creep)
  2. McMaster 9271K635 x2 Steel Backup (with matched clutch torque)
  3. Harbor Freight / Home Depot 6 ft Keychain Tape Measure Flat Steel Clock Spring ($2.49 local option)
  4. Both Cold-Start (first 650mm pull) and Steady-State (pre-wound to clutch) MMU3 450mm unload cycles
  5. Spool-to-Hub interface friction (axial cone clamp vs. rubber O-ring slip-on hub vs. bottom rollers)
"""

from __future__ import annotations
import json
import math
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from spring_mechanics import (
    PlanarSpiralSpec,
    HelicalTorsionSpec,
    PETG,
    MUSIC_WIRE,
    MCMASTER_9271K635_SERIES,
)
from spool_dynamics import ArchitectureConfig, SPOOL_MATRIX, simulate_mmu3_cycle

ROOT = Path(__file__).resolve().parent.parent
RENDERS = ROOT / "renders"
SIM_OUT = ROOT / "sim"


@dataclass(frozen=True)
class ClockSpringSpec:
    """Flat spring-steel spiral clock spring (e.g., Harbor Freight Bauer #56197 6ft keychain tape measure)."""
    name: str
    t_mm: float = 0.13         # Spring steel strip thickness (mm)
    b_mm: float = 12.0         # Strip width (mm, 1/2" tape spring or trimmed)
    length_mm: float = 1200.0  # Active spring length inside 34mm housing
    base_torque_nmm: float = 85.0    # Pre-wound residual torque at rest (N*mm)
    slope_nmm_per_turn: float = 10.0 # Mild linear rise per turn (N*mm/turn)
    max_turns: float = 5.0

    @property
    def k_equiv_nmm_per_rad(self) -> float:
        return self.slope_nmm_per_turn / (2.0 * math.pi)


# Optimized v8 4-Stage In-Drum PETG Spiral Spring (fits inside Ø43.0mm drum chamber -> 41.6mm spring OD)
# - 4 stages x 7.5 mm = 30.0 mm + 3x0.6mm gaps = 31.8 mm + 11.5 mm clutch = 43.3 mm inside 45.0 mm chamber!
# - r_in = 8.4 mm, r_out = 19.6 mm (11.2 mm radial band), N = 2.60 free turns -> pitch = 4.31 mm!
# - Blade t = 1.65 mm -> 2.66 mm HUGE radial air gap between coils -> ZERO coil binding even at 3.5 spool turns!
V8_PETG_4STAGE = PlanarSpiralSpec(
    name="v8 PETG 4-Stage In-Drum (OD 41.6mm, t=1.65mm, b=6.2mm)",
    material=PETG,
    r_inner_mm=8.40,
    r_outer_mm=19.60,
    turns_free=2.60,
    blade_t_mm=1.65,
    blade_b_mm=6.20,
    n_stages_series=4,
    gear_ratio_to_spool=1.0,
)

# Final v8.0 Pareto-Optimal 4-Stage PETG Spiral Spring (built in src/petg_spring.py)
# - Fits inside Ø41.8mm drum chamber (40.1mm spring OD, r_in_avg=7.65mm, r_out=18.80mm)
# - N=2.25 free turns, t=1.70mm, b=6.60mm -> 3.26mm coil air gap, k_pack = 7.57 N*mm/rad (47.6 N*mm/turn)
# - At Tc = 120 N*mm clutch slip (2.52 spool turns): strain = 1.80% (78.8% yield), bind_margin = +0.06 t/stg!
V8_PETG_4STAGE_HD = PlanarSpiralSpec(
    name="v8.0 PETG 4-Stage Pareto-Opt (OD 40.1mm, N=2.25, t=1.70mm, b=6.6mm)",
    material=PETG,
    r_inner_mm=7.65,
    r_outer_mm=18.80,
    turns_free=2.25,
    blade_t_mm=1.70,
    blade_b_mm=6.60,
    n_stages_series=4,
    gear_ratio_to_spool=1.0,
)


def audit_v8_springs() -> dict:
    print("=" * 92)
    print("V8 OPTIMIZED SPRING PACK AUDIT (Strain, Yield %, Torque, Coil-Bind Margin)")
    print("=" * 92)
    out = {}
    for sp in (V8_PETG_4STAGE, V8_PETG_4STAGE_HD, MCMASTER_9271K635_SERIES):
        print(f"\n[{sp.name}]")
        sp_data = {}
        for turns in (1.5, 2.0, 2.5, 3.0, 3.5):
            r_fresh = sp.evaluate_spool_turns(turns, creep_factor=1.0)
            r_30d = sp.evaluate_spool_turns(turns, creep_factor=sp.material.creep_30d_retain)
            sp_data[f"{turns:.1f}t"] = {"fresh": r_fresh, "creep_30d": r_30d}
            print(
                f"  {turns:3.1f} turns | strain={r_fresh['max_strain_pct']:5.2f}% ({r_fresh['yield_utilization_pct']:5.1f}% yld) "
                f"| T_fresh={r_fresh['torque_spool_nmm']:6.1f} N*mm | T_30d={r_30d['torque_spool_nmm']:6.1f} N*mm "
                f"| bind_margin={r_fresh['coil_bind_margin_turns']:+.2f} t/stg"
            )
        out[sp.name] = sp_data
    return out


def simulate_steady_and_cold(
    arch: ArchitectureConfig,
    spool,
    ptfe_drag_n: float,
    steady_state: bool,
):
    """Run MMU3 450mm unload either from cold start (650mm pull) or steady-state (already wound to clutch)."""
    extrude_mm = 2200.0 if steady_state else 650.0
    return simulate_mmu3_cycle(arch, spool, ptfe_drag_n=ptfe_drag_n, extrude_mm=extrude_mm, unload_mm=450.0)


def audit_hub_spool_grip() -> dict:
    """Compare spool-to-hub torque transmission (positive cone clamp vs. slip-on O-ring hub vs. rollers)."""
    print("\n" + "=" * 92)
    print("SPOOL-TO-HUB & ROLLER TRACTION / SLIP AUDIT (at T_clutch = 135 N*mm)")
    print("=" * 92)
    t_req = 135.0  # N*mm peak clutch torque
    results = {}

    # 1. Conical Threaded Hub Clamp (e.g., 35-deg half-angle interleaving cones, bore radius r_bore = 27mm)
    #    Modest hand-tightening axial force F_ax = 12 N (only ~1.2 kgf finger twist!)
    #    Normal force on cone face N = F_ax / sin(theta_cone), effective radius ~ 27 mm
    theta_cone = math.radians(32.0)
    r_cone = 27.0
    for mat, mu in [("Slick Plastic Bore (mu=0.18)", 0.18), ("Cardboard Bore (mu=0.25)", 0.25), ("Cones w/ Silicone Strip (mu=0.55)", 0.55)]:
        for f_ax in (8.0, 15.0):
            n_cone = f_ax / math.sin(theta_cone)
            # Both left & right cones engage -> 2 friction interfaces sharing normal load (total N = 2 * F_ax / sin(theta) across both sides? Wait: axial equilibrium on each side is F_ax -> N_side = F_ax / sin(theta), so BOTH cones contribute!)
            t_cap = 2.0 * mu * (f_ax / math.sin(theta_cone)) * r_cone
            sf = t_cap / t_req
            print(f"  Conical Hub Clamp | {mat:35s} | F_hand={f_ax:4.0f} N -> T_slip={t_cap:6.1f} N*mm (SF={sf:.2f}x)")
            results[f"cone_{mat}_{int(f_ax)}N"] = {"t_slip_nmm": t_cap, "safety_factor": sf}

    # 2. Quick-Drop Rubber/TPU Interference Grip Hub (no nut, radial pinch force ~ 10 N on 26mm bore)
    for mat, mu in [("Slick Plastic on TPU Fingers (mu=0.50)", 0.50), ("Cardboard on TPU Fingers (mu=0.45)", 0.45)]:
        t_cap = mu * 12.0 * 26.0
        print(f"  Nut-Free Grip Hub | {mat:35s} | F_rad =  12 N -> T_slip={t_cap:6.1f} N*mm (SF={t_cap/t_req:.2f}x)")
        results[f"nutfree_{mat}"] = {"t_slip_nmm": t_cap, "safety_factor": t_cap / t_req}

    # 3. Bottom Roller Rewinder on Empty Cardboard (0.21 kg, W=2.06N, alpha=26 deg, 1 driven roller)
    w_empty = 0.21 * 9.81
    n_one = w_empty / (2.0 * math.cos(math.radians(26.0)))
    for label, mu, n_drv in [
        ("1-Roller Bare PETG (Empty Cardb)", 0.24, n_one),
        ("1-Roller Silicone O-Ring (Empty Cardb)", 0.52, n_one),
        ("2-Roller Linked Silicone (Empty Cardb)", 0.52, 2.0 * n_one),
    ]:
        t_cap = mu * n_drv * 100.0
        print(f"  Bottom Roller     | {label:35s} | N_drv ={n_drv:4.2f} N -> T_slip={t_cap:6.1f} N*mm (SF={t_cap/t_req:.2f}x)")
        results[f"roller_{label}"] = {"t_slip_nmm": t_cap, "safety_factor": t_cap / t_req}
    return results


def main() -> None:
    sp_rep = audit_v8_springs()
    grip_rep = audit_hub_spool_grip()

    # Build final v8 candidate architectures (with calibrated clutch & preload!)
    v8_archs = [
        ArchitectureConfig(
            name="v8.0 Hub: PETG 4-Stage Opt (Fresh, Tc=120 N*mm)",
            arch_type="hub",
            k_spring_spool_nmm_per_rad=V8_PETG_4STAGE_HD.k_pack_nmm_per_rad,
            preload_turns_spool=0.50,
            clutch_slip_spool_nmm=120.0,
            bearing_drag_nmm=3.0,
            creep_factor=1.0,
        ),
        ArchitectureConfig(
            name="v8.0 Hub: PETG 4-Stage Opt (30d Creep, Tc=120 N*mm)",
            arch_type="hub",
            k_spring_spool_nmm_per_rad=V8_PETG_4STAGE_HD.k_pack_nmm_per_rad,
            preload_turns_spool=0.50,
            clutch_slip_spool_nmm=120.0,
            bearing_drag_nmm=3.0,
            creep_factor=PETG.creep_30d_retain,
        ),
        ArchitectureConfig(
            name="v8 Hub: McMaster 9271K635 x2 Steel (Tuned 160 N*mm)",
            arch_type="hub",
            k_spring_spool_nmm_per_rad=MCMASTER_9271K635_SERIES.k_pack_nmm_per_rad,
            preload_turns_spool=0.40,
            clutch_slip_spool_nmm=160.0,
            bearing_drag_nmm=3.0,
            creep_factor=1.0,
        ),
        ArchitectureConfig(
            name="v8 Hub: 6ft Tape Measure Clock Spring ($2.49 Local)",
            arch_type="hub",
            # Flat-torque clock spring modeled as low rate (2.2 N*mm/rad) with high preload (7.0 turns -> ~97 N*mm floor)
            k_spring_spool_nmm_per_rad=2.2,
            preload_turns_spool=7.0,
            clutch_slip_spool_nmm=130.0,
            bearing_drag_nmm=3.0,
            creep_factor=1.0,
        ),
        ArchitectureConfig(
            name="Roller Ref: 2-Driven Silicone Low-Exit (Steady)",
            arch_type="roller",
            roller_r_mm=15.0,
            roller_spacing_mm=86.0,
            driven_rollers=2,
            tire_type="silicone",
            exit_angle_deg=-15.0,
            gear_efficiency=0.78,
            k_spring_spool_nmm_per_rad=V8_PETG_4STAGE_HD.k_pack_nmm_per_rad,
            preload_turns_spool=1.00,
            clutch_slip_spool_nmm=142.0,
            bearing_drag_nmm=7.0,
        ),
    ]

    print("\n" + "=" * 92)
    print("V8 OPTIMIZED MMU3 450mm UNLOAD VERIFICATION (STEADY-STATE & COLD-START)")
    print("=" * 92)

    matrix_results = {}
    for mode_label, steady in [("Steady-State (0.55N PTFE)", True), ("Steady-State (0.85N PTFE)", True), ("Cold-Start 1st Pull (0.55N PTFE)", False)]:
        drag = 0.85 if "0.85N" in mode_label else 0.55
        print(f"\n--- {mode_label} ---")
        mode_list = []
        for a in v8_archs:
            passes = 0
            fails = []
            max_pull = 0.0
            max_slack = 0.0
            for s in SPOOL_MATRIX:
                r = simulate_steady_and_cold(a, s, ptfe_drag_n=drag, steady_state=steady)
                mode_list.append(r)
                max_pull = max(max_pull, r.max_extruder_pull_n)
                max_slack = max(max_slack, r.slack_remaining_mm)
                if r.passed:
                    passes += 1
                else:
                    fails.append(f"{s.name}: {', '.join(r.failure_reasons)}")
            print(f"  {a.name:52s} => {passes}/{len(SPOOL_MATRIX)} PASS | max_slack={max_slack:5.1f}mm | max_pull={max_pull:.2f}N")
            for f in fails:
                print(f"      FAIL: {f}")
        matrix_results[mode_label] = mode_list

    # Generate final v8 optimization validation figure
    fig, axes = plt.subplots(1, 3, figsize=(17.5, 5.8), sharey=True)
    spool_labels = [s.name for s in SPOOL_MATRIX]
    arch_short = [
        "v8 PETG 4-Stg\n(Fresh)",
        "v8 PETG 4-Stg\n(30d Creep)",
        "v8 McMaster\nSteel Backup",
        "v8 Tape Meas.\nClock Spring",
        "Roller Ref\n(2-Drv Silic.)",
    ]
    for ax, (mode_label, res_list) in zip(axes, matrix_results.items()):
        mat_pass = np.zeros((len(SPOOL_MATRIX), len(v8_archs)), dtype=bool)
        mat_slack = np.zeros((len(SPOOL_MATRIX), len(v8_archs)))
        annot = [["" for _ in v8_archs] for _ in SPOOL_MATRIX]
        for r in res_list:
            si = [s.name for s in SPOOL_MATRIX].index(r.spool_name)
            ai = [a.name for a in v8_archs].index(r.arch_name)
            mat_pass[si, ai] = r.passed
            mat_slack[si, ai] = r.slack_remaining_mm
            if r.passed:
                annot[si][ai] = f"PASS\n0mm\n({r.max_extruder_pull_n:.1f}N)"
            else:
                tag = r.failure_reasons[0].split("(")[0].replace("SLACK=", "SLK ")
                annot[si][ai] = f"FAIL\n{tag}\n{r.slack_remaining_mm:.0f}mm"

        cval = np.where(mat_pass, 0.12, np.clip(0.55 + mat_slack / 600.0, 0.55, 1.0))
        ax.imshow(cval, cmap="RdYlGn_r", vmin=0.0, vmax=1.0, aspect="auto")
        for si in range(len(SPOOL_MATRIX)):
            for ai in range(len(v8_archs)):
                ax.text(ai, si, annot[si][ai], ha="center", va="center", fontsize=8.0, fontweight="bold", color=("black" if mat_pass[si, ai] else "white"))
        ax.set_xticks(range(len(v8_archs)))
        ax.set_xticklabels(arch_short, fontsize=8.2)
        ax.set_yticks(range(len(SPOOL_MATRIX)))
        ax.set_yticklabels(spool_labels, fontsize=8.8)
        ax.set_title(mode_label, fontsize=10.5, fontweight="bold")

    fig.suptitle("v8 Optimized Rewinder Validation: 4-Stage PETG vs. Steel Backup vs. Clock Spring vs. Best-Case Roller", fontsize=13, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(RENDERS / "sim_v8_optimized_validation.png", dpi=160)
    plt.close(fig)

    (SIM_OUT / "v8_optimization_results.json").write_text(
        json.dumps({"springs": sp_rep, "grip": grip_rep}, indent=2), encoding="utf-8"
    )
    print(f"\nSaved v8 validation plot to {RENDERS / 'sim_v8_optimized_validation.png'}")


if __name__ == "__main__":
    main()
