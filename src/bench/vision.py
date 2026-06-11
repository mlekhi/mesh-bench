import base64
import json
import anthropic
from pathlib import Path
from bench.schema import VisionResult

_SYSTEM = "you are a 3d asset reviewer. respond only with valid json."

_USER_TMPL = """original prompt: "{prompt}"

score this 3d asset on two dimensions (1=poor, 5=excellent):
- semantic_score: does the mesh visually match the prompt?
- detail_score: how good is the surface detail and texture quality?

respond with only this json:
{{"semantic_score": <int>, "detail_score": <int>, "reasoning": "<one sentence>"}}"""


def score_renders(
    prompt: str,
    image_paths: list[str],
    client: anthropic.Anthropic | None = None,
    model: str = "claude-sonnet-4-6",
) -> VisionResult:
    if client is None:
        client = anthropic.Anthropic()

    content: list[dict] = []
    for p in image_paths:
        data = base64.standard_b64encode(Path(p).read_bytes()).decode()
        content.append({"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": data}})
    content.append({"type": "text", "text": _USER_TMPL.format(prompt=prompt)})

    response = client.messages.create(
        model=model,
        max_tokens=256,
        system=_SYSTEM,
        messages=[{"role": "user", "content": content}],
    )

    raw = response.content[0].text
    parsed = json.loads(raw)
    return VisionResult(
        semantic_score=int(parsed["semantic_score"]),
        detail_score=int(parsed["detail_score"]),
        raw_response=parsed.get("reasoning", raw),
    )
