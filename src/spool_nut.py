"""Option A Universal Threaded Spool Nut (v3: Full-Taper 47->78mm Interleaving Conical Fingers Oriented Inward)."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_nut() -> bd.Part:
    # Spins onto the 46mm coarse helical thread (pitch = 6.0mm) of rewinder_drum.
    # Total height = 22.0mm (z in [-11.0, +11.0]).
    # Orientation in assembly (NO 180-deg flip!):
    # - +Z top end (z = +6.0 to +11.0) faces OUTWARD toward the right A-frame tower:
    #   carries the 84mm OD 6-scallop winged handwheel flange + full 360-deg internal Tr46x6 thread collar (z = +4.0 to +11.0).
    # - -Z bottom end (z = -11.0 to +4.0) points INWARD toward the drum's fixed cone (\___/):
    #   tapers all the way from 78.0mm OD (r=39.0 at z=+11.0) down to 47.0mm OD (r=23.5 at z=-11.0),
    #   with 6 completely open sector windows (at 0, 60, 120, 180, 240, 300 deg) cut all the way through
    #   the wall so the drum's 6 conical fingers intermesh directly with spool_nut's 6 threaded conical fingers!
    height = p.CONE_HEIGHT              # 22.0 mm
    half_h = height / 2.0               # 11.0 mm
    barrel_r = p.DRUM_OUTER_DIA / 2.0   # 23.0 mm
    bore_clear_r = barrel_r + 0.35      # 23.35 mm (clears 23.0mm barrel by 0.35mm/side)
    tip_outer_r = barrel_r + 0.60       # 23.60 mm (47.2mm OD at the narrow inward-pointing finger tips!)

    with bd.BuildPart() as bp:
        # 1. Conical centering body tapering INWARD from 78.0mm OD at top (+z, outer flange) down to 47.2mm OD at bottom (-z, inner tip)
        with bd.Locations((0.0, 0.0, -half_h)):
            bd.Cone(
                bottom_radius=tip_outer_r,
                top_radius=p.CONE_MAX_DIA / 2.0,
                height=height,
                align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
            )

        # 2. Outer winged grip handwheel flange at top (+z = +6.0 to +11.0, 84mm OD)
        with bd.Locations((0.0, 0.0, half_h - 2.5)):
            bd.Cylinder(radius=p.SPOOL_NUT_OD / 2.0, height=5.0)
            for i in range(6):
                ang = math.radians(i * 60.0)
                cx = (p.SPOOL_NUT_OD / 2.0 + 4.0) * math.cos(ang)
                cy = (p.SPOOL_NUT_OD / 2.0 + 4.0) * math.sin(ang)
                with bd.Locations((cx, cy, 0.0)):
                    bd.Cylinder(radius=10.5, height=8.0, mode=bd.Mode.SUBTRACT)

        # 3. Subtract central bore through the entire nut (bore_clear_r = 23.35mm)
        bd.Cylinder(radius=bore_clear_r, height=height + 2.0, mode=bd.Mode.SUBTRACT)

        # 4. Subtract internal helical thread groove (Tr46x6, right-hand matching rewinder_drum at z_drum = +13.0mm!)
        #    Subtracted 1 turn at a time so OCCT cleanly cuts every turn without multi-turn spline boolean failure.
        for k in range(6):
            z0 = -17.5 + k * p.THREAD_PITCH
            helix = bd.Helix(
                pitch=p.THREAD_PITCH,
                height=p.THREAD_PITCH + 0.05,
                radius=barrel_r + 0.25,
                center=(0.0, 0.0, z0),
            )
            with bd.BuildPart() as th_bp:
                with bd.BuildSketch(bd.Plane.XZ) as th_sk:
                    with bd.Locations((barrel_r + 0.25, z0)):
                        bd.RegularPolygon(radius=1.95, side_count=4)
                bd.sweep(th_sk.sketch, path=helix, is_frenet=True)
            bp.part = bp.part - th_bp.part

        # 5. Cut 6 analytic polar sector windows (centered at 0, 60, 120, 180, 240, 300 deg, 34 deg wide)
        #    ALL THE WAY THROUGH the lower 15.0mm conical skirt (z = -11.0 to +4.0, from r = 18.0 to 46.0mm),
        #    leaving 6 full-taper threaded conical fingers (at 30, 90, 150, 210, 270, 330 deg)
        #    that ride in the drum's windows while the drum's fingers intermesh into these open windows!
        r_far = 46.0
        half_rad = math.radians(17.0)
        pt1 = (r_far * math.cos(-half_rad), r_far * math.sin(-half_rad))
        pt2 = (r_far * math.cos(half_rad), r_far * math.sin(half_rad))
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.5)):
            for i in range(p.CONE_FINGER_COUNT):
                with bd.Locations(bd.Rot(0.0, 0.0, i * 60.0)):
                    bd.Polygon([(0.0, 0.0), pt1, pt2], align=None)
            bd.Circle(18.0, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=15.5, mode=bd.Mode.SUBTRACT)

    part = bp.part
    part.label = "spool_nut"
    part.color = bd.Color(0.85, 0.55, 0.15)
    return part


@step(out="../STEP/spool_nut.step")
@stl(out="../STL/spool_nut.stl")
def spool_nut() -> bd.Part:
    return make_spool_nut()


if __name__ == "__main__":
    spool_nut()
