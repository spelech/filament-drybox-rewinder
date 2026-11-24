"""Flat-Printable Tool-Less Snap-On Axle Keeper Clip for Spool Arm Right (0 Screws)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl


def make_axle_keeper_cap() -> bd.Part:
    # Tool-less snap-on U-clip that pushes straight down (-Z) onto the top boss of spool_arm_right
    # (Y = +31.0 to +42.25 mm -> 11.25 mm deep, flush front & back).
    # - Top bridge (Z = 131.5 to 135.5 mm, 4.0 mm thick) clears 9506T4 collar OD (Z = 131.0 mm) by 0.50 mm
    #   and rests cleanly on spool_arm_right top flats (Z = 131.5 mm).
    # - Elastic cantilever flex arms (2.4 mm thick, ~20.5 mm long -> ~0.77% max PLA strain) run ALONG
    #   printed XY perimeters when laid flat on Y, so bending never pulls across layer lines!
    # - Symmetric inward snap teeth (|X| = 17.2 mm) lock into the +-X detent grooves (|X| = 17.0 mm,
    #   Z = 111.0 to 115.5 mm) with 0.20 mm zero-creep clearance when seated; sturdy 2.5mm thick finger tabs
    #   (|X| = 24.0 mm at Z = 109.5..112.0 mm) allow 1-second tool-less removal by hand.
    clip_depth = 11.25  # Y = +31.0 to +42.25 mm

    with bd.BuildPart() as bp:
        with bd.BuildSketch(bd.Plane.XZ):
            pts = [
                # Left flared finger wing -> left flex arm -> top bridge -> right flex arm -> right wing
                (-24.0, 109.5),
                (-24.0, 112.0),
                (-20.6, 113.2),
                (-20.6, 134.0),
                (-19.1, 135.5),
                (19.1, 135.5),
                (20.6, 134.0),
                (20.6, 113.2),
                (24.0, 112.0),
                (24.0, 109.5),
                # Inner profile on right arm (bottom flat -> snap tooth -> vertical side wall -> bridge underside)
                (18.2, 109.5),
                (18.2, 111.0),
                (17.2, 112.0),
                (17.2, 114.2),
                (18.2, 115.2),
                (18.2, 131.5),
                (-18.2, 131.5),
                # Inner profile on left arm
                (-18.2, 115.2),
                (-17.2, 114.2),
                (-17.2, 112.0),
                (-18.2, 111.0),
                (-18.2, 109.5),
                (-24.0, 109.5),
            ]
            bd.Polygon(pts, align=None)
        bd.extrude(amount=clip_depth)
        bb = bp.part.bounding_box()
        bp.part = bd.Pos(0.0, 42.25 - bb.max.Y, 0.0) * bp.part

    part = bp.part
    part.label = "axle_keeper_cap"
    part.color = bd.Color(0.85, 0.65, 0.22)
    return part


@step(out="../STEP/axle_keeper_cap.step")
@stl(out="../STL/axle_keeper_cap.stl")
def axle_keeper_cap() -> bd.Part:
    return make_axle_keeper_cap()


if __name__ == "__main__":
    axle_keeper_cap()
