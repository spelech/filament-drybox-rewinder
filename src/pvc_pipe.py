"""Off-The-Shelf Drum Core: 1-1/2" Schedule 40 PVC Pipe Sleeve cut to 1-3/4 in. (44.45 mm) (v9.0)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_pvc_pipe() -> bd.Part:
    # Standard Home Depot / Lowe's 1-1/2" Schedule 40 PVC Pipe (ASTM D1785):
    # - Exact OD = 1.900" (48.26 mm), nominal ID = 40.64 mm (3.81 mm wall)
    # - Straight cut to 1-3/4" (44.45 mm), spanning z_hub = -32.00 to +12.45 mm (centered at z_hub = -9.775 mm)
    # - 2x countersunk M3 holes near -Z end (z_local = -18.475 -> z_hub = -28.25 mm) for pvc_bearing_plug
    # - 2x M3 lock holes near +Z end (z_local = +19.225 -> z_hub = +9.45 mm) inside pvc_cap_fixed_clutch socket
    r_out = p.PVC_OUTER_DIA / 2.0
    r_in = p.PVC_INNER_DIA / 2.0
    half_len = p.PVC_CUT_LEN / 2.0

    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XY.offset(-half_len)):
            bd.Circle(r_out)
            bd.Circle(r_in, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=p.PVC_CUT_LEN)

        # 100% End-to-End Symmetric M3 radial lock holes at z_local = +-18.725 mm (exact 3.50 mm from BOTH ends -> impossible to install PVC backwards!)
        for z_h in (-18.725, 18.725):
            with bd.Locations((0.0, 0.0, z_h)):
                bd.Cylinder(radius=p.M3_CLEAR_DIA / 2.0, height=p.PVC_OUTER_DIA + 4.0, rotation=(0.0, 90.0, 0.0), mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "pvc_pipe_1_5in_sch40"
    part.color = bd.Color(0.93, 0.94, 0.96)
    return part


@step(out="../STEP/pvc_pipe.step")
@stl(out="../STL/pvc_pipe.stl")
def pvc_pipe() -> bd.Part:
    return make_pvc_pipe()


if __name__ == "__main__":
    pvc_pipe()
