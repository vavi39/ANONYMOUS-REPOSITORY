# Online mixed-manna finite-state research note

## Contents

- `main.pdf`, `main.tex`: journal-style research-note manuscript and LaTeX source.
- `references.bib`: BibTeX entries for the cited literature.
- `conference/main_iwoca.pdf`, `conference/main_iwoca.tex`: anonymous LNCS-format conference version prepared against the IWOCA 2027 call.
- `mixed_manna_solver_audited.py`: exact-state dynamic-programming solver.
- `bruteforce_reference.py`: separate labelled-state reference solver; it does not use the primary solver's state slacks, symmetry sorting, sink compression, or pruning.
- `experiments.py`: enumerates the finite profile families and writes the CSV/JSON result files.
- `test_solver.py`: automated tests.
- `results/`: machine-readable results, logs, profile-level outcomes, and test output.
- `run_all.sh`: reruns the tests and experiment sweep.

## Scope of the mathematical model

The manuscript studies deterministic online allocation against an adaptive adversary, with:

- ternary additive valuations in `{-1, 0, +1}`;
- exact, known per-agent goods and chores totals;
- immediate and irrevocable allocation;
- every item eligible for every agent; and
- simultaneous PROP1 for mixed manna, goods, and chores.

It does **not** establish results for real-valued item magnitudes, eligibility constraints, prediction error, or randomized allocation. Those are not silently inferred from the present computation.

## Reproduce the computations

Requires Python 3.10 or later. The computations use only the Python standard library; no external Python packages are required.

From this directory run:

```bash
python -m unittest -v test_solver.py
python experiments.py
```

Or run both with:

```bash
bash run_all.sh
```

The experiment script overwrites the profile-level CSV and JSON/log summaries in `results/`.

## Reported finite results

The current run used Python 3.13.5 on 64-bit Linux.

- 219 profiles for one to three agents, each agent's goods and chores totals in `{0,1,2}`: all returned winning; all 219 agreed with the independent labelled-state reference.
- 35 four-agent profiles, each agent's goods and chores totals in `{0,1}`: all returned winning; all 35 agreed with the independent labelled-state reference.
- 495 four-agent profiles up to agent relabelling, each agent's goods and chores totals in `{0,1,2}`: all returned winning; pruned and unpruned canonical-state dynamic programs agreed on all 495.
- Six selected four-agent profiles from the preceding 495-profile family were also checked with the independent labelled-state reference; zero disagreements.
- Across the main cross-checks: zero mismatches.
- In the 495-profile census: 160,994 canonical states visited, 2,752,695 adversarial valuation vectors examined, 3,149,468 allocation transitions examined, and 4,193 potential-prune events. Maximum states in one profile: 9,199. The measured run time is environment-dependent (21.76 seconds in the latest recorded run).
- Six automated unit tests pass.

These are exact finite computations for the stated profile ranges. They do not prove a universal four-agent theorem. The 495 profiles form a bounded census of totals, not a proof for arbitrary totals or arbitrary real-valued valuations.

## Compile the manuscripts

The PDFs were compiled using LaTeX / `latexmk`.

Journal-style source:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

IWOCA LNCS source (requires Springer `llncs` class):

```bash
cd conference
latexmk -pdf -interaction=nonstopmode -halt-on-error main_iwoca.tex
```

## Important submission checks

1. Replace `Anonymous Author(s)` or maintain double-blind anonymity as required by the chosen venue.
2. Complete the AI Use Statement with the exact Claude model/version used. The exact model identifier was not present in the project record and is therefore not guessed here.
3. Independently verify every cited source and theorem against the final versions of the papers.
4. Have a specialist in online fair division / algorithmic game theory check the mathematical definitions and proofs.
5. The present paper is a reproducible bounded-instance research note. It does not resolve the unrestricted four-agent problem. A venue may find the result too incremental without a stronger theorem or structural insight.
6. Do not submit the same manuscript simultaneously to IWOCA and a journal.
