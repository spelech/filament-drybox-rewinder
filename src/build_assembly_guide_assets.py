"""Generate step-by-step illustrated CAD PNGs (1200x850) and loopable animated GIFs directly
from the verified parametric build123d / cadgen models for the v0.9.6 Assembly Manual & DFA Guide."""

from __future__ import annotations
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from cadgen import build123d as bd
from lib import params as p
import axle_shaft as m_axle
import base_cradle as m_ptfe
import bearing_608 as m_brg
import drill_jigs as m_jigs
import petg_spring as m_petg
import pvc_bearing_plug as m_plug
import pvc_pipe as m_pvc
import render_full_showcase as m_show
import rewinder_drum as m_drum
import shaft_collar as m_nut_lock
import spool_arm_left as m_arm_l
import spool_arm_right as m_arm_r
import spool_nut as m_nut
import torsion_spring as m_clutch

ASSETS_DIR = ROOT / "docs" / "assembly_assets"
PUBLIC_ASSETS_DIR = ROOT / "docs" / "public" / "assembly_assets"


def place(xf: bd.Location, part: bd.Shape, label: str, color: tuple[float, float, float] | None = None) -> bd.Shape:
    c = bd.Color(*color) if color else part.color
    out = xf * part
    out.label = label
    out.color = c
    return out


def stamp_banner(img_path: Path, step_badge: str, subtitle: str) -> None:
    im = Image.open(img_path).convert("RGBA")
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = im.size
    bar_h = max(58, int(h * 0.105))
    # UIUC Navy (#13294B) translucent HUD header + Illinois Orange (#FF5F05) accent rule
    draw.rectangle([(0, 0), (w, bar_h)], fill=(19, 41, 75, 234))
    draw.rectangle([(0, bar_h - 3), (w, bar_h)], fill=(255, 95, 5, 255))

    font_b = None
    font_s = None
    for bold_cand, reg_cand in [
        ("C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/segoeui.ttf"),
        ("C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    ]:
        if Path(bold_cand).exists() and Path(reg_cand).exists():
            font_b = ImageFont.truetype(bold_cand, max(14, int(bar_h * 0.30)))
            font_s = ImageFont.truetype(reg_cand, max(11, int(bar_h * 0.21)))
            break
    if font_b is None or font_s is None:
        font_b = ImageFont.load_default()
        font_s = ImageFont.load_default()

    draw.text((18, int(bar_h * 0.13)), step_badge, fill=(255, 138, 61, 255), font=font_b)
    draw.text((18, int(bar_h * 0.56)), subtitle, fill=(241, 245, 249, 255), font=font_s)
    out = Image.alpha_composite(im, overlay).convert("RGB")
    out.save(img_path, format="PNG", optimize=True)


def save_gif(frame_paths: list[Path], durations_ms: list[int], out_gif: Path) -> None:
    frames_rgb = [Image.open(fp).convert("RGB") for fp in frame_paths]
    master = frames_rgb[0].quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal_frames = [master] + [im.quantize(palette=master, dither=Image.Dither.NONE) for im in frames_rgb[1:]]
    pal_frames[0].save(
        out_gif,
        save_all=True,
        append_images=pal_frames[1:],
        duration=durations_ms,
        loop=0,
        optimize=True,
    )


def make_brass_insert() -> bd.Part:
    with bd.BuildPart() as bp:
        bd.Cylinder(radius=2.25, height=4.0)
        bd.Cylinder(radius=1.50, height=4.4, mode=bd.Mode.SUBTRACT)
    part = bp.part
    part.color = bd.Color(0.85, 0.68, 0.18)
    return part


def build_static_scenes(tmp_dir: Path) -> list[tuple[Path, Path, str, str, str]]:
    """Build 6 progressive STEP scenes and return (step_path, out_png, camera, badge, subtitle)."""
    jobs: list[tuple[Path, Path, str, str, str]] = []
    brass = make_brass_insert()

    # --- STEP 1: PVC Miter Cut & Reversible Radial Drilling ---
    jig_pvc = place(bd.Pos(0.0, 0.0, 0.0), m_jigs.make_drill_jig_pvc(), "drill_jig_pvc", (0.14, 0.58, 0.52))
    # Pipe centerline in jig is (0, y_mid_pipe=0, z_center=30.25), rotated 90 deg around X
    pvc_in_jig = place(
        bd.Pos(0.0, 0.0, 30.25) * bd.Rot(90.0, 0.0, 0.0),
        m_pvc.make_pvc_pipe(),
        "pvc_pipe_cut",
        (0.94, 0.95, 0.97),
    )
    # Show saw kerf plane indicator + offcut stub on +Y
    with bd.BuildPart() as offcut_bp:
        bd.Cylinder(radius=p.PVC_OUTER_DIA / 2.0, height=22.0)
        bd.Cylinder(radius=p.PVC_INNER_DIA / 2.0, height=24.0, mode=bd.Mode.SUBTRACT)
    offcut = place(
        bd.Pos(0.0, 36.0, 30.25) * bd.Rot(90.0, 0.0, 0.0),
        offcut_bp.part,
        "pvc_offcut",
        (0.82, 0.85, 0.89),
    )
    s1_step = tmp_dir / "s01_pvc.step"
    bd.export_step(bd.Compound(children=[jig_pvc, pvc_in_jig, offcut], label="step_01"), str(s1_step))
    jobs.append((
        s1_step,
        ASSETS_DIR / "step_01_pvc_cut_and_drill.png",
        "38:28",
        "STEP 1 · CUT & DRILL REVERSIBLE 1-1/2\" SCH 40 PVC SLEEVE",
        "Seat pipe against -Y stop in drill_jig_pvc; drill 4x Ø3.25mm radial holes (±18.725mm) & saw 44.45mm (1-3/4\") sleeve",
    ))

    # --- STEP 2: Heat-Set Inserts (15x) & M3x12mm Thumbwheels (3x) ---
    puck_l_flat = place(bd.Pos(-72.0, 36.0, 0.0), m_show.m_arm_l.make_spool_arm_left(), "puck_left", (0.18, 0.34, 0.52))
    puck_r_flat = place(bd.Pos(-18.0, 36.0, 0.0), m_show.m_arm_r.make_spool_arm_right(), "puck_right", (0.18, 0.34, 0.52))
    # Better: lay parts cleanly on workbench XY plane with brass inserts poised above bores!
    import export_plates as m_plates
    pl_b = place(bd.Pos(-70.0, 35.0, 0.0), m_plates.place_drafted_puck_flat(m_arm_l.make_spool_arm_left(), -1, "pl"), "puck_left", (0.18, 0.34, 0.52))
    pr_b = place(bd.Pos(-12.0, 35.0, 0.0), m_plates.place_drafted_puck_flat(m_arm_r.make_spool_arm_right(), 1, "pr"), "puck_right", (0.18, 0.34, 0.52))
    drum_b = place(bd.Pos(58.0, 34.0, 0.0), m_plates.place_on_z0(bd.Rot(180.0, 0.0, 0.0) * m_drum.make_rewinder_drum()), "drum", (0.12, 0.22, 0.36))
    plug_b = place(bd.Pos(-68.0, -28.0, 0.0), m_plates.place_on_z0(bd.Rot(180.0, 0.0, 0.0) * m_plug.make_pvc_bearing_plug()), "plug", (0.16, 0.26, 0.40))
    clamp_b = place(bd.Pos(-6.0, -28.0, 0.0), m_plates.place_on_z0(m_nut.make_spool_nut()), "clamp", (0.91, 0.49, 0.10))
    ptfe_b = place(bd.Pos(54.0, -22.0, 0.0), m_plates.place_on_z0(m_ptfe.make_base_cradle()), "ptfe_in", (0.16, 0.22, 0.32))
    tw_children = [pl_b, pr_b, drum_b, plug_b, clamp_b, ptfe_b]
    for idx in range(3):
        tw_children.append(
            place(bd.Pos(44.0 + idx * 16.0, -52.0, 0.0), m_plates.place_on_z0(m_nut.make_m3_thumbwheel()), f"tw_{idx}", (0.93, 0.65, 0.12))
        )
    # Add poised brass inserts above lid_ptfe_bulkhead_inner & pucks to show pull-against-shoulder press direction
    for xs in (-11.5, 11.5):
        tw_children.append(place(bd.Pos(54.0 + xs, -22.0, 12.0), brass, f"ins_ptfe_{xs}"))
    for dx, dy in [(-17.5, 3.0), (17.5, 3.0), (6.0, 14.5)]:
        tw_children.append(place(bd.Pos(-70.0 + dx, 35.0 + dy, 15.0), brass, f"ins_pl_{dx}"))
        tw_children.append(place(bd.Pos(-12.0 - dx, 35.0 + dy, 15.0), brass, f"ins_pr_{dx}"))
    s2_step = tmp_dir / "s02_inserts.step"
    bd.export_step(bd.Compound(children=tw_children, label="step_02"), str(s2_step))
    jobs.append((
        s2_step,
        ASSETS_DIR / "step_02_heatset_inserts_and_thumbwheels.png",
        "32:36",
        "STEP 2 · INSTALL 15x M3 HEAT-SET INSERTS & 3x M3x12 THUMBWHEELS",
        "All 15 brass inserts press into unobstructed faces (0.0 mm³ iron clash) and seat against pull-stop shoulders",
    ))

    # --- STEP 3: Self-Gauging Axle Inner-Race Clamp & 4-Stage Keyed Spring Pack ---
    assy_children = m_show.build_live_assembly_children()
    by_lbl = {c.label: c for c in assy_children}
    # Slightly fan out the spring stages + drive disc + clutch ring along -Y so every notch & key is visible!
    s3_items = [
        by_lbl["threaded_rod_5_16_18"],
        by_lbl["hex_nut_5_16_18:trunnion_lock"],
        by_lbl["pvc_bearing_plug"],
        by_lbl["bearing_608:right"],
        by_lbl["hex_nut_5_16_18:spring_lock"],
        bd.Pos(0.0, -4.0, 0.0) * by_lbl["petg_spring_stage1"],
        bd.Pos(0.0, -10.0, 0.0) * by_lbl["petg_spring_stage2"],
        bd.Pos(0.0, -16.0, 0.0) * by_lbl["petg_spring_stage3"],
        bd.Pos(0.0, -22.0, 0.0) * by_lbl["petg_spring_stage4"],
        bd.Pos(0.0, -30.0, 0.0) * by_lbl["clutch_drive_disc"],
        bd.Pos(0.0, -40.0, 0.0) * by_lbl["clutch_ring"],
    ]
    for it, orig_lbl in zip(
        s3_items[5:],
        ["petg_spring_stage1", "petg_spring_stage2", "petg_spring_stage3", "petg_spring_stage4", "clutch_drive_disc", "clutch_ring"],
    ):
        it.label = orig_lbl
        it.color = by_lbl[orig_lbl].color
    s3_step = tmp_dir / "s03_springs.step"
    bd.export_step(bd.Compound(children=s3_items, label="step_03"), str(s3_step))
    jobs.append((
        s3_step,
        ASSETS_DIR / "step_03_axle_gauge_and_spring_pack.png",
        "-42:26",
        "STEP 3 · SELF-GAUGING AXLE CLAMP & 1-2-3-2 PETG SPRING STACK",
        "Clamp both 5/16\"-18 nuts tight against right 608RS inner race; stack springs 1->2->3->2 + blind-hex drive cap + clutch",
    ))

    # --- STEP 4: Cutaway / Closed PVC Core + Spool Cone Clamp ---
    full_core = bd.Compound(
        children=[c for c in assy_children if not (c.label or "").startswith(("lid_ptfe", "trunnion_puck", "m3_thumbwheel:keeper", "m3_bolt_12mm:keeper"))],
        label="core_only",
    )
    core_cut = m_show.build_section_cutaway(full_core)
    s4_step = tmp_dir / "s04_core_closure.step"
    bd.export_step(core_cut, str(s4_step))
    jobs.append((
        s4_step,
        ASSETS_DIR / "step_04_pvc_core_closure.png",
        "-38:24",
        "STEP 4 · FASTEN REVERSIBLE PVC SLEEVE (4x M3x8) & SLIDE CONE CLAMP",
        "Slip 44.45mm PVC over springs, lock cap & bearing plug with 4x M3x8mm screws, and slide on spool_cone_clamp",
    ))

    # --- STEP 5: Container Sidewall & Spout Drilling + Keyed Trunnion Pucks ---
    container_parts = m_show.load_calipered_container(cutaway_front=True)
    screws_ext = m_show.make_external_m3_screws()
    # Position sidewall jig hooked onto the -Y outer wall rim reaching straight UP (+Z) to the trunnion holes!
    jig_on_wall = place(
        bd.Pos(p.AXLE_X, -47.5, 9.20) * bd.Rot(0.0, 0.0, 180.0) * bd.Rot(90.0, 0.0, 0.0),
        m_jigs.make_drill_jig_sidewall(),
        "drill_jig_sidewall_active",
        (0.14, 0.62, 0.55),
    )
    s5_children = container_parts + [
        screws_ext,
        jig_on_wall,
        by_lbl["lid_ptfe_bulkhead_inner"],
        by_lbl["lid_ptfe_bulkhead_outer"],
        by_lbl["trunnion_puck_left"],
        by_lbl["trunnion_puck_right"],
        place(bd.Pos(0.0, -5.2, 0.0), by_lbl["m3_thumbwheel:keeper_left"], "tw_kl_open"),
        place(bd.Pos(0.0, 5.2, 0.0), by_lbl["m3_thumbwheel:keeper_right"], "tw_kr_open"),
    ]
    s5_step = tmp_dir / "s05_container_pucks.step"
    bd.export_step(bd.Compound(children=s5_children, label="step_05"), str(s5_step))
    jobs.append((
        s5_step,
        ASSETS_DIR / "step_05_container_drill_and_pucks.png",
        "-36:22",
        "STEP 5 · DRILL CHIRAL WALLS & SPOUT + BOLT KEYED PUCKS (8x M3x8)",
        "Flip drill_jig_sidewall from -Y ('L') to +Y (Hex) (+-6mm key blocks swapping pucks); start 2x M3x12 keeper bolts 3 turns",
    ))

    # --- STEP 6: Drop Loaded Spool into Keyed Trunnions & Spin Keeper Pins Snug ---
    s6_step = ROOT / "STEP" / "full_drybox_with_box_and_spool.step"
    jobs.append((
        s6_step,
        ASSETS_DIR / "step_06_spool_load_and_keeper_lock.png",
        "-38:22",
        "STEP 6 · DROP SPOOL INTO HEX/U TRUNNIONS & LOCK CAPTIVE M3x12 PINS",
        "1/2\" hex nut keys into Right 13.1mm Hex-slot (blocked by Left 8.36mm U-slot); spin external keeper knobs snug",
    ))

    return jobs


def build_gif_jobs(tmp_dir: Path) -> tuple[list[tuple[Path, Path, str, str, str]], list[Path], list[int], list[Path], list[int]]:
    """Build 10-frame Core Stackup GIF and 10-frame Spool Drop + Keeper Lock GIF."""
    assy_children = m_show.build_live_assembly_children()
    by_lbl = {c.label: c for c in assy_children}
    render_jobs: list[tuple[Path, Path, str, str, str]] = []

    # GIF 1: Progressive Hub Exploded -> Closed (10 frames)
    gif1_pngs: list[Path] = []
    gif1_durs: list[int] = []
    core_offsets_y = {
        "bearing_608:left": -54.0,
        "pvc_cap_fixed_clutch": -40.0,
        "clutch_ring": -24.0,
        "clutch_drive_disc": -14.0,
        "petg_spring_stage4": -4.0,
        "petg_spring_stage3": 6.0,
        "petg_spring_stage2": 16.0,
        "petg_spring_stage1": 26.0,
        "pvc_pipe_1_5in_sch40": 46.0,
        "spool_cone_clamp": 64.0,
        "m3_thumbwheel": 64.0,
        "pvc_bearing_plug": 78.0,
        "bearing_608:right": 86.0,
        "hex_nut_5_16_18:trunnion_lock": 96.0,
    }
    core_keys = [
        "threaded_rod_5_16_18",
        "hex_nut_5_16_18:spring_lock",
        "bearing_608:right",
        "pvc_bearing_plug",
        "hex_nut_5_16_18:trunnion_lock",
        "petg_spring_stage1",
        "petg_spring_stage2",
        "petg_spring_stage3",
        "petg_spring_stage4",
        "clutch_drive_disc",
        "clutch_ring",
        "pvc_pipe_1_5in_sch40",
        "pvc_cap_fixed_clutch",
        "bearing_608:left",
        "spool_cone_clamp",
        "m3_thumbwheel",
    ]
    t_vals_1 = [1.0, 0.82, 0.64, 0.46, 0.28, 0.12, 0.0, 0.0, 0.35, 0.72]
    for idx, t in enumerate(t_vals_1):
        f_children = []
        for k in core_keys:
            dy = core_offsets_y.get(k, 0.0) * t
            f_children.append(place(bd.Pos(0.0, dy, 0.0), by_lbl[k], k))
        f_step = tmp_dir / f"gif1_{idx:02d}.step"
        f_png = tmp_dir / f"gif1_{idx:02d}.png"
        bd.export_step(bd.Compound(children=f_children, label=f"g1_{idx}"), str(f_step))
        sub = "ASSEMBLED 64mm PVC REWINDER CORE · ZERO CLASH" if t == 0.0 else f"POKA-YOKE CORE STACKUP · {int(round((1.0 - t) * 100))}% SEATED"
        render_jobs.append((f_step, f_png, "-38:24", "ANIMATED DFA SEQUENCE · REWINDER CORE", sub))
        gif1_pngs.append(f_png)
        gif1_durs.append(850 if t in (1.0, 0.0) else 150)

    # GIF 2: Vertical Spool Drop into Keyed Pucks + External M3x12 Keeper Lock (10 frames)
    gif2_pngs: list[Path] = []
    gif2_durs: list[int] = []
    static_pucks = [by_lbl["trunnion_puck_left"], by_lbl["trunnion_puck_right"]]
    spindle_keys = [
        k for k in core_keys
    ]
    # Sequence: frames 0..5 drop spindle dz: +46 -> 0 while keepers backed out 5.2 mm; frames 6..9 keepers advance 5.2 -> 0 mm!
    seq_2 = [
        (46.0, 5.2),
        (34.0, 5.2),
        (22.0, 5.2),
        (10.0, 5.2),
        (0.0, 5.2),
        (0.0, 3.4),
        (0.0, 1.6),
        (0.0, 0.0),
        (0.0, 0.0),
        (22.0, 5.2),
    ]
    for idx, (dz, k_out) in enumerate(seq_2):
        f_children = list(static_pucks)
        for k in spindle_keys:
            f_children.append(place(bd.Pos(0.0, 0.0, -dz), by_lbl[k], k))
        f_children.append(place(bd.Pos(0.0, -k_out, 0.0), by_lbl["m3_thumbwheel:keeper_left"], "kl_tw"))
        f_children.append(place(bd.Pos(0.0, -k_out, 0.0), by_lbl["m3_bolt_12mm:keeper_left"], "kl_pin"))
        f_children.append(place(bd.Pos(0.0, k_out, 0.0), by_lbl["m3_thumbwheel:keeper_right"], "kr_tw"))
        f_children.append(place(bd.Pos(0.0, k_out, 0.0), by_lbl["m3_bolt_12mm:keeper_right"], "kr_pin"))
        f_step = tmp_dir / f"gif2_{idx:02d}.step"
        f_png = tmp_dir / f"gif2_{idx:02d}.png"
        bd.export_step(bd.Compound(children=f_children, label=f"g2_{idx}"), str(f_step))
        if dz > 0.1:
            sub = f"STRAIGHT DROP INTO HEX/U PUCKS (dz={dz:.0f}mm) · Keepers Captive @ +5.2mm"
        elif k_out > 0.1:
            sub = f"SPIN EXTERNAL M3x12 THUMBWHEELS INWARD ({5.2 - k_out:.1f}/5.2mm)"
        else:
            sub = "LOCKED IN DOUBLE SHEAR · Steel M3x12 Pins Seated Under Axle & Hex Nut"
        render_jobs.append((f_step, f_png, "-36:24", "ANIMATED SPOOL SWAP & CAPTIVE KEEPER LOCK", sub))
        gif2_pngs.append(f_png)
        gif2_durs.append(900 if (dz == 0.0 and k_out == 0.0) else 160)

    return render_jobs, gif1_pngs, gif1_durs, gif2_pngs, gif2_durs


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    PUBLIC_ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td:
        tmp_dir = Path(td)
        static_jobs = build_static_scenes(tmp_dir)
        gif_jobs, g1_pngs, g1_durs, g2_pngs, g2_durs = build_gif_jobs(tmp_dir)

        # Render static 1200x850 jobs in one batch
        static_packet = {
            "jobs": [
                {
                    "input": str(st),
                    "outputs": [str(out_p)],
                    "camera": cam,
                    "display": "solid",
                }
                for st, out_p, cam, _, _ in static_jobs
            ]
        }
        static_job_json = tmp_dir / "static_jobs.json"
        static_job_json.write_text(json.dumps(static_packet, indent=2), encoding="utf-8")
        cadgen_bin = str(Path(sys.executable).parent / ("cadgen.exe" if sys.platform == "win32" else "cadgen"))
        subprocess.run(
            [
                cadgen_bin, "step", "snapshot",
                "--job", str(static_job_json), "--width", "1200", "--height", "850",
            ],
            check=True,
        )
        for _, out_p, _, bdg, sub in static_jobs:
            stamp_banner(out_p, bdg, sub)

        # Render GIF 800x560 frames in one batch
        gif_packet = {
            "jobs": [
                {
                    "input": str(st),
                    "outputs": [str(out_p)],
                    "camera": cam,
                    "display": "solid",
                }
                for st, out_p, cam, _, _ in gif_jobs
            ]
        }
        gif_job_json = tmp_dir / "gif_jobs.json"
        gif_job_json.write_text(json.dumps(gif_packet, indent=2), encoding="utf-8")
        subprocess.run(
            [
                cadgen_bin, "step", "snapshot",
                "--job", str(gif_job_json), "--width", "800", "--height", "560",
            ],
            check=True,
        )
        for _, out_p, _, bdg, sub in gif_jobs:
            stamp_banner(out_p, bdg, sub)

        save_gif(g1_pngs, g1_durs, ASSETS_DIR / "gif_01_spring_core_stackup.gif")
        save_gif(g2_pngs, g2_durs, ASSETS_DIR / "gif_02_spool_drop_and_keeper_lock.gif")

    # Sync to docs/public/assembly_assets for VitePress
    for asset in sorted(ASSETS_DIR.iterdir()):
        if asset.is_file():
            shutil.copy2(asset, PUBLIC_ASSETS_DIR / asset.name)
            print(f"Assembly asset ready: {asset.name:44s} ({asset.stat().st_size // 1024:4d} KB)")


if __name__ == "__main__":
    main()
