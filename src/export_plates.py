"""Export flat print-ready STLs and single-plate MK3.5S layout for Wildone 4L PVC-Core Rewinder (v9.0)."""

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
    bb = shape.bounding_box(optimal=True)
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
    print(f"wrote {name:38s} size={[round(v, 2) for v in bb.size]} z=[{bb.min.Z:.2f}, {bb.max.Z:.2f}]")
    return path


def verify_plate_clearances(parts: list[bd.Shape], plate_name: str, min_gap_mm: float = 4.5) -> None:
    """Assert zero pairwise overlap and >= min_gap_mm separation across all objects on a print plate."""
    worst_gap = 1e9
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            d = parts[i].distance(parts[j])
            worst_gap = min(worst_gap, d)
            assert d >= min_gap_mm, (
                f"{plate_name}: parts {parts[i].label} & {parts[j].label} are only {d:.2f} mm apart (< {min_gap_mm} mm)!"
            )
    bb = bd.Compound(children=parts).bounding_box()
    assert bb.size.X <= 246.0 and bb.size.Y <= 206.0, (
        f"{plate_name}: footprint {bb.size.X:.1f}x{bb.size.Y:.1f} mm exceeds MK3.5S 250x210 mm bed!"
    )
    print(f"  [OK] {plate_name}: footprint={bb.size.X:.1f}x{bb.size.Y:.1f}mm, min_gap={worst_gap:.2f}mm (>= {min_gap_mm:.1f}mm)")


def place_drafted_puck_flat(shape: bd.Shape, y_sign: int, label: str) -> bd.Shape:
    """Align the drafted outer wall plane of trunnion_puck_left (-1) or trunnion_puck_right (+1) dead-flat on Z = 0."""
    from lib import params as p
    import math
    nx, ny, nz = -p.WALL_DRAFT_DX, float(y_sign), -p.WALL_DRAFT_DZ
    n_len = math.sqrt(nx * nx + ny * ny + nz * nz)
    # Outer plane with normal pointing -Z_print (into the print bed!)
    bed_plane = bd.Plane(
        origin=(p.AXLE_X, y_sign * p.WALL_CENTER_Y, p.AXLE_HEIGHT_Z),
        x_dir=(1.0, y_sign * p.WALL_DRAFT_DX, 0.0),
        z_dir=(-nx / n_len, -ny / n_len, -nz / n_len),
    )
    oriented = bed_plane.location.inverse() * shape
    return place_on_z0(oriented, label)


def main() -> None:
    # Orient every printed part 100% flat on its support-free print face
    cap_fixed = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "rewinder_drum.step")), "pvc_cap_fixed_clutch")
    cone_clamp = place_on_z0(read_step(str(STEP_DIR / "spool_nut.step")), "spool_cone_clamp")
    plug = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "pvc_bearing_plug.step")), "pvc_bearing_plug")
    thumb = place_on_z0(read_step(str(STEP_DIR / "m3_thumbwheel.step")), "m3_thumbwheel")

    puck_l = place_drafted_puck_flat(read_step(str(STEP_DIR / "spool_arm_left.step")), -1, "trunnion_puck_left")
    puck_r = place_drafted_puck_flat(read_step(str(STEP_DIR / "spool_arm_right.step")), 1, "trunnion_puck_right")

    ptfe_in = place_on_z0(read_step(str(STEP_DIR / "base_cradle.step")), "lid_ptfe_bulkhead_inner")
    ptfe_out = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "lid_ptfe_bulkhead_outer.step")), "lid_ptfe_bulkhead_outer")

    clutch = place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "torsion_spring.step")), "clutch_ring")
    s1 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage1.step")), "petg_spring_stage1")
    s2 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage2.step")), "petg_spring_stage2")
    s3 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage3.step")), "petg_spring_stage3")
    s4 = place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage4.step")), "petg_spring_stage4")
    disc = place_on_z0(read_step(str(STEP_DIR / "clutch_drive_disc.step")), "clutch_drive_disc")

    jig_wall = place_on_z0(read_step(str(STEP_DIR / "drill_jig_sidewall.step")), "drill_jig_sidewall")
    jig_pvc = place_on_z0(read_step(str(STEP_DIR / "drill_jig_pvc.step")), "drill_jig_pvc")

    for shp, fname in [
        (cap_fixed, "pvc_cap_fixed_clutch_flat.stl"),
        (cone_clamp, "spool_cone_clamp_flat.stl"),
        (plug, "pvc_bearing_plug_flat.stl"),
        (thumb, "m3_thumbwheel_flat.stl"),
        (puck_l, "trunnion_puck_left_flat.stl"),
        (puck_r, "trunnion_puck_right_flat.stl"),
        (ptfe_in, "lid_ptfe_bulkhead_inner_flat.stl"),
        (ptfe_out, "lid_ptfe_bulkhead_outer_flat.stl"),
        (clutch, "clutch_ring_flat.stl"),
        (s1, "petg_spring_stage1_flat.stl"),
        (s2, "petg_spring_stage2_flat.stl"),
        (s3, "petg_spring_stage3_flat.stl"),
        (s4, "petg_spring_stage4_flat.stl"),
        (disc, "clutch_drive_disc_flat.stl"),
        (jig_wall, "drill_jig_sidewall_flat.stl"),
        (jig_pvc, "drill_jig_pvc_flat.stl"),
    ]:
        export_stl(shp, fname)

    # Plate 1 (SINGLE MK3.5S PETG PLATE FOR 1 COMPLETE DRYBOX — 14 clean support-free parts!):
    p1_items = [
        # Top row: Fixed Cone Cap (Ø80), Split Cone Clamp (Ø76), Left Snap Puck (48x42)
        (bd.Pos(-74.0, 58.0, 0.0) * cap_fixed, "pvc_cap_fixed_clutch"),
        (bd.Pos(12.0, 58.0, 0.0) * cone_clamp, "spool_cone_clamp"),
        (bd.Pos(84.0, 62.0, 0.0) * puck_l, "trunnion_puck_left"),
        # Middle row: Clutch Ring + 4x PETG Springs
        (bd.Pos(-92.0, -8.0, 0.0) * clutch, "clutch_ring"),
        (bd.Pos(-45.0, -8.0, 0.0) * s1, "petg_spring_stage1"),
        (bd.Pos(1.0, -8.0, 0.0) * s2, "petg_spring_stage2"),
        (bd.Pos(47.0, -8.0, 0.0) * s3, "petg_spring_stage3"),
        (bd.Pos(93.0, -8.0, 0.0) * s4, "petg_spring_stage4"),
        # Bottom row: Right Hex Snap Puck, Bearing Plug, Drive Disc, Lid PTFE Bulkhead (in/out), Thumbwheel
        (bd.Pos(-86.0, -64.0, 0.0) * puck_r, "trunnion_puck_right"),
        (bd.Pos(-32.0, -58.0, 0.0) * plug, "pvc_bearing_plug"),
        (bd.Pos(14.0, -58.0, 0.0) * disc, "clutch_drive_disc"),
        (bd.Pos(56.0, -52.0, 0.0) * ptfe_in, "lid_ptfe_bulkhead_inner"),
        (bd.Pos(56.0, -80.0, 0.0) * ptfe_out, "lid_ptfe_bulkhead_outer"),
        (bd.Pos(94.0, -48.0, 0.0) * thumb, "m3_thumbwheel_cone"),
        (bd.Pos(94.0, -66.0, 0.0) * thumb, "m3_thumbwheel_keeper_left"),
        (bd.Pos(94.0, -84.0, 0.0) * thumb, "m3_thumbwheel_keeper_right"),
    ]
    p1_parts = []
    for shp, lbl in p1_items:
        shp.label = lbl
        p1_parts.append(shp)
    verify_plate_clearances(p1_parts, "plate1_complete_drybox_v9", min_gap_mm=5.0)
    plate1 = bd.Compound(children=p1_parts, label="plate1_complete_drybox_v9")
    export_stl(plate1, "plate1_complete_drybox_v9.stl")
    m1 = bd.Mesher()
    m1.add_shape(p1_parts)
    m1.write(str(THREEMF_DIR / "plate1_complete_drybox_v9.3mf"))

    # Plate 2 (ONE-TIME REUSABLE MMU3 DRILL & PVC HACKSAW MITER BOX — print once for all 5+ dryboxes!):
    p2_wall = bd.Pos(-44.0, 0.0, 0.0) * jig_wall
    p2_wall.label = "drill_jig_sidewall"
    p2_pvc = bd.Pos(44.0, 0.0, 0.0) * jig_pvc
    p2_pvc.label = "drill_jig_pvc"
    p2_parts = [p2_wall, p2_pvc]
    verify_plate_clearances(p2_parts, "plate2_reusable_drill_jigs", min_gap_mm=5.0)
    plate2 = bd.Compound(children=p2_parts, label="plate2_reusable_drill_jigs")
    export_stl(plate2, "plate2_reusable_drill_jigs.stl")
    m2 = bd.Mesher()
    m2.add_shape(p2_parts)
    m2.write(str(THREEMF_DIR / "plate2_reusable_drill_jigs.3mf"))


if __name__ == "__main__":
    main()
