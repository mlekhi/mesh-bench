import trimesh
from bench.schema import GeometryResult

_MIN_SIZE = 0.001
_MAX_SIZE = 1000.0


def check_geometry(file_path: str) -> GeometryResult:
    scene_or_mesh = trimesh.load(file_path, force="mesh")

    if isinstance(scene_or_mesh, trimesh.Scene):
        meshes = list(scene_or_mesh.geometry.values())
        mesh = trimesh.util.concatenate(meshes) if meshes else trimesh.Trimesh()
    else:
        mesh = scene_or_mesh

    tri_count = len(mesh.faces)
    watertight = mesh.is_watertight
    is_manifold = mesh.is_volume
    has_uvs = mesh.visual is not None and hasattr(mesh.visual, "uv") and mesh.visual.uv is not None

    extents = mesh.bounding_box.extents
    max_dim = float(extents.max())
    scale_sane = _MIN_SIZE <= max_dim <= _MAX_SIZE

    return GeometryResult(
        watertight=watertight,
        tri_count=tri_count,
        has_uvs=has_uvs,
        scale_sane=scale_sane,
        is_manifold=is_manifold,
    )
