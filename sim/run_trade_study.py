"""Run full Spring Mechanics + MMU3 Multi-Spool Trade Study and generate engineering plots & JSON report."""

from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from spring_mechanics import (
    V7_PETG_3STAGE,
    V8_PETG_IN_DRUM_OPT,
    V8_PETG_LARGE_SIDE,
    V8_ROLLER_GEARED_PETG,
    MCMASTER_9271K635_SERIES,
    PlanarSpiralSpec,
    PETG,
    PLA,
)
from spool_dynamics import ArchitectureConfig, SPOOL_MATRIX, simulate_mmu3_cycle

ROOT = Path(__file__).resolve().parent.parent
RENDERS = ROOT / "renders"
SIM_OUT = ROOT / "sim"
RENDERS.mkdir(parents=True, exist_ok=True)


def run_spring_audit() -> dict:
    print("=" * 88)
    print("1. SPRING MECHANICS, COIL BINDING & CREEP AUDIT (at 2.0 & 2.5 Spool Turns)")
    print("=" * 88)
    springs = [
        V7_PETG_3STAGE,
        V8_PETG_IN_DRUM_OPT,
        V8_PETG_LARGE_SIDE,
        V8_ROLLER_GEARED_PETG,
        MCMASTER_9271K635_SERIES,
    ]
    report = {}
    for sp in springs:
        r20 = sp.evaluate_spool_turns(2.0, creep_factor=1.0)
        r25 = sp.evaluate_spool_turns(2.5, creep_factor=1.0)
        c30 = sp.material.creep_30d_retain
        r20_30d = sp.evaluate_spool_turns(2.0, creep_factor=c30)
        report[sp.name] = {"at_2.0_turns": r20, "at_2.5_turns": r25, "at_2.0_turns_30d_creep": r20_30d}
        print(f"\n[{sp.name}]")
        print(f"  2.0 turns fresh : strain={r20['max_strain_pct']:5.2f}% ({r20['yield_utilization_pct']:4.0f}% yield), "
              f"T_spool={r20['torque_spool_nmm']:6.1f} N*mm ({r20['torque_spool_inlbf']:.2f} in-lbf), "
              f"bind_margin={r20['coil_bind_margin_turns']:+.2f} turns/stage")
        print(f"  2.5 turns fresh : strain={r25['max_strain_pct']:5.2f}% ({r25['yield_utilization_pct']:4.0f}% yield), "
              f"T_spool={r25['torque_spool_nmm']:6.1f} N*mm ({r25['torque_spool_inlbf']:.2f} in-lbf), "
              f"bind_margin={r25['coil_bind_margin_turns']:+.2f} turns/stage")
        print(f"  2.0 turns 30d   : T_spool={r20_30d['torque_spool_nmm']:6.1f} N*mm (retain={c30*100:.0f}%)")
    return report


def build_architectures() -> list[ArchitectureConfig]:
    # 1. Naive single driven bare-PETG roller + geared spring (top PTFE exit)
    arch_roller_bare = ArchitectureConfig(
        name="1. Roller (1-Driven, Bare PETG, Top Exit)",
        arch_type="roller",
        roller_r_mm=15.0,
        roller_spacing_mm=92.0,
        driven_rollers=1,
        tire_type="bare_petg",
        exit_angle_deg=60.0,
        gear_efficiency=0.82,
        k_spring_spool_nmm_per_rad=V8_ROLLER_GEARED_PETG.k_at_spool_nmm_per_rad,
        preload_turns_spool=0.25,
        clutch_slip_spool_nmm=105.0,
        bearing_drag_nmm=6.0,
    )
    # 2. Single driven Silicone O-ring roller + geared spring (top PTFE exit)
    arch_roller_oring_top = ArchitectureConfig(
        name="2. Roller (1-Driven, Silicone O-Ring, Top Exit)",
        arch_type="roller",
        roller_r_mm=15.0,
        roller_spacing_mm=92.0,
        driven_rollers=1,
        tire_type="silicone",
        exit_angle_deg=60.0,
        gear_efficiency=0.82,
        k_spring_spool_nmm_per_rad=V8_ROLLER_GEARED_PETG.k_at_spool_nmm_per_rad,
        preload_turns_spool=0.25,
        clutch_slip_spool_nmm=105.0,
        bearing_drag_nmm=6.0,
    )
    # 3. Best-Case Linked Dual-Driven Silicone Roller + Low-Exit Guide (pulls spool DOWN onto rollers!)
    arch_roller_dual_low = ArchitectureConfig(
        name="3. Roller (2-Driven Linked, Silicone, Low Exit)",
        arch_type="roller",
        roller_r_mm=15.0,
        roller_spacing_mm=86.0,
        driven_rollers=2,
        tire_type="silicone",
        exit_angle_deg=-15.0,  # Low guide roller pulls slightly downward -> increases traction on pull!
        gear_efficiency=0.78,  # Extra gear link between front & rear rollers
        k_spring_spool_nmm_per_rad=V8_ROLLER_GEARED_PETG.k_at_spool_nmm_per_rad,
        preload_turns_spool=0.25,
        clutch_slip_spool_nmm=105.0,
        bearing_drag_nmm=7.0,
    )
    # 4. Right-Side-Up Rigid Cradle + Quick-Drop Hub Rewinder (v8 PETG 3-stage in-drum, fresh)
    arch_hub_petg_fresh = ArchitectureConfig(
        name="4. Rigid Cradle Hub (v8 PETG 3-Stage, Fresh)",
        arch_type="hub",
        k_spring_spool_nmm_per_rad=V8_PETG_IN_DRUM_OPT.k_pack_nmm_per_rad,
        preload_turns_spool=0.30,
        clutch_slip_spool_nmm=115.0,
        bearing_drag_nmm=3.0,
        creep_factor=1.0,
    )
    # 5. Same v8 Hub after 30 days held wound (PETG creep worst case!)
    arch_hub_petg_30d = ArchitectureConfig(
        name="5. Rigid Cradle Hub (v8 PETG 3-Stage, 30d Creep)",
        arch_type="hub",
        k_spring_spool_nmm_per_rad=V8_PETG_IN_DRUM_OPT.k_pack_nmm_per_rad,
        preload_turns_spool=0.30,
        clutch_slip_spool_nmm=115.0,
        bearing_drag_nmm=3.0,
        creep_factor=PETG.creep_30d_retain,
    )
    # 6. Same v8 Hub with McMaster 9271K635 Steel Backup Springs
    arch_hub_steel = ArchitectureConfig(
        name="6. Rigid Cradle Hub (McMaster 9271K635 Steel)",
        arch_type="hub",
        k_spring_spool_nmm_per_rad=MCMASTER_9271K635_SERIES.k_pack_nmm_per_rad,
        preload_turns_spool=0.25,
        clutch_slip_spool_nmm=130.0,
        bearing_drag_nmm=3.0,
        creep_factor=1.0,
    )
    return [
        arch_roller_bare,
        arch_roller_oring_top,
        arch_roller_dual_low,
        arch_hub_petg_fresh,
        arch_hub_petg_30d,
        arch_hub_steel,
    ]


def plot_trade_study(archs: list[ArchitectureConfig], results_by_drag: dict[float, list]) -> None:
    # --- Figure 1: Pass/Fail & Remaining Slack Heatmap across all 8 Spools x 6 Architectures (at 0.55 N & 0.85 N PTFE drag) ---
    fig, axes = plt.subplots(1, 2, figsize=(15.5, 6.2), sharey=True)
    spool_labels = [s.name for s in SPOOL_MATRIX]
    arch_short = [
        "1. Roller\n(1-Drv Bare\nTop Exit)",
        "2. Roller\n(1-Drv Silic.\nTop Exit)",
        "3. Roller\n(2-Drv Silic.\nLow Exit)",
        "4. Hub v8\n(PETG 3-Stg\nFresh)",
        "5. Hub v8\n(PETG 3-Stg\n30d Creep)",
        "6. Hub v8\n(McMaster\nSteel)",
    ]

    for ax, drag in zip(axes, [0.55, 0.85]):
        res_list = results_by_drag[drag]
        mat_slack = np.zeros((len(SPOOL_MATRIX), len(archs)))
        mat_pass = np.zeros((len(SPOOL_MATRIX), len(archs)), dtype=bool)
        annot = [["" for _ in archs] for _ in SPOOL_MATRIX]
        for r in res_list:
            si = [s.name for s in SPOOL_MATRIX].index(r.spool_name)
            ai = [a.name for a in archs].index(r.arch_name)
            mat_slack[si, ai] = r.slack_remaining_mm
            mat_pass[si, ai] = r.passed
            if r.passed:
                annot[si][ai] = f"PASS\n{r.slack_remaining_mm:.0f}mm\n({r.rewind_torque_margin:.1f}x)"
            else:
                tag = r.failure_reasons[0].split("(")[0].replace("SLACK=", "SLK ")
                annot[si][ai] = f"FAIL\n{tag}\n{r.slack_remaining_mm:.0f}mm"

        # Color by severity (0 = green PASS, >0 = red/amber FAIL)
        color_val = np.where(mat_pass, 0.12, np.clip(0.55 + mat_slack / 600.0, 0.55, 1.0))
        ax.imshow(color_val, cmap="RdYlGn_r", vmin=0.0, vmax=1.0, aspect="auto")
        for si in range(len(SPOOL_MATRIX)):
            for ai in range(len(archs)):
                txt_color = "black" if mat_pass[si, ai] else "white"
                ax.text(ai, si, annot[si][ai], ha="center", va="center", fontsize=8.0, fontweight="bold", color=txt_color)

        ax.set_xticks(range(len(archs)))
        ax.set_xticklabels(arch_short, fontsize=8.5)
        ax.set_yticks(range(len(SPOOL_MATRIX)))
        ax.set_yticklabels(spool_labels, fontsize=9.0)
        ax.set_title(f"MMU3 450mm Unload Test — PTFE Drag = {drag:.2f} N ({drag*102:.0f} gf)", fontsize=11, fontweight="bold")

    fig.suptitle("Wildone 4L Drybox Rewinder Physics Trade Study: Roller vs. Rigid-Cradle Hub (8 Spool Types)", fontsize=13, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(RENDERS / "sim_architecture_matrix.png", dpi=160)
    plt.close(fig)

    # --- Figure 2: Transient MMU3 Unload Curves on Worst-Case Empty Cardboard Spool (0.21kg, 0.55N PTFE) ---
    worst_spool = SPOOL_MATRIX[4]  # Empty Cardboard (0.21kg)
    fig, axes = plt.subplots(3, 1, figsize=(11.5, 9.0), sharex=True)
    colors = ["#d62728", "#ff7f0e", "#9467bd", "#2ca02c", "#17becf", "#1f77b4"]
    for a, col in zip(archs, colors):
        r = simulate_mmu3_cycle(a, worst_spool, ptfe_drag_n=0.55)
        axes[0].plot(r.t, r.slack_mm, label=a.name, color=col, linewidth=2.0)
        axes[1].plot(r.t, r.pull_force_n, label=a.name, color=col, linewidth=1.8)
        axes[2].plot(r.t, r.spring_turns, label=a.name, color=col, linewidth=1.8)

    axes[0].axhline(20.0, color="k", linestyle="--", linewidth=1.0, label="Max Allowable Slack (20 mm)")
    axes[0].set_ylabel("Un-rewound Slack (mm)")
    axes[0].set_title(f"MMU3 Transient Cycle on Worst-Case '{worst_spool.name}' (450mm Unload, 0.55N PTFE Drag)", fontsize=12, fontweight="bold")
    axes[0].legend(loc="upper left", fontsize=8.0, ncol=2)
    axes[0].grid(True, alpha=0.3)

    axes[1].axhline(4.0, color="r", linestyle="--", linewidth=1.0, label="Extruder Drag Caution (4.0 N)")
    axes[1].set_ylabel("Extruder Pull Force (N)")
    axes[1].grid(True, alpha=0.3)

    axes[2].set_ylabel("Stored Spring Turns (spool rev)")
    axes[2].set_xlabel("Time (s)   [0-5s: Extrude 650mm | 5.5-10s: MMU3 Unload 450mm | 10-11.5s: Settle]")
    axes[2].grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(RENDERS / "sim_transient_empty_cardboard.png", dpi=160)
    plt.close(fig)

    # --- Figure 3: Spring Torque & Strain Curves (PETG Fresh vs 30d Creep vs PLA vs McMaster Steel) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))
    turns = np.linspace(0.0, 3.0, 120)
    pla_v8 = PlanarSpiralSpec("v8 PLA 3-Stage (for comparison)", PLA, 8.40, 19.20, 3.2, 1.60, 8.2, 3, 1.0)

    curves = [
        (V7_PETG_3STAGE, 1.0, "v7 PETG 3-Stage (t=1.50mm, Fresh)", "#1f77b4", "-"),
        (V8_PETG_IN_DRUM_OPT, 1.0, "v8 PETG 3-Stage Opt (t=1.60mm, Fresh)", "#2ca02c", "-"),
        (V8_PETG_IN_DRUM_OPT, PETG.creep_30d_retain, "v8 PETG 3-Stage Opt (30d Creep, 72%)", "#2ca02c", "--"),
        (pla_v8, PLA.creep_30d_retain, "v8 PLA 3-Stage (30d Creep, 35%)", "#d62728", ":"),
        (MCMASTER_9271K635_SERIES, 1.0, "McMaster 9271K635 x2 Steel (Backup)", "#111111", "-."),
    ]
    for sp, cf, lbl, col, ls in curves:
        t_vals = [min(130.0, sp.evaluate_spool_turns(x, cf)["torque_spool_nmm"]) for x in turns]
        e_vals = [sp.evaluate_spool_turns(x, 1.0)["max_strain_pct"] for x in turns]
        ax1.plot(turns, t_vals, label=lbl, color=col, linestyle=ls, linewidth=2.0)
        if cf == 1.0:
            ax2.plot(turns, e_vals, label=lbl, color=col, linestyle=ls, linewidth=2.0)

    # Required rewind torque bands (0.55N & 0.85N PTFE on 94mm full spool)
    ax1.axhspan(0.55 * 94.0 + 3.0, 0.85 * 94.0 + 3.0, color="orange", alpha=0.18, label="Full Spool Rewind Req (0.55-0.85N PTFE)")
    ax1.axhline(115.0, color="purple", linestyle="--", linewidth=1.3, label="Calibrated 4-Pawl Clutch Slip (~115 N*mm)")
    ax1.axvline(1.6, color="gray", linestyle=":", linewidth=1.2, label="Empty-Spool MMU3 450mm Min Travel (1.6 turns)")
    ax1.set_xlabel("Spool Wind-Up (Revolutions)")
    ax1.set_ylabel("Rewind Torque at Spool (N*mm)")
    ax1.set_title("Spring Torque vs. Spool Turns (incl. 30-Day Creep)", fontweight="bold")
    ax1.legend(fontsize=7.8, loc="upper left")
    ax1.grid(True, alpha=0.3)

    ax2.axhline(PETG.yield_strain * 100.0, color="#2ca02c", linestyle="--", linewidth=1.3, label="PETG Yield Strain (~2.28%)")
    ax2.axhline(PLA.yield_strain * 100.0, color="#d62728", linestyle=":", linewidth=1.3, label="PLA Yield Strain (~1.67%)")
    ax2.set_xlabel("Spool Wind-Up (Revolutions)")
    ax2.set_ylabel("Peak Bending Strain (%)")
    ax2.set_title("Peak Blade Strain vs. Spool Turns", fontweight="bold")
    ax2.legend(fontsize=8.0, loc="upper left")
    ax2.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(RENDERS / "sim_spring_torque_strain.png", dpi=160)
    plt.close(fig)


def main() -> None:
    spring_rep = run_spring_audit()
    archs = build_architectures()
    results_by_drag: dict[float, list] = {}
    summary = {"springs": spring_rep, "trade_study": {}}

    for drag in (0.55, 0.85):
        print("\n" + "=" * 88)
        print(f"2. MMU3 450mm UNLOAD TRADE STUDY — PTFE DRAG = {drag:.2f} N ({drag*102:.0f} gf)")
        print("=" * 88)
        res_list = []
        arch_scores = {}
        for a in archs:
            passes = 0
            fails = []
            for s in SPOOL_MATRIX:
                r = simulate_mmu3_cycle(a, s, ptfe_drag_n=drag)
                res_list.append(r)
                if r.passed:
                    passes += 1
                else:
                    fails.append(f"{s.name}: {', '.join(r.failure_reasons)}")
            arch_scores[a.name] = {"passed": passes, "total": len(SPOOL_MATRIX), "failures": fails}
            print(f"\n  {a.name:52s} => {passes}/{len(SPOOL_MATRIX)} PASSED")
            for f in fails:
                print(f"      FAIL: {f}")
        results_by_drag[drag] = res_list
        summary["trade_study"][f"ptfe_{drag:.2f}N"] = arch_scores

    plot_trade_study(archs, results_by_drag)
    (SIM_OUT / "trade_study_results.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"\nSaved plots to {RENDERS} and JSON to {SIM_OUT / 'trade_study_results.json'}")


if __name__ == "__main__":
    main()
