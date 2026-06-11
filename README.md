# 3d-benchmark

an eval tool for ai-generated 3d models. score meshes on geometry and semantic quality against a versioned prompt dataset.

## install

```bash
pip install -e ".[dev]"
```

## usage

**score one file:**
```bash
bench check model.glb --prompt-id prop-011 --generator meshy
```

**score a folder (filenames must match prompt ids, e.g. `prop-011.glb`):**
```bash
bench batch ./outputs/ --generator tripo --out results/tripo-run1.csv
```

**skip vision scoring (no api key needed):**
```bash
bench check model.glb --prompt-id prop-001 --skip-vision
```

**with vision scoring (requires `ANTHROPIC_API_KEY`):**
```bash
export ANTHROPIC_API_KEY=sk-ant-...
bench check model.glb --prompt-id prop-011 --generator meshy
```

## metrics

| metric | description |
|---|---|
| watertight | no holes in the mesh |
| is_manifold | every edge shared by exactly 2 faces |
| tri_count | total triangle count |
| has_uvs | uv coordinates present |
| scale_sane | bounding box between 0.001m and 1000m |
| semantic_score | 1-5: does it match the prompt (claude vision) |
| detail_score | 1-5: surface/texture quality (claude vision) |

## prompt dataset

`prompts/v1/props.yaml` — 30 prompts across easy/medium/hard difficulty.

to add prompts: follow the schema in the yaml and open a pr. don't modify existing prompt ids — add a v2 instead.

## adding a generator adapter

drop a script in `adapters/` that:
1. takes a prompt string
2. outputs a `.glb` named `<prompt_id>.glb`
3. accepts `--out-dir` and `--prompts-file` flags

then run `bench batch` on the output folder.

## running tests

```bash
pytest
```
