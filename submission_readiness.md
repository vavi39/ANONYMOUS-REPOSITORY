# Submission-readiness assessment

## What is complete

A complete, self-contained research-note manuscript has been prepared in two layouts:

- `main.pdf` / `main.tex`: journal-style article layout.
- `conference/main_iwoca.pdf` / `conference/main_iwoca.tex`: anonymous Springer LNCS layout for consideration at IWOCA 2027.

The numerical work reported in the manuscript was rerun. Six unit tests pass. The profile census, CSV, JSON, experiment log, exact-state solver, labelled reference solver and reproduction instructions are included.

## What the paper actually establishes

The manuscript gives a finite-state formulation for deterministic online simultaneous PROP1 in ternary mixed-manna allocation with exact known goods and chores totals. It proves the state-transition, terminal-test, pruning, sink, symmetry and minimax-recursion properties for that restricted model. It reports an exhaustive finite census over the bounded totals profiles listed in `results/results_summary.json`.

The main computational observation is that all 495 four-agent profiles up to relabelling with each agent's goods and chores totals at most two are winning in this restricted ternary model. The computations do not establish a general four-agent theorem and do not cover real-valued valuations, eligibility restrictions, prediction uncertainty or randomized algorithms.

## Important novelty and acceptance risk

This is **not** a solution of the general four-agent open problem. The strongest result is an exact finite-state game formulation and a bounded computational census. Finite-state dynamic programming and exhaustive search are established techniques; a specialist reviewer may regard this contribution as insufficiently novel for a selective theory conference or journal unless a stronger structural theorem, improved bound, counterexample family or scalable mathematical insight is added.

The manuscript should therefore be treated as a complete research note and reproducibility package, not as a guaranteed publication-ready breakthrough. A domain specialist / supervisor should review the mathematics and novelty before submission.

## Conference option: IWOCA 2027

Official call: https://kam.mff.cuni.cz/conferences/iwoca27/cfp.html

- Conference: Prague, 21–25 June 2027.
- Abstract deadline: 8 February 2027, 23:59 AoE.
- Full-paper deadline: 15 February 2027, 23:59 AoE.
- Scope includes algorithmic game theory, combinatorial optimisation, experimental evaluation of algorithms, online and streaming algorithms, and parameterized/exact algorithms.
- Main paper limit: 12 pages in Springer LNCS format, title page included and references excluded; optional appendix is separate and clearly marked.
- Double-blind review.
- No simultaneous submission to another conference/workshop with proceedings or to a journal.
- An AI Use Statement before references must disclose the tool and exact version, including the LLM version, and how it was used.

The provided LNCS PDF is 12 pages total including references. The main content is within the stated page limit. It is formatted as an anonymous conference submission, but it is not guaranteed to satisfy the committee's novelty threshold.

**Outstanding before submission:** replace the AI-use placeholder with the precise Claude model/version, complete the authorship / conflict-of-interest information in EasyChair, and obtain independent research-supervisor review.

## Journal option: DMTCS

Official journal information: https://manager.episciences.org/dmtcs/page/about

DMTCS covers discrete mathematics and theoretical computer science. Its discrete-algorithms scope explicitly includes algorithmic game theory, combinatorial optimisation and online algorithms. It is diamond open access with no submission or publication fee.

However, the journal describes itself as highly selective and seeks innovative research. The current bounded census may not meet that standard on its own. DMTCS is a possible journal target only after a specialist confirms sufficient originality or the paper is strengthened with a nontrivial new result. DMTCS is an overlay journal, so authors must follow its repository/deposit requirements.

## Other timing note

AAMAS 2027 main-track submission closed on 8 October 2026, with notifications scheduled for 21 December 2026. It is not an available new-submission option on 1 January 2027.

## Submission sequencing

Choose one route at a time. IWOCA 2027 prohibits concurrent submission to a journal or another proceedings conference. If the paper is submitted to IWOCA, do not submit the same work to DMTCS while the IWOCA review is active. If you first submit to a journal, check that journal's policy before any later conference version.

## Final author checklist

- [ ] Confirm the final authors and affiliations; do not list an AI system as an author.
- [ ] Independently rerun `bash run_all.sh` in a clean environment.
- [ ] Have an expert verify the proof assumptions and exact relationship to the primary fair-division literature.
- [ ] Recheck every citation and theorem statement against the cited paper versions.
- [ ] Add a public code/data repository URL if desired by the venue; none has been created in this package.
- [ ] Replace the Claude model/version placeholder in the IWOCA AI Use Statement.
- [ ] Check conflicts of interest and complete the submission-system forms.
- [ ] Decide on IWOCA or journal submission; do not submit simultaneously.
