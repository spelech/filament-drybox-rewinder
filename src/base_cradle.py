"""One-piece Wildone 4L Cereal Box Base & Drop-In A-Frame Cradle (v3: Keyed for McMaster 97355A439 Pin & 6057N16 Collar)."""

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

        # 3. Reinforced A-frame towers along the long walls (Y = +-36.5 to +-41.5 mm -> 73.0mm clear span)
        for y_sign in (-1, 1):
            y_center = y_sign * (p.TOWER_SPACING_OUTER / 2.0 - p.TOWER_THICK / 2.0)  # +-39.0 mm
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

        # 3b. Top Trunnion Collar Saddle Boss on +Y tower (Y = +31.7 to +41.5 mm, Z = 107.0 to 131.0 mm)
        #     Houses the McMaster 6057N16 Set-Screw Shaft Collar #1 (Y = +32.0 to +40.0 mm)
        with bd.BuildSketch(bd.Plane.XZ.offset(36.6)):
            with bd.Locations((0.0, 119.0)):
                bd.RectangleRounded(25.0, 24.0, 3.5)
        bd.extrude(amount=4.9, both=True)

        # 4. Cross-braces connecting the two A-frame towers at the bottom for extreme rigidity
        for x_brace in (-55.0, 0.0, 55.0):
            with bd.Locations((x_brace, 0.0, 4.0)):
                bd.Box(14.0, p.TOWER_SPACING_OUTER, 8.0)

        # 5a. Drop-in 8.3mm U-Slot on both towers (Y = -40.3 to +40.3 mm, leaving 1.2mm blind outer walls at Y = +-41.5mm!)
        pin_slot_w = p.AXLE_PIN_DIA + 0.30  # 8.30 mm
        with bd.BuildSketch(bd.Plane.XZ):
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z)):
                bd.Circle(pin_slot_w / 2.0)
            with bd.Locations((0.0, (p.AXLE_HEIGHT_Z + p.TOWER_TOP_Z) / 2.0 + 1.0)):
                bd.Rectangle(pin_slot_w, p.TOWER_TOP_Z - p.AXLE_HEIGHT_Z + 4.0)
        bd.extrude(amount=40.3, both=True, mode=bd.Mode.SUBTRACT)

        # 5b. Keyed 16.4mm Trunnion Pocket + Bottom 4.6mm Set-Screw Anti-Rotation Notch on the +Y Tower
        #     (Y = +31.5 to +40.3 mm) to capture McMaster 6057N16 Shaft Collar #1 and its downward M4 set screw dog!
        collar_slot_w = p.COLLAR_6057N16_OD + 0.40  # 16.40 mm
        with bd.BuildSketch(bd.Plane.XZ.offset(31.5)):
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z)):
                bd.Circle(collar_slot_w / 2.0)
            with bd.Locations((0.0, (p.AXLE_HEIGHT_Z + p.TOWER_TOP_Z) / 2.0 + 1.0)):
                bd.Rectangle(collar_slot_w, p.TOWER_TOP_Z - p.AXLE_HEIGHT_Z + 4.0)
            # Bottom vertical keyway notch (X = -2.3 to +2.3mm, Z = 111.4 to 116.0mm) for the M4 set screw dog
            with bd.Locations((0.0, p.AXLE_HEIGHT_Z - 8.2)):
                bd.Rectangle(4.6, 4.8)
        bd.extrude(amount=8.8, mode=bd.Mode.SUBTRACT)

        # 5c. 5.2mm M5 access port through the +Y outer wall (Z = 122.0mm) aligned with the M5x0.8 tapped end of 97355A439
        with bd.Locations(bd.Pos(0.0, 40.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)):
            bd.Cylinder(radius=2.6, height=6.0, mode=bd.Mode.SUBTRACT)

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
