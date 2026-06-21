from __future__ import annotations

import json
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data" / "derived"
FIGURE_DIR = REPO_ROOT / "figures"


def wrap(text: str, width: int = 28) -> str:
    parts = []
    for part in text.splitlines():
        if part.strip():
            parts.append("\n".join(textwrap.wrap(part, width=width, break_long_words=False)))
        else:
            parts.append("")
    return "\n".join(parts)


def require_file(path: Path) -> Path:
    if not path.exists():
        raise FileNotFoundError(f"Required generated data file not found: {path}")
    return path


def load_sources() -> dict[str, object]:
    inventory = pd.read_csv(require_file(DATA_DIR / "experiment_inventory.csv"))
    runs = pd.read_csv(require_file(DATA_DIR / "all_generated_runs.csv"))
    feedback = pd.read_csv(require_file(DATA_DIR / "feedback_history_usage_by_experiment.csv"))
    with require_file(DATA_DIR / "reproducibility_snapshot.json").open(encoding="utf-8") as fh:
        snapshot = json.load(fh)

    baseline_path = DATA_DIR / "baseline_step21_first_open_bracket.csv"
    baselines = pd.read_csv(baseline_path) if baseline_path.exists() else pd.DataFrame()

    return {
        "inventory": inventory,
        "runs": runs,
        "feedback": feedback,
        "snapshot": snapshot,
        "baselines": baselines,
    }


def draw_box(ax, xy, text, face="#f7f7f7", edge="#2f3a4a", width=0.19, height=0.15, fontsize=8.8):
    x, y = xy
    patch = FancyBboxPatch(
        (x - width / 2, y - height / 2),
        width,
        height,
        boxstyle="round,pad=0.012,rounding_size=0.018",
        linewidth=1.15,
        edgecolor=edge,
        facecolor=face,
    )
    ax.add_patch(patch)
    ax.text(x, y, text, ha="center", va="center", fontsize=fontsize, color="#162033")
    return patch


def draw_arrow(ax, start, end):
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=13,
            linewidth=1.1,
            color="#435164",
            shrinkA=10,
            shrinkB=10,
            connectionstyle="arc3,rad=0.0",
        )
    )


def make_pipeline_flow(data: dict[str, object]) -> None:
    inventory: pd.DataFrame = data["inventory"]  # type: ignore[assignment]
    runs: pd.DataFrame = data["runs"]  # type: ignore[assignment]
    feedback: pd.DataFrame = data["feedback"]  # type: ignore[assignment]
    snapshot: dict[str, object] = data["snapshot"]  # type: ignore[assignment]
    baselines: pd.DataFrame = data["baselines"]  # type: ignore[assignment]

    attempts = int(inventory["attempts"].sum())
    metric_rows = int(inventory["metrics"].sum())
    unique_cases = int(runs["testcase"].nunique())
    manifest_files = int(snapshot.get("manifest_existing_files", 0))
    manifest_mb = float(snapshot.get("manifest_total_size_bytes", 0)) / 1_000_000
    if "feedback_histories" in feedback.columns:
        all_rows = feedback[feedback["group"].astype(str).str.lower() == "all scanned histories"]
        feedback_source = all_rows if not all_rows.empty else feedback
        feedback_retried = int(feedback_source["feedback_histories"].sum())
        max_attempt = int(feedback_source["max_attempt"].max())
    else:
        feedback_retried = 0
        max_attempt = 0
    baseline_rows = int(len(baselines)) if not baselines.empty else 0

    boxes = [
        ((0.12, 0.74), wrap(f"Raw experiment roots\n{manifest_files:,} files\n{manifest_mb:.1f} MB hashed"), "#eef5ff"),
        ((0.34, 0.74), wrap(f"Paper scan and inventory\n{attempts:,} attempted runs\n{unique_cases:,} unique cases"), "#eef5ff"),
        ((0.56, 0.74), wrap("Market-state inputs\nOHLCV, indicators,\nstructure summaries,\ncharts"), "#f2f8ed"),
        ((0.78, 0.74), wrap("Model execution\nAPI or browser path\nsame validator loop"), "#f2f8ed"),
        ((0.78, 0.43), wrap(f"Validation feedback\n{feedback_retried:,} retried histories\nmax {max_attempt} attempts"), "#fff5e8"),
        ((0.56, 0.43), wrap(f"Parser and backtester\n{metric_rows:,} metric rows\nexecution-cost replay"), "#fff5e8"),
        ((0.34, 0.43), wrap("Paper-side diagnostics\nstatistics, setup audit,\nfeedback, cost audit"), "#f5efff"),
        ((0.12, 0.43), wrap(f"Baselines and artifacts\n{baseline_rows:,} baseline rows\ntables and figures"), "#f5efff"),
    ]

    fig, ax = plt.subplots(figsize=(11.4, 5.0))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.text(
        0.5,
        0.94,
        "Generated methodology pipeline",
        ha="center",
        va="center",
        fontsize=14,
        fontweight="bold",
        color="#162033",
    )

    for xy, label, color in boxes:
        draw_box(ax, xy, label, face=color)

    arrows = [
        ((0.215, 0.74), (0.245, 0.74)),
        ((0.435, 0.74), (0.465, 0.74)),
        ((0.655, 0.74), (0.685, 0.74)),
        ((0.78, 0.66), (0.78, 0.51)),
        ((0.685, 0.43), (0.655, 0.43)),
        ((0.465, 0.43), (0.435, 0.43)),
        ((0.245, 0.43), (0.215, 0.43)),
    ]
    for start, end in arrows:
        draw_arrow(ax, start, end)

    ax.text(
        0.5,
        0.14,
        wrap(
            "All counts are read from Data/generated inventory, feedback, baseline, and reproducibility files. "
            "The diagram summarizes the implemented audit path rather than adding new experimental treatments.",
            116,
        ),
        ha="center",
        va="center",
        fontsize=8.6,
        color="#4c5868",
    )

    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURE_DIR / "generated_methodology_pipeline.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def make_experiment_design_map(data: dict[str, object]) -> None:
    inventory: pd.DataFrame = data["inventory"]  # type: ignore[assignment]
    runs: pd.DataFrame = data["runs"]  # type: ignore[assignment]

    rows: list[list[str]] = []
    factor_columns = [
        ("Models", "model"),
        ("Details", "detail"),
        ("Modality", "modality"),
        ("Prompt", "prompt_variant"),
        ("Setup", "setup"),
        ("Cutoff", "cutoff_group"),
    ]

    for _, inv in inventory.iterrows():
        exp = inv["experiment"]
        subset = runs[runs["experiment"] == exp]
        factors = []
        for _, col in factor_columns:
            if col in subset.columns:
                values = sorted(str(v) for v in subset[col].dropna().unique() if str(v).strip())
                factors.append(str(len(values)) if values else "-")
            else:
                factors.append("-")
        metric_rate = (float(inv["metrics"]) / float(inv["attempts"]) * 100.0) if float(inv["attempts"]) else 0.0
        rows.append(
            [
                str(inv["label"]),
                f"{int(inv['attempts']):,}",
                f"{int(inv['unique_cases']):,}",
                f"{metric_rate:.1f}%",
                *factors,
            ]
        )

    columns = ["Experiment", "Runs", "Cases", "Metrics", "Models", "Details", "Modality", "Prompt", "Setup", "Cutoff"]

    fig, ax = plt.subplots(figsize=(11.4, 4.2))
    ax.axis("off")
    ax.text(
        0.5,
        1.04,
        "Generated experiment-design map",
        ha="center",
        va="bottom",
        transform=ax.transAxes,
        fontsize=14,
        fontweight="bold",
        color="#162033",
    )

    table = ax.table(
        cellText=rows,
        colLabels=columns,
        cellLoc="center",
        colLoc="center",
        loc="center",
        colWidths=[0.25, 0.085, 0.075, 0.085, 0.075, 0.075, 0.08, 0.075, 0.07, 0.075],
    )
    table.auto_set_font_size(False)
    table.set_fontsize(8.6)
    table.scale(1.0, 1.45)

    for (row, col), cell in table.get_celld().items():
        cell.set_edgecolor("#6e7784")
        cell.set_linewidth(0.6)
        if row == 0:
            cell.set_facecolor("#dfeaf7")
            cell.set_text_props(weight="bold", color="#162033")
        elif col == 0:
            cell.set_facecolor("#f7f9fc")
            cell.set_text_props(ha="left")
        else:
            cell.set_facecolor("#ffffff")

    ax.text(
        0.5,
        -0.08,
        wrap(
            "Factor columns report the number of distinct non-empty observed values in the generated run inventory. "
            "A dash means that the factor is not used by that experiment.",
            118,
        ),
        ha="center",
        va="top",
        transform=ax.transAxes,
        fontsize=8.4,
        color="#4c5868",
    )

    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURE_DIR / "generated_experiment_design_map.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    data = load_sources()
    make_pipeline_flow(data)
    make_experiment_design_map(data)
    print("Wrote methodology diagrams to Figures/")


if __name__ == "__main__":
    main()
