"""Coupled Rigid-Body Dynamics Simulator for Wildone 4L Drybox Auto-Rewinder Architectures (MMU3 Load/Unload).

Models:
  1. Roller-driven rewinders (single driven roller vs. linked dual driven rollers, bare PETG vs. silicone O-rings,
     top-exit vs. low-exit PTFE routing) with exact normal-force unloading, Coulomb traction limits, slip, and lift-off.
  2. Center-axle hub rewinders (positive bore/cone engagement with calibrated slipping clutch) across full,
     half-empty, nearly-empty slick plastic, cardboard, ultra-light, and 250g mini spools.
"""

from __future__ import annotations
import math
from dataclasses import dataclass
import numpy as np


G = 9.81  # m/s^2


@dataclass(frozen=True)
class SpoolCase:
    name: str
    mass_kg: float             # Total mass (spool + remaining filament)
    outer_r_mm: float          # Flange outer radius (mm)
    fil_r_mm: float            # Current filament wrap radius (mm)
    width_mm: float            # Spool axial width (mm)
    rim_material: str          # "plastic" or "cardboard"
    mu_bare_petg: float        # Static/kinetic friction coeff against smooth printed PETG roller
    mu_silicone_oring: float   # Friction coeff against 70A nitrile/silicone O-ring tire
    rim_roughness_drag_nmm: float  # Extra rolling irregularity torque on cardboard/dented rims (N*mm)

    @property
    def inertia_kg_m2(self) -> float:
        # Hollow annular cylinder approximation for spool + filament
        r_out = self.outer_r_mm * 1e-3
        r_in = max(0.028, self.fil_r_mm * 1e-3 * 0.7)
        return 0.5 * self.mass_kg * (r_out**2 + r_in**2)


SPOOL_MATRIX: list[SpoolCase] = [
    SpoolCase("Full Plastic (1.20kg)",       1.20, 100.0, 94.0, 66.0, "plastic",   0.18, 0.65, 1.0),
    SpoolCase("Half Plastic (0.70kg)",       0.70, 100.0, 72.0, 66.0, "plastic",   0.18, 0.65, 1.0),
    SpoolCase("Empty Slick Plastic (0.24kg)",0.24, 100.0, 45.0, 66.0, "plastic",   0.16, 0.62, 1.0),
    SpoolCase("Full Cardboard (1.18kg)",     1.18, 100.0, 94.0, 67.0, "cardboard", 0.25, 0.55, 6.0),
    SpoolCase("Empty Cardboard (0.21kg)",    0.21, 100.0, 45.0, 67.0, "cardboard", 0.24, 0.52, 5.0),
    SpoolCase("Ultra-Light Cardb (0.17kg)",  0.17,  97.5, 42.0, 62.0, "cardboard", 0.22, 0.50, 5.5),
    SpoolCase("Mini 250g Spool (0.22kg)",    0.22,  80.0, 40.0, 45.0, "plastic",   0.18, 0.62, 1.0),
    SpoolCase("Wide 205mm Spool (1.25kg)",   1.25, 102.5, 96.0, 70.0, "plastic",   0.18, 0.65, 1.5),
]


@dataclass(frozen=True)
class ArchitectureConfig:
    name: str
    arch_type: str             # "roller" or "hub"
    # Roller parameters (only used when arch_type == "roller")
    roller_r_mm: float = 15.0
    roller_spacing_mm: float = 92.0  # Center-to-center distance between front & rear rollers
    driven_rollers: int = 1          # 1 = single driven roller, 2 = both rollers geared/belted together
    tire_type: str = "silicone"      # "bare_petg" or "silicone"
    exit_angle_deg: float = 60.0     # Filament exit angle above horizontal (+60 = top exit, -20 = low exit)
    gear_efficiency: float = 1.0     # 1.0 for direct hub, ~0.82 for printed gear stage
    # Spring + clutch parameters (reflected at spool for direct comparison, or computed from gear ratio)
    k_spring_spool_nmm_per_rad: float = 7.5   # Effective spring rate reflected at spool (N*mm/rad)
    preload_turns_spool: float = 0.25         # Residual spring preload turns when at rest
    clutch_slip_spool_nmm: float = 110.0      # Clutch slip torque reflected at spool (N*mm)
    bearing_drag_nmm: float = 3.0             # Total bearing seal drag at spool (608RS x2 = ~2.5-4 N*mm; x4 = ~5-7 N*mm)
    creep_factor: float = 1.0                 # 1.0 = fresh, 0.72 = PETG after 30d held wound


@dataclass
class SimResult:
    arch_name: str
    spool_name: str
    ptfe_drag_n: float
    passed: bool
    failure_reasons: list[str]
    max_extruder_pull_n: float
    min_roller_normal_n: float
    slip_fraction_pull: float
    slip_fraction_rewind: float
    rewound_mm: float
    target_rewind_mm: float
    slack_remaining_mm: float
    max_spring_turns_spool: float
    rewind_torque_margin: float  # Available rewind force / required PTFE drag (>1.0 needed)
    # Time-series traces for plotting
    t: np.ndarray
    fil_cmd_mm: np.ndarray
    fil_spool_mm: np.ndarray
    slack_mm: np.ndarray
    pull_force_n: np.ndarray
    spring_turns: np.ndarray
    normal_min_n: np.ndarray
    slip_flag: np.ndarray


def _roller_contact_angle(spool_r_mm: float, roller_r_mm: float, spacing_mm: float) -> float:
    """Half-angle alpha (radians) between vertical and spool-to-roller center line."""
    sin_a = (spacing_mm / 2.0) / (spool_r_mm + roller_r_mm)
    if sin_a >= 0.92:
        return math.asin(0.92)  # Wedged limit
    return math.asin(sin_a)


def simulate_mmu3_cycle(
    arch: ArchitectureConfig,
    spool: SpoolCase,
    ptfe_drag_n: float = 0.55,
    extrude_mm: float = 650.0,
    unload_mm: float = 450.0,
    dt: float = 0.005,
) -> SimResult:
    """Simulate a complete MMU3 extrude + 450mm unload rewind cycle with discrete-time mechanics."""
    # Timeline:
    #   0.0 - 5.0 s: Extruder pulls `extrude_mm` (650 mm @ 130 mm/s) -> winds spring up to clutch slip
    #   5.0 - 5.5 s: Pause / ramming settle
    #   5.5 - 10.0 s: MMU3 unloads `unload_mm` (450 mm @ 100 mm/s) -> spring must rewind slack!
    #  10.0 - 11.5 s: Post-unload settle window (1.5 s)
    t_ext_end = 5.0
    t_pause_end = 5.5
    t_unload_end = 10.0
    t_end = 11.5

    n_steps = int(round(t_end / dt)) + 1
    t_arr = np.linspace(0.0, t_end, n_steps)

    # Commanded filament position (mm pulled out of box)
    fil_cmd = np.zeros(n_steps)
    for i, t in enumerate(t_arr):
        if t <= t_ext_end:
            fil_cmd[i] = extrude_mm * (t / t_ext_end)
        elif t <= t_pause_end:
            fil_cmd[i] = extrude_mm
        elif t <= t_unload_end:
            u = (t - t_pause_end) / (t_unload_end - t_pause_end)
            fil_cmd[i] = extrude_mm - unload_mm * u
        else:
            fil_cmd[i] = extrude_mm - unload_mm

    # State variables
    r_fil = spool.fil_r_mm
    r_out = spool.outer_r_mm
    I_spool = spool.inertia_kg_m2  # kg*m^2
    k_eff = arch.k_spring_spool_nmm_per_rad * arch.creep_factor
    t_clutch = arch.clutch_slip_spool_nmm
    mu = spool.mu_silicone_oring if arch.tire_type == "silicone" else spool.mu_bare_petg

    alpha = _roller_contact_angle(r_out, arch.roller_r_mm, arch.roller_spacing_mm) if arch.arch_type == "roller" else 0.0
    gamma = math.radians(arch.exit_angle_deg)

    # Track spool angle (rad), spool angular velocity (rad/s), and spring wind angle (rad, >= preload)
    phi_spool = 0.0
    omega_spool = 0.0
    theta_spring = arch.preload_turns_spool * 2.0 * math.pi  # rad reflected to spool

    fil_spool = np.zeros(n_steps)
    slack_arr = np.zeros(n_steps)
    pull_arr = np.zeros(n_steps)
    spring_turns_arr = np.zeros(n_steps)
    normal_min_arr = np.zeros(n_steps)
    slip_flag = np.zeros(n_steps)

    slip_steps_pull = 0
    total_steps_pull = 0
    slip_steps_rewind = 0
    total_steps_rewind = 0
    min_normal_n = spool.mass_kg * G
    max_pull_n = 0.0
    max_spring_turns = arch.preload_turns_spool
    wedged_mini = False

    if arch.arch_type == "roller":
        # Check if mini spool drops too deep between rollers (bottom clearance check assuming roller center Z=20mm)
        spool_center_z = 20.0 + (r_out + arch.roller_r_mm) * math.cos(alpha)
        spool_bottom_z = spool_center_z - r_out
        if spool_bottom_z < 3.0:
            wedged_mini = True

    for i in range(n_steps):
        t = t_arr[i]
        x_cmd = fil_cmd[i]
        x_spool = phi_spool * r_fil
        fil_spool[i] = x_spool
        slack = max(0.0, x_spool - x_cmd)
        slack_arr[i] = slack

        # Spring torque (N*mm) reflected to spool
        t_spring_raw = k_eff * max(0.0, theta_spring)
        # During winding, gear inefficiency increases pull resistance; during rewind, it reduces available rewind torque!
        t_spring_wind = min(t_clutch, t_spring_raw) / arch.gear_efficiency
        t_spring_rewind = min(t_clutch, t_spring_raw) * arch.gear_efficiency

        # Phase 1: Extrusion pull (filament taut: x_cmd > x_spool)
        if t <= t_ext_end:
            total_steps_pull += 1
            # Required torque at spool to turn forward + wind spring
            t_drag_total = arch.bearing_drag_nmm + (spool.rim_roughness_drag_nmm if arch.arch_type == "roller" else 0.0)
            t_req_spool = t_spring_wind + t_drag_total
            # Filament pull tension needed (N) = torque / r_fil + PTFE drag
            f_fil_pull = (t_req_spool / r_fil) + ptfe_drag_n

            if arch.arch_type == "roller":
                # Upward component of filament pull unloads spool weight!
                W = spool.mass_kg * G
                f_up = f_fil_pull * math.sin(gamma)
                f_horiz = f_fil_pull * math.cos(gamma)
                # Static equilibrium on 2 rollers at +-alpha:
                #   (N1 + N2)*cos(alpha) = W - f_up
                #   (N1 - N2)*sin(alpha) = f_horiz
                n_sum = max(0.0, (W - f_up) / math.cos(alpha))
                n_diff = f_horiz / max(0.15, math.sin(alpha))
                n1 = max(0.0, 0.5 * (n_sum + n_diff))
                n2 = max(0.0, 0.5 * (n_sum - n_diff))
                n_min = min(n1, n2)
                normal_min_arr[i] = n_min
                min_normal_n = min(min_normal_n, n_min)

                # Traction available on driven roller(s)
                n_driven = (n1 + n2) if arch.driven_rollers == 2 else max(n1, n2)
                t_traction_max_nmm = mu * n_driven * r_out

                # Check if roller slips during pull (means spring DOESN'T wind up!)
                if t_spring_wind > t_traction_max_nmm:
                    slip_flag[i] = 1.0
                    slip_steps_pull += 1
                    # Spring only winds up to whatever traction allows!
                    t_transmitted = t_traction_max_nmm
                    f_fil_pull = (t_transmitted + t_drag_total) / r_fil + ptfe_drag_n
                    # Spool still advances as extruder pulls filament, but roller slips -> spring stops winding!
                    dphi = max(0.0, (x_cmd - x_spool) / r_fil)
                    phi_spool += dphi
                    # Only fraction of dphi winds spring if traction < spring torque
                else:
                    dphi = max(0.0, (x_cmd - x_spool) / r_fil)
                    phi_spool += dphi
                    if t_spring_raw < t_clutch:
                        theta_spring += dphi
                    # else clutch slips smoothly, capping theta_spring at clutch threshold
                    theta_spring = min(theta_spring, t_clutch / max(1e-6, k_eff))
            else:
                # Positive-engagement hub rewinder: ZERO slip, ZERO lift-off!
                normal_min_arr[i] = spool.mass_kg * G
                dphi = max(0.0, (x_cmd - x_spool) / r_fil)
                phi_spool += dphi
                if t_spring_raw < t_clutch:
                    theta_spring += dphi
                theta_spring = min(theta_spring, t_clutch / max(1e-6, k_eff))

            pull_arr[i] = f_fil_pull
            max_pull_n = max(max_pull_n, f_fil_pull)
            omega_spool = 0.0

        # Phase 2 & 3: Pause, MMU3 Unload (rewind!), and Settle
        else:
            is_unloading = (t_pause_end < t <= t_unload_end)
            if is_unloading:
                total_steps_rewind += 1

            t_drag_total = arch.bearing_drag_nmm + (spool.rim_roughness_drag_nmm if arch.arch_type == "roller" else 0.0)
            # During rewind, if there is slack (x_spool > x_cmd), spring tries to wind spool backward (negative omega)
            # overcoming PTFE drag + bearing/rim drag
            t_ptfe_nmm = ptfe_drag_n * r_fil

            if arch.arch_type == "roller":
                W = spool.mass_kg * G
                # During unload, filament is slack or lightly pushed by MMU3 -> vertical force ~ 0
                n_each = W / (2.0 * math.cos(alpha))
                normal_min_arr[i] = n_each
                min_normal_n = min(min_normal_n, n_each)
                n_driven = (2.0 * n_each) if arch.driven_rollers == 2 else n_each
                t_traction_max_nmm = mu * n_driven * r_out

                # Available driving torque at spool rim is min(spring torque, roller traction!)
                if t_spring_rewind > t_traction_max_nmm and slack > 0.5:
                    slip_flag[i] = 1.0
                    if is_unloading:
                        slip_steps_rewind += 1
                t_drive = min(t_spring_rewind, t_traction_max_nmm)
            else:
                normal_min_arr[i] = spool.mass_kg * G
                t_drive = t_spring_rewind

            pull_arr[i] = 0.0

            if slack > 0.2 and theta_spring > 0.02:
                t_net_nmm = t_drive - (t_ptfe_nmm + t_drag_total)
                if t_net_nmm > 0.0:
                    # Angular acceleration alpha_acc = (t_net * 1e-3 N*m) / I_spool
                    alpha_acc = (t_net_nmm * 1e-3) / I_spool
                    # Viscous damping prevents unrealistic ringing when catching up to MMU3 feed
                    omega_spool = max(-15.0, omega_spool - alpha_acc * dt)
                    dphi = omega_spool * dt  # negative
                    # Cannot rewind past taut filament (x_spool >= x_cmd)
                    max_rewind_rad = -slack / r_fil
                    if dphi < max_rewind_rad:
                        dphi = max_rewind_rad
                        omega_spool = dphi / dt
                    # Cannot unwind spring below 0
                    if theta_spring + dphi < 0.0:
                        dphi = -theta_spring
                        omega_spool = 0.0
                    phi_spool += dphi
                    theta_spring += dphi
                else:
                    # Insufficient torque to overcome PTFE + bearing drag -> stalls!
                    omega_spool = 0.0
            else:
                omega_spool = 0.0

        spring_turns_arr[i] = theta_spring / (2.0 * math.pi)
        max_spring_turns = max(max_spring_turns, spring_turns_arr[i])

    # Compute summary metrics
    final_slack_mm = float(slack_arr[-1])
    rewound_mm = max(0.0, unload_mm - final_slack_mm)
    slip_frac_pull = slip_steps_pull / max(1, total_steps_pull)
    slip_frac_rewind = slip_steps_rewind / max(1, total_steps_rewind)

    # Static rewind torque margin at the peak wound state against PTFE + bearing drag
    peak_t_spring_rewind = min(t_clutch, k_eff * max_spring_turns * 2.0 * math.pi) * arch.gear_efficiency
    if arch.arch_type == "roller":
        W = spool.mass_kg * G
        n_each = W / (2.0 * math.cos(alpha))
        n_driven = (2.0 * n_each) if arch.driven_rollers == 2 else n_each
        peak_drive = min(peak_t_spring_rewind, mu * n_driven * r_out)
    else:
        peak_drive = peak_t_spring_rewind
    req_rewind_nmm = ptfe_drag_n * r_fil + arch.bearing_drag_nmm + (spool.rim_roughness_drag_nmm if arch.arch_type == "roller" else 0.0)
    rewind_margin = peak_drive / max(1e-6, req_rewind_nmm)

    failures: list[str] = []
    if final_slack_mm > 20.0:
        failures.append(f"SLACK={final_slack_mm:.0f}mm")
    if max_pull_n > 4.0:
        failures.append(f"HIGH_PULL={max_pull_n:.2f}N")
    if arch.arch_type == "roller" and min_normal_n < 0.15:
        failures.append(f"LIFT_OFF(Nmin={min_normal_n:.2f}N)")
    if slip_frac_pull > 0.15:
        failures.append(f"PULL_SLIP({slip_frac_pull*100:.0f}%)")
    if slip_frac_rewind > 0.15:
        failures.append(f"REWIND_SLIP({slip_frac_rewind*100:.0f}%)")
    if wedged_mini:
        failures.append("MINI_SPOOL_BOTTOMS_OUT")

    return SimResult(
        arch_name=arch.name,
        spool_name=spool.name,
        ptfe_drag_n=ptfe_drag_n,
        passed=(len(failures) == 0),
        failure_reasons=failures,
        max_extruder_pull_n=max_pull_n,
        min_roller_normal_n=min_normal_n,
        slip_fraction_pull=slip_frac_pull,
        slip_fraction_rewind=slip_frac_rewind,
        rewound_mm=rewound_mm,
        target_rewind_mm=unload_mm,
        slack_remaining_mm=final_slack_mm,
        max_spring_turns_spool=max_spring_turns,
        rewind_torque_margin=rewind_margin,
        t=t_arr,
        fil_cmd_mm=fil_cmd,
        fil_spool_mm=fil_spool,
        slack_mm=slack_arr,
        pull_force_n=pull_arr,
        spring_turns=spring_turns_arr,
        normal_min_n=normal_min_arr,
        slip_flag=slip_flag,
    )
