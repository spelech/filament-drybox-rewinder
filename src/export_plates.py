"""Export flat print-ready STLs, combined Plate 1 & Plate 2 (PETG Springs) STLs, and McMaster backup STLs."""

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
    print(f"wrote {name:32s} size={[round(v, 2) for v in bb.size]} z=[{bb.min.Z:.2f}, {bb.max.Z:.2f}]")
    return path


def main() -> None:
    base = place_on_z0(read_step(str(STEP_DIR / "base_cradle.step")), "base_cradle")
    arm_l = place_on_z0(bd.Rot(90.0, 0.0, 0.0) * read_step(str(STEP_DIR / "spool_arm_left.step")), "spool_arm_left")
    arm_r = place_on_z0(bd.Rot(-90.0, 0.0, 0.0) * read_step(str(STEP_DIR / "spool_arm_right.step")), "spool_arm_right")
    cap = place_on_z0(bd.Rot(-90.0, 0.0, 0.0) * read_step(str(STEP_DIR / "axle_keeper_cap.step")), "axle_keeper_clip")
    drum = place_on_z0(read_step(str(STEP_DIR / "rewinder_drum.step")), "rewinder_drum")
    nut = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "spool_nut.step")), "spool_nut")
    clutch = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "torsion_spring.step")), "clutch_ring")
    s1 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage1.step")), "petg_spring_stage1")
    s2 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage2.step")), "petg_spring_stage2")
    s3 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage3.step")), "petg_spring_stage3")
    # Optional McMaster 9271K635 backup parts (same 5/16"-18 axle + hex nut!)
    anchor = place_on_z0(read_step(str(STEP_DIR / "spring_anchor_hub.step")), "spring_anchor_hub")
    coupler = place_on_z0(read_step(str(STEP_DIR / "series_coupler.step")), "series_coupler")

    export_stl(base, "base_cradle_flat.stl")
    export_stl(arm_l, "spool_arm_left_flat.stl")
    export_stl(arm_r, "spool_arm_right_flat.stl")
    export_stl(cap, "axle_keeper_cap_flat.stl")
    export_stl(drum, "rewinder_drum_flat.stl")
    export_stl(nut, "spool_nut_flat.stl")
    export_stl(clutch, "clutch_ring_flat.stl")
    export_stl(s1, "petg_spring_stage1_flat.stl")
    export_stl(s2, "petg_spring_stage2_flat.stl")
    export_stl(s3, "petg_spring_stage3_flat.stl")
    export_stl(anchor, "spring_anchor_hub_flat.stl")
    export_stl(coupler, "series_coupler_flat.stl")

    # Plate 1 (PLA or PETG, MK3.5S 250x210mm bed): base_cradle + spool_arm_left + spool_arm_right + snap-on clip
    p1_base = bd.Pos(0.0, 47.25, 0.0) * base
    p1_arm_r = bd.Pos(35.0, -31.0, 0.0) * bd.Rot(0.0, 0.0, 90.0) * arm_r
    p1_arm_l = bd.Pos(-35.0, -80.0, 0.0) * bd.Rot(0.0, 0.0, 90.0) * arm_l
    p1_cap = bd.Pos(-67.5, 47.25, 0.0) * cap
    plate1 = bd.Compound(children=[p1_base, p1_arm_l, p1_arm_r, p1_cap], label="plate1_frame_and_arms")
    export_stl(plate1, "plate1_frame_and_arms.stl")

    # Plate 2 (PETG recommended for springs+clutch, MK3.5S 250x210mm bed):
    # rewinder_drum + spool_nut + clutch_ring + 3x PETG spiral spring stages (s1, s2, s3)
    p2_drum = bd.Pos(-45.0, 26.0, 0.0) * drum
    p2_nut = bd.Pos(45.0, 26.0, 0.0) * nut
    p2_clutch = bd.Pos(-72.0, -45.0, 0.0) * clutch
    p2_s1 = bd.Pos(-24.0, -45.0, 0.0) * s1
    p2_s2 = bd.Pos(24.0, -45.0, 0.0) * s2
    p2_s3 = bd.Pos(72.0, -45.0, 0.0) * s3
    plate2 = bd.Compound(children=[p2_drum, p2_nut, p2_clutch, p2_s1, p2_s2, p2_s3], label="plate2_rewinder_hub")
    export_stl(plate2, "plate2_rewinder_hub.stl")

    # Dedicated PETG-only Spring Pack Plate (if user wants to print frame+drum in PLA and ONLY springs+clutch in PETG!)
    ps_clutch = bd.Pos(-72.0, 0.0, 0.0) * clutch
    ps_s1 = bd.Pos(-24.0, 0.0, 0.0) * s1
    ps_s2 = bd.Pos(24.0, 0.0, 0.0) * s2
    ps_s3 = bd.Pos(72.0, 0.0, 0.0) * s3
    plate_petg = bd.Compound(children=[ps_clutch, ps_s1, ps_s2, ps_s3], label="plate_petg_springs_and_clutch")
    export_stl(plate_petg, "plate_petg_springs_and_clutch.stl")

    # Optional McMaster 9271K635 Backup Hub Pair (anchor_hub + series_coupler)
    pm_anchor = bd.Pos(-24.0, 0.0, 0.0) * anchor
    pm_coupler = bd.Pos(24.0, 0.0, 0.0) * coupler
    plate_mcm = bd.Compound(children=[pm_anchor, pm_coupler], label="plate_mcmaster_backup_hubs")
    export_stl(plate_mcm, "plate_mcmaster_backup_hubs.stl")


if __name__ == "__main__":
    main()
