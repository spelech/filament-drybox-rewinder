"""One-piece Wildone 4L Cereal Box Base & Drop-In A-Frame Cradle."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_base_cradle() -> bd.Part:
    # 1. Outer collar matching the Wildone 4L cereal box lid recess
    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XY):
            bd.RectangleRounded(p.COLLAR_OUTER_LEN, p.COLLAR_OUTER_WID, p.COLLAR_OUTER_RAD)
            bd.RectangleRounded(
                p.COLLAR_INNER_LEN, p.COLLAR_INNER_WID, p.COLLAR_INNER_RAD,
                mode=bd.Mode.SUBTRACT,
            )
        bd.extrude(amount=p.BASE_RIM_HEIGHT)

        # 2. Structural inner base tray floor & desiccant basket frame
        with bd.BuildSketch(bd.Plane.XY):
            bd.RectangleRounded(p.COLLAR_INNER_LEN, p.COLLAR_INNER_WID, p.COLLAR_INNER_RAD)
            # Desiccant/weight-saving vented pockets at front and rear
            for x_sign in (-1, 1):
                with bd.Locations((x_sign * 76.0, 0)):
                    bd.RectangleRounded(34.0, 56.0, 6.0, mode=bd.Mode.SUBTRACT)
            # Central slot between towers for low-slung spool clearance & airflow
            bd.RectangleRounded(72.0, 50.0, 6.0, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=p.BASE_FLOOR_THICK)

        # 3. Reinforced inner rails along the long walls where the A-frame towers rise
        for y_sign in (-1, 1):
            y_center = y_sign * (p.TOWER_SPACING_OUTER / 2.0 - p.TOWER_THICK / 2.0)
            with bd.BuildSketch(bd.Plane.XZ.offset(y_center)):
                with bd.BuildLine():
                    hw_b = p.TOWER_BASE_LEN / 2.0
                    hw_t = p.TOWER_TOP_LEN / 2.0
                    p1 = (-hw_b, 0.0)
                    p2 = (hw_b, 0.0)
                    p3 = (hw_t, p.TOWER_TOP_Z)
                    p4 = (-hw_t, p.TOWER_TOP_Z)
                    bd.Polyline([p1, p2, p3, p4, p1])
                bd.make_face()
                bd.fillet(bd.vertices(), radius=4.0)

                # Truss lightening & filament visibility windows in the A-frame
                with bd.BuildLine():
                    t1 = (-10.0, 16.0)
                    t2 = (-42.0, 16.0)
                    t3 = (-10.0, 92.0)
                    bd.Polyline([t1, t2, t3, t1])
                bd.make_face(mode=bd.Mode.SUBTRACT)

                with bd.BuildLine():
                    r1 = (10.0, 16.0)
                    r2 = (42.0, 16.0)
                    r3 = (10.0, 92.0)
                    bd.Polyline([r1, r2, r3, r1])
                bd.make_face(mode=bd.Mode.SUBTRACT)

            bd.extrude(amount=p.TOWER_THICK / 2.0, both=True)

        # 4. Cross-braces connecting the two A-frame towers at the bottom for extreme rigidity
        for x_brace in (-55.0, 0.0, 55.0):
            with bd.Locations((x_brace, 0.0, 4.0)):
                bd.Box(14.0, p.TOWER_SPACING_OUTER, 8.0)

        # 5. Drop-in Anti-Rotation Trunnion Slots at the top of both A-frame towers
        # Keyed slot width = TRUNNION_KEY_FLATS (7.2mm) with flared entry funnel at top
        with bd.BuildSketch(bd.Plane.XZ):
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z)):
                bd.Circle(p.TRUNNION_KEY_FLATS / 2.0)
            with bd.Locations((0.0, (p.AXLE_HEIGHT_Z + p.TOWER_TOP_Z) / 2.0 + 1.0)):
                bd.Rectangle(p.TRUNNION_KEY_FLATS, p.TOWER_TOP_Z - p.AXLE_HEIGHT_Z + 4.0)
            # Flared V-entry guide at the very top of the cradle
            with bd.BuildLine():
                l1 = (-p.TRUNNION_KEY_FLATS / 2.0, p.TOWER_TOP_Z - 4.0)
                l2 = (-6.5, p.TOWER_TOP_Z + 0.5)
                l3 = (6.5, p.TOWER_TOP_Z + 0.5)
                l4 = (p.TRUNNION_KEY_FLATS / 2.0, p.TOWER_TOP_Z - 4.0)
                bd.Polyline([l1, l2, l3, l4, l1])
            bd.make_face()
        bd.extrude(amount=p.COLLAR_OUTER_WID, both=True, mode=bd.Mode.SUBTRACT)

        # 6. Integrated angled Bowden / PTFE guide boss at the front end (+X)
        with bd.Locations((86.0, 0.0, 8.0)):
            bd.Cylinder(radius=8.5, height=16.0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
            # 4.2mm through-port for 4mm OD PTFE tube + PC4-M10 / M6 counterbore
            bd.Cylinder(
                radius=2.1, height=40.0,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.CENTER),
                mode=bd.Mode.SUBTRACT,
            )
            with bd.Locations((0.0, 0.0, 8.0)):
                bd.Cylinder(
                    radius=4.8, height=12.0,
                    align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                    mode=bd.Mode.SUBTRACT,
                )

    part = bp.part
    part.label = "base_cradle"
    part.color = bd.Color(0.22, 0.24, 0.28)
    return part


@step(out="../STEP/base_cradle.step")
@stl(out="../STL/base_cradle.stl")
def base_cradle() -> bd.Part:
    return make_base_cradle()


if __name__ == "__main__":
    base_cradle()
