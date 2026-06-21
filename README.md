# crypto-llm-results

Archived results and reproducibility artifacts for the paper
**"Using LLMs for Cryptocurrency Trade Signal Generation."**

This repository contains the **fixed result artifacts** of the study (the model
outputs and the computed backtest metrics) together with the **analysis code and
notebooks** that turn those artifacts into the tables and figures reported in the
paper. It deliberately does **not** contain the trading system itself: the
prompt-construction, LLM-calling, signal-parsing, and backtesting engine are out
of scope here. Everything in `scripts/` and `notebooks/` operates purely on the
fixed artifacts in `data/`.

## Repository layout

```
prompts/            The exact prompt texts (general system prompt + SMC/ICT extension)
data/
  experiments/      Per-run archived artifacts (the experiment outputs)
  derived/          Aggregated CSVs derived from the per-run artifacts
scripts/            Analysis code that reads data/ and writes tables/ + figures/
notebooks/          The original per-step analysis notebooks
tables/             Generated LaTeX tables used in the paper
figures/            Generated figures used in the paper
```

### `prompts/` — exact prompt texts

`system_prompt.txt` is the general system prompt shared by all experiments;
`smc_ict_extension.txt` is the Smart Money Concept / ICT extension. The two
prompt-style conditions are **SMC-augmented** (`system_prompt.txt` +
`smc_ict_extension.txt`) and **Baseline** (`system_prompt.txt` only); they differ
only by the presence of the extension. See `prompts/README.md`.

### `data/experiments/` — per-run artifacts

One folder per evaluated model--case--condition run. Each run leaf may contain:

| File | Meaning |
|------|---------|
| `signal.txt` | The parsed structured trade signal the model produced |
| `response.md` | The model's full response, including its reasoning |
| `metrics.json` | Gross backtest metrics (before execution costs) |
| `metrics_fee.json` | Net metrics after KuCoin maker/taker fees and historical funding |
| `events_fee.txt` | The backtester's executed event log (entries, targets, funding, stop loss) |
| `feedback_history.json` | The validation-feedback retry history |
| `no_signal.txt` / `error.txt` | Recorded abstentions / errors |
| `metadata.json` | Case metadata (symbol, timeframe, target timestamp) |

The top-level folders are the experiment families (folder names retain the
original "Schritt" = "step" numbering):

| Folder | Experiment family |
|--------|-------------------|
| `1_Schritt_1/` | Repeated-decision consistency |
| `2_Schritt_2.1/` | Representation / model benchmark (the 100 random cases) |
| `3.1_Schritt_2.2.1/` | Setup-conditioned cases |
| `4_Schritt_3/` | Modality (textual / visual / hybrid) and prompt-style experiments |
| `6_Schritt_5/` | Temporal robustness (knowledge-cutoff) |

### `data/derived/` — aggregated tables

CSVs computed from the per-run artifacts, sufficient on their own to reproduce
every aggregate result table:

- `all_generated_runs.csv` — one row per run (status, parsed signal fields,
  net/gross metrics, response language markers, cutoff group, ...).
- `all_generated_metric_rows.csv` — one row per metric-backed (backtested) run.
- `feedback_history_*.csv` — validation-feedback usage and score-change summaries.
- `baseline_step21_first_open_bracket.csv` — per-case outcomes of the deterministic
  non-LLM bracket baselines.
- `raw_result_file_manifest.csv`, `reproducibility_snapshot.json` — integrity manifest
  and the build snapshot (commit hashes, manifest SHA-256).
- `step22_setup_*.csv`, `case_study_10_xrp_selected_runs.csv` — setup labels and the
  worked case-study selection.

## Reproducing the tables and figures

```bash
pip install -r requirements.txt
python scripts/generate_experiment_artifacts.py          # main result tables + figures
python scripts/generate_feedback_history_artifacts.py    # validation-feedback tables + figure
python scripts/generate_methodology_diagrams.py          # schematic diagrams
```

Outputs are written into `tables/` and `figures/`. The scripts above read only the
fixed artifacts in `data/`; they do not call any exchange or model API.

## Setup scanner (`scripts/setup_scanner.py`)

The setup-conditioned cases (`data/experiments/3.1_Schritt_2.2.1/`) were selected
and labelled by a deterministic scanner, released here in full. Unlike the analysis
scripts, it fetches **live** KuCoin OHLCV via `ccxt` and applies fixed
context→location→trigger rules for the three classes — `setup_A` (trend pullback),
`setup_B` (breakout), `setup_C` (mean reversion), each long/short — to reproduce the
labels. The exact rules and thresholds are documented in the paper appendix.

```bash
python scripts/setup_scanner.py --pairs BTC/USDT ETH/USDT DOGE/USDT XRP/USDT \
    --timeframes 4h --start <unix_start> --end <unix_end>
```

It requires `ccxt` and `TA-Lib` (see `requirements.txt`; TA-Lib needs its C library
installed first). The scanning/labelling logic is self-contained; the optional
`--create-test-cases` step materialises prompts/charts via the project's private
test-case tooling, which is **not** part of this repository (the import is lazy, so
scanning and label reproduction work without it).

## What cannot be regenerated here (and why)

The deterministic non-LLM **baselines** and the worked **case-study backtest
figure** were produced by the separate backtesting engine (which replays market
data through the execution-cost model). That engine is not part of this
repository. Their results are therefore included as **fixed artifacts**: the
baseline outcomes in `data/derived/baseline_step21_first_open_bracket.csv` and the
corresponding `tables/generated_baselines.tex`, and the case-study figure under
`figures/`. They can be inspected and re-aggregated, but not re-simulated from
this repository alone.

## License

See [LICENSE](LICENSE).
