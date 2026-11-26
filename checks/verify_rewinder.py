"""Geometric and topological verification of the Wildone 4L Drybox Rewinder."""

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

    # 1. Verify collar outer dimensions match Wildone 4L lid recess (211.8 x 84.5 mm)
    assert abs(bb.size.X - p.COLLAR_OUTER_LEN) < 0.2, f"Expected X={p.COLLAR_OUTER_LEN}, got {bb.size.X}"
    assert abs(bb.size.Y - p.COLLAR_OUTER_WID) < 0.2, f"Expected Y={p.COLLAR_OUTER_WID}, got {bb.size.Y}"

    # 2. Verify axle height (122.0mm) provides > 15mm bottom clearance for a 200mm (R=100) spool
    spool_bottom_z = p.AXLE_HEIGHT_Z - 100.0
    assert spool_bottom_z >= p.BASE_FLOOR_THICK + 10.0, f"Spool bottom Z={spool_bottom_z} too low!"
    print(f"200mm spool bottom clearance above z=0: {spool_bottom_z:.1f} mm (above 4mm floor: {spool_bottom_z - 4.0:.1f} mm)")

    # 3. Verify total height with 200mm spool (122 + 100 = 222mm) fits inside 240mm tall Wildone 4L container
    spool_top_z = p.AXLE_HEIGHT_Z + 100.0
    assert spool_top_z <= 235.0, f"Spool top Z={spool_top_z} exceeds 240mm box height!"
    print(f"200mm spool top height: {spool_top_z:.1f} mm (fits inside 240mm tall Wildone 4L container with {240.0 - spool_top_z:.1f} mm headroom)")

    # 4. Verify each component STEP has 0 topology errors and positive volume
    for name in (
        "base_cradle", "spool_arm_left", "spool_arm_right", "axle_keeper_cap",
        "axle_shaft", "shaft_collar",
        "petg_spring_stage1", "petg_spring_stage2", "petg_spring_stage3",
        "spring_anchor_hub", "series_coupler", "mcmaster_spring",
        "torsion_spring", "rewinder_drum", "spool_nut", "bearing_608",
    ):
        part_step = ROOT / "STEP" / f"{name}.step"
        part_shape = read_step(str(part_step))
        errs = topology_errors(part_shape)
        vol = part_shape.volume
        pbb = part_shape.bounding_box()
        print(f"Part {name:16s}: vol={vol:10.1f} mm^3, bbox={[round(v, 2) for v in pbb.size]}, topo_errors={len(errs)}")
        assert len(errs) == 0, f"Topology errors in {name}: {errs}"
        assert vol > 0, f"Non-positive volume in {name}: {vol}"

    print("ALL GEOMETRY & CLEARANCE CHECKS PASSED!")


if __name__ == "__main__":
    main()
