import typer
from pathlib import Path
from bench.runner import load_prompts, score_file, results_to_csv

app = typer.Typer()

@app.command()
def check(
    file: str = typer.Argument(..., help="path to .glb or .obj file"),
    prompt_id: str = typer.Option(..., help="prompt id from prompts yaml"),
    prompts_file: str = typer.Option("prompts/v1/props.yaml"),
    generator: str = typer.Option("unknown"),
    skip_vision: bool = typer.Option(False),
    out: str = typer.Option("results/out.csv"),
):
    """score a single 3d model file."""
    prompts = {p.id: p for p in load_prompts(prompts_file)}
    if prompt_id not in prompts:
        typer.echo(f"prompt id '{prompt_id}' not found", err=True)
        raise typer.Exit(1)

    prompt = prompts[prompt_id]
    result = score_file(file, prompt, generator=generator, skip_vision=skip_vision)

    Path(out).parent.mkdir(parents=True, exist_ok=True)
    results_to_csv([result], out)

    typer.echo(f"watertight:    {result.geometry.watertight}")
    typer.echo(f"tri count:     {result.geometry.tri_count}")
    typer.echo(f"has uvs:       {result.geometry.has_uvs}")
    typer.echo(f"scale sane:    {result.geometry.scale_sane}")
    typer.echo(f"is manifold:   {result.geometry.is_manifold}")
    if result.vision:
        typer.echo(f"semantic:      {result.vision.semantic_score}/5")
        typer.echo(f"detail:        {result.vision.detail_score}/5")
    typer.echo(f"\nresults saved to {out}")

@app.command()
def batch(
    folder: str = typer.Argument(..., help="folder of .glb/.obj files named <prompt_id>.<ext>"),
    prompts_file: str = typer.Option("prompts/v1/props.yaml"),
    generator: str = typer.Option("unknown"),
    skip_vision: bool = typer.Option(False),
    out: str = typer.Option("results/out.csv"),
):
    """score all model files in a folder. filenames must match prompt ids."""
    prompts = {p.id: p for p in load_prompts(prompts_file)}
    files = list(Path(folder).glob("*.glb")) + list(Path(folder).glob("*.obj"))

    results = []
    for f in files:
        pid = f.stem
        if pid not in prompts:
            typer.echo(f"skipping {f.name} — no matching prompt id")
            continue
        typer.echo(f"scoring {f.name}...")
        results.append(score_file(str(f), prompts[pid], generator=generator, skip_vision=skip_vision))

    if not results:
        typer.echo("no matching files found")
        raise typer.Exit(1)

    Path(out).parent.mkdir(parents=True, exist_ok=True)
    results_to_csv(results, out)
    typer.echo(f"\n{len(results)} files scored. results saved to {out}")
