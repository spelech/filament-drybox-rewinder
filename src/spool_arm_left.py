"""Right-Side-Up Flat-Printable Left (-Y) Wall-Braced Frame with Bayonet J-Hook Anti-Lift-Off Saddle (v8.0)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_arm_left() -> bd.Part:
    # Flat-printable Left (-Y) A-frame for Right-Side-Up Wildone 4L Drybox:
    # - Outer flat face at Y = -39.5 mm (prints 100% flat on bed with ZERO supports!).
    # - Wide 80.0 mm A-frame base (X = -40..+40 mm) with 7.0mm thick bottom crossbar (Y = -39.5..-32.5 mm, Z = 5..12mm)
    #   bolting coaxially to base_cradle with 2x M3 screws + top-loading hex-nut pockets at X = +-28.0 mm!
    # - Bayonet J-Hook Anti-Lift-Off Axle Saddle at Z = 116.0 mm:
    #   - Drop 5/16" rod down rear chute (X = -15.5 mm), slide +X into captive circular pocket at X = 0.0 mm.
    #   - Solid 8.8 mm roof directly above X = 0 physically blocks upward spool lift-off on empty spools (0 clips!).
    y_outer = -p.ARM_OUTER_Y    # -39.5 mm
    web_thick = p.ARM_WEB_THICK # 4.0 mm (Y = -39.5 to -35.5 mm)
    foot_thick = 7.0            # Y = -39.5 to -32.5 mm (centered at Y = -36.0 mm!)
    z_bot = p.BASE_FLOOR_THICK  # 5.0 mm
    z_foot_top = 12.0           # 7.0 mm tall bottom crossbar
    z_top = p.TOWER_TOP_Z       # 129.0 mm

    with bd.BuildPart() as bp:
        # 1. 4.0 mm thick wide-stance A-frame truss web (Y = -39.5 to -35.5 mm)
        with bd.BuildSketch(bd.Plane.XZ):
            with bd.BuildLine():
                pts = [
                    (-40.0, z_bot),
                    (40.0, z_bot),
                    (15.0, z_top),
                    (-22.0, z_top),
                    (-40.0, z_bot),
                ]
                bd.Polyline(pts)
            bd.make_face()
            bd.fillet(bd.vertices(), radius=2.5)

            # Dual A-frame truss windows starting at z_foot_top = 12.0 mm (exposes M3 nut pockets at X = +-28.0 mm!)
            with bd.BuildLine():
                w_r = [(5.5, z_foot_top), (33.5, z_foot_top), (10.5, 95.0), (5.5, 95.0), (5.5, z_foot_top)]
                bd.Polyline(w_r)
            bd.make_face(mode=bd.Mode.SUBTRACT)
            with bd.BuildLine():
                w_l = [(-5.5, z_foot_top), (-33.5, z_foot_top), (-16.0, 95.0), (-5.5, 95.0), (-5.5, z_foot_top)]
                bd.Polyline(w_l)
            bd.make_face(mode=bd.Mode.SUBTRACT)

        bd.extrude(amount=web_thick)
        bp.part = bd.Pos(0.0, y_outer + web_thick, 0.0) * bp.part

        # 2. 7.0 mm thick x 7.0 mm tall bottom mounting foot (X = -40..+40 mm, Y = -39.5..-32.5 mm, Z = 5..12 mm)
        with bd.Locations((0.0, y_outer + foot_thick / 2.0, (z_bot + z_foot_top) / 2.0)):
            bd.Box(80.0, foot_thick, z_foot_top - z_bot)

        # 3. Coaxial Vertical M3 Screw Holes (d=3.4mm) + Top-Loading M3 Hex-Nut Pockets at (X = +-28.0, Y = -36.0)
        for x_hole in (-28.0, 28.0):
            with bd.Locations((x_hole, -36.0, 7.0)):
                bd.Cylinder(radius=1.7, height=5.0, mode=bd.Mode.SUBTRACT)
            with bd.BuildSketch(bd.Plane.XY.offset(9.0)):
                with bd.Locations((x_hole, -36.0)):
                    bd.RegularPolygon(radius=3.18, side_count=6, major_radius=True)
            bd.extrude(amount=3.5, mode=bd.Mode.SUBTRACT)

        # 4. Top Bayonet J-Hook Axle Boss (Y = -39.5..-34.5 mm, X = -22.5..+15.0 mm, Z = 104.0..129.0 mm)
        with bd.Locations((-3.75, -37.0, 116.5)):
            bd.Box(37.5, 5.0, 25.0)

        # 5. Blind 8.4mm Bayonet J-Hook Axle Slot (cuts Y = -38.0..-34.2 mm, leaving 1.5mm solid outer wall at -39.5)
        #    - Rear vertical entry chute at X = -15.5 mm (Z = 116.0..131.0 mm)
        #    - Horizontal lock channel from X = -15.5 to X = 0.0 mm at Z = 116.0 mm (solid roof above X = 0!)
        slot_w = p.AXLE_PIN_DIA + 0.46  # 8.40 mm
        with bd.Locations((0.0, -36.1, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(radius=slot_w / 2.0, height=4.0, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
        with bd.Locations((-15.5, -36.1, p.AXLE_HEIGHT_Z)):
            bd.Cylinder(radius=slot_w / 2.0, height=4.0, rotation=(90.0, 0.0, 0.0), mode=bd.Mode.SUBTRACT)
        with bd.Locations((-7.75, -36.1, p.AXLE_HEIGHT_Z)):
            bd.Box(15.5, 4.0, slot_w, mode=bd.Mode.SUBTRACT)
        with bd.Locations((-15.5, -36.1, (p.AXLE_HEIGHT_Z + z_top) / 2.0 + 1.0)):
            bd.Box(slot_w, 4.0, z_top - p.AXLE_HEIGHT_Z + 4.0, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "spool_arm_left"
    part.color = bd.Color(0.26, 0.29, 0.34)
    return part


@step(out="../STEP/spool_arm_left.step")
@stl(out="../STL/spool_arm_left.stl")
def spool_arm_left() -> bd.Part:
    return make_spool_arm_left()


if __name__ == "__main__":
    spool_arm_left()
