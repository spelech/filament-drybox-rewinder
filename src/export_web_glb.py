"""Export multi-color binary glTF 2.0 (.glb) 3D models with crease-angle normals and explode vectors for the VitePress WebGL viewer."""

from __future__ import annotations
import json
import math
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from cadgen import build123d as bd, read_scene, read_step
import export_plates as m_plates

OUT_DIR = ROOT / "docs" / "public" / "models"
STEP_DIR = ROOT / "STEP"

# PBR palette: (R, G, B, A, metallic, roughness)
PALETTE: dict[str, tuple[float, float, float, float, float, float]] = {
    "calipered_4l_bin": (0.72, 0.85, 0.94, 0.34, 0.05, 0.18),
    "calipered_4l_lid": (0.78, 0.82, 0.86, 0.88, 0.05, 0.35),
    "calipered_4l_spout_flap": (0.62, 0.80, 0.90, 0.78, 0.05, 0.30),
    "filament_spool_1kg": (0.12, 0.13, 0.15, 1.0, 0.10, 0.55),
    "filament_roll": (0.86, 0.18, 0.09, 1.0, 0.08, 0.42),
    "filament_strand_1_75mm": (0.92, 0.22, 0.10, 1.0, 0.08, 0.38),
    "ptfe_tube_to_mmu3": (0.93, 0.95, 0.97, 0.72, 0.05, 0.25),
    "lid_ptfe_bulkhead_inner": (0.12, 0.18, 0.29, 1.0, 0.08, 0.46),
    "lid_ptfe_bulkhead_outer": (0.18, 0.28, 0.42, 1.0, 0.08, 0.46),
    "trunnion_puck_left": (0.16, 0.32, 0.49, 1.0, 0.08, 0.45),
    "trunnion_puck_right": (0.16, 0.32, 0.49, 1.0, 0.08, 0.45),
    "m3_thumbwheel": (0.93, 0.65, 0.12, 1.0, 0.12, 0.42),
    "m3_bolt_12mm": (0.76, 0.79, 0.83, 1.0, 0.82, 0.28),
    "m3_bolt_16mm": (0.76, 0.79, 0.83, 1.0, 0.82, 0.28),
    "m3_mounting_screws": (0.76, 0.79, 0.83, 1.0, 0.82, 0.28),
    "threaded_rod_5_16_18": (0.72, 0.75, 0.79, 1.0, 0.85, 0.30),
    "hex_nut_5_16_18": (0.78, 0.80, 0.84, 1.0, 0.85, 0.26),
    "bearing_608": (0.80, 0.83, 0.87, 1.0, 0.88, 0.22),
    "pvc_pipe_1_5in_sch40": (0.92, 0.93, 0.95, 1.0, 0.05, 0.36),
    "pvc_bearing_plug": (0.12, 0.21, 0.34, 1.0, 0.08, 0.46),
    "pvc_cap_fixed_clutch": (0.10, 0.19, 0.33, 1.0, 0.08, 0.45),
    "rewinder_drum": (0.10, 0.19, 0.33, 1.0, 0.08, 0.45),
    "spool_cone_clamp": (0.91, 0.49, 0.10, 1.0, 0.08, 0.44),
    "spool_nut": (0.91, 0.49, 0.10, 1.0, 0.08, 0.44),
    "petg_spring_stage1": (0.09, 0.52, 0.84, 1.0, 0.08, 0.42),
    "petg_spring_stage2": (0.91, 0.44, 0.12, 1.0, 0.08, 0.42),
    "petg_spring_stage3": (0.12, 0.69, 0.46, 1.0, 0.08, 0.42),
    "petg_spring_stage4": (0.56, 0.22, 0.79, 1.0, 0.08, 0.42),
    "clutch_drive_disc": (0.90, 0.76, 0.18, 1.0, 0.08, 0.42),
    "clutch_ring": (0.18, 0.72, 0.38, 1.0, 0.08, 0.42),
    "drill_jig_sidewall": (0.15, 0.62, 0.55, 1.0, 0.08, 0.45),
    "drill_jig_pvc": (0.08, 0.49, 0.44, 1.0, 0.08, 0.45),
}


def resolve_material(label: str) -> tuple[float, float, float, float, float, float]:
    clean = label.split(":")[0].strip()
    if clean in PALETTE:
        return PALETTE[clean]
    for key, val in PALETTE.items():
        if key in clean:
            return val
    return (0.35, 0.52, 0.70, 1.0, 0.10, 0.45)


def cad_to_gltf_vec(x: float, y: float, z: float, center: tuple[float, float, float]) -> tuple[float, float, float]:
    """Convert CAD Z-up (X, Y, Z) in mm to centered glTF Y-up (X, Z, -Y) in mm."""
    cx, cy, cz = center
    return (x - cx, z - cz, -(y - cy))


def compute_explode_cad_offset(label: str, part_center: tuple[float, float, float]) -> tuple[float, float, float]:
    """Deterministic physical assembly explode vector in CAD (X, Y, Z) mm."""
    base = label.split(":")[0].strip()
    _, py, _ = part_center
    if base == "calipered_4l_bin":
        return (0.0, 0.0, 145.0)
    if base in ("calipered_4l_lid", "calipered_4l_spout_flap"):
        return (0.0, 0.0, -55.0)
    if base == "lid_ptfe_bulkhead_inner":
        return (0.0, 0.0, 26.0)
    if base == "lid_ptfe_bulkhead_outer":
        return (0.0, 0.0, -82.0)
    if base == "ptfe_tube_to_mmu3":
        return (0.0, 0.0, -105.0)
    if base == "trunnion_puck_left":
        return (0.0, -95.0, 0.0)
    if base == "trunnion_puck_right":
        return (0.0, 95.0, 0.0)
    if base == "m3_mounting_screws":
        return (0.0, -125.0 if py < 0 else 125.0, 0.0)
    if base in ("m3_bolt_12mm", "m3_bolt_16mm"):
        return (0.0, -135.0 if py < 0 else 135.0, 0.0)
    if base.startswith("m3_thumbwheel"):
        if abs(py) > 35.0:
            return (0.0, -150.0 if py < 0 else 150.0, 0.0)
        return (0.0, 42.0, 25.0)
    if base in ("filament_spool_1kg", "filament_roll", "filament_strand_1_75mm"):
        return (0.0, 48.0, 55.0)
    if base in ("spool_cone_clamp", "spool_nut"):
        return (0.0, 52.0, 0.0)
    if base == "pvc_bearing_plug":
        return (0.0, 66.0, 0.0)
    if base == "pvc_pipe_1_5in_sch40":
        return (0.0, 28.0, 0.0)
    if base == "petg_spring_stage1":
        return (0.0, 8.0, 0.0)
    if base == "petg_spring_stage2" or (base == "petg_spring_stage" and py > 0):
        return (0.0, -10.0, 0.0)
    if base == "petg_spring_stage3":
        return (0.0, -26.0, 0.0)
    if base in ("petg_spring_stage4", "petg_spring_stage"):
        return (0.0, -40.0, 0.0)
    if base == "clutch_drive_disc":
        return (0.0, -52.0, 0.0)
    if base in ("clutch_ring", "torsion_spring"):
        return (0.0, -62.0, 0.0)
    if base in ("pvc_cap_fixed_clutch", "rewinder_drum"):
        return (0.0, -74.0, 0.0)
    if base == "bearing_608":
        return (0.0, -84.0 if py < 0 else 74.0, 0.0)
    if base == "hex_nut_5_16_18":
        return (0.0, 82.0 if py > 20 else 60.0, 0.0)
    return (0.0, 0.0, 0.0)


def build_sharp_or_smooth_mesh(
    shape: bd.Shape,
    center_cad: tuple[float, float, float],
    lin_tol: float = 0.20,
    ang_tol: float = 0.30,
    crease_deg: float = 34.0,
) -> tuple[bytes, bytes, bytes, int, int, list[float], list[float]]:
    """Tessellate a shape, split normals along sharp CAD edges (> crease_deg), and deduplicate indexed vertices."""
    verts_raw, tris_raw = shape.tessellate(lin_tol, ang_tol)
    pts = [cad_to_gltf_vec(float(v.X), float(v.Y), float(v.Z), center_cad) for v in verts_raw]

    cos_thresh = math.cos(math.radians(crease_deg))
    vert_faces: list[list[int]] = [[] for _ in range(len(pts))]
    face_normals: list[tuple[float, float, float]] = []
    valid_tris: list[tuple[int, int, int]] = []

    for i0, i1, i2 in tris_raw:
        p0, p1, p2 = pts[i0], pts[i1], pts[i2]
        ux, uy, uz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
        vx, vy, vz = p2[0] - p0[0], p2[1] - p0[1], p2[2] - p0[2]
        nx = uy * vz - uz * vy
        ny = uz * vx - ux * vz
        nz = ux * vy - uy * vx
        ln = math.sqrt(nx * nx + ny * ny + nz * nz)
        if ln < 1e-11:
            continue
        fn = (nx / ln, ny / ln, nz / ln)
        f_idx = len(valid_tris)
        valid_tris.append((i0, i1, i2))
        face_normals.append(fn)
        vert_faces[i0].append(f_idx)
        vert_faces[i1].append(f_idx)
        vert_faces[i2].append(f_idx)

    out_pos: list[tuple[float, float, float]] = []
    out_nrm: list[tuple[float, float, float]] = []
    out_idx: list[int] = []
    vert_dedup: dict[tuple[int, int, int, int], int] = {}

    for f_idx, tri in enumerate(valid_tris):
        fn = face_normals[f_idx]
        for vi in tri:
            sx, sy, sz = 0.0, 0.0, 0.0
            for adj_f in vert_faces[vi]:
                afn = face_normals[adj_f]
                if fn[0] * afn[0] + fn[1] * afn[1] + fn[2] * afn[2] >= cos_thresh:
                    sx += afn[0]
                    sy += afn[1]
                    sz += afn[2]
            sln = math.sqrt(sx * sx + sy * sy + sz * sz)
            nrm = (sx / sln, sy / sln, sz / sln) if sln > 1e-11 else fn
            key = (vi, int(round(nrm[0] * 1000)), int(round(nrm[1] * 1000)), int(round(nrm[2] * 1000)))
            existing = vert_dedup.get(key)
            if existing is None:
                existing = len(out_pos)
                vert_dedup[key] = existing
                out_pos.append(pts[vi])
                out_nrm.append(nrm)
            out_idx.append(existing)

    if not out_pos:
        out_pos = [(0.0, 0.0, 0.0)]
        out_nrm = [(0.0, 1.0, 0.0)]
        out_idx = [0, 0, 0]

    min_p = [min(p[k] for p in out_pos) for k in range(3)]
    max_p = [max(p[k] for p in out_pos) for k in range(3)]

    pos_bytes = struct.pack(f"<{len(out_pos) * 3}f", *(c for p in out_pos for c in p))
    nrm_bytes = struct.pack(f"<{len(out_nrm) * 3}f", *(c for n in out_nrm for c in n))
    idx_bytes = struct.pack(f"<{len(out_idx)}I", *out_idx)
    return pos_bytes, nrm_bytes, idx_bytes, len(out_pos), len(out_idx), min_p, max_p


def write_glb(parts: list[tuple[str, bd.Shape, bool]], out_path: Path, lin_tol: float = 0.22) -> None:
    """Write a list of (label, shape, allow_explode) tuples to a binary .glb file."""
    all_bbs = [sh.bounding_box() for _, sh, _ in parts]
    min_x = min(b.min.X for b in all_bbs)
    max_x = max(b.max.X for b in all_bbs)
    min_y = min(b.min.Y for b in all_bbs)
    max_y = max(b.max.Y for b in all_bbs)
    min_z = min(b.min.Z for b in all_bbs)
    max_z = max(b.max.Z for b in all_bbs)
    center_cad = ((min_x + max_x) * 0.5, (min_y + max_y) * 0.5, (min_z + max_z) * 0.5)

    bin_chunks: bytearray = bytearray()
    buffer_views: list[dict] = []
    accessors: list[dict] = []
    materials: list[dict] = []
    mat_cache: dict[tuple, int] = {}
    meshes: list[dict] = []
    nodes: list[dict] = []

    def append_chunk(data: bytes, target: int) -> int:
        while len(bin_chunks) % 4 != 0:
            bin_chunks.append(0)
        offset = len(bin_chunks)
        bin_chunks.extend(data)
        bv_idx = len(buffer_views)
        buffer_views.append({"buffer": 0, "byteOffset": offset, "byteLength": len(data), "target": target})
        return bv_idx

    ordered_parts = sorted(parts, key=lambda item: 1 if resolve_material(item[0])[3] < 0.99 else 0)

    for label, sh, allow_explode in ordered_parts:
        rgba_mr = resolve_material(label)
        if rgba_mr not in mat_cache:
            r, g, b, a, metallic, roughness = rgba_mr
            mat_def: dict = {
                "name": label.split(":")[0],
                "pbrMetallicRoughness": {
                    "baseColorFactor": [round(r, 4), round(g, 4), round(b, 4), round(a, 4)],
                    "metallicFactor": round(metallic, 3),
                    "roughnessFactor": round(roughness, 3),
                },
                "doubleSided": a < 0.99,
            }
            if a < 0.99:
                mat_def["alphaMode"] = "BLEND"
            mat_cache[rgba_mr] = len(materials)
            materials.append(mat_def)
        mat_idx = mat_cache[rgba_mr]

        part_tol = 0.55 if label.startswith("calipered_4l_") else lin_tol
        part_ang = 0.42 if label.startswith("calipered_4l_") else 0.28
        pos_b, nrm_b, idx_b, n_verts, n_idx, min_p, max_p = build_sharp_or_smooth_mesh(
            sh, center_cad, lin_tol=part_tol, ang_tol=part_ang
        )
        bv_pos = append_chunk(pos_b, 34962)
        bv_nrm = append_chunk(nrm_b, 34962)
        bv_idx = append_chunk(idx_b, 34963)

        acc_pos = len(accessors)
        accessors.append(
            {
                "bufferView": bv_pos,
                "componentType": 5126,
                "count": n_verts,
                "type": "VEC3",
                "min": [round(v, 5) for v in min_p],
                "max": [round(v, 5) for v in max_p],
            }
        )
        acc_nrm = len(accessors)
        accessors.append({"bufferView": bv_nrm, "componentType": 5126, "count": n_verts, "type": "VEC3"})
        acc_idx = len(accessors)
        accessors.append({"bufferView": bv_idx, "componentType": 5125, "count": n_idx, "type": "SCALAR"})

        mesh_idx = len(meshes)
        meshes.append(
            {
                "name": label,
                "primitives": [
                    {
                        "attributes": {"POSITION": acc_pos, "NORMAL": acc_nrm},
                        "indices": acc_idx,
                        "material": mat_idx,
                    }
                ],
            }
        )

        pbb = sh.bounding_box()
        p_center = ((pbb.min.X + pbb.max.X) * 0.5, (pbb.min.Y + pbb.max.Y) * 0.5, (pbb.min.Z + pbb.max.Z) * 0.5)
        ex_cad = compute_explode_cad_offset(label, p_center) if allow_explode else (0.0, 0.0, 0.0)
        ex_gltf = [round(ex_cad[0], 3), round(ex_cad[2], 3), round(-ex_cad[1], 3)]
        is_enclosure = label.split(":")[0] in (
            "calipered_4l_bin",
            "calipered_4l_lid",
            "calipered_4l_spout_flap",
            "filament_spool_1kg",
            "filament_roll",
        )
        nodes.append(
            {
                "name": label,
                "mesh": mesh_idx,
                "extras": {
                    "partLabel": label,
                    "explodeVec": ex_gltf,
                    "isEnclosure": is_enclosure,
                },
            }
        )

    while len(bin_chunks) % 4 != 0:
        bin_chunks.append(0)

    gltf = {
        "asset": {"version": "2.0", "generator": "filament-drybox-rewinder export_web_glb.py"},
        "scene": 0,
        "scenes": [{"name": out_path.stem, "nodes": list(range(len(nodes)))}],
        "nodes": nodes,
        "meshes": meshes,
        "materials": materials,
        "accessors": accessors,
        "bufferViews": buffer_views,
        "buffers": [{"byteLength": len(bin_chunks)}],
    }

    json_bytes = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    while len(json_bytes) % 4 != 0:
        json_bytes += b" "

    total_len = 12 + 8 + len(json_bytes) + 8 + len(bin_chunks)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, total_len))
        f.write(struct.pack("<II", len(json_bytes), 0x4E4F534A))
        f.write(json_bytes)
        f.write(struct.pack("<II", len(bin_chunks), 0x004E4942))
        f.write(bin_chunks)
    print(f"Wrote {out_path.name:30s}: {total_len / 1024:7.1f} KB ({len(nodes)} parts)")


def extract_scene_parts(step_path: Path, allow_explode: bool) -> list[tuple[str, bd.Shape, bool]]:
    sc = read_scene(str(step_path))
    out: list[tuple[str, bd.Shape, bool]] = []

    def visit(node) -> None:
        if node.children:
            for ch in node.children:
                visit(ch)
        else:
            out.append((node.label or "part", node.shape(), allow_explode))

    for r in sc.roots:
        visit(r)
    return out


def build_plate_parts() -> tuple[list[tuple[str, bd.Shape, bool]], list[tuple[str, bd.Shape, bool]]]:
    cap_fixed = m_plates.place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "rewinder_drum.step")), "pvc_cap_fixed_clutch")
    cone_clamp = m_plates.place_on_z0(read_step(str(STEP_DIR / "spool_nut.step")), "spool_cone_clamp")
    plug = m_plates.place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "pvc_bearing_plug.step")), "pvc_bearing_plug")
    thumb = m_plates.place_on_z0(read_step(str(STEP_DIR / "m3_thumbwheel.step")), "m3_thumbwheel")
    puck_l = m_plates.place_drafted_puck_flat(read_step(str(STEP_DIR / "spool_arm_left.step")), -1, "trunnion_puck_left")
    puck_r = m_plates.place_drafted_puck_flat(read_step(str(STEP_DIR / "spool_arm_right.step")), 1, "trunnion_puck_right")
    ptfe_in = m_plates.place_on_z0(read_step(str(STEP_DIR / "base_cradle.step")), "lid_ptfe_bulkhead_inner")
    ptfe_out = m_plates.place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "lid_ptfe_bulkhead_outer.step")), "lid_ptfe_bulkhead_outer")
    clutch = m_plates.place_on_z0(bd.Rot(180.0, 0.0, 0.0) * read_step(str(STEP_DIR / "torsion_spring.step")), "clutch_ring")
    s1 = m_plates.place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage1.step")), "petg_spring_stage1")
    s2 = m_plates.place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage2.step")), "petg_spring_stage2")
    s3 = m_plates.place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage3.step")), "petg_spring_stage3")
    s4 = m_plates.place_on_z0(read_step(str(STEP_DIR / "petg_spring_stage4.step")), "petg_spring_stage4")
    disc = m_plates.place_on_z0(read_step(str(STEP_DIR / "clutch_drive_disc.step")), "clutch_drive_disc")
    jig_wall = m_plates.place_on_z0(read_step(str(STEP_DIR / "drill_jig_sidewall.step")), "drill_jig_sidewall")
    jig_pvc = m_plates.place_on_z0(read_step(str(STEP_DIR / "drill_jig_pvc.step")), "drill_jig_pvc")

    p1 = [
        ("pvc_cap_fixed_clutch", bd.Pos(-74.0, 58.0, 0.0) * cap_fixed, False),
        ("spool_cone_clamp", bd.Pos(12.0, 58.0, 0.0) * cone_clamp, False),
        ("trunnion_puck_left", bd.Pos(84.0, 62.0, 0.0) * puck_l, False),
        ("clutch_ring", bd.Pos(-92.0, -8.0, 0.0) * clutch, False),
        ("petg_spring_stage1", bd.Pos(-45.0, -8.0, 0.0) * s1, False),
        ("petg_spring_stage2", bd.Pos(1.0, -8.0, 0.0) * s2, False),
        ("petg_spring_stage3", bd.Pos(47.0, -8.0, 0.0) * s3, False),
        ("petg_spring_stage4", bd.Pos(93.0, -8.0, 0.0) * s4, False),
        ("trunnion_puck_right", bd.Pos(-86.0, -64.0, 0.0) * puck_r, False),
        ("pvc_bearing_plug", bd.Pos(-32.0, -58.0, 0.0) * plug, False),
        ("clutch_drive_disc", bd.Pos(14.0, -58.0, 0.0) * disc, False),
        ("lid_ptfe_bulkhead_inner", bd.Pos(56.0, -52.0, 0.0) * ptfe_in, False),
        ("lid_ptfe_bulkhead_outer", bd.Pos(56.0, -80.0, 0.0) * ptfe_out, False),
        ("m3_thumbwheel:cone", bd.Pos(94.0, -48.0, 0.0) * thumb, False),
        ("m3_thumbwheel:left", bd.Pos(94.0, -66.0, 0.0) * thumb, False),
        ("m3_thumbwheel:right", bd.Pos(94.0, -84.0, 0.0) * thumb, False),
    ]
    p2 = [
        ("drill_jig_sidewall", bd.Pos(-44.0, 0.0, 0.0) * jig_wall, False),
        ("drill_jig_pvc", bd.Pos(44.0, 0.0, 0.0) * jig_pvc, False),
    ]
    return p1, p2


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write_glb(
        extract_scene_parts(STEP_DIR / "full_drybox_with_box_and_spool.step", allow_explode=True),
        OUT_DIR / "full_drybox_windowed.glb",
        lin_tol=0.24,
    )
    write_glb(
        extract_scene_parts(STEP_DIR / "drybox_rewinder_assembly.step", allow_explode=True),
        OUT_DIR / "rewinder_assembly.glb",
        lin_tol=0.20,
    )
    write_glb(
        extract_scene_parts(STEP_DIR / "drybox_cutaway_section.step", allow_explode=False),
        OUT_DIR / "cutaway_section.glb",
        lin_tol=0.20,
    )
    p1, p2 = build_plate_parts()
    write_glb(p1, OUT_DIR / "plate1_complete_drybox.glb", lin_tol=0.20)
    write_glb(p2, OUT_DIR / "plate2_drill_jigs.glb", lin_tol=0.20)


if __name__ == "__main__":
    main()
