"""Complete Wildone 4L Right-Side-Up Drybox Auto-Rewinder Assembly (v8.0: 4-Stage PETG Springs + Bayonet J-Hook)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl, threemf
from lib import params as p

import base_cradle as m_base
import spool_arm_left as m_arm_l
import spool_arm_right as m_arm_r
import axle_shaft as m_axle
import shaft_collar as m_nut_lock
import petg_spring as m_petg
import torsion_spring as m_clutch
import rewinder_drum as m_drum
import spool_nut as m_nut
import bearing_608 as m_brg


@step(out="../STEP/drybox_rewinder_assembly.step")
@stl(out="../STL/drybox_rewinder_assembly.stl")
@threemf(out="../3MF/drybox_rewinder_assembly.3mf")
def drybox_rewinder_assembly() -> bd.Compound:
    # 1. Right-Side-Up Rigid Box-Floor Base (168x79mm) + Wide-Stance Flat Arms w/ Bayonet J-Hook Anti-Lift Saddles
    base = m_base.base_cradle()
    base.label = "base_cradle"

    arm_left = m_arm_l.spool_arm_left()
    arm_left.label = "spool_arm_left"

    arm_right = m_arm_r.spool_arm_right()
    arm_right.label = "spool_arm_right"

    # Rotation & translation aligning Z-axis cylindrical parts onto Y-axis axle at Z = AXLE_HEIGHT_Z (116.0mm)
    axle_xform = bd.Pos(0.0, 0.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)

    # 2. Central stationary steel axle: Home Depot Everbilt 5/16"-18 x 75mm Zinc-Plated Threaded Rod
    axle = axle_xform * m_axle.axle_shaft()
    axle.label = "threaded_rod_5_16_18"

    # 3. 2x Home Depot Everbilt 5/16"-18 Zinc Hex Nuts (1/2" AF x 6.75mm thick, zero shaft collars!)
    #    - Nut #1 (z_axle = -35.75mm -> Y = +32.375..+39.125mm): slides into spool_arm_right Bayonet J-hook hex track
    #    - Nut #2 (z_axle = -17.00mm -> Y = +13.625..+20.375mm): locks petg_spring_stage1 (or McMaster backup hub)
    nut_trunnion = (axle_xform * bd.Pos(0.0, 0.0, -35.75)) * m_nut_lock.shaft_collar()
    nut_trunnion.label = "hex_nut_5_16_18:trunnion_lock"

    nut_spring = (axle_xform * bd.Pos(0.0, 0.0, -17.00)) * m_nut_lock.shaft_collar()
    nut_spring.label = "hex_nut_5_16_18:spring_lock"

    # 4. 2x User's 608RS Ball Bearings pressed into the ends of the 64mm rewinder drum (z_axle = +1.80mm)
    brg_left = (axle_xform * bd.Pos(0.0, 0.0, -26.45)) * m_brg.bearing_608()
    brg_left.label = "bearing_608:left"
    brg_right = (axle_xform * bd.Pos(0.0, 0.0, 30.05)) * m_brg.bearing_608()
    brg_right.label = "bearing_608:right"

    # 5. Simulation-Optimized 4-Stage PETG Spiral Spring Pack + Drive Spider + Calibrated 120 N*mm Clutch Ring
    #    inside rewinder_drum's 45.6mm x 41.8mm chamber (z_axle = -21.00 to +24.60 mm):
    s1 = (axle_xform * bd.Pos(0.0, 0.0, -16.50)) * m_petg.petg_spring_stage1()
    s1.label = "petg_spring_stage1"

    s2 = (axle_xform * bd.Pos(0.0, 0.0, -8.35)) * m_petg.petg_spring_stage2()
    s2.label = "petg_spring_stage2"

    s3 = (axle_xform * bd.Pos(0.0, 0.0, -0.55)) * m_petg.petg_spring_stage3()
    s3.label = "petg_spring_stage3"

    s4 = (axle_xform * bd.Pos(0.0, 0.0, 7.25)) * m_petg.petg_spring_stage4()
    s4.label = "petg_spring_stage4"

    drive_disc = (axle_xform * bd.Pos(0.0, 0.0, 12.50)) * m_petg.clutch_drive_disc()
    drive_disc.label = "clutch_drive_disc"

    clutch = (axle_xform * bd.Pos(0.0, 0.0, 19.10)) * m_clutch.torsion_spring()
    clutch.label = "clutch_ring"

    # 6. Universal Threaded Spool Rewinder Drum (64mm long, centered at z_axle = +1.80mm -> Y = -33.80..+30.20mm)
    drum = (axle_xform * bd.Pos(0.0, 0.0, 1.80)) * m_drum.rewinder_drum()
    drum.label = "rewinder_drum"

    # 7. Universal Threaded Interleaving-Cone Spool Nut (at z_axle = +14.80mm = z_drum + 13.0mm)
    nut = (axle_xform * bd.Pos(0.0, 0.0, 14.80)) * m_nut.spool_nut()
    nut.label = "spool_nut"

    return bd.Compound(
        children=[
            base, arm_left, arm_right, axle, nut_trunnion, nut_spring,
            brg_left, brg_right, s1, s2, s3, s4, drive_disc, clutch, drum, nut,
        ],
        label="drybox_rewinder_assembly",
    )


if __name__ == "__main__":
    drybox_rewinder_assembly()
