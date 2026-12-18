"""STEP / STL / OBJ -> GLB para la web (modelo del estribo).
Uso: python3 tools/step_to_glb.py estribo.step portfolio/model/estribo.glb
Necesita: pip install trimesh cascadio  (cascadio lee STEP con OpenCascade)
- Pasa de mm a m, centra en el origen y pone el eje más largo en X.
"""
import sys, os, numpy as np, trimesh, tempfile
src, dst = sys.argv[1], sys.argv[2]
if src.lower().endswith(('.step', '.stp')):
    import cascadio
    tmp = tempfile.mktemp(suffix='.glb')
    tol_l = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
    tol_a = float(sys.argv[4]) if len(sys.argv) > 4 else 0.12
    cascadio.step_to_glb(src, tmp, tol_l, tol_a)   # tolerancias lineal (mm) y angular (rad)
    scene = trimesh.load(tmp)
else:
    scene = trimesh.load(src)
mesh = scene.to_geometry() if isinstance(scene, trimesh.Scene) else scene
ext = mesh.extents
if ext.max() > 20: mesh.apply_scale(0.001)        # mm -> m
mesh.apply_translation(-mesh.bounds.mean(axis=0))
ax = int(np.argmax(mesh.extents))
if ax != 0:
    R = np.eye(4); R[[0, ax]] = R[[ax, 0]]
    if np.linalg.det(R[:3, :3]) < 0: R[2] *= -1
    mesh.apply_transform(R)
os.makedirs(os.path.dirname(dst), exist_ok=True)
mesh.export(dst)
print(dst, os.path.getsize(dst) // 1024, 'KB', 'caras:', len(mesh.faces), 'medidas (m):', mesh.extents.round(4))
