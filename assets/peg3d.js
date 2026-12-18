/* Estribo 3D de la portada: gira solo, sigue al ratón y se inclina al bajar. Modelo: portfolio/model/estribo.glb (STEP real). */
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';

const canvas = document.querySelector('canvas.peg');
if (canvas) init();

function init() {
  const host = canvas.parentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 1.75));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.2;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  const scene = new THREE.Scene();
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.02).texture;
  scene.add(new THREE.HemisphereLight(0xffffff, 0xb8c0c8, 1.0));
  const key = new THREE.DirectionalLight(0xffffff, 2.4); key.position.set(3, 5, 6); scene.add(key);
  const blue = new THREE.DirectionalLight(0x6f9bd6, 1.2); blue.position.set(-5, -2, -3); scene.add(blue);
  const tint = () => { const l = document.documentElement.getAttribute('data-theme') === 'light'; blue.color.set(l ? 0x6f9bd6 : 0xd4b98a); renderer.toneMappingExposure = l ? 1.2 : 1.05; };
  addEventListener('themechange', tint); tint();
  const camera = new THREE.PerspectiveCamera(26, 1, 0.1, 100); camera.position.set(0, 0, 7);
  const mat = new THREE.MeshPhysicalMaterial({ color: 0xd4d8dc, metalness: 0.9, roughness: 0.26, clearcoat: 0.3, envMapIntensity: 1.5, side: THREE.DoubleSide });
  const pivot = new THREE.Group(); scene.add(pivot);

  new GLTFLoader().load(canvas.dataset.model, g => {
    const obj = g.scene, box = new THREE.Box3().setFromObject(obj), size = box.getSize(new THREE.Vector3()), c = box.getCenter(new THREE.Vector3());
    obj.position.sub(c);
    const meshes = []; obj.traverse(o => { if (o.isMesh) meshes.push(o); });
    meshes.forEach(o => { o.material = mat; o.geometry = toCreasedNormals(o.geometry, THREE.MathUtils.degToRad(35)); });
    const holder = new THREE.Group(); holder.add(obj); holder.scale.setScalar(2.6 / Math.max(size.x, size.y, size.z));
    pivot.add(holder);
    host.classList.add('loaded');
  });

  let W = 1, H = 1, mx = 0, my = 0, tx = 0, ty = 0, scrollP = 0, visible = true;
  function resize() { W = host.clientWidth; H = host.clientHeight; renderer.setSize(W, H, false); camera.aspect = W / H; camera.updateProjectionMatrix(); camera.position.z = W < 700 ? 9.5 : 7; }
  addEventListener('resize', resize); resize();
  addEventListener('pointermove', e => { tx = (e.clientX / innerWidth - 0.5) * 2; ty = (e.clientY / innerHeight - 0.5) * 2; }, { passive: true });
  addEventListener('scroll', () => { const r = host.getBoundingClientRect(); scrollP = Math.min(1, Math.max(0, -r.top / r.height)); visible = r.bottom > 0; }, { passive: true });

  const clock = new THREE.Clock();
  (function frame() {
    requestAnimationFrame(frame);
    if (!visible) return;
    const t = clock.getElapsedTime();
    mx += (tx - mx) * 0.06; my += (ty - my) * 0.06;
    const spin = reduce ? 0 : t * 0.35;
    pivot.rotation.set(0.35 + my * 0.35 + scrollP * 0.8, spin + mx * 0.6, -0.28 + scrollP * 0.6);
    pivot.position.y = (reduce ? 0 : Math.sin(t * 0.9) * 0.05) - scrollP * 0.8;
    renderer.render(scene, camera);
  })();
}
