/* Estribo 3D fijo en pantalla que gira con el scroll (referencia: botellas de Pinterest).
   Si existe model/estribo.glb (exportado del STEP real) se usa ese; si no, un modelo simplificado. */
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';

const story = document.querySelector('.story');
const canvas = story && story.querySelector('canvas.model');
if (story && canvas) init();

function init() {
  const stage = story.querySelector('.stage');
  const steps = [...story.querySelectorAll('.story-step')];
  const dots = [...story.querySelectorAll('.dots i')];
  const N = steps.length;

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.75));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.15;
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.02).texture;
  scene.add(new THREE.HemisphereLight(0xffffff, 0xb8c0c8, 0.9));

  const camera = new THREE.PerspectiveCamera(28, 1, 0.1, 100);
  camera.position.set(0, 0, 7.2);

  const key = new THREE.DirectionalLight(0xffffff, 2.6); key.position.set(3, 4, 6); scene.add(key);
  const fill = new THREE.DirectionalLight(0xdfe6ee, 0.7); fill.position.set(-5, 2, 4); scene.add(fill);
  const rim = new THREE.DirectionalLight(0x6f9bd6, 1.2); rim.position.set(-4, -1, -3); scene.add(rim);

  const pivot = new THREE.Group(); scene.add(pivot);

  // Aluminio mecanizado
  const alu = new THREE.MeshPhysicalMaterial({ color: 0xc9ced3, metalness: 0.95, roughness: 0.24, envMapIntensity: 1.25, clearcoat: 0.3, clearcoatRoughness: 0.4, side: THREE.DoubleSide });
  const wire = new THREE.MeshBasicMaterial({ color: 0x1f4e8c, wireframe: true, transparent: true, opacity: 0 });

  const wireColor = new THREE.Color(0xd4b98a);
  const model = buildPeg(alu, wire);
  pivot.add(model.group);

  // Modelo real si existe
  fetch('model/estribo.glb', { method: 'HEAD' }).then(r => {
    if (!r.ok) return;
    new GLTFLoader().load('model/estribo.glb', g => {
      const obj = g.scene;
      const box = new THREE.Box3().setFromObject(obj), size = box.getSize(new THREE.Vector3()), c = box.getCenter(new THREE.Vector3());
      obj.position.sub(c);
      const s = 2.3 / Math.max(size.x, size.y, size.z);
      const holder = new THREE.Group(); holder.add(obj); holder.scale.setScalar(s);
      const wires = [];
      const meshes = []; obj.traverse(o => { if (o.isMesh) meshes.push(o); });
      meshes.forEach(o => {
        o.material = alu;
        o.geometry = toCreasedNormals(o.geometry, THREE.MathUtils.degToRad(35));
        const w = new THREE.Mesh(o.geometry, wire.clone()); w.material.opacity = 0;
        o.add(w); wires.push(w);
      });
      pivot.remove(model.group); pivot.add(holder); model.group = holder; model.wire = wires;
      const note = story.querySelector('.model-note'); if (note) note.remove();
    });
  }).catch(() => {});

  // Fotogramas clave por paso: x (relativo al ancho), rotaciones, escala, fondo
  const K = [
    { x: 0.00, y: 0.05, rx: 0.45, ry: 0.28, rz: -0.22, s: 1.25, w: 0 },
    { x: 0.26, y: 0.02, rx: 0.35, ry: 1.75, rz: 0.45, s: 1.0, w: 0 },
    { x: -0.24, y: 0.04, rx: 0.9, ry: 3.1, rz: -0.15, s: 1.15, w: 0 },
    { x: 0.25, y: 0.02, rx: 0.2, ry: 4.6, rz: 1.15, s: 0.95, w: 1 },
    { x: 0.00, y: 0.05, rx: 0.45, ry: 6.28 + 0.28, rz: -0.2, s: 1.3, w: 0 },
  ];
  // Fondos por tema: oscuro (grafito cálido) y claro (azul de plano)
  const BG = {
    dark: [[20, 21, 19], [18, 21, 24], [27, 23, 18], [19, 23, 21], [20, 21, 19]],
    light: [[22, 52, 104], [19, 47, 96], [26, 58, 112], [17, 45, 92], [22, 52, 104]],
  };
  const theme = () => document.documentElement.getAttribute('data-theme') === 'light' ? 'light' : 'dark';
  function themeColors() {
    const l = theme() === 'light';
    wireColor.set(l ? 0xe8f0fa : 0xd4b98a);
    rim.color.set(l ? 0x9fc3f0 : 0xd4b98a);
  }
  window.addEventListener('themechange', themeColors); themeColors();
  const smooth = t => t * t * (3 - 2 * t);
  const lerp = (a, b, t) => a + (b - a) * t;

  let progress = 0, target = 0, active = -1, visible = false, W = 1, H = 1;

  function resize() {
    W = stage.clientWidth; H = stage.clientHeight;
    renderer.setSize(W, H, false);
    camera.aspect = W / H; camera.updateProjectionMatrix();
    camera.position.z = W < 800 ? 9.5 : 7.2;
  }
  function readScroll() {
    const r = story.getBoundingClientRect();
    const total = story.offsetHeight - window.innerHeight;
    target = Math.min(1, Math.max(0, -r.top / total));
    visible = r.bottom > 0 && r.top < window.innerHeight;
    story.classList.toggle('started', target > 0.02);
  }
  function setStep(i) {
    if (i === active) return; active = i;
    steps.forEach((s, k) => s.classList.toggle('active', k === i));
    dots.forEach((d, k) => d.classList.toggle('on', k === i));
    const c = steps[i] && steps[i].querySelector('[data-count]');
    if (c && window.countUp) window.countUp(c);
  }

  const clock = new THREE.Clock();
  function frame() {
    requestAnimationFrame(frame);
    if (!visible) return;
    progress += (target - progress) * 0.09;
    const f = progress * (N - 1), i = Math.min(N - 2, Math.floor(f)), t = smooth(Math.min(1, f - i));
    const a = K[i], b = K[i + 1];
    setStep(Math.min(N - 1, Math.round(f)));
    const mobile = W < 800;
    const worldW = 2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * camera.position.z * camera.aspect;
    const idle = clock.getElapsedTime();
    pivot.position.x = (mobile ? 0 : lerp(a.x, b.x, t) * worldW);
    pivot.position.y = lerp(a.y, b.y, t) + (mobile ? 0.35 : 0) + Math.sin(idle * 0.8) * 0.03;
    pivot.rotation.set(lerp(a.rx, b.rx, t), lerp(a.ry, b.ry, t) + idle * 0.05, lerp(a.rz, b.rz, t));
    pivot.scale.setScalar(lerp(a.s, b.s, t) * (mobile ? 0.8 : 1));
    if (model.wire) model.wire.forEach(m => { m.material.opacity = lerp(a.w, b.w, t) * 0.55; m.material.color.copy(wireColor); });
    alu.opacity = 1;
    const P = BG[theme()], bg = P[i].map((v, k) => Math.round(lerp(v, P[i + 1][k], t)));
    stage.style.setProperty('--story-bg', `rgb(${bg.join(',')})`);
    renderer.render(scene, camera);
  }
  window.addEventListener('resize', () => { resize(); readScroll(); });
  window.addEventListener('scroll', readScroll, { passive: true });
  resize(); readScroll(); setStep(0);
  frame();
}

/* Estribo simplificado: cuerpo torneado con ranuras, bloques de agarre en rejilla, collar y espárrago de montaje. */
function buildPeg(mat, wireMat) {
  const group = new THREE.Group();
  const L = 2.15, R = 0.225;
  // Perfil (radio, altura) a lo largo del eje Y, luego se tumba en X
  const pts = [];
  const add = (r, y) => pts.push(new THREE.Vector2(r, y));
  add(0.0, 0); add(R * 0.78, 0); add(R * 0.98, 0.03);           // punta achaflanada
  const body0 = 0.05, body1 = L * 0.78;
  add(R * 0.98, body0);
  // ranuras circunferenciales
  const n = 9;
  for (let k = 0; k < n; k++) {
    const y0 = body0 + (k + 0.5) * (body1 - body0) / n;
    add(R * 0.98, y0 - 0.035); add(R * 0.84, y0 - 0.02); add(R * 0.84, y0 + 0.02); add(R * 0.98, y0 + 0.035);
  }
  add(R * 0.98, body1); add(R * 1.0, body1 + 0.01);
  add(R * 1.22, body1 + 0.03); add(R * 1.22, body1 + 0.12); add(R * 1.0, body1 + 0.14);   // collar
  add(R * 0.62, body1 + 0.16); add(R * 0.62, L); add(R * 0.5, L + 0.02); add(0.0, L + 0.02); // espárrago
  const lathe = new THREE.LatheGeometry(pts, 96);
  lathe.translate(0, -L / 2, 0);
  const core = new THREE.Mesh(lathe, mat);
  group.add(core);

  // Planos longitudinales: cortan la superficie en bloques (sensación de agarre)
  const flats = 8, segH = (body1 - body0);
  const flatGeo = new THREE.BoxGeometry(0.03, segH, 0.06);
  const inst = new THREE.InstancedMesh(flatGeo, new THREE.MeshPhysicalMaterial({ color: 0x8e9296, metalness: 1, roughness: 0.45 }), flats);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3(1, 1, 1);
  for (let k = 0; k < flats; k++) {
    const a = (k / flats) * Math.PI * 2;
    q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), -a);
    m.compose(new THREE.Vector3(Math.cos(a) * R * 0.97, -L / 2 + body0 + segH / 2, Math.sin(a) * R * 0.97), q, sc);
    inst.setMatrixAt(k, m);
  }
  group.add(inst);

  const wire = new THREE.Mesh(lathe, wireMat.clone());
  wire.scale.setScalar(1.004);
  group.add(wire);

  group.rotation.z = Math.PI / 2;           // eje largo horizontal
  const g = new THREE.Group(); g.add(group);
  return { group: g, wire: [wire] };
}
