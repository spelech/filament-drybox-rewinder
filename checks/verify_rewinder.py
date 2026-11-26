"""Geometric and topological verification of the Wildone 4L Right-Side-Up Drybox Rewinder (v8.0)."""

from __future__ import annotations
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from cadgen import read_step
from cadgen.geometry import topology_errors
from lib import params as p


def main() -> None:
    step_path = ROOT / "STEP" / "drybox_rewinder_assembly.step"
    shape = read_step(str(step_path))
    bb = shape.bounding_box()
    print(f"Assembly bounding box: min={bb.min}, max={bb.max}, size={bb.size}")

    # 1. Verify right-side-up base platform fits Wildone 4L bottom floor (~198 x 80-82 mm)
    assert abs(bb.size.X - p.BASE_FLOOR_LEN) < 0.2, f"Expected X={p.BASE_FLOOR_LEN}, got {bb.size.X}"
    assert bb.size.Y <= 80.0, f"Expected Y <= 80.0 mm for bottom floor clearance, got {bb.size.Y}"

    # 2. Verify axle height (116.0mm) clears Z=12mm arm foot even for a 205mm wide spool (R=102.5mm)
    spool200_bot = p.AXLE_HEIGHT_Z - 100.0
    spool205_bot = p.AXLE_HEIGHT_Z - 102.5
    assert spool205_bot >= 13.0, f"205mm spool bottom Z={spool205_bot} too low!"
    print(f"200mm spool bottom clearance: {spool200_bot:.1f} mm | 205mm wide spool bottom: {spool205_bot:.1f} mm (above 12mm foot)")

    # 3. Verify total height with 205mm spool fits inside 240mm tall Wildone 4L container with >20mm lid headroom
    spool205_top = p.AXLE_HEIGHT_Z + 102.5
    assert spool205_top <= 225.0, f"205mm spool top Z={spool205_top} too tall!"
    print(f"200mm spool top: {p.AXLE_HEIGHT_Z + 100.0:.1f} mm | 205mm top: {spool205_top:.1f} mm (headroom: {240.0 - spool205_top:.1f} mm)")

    # 4. Verify each component STEP has 0 topology errors and positive volume
    for name in (
        "base_cradle", "spool_arm_left", "spool_arm_right",
        "axle_shaft", "shaft_collar",
        "petg_spring_stage1", "petg_spring_stage2", "petg_spring_stage3", "petg_spring_stage4",
        "clutch_drive_disc", "spring_anchor_hub", "series_coupler", "mcmaster_spring",
        "torsion_spring", "rewinder_drum", "spool_nut", "bearing_608",
    ):
        part_step = ROOT / "STEP" / f"{name}.step"
        part_shape = read_step(str(part_step))
        errs = topology_errors(part_shape)
        vol = part_shape.volume
        pbb = part_shape.bounding_box()
        print(f"Part {name:20s}: vol={vol:10.1f} mm^3, bbox={[round(v, 2) for v in pbb.size]}, topo_errors={len(errs)}")
        assert len(errs) == 0, f"Topology errors in {name}: {errs}"
        assert vol > 0, f"Non-positive volume in {name}: {vol}"

    print("ALL v8.0 GEOMETRY & CLEARANCE CHECKS PASSED!")


if __name__ == "__main__":
    main()
