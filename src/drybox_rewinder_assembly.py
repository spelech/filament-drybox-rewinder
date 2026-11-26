"""Complete Wildone 4L Cereal Drybox Auto-Rewinder Assembly (v7: Home Depot 5/16"-18 Axle + Printed PETG Springs)."""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl, threemf
from lib import params as p

import base_cradle as m_base
import spool_arm_left as m_arm_l
import spool_arm_right as m_arm_r
import axle_keeper_cap as m_cap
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
    # 1. Flat-printable Lid_Base collar (12mm tall) + Separate Flat-Printable Left & Right Arms + Tool-less Snap Clip
    base = m_base.base_cradle()
    base.label = "base_cradle"

    arm_left = m_arm_l.spool_arm_left()
    arm_left.label = "spool_arm_left"

    arm_right = m_arm_r.spool_arm_right()
    arm_right.label = "spool_arm_right"

    keeper_cap = m_cap.axle_keeper_cap()
    keeper_cap.label = "axle_keeper_cap"

    # Rotation & translation to align Z-axis cylindrical parts onto the Y-axis axle at Z = AXLE_HEIGHT_Z (122.0mm)
    axle_xform = bd.Pos(0.0, 0.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)

    # 2. Central stationary steel axle: Home Depot Everbilt 5/16"-18 x 80mm Zinc-Plated Threaded Rod
    axle = axle_xform * m_axle.axle_shaft()
    axle.label = "threaded_rod_5_16_18"

    # 3. 2x Home Depot Everbilt 5/16"-18 Zinc Hex Nuts (1/2" AF x 6.75mm thick, replaces both McMaster 9506T4 collars!)
    #    - Nut #1 (z_axle = -35.75mm -> Y = +32.375..+39.125mm): drops into spool_arm_right hex saddle
    #    - Nut #2 (z_axle = -16.50mm -> Y = +13.125..+19.875mm): anchors petg_spring_stage1 (or McMaster spring_anchor_hub!)
    nut_trunnion = (axle_xform * bd.Pos(0.0, 0.0, -35.75)) * m_nut_lock.shaft_collar()
    nut_trunnion.label = "hex_nut_5_16_18:trunnion_lock"

    nut_spring = (axle_xform * bd.Pos(0.0, 0.0, -16.50)) * m_nut_lock.shaft_collar()
    nut_spring.label = "hex_nut_5_16_18:spring_lock"

    # 4. 2x User's 608RS Ball Bearings pressed into the ends of the 64mm rewinder drum (z_axle = +1.5mm)
    brg_left = (axle_xform * bd.Pos(0.0, 0.0, -26.75)) * m_brg.bearing_608()
    brg_left.label = "bearing_608:left"
    brg_right = (axle_xform * bd.Pos(0.0, 0.0, 29.75)) * m_brg.bearing_608()
    brg_right.label = "bearing_608:right"

    # 5. Primary 3-Stage Printed PETG Spiral Spring Drivetrain inside the 44.5mm drum chamber (z_axle = -20.75..+23.75):
    #    - Stage 1 (z_axle = -15.55mm): hex pocket locks to nut_spring -> CCW spiral -> +Z outer tabs (0/180 deg)
    #    - Stage 2 (z_axle =  -5.55mm): -Z outer slots -> CW spiral -> +Z inner hex boss
    #    - Stage 3 (z_axle =  +4.45mm): -Z inner hex socket -> CCW spiral -> +Z outer clutch tabs (98/278 deg)
    #    - Clutch Ring (z_axle = +17.20mm): dual-use 4-pawl slipping clutch (also accepts McMaster 9271K635 backup!)
    s1 = (axle_xform * bd.Pos(0.0, 0.0, -15.55)) * m_petg.petg_spring_stage1()
    s1.label = "petg_spring_stage1"

    s2 = (axle_xform * bd.Pos(0.0, 0.0, -5.55)) * m_petg.petg_spring_stage2()
    s2.label = "petg_spring_stage2"

    s3 = (axle_xform * bd.Pos(0.0, 0.0, 4.45)) * m_petg.petg_spring_stage3()
    s3.label = "petg_spring_stage3"

    clutch = (axle_xform * bd.Pos(0.0, 0.0, 17.20)) * m_clutch.torsion_spring()
    clutch.label = "clutch_ring"

    # 6. Universal Threaded Spool Rewinder Drum (64mm long, centered at z_axle = +1.5mm)
    drum = (axle_xform * bd.Pos(0.0, 0.0, 1.5)) * m_drum.rewinder_drum()
    drum.label = "rewinder_drum"

    # 7. Universal Threaded Interleaving-Cone Spool Nut (at z_axle = +14.5mm)
    nut = (axle_xform * bd.Pos(0.0, 0.0, 14.5)) * m_nut.spool_nut()
    nut.label = "spool_nut"

    return bd.Compound(
        children=[
            base, arm_left, arm_right, keeper_cap, axle, nut_trunnion, nut_spring,
            brg_left, brg_right, s1, s2, s3, clutch, drum, nut,
        ],
        label="drybox_rewinder_assembly",
    )


if __name__ == "__main__":
    drybox_rewinder_assembly()
