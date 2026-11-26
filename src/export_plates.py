"""Export flat print-ready STLs and combined MK3.5S Plates for Wildone 4L Right-Side-Up Rewinder (v8.0)."""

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
    print(f"wrote {name:34s} size={[round(v, 2) for v in bb.size]} z=[{bb.min.Z:.2f}, {bb.max.Z:.2f}]")
    return path


def verify_plate_clearances(parts: list[bd.Shape], plate_name: str, min_gap_mm: float = 4.0) -> None:
    """Assert zero pairwise overlap and >= min_gap_mm separation across all objects on a print plate."""
    worst_gap = 1e9
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            d = parts[i].distance(parts[j])
            worst_gap = min(worst_gap, d)
            assert d >= min_gap_mm, (
                f"{plate_name}: parts {parts[i].label} & {parts[j].label} are only {d:.2f} mm apart (< {min_gap_mm} mm)!"
            )
    print(f"  [OK] {plate_name}: min pairwise gap = {worst_gap:.2f} mm (all >= {min_gap_mm:.1f} mm)")


def main() -> None:
    base = place_on_z0(read_step(str(STEP_DIR / "base_cradle.step")), "base_cradle")
    arm_l = place_on_z0(bd.Rot(90.0, 0.0, 0.0) * read_step(str(STEP_DIR / "spool_arm_left.step")), "spool_arm_left")
    arm_r = place_on_z0(bd.Rot(-90.0, 0.0, 0.0) * read_step(str(STEP_DIR / "spool_arm_right.step")), "spool_arm_right")
    drum = place_on_z0(read_step(str(STEP_DIR / "rewinder_drum.step")), "rewinder_drum")
    nut = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "spool_nut.step")), "spool_nut")
    clutch = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "torsion_spring.step")), "clutch_ring")
    s1 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage1.step")), "petg_spring_stage1")
    s2 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage2.step")), "petg_spring_stage2")
    s3 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage3.step")), "petg_spring_stage3")
    s4 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage4.step")), "petg_spring_stage4")
    disc = place_on_z0(read_step(str(STEP_DIR / "clutch_drive_disc.step")), "clutch_drive_disc")
    anchor = place_on_z0(read_step(str(STEP_DIR / "spring_anchor_hub.step")), "spring_anchor_hub")
    coupler = place_on_z0(read_step(str(STEP_DIR / "series_coupler.step")), "series_coupler")

    export_stl(base, "base_cradle_flat.stl")
    export_stl(arm_l, "spool_arm_left_flat.stl")
    export_stl(arm_r, "spool_arm_right_flat.stl")
    export_stl(drum, "rewinder_drum_flat.stl")
    export_stl(nut, "spool_nut_flat.stl")
    export_stl(clutch, "clutch_ring_flat.stl")
    export_stl(s1, "petg_spring_stage1_flat.stl")
    export_stl(s2, "petg_spring_stage2_flat.stl")
    export_stl(s3, "petg_spring_stage3_flat.stl")
    export_stl(s4, "petg_spring_stage4_flat.stl")
    export_stl(disc, "clutch_drive_disc_flat.stl")
    export_stl(anchor, "spring_anchor_hub_flat.stl")
    export_stl(coupler, "series_coupler_flat.stl")

    # Plate 1 (PLA or PETG, MK3.5S 250x210mm bed): Rigid Floor Base (vertical on left) + antiparallel arms nested at Y=0!
    # At Y=0, arm_r (wide foot at -Y) and arm_l (wide foot at +Y) interlock cleanly at 68mm X-pitch -> 235.5 x 168.0 mm!
    p1_base = bd.Pos(-78.0, 0.0, 0.0) * bd.Rot(0.0, 0.0, 90.0) * base
    p1_base.label = "base_cradle"
    p1_arm_r = bd.Pos(10.0, 0.0, 0.0) * arm_r
    p1_arm_r.label = "spool_arm_right"
    p1_arm_l = bd.Pos(81.0, 0.0, 0.0) * arm_l
    p1_arm_l.label = "spool_arm_left"
    p1_parts = [p1_base, p1_arm_l, p1_arm_r]
    verify_plate_clearances(p1_parts, "plate1_frame_and_arms", min_gap_mm=5.0)
    plate1 = bd.Compound(children=p1_parts, label="plate1_frame_and_arms")
    export_stl(plate1, "plate1_frame_and_arms.stl")

    # Plate 2 (PETG recommended, MK3.5S 250x210mm bed): Drum + Nut + Clutch + 4x PETG Springs + Drive Disc
    p2_drum = bd.Pos(-50.0, 42.0, 0.0) * drum
    p2_drum.label = "rewinder_drum"
    p2_nut = bd.Pos(50.0, 42.0, 0.0) * nut
    p2_nut.label = "spool_nut"
    p2_clutch = bd.Pos(-75.0, -28.0, 0.0) * clutch
    p2_clutch.label = "clutch_ring"
    p2_s1 = bd.Pos(-25.0, -28.0, 0.0) * s1
    p2_s1.label = "petg_spring_stage1"
    p2_s2 = bd.Pos(25.0, -28.0, 0.0) * s2
    p2_s2.label = "petg_spring_stage2"
    p2_s3 = bd.Pos(75.0, -28.0, 0.0) * s3
    p2_s3.label = "petg_spring_stage3"
    p2_s4 = bd.Pos(-25.0, -76.0, 0.0) * s4
    p2_s4.label = "petg_spring_stage4"
    p2_disc = bd.Pos(25.0, -76.0, 0.0) * disc
    p2_disc.label = "clutch_drive_disc"
    p2_parts = [p2_drum, p2_nut, p2_clutch, p2_s1, p2_s2, p2_s3, p2_s4, p2_disc]
    verify_plate_clearances(p2_parts, "plate2_rewinder_hub", min_gap_mm=5.0)
    plate2 = bd.Compound(children=p2_parts, label="plate2_rewinder_hub")
    export_stl(plate2, "plate2_rewinder_hub.stl")

    # Dedicated PETG-Only Springs + Clutch Plate (prints all elastic parts in PETG in one fast ~1h15m run!)
    ps_clutch = bd.Pos(-50.0, 26.0, 0.0) * clutch
    ps_clutch.label = "clutch_ring"
    ps_s1 = bd.Pos(0.0, 26.0, 0.0) * s1
    ps_s1.label = "petg_spring_stage1"
    ps_s2 = bd.Pos(50.0, 26.0, 0.0) * s2
    ps_s2.label = "petg_spring_stage2"
    ps_s3 = bd.Pos(-50.0, -26.0, 0.0) * s3
    ps_s3.label = "petg_spring_stage3"
    ps_s4 = bd.Pos(0.0, -26.0, 0.0) * s4
    ps_s4.label = "petg_spring_stage4"
    ps_disc = bd.Pos(50.0, -26.0, 0.0) * disc
    ps_disc.label = "clutch_drive_disc"
    ps_parts = [ps_clutch, ps_s1, ps_s2, ps_s3, ps_s4, ps_disc]
    verify_plate_clearances(ps_parts, "plate_petg_springs_and_clutch", min_gap_mm=5.0)
    plate_petg = bd.Compound(children=ps_parts, label="plate_petg_springs_and_clutch")
    export_stl(plate_petg, "plate_petg_springs_and_clutch.stl")

    # Optional McMaster 9271K635 Backup Hubs
    pm_anchor = bd.Pos(-24.0, 0.0, 0.0) * anchor
    pm_coupler = bd.Pos(24.0, 0.0, 0.0) * coupler
    plate_mcm = bd.Compound(children=[pm_anchor, pm_coupler], label="plate_mcmaster_backup_hubs")
    export_stl(plate_mcm, "plate_mcmaster_backup_hubs.stl")


if __name__ == "__main__":
    main()
