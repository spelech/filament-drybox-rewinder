"""Option A Universal Spool Rewinder Drum (v3: Analytic Polar Sector Cones + 12-Tooth Ratchet Clutch Bore)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_rewinder_drum() -> bd.Part:
    # Drum total length = 64.0 mm (centered at Z=0, z in [-32.0, +32.0])
    # - Core barrel: 46.0 mm OD (r = 23.0 mm, fits 48-50mm small-bore spools)
    # - Full-length coarse helical thread (pitch = 6.0mm, major OD = 49.3mm) from z = -22.5 to +28.5
    # - Deep 22mm self-centering cone at bottom (z = -32.0 to -10.0), tapering INWARD from 78mm OD (at z=-32)
    #   down to 46mm OD (at z=-10), divided into 6 conical fingers (at 0, 60, 120, 180, 240, 300 deg)
    #   with 6 analytic polar sector windows (at 30, 90, 150, 210, 270, 330 deg, r_in = 25.0mm)
    #   so the 6 inward-pointing fingers of spool_nut intermesh cleanly!
    # - Dual 608 bearing pockets at both ends (22.2mm ID x 7.5mm deep)
    # - Internal 41.0mm clutch chamber (z = -20.0 to +20.0, 40mm long) with 12 deep ratchet detent scallops.
    half_h = p.SPRING_HUB_LEN / 2.0  # 32.0 mm
    barrel_r = p.DRUM_OUTER_DIA / 2.0  # 23.0 mm (46.0mm OD)
    bearing_bore_r = (p.BEARING_OD + p.BEARING_FIT_CLEARANCE) / 2.0  # 11.1 mm
    clutch_r = p.DRUM_INNER_DIA / 2.0  # 20.5 mm (41.0mm ID)

    with bd.BuildPart() as bp:
        # 1. Main cylindrical body (46.0mm OD, 64.0mm long)
        bd.Cylinder(radius=barrel_r, height=p.SPRING_HUB_LEN)

        # 2. Fixed outer flange rim at bottom end (82mm OD x 3.5mm thick at z = -32.0 to -28.5)
        with bd.Locations((0.0, 0.0, -half_h)):
            bd.Cylinder(
                radius=p.DRUM_FLANGE_DIA / 2.0,
                height=3.5,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
            )

        # 3. Deep 22mm self-centering cone (z = -32.0 to -10.0, tapering INWARD: 78mm OD at z=-32 -> 46mm OD at z=-10)
        with bd.Locations((0.0, 0.0, -half_h)):
            bd.Cone(
                bottom_radius=p.CONE_MAX_DIA / 2.0,
                top_radius=barrel_r,
                height=p.CONE_HEIGHT,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
            )

        # Subtract 6 analytic polar sector windows (centered at 30, 90, 150, 210, 270, 330 deg, 34 deg wide)
        # using exact flat radial planes (Polygon) minus an inner cylinder (Circle) for 100% analytic Booleans!
        r_far = 46.0
        half_rad = math.radians(17.0)
        pt1 = (r_far * math.cos(-half_rad), r_far * math.sin(-half_rad))
        pt2 = (r_far * math.cos(half_rad), r_far * math.sin(half_rad))
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h + 3.5)):
            for i in range(p.CONE_FINGER_COUNT):
                with bd.Locations(bd.Rot(0.0, 0.0, i * 60.0 + 30.0)):
                    bd.Polygon([(0.0, 0.0), pt1, pt2], align=None)
            bd.Circle(barrel_r + 2.0, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=p.CONE_HEIGHT, mode=bd.Mode.SUBTRACT)

        # 4. Continuous Coarse Helical Thread (Tr46x6, z = -22.5 to +28.5 -> 51.0mm threaded span)
        #    Note: -22.5 + 6*k aligns with -14.5 in spool_nut local coords when nut is at z_drum = +13.0!
        helix = bd.Helix(pitch=p.THREAD_PITCH, height=51.0, radius=barrel_r, center=(0.0, 0.0, -22.5))
        with bd.BuildSketch(bd.Plane.XZ) as th_sk:
            with bd.Locations((barrel_r, -22.5)):
                bd.RegularPolygon(radius=1.65, side_count=4)
        bd.sweep(th_sk.sketch, path=helix, is_frenet=True)

        # Trim any thread overhang beyond barrel ends
        for z_pos in (-half_h - 5.0, half_h + 5.0):
            with bd.Locations((0.0, 0.0, z_pos)):
                bd.Cylinder(radius=30.0, height=10.0, mode=bd.Mode.SUBTRACT)

        # 5. Through clearance bore for axle & bearing inner race (15.0mm diameter)
        bd.Cylinder(radius=7.5, height=p.SPRING_HUB_LEN + 4.0, mode=bd.Mode.SUBTRACT)

        # 6. Internal clutch chamber (41.0mm ID, z from -20.0 to +20.0 -> 40.0mm long)
        bd.Cylinder(radius=clutch_r, height=40.0, mode=bd.Mode.SUBTRACT)

        # 12 deep clutch ratchet detent scallops inside the 41.0mm chamber wall
        for i in range(12):
            ang = math.radians(i * 30.0)
            cx = (clutch_r + 0.15) * math.cos(ang)
            cy = (clutch_r + 0.15) * math.sin(ang)
            with bd.Locations((cx, cy, 0.0)):
                bd.Cylinder(radius=1.35, height=40.0, mode=bd.Mode.SUBTRACT)

        # 7. Dual 608 Bearing Pockets at z = -32.0..-24.5 and z = +24.5..+32.0 (22.2mm diameter, 7.5mm deep)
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
