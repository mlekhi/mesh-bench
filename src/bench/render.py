import trimesh
from pathlib import Path

_VIEWS = {
    "front": ([0, -3, 0], [0, 0, 0]),
    "side":  ([3, 0, 0],  [0, 0, 0]),
    "top":   ([0, 0, 3],  [0, 0, 0]),
    "iso":   ([2, -2, 2], [0, 0, 0]),
}

def render_views(file_path: str, out_dir: str, resolution: tuple[int, int] = (512, 512)) -> list[str]:
    """Render 4 views of a mesh. Returns list of PNG paths."""
    scene_or_mesh = trimesh.load(file_path)
    if isinstance(scene_or_mesh, trimesh.Trimesh):
        scene = scene_or_mesh.scene()
    else:
        scene = scene_or_mesh

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = []

    for name, (eye, target) in _VIEWS.items():
        scene.set_camera(angles=None, distance=None, center=target, fov=(60, 60))
        try:
            png = scene.save_image(resolution=resolution, visible=True)
            p = out / f"{name}.png"
            p.write_bytes(png)
            paths.append(str(p))
        except Exception:
            pass  # headless env — skip silently

    return paths
