from bench.schema import Prompt, GeometryResult, VisionResult, Result

def test_prompt_fields():
    p = Prompt(
        id="prop-001",
        prompt="a worn wooden barrel with metal bands",
        category="prop",
        difficulty="easy",
        expected={"max_tris": 10000, "watertight": True, "has_uvs": True},
        tags=["organic", "game-ready"],
    )
    assert p.id == "prop-001"
    assert p.expected["max_tris"] == 10000

def test_result_pass_fail():
    geo = GeometryResult(watertight=True, tri_count=8000, has_uvs=True, scale_sane=True, is_manifold=True)
    vis = VisionResult(semantic_score=4, detail_score=3, raw_response="looks like a barrel")
    r = Result(prompt_id="prop-001", model_file="barrel.glb", generator="meshy", geometry=geo, vision=vis)
    assert r.geometry.watertight is True
    assert r.vision.semantic_score == 4
