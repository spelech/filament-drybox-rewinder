---
layout: home

hero:
  name: "4L Drybox Rewinder"
  text: "Auto-Rewinding Filament Drybox for MMU3"
  tagline: "Upside-down 4L Wildone / Skroam enclosure with a 1-1/2 in PVC core, 4-stage PETG spiral springs, captive M3 keeper-bolt trunnions, and full poka-yoke assembly keying."
  image:
    src: /images/v9_5_full_drybox_windowed.png
    alt: Full 4L Auto-Rewinding Filament Drybox Assembly
  actions:
    - theme: brand
      text: Download Print & CAD Files
      link: /downloads
    - theme: alt
      text: BOM & Build Guide
      link: /bom-and-build
    - theme: alt
      text: View on GitHub
      link: https://github.com/spelech/filament-drybox-rewinder

features:
  - icon: 🖨️
    title: Single-Plate Print Kit (83 g PETG)
    details: Print all 16 drybox parts flat on one 250 x 210 mm Prusa MK3.5S bed in 3h 59m with zero supports and zero slicer warnings.
  - icon: 🌀
    title: 450 mm MMU3 Retraction Capture
    details: Four series-coupled PETG spiral springs and a 120 N·mm 4-pawl slipping clutch rewind >1.8 revolutions without over-torquing.
  - icon: 🔩
    title: Captive M3 Keeper-Bolt Trunnions
    details: Rigid Hex-slot and U-slot sidewall pucks lock a 3.00 in steel 5/16-18 spindle beneath external thumb-bolts that stay captive during spool swaps.
  - icon: 🧩
    title: 100% Poka-Yoke Mistake-Proofing
    details: Chiral wall bolt offsets, asymmetric spindle slots, reversible PVC holes, and keyed clutch interfaces prevent backwards assembly.
---

<script setup lang="ts">
import { withBase } from 'vitepress';
</script>

## Interactive 3D CAD Explorer

Spin, zoom, hide the outer container, and drag the **Explode** slider to inspect every mechanical component directly in your browser.

<ClientOnly>
  <ModelViewer3D />
</ClientOnly>

## Engineering Render Gallery (`v0.9.5`)

<div class="render-gallery-grid">
  <figure class="render-card">
    <img :src="withBase('/images/v9_5_rewinder_assembly_iso.png')" alt="Assembled Rewinder Hub and Trunnions" loading="lazy" />
    <figcaption>Assembled 1-1/2 in Schedule 40 PVC rewinder core, keyed sidewall trunnion pucks, and spout PTFE bulkhead.</figcaption>
  </figure>
  <figure class="render-card">
    <img :src="withBase('/images/v9_5_dfa_pucks_closeup.png')" alt="Keyed Hex and U-Slot Trunnion Pucks" loading="lazy" />
    <figcaption>Right 13.10 mm Hex-slot puck (Hex mark) and Left 8.36 mm U-slot puck (L mark) with steel M3 x 16 mm keeper pins.</figcaption>
  </figure>
  <figure class="render-card">
    <img :src="withBase('/images/v9_5_dfa_cutaway_section.png')" alt="Cutaway Section of PVC Core and Springs" loading="lazy" />
    <figcaption>Cutaway section showing the 4-stage PETG spiral spring pack, anti-inversion clutch keys, and clamped 5/16-18 axle.</figcaption>
  </figure>
  <figure class="render-card">
    <img :src="withBase('/images/v9_5_dfa_exploded_view.png')" alt="Exploded Assembly View" loading="lazy" />
    <figcaption>Exploded view of all printed PETG components, 608RS bearings, reversible PVC sleeve, and steel hardware.</figcaption>
  </figure>
  <figure class="render-card">
    <img :src="withBase('/images/v9_5_plate1_layout.png')" alt="Plate 1 Complete 16-Part Drybox Build Layout" loading="lazy" />
    <figcaption>Plate 1 (226.6 x 188.0 mm): all 16 flat-printable parts for one complete drybox on a single Prusa MK3.5S plate.</figcaption>
  </figure>
  <figure class="render-card">
    <img :src="withBase('/images/v9_5_plate2_jigs.png')" alt="Plate 2 Reusable PVC Miter and Sidewall Drill Jigs" loading="lazy" />
    <figcaption>Plate 2 (151.0 x 141.1 mm): reusable 90-degree PVC hacksaw miter/drill box and chiral sidewall M3 drill jig.</figcaption>
  </figure>
</div>
