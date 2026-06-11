from dataclasses import dataclass, field
from typing import Any


@dataclass
class Prompt:
    id: str
    prompt: str
    category: str
    difficulty: str  # easy | medium | hard
    expected: dict[str, Any]
    tags: list[str] = field(default_factory=list)


@dataclass
class GeometryResult:
    watertight: bool
    tri_count: int
    has_uvs: bool
    scale_sane: bool
    is_manifold: bool

    def passes(self, expected: dict[str, Any]) -> bool:
        if "watertight" in expected and self.watertight != expected["watertight"]:
            return False
        if "max_tris" in expected and self.tri_count > expected["max_tris"]:
            return False
        if "has_uvs" in expected and self.has_uvs != expected["has_uvs"]:
            return False
        return True


@dataclass
class VisionResult:
    semantic_score: int   # 1-5: does it match the prompt
    detail_score: int     # 1-5: texture/surface quality
    raw_response: str


@dataclass
class Result:
    prompt_id: str
    model_file: str
    generator: str
    geometry: GeometryResult
    vision: VisionResult | None = None
