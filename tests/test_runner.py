import yaml
from pathlib import Path
from unittest.mock import patch, MagicMock
import trimesh
from bench.runner import load_prompts, score_file, results_to_csv


def _write_prompt_file(tmp_path):
    data = {
        "version": "1",
        "category": "prop",
        "prompts": [{
            "id": "prop-001",
            "prompt": "a smooth wooden cube",
            "difficulty": "easy",
            "expected": {"watertight": True, "max_tris": 5000, "has_uvs": False},
            "tags": ["geometric"],
        }]
    }
    p = tmp_path / "props.yaml"
    p.write_text(yaml.dump(data))
    return str(p)


def _write_cube_glb(tmp_path):
    mesh = trimesh.creation.box()
    p = tmp_path / "cube.glb"
    mesh.export(str(p))
    return str(p)


def test_load_prompts(tmp_path):
    prompts = load_prompts(_write_prompt_file(tmp_path))
    assert len(prompts) == 1
    assert prompts[0].id == "prop-001"


def test_score_file_geometry_only(tmp_path):
    prompts = load_prompts(_write_prompt_file(tmp_path))
    result = score_file(
        file_path=_write_cube_glb(tmp_path),
        prompt=prompts[0],
        generator="test",
        skip_vision=True,
    )
    assert result.geometry.watertight is True
    assert result.vision is None


def test_results_to_csv(tmp_path):
    from bench.schema import GeometryResult, Result
    geo = GeometryResult(watertight=True, tri_count=12, has_uvs=False, scale_sane=True, is_manifold=True)
    r = Result(prompt_id="prop-001", model_file="cube.glb", generator="test", geometry=geo)
    csv_path = str(tmp_path / "out.csv")
    results_to_csv([r], csv_path)
    content = Path(csv_path).read_text()
    assert "prop-001" in content
    assert "watertight" in content
