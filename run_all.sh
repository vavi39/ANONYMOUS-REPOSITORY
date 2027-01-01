#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p results
python -m unittest -v test_solver.py 2>&1 | tee results/unit_test_output.txt
python experiments.py 2>&1 | tee results/experiment_stdout_rerun.txt
