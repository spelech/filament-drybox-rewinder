import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

export interface LoadedModelStats {
  partCount: number;
  triangleCount: number;
  supportsExplode: boolean;
  hasEnclosure: boolean;
}

interface TrackedPartNode {
  object: THREE.Object3D;
  basePosition: THREE.Vector3;
  explodeVector: THREE.Vector3;
  isEnclosure: boolean;
}

interface NodeExtras {
  partLabel?: string;
  explodeVec?: [number, number, number];
  isEnclosure?: boolean;
}

export class CadViewerController {
  private readonly canvas: HTMLCanvasElement;
  private readonly renderer: THREE.WebGLRenderer;
  private readonly scene: THREE.Scene;
  private readonly camera: THREE.PerspectiveCamera;
  private readonly controls: OrbitControls;
  private readonly loader: GLTFLoader;
  private readonly pmremGenerator: THREE.PMREMGenerator;
  private envTexture: THREE.Texture | null = null;
  private modelRoot: THREE.Group | null = null;
  private trackedNodes: TrackedPartNode[] = [];
  private defaultCamPos = new THREE.Vector3(240, 190, 260);
  private defaultTarget = new THREE.Vector3(0, 0, 0);
  private animationFrameId = 0;
  private disposed = false;
  private currentLoadToken = 0;
  private explodeFactor = 0;
  private hideEnclosure = false;
  private wireframe = false;

  public constructor(canvas: HTMLCanvasElement) {
    this.canvas = canvas;
    this.renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: true,
      alpha: true,
      preserveDrawingBuffer: true
    });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.08;

    this.scene = new THREE.Scene();

    this.pmremGenerator = new THREE.PMREMGenerator(this.renderer);
    const roomEnv = new RoomEnvironment();
    this.envTexture = this.pmremGenerator.fromScene(roomEnv, 0.04).texture;
    roomEnv.dispose();
    this.scene.environment = this.envTexture;

    const hemi = new THREE.HemisphereLight(0xffffff, 0x334155, 0.85);
    this.scene.add(hemi);

    const keyLight = new THREE.DirectionalLight(0xffffff, 1.35);
    keyLight.position.set(220, 340, 260);
    this.scene.add(keyLight);

    const rimLight = new THREE.DirectionalLight(0xdbeafe, 0.65);
    rimLight.position.set(-240, -120, -200);
    this.scene.add(rimLight);

    this.camera = new THREE.PerspectiveCamera(38, 16 / 10, 1, 4000);
    this.camera.position.copy(this.defaultCamPos);

    this.controls = new OrbitControls(this.camera, this.canvas);
    this.controls.enableDamping = false;
    this.controls.autoRotate = false;
    this.controls.autoRotateSpeed = 1.4;
    this.controls.minDistance = 45;
    this.controls.maxDistance = 1400;
    this.controls.addEventListener('change', () => {
      this.renderNow();
    });

    this.loader = new GLTFLoader();
    this.resize();
  }

  public resize(): void {
    if (this.disposed) {
      return;
    }
    const parent = this.canvas.parentElement;
    const width = Math.max(parent ? parent.clientWidth : this.canvas.clientWidth, 240);
    const height = Math.max(parent ? parent.clientHeight : this.canvas.clientHeight, 260);
    this.camera.aspect = width / height;
    this.camera.updateProjectionMatrix();
    this.renderer.setSize(width, height, false);
    this.renderNow();
  }

  public async loadModel(url: string, cameraPreset: 'iso' | 'plate' = 'iso'): Promise<LoadedModelStats> {
    const token = ++this.currentLoadToken;
    const gltf = await this.loader.loadAsync(url);
    if (this.disposed || token !== this.currentLoadToken) {
      return { partCount: 0, triangleCount: 0, supportsExplode: false, hasEnclosure: false };
    }

    this.clearCurrentModel();

    const root = gltf.scene;
    const tracked: TrackedPartNode[] = [];
    let triangleCount = 0;
    let supportsExplode = false;
    let hasEnclosure = false;

    root.traverse((obj: THREE.Object3D) => {
      if (obj instanceof THREE.Mesh) {
        const geom = obj.geometry as THREE.BufferGeometry;
        const idx = geom.getIndex();
        const pos = geom.getAttribute('position');
        if (idx) {
          triangleCount += Math.floor(idx.count / 3);
        } else if (pos) {
          triangleCount += Math.floor(pos.count / 3);
        }

        const extras = (obj.userData || obj.parent?.userData || {}) as NodeExtras;
        const rawVec = extras.explodeVec ?? [0, 0, 0];
        const explodeVec = new THREE.Vector3(rawVec[0], rawVec[1], rawVec[2]);
        if (explodeVec.lengthSq() > 0.1) {
          supportsExplode = true;
        }
        const isEnc = Boolean(extras.isEnclosure);
        if (isEnc) {
          hasEnclosure = true;
        }
        tracked.push({
          object: obj,
          basePosition: obj.position.clone(),
          explodeVector: explodeVec,
          isEnclosure: isEnc
        });
      }
    });

    this.modelRoot = root;
    this.trackedNodes = tracked;
    this.scene.add(root);

    this.applyStateToTrackedNodes();
    this.fitCameraToRoot(root, cameraPreset);
    this.renderNow();

    return {
      partCount: tracked.length,
      triangleCount,
      supportsExplode,
      hasEnclosure
    };
  }

  public setExplodeFactor(factor: number): void {
    this.explodeFactor = Math.max(0, Math.min(1, factor));
    this.applyStateToTrackedNodes();
    this.renderNow();
  }

  public setHideEnclosure(hide: boolean): void {
    this.hideEnclosure = hide;
    this.applyStateToTrackedNodes();
    this.renderNow();
  }

  public setWireframe(enabled: boolean): void {
    this.wireframe = enabled;
    this.applyStateToTrackedNodes();
    this.renderNow();
  }

  public setAutoRotate(enabled: boolean): void {
    this.controls.autoRotate = enabled;
    if (enabled) {
      if (!this.animationFrameId) {
        this.startLoop();
      }
    } else if (this.animationFrameId) {
      cancelAnimationFrame(this.animationFrameId);
      this.animationFrameId = 0;
      this.renderNow();
    }
  }

  public resetCamera(): void {
    this.camera.position.copy(this.defaultCamPos);
    this.controls.target.copy(this.defaultTarget);
    this.controls.update();
    this.renderNow();
  }

  public renderNow(): void {
    if (this.disposed) {
      return;
    }
    this.renderer.render(this.scene, this.camera);
  }

  public dispose(): void {
    this.disposed = true;
    if (this.animationFrameId) {
      cancelAnimationFrame(this.animationFrameId);
    }
    this.clearCurrentModel();
    this.controls.dispose();
    if (this.envTexture) {
      this.envTexture.dispose();
      this.envTexture = null;
    }
    this.pmremGenerator.dispose();
    this.renderer.dispose();
  }

  private applyStateToTrackedNodes(): void {
    for (const item of this.trackedNodes) {
      item.object.position.copy(item.basePosition).addScaledVector(item.explodeVector, this.explodeFactor);
      item.object.visible = !(this.hideEnclosure && item.isEnclosure);
      if (item.object instanceof THREE.Mesh) {
        const mat = item.object.material;
        if (Array.isArray(mat)) {
          for (const m of mat) {
            if ('wireframe' in m) {
              (m as THREE.MeshStandardMaterial).wireframe = this.wireframe;
            }
          }
        } else if (mat && 'wireframe' in mat) {
          (mat as THREE.MeshStandardMaterial).wireframe = this.wireframe;
        }
      }
    }
  }

  private fitCameraToRoot(root: THREE.Object3D, preset: 'iso' | 'plate'): void {
    const box = new THREE.Box3().setFromObject(root);
    const size = box.getSize(new THREE.Vector3());
    const center = box.getCenter(new THREE.Vector3());
    const maxDim = Math.max(size.x, size.y, size.z, 20);
    const fovRad = THREE.MathUtils.degToRad(this.camera.fov);
    const dist = (maxDim / (2 * Math.tan(fovRad / 2))) * 1.42;

    const dir = preset === 'plate'
      ? new THREE.Vector3(0.28, 0.92, 0.68).normalize()
      : new THREE.Vector3(0.72, 0.50, -0.78).normalize();

    this.defaultTarget.copy(center);
    this.defaultCamPos.copy(center).addScaledVector(dir, dist);
    this.camera.near = Math.max(0.5, dist / 100);
    this.camera.far = Math.max(2500, dist * 12);
    this.camera.updateProjectionMatrix();
    this.resetCamera();
  }

  private clearCurrentModel(): void {
    if (!this.modelRoot) {
      return;
    }
    this.scene.remove(this.modelRoot);
    this.modelRoot.traverse((obj: THREE.Object3D) => {
      if (obj instanceof THREE.Mesh) {
        obj.geometry.dispose();
        const mat = obj.material;
        if (Array.isArray(mat)) {
          mat.forEach((m) => m.dispose());
        } else if (mat) {
          mat.dispose();
        }
      }
    });
    this.modelRoot = null;
    this.trackedNodes = [];
  }

  private startLoop(): void {
    const tick = () => {
      if (this.disposed || !this.controls.autoRotate) {
        this.animationFrameId = 0;
        return;
      }
      this.animationFrameId = requestAnimationFrame(tick);
      this.controls.update();
      this.renderer.render(this.scene, this.camera);
    };
    tick();
  }
}
