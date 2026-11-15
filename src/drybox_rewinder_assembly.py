"""Complete Wildone 4L Cereal Drybox Auto-Rewinder Assembly."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl, threemf
from lib import params as p

import base_cradle as m_base
import axle_shaft as m_axle
import torsion_spring as m_spring
import rewinder_drum as m_drum
import spool_nut as m_nut
import bearing_608 as m_brg


def make_filament_spool_reference() -> bd.Part:
    """Standard 1kg filament spool (200mm OD, 55mm ID, 56mm wide) for clearance verification."""
    with bd.BuildPart() as bp:
        # Hub barrel
        bd.Cylinder(radius=32.0, height=56.0)
        # Top and bottom flanges (200mm OD x 3mm thick)
        for z_sign in (-1, 1):
            with bd.Locations((0.0, 0.0, z_sign * 26.5)):
                bd.Cylinder(radius=100.0, height=3.0)
        # Center bore (55mm ID)
        bd.Cylinder(radius=27.5, height=60.0, mode=bd.Mode.SUBTRACT)
    part = bp.part
    part.label = "filament_spool_ref"
    part.color = bd.Color(0.18, 0.80, 0.35)
    return part


@step(out="../STEP/drybox_rewinder_assembly.step")
@stl(out="../STL/drybox_rewinder_assembly.stl")
@threemf(out="../3MF/drybox_rewinder_assembly.3mf")
def drybox_rewinder_assembly() -> bd.Compound:
    # 1. Base & A-frame drop-in cradle sits on XY plane (z = 0)
    base = m_base.base_cradle()
    base.label = "base_cradle"

    # Rotation & translation to align Z-axis cylindrical parts onto the Y-axis axle at Z = AXLE_HEIGHT_Z (122.0mm)
    # Rotating +90 deg around X maps local +Z -> world -Y, or -90 deg around X maps local +Z -> world +Y
    axle_xform = bd.Pos(0.0, 0.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)

    # 2. Central stationary axle (drops into the A-frame trunnion slots)
    axle = axle_xform * m_axle.axle_shaft()
    axle.label = "axle_shaft"

    # 3. 2x 608 Ball Bearings pressed into the ends of the rewinder drum (local Z = -27.75mm and +22.75mm)
    brg_left = (axle_xform * bd.Pos(0.0, 0.0, -27.75)) * m_brg.bearing_608()
    brg_left.label = "bearing_608:left"
    brg_right = (axle_xform * bd.Pos(0.0, 0.0, 22.75)) * m_brg.bearing_608()
    brg_right.label = "bearing_608:right"

    # 4. 2x Stacked Compliant Torsion Spring & Slipping Clutch Cartridges (local Z = -7.5mm and +7.5mm)
    spring_1 = (axle_xform * bd.Pos(0.0, 0.0, -7.5)) * m_spring.torsion_spring()
    spring_1.label = "torsion_spring:stage_1"
    spring_2 = (axle_xform * bd.Pos(0.0, 0.0, 7.5) * bd.Rot(0.0, 0.0, 60.0)) * m_spring.torsion_spring()
    spring_2.label = "torsion_spring:stage_2"

    # 5. Universal Spool Rewinder Drum (shifted -2.5mm toward fixed flange side to center spool + nut)
    drum = (axle_xform * bd.Pos(0.0, 0.0, -2.5)) * m_drum.rewinder_drum()
    drum.label = "rewinder_drum"

    # 6. Quick-Lock Conical Spool Centering Nut (clamped at local Z = +16.5mm, clearing the A-frame tower by 4.5mm)
    nut = (axle_xform * bd.Pos(0.0, 0.0, 16.5) * bd.Rot(180.0, 0.0, 0.0)) * m_nut.spool_nut()
    nut.label = "spool_nut"

    return bd.Compound(
        children=[base, axle, brg_left, brg_right, spring_1, spring_2, drum, nut],
        label="drybox_rewinder_assembly",
    )


if __name__ == "__main__":
    drybox_rewinder_assembly()
