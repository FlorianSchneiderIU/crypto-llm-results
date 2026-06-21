"""Compatibility wrapper for regenerated paper figures.

The scatter plot is now produced by generate_experiment_artifacts.py from raw
metrics.json files rather than from hard-coded model summaries.
"""

from generate_experiment_artifacts import main


if __name__ == "__main__":
    main()
