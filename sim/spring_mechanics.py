"""Curved-beam mechanics, coil-binding geometry, and viscoelastic creep simulator for Drybox Rewinder Springs."""

from __future__ import annotations
import math
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class MaterialProps:
    name: str
    E_mpa: float               # Young's modulus (MPa)
    yield_stress_mpa: float    # Yield / proportional limit (MPa)
    yield_strain: float        # Elastic yield strain (dimensionless)
    creep_24h_retain: float    # Fraction of torque retained after 24h held wound at ~1.2% strain
    creep_30d_retain: float    # Fraction of torque retained after 30 days held wound at ~1.2% strain


PETG = MaterialProps("PETG", E_mpa=2100.0, yield_stress_mpa=48.0, yield_strain=0.0228, creep_24h_retain=0.84, creep_30d_retain=0.72)
PLA = MaterialProps("PLA", E_mpa=3300.0, yield_stress_mpa=55.0, yield_strain=0.0167, creep_24h_retain=0.58, creep_30d_retain=0.35)
ASA = MaterialProps("ASA/ABS", E_mpa=2150.0, yield_stress_mpa=44.0, yield_strain=0.0205, creep_24h_retain=0.88, creep_30d_retain=0.78)
MUSIC_WIRE = MaterialProps("ASTM A228 Steel", E_mpa=207000.0, yield_stress_mpa=1850.0, yield_strain=0.0089, creep_24h_retain=1.00, creep_30d_retain=1.00)


@dataclass(frozen=True)
class PlanarSpiralSpec:
    name: str
    material: MaterialProps
    r_inner_mm: float          # Spiral blade start radius (mm)
    r_outer_mm: float          # Spiral blade end radius (mm)
    turns_free: float          # Number of free turns per disc
    blade_t_mm: float          # Radial blade thickness t (mm)
    blade_b_mm: float          # Axial blade width b (mm)
    n_stages_series: int       # Number of identical stages connected in series
    gear_ratio_to_spool: float = 1.0  # Spring rotations per 1 spool rotation (1.0 for direct hub; >1 for roller-driven)

    @property
    def pitch_mm(self) -> float:
        return (self.r_outer_mm - self.r_inner_mm) / self.turns_free

    @property
    def radial_air_gap_mm(self) -> float:
        return self.pitch_mm - self.blade_t_mm

    @property
    def active_length_mm(self) -> float:
        # Exact arc length of Archimedean spiral r(u) = r_in + (r_out - r_in)*u, theta = 2*pi*N*u
        u = np.linspace(0.0, 1.0, 1000)
        dr = self.r_outer_mm - self.r_inner_mm
        dth = 2.0 * math.pi * self.turns_free
        r = self.r_inner_mm + dr * u
        ds = np.sqrt(dr**2 + (r * dth) ** 2)
        return float(np.trapezoid(ds, u))

    @property
    def k_stage_nmm_per_rad(self) -> float:
        """Single-disc torsional stiffness k = E * b * t^3 / (12 * L) in N*mm/rad."""
        return (self.material.E_mpa * self.blade_b_mm * (self.blade_t_mm ** 3)) / (12.0 * self.active_length_mm)

    @property
    def k_pack_nmm_per_rad(self) -> float:
        """Series stack torsional stiffness at spring output shaft (N*mm/rad)."""
        return self.k_stage_nmm_per_rad / self.n_stages_series

    @property
    def k_at_spool_nmm_per_rad(self) -> float:
        """Effective torsional stiffness reflected to spool (N*mm/rad)."""
        return self.k_pack_nmm_per_rad * (self.gear_ratio_to_spool ** 2)

    def max_turns_before_coil_bind(self) -> float:
        """Approximate additional winding turns per disc before inner coils stack solid against r_inner."""
        # Total radial stack height if all turns collapse tightly onto hub: N_solid * t <= (r_outer - r_inner)
        # Conservation of spiral length L ~ pi * N_wound * (r_inner + r_inner + N_wound*t)
        # Solve pi * t * N^2 + 2*pi*r_in * N - L = 0 for maximum tightly wound turns N_max
        L = self.active_length_mm
        a = math.pi * self.blade_t_mm
        b = 2.0 * math.pi * self.r_inner_mm
        c = -L
        n_max = (-b + math.sqrt(b * b - 4.0 * a * c)) / (2.0 * a)
        return max(0.0, n_max - self.turns_free)

    def evaluate_spool_turns(self, spool_turns: float, creep_factor: float = 1.0) -> dict[str, float]:
        """Evaluate strain, stress, torque at spring shaft and spool for given spool revolutions."""
        spring_turns_total = spool_turns * self.gear_ratio_to_spool
        turns_per_stage = spring_turns_total / self.n_stages_series
        theta_stage = turns_per_stage * 2.0 * math.pi
        strain = (self.blade_t_mm * theta_stage) / (2.0 * self.active_length_mm)
        stress_mpa = self.material.E_mpa * strain
        t_spring_nmm = self.k_stage_nmm_per_rad * theta_stage * creep_factor
        t_spool_nmm = t_spring_nmm * self.gear_ratio_to_spool
        bind_turns_stage = self.max_turns_before_coil_bind()
        return {
            "spool_turns": spool_turns,
            "spring_turns_total": spring_turns_total,
            "turns_per_stage": turns_per_stage,
            "max_strain_pct": strain * 100.0,
            "yield_utilization_pct": (strain / self.material.yield_strain) * 100.0,
            "stress_mpa": stress_mpa,
            "torque_spring_nmm": t_spring_nmm,
            "torque_spool_nmm": t_spool_nmm,
            "torque_spool_inlbf": t_spool_nmm / 112.9848,
            "coil_bind_margin_turns": bind_turns_stage - turns_per_stage,
        }


@dataclass(frozen=True)
class HelicalTorsionSpec:
    """Off-the-shelf McMaster 9271K635 helical music-wire torsion spring model."""
    name: str
    material: MaterialProps
    wire_d_mm: float
    mean_d_mm: float
    active_coils: float
    n_stages_series: int
    max_deflection_deg_each: float
    rated_torque_nmm: float
    gear_ratio_to_spool: float = 1.0

    @property
    def k_stage_nmm_per_rad(self) -> float:
        # k = E * d^4 / (64 * D_m * N_a)  [N*mm/rad]
        return (self.material.E_mpa * (self.wire_d_mm ** 4)) / (64.0 * self.mean_d_mm * self.active_coils)

    @property
    def k_pack_nmm_per_rad(self) -> float:
        return self.k_stage_nmm_per_rad / self.n_stages_series

    def evaluate_spool_turns(self, spool_turns: float, creep_factor: float = 1.0) -> dict[str, float]:
        spring_turns_total = spool_turns * self.gear_ratio_to_spool
        turns_per_stage = spring_turns_total / self.n_stages_series
        theta_stage = turns_per_stage * 2.0 * math.pi
        # Bending stress in helical torsion spring with Wahl/curvature factor Ki ~ (4C^2 - C - 1)/(4C(C-1))
        C = self.mean_d_mm / self.wire_d_mm
        Ki = (4.0 * C * C - C - 1.0) / (4.0 * C * (C - 1.0))
        t_spring_nmm = self.k_stage_nmm_per_rad * theta_stage
        stress_mpa = Ki * (32.0 * t_spring_nmm) / (math.pi * (self.wire_d_mm ** 3))
        strain = stress_mpa / self.material.E_mpa
        t_spool_nmm = t_spring_nmm * self.gear_ratio_to_spool
        return {
            "spool_turns": spool_turns,
            "spring_turns_total": spring_turns_total,
            "turns_per_stage": turns_per_stage,
            "max_strain_pct": strain * 100.0,
            "yield_utilization_pct": (turns_per_stage * 360.0 / self.max_deflection_deg_each) * 100.0,
            "stress_mpa": stress_mpa,
            "torque_spring_nmm": t_spring_nmm,
            "torque_spool_nmm": t_spool_nmm,
            "torque_spool_inlbf": t_spool_nmm / 112.9848,
            "coil_bind_margin_turns": (self.max_deflection_deg_each / 360.0) - turns_per_stage,
        }


# Pre-defined candidate spring designs
V7_PETG_3STAGE = PlanarSpiralSpec(
    name="v7 PETG 3-Stage In-Drum (OD 39.3mm, t=1.50mm)",
    material=PETG,
    r_inner_mm=8.40,
    r_outer_mm=18.20,
    turns_free=3.0,
    blade_t_mm=1.50,
    blade_b_mm=7.6,
    n_stages_series=3,
    gear_ratio_to_spool=1.0,
)

V8_PETG_LARGE_SIDE = PlanarSpiralSpec(
    name="v8 PETG Dual-Stage Large Flat (OD 68mm, t=1.60mm)",
    material=PETG,
    r_inner_mm=11.0,
    r_outer_mm=32.5,
    turns_free=5.5,
    blade_t_mm=1.60,
    blade_b_mm=6.5,
    n_stages_series=2,
    gear_ratio_to_spool=1.0,
)

V8_PETG_IN_DRUM_OPT = PlanarSpiralSpec(
    name="v8 PETG 3-Stage Optimized In-Drum (OD 41mm, t=1.60mm)",
    material=PETG,
    r_inner_mm=8.40,
    r_outer_mm=19.20,
    turns_free=3.2,
    blade_t_mm=1.60,
    blade_b_mm=8.2,
    n_stages_series=3,
    gear_ratio_to_spool=1.0,
)

V8_ROLLER_GEARED_PETG = PlanarSpiralSpec(
    name="Geared Roller 3.5:1 + Large PETG Disc (OD 72mm, t=1.50mm)",
    material=PETG,
    r_inner_mm=10.5,
    r_outer_mm=34.5,
    turns_free=6.5,
    blade_t_mm=1.50,
    blade_b_mm=7.5,
    n_stages_series=2,
    # Spool OD 200mm on Roller OD 30mm => 6.67 roller turns/spool turn; 3.5:1 gear reduction => 1.905 spring turns/spool turn
    gear_ratio_to_spool=(200.0 / 30.0) / 3.5,
)

MCMASTER_9271K635_SERIES = HelicalTorsionSpec(
    name="McMaster 9271K635 x2 Series (ASTM A228 Steel)",
    material=MUSIC_WIRE,
    wire_d_mm=1.016,
    mean_d_mm=11.884,
    active_coils=10.5,
    n_stages_series=2,
    max_deflection_deg_each=360.0,
    rated_torque_nmm=169.5,  # 1.50 in-lbf
    gear_ratio_to_spool=1.0,
)
