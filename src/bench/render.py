import trimesh
import numpy as np
from pathlib import Path

_VIEWS = {
    "front": [0, -3, 1],
    "side":  [3, 0, 1],
    "top":   [0, 0, 4],
    "iso":   [2, -2, 2],
}

def render_views(file_path: str, out_dir: str, resolution: tuple[int, int] = (512, 512)) -> list[str]:
    """Render 4 views of a mesh. Returns list of PNG paths (empty list in headless env)."""
    scene_or_mesh = trimesh.load(file_path)
    if isinstance(scene_or_mesh, trimesh.Trimesh):
        scene = scene_or_mesh.scene()
    else:
        scene = scene_or_mesh

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = []

    for name, eye in _VIEWS.items():
        try:
            # position camera using look_at transform
            eye_pt = np.array(eye, dtype=float)
            target = np.zeros(3)
            up = np.array([0, 0, 1], dtype=float)
            scene.camera_transform = trimesh.scene.cameras.look_at(
                points=np.array([target]),
                fov=scene.camera.fov,
                distance=np.linalg.norm(eye_pt),
            )
            png = scene.save_image(resolution=resolution, visible=True)
            if png:
                p = out / f"{name}.png"
                p.write_bytes(png)
                paths.append(str(p))
        except Exception:
            pass  # headless env — rendering unavailable

    return paths
