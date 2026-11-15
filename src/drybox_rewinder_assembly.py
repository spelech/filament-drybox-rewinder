"""Complete Wildone 4L Cereal Drybox Auto-Rewinder Assembly (v2: Option A Universal Threaded Hub)."""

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


@step(out="../STEP/drybox_rewinder_assembly.step")
@stl(out="../STL/drybox_rewinder_assembly.stl")
@threemf(out="../3MF/drybox_rewinder_assembly.3mf")
def drybox_rewinder_assembly() -> bd.Compound:
    # 1. Base & A-frame drop-in cradle sits on XY plane (z = 0), with 73.0mm clear span between towers
    base = m_base.base_cradle()
    base.label = "base_cradle"

    # Rotation & translation to align Z-axis cylindrical parts onto the Y-axis axle at Z = AXLE_HEIGHT_Z (122.0mm)
    axle_xform = bd.Pos(0.0, 0.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)

    # 2. Central stationary axle (drops into the A-frame trunnion slots)
    axle = axle_xform * m_axle.axle_shaft()
    axle.label = "axle_shaft"

    # 3. 2x 608 Ball Bearings pressed into the ends of the 66mm rewinder drum (shifted -1.5mm -> local Z = -30.75mm and +27.75mm)
    brg_left = (axle_xform * bd.Pos(0.0, 0.0, -30.75)) * m_brg.bearing_608()
    brg_left.label = "bearing_608:left"
    brg_right = (axle_xform * bd.Pos(0.0, 0.0, 27.75)) * m_brg.bearing_608()
    brg_right.label = "bearing_608:right"

    # 4. 2x Stacked Compliant Torsion Spring & Slipping Clutch Cartridges (local Z = -10.0mm and +7.0mm)
    spring_1 = (axle_xform * bd.Pos(0.0, 0.0, -10.0)) * m_spring.torsion_spring()
    spring_1.label = "torsion_spring:stage_1"
    spring_2 = (axle_xform * bd.Pos(0.0, 0.0, 7.0) * bd.Rot(0.0, 0.0, 60.0)) * m_spring.torsion_spring()
    spring_2.label = "torsion_spring:stage_2"

    # 5. Universal Threaded Spool Rewinder Drum (66mm long, shifted -1.5mm inside the 73mm tower span)
    drum = (axle_xform * bd.Pos(0.0, 0.0, -1.5)) * m_drum.rewinder_drum()
    drum.label = "rewinder_drum"

    # 6. Universal Threaded Interleaving-Cone Spool Nut (threaded onto drum at local Z = +15.0mm, rotated 30 deg so fingers align with windows)
    nut = (axle_xform * bd.Pos(0.0, 0.0, 15.0) * bd.Rot(180.0, 0.0, 30.0)) * m_nut.spool_nut()
    nut.label = "spool_nut"

    return bd.Compound(
        children=[base, axle, brg_left, brg_right, spring_1, spring_2, drum, nut],
        label="drybox_rewinder_assembly",
    )


if __name__ == "__main__":
    drybox_rewinder_assembly()
