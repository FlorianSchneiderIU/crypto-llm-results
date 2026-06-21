"""Compatibility wrapper for the data-driven artifact generator.

The previous version of this file used hand-entered values and random samples.
For paper reproducibility, all figures and tables are now generated from the raw
experiment result folders by generate_experiment_artifacts.py.
"""

from generate_experiment_artifacts import main


if __name__ == "__main__":
    main()
