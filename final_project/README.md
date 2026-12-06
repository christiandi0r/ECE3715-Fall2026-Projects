# ECE 3715 Final Project: Detection, Decision and Estimation

**Part II: Track A5 — Medical screening.** Part I Steps 1–5, Part II, the shared library, executed outputs, and the five-page report are complete. The report focuses on Part II with one Part I calibration paragraph. See [SUBMISSION_AUDIT.md](SUBMISSION_AUDIT.md) for the requirement-by-requirement review.

**Demo: NOT RECORDED.** The team confirmed this on December 5, 2026. Record the 5–10 minute walkthrough with all three members speaking, then replace this status with the actual sharing link and check that the instructor can open it. Use [demo_script.md](demo_script.md) for the speaking parts and screen actions. This is the remaining acceptance-checklist item; the submission is not fully ready until the link is present.

## Team and contributions

| Member | Work |
| --- | --- |
| Christian Ruelas | Part I Steps 1, 2, and 4; initial detector helpers and Part I integration. |
| Arun Nambiar | Part I Steps 3 and 5, ROC helper, parameter-estimation experiments, and original Bonuses A–D. |
| Ibrahim Elsousi | Part II Track A5, model and derivations, simulations and limitations; report and editable LaTeX; final integration and audit corrections. |
| Everyone | Present their own work in the recorded demo and review the final submission. |

**Bonus credit requested: A and D only.** B and C remain clearly labeled optional extensions, with no credit requested. Keep their cells when reproducing these saved outputs: deleting them changes the random stream used by later experiments.

## Files to submit

Keep this entire `final_project/` directory together in the repository:

- `part1.ipynb` and `part2.ipynb`: executed notebooks with derivations and interpretations.
- `finallib.py`: all five required functions, estimation helpers, and bonus helpers; imported by both notebooks.
- `README.md`: track, team, seed, run instructions, runtime, and eventual demo link.
- `report.pdf`: the single five-page report; `report.tex`: editable LaTeX source.
- `figures/` and `results/`: all 15 figures and the tables produced by the submitted runs.
- `requirements.txt` and `requirements-tested.txt`: dependencies and tested versions.
- `demo_script.md`, `SUBMISSION_AUDIT.md`, and `verify_submission.py`: preparation and verification aids.

The recording may be hosted externally; the handout asks for its link in this README. The script is a preparation aid, not a replacement for the recording. The handout calls its example directory `final/`; this repository retains the team's existing `final_project/` location. Submit one team submission on Canvas using the course's submission interface.

## Run from a clean kernel

Use Python 3.12. From this directory:

```bash
python -m pip install -r requirements-tested.txt
jupyter notebook
```

Open each notebook, select **Restart Kernel and Run All**, and save after completion. No data downloads, credentials, earlier mini-project folders, or manual input are needed. Figures and result tables are regenerated. For command-line execution:

```bash
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=300 part1.ipynb
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 part2.ipynb
python verify_submission.py
```

Measured full fresh-kernel execution: **49.37 s for Part I** (limit 300 s) and **5.36 s for Part II** (limit 900 s). This includes all optional extensions. Notebook timers report 48.94 s and 4.95 s respectively. Timings depend on hardware. The audit used separate fresh Python processes, each with a new Jupyter `InProcessKernel`, because this execution environment blocks TCP/IPC socket binding. All 32 and 7 code cells ran sequentially without errors; saved execution counts and outputs are included. The ordinary external-kernel launch commands above were not executable in that restricted environment. See `results/part*_audit_execution.json`.

Build the editable report from this directory using `tectonic report.tex`, or run `pdflatex report.tex` twice. The figures must remain in `figures/`. The checked PDF is five pages, with numbered, captioned figures and resolved references.

## Randomness and uncertainty

Seed: **791607502**. The existing project record says it was drawn once on November 27, 2026 using `np.random.default_rng().integers(0, 2**31)` in a scratch process. It is hard coded in both setup cells and was retained during this audit.

Each notebook recreates the same root generator. Part I uses child `(0,)`; Part II reserves child `(0,)` and uses child `(1,)`. Each part uses only its assigned child thereafter, including the SciPy CDF check in optional extension B. There are no `default_rng` calls below setup and no reseeding. Rerunning an individual sampling cell advances its stream; reproduce results by restarting and running all cells in order.

Part I Steps 2–4 use 1,000,000 observations per class. Step 5 uses 2,000 independent training draws at each size and a separate fixed test set of 100,000 per class. Its SE of a mean is conditional on that shared test set; the exact Gaussian error of each fitted rule also isolates training uncertainty. Small empirical values below Bayes are explained by the fixed test set's own Bayes-rule offset. The handout's rounded simulation benchmarks are compared explicitly; they are not treated as exact expectations or as having an invented reference uncertainty.

Part II uses 1,000,000 observations per class, seven independent population cohorts of 2,000,000, and a fresh 2,000,000-person mismatch cohort. PPV standard errors use the number of positive tests, not the cohort size. Signed differences and pointwise intervals are printed, including the two prevalence intervals that exclude theory. This is a synthetic model with no patient dataset or clinical claims.

Bonus A evaluates all 10,000 random boundaries deterministically (Gaussian tails for lines and conditional quadrature for conics); its separate Monte Carlo checks carry counts and SEs. Bonus D reports both achieved error rates and sampling uncertainty when comparing average stopping times with fixed-sample tests.
