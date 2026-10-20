# Copilot instructions for CS383-Project-FallTerm26

## Project overview

This repository is a lightweight Python data-analysis project for a left-handedness dataset. The main code is a standalone script at `Left_Handed_Dataset_DRAFT.py`, and the actual data files live in the `data/` directory as CSVs such as `1_left_total.csv`, `2_left_total_sex.csv`, and related variants.

The project is not a package with multiple apps or modules. The main workflow is:

- install the Python dependencies from `requirements.txt`
- load one or more CSV files from `data/`
- analyze/visualize the data with pandas, numpy, matplotlib, seaborn, and scikit-learn
- iterate on the script locally to explore the dataset

## Build, test, and lint commands

There is no formal build system, test suite, or lint configuration in this repository.

Use these commands for the current project:

```bash
# install dependencies
python -m pip install -r requirements.txt

# run the analysis script
python Left_Handed_Dataset_DRAFT.py

# syntax-check Python files
python -m compileall .
```

There is no configured single-test runner or per-file pytest target in this repo. If you add tests later, prefer running them with the project’s configured test command, but for now the practical validation path is running the script or compiling the Python files.

## Architecture and data flow

The codebase is intentionally small and centered around a single data pipeline:

- `Left_Handed_Dataset_DRAFT.py` is the main entry point
- `data/` contains CSV datasets used as the source of truth
- the script reads data with pandas and performs exploratory analysis / plotting
- output is produced in the current working directory or through notebook-like interactive inspection, depending on the script contents

The important architectural constraint is that this repo is dataset-first, not app-first. Most work will involve reading CSVs in `data/` and adjusting the analysis logic in the script rather than wiring together multiple service layers.

## Key conventions and repo-specific patterns

- Paths are relative to the repository root unless the code explicitly uses `Path(__file__)`.
- Data files are expected under `data/`, not at the repository root.
- CSV filenames are numbered and dataset-specific (for example `1_left_total.csv`, `3_non_right.csv`, `9_mixed.csv`), so scripts often target a specific file or a small set of them.
- The project relies on a Python environment with the packages listed in `requirements.txt` rather than a custom project toolchain.
- There is no established package structure or source tree beyond the root-level script and the `data/` directory.
- When editing scripts that load files, prefer repository-relative paths such as `Path("data") / "1_left_total.csv"` instead of assuming a current working directory outside the repo.

## Practical guidance for future sessions

- Start by checking the exact CSV filename before writing data-loading code.
- Keep dataset access paths stable and explicit because the raw CSVs are not nested under a second folder.
- If a script fails with file-not-found errors, confirm whether the path is relative to the repo root or the script location.
- Treat this repository as a data exploration / notebook-like project rather than a web app or service.

## Notes for AI-assisted contributions

- Prefer minimal, direct edits to the script when investigating dataset issues.
- Preserve the current root-level layout unless the project clearly evolves into a larger structure.
- When adding new analysis logic, keep it compatible with the existing CSV-based workflow and dependency set in `requirements.txt`.
