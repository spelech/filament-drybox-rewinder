"""Complete Wildone 4L Cereal Drybox Auto-Rewinder Assembly (v6: Series 9271K635 Springs + Calibrated Clutch)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl, threemf
from lib import params as p

import base_cradle as m_base
import spool_arm_left as m_arm_l
import spool_arm_right as m_arm_r
import axle_keeper_cap as m_cap
import axle_shaft as m_axle
import shaft_collar as m_collar
import spring_anchor_hub as m_anchor
import series_coupler as m_coupler
import mcmaster_spring as m_mcm_spring
import torsion_spring as m_clutch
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

    keeper_cap = m_cap.axle_keeper_cap()
    keeper_cap.label = "axle_keeper_cap"

    # Rotation & translation to align Z-axis cylindrical parts onto the Y-axis axle at Z = AXLE_HEIGHT_Z (122.0mm)
    # Drum is centered at z_axle = +1.0 mm, so z_axle = z_drum + 1.0 mm.
    axle_xform = bd.Pos(0.0, 0.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)

    # 2. Central stationary steel axle: McMaster-Carr 97355A439 (8mm x 80mm Spring Steel Pull-Out Dowel Pin)
    axle = axle_xform * m_axle.axle_shaft()
    axle.label = "mcmaster_97355A439_dowel_pin"

    # 3. 2x McMaster-Carr 9506T4 2024 Aluminum Clamp-On Shaft Collars (8mm ID x 18mm OD x 9mm Wide, Stock M3 Screw)
    #    - Collar #1 (z_axle = -35.75mm -> Y_world = +31.25..+40.25mm): M3 head+tip key into spool_arm_right pocket
    #    - Collar #2 (z_axle = -16.00mm -> Y_world = +11.50..+20.50mm): anchors Spring #1 via spring_anchor_hub
    collar_trunnion = (axle_xform * bd.Pos(0.0, 0.0, -35.75)) * m_collar.shaft_collar()
    collar_trunnion.label = "mcmaster_9506T4_collar:trunnion_lock"

    collar_center = (axle_xform * bd.Pos(0.0, 0.0, -16.00)) * m_collar.shaft_collar()
    collar_center.label = "mcmaster_9506T4_collar:spring_lock"

    # 4. 2x McMaster-Carr 5972K222 608 Ball Bearings pressed into the ends of the 64mm rewinder drum (z_axle = +1.5mm)
    brg_left = (axle_xform * bd.Pos(0.0, 0.0, -26.75)) * m_brg.bearing_608()
    brg_left.label = "bearing_608:left"
    brg_right = (axle_xform * bd.Pos(0.0, 0.0, 29.75)) * m_brg.bearing_608()
    brg_right.label = "bearing_608:right"

    # 5. Series Torsion-Spring Drivetrain inside the 44.5mm drum chamber (z_axle = -20.75 to +23.75 mm):
    #    - spring_anchor_hub (z_axle = -16.00mm): keyed to collar_center M3 screw, captures Spring #1 Leg #1 (-10.53mm)
    #    - Spring #1 (z_axle = -4.60mm): McMaster 9271K635 (360-deg, 1.50 in-lbf max)
    #    - series_coupler (z_axle = +5.35mm): floating on 8mm shaft, couples Leg #2 (+1.33mm) to Spring #2 Leg #1 (+8.87mm)
    #    - Spring #2 (z_axle = +14.80mm): McMaster 9271K635 (720-deg combined travel!)
    #    - clutch_ring (z_axle = +17.20mm): calibrated 4-pawl clutch (~1.0-1.3 in-lbf slip), captures Leg #2 (+20.73mm)
    anchor_hub = (axle_xform * bd.Pos(0.0, 0.0, -16.00)) * m_anchor.spring_anchor_hub()
    anchor_hub.label = "spring_anchor_hub"

    mcm_spring_1 = (axle_xform * bd.Pos(0.0, 0.0, -4.60)) * m_mcm_spring.mcmaster_spring()
    mcm_spring_1.label = "mcmaster_9271K635_spring:stage_1"

    coupler = (axle_xform * bd.Pos(0.0, 0.0, 5.35)) * m_coupler.series_coupler()
    coupler.label = "series_coupler"

    mcm_spring_2 = (axle_xform * bd.Pos(0.0, 0.0, 14.80)) * m_mcm_spring.mcmaster_spring()
    mcm_spring_2.label = "mcmaster_9271K635_spring:stage_2"

    clutch = (axle_xform * bd.Pos(0.0, 0.0, 17.20)) * m_clutch.torsion_spring()
    clutch.label = "clutch_ring"

    # 6. Universal Threaded Spool Rewinder Drum (64mm long, centered at z_axle = +1.5mm -> 0.5mm clear of right arm)
    drum = (axle_xform * bd.Pos(0.0, 0.0, 1.5)) * m_drum.rewinder_drum()
    drum.label = "rewinder_drum"

    # 7. Universal Threaded Interleaving-Cone Spool Nut (at z_axle = +14.5mm = z_drum +13.0mm)
    nut = (axle_xform * bd.Pos(0.0, 0.0, 14.5)) * m_nut.spool_nut()
    nut.label = "spool_nut"

    return bd.Compound(
        children=[
            base, arm_left, arm_right, keeper_cap, axle, collar_trunnion, collar_center,
            brg_left, brg_right, anchor_hub, mcm_spring_1, coupler, mcm_spring_2,
            clutch, drum, nut,
        ],
        label="drybox_rewinder_assembly",
    )


if __name__ == "__main__":
    drybox_rewinder_assembly()
