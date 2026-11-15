"""Complete Wildone 4L Cereal Drybox Auto-Rewinder Assembly (v3: McMaster Steel Axle + Stiff Clutch + Proper Cones)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl, threemf
from lib import params as p

import base_cradle as m_base
import spool_arm_left as m_arm_l
import spool_arm_right as m_arm_r
import axle_shaft as m_axle
import shaft_collar as m_collar
import mcmaster_spring as m_mcm_spring
import torsion_spring as m_spring
import rewinder_drum as m_drum
import spool_nut as m_nut
import bearing_608 as m_brg


@step(out="../STEP/drybox_rewinder_assembly.step")
@stl(out="../STL/drybox_rewinder_assembly.stl")
@threemf(out="../3MF/drybox_rewinder_assembly.3mf")
def drybox_rewinder_assembly() -> bd.Compound:
    # 1. Flat-printable Lid_Base collar (12mm tall) with M3 lap-joint pockets + Separate Flat-Printable Left & Right Arms
    base = m_base.base_cradle()
    base.label = "base_cradle"

    arm_left = m_arm_l.spool_arm_left()
    arm_left.label = "spool_arm_left"

    arm_right = m_arm_r.spool_arm_right()
    arm_right.label = "spool_arm_right"

    # Rotation & translation to align Z-axis cylindrical parts onto the Y-axis axle at Z = AXLE_HEIGHT_Z (122.0mm)
    axle_xform = bd.Pos(0.0, 0.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)

    # 2. Central stationary steel axle: McMaster-Carr 97355A439 (8mm x 80mm Spring Steel Pull-Out Dowel Pin)
    axle = axle_xform * m_axle.axle_shaft()
    axle.label = "mcmaster_97355A439_dowel_pin"

    # 3. 2x McMaster-Carr 6057N16 Set-Screw Shaft Collars (8mm ID x 16mm OD x 8mm Wide, DIN 705)
    #    - Collar #1 (Z_local = -36.0mm -> Y_world = +32..+40mm): locks axle against rotation/sliding in +Y A-frame tower
    #    - Collar #2 (Z_local = +1.0mm -> center of drum): locks both Torsion Spring stages to the 8mm steel dowel pin
    collar_trunnion = (axle_xform * bd.Pos(0.0, 0.0, -36.0) * bd.Rot(0.0, 0.0, -90.0)) * m_collar.shaft_collar()
    collar_trunnion.label = "mcmaster_6057N16_collar:trunnion_lock"

    collar_center = (axle_xform * bd.Pos(0.0, 0.0, 1.0)) * m_collar.shaft_collar()
    collar_center.label = "mcmaster_6057N16_collar:spring_lock"

    # 4. 2x McMaster-Carr 5972K222 608 Ball Bearings pressed into the ends of the 64mm rewinder drum (centered at Z_local = +1.0mm)
    brg_left = (axle_xform * bd.Pos(0.0, 0.0, -27.25)) * m_brg.bearing_608()
    brg_left.label = "bearing_608:left"
    brg_right = (axle_xform * bd.Pos(0.0, 0.0, 29.25)) * m_brg.bearing_608()
    brg_right.label = "bearing_608:right"

    # 5a. 2x McMaster-Carr 9271K912 / 9271K635 360-Deg Helical Torsion Springs (true 3D helical wire sweep)
    stage1_xform = axle_xform * bd.Pos(0.0, 0.0, -8.9) * bd.Rot(180.0, 0.0, 0.0)
    stage2_xform = axle_xform * bd.Pos(0.0, 0.0, 10.9)

    mcm_spring_1 = stage1_xform * m_mcm_spring.mcmaster_spring()
    mcm_spring_1.label = "mcmaster_9271K912_spring:stage_1"
    mcm_spring_2 = stage2_xform * m_mcm_spring.mcmaster_spring()
    mcm_spring_2.label = "mcmaster_9271K912_spring:stage_2"

    # 5b. 2x Open-Bore 4-Pawl Slipping Clutch Carriers (driven by the McMaster 9271K912 springs, zero printed spiral arms)
    spring_1 = stage1_xform * m_spring.torsion_spring()
    spring_1.label = "clutch_carrier:stage_1"
    spring_2 = stage2_xform * m_spring.torsion_spring()
    spring_2.label = "clutch_carrier:stage_2"

    # 6. Universal Threaded Spool Rewinder Drum (64mm long, centered at Z_local = +1.0mm)
    drum = (axle_xform * bd.Pos(0.0, 0.0, 1.0)) * m_drum.rewinder_drum()
    drum.label = "rewinder_drum"

    # 7. Universal Threaded Interleaving-Cone Spool Nut (at Z_local = +14.0mm = z_drum +13.0mm, NO 180-deg flip!)
    #    Both cones now taper INWARD toward the center of the spool (\___/) so their 6 conical fingers intermesh!
    nut = (axle_xform * bd.Pos(0.0, 0.0, 14.0)) * m_nut.spool_nut()
    nut.label = "spool_nut"

    return bd.Compound(
        children=[
            base, arm_left, arm_right, axle, collar_trunnion, collar_center,
            brg_left, brg_right, mcm_spring_1, mcm_spring_2,
            spring_1, spring_2, drum, nut,
        ],
        label="drybox_rewinder_assembly",
    )


if __name__ == "__main__":
    drybox_rewinder_assembly()
