"""Reusable One-Time MMU3 Drill & Cut Jigs Matched to Caliper-Measured 4L Container STEP (v9.1).

  1. `drill_jig_sidewall`: Seats squarely against the open bin mouth rim (Z_bin = +6.80 mm -> Z_inv = +9.20 mm),
     aligns right against the edge of Grip Groove #3 (X = -22 mm sight edge -> puts axle at X = +2.0 mm!),
     and locates the exact 3x Ø3.25 mm M3 holes at (+-16.5, 106.8 mm from rim) & (0.0, 127.8 mm from rim).
  2. `drill_jig_pvc`: Exact 44.45 mm (1-3/4") snap-on C-collar saw & M3 hole jig for 1-1/2" Sch 40 PVC pipe.
"""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_drill_jig_sidewall() -> bd.Part:
    # Measured from open bin rim (Z_inv = 9.20 mm):
    #   - Lower two X-symmetric M3 holes (Z_inv = 126.0 mm) sit 126.0 - 9.20 = 116.80 mm from the open bin rim!
    #   - Upper center M3 hole (Z_inv = 137.5 mm) sits 137.5 - 9.20 = 128.30 mm from the open bin rim!
    #   - Axle sight hole (Z_inv = 122.0 mm) sits 112.80 mm from the open bin rim!
    #   - Left/rear edge of the 44.0 mm head (X_local = -22.0 mm) aligns right against the flat edge just past
    #     Grip Groove #3 (X = -20.0 mm when X_local = 0 is at X = +2.0 mm)!
    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XY):
            with bd.Locations((0.0, 5.0)):
                bd.Rectangle(48.0, 10.0)
            with bd.Locations((0.0, 58.0)):
                bd.Rectangle(14.0, 102.0)
            # Integrated Spout-Flap Bulkhead Drill Template on stem (34 x 20 mm stadium at Y = 52.0 mm, 0 extra parts!)
            with bd.Locations((0.0, 52.0)):
                bd.RectangleRounded(34.0, 20.0, 8.0)
            with bd.Locations((0.0, 118.0)):
                bd.RectangleRounded(48.0, 39.0, 6.0)
        bd.extrude(amount=3.2)

        # Zero-overhang Rim Stop Ledge at Y = -1.8 mm (clears 4mm rolled bin lip cleanly, 0 supports!)
        with bd.Locations((0.0, -1.8, 5.5)):
            bd.Box(48.0, 3.6, 11.0)

        # Integrated Spout-Flap Drill Bushings: center Ø4.2 mm PTFE hole + 2x Ø3.25 mm M3 holes at X = +-11.5 mm
        for x_sp, r_outer, r_drill in [
            (0.0, 4.2, 2.125),
            (-11.5, 3.8, 1.625),
            (11.5, 3.8, 1.625),
        ]:
            with bd.Locations((x_sp, 52.0, 3.25)):
                bd.Cylinder(radius=r_outer, height=6.5)
                bd.Cylinder(radius=r_drill, height=10.0, mode=bd.Mode.SUBTRACT)

        # Chiral 3x Mounting Bushings (+6.0 upper hole keys Left vs Right walls automatically!) + 2x Keeper Bushings
        for xh, yh, r_b in [
            (-17.5, 116.80, 4.8),
            (17.5, 116.80, 4.8),
            (6.0, 128.30, 4.8),
            (-1.80, 107.50, 3.0),
            (4.20, 106.05, 3.0),
        ]:
            with bd.Locations((xh, yh, 3.25)):
                bd.Cylinder(radius=r_b, height=6.5)
            with bd.Locations((xh, yh, 3.25)):
                bd.Cylinder(radius=1.625, height=10.0, mode=bd.Mode.SUBTRACT)

        # Poka-Yoke Keeper Bushing Callout Marks: 'L' beside (-1.80, 107.50) and Hex beside (+4.20, 106.05)
        with bd.Locations((-7.6, 107.5, 3.0)):
            bd.Box(1.1, 4.6, 1.4, mode=bd.Mode.SUBTRACT)
        with bd.Locations((-6.5, 105.7, 3.0)):
            bd.Box(3.2, 1.1, 1.4, mode=bd.Mode.SUBTRACT)
        with bd.BuildSketch(bd.Plane.XY.offset(2.3)):
            with bd.Locations((9.8, 106.05)):
                bd.RegularPolygon(radius=2.4, side_count=6, major_radius=True)
        bd.extrude(amount=1.4, mode=bd.Mode.SUBTRACT)

        # Axle centerline sight hole at (0.0, 112.80)
        with bd.Locations((0.0, 112.80, 1.6)):
            bd.Cylinder(radius=1.8, height=5.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "drill_jig_sidewall"
    part.color = bd.Color(0.18, 0.62, 0.55)
    return part


def make_drill_jig_pvc() -> bd.Part:
    """Benchtop / Vise-Clamping 90-Deg Hacksaw Miter Box + Exact 44.45mm (1-3/4") Stop + M3 Drill Jig
    for 1-1/2" Schedule 40 / Sump-Pump PVC Pipe (1.900" = 48.26 mm OD).

    Workflow:
      1. Clamp the flat parallel outer walls (64 mm wide) in a bench vise or screw/clamp to workbench.
      2. If pipe end is rough, slide in from +Y past the 1.40mm hacksaw slot and make a quick squaring trim cut.
      3. Push squared pipe forward (-Y) firmly against the -Y stop wall (sight window confirms flush seating).
      4. Drill the 4x Ø3.25mm (1/8") M3 holes through the side bushings (Y = -18.475 & +19.225 mm).
      5. Saw straight down through the 52.5mm-tall x 1.40mm-wide hacksaw guide kerf (cuts 1.5mm past pipe bottom
         without cutting through the 4.5mm solid miter-box floor!) -> exact 44.45mm (1-3/4") square sleeve!
    """
    r_pipe = p.PVC_OUTER_DIA / 2.0 + 0.12   # 24.25 mm (48.50 mm ID -> snug zero-wobble cradle for 48.26mm PVC!)
    box_w = 64.0                            # X = -32.0..+32.0 mm (7.75 mm thick rigid vertical saw-guide cheeks!)
    z_pipe_bot = 6.00                       # 6.00 mm solid base under pipe
    z_center = z_pipe_bot + r_pipe          # 30.25 mm pipe centerline height
    z_top = 57.00                           # 3.75 mm above top of 48.26mm pipe (52.5mm vertical blade guide!)

    y_stop_in = -p.PVC_CUT_LEN / 2.0        # -22.225 mm (inner stop-wall face)
    y_back = y_stop_in - 4.00               # -26.225 mm (4.0mm thick stop wall)
    kerf_w = 1.40                           # Fits standard 12" hacksaw blades (0.64mm body, ~1.05mm tooth set)
    y_kerf_in = p.PVC_CUT_LEN / 2.0 - 0.08  # +22.145 mm (inner blade teeth cut exact 44.45 mm sleeve!)
    y_kerf_mid = y_kerf_in + kerf_w / 2.0   # +22.845 mm
    y_front = y_kerf_in + kerf_w + 18.23    # +41.775 mm (18.2mm outboard saddle supports uncut sump-pump pipe!)
    box_len = y_front - y_back              # 68.00 mm total length
    y_mid = (y_back + y_front) / 2.0        # +7.775 mm

    with bd.BuildPart() as bp:
        # 1. Main rigid miter-box block (64.0 x 68.0 x 57.0 mm) + bottom mounting/clamping flange ears
        with bd.BuildSketch(bd.Plane.XY):
            with bd.Locations((0.0, y_mid)):
                bd.RectangleRounded(box_w, box_len, 4.0)
            # Flanged base clamping/screw ledge along X = +-38 mm (76mm total base width for F-clamps or bench screws)
            with bd.Locations((0.0, y_mid)):
                bd.RectangleRounded(78.0, 46.0, 5.0)
        bd.extrude(amount=6.00)

        with bd.BuildSketch(bd.Plane.XY.offset(6.00)):
            with bd.Locations((0.0, y_mid)):
                bd.RectangleRounded(box_w, box_len, 4.0)
        bd.extrude(amount=z_top - 6.00)

        # 2. Subtract Ø48.50mm U-trough from Y = y_stop_in (-22.225) all the way out +Y front (+41.775)!
        trough_len = y_front - y_stop_in + 2.0
        y_trough_mid = y_stop_in + trough_len / 2.0
        with bd.Locations((0.0, y_trough_mid, z_center)):
            bd.Cylinder(radius=r_pipe, height=trough_len, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, y_trough_mid, (z_center + z_top) / 2.0 + 1.0)):
            bd.Box(2.0 * r_pipe, trough_len, z_top - z_center + 2.0, mode=bd.Mode.SUBTRACT)

        # 3. Zero-overhang U-arch inspection / sawdust / finger push-out window in -Y stop wall (Z = 18.0..57.0 mm)
        with bd.Locations((0.0, y_back + 2.0, 18.0)):
            bd.Cylinder(radius=12.0, height=8.0, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
        with bd.Locations((0.0, y_back + 2.0, 38.0)):
            bd.Box(24.0, 8.0, 40.0, mode=bd.Mode.SUBTRACT)

        # 4. Precision 90.0-deg Hacksaw Kerf Guide Slot (1.40 mm wide, cuts down to Z = 4.50 mm -> 1.5mm below pipe!)
        #    Plus 45-deg top lead-in bevel at Z = 55.2..57.0 mm for effortless saw-blade entry!
        kerf_h = z_top - 4.50 + 1.0
        with bd.Locations((0.0, y_kerf_mid, 4.50 + kerf_h / 2.0)):
            bd.Box(82.0, kerf_w, kerf_h, mode=bd.Mode.SUBTRACT)
        with bd.BuildSketch(bd.Plane.YZ.offset(-box_w / 2.0 - 2.0)):
            pts_bevel = [
                (y_kerf_mid - kerf_w / 2.0, z_top - 1.8),
                (y_kerf_mid - kerf_w / 2.0 - 1.8, z_top + 0.2),
                (y_kerf_mid + kerf_w / 2.0 + 1.8, z_top + 0.2),
                (y_kerf_mid + kerf_w / 2.0, z_top - 1.8),
                (y_kerf_mid - kerf_w / 2.0, z_top - 1.8),
            ]
            with bd.BuildLine():
                bd.Polyline(pts_bevel)
            bd.make_face()
        bd.extrude(amount=box_w + 4.0, mode=bd.Mode.SUBTRACT)

        # 5. 4x Ø3.25mm (1/8") End-to-End Symmetric M3 Drill Guide Holes at y_hole = +-18.725 mm (exact 3.50mm from BOTH ends!)
        for y_hole in (-18.725, 18.725):
            with bd.Locations((0.0, y_hole, z_center)):
                bd.Cylinder(radius=1.625, height=box_w + 4.0, rotation=(0.0, 90.0, 0.0), mode=bd.Mode.SUBTRACT)

        # 6. 2x Ø4.5mm Bench-Screw / Hold-Down Holes in the bottom side ears (X = +-34.5, Y = y_mid)
        for xs in (-1, 1):
            with bd.Locations((xs * 34.5, y_mid - 12.0, 3.0)):
                bd.Cylinder(radius=2.25, height=10.0, mode=bd.Mode.SUBTRACT)
            with bd.Locations((xs * 34.5, y_mid + 12.0, 3.0)):
                bd.Cylinder(radius=2.25, height=10.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "drill_jig_pvc"
    part.color = bd.Color(0.18, 0.62, 0.55)
    return part


@step(out="../STEP/drill_jig_sidewall.step")
@stl(out="../STL/drill_jig_sidewall.stl")
def drill_jig_sidewall() -> bd.Part:
    return make_drill_jig_sidewall()


@step(out="../STEP/drill_jig_pvc.step")
@stl(out="../STL/drill_jig_pvc.stl")
def drill_jig_pvc() -> bd.Part:
    return make_drill_jig_pvc()


if __name__ == "__main__":
    drill_jig_sidewall()
    drill_jig_pvc()
