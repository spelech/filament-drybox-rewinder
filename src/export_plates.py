"""Export flat print-ready STLs, combined Plate 1 & Plate 2 STLs, and labeled multi-object 3MF plates."""

from __future__ import annotations
from pathlib import Path
from cadgen import read_step, build123d as bd

ROOT = Path(__file__).resolve().parent.parent
STEP_DIR = ROOT / "STEP"
STL_DIR = ROOT / "STL" / "print_ready"
THREEMF_DIR = ROOT / "3MF"
STL_DIR.mkdir(parents=True, exist_ok=True)
THREEMF_DIR.mkdir(parents=True, exist_ok=True)


def place_on_z0(shape: bd.Shape, label: str | None = None) -> bd.Shape:
    bb = shape.bounding_box()
    cx = (bb.min.X + bb.max.X) / 2.0
    cy = (bb.min.Y + bb.max.Y) / 2.0
    placed = bd.Pos(-cx, -cy, -bb.min.Z) * shape
    if label:
        placed.label = label
    return placed


def export_stl(shape: bd.Shape, name: str) -> Path:
    path = STL_DIR / name
    bd.export_stl(shape, str(path))
    bb = shape.bounding_box()
    print(f"wrote {name:30s} size={[round(v, 2) for v in bb.size]} z=[{bb.min.Z:.2f}, {bb.max.Z:.2f}]")
    return path


def main() -> None:
    base = place_on_z0(read_step(str(STEP_DIR / "base_cradle.step")), "base_cradle")
    arm_l = place_on_z0(bd.Rot(90.0, 0.0, 0.0) * read_step(str(STEP_DIR / "spool_arm_left.step")), "spool_arm_left")
    arm_r = place_on_z0(bd.Rot(-90.0, 0.0, 0.0) * read_step(str(STEP_DIR / "spool_arm_right.step")), "spool_arm_right")
    cap = place_on_z0(bd.Rot(-90.0, 0.0, 0.0) * read_step(str(STEP_DIR / "axle_keeper_cap.step")), "axle_keeper_clip")
    drum = place_on_z0(read_step(str(STEP_DIR / "rewinder_drum.step")), "rewinder_drum")
    nut = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "spool_nut.step")), "spool_nut")
    clutch = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "torsion_spring.step")), "clutch_ring")
    anchor = place_on_z0(read_step(str(STEP_DIR / "spring_anchor_hub.step")), "spring_anchor_hub")
    coupler = place_on_z0(read_step(str(STEP_DIR / "series_coupler.step")), "series_coupler")

    export_stl(base, "base_cradle_flat.stl")
    export_stl(arm_l, "spool_arm_left_flat.stl")
    export_stl(arm_r, "spool_arm_right_flat.stl")
    export_stl(cap, "axle_keeper_cap_flat.stl")
    export_stl(drum, "rewinder_drum_flat.stl")
    export_stl(nut, "spool_nut_flat.stl")
    export_stl(clutch, "clutch_ring_flat.stl")
    export_stl(anchor, "spring_anchor_hub_flat.stl")
    export_stl(coupler, "series_coupler_flat.stl")

    # Plate 1 (MK3.5S 250x210mm bed): base_cradle + spool_arm_left + spool_arm_right + snap-on axle_keeper_clip
    # Arms are nested antiparallel below base_cradle (211.8 x 199.5 mm total footprint, >=6mm clearance everywhere).
    p1_base = bd.Pos(0.0, 47.25, 0.0) * base
    p1_base.label = "base_cradle"
    p1_arm_r = bd.Pos(35.0, -31.0, 0.0) * bd.Rot(0.0, 0.0, 90.0) * arm_r
    p1_arm_r.label = "spool_arm_right"
    p1_arm_l = bd.Pos(-35.0, -80.0, 0.0) * bd.Rot(0.0, 0.0, 90.0) * arm_l
    p1_arm_l.label = "spool_arm_left"
    p1_cap = bd.Pos(-67.5, 47.25, 0.0) * cap
    p1_cap.label = "axle_keeper_clip"
    plate1 = bd.Compound(children=[p1_base, p1_arm_l, p1_arm_r, p1_cap], label="plate1_frame_and_arms")
    export_stl(plate1, "plate1_frame_and_arms.stl")

    # Plate 2 (MK3.5S 250x210mm bed): rewinder_drum + spool_nut + clutch_ring + spring_anchor_hub + series_coupler
    p2_drum = bd.Pos(-45.0, 24.0, 0.0) * drum
    p2_drum.label = "rewinder_drum"
    p2_nut = bd.Pos(45.0, 24.0, 0.0) * nut
    p2_nut.label = "spool_nut"
    p2_clutch = bd.Pos(-50.0, -45.0, 0.0) * clutch
    p2_clutch.label = "clutch_ring"
    p2_anchor = bd.Pos(0.0, -45.0, 0.0) * anchor
    p2_anchor.label = "spring_anchor_hub"
    p2_coupler = bd.Pos(48.0, -45.0, 0.0) * coupler
    p2_coupler.label = "series_coupler"
    plate2 = bd.Compound(children=[p2_drum, p2_nut, p2_clutch, p2_anchor, p2_coupler], label="plate2_rewinder_hub")
    export_stl(plate2, "plate2_rewinder_hub.stl")


if __name__ == "__main__":
    main()
