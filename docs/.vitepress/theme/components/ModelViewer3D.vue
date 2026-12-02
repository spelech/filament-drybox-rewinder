<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref } from 'vue';
import { withBase } from 'vitepress';
import { CadViewerController, type LoadedModelStats } from '../viewerEngine';

interface ViewerPreset {
  id: string;
  label: string;
  file: string;
  camera: 'iso' | 'plate';
  caption: string;
  downloadHref: string;
  downloadLabel: string;
}

const PRESETS: ViewerPreset[] = [
  {
    id: 'full',
    label: 'Full 4L Drybox',
    file: '/models/full_drybox_windowed.glb',
    camera: 'iso',
    caption: 'Upside-down calipered 4L Skroam/Wildone container, 1 kg spool, external M3 keeper thumbwheels, and downward PTFE exit.',
    downloadHref: 'https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/full_drybox_with_box_and_spool.step',
    downloadLabel: 'Download Full Assembly (.step)'
  },
  {
    id: 'core',
    label: 'Rewinder Core & Pucks',
    file: '/models/rewinder_assembly.glb',
    camera: 'iso',
    caption: '1-1/2 in Sch 40 PVC sleeve, keyed Left U-slot & Right Hex-slot trunnion pucks, captive M3 keeper pins, and spout bulkhead.',
    downloadHref: 'https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/drybox_rewinder_assembly.step',
    downloadLabel: 'Download Core Assembly (.step)'
  },
  {
    id: 'cutaway',
    label: 'Internal Cutaway',
    file: '/models/cutaway_section.glb',
    camera: 'iso',
    caption: 'Cross-section revealing the 4-stage PETG spiral spring pack, anti-inversion clutch keys, and inner-race-clamped 5/16-18 axle.',
    downloadHref: 'https://github.com/spelech/filament-drybox-rewinder/raw/main/STEP/drybox_cutaway_section.step',
    downloadLabel: 'Download Cutaway (.step)'
  },
  {
    id: 'plate1',
    label: 'Plate 1 (16-Part Kit)',
    file: '/models/plate1_complete_drybox.glb',
    camera: 'plate',
    caption: 'Single 250 x 210 mm Prusa MK3.5S PETG build plate containing all 16 support-free parts for one complete drybox (83.0 g, 3h 59m).',
    downloadHref: 'https://github.com/spelech/filament-drybox-rewinder/raw/main/3MF/plate1_complete_drybox_v9.3mf',
    downloadLabel: 'Download Plate 1 (.3mf)'
  },
  {
    id: 'plate2',
    label: 'Plate 2 (Shop Jigs)',
    file: '/models/plate2_drill_jigs.glb',
    camera: 'plate',
    caption: 'Reusable 90-degree PVC hacksaw miter/drill box and chiral sidewall M3 drill jig (print once for all dryboxes).',
    downloadHref: 'https://github.com/spelech/filament-drybox-rewinder/raw/main/3MF/plate2_reusable_drill_jigs.3mf',
    downloadLabel: 'Download Plate 2 (.3mf)'
  }
];

const canvasRef = ref<HTMLCanvasElement | null>(null);
const activePresetId = ref<string>('full');
const isLoading = ref<boolean>(true);
const loadError = ref<string>('');
const explodePct = ref<number>(0);
const hideEnclosure = ref<boolean>(false);
const wireframe = ref<boolean>(false);
const autoRotate = ref<boolean>(false);
const stats = ref<LoadedModelStats>({
  partCount: 0,
  triangleCount: 0,
  supportsExplode: true,
  hasEnclosure: true
});

let controller: CadViewerController | null = null;
let resizeObserver: ResizeObserver | null = null;

const activePreset = computed<ViewerPreset>(() => {
  return PRESETS.find((p) => p.id === activePresetId.value) ?? PRESETS[0];
});

async function selectPreset(preset: ViewerPreset): Promise<void> {
  activePresetId.value = preset.id;
  if (!controller) {
    return;
  }
  isLoading.value = true;
  loadError.value = '';
  explodePct.value = 0;
  hideEnclosure.value = false;
  controller.setExplodeFactor(0);
  controller.setHideEnclosure(false);
  try {
    const loaded = await controller.loadModel(withBase(preset.file), preset.camera);
    stats.value = loaded;
  } catch (err) {
    loadError.value = err instanceof Error ? err.message : 'Failed to load 3D model.';
  } finally {
    isLoading.value = false;
  }
}

function onExplodeInput(event: Event): void {
  const target = event.target as HTMLInputElement;
  const val = Number(target.value);
  explodePct.value = val;
  controller?.setExplodeFactor(val / 100);
}

function toggleHideEnclosure(): void {
  hideEnclosure.value = !hideEnclosure.value;
  controller?.setHideEnclosure(hideEnclosure.value);
}

function toggleWireframe(): void {
  wireframe.value = !wireframe.value;
  controller?.setWireframe(wireframe.value);
}

function toggleAutoRotate(): void {
  autoRotate.value = !autoRotate.value;
  controller?.setAutoRotate(autoRotate.value);
}

function resetView(): void {
  explodePct.value = 0;
  controller?.setExplodeFactor(0);
  controller?.resetCamera();
}

onMounted(async () => {
  if (!canvasRef.value) {
    return;
  }
  try {
    controller = new CadViewerController(canvasRef.value);
    if (canvasRef.value.parentElement && typeof ResizeObserver !== 'undefined') {
      resizeObserver = new ResizeObserver(() => controller?.resize());
      resizeObserver.observe(canvasRef.value.parentElement);
    }
    await selectPreset(activePreset.value);
  } catch (err) {
    isLoading.value = false;
    loadError.value = err instanceof Error ? err.message : 'WebGL initialization failed.';
  }
});

onBeforeUnmount(() => {
  resizeObserver?.disconnect();
  resizeObserver = null;
  controller?.dispose();
  controller = null;
});
</script>

<template>
  <section
    class="cad-viewer-shell"
    data-testid="cad-viewer"
    :data-loaded="!isLoading && !loadError ? 'true' : 'false'"
    :data-preset="activePreset.id"
  >
    <div class="cad-viewer-tabs" role="tablist" aria-label="3D CAD Model Presets">
      <button
        v-for="preset in PRESETS"
        :key="preset.id"
        type="button"
        role="tab"
        class="cad-tab-btn"
        :class="{ active: preset.id === activePreset.id }"
        :aria-selected="preset.id === activePreset.id"
        :data-testid="`preset-${preset.id}`"
        @click="selectPreset(preset)"
      >
        {{ preset.label }}
      </button>
    </div>

    <div class="cad-stage-wrap">
      <canvas ref="canvasRef" class="cad-canvas" data-testid="cad-canvas" />

      <div v-if="isLoading" class="cad-overlay" data-testid="cad-loading">
        <span>Loading 3D geometry...</span>
      </div>
      <div v-else-if="loadError" class="cad-overlay cad-error" data-testid="cad-error">
        <span>{{ loadError }}</span>
      </div>

      <div class="cad-hud-hint">
        Drag to orbit · Scroll to zoom · Right-drag to pan
      </div>
    </div>

    <div class="cad-toolbar">
      <label
        v-if="stats.supportsExplode"
        class="cad-explode-control"
        data-testid="explode-control"
      >
        <span class="cad-explode-label">Explode: <strong>{{ explodePct }}%</strong></span>
        <input
          type="range"
          min="0"
          max="100"
          step="1"
          :value="explodePct"
          aria-label="Explode assembly percentage"
          data-testid="explode-slider"
          @input="onExplodeInput"
        />
      </label>

      <div class="cad-action-group">
        <button
          v-if="stats.hasEnclosure"
          type="button"
          class="cad-ctrl-btn"
          :class="{ active: hideEnclosure }"
          data-testid="toggle-enclosure"
          @click="toggleHideEnclosure"
        >
          {{ hideEnclosure ? 'Show Bin & Spool' : 'Hide Bin & Spool' }}
        </button>
        <button
          type="button"
          class="cad-ctrl-btn"
          :class="{ active: autoRotate }"
          data-testid="toggle-autorotate"
          @click="toggleAutoRotate"
        >
          Auto-Rotate
        </button>
        <button
          type="button"
          class="cad-ctrl-btn"
          :class="{ active: wireframe }"
          data-testid="toggle-wireframe"
          @click="toggleWireframe"
        >
          Wireframe
        </button>
        <button
          type="button"
          class="cad-ctrl-btn"
          data-testid="reset-camera"
          @click="resetView"
        >
          Reset View
        </button>
      </div>
    </div>

    <div class="cad-footer-bar">
      <div class="cad-caption">
        <p>{{ activePreset.caption }}</p>
        <span class="cad-stats" data-testid="cad-stats">
          {{ stats.partCount }} meshes · {{ stats.triangleCount.toLocaleString() }} triangles
        </span>
      </div>
      <a
        class="cad-download-cta"
        :href="activePreset.downloadHref"
        data-testid="preset-download-link"
      >
        {{ activePreset.downloadLabel }}
      </a>
    </div>
  </section>
</template>
