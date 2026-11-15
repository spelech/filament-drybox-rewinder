"""Option A Universal Threaded Spool Nut with Deep Interleaving Self-Centering Cone."""

from __future__ import annotations
import math
from cadgen import build123d as bd
from cadgen import step, stl
from lib import params as p


def make_spool_nut() -> bd.Part:
    # Spins onto the 46mm coarse helical thread (pitch = 6.0mm) of rewinder_drum.
    # Total height = 22.0mm (centered at Z=0, z in [-11.0, +11.0]).
    # - Top outer handwheel flange at z = +6.0 to +11.0 (84mm OD with 6 ergonomic finger scallops)
    # - Deep 22mm self-centering cone tapering from 78mm OD at top (+z) down to 51mm OD at bottom (-z)
    # - 6 radial interleaving slots (32 deg wide every 60 deg) cut through the outer cone skirt
    #   from z = -11.0 up to +4.0 so the 6 conical fingers can intermesh directly with the
    #   drum's fixed cone when clamping narrow spools with large bores!
    # - Internal 46.6mm threaded collar bore at the top (z = 0.0 to +11.0) with matching 6mm pitch internal thread.
    height = p.CONE_HEIGHT  # 22.0 mm
    half_h = height / 2.0   # 11.0 mm
    barrel_r = p.DRUM_OUTER_DIA / 2.0  # 23.0 mm
    bore_clear_r = barrel_r + 0.35     # 23.35 mm (46.7mm minor ID, clears 46.0mm barrel by 0.35mm/side)
    thread_outer_r = barrel_r + 2.05   # 25.05 mm (clears 24.7mm external thread crest by 0.35mm/side)

    with bd.BuildPart() as bp:
        # 1. Conical centering body tapering from 51.0mm OD at bottom (-z) to 78.0mm OD at top (+z)
        bd.Cone(
            bottom_radius=thread_outer_r + 1.0,
            top_radius=p.CONE_MAX_DIA / 2.0,
            height=height,
        )

        # 2. Outer winged grip flange at top (z = +6.0 to +11.0, 84mm OD)
        with bd.Locations((0.0, 0.0, half_h - 2.5)):
            bd.Cylinder(radius=p.SPOOL_NUT_OD / 2.0, height=5.0)
            for i in range(6):
                ang = math.radians(i * 60.0)
                cx = (p.SPOOL_NUT_OD / 2.0 + 4.0) * math.cos(ang)
                cy = (p.SPOOL_NUT_OD / 2.0 + 4.0) * math.sin(ang)
                with bd.Locations((cx, cy, 0.0)):
                    bd.Cylinder(radius=10.5, height=8.0, mode=bd.Mode.SUBTRACT)

        # 3. Cut 6 interleaving windows into the lower conical skirt (z = -11.0 to +6.0)
        # Leaves a solid 5mm thick winged handwheel ring at the top (z = +6.0 to +11.0) and 6 sloped conical fingers!
        with bd.BuildSketch(bd.Plane.XY.offset(-half_h - 0.5)):
            for i in range(p.CONE_FINGER_COUNT):
                with bd.Locations(bd.Rot(0.0, 0.0, i * 60.0 + 30.0) * bd.Pos(34.0, 0.0)):
                    bd.Rectangle(16.0, 17.0)
            bd.Circle(thread_outer_r + 1.2, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=height - 4.5, mode=bd.Mode.SUBTRACT)

        # 4. Subtract central bore (bore_clear_r = 23.35mm)
        bd.Cylinder(radius=bore_clear_r, height=height + 2.0, mode=bd.Mode.SUBTRACT)

        # 5. Subtract internal helical thread groove (pitch = 6.0mm, lefthanded in local rotated coords or matching right-hand)
        # Note: in assembly, spool_nut is rotated 180 deg around X so its +Z top flange faces outward (+Y/-Y).
        # A 180-deg X rotation preserves thread handedness! (A right-hand nut flipped upside down is still right-hand).
        helix = bd.Helix(pitch=p.THREAD_PITCH, height=height + 6.0, radius=barrel_r + 0.25, center=(0.0, 0.0, -half_h - 3.0))
        with bd.BuildSketch(bd.Plane.XZ) as th_sk:
            with bd.Locations((barrel_r + 0.25, -half_h - 3.0)):
                bd.RegularPolygon(radius=1.95, side_count=4)
        bd.sweep(th_sk.sketch, path=helix, is_frenet=True, mode=bd.Mode.SUBTRACT)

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
