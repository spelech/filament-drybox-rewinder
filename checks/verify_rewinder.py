"""Geometric and topological verification of the Wildone 4L PVC-Core + M3 Trunnion Rewinder (v9.0)."""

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

    # 1. Verify overall Y span including external M3 keeper thumbwheels stays inside the 104.6mm container lid footprint!
    assert 84.0 <= bb.size.Y <= 101.0, f"Expected Y span in [84.0, 101.0] (< 104.6mm lid), got {bb.size.Y}"

    # 2. Verify axle height (122.0mm) clears Z=10mm inner PTFE funnel even for a 205mm wide spool (R=102.5mm)
    spool205_bot = p.AXLE_HEIGHT_Z - 102.5
    spool205_top = p.AXLE_HEIGHT_Z + 102.5
    assert spool205_bot >= 18.0, f"205mm spool bottom Z={spool205_bot} too low!"
    assert spool205_top <= 230.0, f"205mm spool top Z={spool205_top} too tall!"
    print(f"205mm spool Z range: [{spool205_bot:.1f}, {spool205_top:.1f}] mm (clears lid Z=10mm & container top Z=240mm)")

    # 3. Verify every v9.0 component STEP has 0 topology errors and positive volume
    for name in (
        "base_cradle", "lid_ptfe_bulkhead_outer",
        "spool_arm_left", "spool_arm_right",
        "axle_shaft", "shaft_collar",
        "pvc_pipe", "pvc_bearing_plug",
        "petg_spring_stage1", "petg_spring_stage2", "petg_spring_stage3", "petg_spring_stage4",
        "clutch_drive_disc", "torsion_spring",
        "rewinder_drum", "spool_nut", "m3_thumbwheel", "bearing_608",
        "drill_jig_sidewall", "drill_jig_pvc",
    ):
        part_step = ROOT / "STEP" / f"{name}.step"
        part_shape = read_step(str(part_step))
        errs = topology_errors(part_shape)
        vol = part_shape.volume
        pbb = part_shape.bounding_box()
        print(f"Part {name:24s}: vol={vol:10.1f} mm^3, bbox={[round(v, 2) for v in pbb.size]}, topo_errors={len(errs)}")
        assert len(errs) == 0, f"Topology errors in {name}: {errs}"
        assert vol > 0, f"Non-positive volume in {name}: {vol}"

    print("ALL v9.0 GEOMETRY & TOPOLOGY CHECKS PASSED!")


if __name__ == "__main__":
    main()
