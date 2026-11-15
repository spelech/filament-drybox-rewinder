"""Universal Spool Rewinder Drum with Dual 608 Bearing Pockets & Internal Clutch Detents."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_rewinder_drum() -> bd.Part:
    # Drum total length = 58.0 mm (centered at Z=0, z in [-29, +29])
    # - Fixed conical spool flange at z = -29 to -21 (tapers from 76mm OD to 52mm OD)
    # - Cylindrical body (52mm OD) with 4 external key ribs / thread grooves for universal nut
    # - Dual 608 bearing pockets at both ends (22.2mm ID x 7.5mm deep)
    # - Internal 48.0mm clutch chamber with 12 axial detent grooves for slipping clutch
    half_h = p.SPRING_HUB_LEN / 2.0  # 29.0 mm
    bearing_bore_r = (p.BEARING_OD + p.BEARING_FIT_CLEARANCE) / 2.0  # 11.1 mm
    clutch_r = p.DRUM_INNER_DIA / 2.0  # 24.0 mm

    with bd.BuildPart() as bp:
        # 1. Main cylindrical body (52mm OD)
        bd.Cylinder(radius=p.DRUM_OUTER_DIA / 2.0, height=p.SPRING_HUB_LEN)

        # 2. Fixed self-centering conical flange at the bottom end (z = -29 to -17)
        with bd.Locations((0.0, 0.0, -half_h)):
            bd.Cone(
                bottom_radius=39.0,
                top_radius=p.DRUM_OUTER_DIA / 2.0,
                height=12.0,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
            )
            # Outer rim lip (82mm OD x 3mm thick)
            bd.Cylinder(
                radius=p.DRUM_FLANGE_DIA / 2.0,
                height=3.5,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
            )

        # 3. External bayonet / multi-stop locking ridges on upper half (z = +4 to +24)
        # Allows the quick-lock spool cone nut to slide on and lock with a 1/4 turn at any spool width
        for z_pos in (5.0, 11.0, 17.0, 23.0):
            for i in range(3):
                ang = i * 120.0
                with bd.Locations(bd.Pos(0.0, 0.0, z_pos) * bd.Rot(0.0, 0.0, ang)):
                    bd.Cylinder(
                        radius=p.DRUM_OUTER_DIA / 2.0 + 1.5,
                        height=2.8,
                        arc_size=65.0,
                        align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER),
                    )

        # 4. Through clearance bore for axle & bearing inner race (16.0mm diameter)
        bd.Cylinder(radius=8.0, height=p.SPRING_HUB_LEN + 4.0, mode=bd.Mode.SUBTRACT)

        # 5. Internal clutch chamber (48.0mm ID, z from -18.0 to +18.0 -> 36mm long)
        bd.Cylinder(radius=clutch_r, height=36.0, mode=bd.Mode.SUBTRACT)

        # 12 shallow axial clutch detent scallops inside the 48mm chamber wall
        for i in range(12):
            ang = math.radians(i * 30.0)
            cx = clutch_r * math.cos(ang)
            cy = clutch_r * math.sin(ang)
            with bd.Locations((cx, cy, 0.0)):
                bd.Cylinder(radius=1.2, height=36.0, mode=bd.Mode.SUBTRACT)

        # 6. Dual 608 Bearing Pockets at z = -29..-21.5 and z = +21.5..+29 (22.2mm diameter)
        for z_sign in (-1, 1):
            with bd.Locations((0.0, 0.0, z_sign * (half_h - 3.75))):
                bd.Cylinder(radius=bearing_bore_r, height=7.5, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "rewinder_drum"
    part.color = bd.Color(0.28, 0.32, 0.38)
    return part


@step(out="../STEP/rewinder_drum.step")
@stl(out="../STL/rewinder_drum.stl")
def rewinder_drum() -> bd.Part:
    return make_rewinder_drum()


if __name__ == "__main__":
    rewinder_drum()
