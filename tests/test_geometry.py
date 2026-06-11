import trimesh
from bench.geometry import check_geometry


def _cube_mesh(tmp_path):
    mesh = trimesh.creation.box()
    path = str(tmp_path / "cube.glb")
    mesh.export(path)
    return path


def test_watertight_cube(tmp_path):
    result = check_geometry(_cube_mesh(tmp_path))
    assert result.watertight is True


def test_tri_count_cube(tmp_path):
    result = check_geometry(_cube_mesh(tmp_path))
    assert result.tri_count == 12  # a box is 12 triangles


def test_scale_sane_cube(tmp_path):
    result = check_geometry(_cube_mesh(tmp_path))
    assert result.scale_sane is True


def test_has_uvs_cube(tmp_path):
    # trimesh box has no UVs by default
    result = check_geometry(_cube_mesh(tmp_path))
    assert result.has_uvs is False
