"""Complete Wildone 4L Upside-Down Shelf-Mounted Drybox Auto-Rewinder Assembly (v9.0).

Architecture (v9.0 Destructive Sidewall M3 + 1-1/2" Sch 40 PVC Core + 4-Stage PETG Springs):
  - Sidewall M3 Heat-Set Trunnion Pucks + Captive Zero-X-Shift Swing Gates (`trunnion_puck_left/right`)
  - 1-1/2" Schedule 40 PVC Pipe Sleeve Core (`44.45 mm` = `1-3/4"` straight cut) + Skeletal Cones
  - PVC-Bore 4-Stage PETG Spiral Spring Pack + Calibrated 120 N*mm Clutch Ring
  - Downward Lid PTFE Bulkhead Port (`lid_ptfe_bulkhead_inner/outer`) for MMU3 shelf routing
"""

from __future__ import annotations
from cadgen import build123d as bd
from cadgen import step, stl, threemf
from lib import params as p

import base_cradle as m_ptfe
import spool_arm_left as m_arm_l
import spool_arm_right as m_arm_r
import axle_shaft as m_axle
import shaft_collar as m_nut_lock
import pvc_pipe as m_pvc
import pvc_bearing_plug as m_plug
import petg_spring as m_petg
import torsion_spring as m_clutch
import rewinder_drum as m_drum
import spool_nut as m_nut
import bearing_608 as m_brg
import drill_jigs as m_jigs


@step(out="../STEP/drybox_rewinder_assembly.step")
@stl(out="../STL/drybox_rewinder_assembly.stl")
@threemf(out="../3MF/drybox_rewinder_assembly.3mf")
def drybox_rewinder_assembly() -> bd.Compound:
    # Ensure auxiliary standalone STEPs (jigs, thumbwheel, gates, outer PTFE flange) are also generated
    m_jigs.drill_jig_sidewall()
    m_jigs.drill_jig_pvc()

    # 1. Downward Lid PTFE Bulkhead Sandwich at (X = +76.0, Y = 0.0, Z = 0.0) across 2.0 mm lid wall
    ptfe_in = bd.Pos(p.PTFE_PORT_X, 0.0, 2.0) * m_ptfe.base_cradle()
    ptfe_in.label = "lid_ptfe_bulkhead_inner"

    ptfe_out = bd.Pos(p.PTFE_PORT_X, 0.0, -9.0) * m_ptfe.lid_ptfe_bulkhead_outer()
    ptfe_out.label = "lid_ptfe_bulkhead_outer"

    # 2. Through-Wall M3 Heat-Set One-Piece Snap-Detent Sidewall Trunnion Pucks (Zero Gates / Zero Latches!)
    puck_left = m_arm_l.spool_arm_left()
    puck_left.label = "trunnion_puck_left"

    puck_right = m_arm_r.spool_arm_right()
    puck_right.label = "trunnion_puck_right"

    # Rotation & translation aligning Z-axis cylindrical parts onto Y-axis axle at (X = AXLE_X, Z = AXLE_HEIGHT_Z)
    # Note: Rot(90, 0, 0) maps +Z_local -> -Y_global and +Y_local -> +Z_global
    axle_xform = bd.Pos(p.AXLE_X, 0.0, p.AXLE_HEIGHT_Z) * bd.Rot(90.0, 0.0, 0.0)
    hub_xform = axle_xform * bd.Pos(0.0, 0.0, 0.70)  # Hub spans Y = -32.70..+31.30 mm

    # 3. Central Stationary Steel Axle: Home Depot Everbilt 5/16"-18 x 80mm Threaded Rod
    axle = axle_xform * m_axle.axle_shaft()
    axle.label = "threaded_rod_5_16_18"

    # 4. 2x Home Depot Everbilt 5/16"-18 Hex Nuts:
    #    - Nut #1 (30-deg vertical flats, Y = +31.325..+38.075 mm): locks rotation inside trunnion_puck_right!
    #    - Nut #2 (0-deg inside Stage 1 hex pocket): anchors the 4-stage PETG spring pack
    nut_trunnion = (axle_xform * bd.Pos(0.0, 0.0, -34.70) * bd.Rot(0.0, 0.0, 30.0)) * m_nut_lock.shaft_collar()
    nut_trunnion.label = "hex_nut_5_16_18:trunnion_lock"

    # 4b. 2x External Captive M3x16mm Keeper Thumb-Bolts (threads through outer wall directly beneath rod & hex nut!)
    def make_m3_keeper_pin() -> bd.Part:
        with bd.BuildPart() as kbp:
            bd.Cylinder(radius=1.50, height=12.00)
        pin = kbp.part
        pin.color = bd.Color(0.75, 0.78, 0.83)
        return pin

    xk_l, zk_l = p.AXLE_X - 1.80, 116.70
    keeper_knob_l = (bd.Pos(xk_l, -46.85, zk_l) * bd.Rot(90.0, 0.0, 0.0)) * m_nut.m3_thumbwheel()
    keeper_knob_l.label = "m3_thumbwheel:keeper_left"
    keeper_bolt_l = (bd.Pos(xk_l, -40.20, zk_l) * bd.Rot(90.0, 0.0, 0.0)) * make_m3_keeper_pin()
    keeper_bolt_l.label = "m3_bolt_16mm:keeper_left"

    xk_r, zk_r = p.AXLE_X - 4.20, 115.25
    keeper_knob_r = (bd.Pos(xk_r, 46.85, zk_r) * bd.Rot(-90.0, 0.0, 0.0)) * m_nut.m3_thumbwheel()
    keeper_knob_r.label = "m3_thumbwheel:keeper_right"
    keeper_bolt_r = (bd.Pos(xk_r, 40.20, zk_r) * bd.Rot(90.0, 0.0, 0.0)) * make_m3_keeper_pin()
    keeper_bolt_r.label = "m3_bolt_16mm:keeper_right"

    nut_spring = (hub_xform * bd.Pos(0.0, 0.0, -21.35)) * m_nut_lock.shaft_collar()
    nut_spring.label = "hex_nut_5_16_18:spring_lock"

    # 5. Off-The-Shelf 1-1/2" Sch 40 PVC Sleeve (44.45mm = 1-3/4") + Bearing Plug + 2x 608RS Bearings
    pvc = (hub_xform * bd.Pos(0.0, 0.0, -9.775)) * m_pvc.pvc_pipe()
    pvc.label = "pvc_pipe_1_5in_sch40"

    plug = (hub_xform * bd.Pos(0.0, 0.0, -28.00)) * m_plug.pvc_bearing_plug()
    plug.label = "pvc_bearing_plug"

    brg_right = (hub_xform * bd.Pos(0.0, 0.0, -28.25)) * m_brg.bearing_608()
    brg_right.label = "bearing_608:right"

    brg_left = (hub_xform * bd.Pos(0.0, 0.0, 28.25)) * m_brg.bearing_608()
    brg_left.label = "bearing_608:left"

    # 6. PVC-Bore 4-Stage PETG Spiral Spring Pack + Drive Spider + Calibrated 120 N*mm Clutch Ring
    s1 = (hub_xform * bd.Pos(0.0, 0.0, -19.70)) * m_petg.petg_spring_stage1()
    s1.label = "petg_spring_stage1"

    s2 = (hub_xform * bd.Pos(0.0, 0.0, -11.35)) * m_petg.petg_spring_stage2()
    s2.label = "petg_spring_stage2"

    s3 = (hub_xform * bd.Pos(0.0, 0.0, -3.20)) * m_petg.petg_spring_stage3()
    s3.label = "petg_spring_stage3"

    s4 = (hub_xform * bd.Pos(0.0, 0.0, 4.95)) * m_petg.petg_spring_stage4()
    s4.label = "petg_spring_stage4"

    drive_disc = (hub_xform * bd.Pos(0.0, 0.0, 10.35)) * m_petg.clutch_drive_disc()
    drive_disc.label = "clutch_drive_disc"

    clutch = (hub_xform * bd.Pos(0.0, 0.0, 17.50)) * m_clutch.torsion_spring()
    clutch.label = "clutch_ring"

    # 7. Skeletal Fixed-Cone + Clutch End-Cap (`pvc_cap_fixed_clutch`) & Removable Split-Collar Cone + Thumbwheel
    cap_fixed = (hub_xform * bd.Pos(0.0, 0.0, 19.225)) * m_drum.rewinder_drum()
    cap_fixed.label = "pvc_cap_fixed_clutch"

    cone_clamp = (hub_xform * bd.Pos(0.0, 0.0, -21.00)) * m_nut.spool_nut()
    cone_clamp.label = "spool_cone_clamp"

    thumbwheel = (hub_xform * bd.Pos(12.6, 32.4, -26.00) * bd.Rot(0.0, 90.0, 0.0)) * m_nut.m3_thumbwheel()
    thumbwheel.label = "m3_thumbwheel"

    return bd.Compound(
        children=[
            ptfe_in, ptfe_out,
            puck_left, puck_right,
            keeper_knob_l, keeper_bolt_l, keeper_knob_r, keeper_bolt_r,
            axle, nut_trunnion, nut_spring,
            pvc, plug, brg_right, brg_left,
            s1, s2, s3, s4, drive_disc, clutch,
            cap_fixed, cone_clamp, thumbwheel,
        ],
        label="drybox_rewinder_assembly",
    )


if __name__ == "__main__":
    drybox_rewinder_assembly()
