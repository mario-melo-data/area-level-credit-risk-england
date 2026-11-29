"""Builds the own-code appendix and the submission manifest."""

import json
from pathlib import Path

import pandas as pd

# The repository root is one level above this module.
ROOT = Path(__file__).resolve().parents[1]


def notebook_fragments(path):
    """Yield (kind, text) for every markdown and code cell of a notebook.

    Reads the notebook's JSON directly, keeps cell sources only, and drops
    all outputs and display data so the appendix carries authored text.
    """
    nb = json.loads(path.read_text(encoding="utf-8"))
    for cell in nb.get("cells", []):
        kind = cell.get("cell_type", "")
        if kind not in ("markdown", "code"):
            continue
        # Sources arrive as a list of lines; join to one block.
        yield kind, "".join(cell.get("source", []))


def build():
    """Write the own-code appendix and the submission manifest."""
    appendix_dir = ROOT / "outputs" / "appendix"
    appendix_dir.mkdir(parents=True, exist_ok=True)

    lines = ["OWN-CODE APPENDIX", "",
             "Every notebook cell and source module of the project, in run order, "
             "with outputs stripped. Each fragment is headed by its file and "
             "position.", ""]
    notebooks = sorted((ROOT / "notebooks").glob("*.ipynb"))
    for nb_path in notebooks:
        # One block per cell, headed by notebook name, index and kind.
        for i, (kind, text) in enumerate(notebook_fragments(nb_path), 1):
            lines.append(f"===== {nb_path.name} | cell {i} | {kind} =====")
            lines.append(text.rstrip("\n"))
            lines.append("")
    modules = sorted((ROOT / "src").glob("*.py"))
    for mod in modules:
        # One block per source module, headed by its path.
        lines.append(f"===== src/{mod.name} =====")
        lines.append(mod.read_text(encoding="utf-8").rstrip("\n"))
        lines.append("")
    out = appendix_dir / "own_code_appendix.txt"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # The submission manifest: every derived file shipped with the pack,
    # with its size and, where tabular, its shape.
    man = ["# Submission manifest", "",
           "Every derived data file included in the assessment submission "
           "package, with sizes and shapes. Raw inputs sit in data/raw inside "
           "the repository; derived files below are excluded from version "
           "control and ship through this package.", "",
           "| File | Size (bytes) | Rows | Columns |", "|---|---|---|---|"]
    # Shapes recorded for the sentinel checks below.
    shapes = {}
    for folder in ("interim", "processed"):
        for f in sorted((ROOT / "data" / folder).glob("*")):
            if f.is_dir():
                continue
            rows = cols = ""
            if f.suffix == ".parquet":
                shape = pd.read_parquet(f).shape
                rows, cols = f"{shape[0]:,}", str(shape[1])
            elif f.suffix == ".csv":
                shape = pd.read_csv(f).shape
                rows, cols = f"{shape[0]:,}", str(shape[1])
            if rows:
                shapes[(folder, f.name)] = shape
            man.append(f"| data/{folder}/{f.name} | {f.stat().st_size:,} | {rows} | {cols} |")
    man.append("")
    (appendix_dir / "submission_manifest.md").write_text("\n".join(man) + "\n", encoding="utf-8")
    # Two known derived files must appear with their expected shapes; the
    # asserts fail the build on any mismatch.
    assert shapes.get(("interim", "nb02_absent_areas.csv")) == (121, 1)
    assert shapes.get(("processed", "nb11_forecast.parquet")) == (33_755, 3)

    n_cells = sum(1 for p in notebooks for _ in notebook_fragments(p))
    print(f"Appendix written: {len(notebooks)} notebooks, {n_cells} cells, {len(modules)} modules")
    print(f"Manifest written: {sum(1 for _ in (appendix_dir / 'submission_manifest.md').open())} lines")
    print("Packaging checks passed")


if __name__ == "__main__":
    build()