import csv
import yaml
from pathlib import Path
from bench.schema import Prompt, Result
from bench.geometry import check_geometry
from bench.render import render_views
from bench.vision import score_renders
import tempfile


def load_prompts(yaml_path: str) -> list[Prompt]:
    with open(yaml_path) as f:
        data = yaml.safe_load(f)

    root_category = data.get("category", "")
    prompts = []
    for p in data["prompts"]:
        # inherit category from root if not specified in prompt
        if "category" not in p:
            p["category"] = root_category
        prompts.append(Prompt(**p))
    return prompts


def score_file(
    file_path: str,
    prompt: Prompt,
    generator: str,
    skip_vision: bool = False,
) -> Result:
    geo = check_geometry(file_path)

    vision = None
    if not skip_vision:
        with tempfile.TemporaryDirectory() as tmp:
            image_paths = render_views(file_path, tmp)
            if image_paths:
                vision = score_renders(prompt.prompt, image_paths)

    return Result(
        prompt_id=prompt.id,
        model_file=file_path,
        generator=generator,
        geometry=geo,
        vision=vision,
    )


def results_to_csv(results: list[Result], out_path: str) -> None:
    rows = []
    for r in results:
        row = {
            "prompt_id": r.prompt_id,
            "model_file": r.model_file,
            "generator": r.generator,
            "watertight": r.geometry.watertight,
            "is_manifold": r.geometry.is_manifold,
            "tri_count": r.geometry.tri_count,
            "has_uvs": r.geometry.has_uvs,
            "scale_sane": r.geometry.scale_sane,
            "geo_pass": r.geometry.passes({}),
            "semantic_score": r.vision.semantic_score if r.vision else "",
            "detail_score": r.vision.detail_score if r.vision else "",
            "vision_reasoning": r.vision.raw_response if r.vision else "",
        }
        rows.append(row)

    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
