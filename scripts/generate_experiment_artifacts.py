from __future__ import annotations

import json
import math
import os
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


# Paths are resolved relative to this repository so the analysis is self-contained.
REPO_ROOT = Path(__file__).resolve().parents[1]
PAPER_ROOT = REPO_ROOT  # backwards-compatible alias used by sibling scripts
EXPERIMENT_ROOT = REPO_ROOT / "data" / "experiments"

TABLE_DIR = REPO_ROOT / "tables"
FIGURE_DIR = REPO_ROOT / "figures"
DATA_DIR = REPO_ROOT / "data" / "derived"

DETAIL_LEVELS = ("ohlcv", "small", "large")
RAW_PROVIDER_PREFIX = "iu" + "chat-"
FEE_METRICS_FILENAME = "metrics_fee.json"
GROSS_METRICS_FILENAME = "metrics.json"


def raw_chat_model(model_name: str) -> str:
    return f"{RAW_PROVIDER_PREFIX}{model_name}"


GPT54_RAW = raw_chat_model("GPT" + " 5.4")
GPT55_RAW = raw_chat_model("GPT" + " 5.5")
CLAUDE_OPUS_48_RAW = raw_chat_model("Claude Opus 4.8")
QWEN_35_RAW = raw_chat_model("Qwen 3.5")

# Analysis configuration copied from the experiment notebooks.
# None means the notebook treats all runs for that model as post-cutoff.
CUTOFF_BY_MODEL = {
    GPT55_RAW: datetime(2025, 12, 1),
    GPT54_RAW: datetime(2025, 8, 31),
    "openai-gpt-5.4": datetime(2025, 8, 31),
    raw_chat_model("Gemini 3.1 Pro"): datetime(2025, 1, 31),
    CLAUDE_OPUS_48_RAW: datetime(2026, 1, 31),
    raw_chat_model("Claude Opus 4.7"): datetime(2026, 1, 31),
    raw_chat_model("Claude Opus 4.6"): datetime(2025, 8, 31),
    raw_chat_model("Claude Sonnet 4.6"): datetime(2025, 8, 31),
    QWEN_35_RAW: None,
    raw_chat_model("Mistral Medium"): None,
}

EXPERIMENT_LABELS = {
    "step1": "Repeated-decision consistency",
    "step2_1": "Representation/model benchmark",
    "step2_2_1": "Setup-conditioned cases",
    "step3_1": "Modality ablation",
    "step3_2": "Prompt-style comparison",
    "step5": "Temporal robustness",
}


def existing_child(parent: Path, prefix: str) -> Path:
    if parent.exists():
        for child in sorted(parent.iterdir()):
            if child.is_dir() and child.name.startswith(prefix):
                return child
    return parent / prefix


SCAN_ROOTS = [
    EXPERIMENT_ROOT / "1_Schritt_1" / "xErgebnisse_Schritt_1",
    existing_child(EXPERIMENT_ROOT / "2_Schritt_2.1", "1_Durch"),
    existing_child(EXPERIMENT_ROOT / "3.1_Schritt_2.2.1", "2_Durch"),
    EXPERIMENT_ROOT / "4_Schritt_3" / "4_Textual_vs_Visual_vs_Hybrid_random",
    EXPERIMENT_ROOT / "4_Schritt_3" / "3_Enger_Prompt_vs_Weiter_Prompt",
    EXPERIMENT_ROOT / "6_Schritt_5",
]

STATUS_ORDER = ("signal", "no_signal", "error")
MODEL_ORDER = [
    raw_chat_model("Claude Opus 4.7"),
    CLAUDE_OPUS_48_RAW,
    GPT54_RAW,
    "openai-gpt-5.4",
    GPT55_RAW,
    raw_chat_model("Gemini 3.1 Pro"),
    raw_chat_model("Mistral Medium"),
    QWEN_35_RAW,
]

SMC_TERMS = [
    r"\bSMC\b",
    r"smart money",
    r"liquidity",
    r"buy[- ]side",
    r"sell[- ]side",
    r"sweep",
    r"raid",
    r"mitigation",
    r"premium",
    r"discount",
    r"order block",
    r"fair value gap",
    r"\bFVG\b",
    r"imbalance",
    r"displacement",
    r"\bBOS\b",
    r"\bCHoCH\b",
    r"stop hunt",
]

INDICATOR_TERMS = [
    r"\bRSI\b",
    r"\bMACD\b",
    r"\bEMA\b",
    r"\bSMA\b",
    r"moving average",
    r"bollinger",
    r"\bATR\b",
    r"\bOBV\b",
    r"volume",
    r"fibonacci",
    r"\bfib\b",
    r"pivot",
]


def ensure_dirs() -> None:
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def is_testcase_name(name: str) -> bool:
    parts = name.split("_")
    return (
        len(parts) >= 5
        and parts[0].isdigit()
        and re.fullmatch(r"\d{8}", parts[3]) is not None
        and re.fullmatch(r"\d{4}", parts[4]) is not None
    )


def date_from_testcase(testcase: str) -> datetime | None:
    parts = testcase.split("_")
    if len(parts) < 4:
        return None
    try:
        return datetime.strptime(parts[3], "%Y%m%d")
    except ValueError:
        return None


def coin_from_testcase(testcase: str) -> str:
    parts = testcase.split("_")
    return parts[1] if len(parts) > 1 else "unknown"


def testcase_sort_key(testcase: str) -> tuple:
    dt = date_from_testcase(testcase)
    return (dt or datetime.min, testcase)


def label_model(model: str) -> str:
    label = model
    if label.startswith(RAW_PROVIDER_PREFIX):
        label = label[len(RAW_PROVIDER_PREFIX) :]
    if label.startswith("openai-"):
        label = label[len("openai-") :]
    label = re.sub(r"^gpt-(\d+(?:\.\d+)?)$", r"GPT-\1", label, flags=re.IGNORECASE)
    label = re.sub(r"GPT\s+(\d+(?:\.\d+)?)", r"GPT-\1", label)
    return label


def label_run(run: str) -> str:
    label = run.replace(RAW_PROVIDER_PREFIX, "")
    label = label.replace("openai-", "")
    label = re.sub(r"GPT\s+(\d+(?:\.\d+)?)", r"GPT-\1", label)
    return label


def cutoff_group(model: str, testcase_date: datetime | None) -> tuple[str, str]:
    cutoff = CUTOFF_BY_MODEL.get(model)
    if cutoff is None:
        return "Post-cutoff", "unknown"
    if testcase_date is None:
        return "Unknown", cutoff.date().isoformat()
    return ("Post-cutoff" if testcase_date > cutoff else "Pre-cutoff"), cutoff.date().isoformat()


def find_case_dir(path: Path) -> Path | None:
    for parent in [path] + list(path.parents):
        if is_testcase_name(parent.name):
            return parent
    return None


def classify_experiment(path: Path, rel_parts: tuple[str, ...]) -> tuple[str | None, dict]:
    if len(rel_parts) >= 2 and rel_parts[0] == "1_Schritt_1" and rel_parts[1] == "xErgebnisse_Schritt_1":
        return "step1", {}
    if len(rel_parts) >= 2 and rel_parts[0] == "2_Schritt_2.1" and rel_parts[1].startswith("1_Durch"):
        return "step2_1", {}
    if len(rel_parts) >= 2 and rel_parts[0] == "3.1_Schritt_2.2.1" and rel_parts[1].startswith("2_Durch"):
        return "step2_2_1", {"setup": rel_parts[2] if len(rel_parts) > 2 else ""}
    if (
        len(rel_parts) >= 3
        and rel_parts[0] == "4_Schritt_3"
        and rel_parts[1] in {"2_Textual_vs_Visual_vs_Hybrid", "4_Textual_vs_Visual_vs_Hybrid_random"}
    ):
        modality_map = {"2_Textual": "Textual", "3_Visual": "Visual", "4_Hybrid": "Hybrid"}
        modality = modality_map.get(rel_parts[2])
        if modality is None:
            return None, {}
        return "step3_1", {"modality": modality}
    if len(rel_parts) >= 3 and rel_parts[0] == "4_Schritt_3" and rel_parts[1] == "3_Enger_Prompt_vs_Weiter_Prompt":
        prompt_map = {"1_Eng": "SMC-augmented", "2_Weit": "Baseline"}
        prompt_variant = prompt_map.get(rel_parts[2], rel_parts[2])
        return "step3_2", {"prompt_variant": prompt_variant}
    if rel_parts and rel_parts[0] == "6_Schritt_5":
        return "step5", {"year_group": rel_parts[1] if len(rel_parts) > 1 else ""}
    return None, {}


def detail_and_model(leaf: Path, case_dir: Path) -> tuple[str, str, str]:
    parts = leaf.relative_to(case_dir).parts
    detail_idx = next((i for i, part in enumerate(parts) if part in DETAIL_LEVELS), None)
    if detail_idx is None:
        return "unknown", leaf.name, ""
    detail = parts[detail_idx]
    if detail_idx == 0:
        model = parts[1] if len(parts) > 1 else leaf.name
        run = parts[2] if len(parts) > 2 else ""
    else:
        model = parts[0]
        run = parts[-1] if len(parts) > detail_idx + 1 else ""
    return detail, model, run


def parse_signal(path: Path) -> dict:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8", errors="ignore")
    result = {}

    direction = re.search(r"Direction:\s*(LONG|SHORT)", text, re.IGNORECASE)
    if direction:
        result["signal_direction"] = direction.group(1).upper()

    sl = re.search(r"^\s*SL:\s*([0-9]+(?:\.[0-9]+)?)", text, re.IGNORECASE | re.MULTILINE)
    if sl:
        result["signal_stop_loss"] = float(sl.group(1))

    amount = re.search(r"^\s*Amount:\s*([0-9]+(?:\.[0-9]+)?)", text, re.IGNORECASE | re.MULTILINE)
    if amount:
        result["signal_amount_pct"] = float(amount.group(1))

    conviction = re.search(r"^\s*Conviction:\s*([0-9]+(?:\.[0-9]+)?)", text, re.IGNORECASE | re.MULTILINE)
    if conviction:
        result["signal_conviction"] = float(conviction.group(1))

    entry = re.search(r"^\s*Entry:\s*(.+)$", text, re.IGNORECASE | re.MULTILINE)
    if entry:
        entry_text = entry.group(1)
        entry_numbers = [float(x) for x in re.findall(r"\d+\)\s*([0-9]+(?:\.[0-9]+)?)", entry_text)]
        if not entry_numbers:
            entry_numbers = [
                float(x)
                for x in re.findall(r"(?<![\w.)])([0-9]+(?:\.[0-9]+)?)(?!\s*\))", entry_text)
            ]
        if entry_numbers:
            result["signal_primary_entry"] = entry_numbers[0]
            result["signal_mean_entry"] = sum(entry_numbers) / len(entry_numbers)
            result["signal_entry_count"] = len(entry_numbers)
        elif re.search(r"\bM\b|MARKET", entry_text, re.IGNORECASE):
            result["signal_entry_type"] = "market"

    target = re.search(r"^\s*Target:\s*(.+)$", text, re.IGNORECASE | re.MULTILINE)
    if target:
        allocations = [float(x) for x in re.findall(r"/\s*([0-9]+(?:\.[0-9]+)?)\s*%", target.group(1))]
        if allocations:
            result["signal_target_allocation_sum"] = sum(allocations)
            result["signal_target_count"] = len(allocations)
    return result


def count_terms(text: str, patterns: list[str]) -> int:
    return sum(len(re.findall(pattern, text, flags=re.IGNORECASE)) for pattern in patterns)


def response_features(path: Path) -> dict:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8", errors="ignore")
    words = re.findall(r"\b\w+\b", text)
    return {
        "response_word_count": len(words),
        "response_smc_terms": count_terms(text, SMC_TERMS),
        "response_indicator_terms": count_terms(text, INDICATOR_TERMS),
        "response_mentions_smc": int(count_terms(text, SMC_TERMS) > 0),
        "response_mentions_indicator": int(count_terms(text, INDICATOR_TERMS) > 0),
    }


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def collect_runs() -> pd.DataFrame:
    leaves: set[Path] = set()
    markers = {GROSS_METRICS_FILENAME, FEE_METRICS_FILENAME, "signal.txt", "no_signal.txt", "error.txt", "response.md"}
    for scan_root in SCAN_ROOTS:
        if not scan_root.exists():
            continue
        for dirpath, _, filenames in os.walk(scan_root):
            if markers.intersection(filenames):
                leaves.add(Path(dirpath))

    rows = []
    for leaf in sorted(leaves):
        try:
            rel_parts = leaf.relative_to(EXPERIMENT_ROOT).parts
        except ValueError:
            continue
        experiment, extra = classify_experiment(leaf, rel_parts)
        if experiment is None:
            continue

        case_dir = find_case_dir(leaf)
        if case_dir is None:
            continue
        testcase = case_dir.name
        testcase_date = date_from_testcase(testcase)
        detail, model, run = detail_and_model(leaf, case_dir)

        has_signal = (leaf / "signal.txt").exists()
        has_no_signal = (leaf / "no_signal.txt").exists()
        has_error = (leaf / "error.txt").exists()
        fee_metrics_path = leaf / FEE_METRICS_FILENAME
        gross_metrics_path = leaf / GROSS_METRICS_FILENAME
        metrics_path = fee_metrics_path if fee_metrics_path.exists() else gross_metrics_path
        has_metrics = metrics_path.exists()
        has_fee_metrics = fee_metrics_path.exists()

        if has_signal:
            status = "signal"
        elif has_no_signal:
            status = "no_signal"
        else:
            status = "error" if has_error or (leaf / "response.md").exists() else "unknown"

        cutoff, cutoff_date = cutoff_group(model, testcase_date)
        row = {
            "experiment": experiment,
            "experiment_label": EXPERIMENT_LABELS[experiment],
            "testcase": testcase,
            "coin": coin_from_testcase(testcase),
            "date": testcase_date,
            "detail": detail,
            "model": model,
            "model_label": label_model(model),
            "run": run,
            "status": status,
            "has_metrics": has_metrics,
            "has_fee_metrics": has_fee_metrics,
            "metrics_source_file": metrics_path.name if has_metrics else "",
            "cutoff_group": cutoff,
            "cutoff_date": cutoff_date,
            "cutoff_known": cutoff_date != "unknown",
            "path": str(leaf),
        }
        row.update(extra)

        if has_metrics:
            metrics = load_json(metrics_path)
            for key, value in metrics.items():
                row[f"m_{key}"] = value
            row["triggered_nonzero"] = metrics.get("trade_pnl_percentage") != 0
        else:
            row["triggered_nonzero"] = None

        if has_signal:
            row.update(parse_signal(leaf / "signal.txt"))
        if (leaf / "response.md").exists():
            row.update(response_features(leaf / "response.md"))

        rows.append(row)

    df = pd.DataFrame(rows)
    if "date" in df:
        df["date"] = pd.to_datetime(df["date"])
    return df


def trades(df: pd.DataFrame) -> pd.DataFrame:
    g = df[df["has_metrics"] == True].copy()
    if "m_timestamp" in g.columns:
        g = g.sort_values("m_timestamp")
    return g


def display_text(value):
    if not isinstance(value, str):
        return value
    text = value.replace(RAW_PROVIDER_PREFIX, "")
    text = text.replace("openai-", "")
    text = re.sub(r"GPT\s+(\d+(?:\.\d+)?)", r"GPT-\1", text)
    return text


def dataframe_for_export(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for col in out.columns:
        out[col] = out[col].map(display_text)
    return out


def step22_case_metadata() -> pd.DataFrame:
    root = existing_child(EXPERIMENT_ROOT / "3.1_Schritt_2.2.1", "2_Durch")
    rows = []
    if not root.exists():
        return pd.DataFrame(rows)
    for setup_dir in sorted(path for path in root.iterdir() if path.is_dir()):
        for case_dir in sorted(path for path in setup_dir.iterdir() if path.is_dir()):
            metadata_path = case_dir / "metadata.json"
            description_path = case_dir / "description.txt"
            metadata = {}
            if metadata_path.exists():
                try:
                    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
                except json.JSONDecodeError:
                    metadata = {}
            description = metadata.get("scenario_description")
            if not description and description_path.exists():
                description = description_path.read_text(encoding="utf-8").strip()
            description = description or ""
            setup_id_match = re.search(r"setup_id=([^,.\s]+)", description)
            scanner_direction_match = re.search(r"direction=(LONG|SHORT)", description, re.IGNORECASE)
            candle_time_match = re.search(r"setup_candle_time=([^,]+)", description)
            scanner_close_match = re.search(r"scanner_close=([0-9]+(?:\.[0-9]+)?)", description)
            parts = case_dir.name.split("_")
            rows.append(
                {
                    "setup": setup_dir.name,
                    "testcase": case_dir.name,
                    "coin": parts[1] if len(parts) > 1 else "",
                    "date": pd.to_datetime(parts[3], format="%Y%m%d", errors="coerce") if len(parts) > 3 else pd.NaT,
                    "metadata_exists": metadata_path.exists(),
                    "description_exists": description_path.exists(),
                    "scenario_name": metadata.get("scenario_name", ""),
                    "setup_id": setup_id_match.group(1) if setup_id_match else "",
                    "scanner_direction": scanner_direction_match.group(1).upper() if scanner_direction_match else "",
                    "setup_candle_time": candle_time_match.group(1).strip() if candle_time_match else "",
                    "scanner_close": float(scanner_close_match.group(1)) if scanner_close_match else math.nan,
                }
            )
    return pd.DataFrame(rows)


def clean_setup_label(setup: object) -> str:
    return str(setup).replace("setup_A_", "").replace("setup_B_", "").replace("setup_C_", "").replace("_", " ")


def summarize(group: pd.DataFrame) -> pd.Series:
    g = group.copy()
    if "m_timestamp" in g.columns:
        g = g.sort_values("m_timestamp")
    n = len(g)
    if n == 0:
        return pd.Series({"n": 0})
    tpnl = pd.to_numeric(g["m_trade_pnl_percentage"], errors="coerce").fillna(0)
    apnl = pd.to_numeric(g["m_account_pnl_percentage"], errors="coerce").fillna(0)
    wins = tpnl[tpnl > 0]
    losses = tpnl[tpnl < 0]
    gains = apnl[apnl > 0].sum()
    gross_losses = apnl[apnl < 0].sum()
    profit_factor = gains / abs(gross_losses) if gross_losses != 0 else math.inf
    compound = ((1 + apnl / 100).prod() - 1) * 100
    dd = pd.to_numeric(g.get("m_max_drawdown", pd.Series(dtype=float)), errors="coerce").mean()
    account_mean = apnl.mean()
    ratio = account_mean / abs(dd) if pd.notna(dd) and dd != 0 else math.nan
    return pd.Series(
        {
            "n": n,
            "winrate_%": (tpnl > 0).mean() * 100,
            "trade_pnl_mean_%": tpnl.mean(),
            "trade_pnl_median_%": tpnl.median(),
            "account_pnl_mean_%": account_mean,
            "account_pnl_sum_%": apnl.sum(),
            "account_compound_%": compound,
            "profit_factor": profit_factor,
            "avg_win_%": wins.mean() if len(wins) else 0.0,
            "avg_loss_%": losses.mean() if len(losses) else 0.0,
            "max_drawdown_mean_%": dd,
            "pnl_drawdown_ratio": ratio,
            "zero_pnl_n": int((tpnl == 0).sum()),
        }
    )


def bootstrap_mean_diff(a: pd.Series, b: pd.Series, n_boot: int = 10000, seed: int = 42) -> tuple[float, float]:
    a_arr = pd.to_numeric(a, errors="coerce").dropna().to_numpy()
    b_arr = pd.to_numeric(b, errors="coerce").dropna().to_numpy()
    if len(a_arr) == 0 or len(b_arr) == 0:
        return math.nan, math.nan
    rng = np.random.default_rng(seed)
    diffs = []
    for _ in range(n_boot):
        aa = rng.choice(a_arr, size=len(a_arr), replace=True)
        bb = rng.choice(b_arr, size=len(b_arr), replace=True)
        diffs.append(aa.mean() - bb.mean())
    low, high = pd.Series(diffs).quantile([0.025, 0.975])
    return float(low), float(high)


def cohen_d(a: pd.Series, b: pd.Series) -> float:
    a_arr = pd.to_numeric(a, errors="coerce").dropna()
    b_arr = pd.to_numeric(b, errors="coerce").dropna()
    if len(a_arr) < 2 or len(b_arr) < 2:
        return math.nan
    pooled_num = (len(a_arr) - 1) * a_arr.var(ddof=1) + (len(b_arr) - 1) * b_arr.var(ddof=1)
    pooled_den = len(a_arr) + len(b_arr) - 2
    if pooled_den <= 0 or pooled_num <= 0:
        return math.nan
    return (a_arr.mean() - b_arr.mean()) / math.sqrt(pooled_num / pooled_den)


def compare_groups(label: str, a_label: str, a: pd.Series, b_label: str, b: pd.Series) -> dict:
    a_arr = pd.to_numeric(a, errors="coerce").dropna()
    b_arr = pd.to_numeric(b, errors="coerce").dropna()
    mean_diff = a_arr.mean() - b_arr.mean() if len(a_arr) and len(b_arr) else math.nan
    ci_low, ci_high = bootstrap_mean_diff(a_arr, b_arr, n_boot=5000)
    if len(a_arr) >= 2 and len(b_arr) >= 2:
        welch_p = stats.ttest_ind(a_arr, b_arr, equal_var=False, nan_policy="omit").pvalue
        try:
            mw_p = stats.mannwhitneyu(a_arr, b_arr, alternative="two-sided").pvalue
        except ValueError:
            mw_p = math.nan
    else:
        welch_p = math.nan
        mw_p = math.nan
    return {
        "comparison": label,
        "group_a": a_label,
        "group_b": b_label,
        "n_a": len(a_arr),
        "n_b": len(b_arr),
        "mean_a": a_arr.mean() if len(a_arr) else math.nan,
        "mean_b": b_arr.mean() if len(b_arr) else math.nan,
        "mean_diff": mean_diff,
        "ci_low": ci_low,
        "ci_high": ci_high,
        "cohen_d": cohen_d(a_arr, b_arr),
        "welch_p": welch_p,
        "mannwhitney_p": mw_p,
    }


def latex_escape(value: object) -> str:
    if pd.isna(value):
        return "--"
    text = str(value)
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(char, char) for char in text)


def fmt(value: object, digits: int = 2) -> str:
    if value is None or pd.isna(value):
        return "--"
    if isinstance(value, str):
        return latex_escape(value)
    if isinstance(value, (int, float)):
        if math.isinf(value):
            return r"$\infty$"
        return f"{value:.{digits}f}"
    return latex_escape(value)


def write_table(
    filename: str,
    caption: str,
    label: str,
    columns: list[tuple[str, str, int]],
    rows: list[dict],
    resize: bool = True,
) -> None:
    # Two-column (IEEE) layout: tables use a uniform \small base font inside an
    # adjustbox that shrinks only when wider than the enclosing measure
    # (max width=\linewidth). Tables with many columns are emitted as a
    # two-column-spanning table* so their numeric columns stay readable; narrow
    # tables stay single-column. The legacy `resize` flag is ignored.
    wide = len(columns) >= 6
    env = "table*" if wide else "table"
    placement = "[!t]" if wide else "[htbp]"
    lines = [
        rf"\begin{{{env}}}{placement}",
        r"\centering",
        r"\small",
        rf"\caption{{{caption}}}",
        rf"\label{{{label}}}",
        r"\begin{adjustbox}{max width=\linewidth}",
    ]
    col_spec = "l" + "r" * (len(columns) - 1)
    lines.append(rf"\begin{{tabular}}{{{col_spec}}}")
    lines.append(r"\hline")
    lines.append(" & ".join(rf"\textbf{{{header}}}" for _, header, _ in columns) + r" \\")
    lines.append(r"\hline")
    for row in rows:
        cells = []
        for key, _, digits in columns:
            value = row.get(key)
            cells.append(fmt(value, digits) if isinstance(value, (int, float)) else latex_escape(value))
        lines.append(" & ".join(cells) + r" \\")
    lines.append(r"\hline")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{adjustbox}")
    lines.append(rf"\end{{{env}}}")
    (TABLE_DIR / filename).write_text("\n".join(lines) + "\n", encoding="utf-8")


def records_from_summary(summary: pd.DataFrame, index_name: str | None = None) -> list[dict]:
    df = summary.reset_index() if index_name is None else summary.reset_index(names=index_name)
    return df.to_dict("records")


def write_inventory(df: pd.DataFrame) -> None:
    rows = []
    for experiment in EXPERIMENT_LABELS:
        g = df[df["experiment"] == experiment]
        if g.empty:
            continue
        rows.append(
            {
                "step": EXPERIMENT_LABELS[experiment],
                "attempts": len(g),
                "cases": g["testcase"].nunique(),
                "models": g["model"].nunique(),
                "details": ", ".join(sorted(x for x in g["detail"].dropna().unique() if x != "unknown")),
                "metrics": int(g["has_metrics"].sum()),
                "fee_metrics": int(g["has_fee_metrics"].sum()) if "has_fee_metrics" in g else 0,
                "no_signal": int((g["status"] == "no_signal").sum()),
                "error": int((g["status"] == "error").sum()),
                "zero_pnl": int(((g["has_metrics"] == True) & (g["m_trade_pnl_percentage"] == 0)).sum())
                if "m_trade_pnl_percentage" in g
                else 0,
            }
        )
    write_table(
        "generated_experiment_inventory.tex",
        "Experiment inventory. Metric rows are observations with backtest metrics; fee metrics are the execution-cost-adjusted reruns used for PnL summaries.",
        "tab:generated_experiment_inventory",
        [
            ("step", "Experiment", 0),
            ("attempts", "Attempts", 0),
            ("cases", "Cases", 0),
            ("models", "Models", 0),
            ("details", "Details", 0),
            ("metrics", "Metrics", 0),
            ("fee_metrics", "Fee metrics", 0),
            ("no_signal", "No signal", 0),
            ("error", "Error", 0),
            ("zero_pnl", "Zero PnL", 0),
        ],
        rows,
    )


def write_step_tables(df: pd.DataFrame) -> None:
    tr = trades(df)

    signal_rows = df[df["status"] == "signal"].copy()
    if not signal_rows.empty:
        rows = []
        for experiment, group in signal_rows.groupby("experiment_label"):
            rows.append(
                {
                    "experiment_label": experiment,
                    "n": len(group),
                    "amount_mean": group["signal_amount_pct"].mean(),
                    "conviction_mean": group["signal_conviction"].mean(),
                    "entries_mean": group["signal_entry_count"].mean(),
                    "targets_mean": group["signal_target_count"].mean(),
                    "allocation_100_%": (group["signal_target_allocation_sum"].round(4) == 100).mean() * 100,
                }
            )
        write_table(
            "generated_signal_structure.tex",
            "Signal-structure summary after parsing. Allocation completeness is the share of signal rows whose target percentages sum to 100.",
            "tab:generated_signal_structure",
            [
                ("experiment_label", "Experiment", 0),
                ("n", "Signals", 0),
                ("amount_mean", "Amount mean (\\%)", 2),
                ("conviction_mean", "Conviction mean", 2),
                ("entries_mean", "Entries mean", 2),
                ("targets_mean", "Targets mean", 2),
                ("allocation_100_%", "Targets = 100\\% (\\%)", 1),
            ],
            sorted(rows, key=lambda r: r["experiment_label"]),
        )

    step1 = df[(df["experiment"] == "step1") & (df["model"] == GPT55_RAW)].copy()
    if not step1.empty:
        step1["direction_for_consensus"] = step1["signal_direction"].fillna(step1["status"].str.upper())
        consensus_rows = []
        for (testcase, detail), group in step1.groupby(["testcase", "detail"]):
            counts = Counter(group["direction_for_consensus"])
            majority, majority_n = counts.most_common(1)[0]
            consensus_rows.append(
                {
                    "testcase": testcase,
                    "detail": detail,
                    "runs": len(group),
                    "majority": majority,
                    "consensus": majority_n / len(group) * 100,
                }
            )
        consensus_rows = sorted(consensus_rows, key=lambda r: (r["testcase"], r["detail"]))
        write_table(
            "generated_step1_consensus.tex",
            "Directional consensus for repeated GPT-5.5 calls. Consensus is the share of repeated runs matching the majority direction for each market case and representation.",
            "tab:generated_step1_consensus",
            [
                ("testcase", "Test case", 0),
                ("detail", "Detail", 0),
                ("runs", "Runs", 0),
                ("majority", "Majority", 0),
                ("consensus", "Consensus (\\%)", 1),
            ],
            consensus_rows,
            resize=False,
        )

        large = step1[
            (step1["detail"] == "large")
            & step1["signal_mean_entry"].notna()
            & step1["signal_stop_loss"].notna()
        ].copy()
        stability_rows = []
        for testcase, group in large.groupby("testcase"):
            counts = Counter(group["signal_direction"].dropna())
            if not counts:
                continue
            majority = counts.most_common(1)[0][0]
            aligned = group[group["signal_direction"] == majority]
            entry_mean = aligned["signal_mean_entry"].mean()
            sl_mean = aligned["signal_stop_loss"].mean()
            stability_rows.append(
                {
                    "testcase": testcase,
                    "n": len(aligned),
                    "direction": majority,
                    "entry_mean": entry_mean,
                    "entry_cv": aligned["signal_mean_entry"].std(ddof=1) / entry_mean * 100
                    if len(aligned) > 1 and entry_mean != 0
                    else 0,
                    "sl_mean": sl_mean,
                    "sl_cv": aligned["signal_stop_loss"].std(ddof=1) / sl_mean * 100
                    if len(aligned) > 1 and sl_mean != 0
                    else 0,
                }
            )
        write_table(
            "generated_step1_parameter_stability.tex",
            "Parameter stability for repeated GPT-5.5 calls under the \\texttt{large} representation. Entry mean is the average of each signal's entry ladder, and only runs matching the majority direction are included.",
            "tab:generated_step1_parameter_stability",
            [
                ("testcase", "Test case", 0),
                ("n", "n", 0),
                ("direction", "Dir.", 0),
                ("entry_mean", "Entry mean", 4),
                ("entry_cv", "Entry CV (\\%)", 2),
                ("sl_mean", "SL mean", 4),
                ("sl_cv", "SL CV (\\%)", 2),
            ],
            sorted(stability_rows, key=lambda r: r["testcase"]),
        )

        consensus_perf_rows = []
        for (testcase, detail), group in step1.groupby(["testcase", "detail"]):
            counts = Counter(group["direction_for_consensus"])
            majority, majority_n = counts.most_common(1)[0]
            metric_group = group[group["has_metrics"] == True]
            s = summarize(metric_group) if len(metric_group) else pd.Series({"n": 0})
            consensus_perf_rows.append(
                {
                    "testcase": testcase,
                    "detail": detail,
                    "runs": len(group),
                    "majority": majority,
                    "consensus": majority_n / len(group) * 100,
                    "winrate_%": s.get("winrate_%", math.nan),
                    "trade_pnl_mean_%": s.get("trade_pnl_mean_%", math.nan),
                    "account_pnl_sum_%": s.get("account_pnl_sum_%", math.nan),
                }
            )
        write_table(
            "generated_step1_consensus_performance.tex",
            "GPT-5.5 consensus and backtest outcome by market case and representation. This is descriptive and does not implement a consensus-filtered trading strategy.",
            "tab:generated_step1_consensus_performance",
            [
                ("testcase", "Test case", 0),
                ("detail", "Detail", 0),
                ("runs", "Runs", 0),
                ("majority", "Majority", 0),
                ("consensus", "Consensus (\\%)", 1),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
            ],
            sorted(consensus_perf_rows, key=lambda r: (r["testcase"], r["detail"])),
        )

        ref = {}
        for (testcase, detail), group in step1.groupby(["testcase", "detail"]):
            counts = Counter(group["direction_for_consensus"])
            majority = counts.most_common(1)[0][0]
            aligned = group[group["direction_for_consensus"] == majority]
            ref[(testcase, detail)] = {
                "direction": majority,
                "entry": aligned["signal_mean_entry"].median(),
                "sl": aligned["signal_stop_loss"].median(),
            }

        other_step1 = df[(df["experiment"] == "step1") & (df["model"] != GPT55_RAW)].copy()
        agreement_rows = []
        for model, group in other_step1.groupby("model_label"):
            comparable = group[group.apply(lambda r: (r["testcase"], r["detail"]) in ref, axis=1)].copy()
            if comparable.empty:
                continue
            agree = []
            entry_devs = []
            sl_devs = []
            for _, row in comparable.iterrows():
                reference = ref[(row["testcase"], row["detail"])]
                same_direction = row.get("signal_direction") == reference["direction"]
                agree.append(same_direction)
                if same_direction and pd.notna(row.get("signal_mean_entry")) and pd.notna(reference["entry"]):
                    entry_devs.append(abs(row["signal_mean_entry"] - reference["entry"]) / abs(reference["entry"]) * 100)
                if same_direction and pd.notna(row.get("signal_stop_loss")) and pd.notna(reference["sl"]):
                    sl_devs.append(abs(row["signal_stop_loss"] - reference["sl"]) / abs(reference["sl"]) * 100)
            agreement_rows.append(
                {
                    "model_label": model,
                    "n": len(comparable),
                    "agreement_%": sum(agree) / len(agree) * 100 if agree else math.nan,
                    "entry_dev_%": sum(entry_devs) / len(entry_devs) if entry_devs else math.nan,
                    "sl_dev_%": sum(sl_devs) / len(sl_devs) if sl_devs else math.nan,
                }
            )
        if agreement_rows:
            write_table(
                "generated_step1_model_agreement.tex",
                "Agreement of non-reference models with the GPT-5.5 majority direction. Entry and stop-loss deviations are computed only for same-direction rows.",
                "tab:generated_step1_model_agreement",
                [
                    ("model_label", "Model", 0),
                    ("n", "Comparable rows", 0),
                    ("agreement_%", "Direction agreement (\\%)", 1),
                    ("entry_dev_%", "Entry dev. (\\%)", 2),
                    ("sl_dev_%", "SL dev. (\\%)", 2),
                ],
                sorted(agreement_rows, key=lambda r: r["agreement_%"], reverse=True),
            )

    step2_ohlcv = tr[(tr["experiment"] == "step2_1") & (tr["detail"] == "ohlcv")]
    if not step2_ohlcv.empty:
        summ = step2_ohlcv.groupby("model_label").apply(summarize, include_groups=False)
        summ = summ.sort_values("trade_pnl_mean_%", ascending=False)
        write_table(
            "generated_step2_model_ohlcv.tex",
            "Model performance for the \\texttt{ohlcv} representation only. Zero-PnL metric rows are included.",
            "tab:generated_step2_model_ohlcv",
            [
                ("model_label", "Model", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
                ("max_drawdown_mean_%", "Mean max DD (\\%)", 2),
            ],
            records_from_summary(summ, "model_label"),
        )

    step2_all = df[df["experiment"] == "step2_1"]
    if not step2_all.empty:
        rows = []
        for model, group in step2_all.groupby("model_label"):
            rows.append(
                {
                    "model_label": model,
                    "attempts": len(group),
                    "signal": int((group["status"] == "signal").sum()),
                    "no_signal": int((group["status"] == "no_signal").sum()),
                    "error": int((group["status"] == "error").sum()),
                    "metrics": int(group["has_metrics"].sum()),
                    "zero_pnl": int(
                        ((group["has_metrics"] == True) & (group["m_trade_pnl_percentage"] == 0)).sum()
                    ),
                }
            )
        write_table(
            "generated_step2_status_by_model.tex",
            "Run-status accounting by model in the representation/model benchmark. Profitability tables condition on metric rows, so no-signal and error rates must be considered alongside PnL.",
            "tab:generated_step2_status_by_model",
            [
                ("model_label", "Model", 0),
                ("attempts", "Attempts", 0),
                ("signal", "Signal", 0),
                ("no_signal", "No signal", 0),
                ("error", "Error", 0),
                ("metrics", "Metrics", 0),
                ("zero_pnl", "Zero PnL", 0),
            ],
            sorted(rows, key=lambda r: r["model_label"]),
        )

    step2_metric = tr[tr["experiment"] == "step2_1"]
    if not step2_metric.empty:
        rows = []
        for (model, detail), group in step2_metric.groupby(["model_label", "detail"]):
            s = summarize(group)
            rows.append(
                {
                    "model_label": model,
                    "detail": detail,
                    "n": int(s["n"]),
                    "winrate_%": s["winrate_%"],
                    "trade_pnl_mean_%": s["trade_pnl_mean_%"],
                    "account_pnl_sum_%": s["account_pnl_sum_%"],
                    "profit_factor": s["profit_factor"],
                    "zero_pnl_n": int(s["zero_pnl_n"]),
                }
            )
        write_table(
            "generated_step2_model_detail.tex",
            "Performance by model and input representation. Each row includes zero-PnL metric rows.",
            "tab:generated_step2_model_detail",
            [
                ("model_label", "Model", 0),
                ("detail", "Detail", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
                ("zero_pnl_n", "Zero PnL", 0),
            ],
            sorted(rows, key=lambda r: (r["model_label"], r["detail"])),
        )

        detail_summ = step2_metric.groupby("detail").apply(summarize, include_groups=False)
        detail_summ = detail_summ.reindex([x for x in ["ohlcv", "small", "large"] if x in detail_summ.index])
        write_table(
            "generated_step2_detail_pooled.tex",
            "Pooled performance by input representation across all models. This pooling mixes model families and should be read alongside the model-representation table.",
            "tab:generated_step2_detail_pooled",
            [
                ("detail", "Detail", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
                ("zero_pnl_n", "Zero PnL", 0),
            ],
            records_from_summary(detail_summ, "detail"),
        )

    step2_gpt = tr[(tr["experiment"] == "step2_1") & (tr["model"] == GPT55_RAW)]
    if not step2_gpt.empty:
        rows = []
        for (cutoff, detail), group in step2_gpt.groupby(["cutoff_group", "detail"]):
            s = summarize(group)
            rows.append(
                {
                    "cutoff_group": cutoff,
                    "detail": detail,
                    "n": int(s["n"]),
                    "trade_pnl_mean_%": s["trade_pnl_mean_%"],
                    "winrate_%": s["winrate_%"],
                    "account_pnl_sum_%": s["account_pnl_sum_%"],
                }
            )
        write_table(
            "generated_step2_detail_cutoff_gpt55.tex",
            "GPT-5.5 performance by input representation and model-specific cutoff group. This table is not pooled across models.",
            "tab:generated_step2_detail_cutoff_gpt55",
            [
                ("cutoff_group", "Cutoff group", 0),
                ("detail", "Detail", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
            ],
            sorted(rows, key=lambda r: (r["cutoff_group"], r["detail"])),
        )

    step2_signal = df[
        (df["experiment"] == "step2_1")
        & (df["status"] == "signal")
        & df["signal_direction"].notna()
    ].copy()
    if not step2_signal.empty and not step2_metric.empty:
        detail_consensus = (
            step2_signal.groupby(["testcase", "model"])
            .agg(
                n_representations=("detail", "nunique"),
                n_directions=("signal_direction", "nunique"),
            )
            .reset_index()
        )
        detail_consensus["complete_triad"] = detail_consensus["n_representations"] == 3
        detail_consensus["representation_consensus"] = (
            detail_consensus["complete_triad"] & (detail_consensus["n_directions"] == 1)
        )
        detail_basis = step2_metric.merge(
            detail_consensus[["testcase", "model", "complete_triad", "representation_consensus"]],
            on=["testcase", "model"],
            how="left",
        )
        detail_basis = detail_basis[detail_basis["complete_triad"] == True].copy()
        rows = []
        for (model_label, consensus), group in detail_basis.groupby(["model_label", "representation_consensus"]):
            s = summarize(group)
            rows.append(
                {
                    "model_label": model_label,
                    "consensus": "Agree" if consensus else "Disagree",
                    "n": int(s["n"]),
                    "winrate_%": s["winrate_%"],
                    "trade_pnl_mean_%": s["trade_pnl_mean_%"],
                    "account_pnl_sum_%": s["account_pnl_sum_%"],
                }
            )
        if rows:
            write_table(
                "generated_step2_representation_consensus_by_model.tex",
                "Within-model representation-consensus diagnostic. A market case and model are labelled as agreeing when the \\texttt{ohlcv}, \\texttt{small}, and \\texttt{large} directional signals are all present and identical; profitability rows remain individual representation-level backtests.",
                "tab:generated_step2_representation_consensus_by_model",
                [
                    ("model_label", "Model", 0),
                    ("consensus", "Directions", 0),
                    ("n", "n", 0),
                    ("winrate_%", "Win (\\%)", 1),
                    ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                    ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ],
                sorted(rows, key=lambda r: (r["model_label"], r["consensus"])),
            )

        large_signal = step2_signal[step2_signal["detail"] == "large"].copy()
        model_consensus = (
            large_signal.groupby(["testcase", "detail"])
            .agg(
                n_models=("model", "nunique"),
                n_directions=("signal_direction", "nunique"),
            )
            .reset_index()
        )
        model_consensus["available_model_consensus"] = (
            (model_consensus["n_models"] >= 2) & (model_consensus["n_directions"] == 1)
        )
        model_basis = step2_metric[step2_metric["detail"] == "large"].merge(
            model_consensus[["testcase", "detail", "n_models", "available_model_consensus"]],
            on=["testcase", "detail"],
            how="left",
        )
        model_basis = model_basis[model_basis["n_models"].fillna(0) >= 2].copy()
        rows = []
        for (model_label, consensus), group in model_basis.groupby(["model_label", "available_model_consensus"]):
            s = summarize(group)
            rows.append(
                {
                    "model_label": model_label,
                    "consensus": "Agree" if consensus else "Disagree",
                    "n": int(s["n"]),
                    "winrate_%": s["winrate_%"],
                    "trade_pnl_mean_%": s["trade_pnl_mean_%"],
                    "account_pnl_sum_%": s["account_pnl_sum_%"],
                }
            )
        if rows:
            write_table(
                "generated_step2_llm_consensus_large.tex",
                "Cross-model consensus diagnostic for the \\texttt{large} representation. Consensus is defined among models that emitted a directional signal for the same market case; abstaining models are not imputed.",
                "tab:generated_step2_llm_consensus_large",
                [
                    ("model_label", "Model", 0),
                    ("consensus", "Model directions", 0),
                    ("n", "n", 0),
                    ("winrate_%", "Win (\\%)", 1),
                    ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                    ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ],
                sorted(rows, key=lambda r: (r["model_label"], r["consensus"])),
            )

    step22_cases = step22_case_metadata()
    if not step22_cases.empty:
        step22_cases.to_csv(DATA_DIR / "step22_setup_case_metadata.csv", index=False)
        rows = []
        for setup, group in step22_cases.groupby("setup"):
            coin_counts = group["coin"].value_counts()
            direction_counts = group["scanner_direction"].value_counts()
            setup_ids = ", ".join(sorted(x for x in group["setup_id"].dropna().unique() if x))
            rows.append(
                {
                    "setup": clean_setup_label(setup),
                    "cases": int(len(group)),
                    "metadata_rows": int(group["metadata_exists"].sum()),
                    "description_rows": int(group["description_exists"].sum()),
                    "BTC": int(coin_counts.get("BTC", 0)),
                    "DOGE": int(coin_counts.get("DOGE", 0)),
                    "ETH": int(coin_counts.get("ETH", 0)),
                    "XRP": int(coin_counts.get("XRP", 0)),
                    "scanner_long": int(direction_counts.get("LONG", 0)),
                    "scanner_short": int(direction_counts.get("SHORT", 0)),
                    "first_date": group["date"].min().strftime("%Y-%m-%d") if group["date"].notna().any() else "",
                    "last_date": group["date"].max().strftime("%Y-%m-%d") if group["date"].notna().any() else "",
                    "setup_ids": setup_ids,
                }
            )
        write_table(
            "generated_step22_setup_case_inventory.tex",
            "Setup-conditioned case inventory. Scanner direction and setup identifiers are parsed from archived case descriptions; scanner thresholds are not specified in the inspected repository.",
            "tab:generated_step22_setup_case_inventory",
            [
                ("setup", "Setup", 0),
                ("cases", "Cases", 0),
                ("metadata_rows", "Metadata", 0),
                ("description_rows", "Descriptions", 0),
                ("BTC", "BTC", 0),
                ("DOGE", "DOGE", 0),
                ("ETH", "ETH", 0),
                ("XRP", "XRP", 0),
                ("scanner_long", "Scanner LONG", 0),
                ("scanner_short", "Scanner SHORT", 0),
                ("first_date", "First date", 0),
                ("last_date", "Last date", 0),
                ("setup_ids", "Setup IDs", 0),
            ],
            sorted(rows, key=lambda r: r["setup"]),
        )

        coin_matrix = step22_cases.pivot_table(index="setup", columns="coin", values="testcase", aggfunc="count", fill_value=0)
        coin_matrix.index = [clean_setup_label(x) for x in coin_matrix.index]
        coin_matrix.to_csv(DATA_DIR / "step22_setup_coin_matrix.csv")
        if not coin_matrix.empty:
            fig, ax = plt.subplots(figsize=(7.5, 3.8))
            im = ax.imshow(coin_matrix.values, aspect="auto", cmap="Blues")
            ax.set_xticks(range(len(coin_matrix.columns)))
            ax.set_xticklabels(coin_matrix.columns)
            ax.set_yticks(range(len(coin_matrix.index)))
            ax.set_yticklabels(coin_matrix.index)
            ax.set_title("Selected cases by setup class and coin")
            for i in range(coin_matrix.shape[0]):
                for j in range(coin_matrix.shape[1]):
                    ax.text(j, i, str(int(coin_matrix.iloc[i, j])), ha="center", va="center", color="black")
            fig.colorbar(im, ax=ax, label="Cases")
            plt.tight_layout()
            plt.savefig(FIGURE_DIR / "generated_step22_setup_coin_matrix.png", dpi=200)
            plt.close()

    step22_runs = df[df["experiment"] == "step2_2_1"].copy()
    if not step22_runs.empty:
        rows = []
        for (setup, model), group in step22_runs.groupby(["setup", "model_label"]):
            has_metrics = group["has_metrics"].astype(str).str.lower().isin(["true", "1"])
            signal_without_metrics = (group["status"] == "signal") & (~has_metrics)
            opened = group["triggered_nonzero"].astype(str).str.lower().isin(["true", "1"])
            rows.append(
                {
                    "setup": clean_setup_label(setup),
                    "model": model,
                    "attempts": int(len(group)),
                    "metrics": int(has_metrics.sum()),
                    "signal_no_metrics": int(signal_without_metrics.sum()),
                    "no_signal": int((group["status"] == "no_signal").sum()),
                    "error": int((group["status"] == "error").sum()),
                    "opened": int(opened.sum()),
                }
            )
        coverage = pd.DataFrame(rows)
        coverage.to_csv(DATA_DIR / "step22_setup_model_coverage.csv", index=False)
        write_table(
            "generated_step22_setup_model_coverage.tex",
            "Execution coverage by setup class and model. Metric rows are observations with backtest metrics.",
            "tab:generated_step22_setup_model_coverage",
            [
                ("setup", "Setup", 0),
                ("model", "Model", 0),
                ("attempts", "Attempts", 0),
                ("metrics", "Metrics", 0),
                ("signal_no_metrics", "Signal no metrics", 0),
                ("no_signal", "No signal", 0),
                ("error", "Error", 0),
                ("opened", "Opened", 0),
            ],
            sorted(rows, key=lambda r: (r["setup"], r["model"])),
        )

    step22_gpt = tr[(tr["experiment"] == "step2_2_1") & (tr["model"] == GPT55_RAW)]
    if not step22_gpt.empty:
        rows = []
        for (cutoff, setup), group in step22_gpt.groupby(["cutoff_group", "setup"]):
            s = summarize(group)
            rows.append(
                {
                    "cutoff_group": cutoff,
                    "setup": clean_setup_label(setup),
                    "n": int(s["n"]),
                    "winrate_%": s["winrate_%"],
                    "trade_pnl_mean_%": s["trade_pnl_mean_%"],
                    "account_pnl_sum_%": s["account_pnl_sum_%"],
                }
            )
        write_table(
            "generated_step22_setup_cutoff_gpt55.tex",
            "GPT-5.5 performance by labelled setup and cutoff group. Small cells should be interpreted descriptively.",
            "tab:generated_step22_setup_cutoff_gpt55",
            [
                ("cutoff_group", "Cutoff group", 0),
                ("setup", "Setup", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
            ],
            sorted(rows, key=lambda r: (r["cutoff_group"], r["setup"])),
        )

    step22_all = tr[tr["experiment"] == "step2_2_1"]
    if not step22_all.empty:
        rows = []
        for setup, group in step22_all.groupby("setup"):
            s = summarize(group)
            rows.append(
                {
                    "setup": clean_setup_label(setup),
                    "n": int(s["n"]),
                    "winrate_%": s["winrate_%"],
                    "trade_pnl_mean_%": s["trade_pnl_mean_%"],
                    "account_pnl_sum_%": s["account_pnl_sum_%"],
                    "profit_factor": s["profit_factor"],
                    "zero_pnl_n": int(s["zero_pnl_n"]),
                }
            )
        write_table(
            "generated_step22_setup_all_models.tex",
            "Pooled setup performance across all available models. The setup labels are archived scanner-selected conditions; scanner thresholds are not specified in the inspected repository.",
            "tab:generated_step22_setup_all_models",
            [
                ("setup", "Setup", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
                ("zero_pnl_n", "Zero PnL", 0),
            ],
            sorted(rows, key=lambda r: r["setup"]),
        )

    step31 = tr[tr["experiment"] == "step3_1"]
    if not step31.empty:
        summ = step31.groupby("modality").apply(summarize, include_groups=False)
        summ = summ.reindex([x for x in ["Hybrid", "Textual", "Visual"] if x in summ.index])
        write_table(
            "generated_step31_modality.tex",
            "Input-modality comparison for GPT-5.5 under the \\texttt{large} representation.",
            "tab:generated_step31_modality",
            [
                ("modality", "Modality", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
                ("max_drawdown_mean_%", "Mean max DD (\\%)", 2),
                ("zero_pnl_n", "Zero PnL", 0),
            ],
            records_from_summary(summ, "modality"),
        )

    step32 = tr[
        (tr["experiment"] == "step3_2")
        & (tr["model"] == GPT55_RAW)
        & (tr["cutoff_group"] == "Post-cutoff")
    ]
    if not step32.empty:
        summ = step32.groupby("prompt_variant").apply(summarize, include_groups=False)
        summ = summ.reindex([x for x in ["SMC-augmented", "Baseline"] if x in summ.index])
        write_table(
            "generated_step32_prompt_postcutoff_gpt55.tex",
            "Prompt-style comparison for GPT-5.5 post-cutoff metric rows. SMC-augmented and Baseline are the observed prompt-condition labels.",
            "tab:generated_step32_prompt_postcutoff_gpt55",
            [
                ("prompt_variant", "Prompt", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
                ("pnl_drawdown_ratio", "PnL/DD", 3),
                ("zero_pnl_n", "Zero PnL", 0),
            ],
            records_from_summary(summ, "prompt_variant"),
        )

    step32_gpt_all = tr[(tr["experiment"] == "step3_2") & (tr["model"] == GPT55_RAW)]
    if not step32_gpt_all.empty:
        summ = step32_gpt_all.groupby("prompt_variant").apply(summarize, include_groups=False)
        summ = summ.reindex([x for x in ["SMC-augmented", "Baseline"] if x in summ.index])
        write_table(
            "generated_step32_prompt_all_gpt55.tex",
            "Prompt-style comparison for all GPT-5.5 metric rows, before applying the post-cutoff filter.",
            "tab:generated_step32_prompt_all_gpt55",
            [
                ("prompt_variant", "Prompt", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
                ("zero_pnl_n", "Zero PnL", 0),
            ],
            records_from_summary(summ, "prompt_variant"),
        )

        rows = []
        for (cutoff, prompt), group in step32_gpt_all.groupby(["cutoff_group", "prompt_variant"]):
            s = summarize(group)
            rows.append(
                {
                    "cutoff_group": cutoff,
                    "prompt_variant": prompt,
                    "n": int(s["n"]),
                    "winrate_%": s["winrate_%"],
                    "trade_pnl_mean_%": s["trade_pnl_mean_%"],
                    "account_pnl_sum_%": s["account_pnl_sum_%"],
                    "profit_factor": s["profit_factor"],
                }
            )
        write_table(
            "generated_step32_prompt_cutoff_gpt55.tex",
            "GPT-5.5 prompt performance split by model-specific cutoff group.",
            "tab:generated_step32_prompt_cutoff_gpt55",
            [
                ("cutoff_group", "Cutoff group", 0),
                ("prompt_variant", "Prompt", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
            ],
            sorted(rows, key=lambda r: (r["cutoff_group"], r["prompt_variant"])),
        )

    step32_resp = df[(df["experiment"] == "step3_2") & (df["model"] == GPT55_RAW)].copy()
    if not step32_resp.empty and "response_word_count" in step32_resp.columns:
        rows = []
        for prompt, group in step32_resp.groupby("prompt_variant"):
            valid = group[group["response_word_count"].notna()]
            rows.append(
                {
                    "prompt_variant": prompt,
                    "n": len(valid),
                    "words_mean": valid["response_word_count"].mean(),
                    "smc_terms_mean": valid["response_smc_terms"].mean(),
                    "indicator_terms_mean": valid["response_indicator_terms"].mean(),
                    "smc_mention_%": valid["response_mentions_smc"].mean() * 100,
                    "indicator_mention_%": valid["response_mentions_indicator"].mean() * 100,
                }
            )
        write_table(
            "generated_step32_prompt_language_gpt55.tex",
            "GPT-5.5 response-language markers by prompt condition. Counts are lexical markers in archived model responses, not reconstructed system-prompt text.",
            "tab:generated_step32_prompt_language_gpt55",
            [
                ("prompt_variant", "Prompt", 0),
                ("n", "Responses", 0),
                ("words_mean", "Words mean", 1),
                ("smc_terms_mean", "SMC terms mean", 2),
                ("indicator_terms_mean", "Indicator terms mean", 2),
                ("smc_mention_%", "Any SMC term (\\%)", 1),
                ("indicator_mention_%", "Any indicator term (\\%)", 1),
            ],
            sorted(rows, key=lambda r: r["prompt_variant"]),
        )

    step5 = tr[tr["experiment"] == "step5"]
    if not step5.empty:
        rows = []
        for (model, cutoff), group in step5.groupby(["model_label", "cutoff_group"]):
            s = summarize(group)
            known = bool(group["cutoff_known"].iloc[0])
            rows.append(
                {
                    "model_label": model,
                    "cutoff_group": cutoff + ("" if known else " (unknown cutoff)"),
                    "n": int(s["n"]),
                    "winrate_%": s["winrate_%"],
                    "trade_pnl_mean_%": s["trade_pnl_mean_%"],
                    "account_pnl_sum_%": s["account_pnl_sum_%"],
                    "profit_factor": s["profit_factor"],
                }
            )
        write_table(
            "generated_step5_cutoff_model.tex",
            "Temporal robustness performance by model and model-specific cutoff group. Models with unknown cutoffs are labelled explicitly.",
            "tab:generated_step5_cutoff_model",
            [
                ("model_label", "Model", 0),
                ("cutoff_group", "Cutoff group", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
            ],
            sorted(rows, key=lambda r: (r["model_label"], r["cutoff_group"])),
        )

        year_rows = []
        step5_year = step5.copy()
        step5_year["case_year"] = step5_year["date"].dt.year
        for (model, year), group in step5_year.groupby(["model_label", "case_year"]):
            s = summarize(group)
            year_rows.append(
                {
                    "model_label": model,
                    "year": int(year),
                    "n": int(s["n"]),
                    "winrate_%": s["winrate_%"],
                    "trade_pnl_mean_%": s["trade_pnl_mean_%"],
                    "account_pnl_sum_%": s["account_pnl_sum_%"],
                    "profit_factor": s["profit_factor"],
                }
            )
        write_table(
            "generated_step5_year_model.tex",
            "Temporal robustness performance by calendar year and model. Calendar year is not identical to model-specific cutoff grouping.",
            "tab:generated_step5_year_model",
            [
                ("model_label", "Model", 0),
                ("year", "Year", 0),
                ("n", "n", 0),
                ("winrate_%", "Win (\\%)", 1),
                ("trade_pnl_mean_%", "Net trade PnL mean (\\%)", 2),
                ("account_pnl_sum_%", "Net account PnL sum (\\%)", 2),
                ("profit_factor", "PF", 2),
            ],
            sorted(year_rows, key=lambda r: (r["model_label"], r["year"])),
        )

    comparison_rows = []

    def add_comparison(label: str, a_label: str, a: pd.Series, b_label: str, b: pd.Series) -> None:
        if len(pd.to_numeric(a, errors="coerce").dropna()) and len(pd.to_numeric(b, errors="coerce").dropna()):
            comparison_rows.append(compare_groups(label, a_label, a, b_label, b))

    step31_metric = tr[tr["experiment"] == "step3_1"]
    if not step31_metric.empty:
        by_mod = {
            key: group["m_trade_pnl_percentage"]
            for key, group in step31_metric.groupby("modality")
        }
        if "Hybrid" in by_mod and "Textual" in by_mod:
            add_comparison("Modality ablation", "Hybrid", by_mod["Hybrid"], "Textual", by_mod["Textual"])
        if "Hybrid" in by_mod and "Visual" in by_mod:
            add_comparison("Modality ablation", "Hybrid", by_mod["Hybrid"], "Visual", by_mod["Visual"])
        if "Visual" in by_mod and "Textual" in by_mod:
            add_comparison("Modality ablation", "Visual", by_mod["Visual"], "Textual", by_mod["Textual"])

    step32_post = tr[
        (tr["experiment"] == "step3_2")
        & (tr["model"] == GPT55_RAW)
        & (tr["cutoff_group"] == "Post-cutoff")
    ]
    if not step32_post.empty:
        by_prompt = {
            key: group["m_trade_pnl_percentage"]
            for key, group in step32_post.groupby("prompt_variant")
        }
        if "SMC-augmented" in by_prompt and "Baseline" in by_prompt:
            add_comparison("Prompt style, post-cutoff", "SMC-augmented", by_prompt["SMC-augmented"], "Baseline", by_prompt["Baseline"])

    step32_all_cmp = tr[(tr["experiment"] == "step3_2") & (tr["model"] == GPT55_RAW)]
    if not step32_all_cmp.empty:
        by_prompt = {
            key: group["m_trade_pnl_percentage"]
            for key, group in step32_all_cmp.groupby("prompt_variant")
        }
        if "SMC-augmented" in by_prompt and "Baseline" in by_prompt:
            add_comparison("Prompt style, all dates", "SMC-augmented", by_prompt["SMC-augmented"], "Baseline", by_prompt["Baseline"])

    step5_known = tr[(tr["experiment"] == "step5") & (tr["cutoff_known"] == True)]
    for model in [GPT55_RAW, CLAUDE_OPUS_48_RAW]:
        g = step5_known[step5_known["model"] == model]
        if not g.empty:
            after = g[g["cutoff_group"] == "Post-cutoff"]["m_trade_pnl_percentage"]
            before = g[g["cutoff_group"] == "Pre-cutoff"]["m_trade_pnl_percentage"]
            add_comparison(f"Temporal robustness, {label_model(model)}", "Post", after, "Pre", before)

    step2_metric = tr[tr["experiment"] == "step2_1"]
    if not step2_metric.empty:
        by_detail = {
            key: group["m_trade_pnl_percentage"]
            for key, group in step2_metric.groupby("detail")
        }
        if "large" in by_detail and "ohlcv" in by_detail:
            add_comparison("Pooled representation", "large", by_detail["large"], "ohlcv", by_detail["ohlcv"])
        if "small" in by_detail and "ohlcv" in by_detail:
            add_comparison("Pooled representation", "small", by_detail["small"], "ohlcv", by_detail["ohlcv"])
        if "large" in by_detail and "small" in by_detail:
            add_comparison("Pooled representation", "large", by_detail["large"], "small", by_detail["small"])

        gpt_post = step2_metric[(step2_metric["model"] == GPT55_RAW) & (step2_metric["cutoff_group"] == "Post-cutoff")]
        by_detail_gpt = {
            key: group["m_trade_pnl_percentage"]
            for key, group in gpt_post.groupby("detail")
        }
        if "small" in by_detail_gpt and "large" in by_detail_gpt:
            add_comparison("GPT-5.5 post-cutoff representation", "small", by_detail_gpt["small"], "large", by_detail_gpt["large"])
        if "small" in by_detail_gpt and "ohlcv" in by_detail_gpt:
            add_comparison("GPT-5.5 post-cutoff representation", "small", by_detail_gpt["small"], "ohlcv", by_detail_gpt["ohlcv"])

        ohlcv = step2_metric[step2_metric["detail"] == "ohlcv"]
        by_model = {
            key: group["m_trade_pnl_percentage"]
            for key, group in ohlcv.groupby("model")
        }
        if GPT54_RAW in by_model and GPT55_RAW in by_model:
            add_comparison("OHLCV model contrast", "GPT-5.4", by_model[GPT54_RAW], "GPT-5.5", by_model[GPT55_RAW])
        if QWEN_35_RAW in by_model and GPT55_RAW in by_model:
            add_comparison("OHLCV model contrast", "Qwen 3.5", by_model[QWEN_35_RAW], "GPT-5.5", by_model[GPT55_RAW])

    step22_post = tr[
        (tr["experiment"] == "step2_2_1")
        & (tr["model"] == GPT55_RAW)
        & (tr["cutoff_group"] == "Post-cutoff")
    ]
    if not step22_post.empty:
        by_setup = {
            key: group["m_trade_pnl_percentage"]
            for key, group in step22_post.groupby("setup")
        }
        mr = "setup_C_mean_reversion"
        br = "setup_B_breakout"
        tp = "setup_A_trend_pullback"
        if mr in by_setup and br in by_setup:
            add_comparison("GPT-5.5 post-cutoff setup", "mean reversion", by_setup[mr], "breakout", by_setup[br])
        if mr in by_setup and tp in by_setup:
            add_comparison("GPT-5.5 post-cutoff setup", "mean reversion", by_setup[mr], "trend pullback", by_setup[tp])

    if comparison_rows:
        write_table(
            "generated_statistical_comparisons.tex",
            "Exploratory statistical comparisons on net trade PnL percentage. CI is a bootstrap 95 percent interval for Group A minus Group B; p-values are unadjusted.",
            "tab:generated_statistical_comparisons",
            [
                ("comparison", "Comparison", 0),
                ("group_a", "A", 0),
                ("group_b", "B", 0),
                ("n_a", "n A", 0),
                ("n_b", "n B", 0),
                ("mean_a", "Mean A", 2),
                ("mean_b", "Mean B", 2),
                ("mean_diff", "Diff", 2),
                ("ci_low", "CI low", 2),
                ("ci_high", "CI high", 2),
                ("cohen_d", "d", 2),
                ("welch_p", "Welch p", 4),
                ("mannwhitney_p", "MW p", 4),
            ],
            comparison_rows,
        )


def write_fee_model_summary(df: pd.DataFrame) -> None:
    tr = trades(df)
    if tr.empty:
        return
    fees_paid = pd.to_numeric(tr.get("m_fees_paid", pd.Series(dtype=float)), errors="coerce").fillna(0)
    trading_fees = pd.to_numeric(tr.get("m_trading_fees_paid", pd.Series(dtype=float)), errors="coerce").fillna(0)
    funding_paid = pd.to_numeric(tr.get("m_funding_paid", pd.Series(dtype=float)), errors="coerce").fillna(0)
    funding_received = pd.to_numeric(tr.get("m_funding_received", pd.Series(dtype=float)), errors="coerce").fillna(0)
    funding_settlements = pd.to_numeric(
        tr.get("m_funding_settlements_count", pd.Series(dtype=float)),
        errors="coerce",
    ).fillna(0)
    net_account = pd.to_numeric(tr["m_account_pnl_percentage"], errors="coerce").fillna(0)
    gross_account = pd.to_numeric(
        tr.get("m_gross_account_pnl_percentage", tr["m_account_pnl_percentage"]),
        errors="coerce",
    ).fillna(0)
    net_execution_cost = pd.to_numeric(
        tr.get("m_net_execution_cost", gross_account - net_account),
        errors="coerce",
    ).fillna(gross_account - net_account)
    fee_models = tr.get("m_fee_model", pd.Series("", index=tr.index)).dropna()
    rows = [
        {
            "metric_rows": len(tr),
            "fee_metric_rows": int(tr.get("has_fee_metrics", pd.Series(False, index=tr.index)).fillna(False).sum()),
            "fee_model": fee_models.mode().iloc[0] if not fee_models.empty else "",
            "funding_rows": int((funding_settlements > 0).sum()),
            "trading_fees_sum": trading_fees.sum(),
            "funding_paid_sum": funding_paid.sum(),
            "funding_received_sum": funding_received.sum(),
            "fees_paid_sum": fees_paid.sum(),
            "net_execution_cost_sum": net_execution_cost.sum(),
            "gross_account_sum_%": gross_account.sum(),
            "net_account_sum_%": net_account.sum(),
            "execution_delta_sum_%": (net_account - gross_account).sum(),
        }
    ]
    pd.DataFrame(rows).to_csv(DATA_DIR / "fee_model_summary.csv", index=False)
    write_table(
        "generated_fee_model_summary.tex",
        "Execution-cost audit for metric-backed backtests. Trading fees use KuCoin contract maker/taker rates and funding uses historical settlement rows; gross fields are retained from the original archived metrics.",
        "tab:generated_fee_model_summary",
        [
            ("metric_rows", "Metric rows", 0),
            ("fee_metric_rows", "Fee rows", 0),
            ("funding_rows", "Funding rows", 0),
            ("trading_fees_sum", "Trading fees", 2),
            ("funding_paid_sum", "Funding paid", 2),
            ("funding_received_sum", "Funding received", 2),
            ("net_execution_cost_sum", "Net exec. cost", 2),
            ("gross_account_sum_%", "Gross acc. sum (\\%)", 2),
            ("net_account_sum_%", "Net acc. sum (\\%)", 2),
            ("execution_delta_sum_%", "Exec. delta (\\%)", 2),
        ],
        rows,
        resize=True,
    )


def make_figures(df: pd.DataFrame) -> None:
    tr = trades(df)
    plt.style.use("default")

    status = (
        df.groupby(["experiment_label", "status"])
        .size()
        .unstack(fill_value=0)
        .reindex(columns=[x for x in STATUS_ORDER if x in df["status"].unique()], fill_value=0)
    )
    if not status.empty:
        ax = status.plot(kind="bar", stacked=True, figsize=(11, 5), color=["#2b8cbe", "#fdae61", "#d7191c"])
        ax.set_ylabel("Run count")
        ax.set_xlabel("")
        ax.set_title("Run-status inventory")
        ax.legend(title="Status")
        plt.xticks(rotation=30, ha="right")
        plt.tight_layout()
        plt.savefig(FIGURE_DIR / "generated_status_by_step.png", dpi=200)
        plt.close()

    step1 = df[(df["experiment"] == "step1") & (df["model"] == GPT55_RAW)].copy()
    if not step1.empty:
        step1["direction_for_consensus"] = step1["signal_direction"].fillna(step1["status"].str.upper())
        rows = []
        for (testcase, detail), group in step1.groupby(["testcase", "detail"]):
            counts = Counter(group["direction_for_consensus"])
            majority_n = counts.most_common(1)[0][1]
            rows.append({"testcase": testcase, "detail": detail, "consensus": majority_n / len(group) * 100})
        pivot = pd.DataFrame(rows).pivot(index="testcase", columns="detail", values="consensus")
        pivot = pivot.reindex(columns=[x for x in ["ohlcv", "small", "large"] if x in pivot.columns])
        fig, ax = plt.subplots(figsize=(8, max(3, len(pivot) * 0.45)))
        im = ax.imshow(pivot.values, aspect="auto", vmin=0, vmax=100, cmap="viridis")
        ax.set_xticks(range(len(pivot.columns)), pivot.columns)
        ax.set_yticks(range(len(pivot.index)), pivot.index)
        ax.set_title("GPT-5.5 majority-direction consensus")
        for i in range(pivot.shape[0]):
            for j in range(pivot.shape[1]):
                value = pivot.iloc[i, j]
                if pd.notna(value):
                    ax.text(j, i, f"{value:.1f}", ha="center", va="center", color="white" if value < 75 else "black")
        fig.colorbar(im, ax=ax, label="Consensus (%)")
        plt.tight_layout()
        plt.savefig(FIGURE_DIR / "generated_step1_consensus.png", dpi=200)
        plt.close()

    step2 = tr[tr["experiment"] == "step2_1"]
    if not step2.empty:
        matrix = (
            step2.groupby(["model_label", "detail"])["m_trade_pnl_percentage"]
            .mean()
            .unstack()
            .reindex(columns=[x for x in ["ohlcv", "small", "large"] if x in step2["detail"].unique()])
        )
        matrix = matrix.sort_index()
        fig, ax = plt.subplots(figsize=(8.5, max(3.5, len(matrix) * 0.42)))
        im = ax.imshow(matrix.values, aspect="auto", cmap="RdYlGn")
        ax.set_xticks(range(len(matrix.columns)), matrix.columns)
        ax.set_yticks(range(len(matrix.index)), matrix.index)
        ax.set_title("Mean net trade PnL by model and representation")
        for i in range(matrix.shape[0]):
            for j in range(matrix.shape[1]):
                value = matrix.iloc[i, j]
                if pd.notna(value):
                    ax.text(j, i, f"{value:.1f}", ha="center", va="center", fontsize=8)
        fig.colorbar(im, ax=ax, label="Mean net trade PnL (%)")
        plt.tight_layout()
        plt.savefig(FIGURE_DIR / "generated_step2_model_detail_heatmap.png", dpi=200)
        plt.close()

    step2_all = df[df["experiment"] == "step2_1"]
    if not step2_all.empty:
        status_model = (
            step2_all.groupby(["model_label", "status"])
            .size()
            .unstack(fill_value=0)
            .reindex(columns=[x for x in STATUS_ORDER if x in step2_all["status"].unique()], fill_value=0)
        )
        fig, ax = plt.subplots(figsize=(9, 4.8))
        status_model.plot(kind="bar", stacked=True, ax=ax, color=["#2b8cbe", "#fdae61", "#d7191c"])
        ax.set_ylabel("Run count")
        ax.set_xlabel("")
        ax.set_title("Run status by model")
        ax.legend(title="Status")
        plt.xticks(rotation=25, ha="right")
        plt.tight_layout()
        plt.savefig(FIGURE_DIR / "generated_step2_status_by_model.png", dpi=200)
        plt.close()

    step31 = tr[tr["experiment"] == "step3_1"]
    if not step31.empty:
        summ = step31.groupby("modality").apply(summarize, include_groups=False)
        summ = summ.reindex([x for x in ["Textual", "Visual", "Hybrid"] if x in summ.index])
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.bar(summ.index, summ["trade_pnl_mean_%"], color=["#b2182b", "#fdae61", "#2166ac"][: len(summ)])
        ax.axhline(0, color="black", linewidth=0.8)
        ax.set_ylabel("Mean net trade PnL (%)")
        ax.set_title("Input-modality comparison")
        for i, value in enumerate(summ["trade_pnl_mean_%"]):
            ax.text(i, value, f"{value:.1f}", ha="center", va="bottom" if value >= 0 else "top")
        plt.tight_layout()
        plt.savefig(FIGURE_DIR / "generated_step31_modality_pnl.png", dpi=200)
        plt.close()

    step32 = tr[(tr["experiment"] == "step3_2") & (tr["model"] == GPT55_RAW)]
    if not step32.empty:
        labels = [x for x in ["SMC-augmented", "Baseline"] if x in step32["prompt_variant"].unique()]
        data = [step32[step32["prompt_variant"] == label]["m_trade_pnl_percentage"].dropna().values for label in labels]
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.boxplot(data, tick_labels=labels, showfliers=False)
        ax.axhline(0, color="black", linewidth=0.8)
        ax.set_ylabel("Net trade PnL (%)")
        ax.set_title("GPT-5.5 prompt-condition PnL distribution")
        plt.tight_layout()
        plt.savefig(FIGURE_DIR / "generated_step32_prompt_boxplot.png", dpi=200)
        plt.close()

    step32_resp = df[(df["experiment"] == "step3_2") & (df["model"] == GPT55_RAW)]
    if not step32_resp.empty and "response_smc_terms" in step32_resp.columns:
        lang = step32_resp.groupby("prompt_variant")[["response_smc_terms", "response_indicator_terms"]].mean()
        lang = lang.reindex([x for x in ["SMC-augmented", "Baseline"] if x in lang.index])
        fig, ax = plt.subplots(figsize=(7, 4))
        lang.rename(columns={"response_smc_terms": "SMC terms", "response_indicator_terms": "Indicator terms"}).plot(
            kind="bar", ax=ax, color=["#2166ac", "#b2182b"]
        )
        ax.set_ylabel("Mean lexical term count")
        ax.set_xlabel("")
        ax.set_title("GPT-5.5 response-language markers")
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig(FIGURE_DIR / "generated_step32_prompt_language.png", dpi=200)
        plt.close()

    step5 = tr[tr["experiment"] == "step5"]
    if not step5.empty:
        summ = step5.groupby(["model_label", "cutoff_group"]).apply(summarize, include_groups=False).reset_index()
        fig, ax = plt.subplots(figsize=(8.5, 4.5))
        models = list(summ["model_label"].drop_duplicates())
        width = 0.35
        x = range(len(models))
        for idx, group_name in enumerate(["Pre-cutoff", "Post-cutoff"]):
            vals = []
            for model in models:
                row = summ[(summ["model_label"] == model) & (summ["cutoff_group"] == group_name)]
                vals.append(row["trade_pnl_mean_%"].iloc[0] if not row.empty else math.nan)
            pos = [v + (idx - 0.5) * width for v in x]
            ax.bar(pos, vals, width=width, label=group_name)
        ax.axhline(0, color="black", linewidth=0.8)
        ax.set_xticks(list(x), models, rotation=20, ha="right")
        ax.set_ylabel("Mean net trade PnL (%)")
        ax.set_title("Temporal robustness by cutoff group")
        ax.legend()
        plt.tight_layout()
        plt.savefig(FIGURE_DIR / "generated_step5_cutoff_model_pnl.png", dpi=200)
        plt.close()


def write_csvs(df: pd.DataFrame) -> None:
    dataframe_for_export(df).to_csv(DATA_DIR / "all_generated_runs.csv", index=False)
    dataframe_for_export(trades(df)).to_csv(DATA_DIR / "all_generated_metric_rows.csv", index=False)
    inventory = []
    for experiment in EXPERIMENT_LABELS:
        g = df[df["experiment"] == experiment]
        if g.empty:
            continue
        inventory.append(
            {
                "experiment": experiment,
                "label": EXPERIMENT_LABELS[experiment],
                "attempts": len(g),
                "unique_cases": g["testcase"].nunique(),
                "models": g["model"].nunique(),
                "details": ",".join(sorted(g["detail"].dropna().unique())),
                "metrics": int(g["has_metrics"].sum()),
                "fee_metrics": int(g["has_fee_metrics"].sum()) if "has_fee_metrics" in g else 0,
                "signals": int((g["status"] == "signal").sum()),
                "no_signal": int((g["status"] == "no_signal").sum()),
                "error": int((g["status"] == "error").sum()),
            }
        )
    pd.DataFrame(inventory).to_csv(DATA_DIR / "experiment_inventory.csv", index=False)


def main() -> None:
    ensure_dirs()
    df = collect_runs()
    write_csvs(df)
    write_inventory(df)
    write_step_tables(df)
    write_fee_model_summary(df)
    make_figures(df)
    from generate_case_study_artifacts import main as generate_case_study_artifacts

    generate_case_study_artifacts()
    print(f"Generated {len(df)} run rows from {EXPERIMENT_ROOT}")
    print(f"Wrote tables to {TABLE_DIR}")
    print(f"Wrote figures to {FIGURE_DIR}")
    print(f"Wrote audit CSVs to {DATA_DIR}")


if __name__ == "__main__":
    main()

