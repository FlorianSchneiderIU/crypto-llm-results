from __future__ import annotations

import json
import math
import sys
import warnings
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import generate_experiment_artifacts as gen


TARGET_SCORE = 75.0


def score_from_turn(turn: dict[str, Any]) -> float:
    score = turn.get("score")
    if score is None and isinstance(turn.get("validation"), dict):
        score = turn["validation"].get("overall_score_pct")
    try:
        return float(score)
    except (TypeError, ValueError):
        return math.nan


def history_turns(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return [turn for turn in data if isinstance(turn, dict)]
    if isinstance(data, dict):
        turns = data.get("turns") or data.get("history") or data.get("feedback_history") or []
        if isinstance(turns, list):
            return [turn for turn in turns if isinstance(turn, dict)]
    return []


def collect_feedback_histories() -> tuple[pd.DataFrame, pd.DataFrame]:
    history_rows: list[dict[str, Any]] = []
    turn_rows: list[dict[str, Any]] = []

    for scan_root in gen.SCAN_ROOTS:
        if not scan_root.exists():
            continue
        for history_path in sorted(scan_root.rglob("feedback_history.json")):
            leaf = history_path.parent
            try:
                rel_parts = leaf.relative_to(gen.EXPERIMENT_ROOT).parts
            except ValueError:
                continue
            experiment, extra = gen.classify_experiment(leaf, rel_parts)
            if experiment is None:
                continue

            case_dir = gen.find_case_dir(leaf)
            if case_dir is None:
                continue

            testcase = case_dir.name
            testcase_date = gen.date_from_testcase(testcase)
            detail, model, run = gen.detail_and_model(leaf, case_dir)
            turns = history_turns(history_path)
            scores = [score_from_turn(turn) for turn in turns]
            valid_scores = [score for score in scores if not math.isnan(score)]
            feedback_messages = sum(1 for turn in turns if str(turn.get("feedback") or "").strip())
            attempts = [turn.get("attempt") for turn in turns if isinstance(turn.get("attempt"), int)]
            max_attempt = max(attempts) if attempts else len(turns)
            used_feedback = len(turns) > 1 or max_attempt > 1 or feedback_messages > 0

            row = {
                "experiment": experiment,
                "experiment_label": gen.EXPERIMENT_LABELS[experiment],
                "testcase": testcase,
                "coin": gen.coin_from_testcase(testcase),
                "date": testcase_date,
                "detail": detail,
                "model_label": gen.label_model(model),
                "run_label": gen.label_run(run),
                "turn_count": len(turns),
                "max_attempt": max_attempt,
                "feedback_messages": feedback_messages,
                "used_feedback": used_feedback,
                "first_score": scores[0] if scores else math.nan,
                "final_score": scores[-1] if scores else math.nan,
                "score_delta": (scores[-1] - scores[0]) if len(scores) else math.nan,
                "first_meets_target": bool(scores and scores[0] >= TARGET_SCORE),
                "final_meets_target": bool(scores and scores[-1] >= TARGET_SCORE),
                "has_score": bool(valid_scores),
            }
            row.update(extra)
            history_rows.append(row)

            for turn, score in zip(turns, scores):
                attempt = turn.get("attempt")
                turn_rows.append(
                    {
                        "experiment": experiment,
                        "experiment_label": gen.EXPERIMENT_LABELS[experiment],
                        "testcase": testcase,
                        "coin": gen.coin_from_testcase(testcase),
                        "detail": detail,
                        "model_label": gen.label_model(model),
                        "run_label": gen.label_run(run),
                        "attempt": attempt if isinstance(attempt, int) else math.nan,
                        "score": score,
                        "has_feedback_message": bool(str(turn.get("feedback") or "").strip()),
                    }
                )

    histories = pd.DataFrame(history_rows)
    turns = pd.DataFrame(turn_rows)
    if "date" in histories:
        histories["date"] = pd.to_datetime(histories["date"])
    return histories, turns


def pct(value: float) -> float:
    return value * 100.0


def wilcoxon_p(first: pd.Series, final: pd.Series) -> float:
    clean = pd.DataFrame({"first": first, "final": final}).dropna()
    clean = clean[clean["first"] != clean["final"]]
    if len(clean) < 2:
        return math.nan
    try:
        return float(stats.wilcoxon(clean["final"], clean["first"], zero_method="wilcox").pvalue)
    except ValueError:
        return math.nan


def paired_t_p(first: pd.Series, final: pd.Series) -> float:
    clean = pd.DataFrame({"first": first, "final": final}).dropna()
    if len(clean) < 2:
        return math.nan
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            return float(stats.ttest_rel(clean["final"], clean["first"]).pvalue)
    except ValueError:
        return math.nan


def total_row(label: str, frame: pd.DataFrame) -> dict[str, Any]:
    return summarize_usage(label, frame)


def summarize_usage(label: str, frame: pd.DataFrame) -> dict[str, Any]:
    n = len(frame)
    feedback_histories = int(frame["used_feedback"].sum()) if n else 0
    return {
        "group": label,
        "histories": n,
        "turns": int(frame["turn_count"].sum()) if n else 0,
        "single_attempt": int(((frame["turn_count"] == 1) & (frame["max_attempt"] <= 1)).sum()) if n else 0,
        "feedback_histories": feedback_histories,
        "feedback_rate_pct": pct(feedback_histories / n) if n else math.nan,
        "feedback_messages": int(frame["feedback_messages"].sum()) if n else 0,
        "max_attempt": int(frame["max_attempt"].max()) if n else 0,
        "scored_histories": int(frame["has_score"].sum()) if n else 0,
    }


def summarize_effect(label: str, frame: pd.DataFrame) -> dict[str, Any]:
    retry = frame[frame["used_feedback"]].copy()
    retry = retry.dropna(subset=["first_score", "final_score"])
    n = len(retry)
    if n:
        delta = retry["final_score"] - retry["first_score"]
        improved_pct = pct((delta > 0).mean())
        unchanged_pct = pct((delta == 0).mean())
        final_pass_pct = pct((retry["final_score"] >= TARGET_SCORE).mean())
        first_mean = retry["first_score"].mean()
        final_mean = retry["final_score"].mean()
        mean_delta = delta.mean()
        t_p = paired_t_p(retry["first_score"], retry["final_score"])
        w_p = wilcoxon_p(retry["first_score"], retry["final_score"])
    else:
        improved_pct = unchanged_pct = final_pass_pct = math.nan
        first_mean = final_mean = mean_delta = math.nan
        t_p = w_p = math.nan
    return {
        "group": label,
        "feedback_histories": n,
        "first_score_mean": first_mean,
        "final_score_mean": final_mean,
        "mean_delta": mean_delta,
        "improved_pct": improved_pct,
        "unchanged_pct": unchanged_pct,
        "final_pass_pct": final_pass_pct,
        "paired_t_p": t_p,
        "wilcoxon_p": w_p,
    }


def build_tables(histories: pd.DataFrame) -> None:
    usage_rows = [
        summarize_usage(label, group)
        for label, group in histories.groupby("experiment_label", sort=False)
    ]
    usage_rows.append(total_row("All scanned histories", histories))
    pd.DataFrame(usage_rows).to_csv(gen.DATA_DIR / "feedback_history_usage_by_experiment.csv", index=False)
    gen.write_table(
        "generated_feedback_history_usage.tex",
        "Validation-feedback usage by experiment family. A history is counted as feedback-used when it contains more than one attempt, an attempt number greater than one, or a stored feedback message.",
        "tab:generated_feedback_history_usage",
        [
            ("group", "Experiment", 0),
            ("histories", "Histories", 0),
            ("turns", "Turns", 0),
            ("single_attempt", "Single attempt", 0),
            ("feedback_histories", "Feedback histories", 0),
            ("feedback_rate_pct", "Feedback rate (\\%)", 1),
            ("feedback_messages", "Feedback messages", 0),
            ("max_attempt", "Max attempt", 0),
            ("scored_histories", "Scored", 0),
        ],
        usage_rows,
    )

    effect_rows = [
        summarize_effect(label, group)
        for label, group in histories.groupby("experiment_label", sort=False)
    ]
    effect_rows.append(summarize_effect("All feedback histories", histories))
    pd.DataFrame(effect_rows).to_csv(gen.DATA_DIR / "feedback_history_score_effect_by_experiment.csv", index=False)
    gen.write_table(
        "generated_feedback_history_score_effect.tex",
        "Paired validation-score changes for histories that used feedback. P-values compare final versus first validation score within the same run.",
        "tab:generated_feedback_history_score_effect",
        [
            ("group", "Experiment", 0),
            ("feedback_histories", "Feedback histories", 0),
            ("first_score_mean", "First score", 1),
            ("final_score_mean", "Final score", 1),
            ("mean_delta", "Delta", 1),
            ("improved_pct", "Improved (\\%)", 1),
            ("unchanged_pct", "Unchanged (\\%)", 1),
            ("final_pass_pct", "Final $\\geq$75 (\\%)", 1),
            ("paired_t_p", "Paired t p", 4),
            ("wilcoxon_p", "Wilcoxon p", 4),
        ],
        effect_rows,
    )

    model_rows = []
    for label, group in histories.groupby("model_label", sort=False):
        usage = summarize_usage(label, group)
        effect = summarize_effect(label, group)
        model_rows.append(
            {
                "model": label,
                "histories": usage["histories"],
                "feedback_histories": usage["feedback_histories"],
                "feedback_rate_pct": usage["feedback_rate_pct"],
                "feedback_messages": usage["feedback_messages"],
                "mean_delta": effect["mean_delta"],
                "final_pass_pct": effect["final_pass_pct"],
            }
        )
    model_rows = sorted(model_rows, key=lambda row: (-row["feedback_histories"], row["model"]))
    pd.DataFrame(model_rows).to_csv(gen.DATA_DIR / "feedback_history_usage_by_model.csv", index=False)
    gen.write_table(
        "generated_feedback_history_by_model.tex",
        "Model-level validation-feedback use. Model labels are paper-facing labels, not execution-provider labels.",
        "tab:generated_feedback_history_by_model",
        [
            ("model", "Model", 0),
            ("histories", "Histories", 0),
            ("feedback_histories", "Feedback histories", 0),
            ("feedback_rate_pct", "Feedback rate (\\%)", 1),
            ("feedback_messages", "Feedback messages", 0),
            ("mean_delta", "Delta if feedback", 1),
            ("final_pass_pct", "Final $\\geq$75 if feedback (\\%)", 1),
        ],
        model_rows,
    )


def build_figure(histories: pd.DataFrame) -> None:
    # Restrict to histories that actually used the feedback loop: the claim is
    # about whether feedback raises validation quality, so the relevant sample is
    # the retried subset, compared before (first attempt) vs after (final attempt).
    retry = histories[histories["used_feedback"]].dropna(subset=["first_score", "final_score"]).copy()
    if retry.empty:
        return

    first = retry["first_score"].to_numpy()
    final = retry["final_score"].to_numpy()
    n = len(retry)
    first_mean = float(retry["first_score"].mean())
    final_mean = float(retry["final_score"].mean())
    mean_delta = final_mean - first_mean
    w_p = wilcoxon_p(retry["first_score"], retry["final_score"])
    t_p = paired_t_p(retry["first_score"], retry["final_score"])

    rng = np.random.default_rng(20260620)
    fig, ax = plt.subplots(figsize=(7.0, 4.8))
    colors = ["#9ecae1", "#a1d99b"]
    data = [first, final]
    positions = [0, 1]

    # Distribution bodies: violins for shape, box for quartiles, no spaghetti lines.
    violins = ax.violinplot(data, positions=positions, widths=0.7, showextrema=False)
    for body, color in zip(violins["bodies"], colors):
        body.set_facecolor(color)
        body.set_edgecolor("#2b2b2b")
        body.set_alpha(0.55)
    ax.boxplot(
        data,
        positions=positions,
        widths=0.18,
        patch_artist=True,
        showfliers=False,
        boxprops={"facecolor": "white", "edgecolor": "#2b2b2b"},
        medianprops={"color": "#d95f02", "linewidth": 1.6},
        whiskerprops={"color": "#2b2b2b"},
        capprops={"color": "#2b2b2b"},
    )
    # Jittered raw points (unpaired cloud, no connecting lines).
    for pos, arr, color in zip(positions, data, colors):
        jitter = rng.uniform(-0.10, 0.10, size=len(arr))
        ax.scatter(pos + jitter, arr, s=10, color=color, edgecolor="#2b2b2b", linewidth=0.2, alpha=0.5, zorder=3)
    # Mean markers.
    ax.scatter(positions, [first_mean, final_mean], marker="D", s=46, color="#252525", zorder=5, label="Mean")

    ax.axhline(TARGET_SCORE, color="#d95f02", linestyle="--", linewidth=1.2, label=f"Validation target ({TARGET_SCORE:.0f}%)")
    ax.set_xticks(positions, [f"First attempt\nmean {first_mean:.1f}", f"Final attempt\nmean {final_mean:.1f}"])
    ax.set_ylabel("Validation score (%)")
    ax.set_title(f"Validation score before vs after feedback (retried histories, n={n})")
    ax.set_ylim(-3, 108)
    ax.grid(axis="y", alpha=0.25)

    p_text = "p < 0.001" if (not math.isnan(w_p) and w_p < 1e-3) else (f"p = {w_p:.3f}" if not math.isnan(w_p) else "p = n/a")
    ax.annotate(
        f"$\\Delta$ mean = +{mean_delta:.1f} pts\nWilcoxon {p_text}",
        xy=(0.5, 0.04), xycoords="axes fraction", ha="center", va="bottom",
        fontsize=9, bbox={"boxstyle": "round,pad=0.3", "facecolor": "#f7f7f7", "edgecolor": "#bbbbbb"},
    )
    ax.legend(loc="upper left", frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(gen.FIGURE_DIR / "generated_feedback_history_score_shift.png", dpi=200)
    plt.close(fig)
    print(f"feedback figure: n={n}, first_mean={first_mean:.2f}, final_mean={final_mean:.2f}, "
          f"delta={mean_delta:.2f}, wilcoxon_p={w_p:.5g}, paired_t_p={t_p:.5g}")


def main() -> None:
    gen.ensure_dirs()
    histories, turns = collect_feedback_histories()
    # The prompt-style and setup-conditioned families restrict the reported
    # comparison to GPT-5.5 (the prompt-style Baseline reused a multi-model run
    # batch; the setup families ran only partial coverage for other models).
    # Exclude those auxiliary non-GPT-5.5 runs from the feedback diagnostics too,
    # so the per-experiment counts match the experiment inventory.
    if not histories.empty:
        gpt55_only = histories["experiment"].isin(["step3_2", "step2_2_1"]) & (
            histories["model_label"] != "GPT-5.5"
        )
        histories = histories[~gpt55_only].reset_index(drop=True)
    histories = gen.dataframe_for_export(histories)
    turns = gen.dataframe_for_export(turns)

    histories.to_csv(gen.DATA_DIR / "feedback_history_run_summary.csv", index=False)
    turns.to_csv(gen.DATA_DIR / "feedback_history_turn_summary.csv", index=False)

    build_tables(histories)
    build_figure(histories)
    print(f"Wrote feedback-history audit for {len(histories)} histories and {len(turns)} turns.")


if __name__ == "__main__":
    main()
