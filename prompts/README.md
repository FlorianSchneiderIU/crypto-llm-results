# Prompts

The exact prompt texts used in the study.

- **`system_prompt.txt`** — the general system prompt shared by *every* experiment
  (all representation, modality, setup, temporal, and prompt-style conditions).
- **`smc_ict_extension.txt`** — the Smart Money Concept / ICT extension.

The two prompt-style conditions are defined by these files:

| Condition | Prompt |
|-----------|--------|
| **SMC-augmented** (narrow / "enger") | `system_prompt.txt` + `smc_ict_extension.txt` |
| **Baseline** (wide / "weiter") | `system_prompt.txt` only |

The conditions differ only by the presence of the SMC/ICT extension, so the
prompt-style comparison is a clean, reproducible SMC-presence manipulation.

The per-condition / per-case market data was appended to the system prompt at
run time; the resulting model outputs are archived under `../data/experiments/`.
