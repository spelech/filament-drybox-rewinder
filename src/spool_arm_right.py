"""Right-Side-Up Flat-Printable Right (+Y) Frame with Bayonet J-Hook 5/16"-18 Hex-Nut Anti-Lift Saddle (v8.0)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_right() -> bd.Part:
    # Flat-printable Right (+Y) A-frame for Right-Side-Up Wildone 4L Drybox:
    # - Outer flat face at Y = +39.5 mm (prints 100% flat on bed with ZERO supports!).
    # - Wide 80.0 mm A-frame base with 7.0 mm bottom foot bolting coaxially to base_cradle at X = +-28.0 mm.
    # - Bayonet J-Hook Hex-Nut Saddle (Y = +30.8..+39.5 mm, Z = 102.0..129.0 mm):
    #   - Drop the 5/16"-18 hex nut (12.70 mm AF, 14.66 mm corners, flat-top orientation) down the 15.2 mm wide
    #     rear entry chute (X = -15.5 mm), then slide +X into the 13.05 mm tall horizontal hex channel to X = 0.0!
    #   - Captive top & bottom flats lock rotation (zero shaft collars!) AND solid 6.5 mm top roof over X = 0
    #     blocks ANY upward spool lift-off on empty spools (zero keeper clips or top screws!).
    y_outer = p.ARM_OUTER_Y     # +39.5 mm
    web_thick = p.ARM_WEB_THICK # 4.0 mm (Y = +35.5 to +39.5 mm)
    foot_thick = 7.0            # Y = +32.5 to +39.5 mm (centered at Y = +36.0 mm!)
    z_bot = p.BASE_FLOOR_THICK  # 5.0 mm
    z_foot_top = 12.0           # 7.0 mm tall bottom crossbar
    z_top = p.TOWER_TOP_Z       # 129.0 mm

    with bd.BuildPart() as bp:
        # 1. 4.0 mm thick wide-stance A-frame truss web (Y = +35.5 to +39.5 mm)
        with bd.BuildSketch(bd.Plane.XZ):
            with bd.BuildLine():
                pts = [
                    (-40.0, z_bot),
                    (40.0, z_bot),
                    (15.0, z_top),
                    (-26.0, z_top),
                    (-40.0, z_bot),
                ]
                bd.Polyline(pts)
            bd.make_face()
            bd.fillet(bd.vertices(), radius=2.5)

            # Dual A-frame truss windows exposing M3 hex-nut pockets at X = +-28.0 mm
            with bd.BuildLine():
                w_r = [(5.5, z_foot_top), (33.5, z_foot_top), (10.5, 95.0), (5.5, 95.0), (5.5, z_foot_top)]
                bd.Polyline(w_r)
            bd.make_face(mode=bd.Mode.SUBTRACT)
            with bd.BuildLine():
                w_l = [(-5.5, z_foot_top), (-33.5, z_foot_top), (-18.0, 95.0), (-5.5, 95.0), (-5.5, z_foot_top)]
                bd.Polyline(w_l)
            bd.make_face(mode=bd.Mode.SUBTRACT)

        bd.extrude(amount=web_thick)
        bp.part = bd.Pos(0.0, y_outer, 0.0) * bp.part

        # 2. 7.0 mm thick x 7.0 mm tall bottom mounting foot (X = -40..+40 mm, Y = +32.5..+39.5 mm, Z = 5..12 mm)
        with bd.Locations((0.0, y_outer - foot_thick / 2.0, (z_bot + z_foot_top) / 2.0)):
            bd.Box(80.0, foot_thick, z_foot_top - z_bot)

        # 3. Coaxial Vertical M3 Screw Holes (d=3.4mm) + Top-Loading M3 Hex-Nut Pockets at (X = +-28.0, Y = +36.0)
        for x_hole in (-28.0, 28.0):
            with bd.Locations((x_hole, 36.0, 7.0)):
                bd.Cylinder(radius=1.7, height=5.0, mode=bd.Mode.SUBTRACT)
            with bd.BuildSketch(bd.Plane.XY.offset(9.0)):
                with bd.Locations((x_hole, 36.0)):
                    bd.RegularPolygon(radius=3.18, side_count=6, major_radius=True)
            bd.extrude(amount=3.5, mode=bd.Mode.SUBTRACT)

        # 4. Top Bayonet J-Hook Hex Boss (Y = +30.8..+39.5 mm -> 8.7 mm thick, X = -26.5..+15.0 mm, Z = 102.0..129.0 mm)
        with bd.Locations((-5.75, 35.15, 115.5)):
            bd.Box(41.5, 8.7, 27.0)

        # 5. Blind Bayonet J-Hook 5/16"-18 Hex-Nut Channel (cuts Y = +30.6..+38.0 mm, leaving 1.5mm solid outer wall)
        #    - Captive 13.05 mm AF hex stop at X = 0.0, Z = 116.0 mm (0-deg orientation: horizontal flats top & bottom!)
        #    - Horizontal 13.05 mm tall slide channel from X = -15.5 to 0.0 mm
        #    - Rear vertical entry chute at X = -15.5 mm (15.2 mm wide clears 14.66 mm nut corners cleanly!)
        hex_af = p.HEX_NUT_POCKET_AF              # 13.05 mm
        hex_r_major = hex_af / math.sqrt(3.0)     # 7.534 mm
        with bd.BuildSketch(bd.Plane.XZ.offset(-38.0)):
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z)):
                bd.RegularPolygon(radius=hex_r_major, side_count=6, major_radius=True)
        bd.extrude(amount=7.5, mode=bd.Mode.SUBTRACT)
        with bd.Locations((-7.75, 34.3, p.AXLE_HEIGHT_Z)):
            bd.Box(15.5, 7.5, hex_af, mode=bd.Mode.SUBTRACT)
        with bd.Locations((-15.5, 34.3, (p.AXLE_HEIGHT_Z + z_top) / 2.0 + 1.0)):
            bd.Box(15.2, 7.5, z_top - p.AXLE_HEIGHT_Z + 4.0, mode=bd.Mode.SUBTRACT)
        # Smooth corner entry pocket at bottom of rear chute (X = -15.5, Z = 116.0)
        with bd.Locations((-15.5, 34.3, p.AXLE_HEIGHT_Z)):
            bd.Box(15.2, 7.5, hex_af, mode=bd.Mode.SUBTRACT)

        # 6. 3.4 mm inspection / push-out port through +Y outer wall at (X = 0.0, Z = 116.0 mm)
        with bd.Locations((0.0, 38.8, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(radius=1.7, height=4.0, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "spool_arm_right"
    part.color = bd.Color(0.26, 0.29, 0.34)
    return part


@step(out="../STEP/spool_arm_right.step")
@stl(out="../STL/spool_arm_right.stl")
def spool_arm_right() -> bd.Part:
    return make_spool_arm_right()


if __name__ == "__main__":
    spool_arm_right()
