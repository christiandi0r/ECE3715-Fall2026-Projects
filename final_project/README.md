# ECE 3715 Final Project: Detection, Decision and Estimation

**Part II: Track A5 - Medical screening.** Part I Steps 1-5, Part II, the shared library, executed outputs, figures, numerical tables, and the five-page `report.pdf` are complete. **Bonuses A and D** are selected for credit.

The remaining team item is to record the demo and add its accessible link below.

## Recorded demo

**Status: recording link not yet supplied.** Replace this line with the actual URL after recording and confirm that the instructor can open it.

## Team and contributions

| Member | Work |
| --- | --- |
| Christian Ruelas | Part I Steps 1, 2, and 4; initial detector helpers and Part I integration. |
| Arun Nambiar | Part I Steps 3 and 5, ROC helper, parameter-estimation experiments, and Bonuses A and D. |
| Ibrahim Elsousi | Part II Track A5, probability model and derivations, simulations, and limitations. |
| Everyone | Review the report and final submission; present their own work in the recorded demo. |

## Project files

| File or folder | Contents |
| --- | --- |
| `part1.ipynb` | Calibration Steps 1-5 and Bonuses A/D; saved outputs included. |
| `part2.ipynb` | Medical-screening model, derivations, ROC, prevalence experiments, threshold tradeoffs, and variance mismatch. |
| `finallib.py` | Shared detection, ROC, parameter-estimation, and bonus helpers, imported by both notebooks. |
| `report.pdf` | Five-page standalone report focused on Part II, with Part I calibration results. |
| `requirements.txt` | Dependencies for running both notebooks. |
| `figures/` | Eight Part I figures and five Part II figures. |
| `results/` | Full-precision tables, summaries, figure checks, runtime records, and validation records. |

## Run from clean kernels

Use Python 3.12. From this folder:

```bash
python -m pip install -r requirements.txt
jupyter notebook
```

Open each notebook, select **Restart Kernel and Run All**, and save after completion. Run with this folder as the working directory so `finallib.py` imports correctly. No external dataset, credentials, earlier mini-project folders, or manual inputs are required. Figures and tables are regenerated in `figures/` and `results/`.

For command-line execution:

```bash
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=300 part1.ipynb
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 part2.ipynb
```

The notebook timers enforce the full runtime limits: **300 seconds for Part I** and **900 seconds for Part II**. The nbconvert timeout is a per-cell timeout. Rerun both notebooks before submitting a changed experiment and keep every number in the report consistent with the saved run.

The checked report is supplied as `report.pdf`. These instructions do not require a separate verification script or uncommitted LaTeX source.

## Verification

On **December 6, 2026**, Part I was revised from GitHub snapshot `f547935d249c85ff836d69e6f97163534a27e970` to contain Steps 1-5 and only the selected Bonuses A and D. All **28 code cells** ran in order from a fresh kernel with no errors, including the embedded assertions and library comparisons. The run regenerated eight figures and all current Part I tables. Steps 1-5 and Bonus A retain their original code and numerical results; their measured runtimes changed. Bonus D was rerun using the same Part I stream after Bonus A, and its new results appear in Figure 8 and `results/bonusD_sprt.csv`.

| Notebook | Internal timer | Full execution including kernel overhead | Limit | Verification scope |
| --- | --- | --- | --- | --- |
| Revised Part I, Steps 1-5 and Bonuses A/D | 46.03 s | 47.71 s | 300 s | Current 28-cell run |
| Part II | 13.44 s | 15.92 s | 900 s | Prior December 6 external-kernel check; unchanged in this revision |

The current Part I run used a fresh Python process and a new IPython/Jupyter **InProcessKernel** because this environment blocked external TCP kernel startup before notebook execution. It used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, and scikit-learn 1.8.0. See `results/part1_audit_execution.json` and `results/part1_runtime.json`. Normal Jupyter instructions above remain the intended local workflow.

The prior independent external-kernel check of snapshot `ccb2bd4f5a5ddc36011f9d45cbe60e39d30568d2` is retained as a historical record in `results/final_review_2026-12-06.json`; its 32-cell Part I measurements apply to the earlier version. That check ran all seven Part II code cells without errors and reproduced the Part II numerical summary exactly. Part II, its figures and tables, and the five-page report are unchanged by this revision. Their earlier submitted notebook timer remains in `results/part2_runtime.json`. The prior audit visually checked all five report pages and confirmed that its Part II tables agree with the saved numerical summary.

## Randomness and uncertainty

Seed: **791607502**, drawn once on November 27, 2026 in a scratch process using `np.random.default_rng().integers(0, 2**31)`. It is hard coded in both setup cells.

Each notebook recreates the same root generator. Part I uses child `(0,)`; Part II reserves that child and uses child `(1,)`. Each part uses only its assigned child thereafter. There are no `default_rng` calls below setup and no reseeding. Rerunning a sampling cell advances its stream; restart and run all cells to reproduce results.

Part I Steps 2-4 use 1,000,000 observations per class. Step 5 uses 2,000 independent training draws at each size and a separate fixed test set of 100,000 per class. Its SE of a mean is conditional on that shared test set. Exact Gaussian errors isolate training uncertainty, and the true Bayes rule scored on the same test set explains small empirical values below the theoretical Bayes line. Figure 5 bars are fifth-to-ninety-fifth percentiles across training draws, not confidence intervals for the mean.

Part II uses 1,000,000 observations per class, seven independent population cohorts of 2,000,000 people, and a fresh 2,000,000-person mismatch cohort. PPV standard errors use the number of positive tests, not the cohort size. Signed differences and pointwise intervals are printed, including the two prevalence intervals that exclude theory. The model is synthetic and uses no patient dataset. Monte Carlo uncertainty does not quantify uncertainty about a real medical test.

## Main results

- Part I: the optimal weight is `[1, 0]`, the boundary is `x1 = 2`, squared Mahalanobis separation is 4, and analytic Bayes error is 0.158655254. The naive projection makes about 8.63% more errors.
- With unequal covariances, the Bayes boundary is a hyperbola. Saved errors are 0.0884435 for Bayes, 0.1188010 for the reused rule, and 0.0976280 for the pooled rule. Tables include standard errors and paired comparisons.
- At 500 training samples per class, the mean exact fitted-rule error is within 0.5% relative of Bayes. In ten dimensions, pooled covariance becomes nonsingular at six samples per class, matching the degrees-of-freedom count.
- Part II: 99% sensitivity and specificity still give only **9.0164% PPV at 0.1% prevalence**. Per 100,000 people, expected counts are **99 true positives and 999 false positives**. The equal-count prevalence is **1%**.
- Raising specificity to 99.99% raises PPV to about 89.20% at the same prevalence while sensitivity falls to 82.48%. Increasing healthy standard deviation to 1.15 with the original threshold lowers predicted PPV to about 4.40%.

Bonus A evaluates all 10,000 random boundaries using exact Gaussian tails or conditional quadrature; separate Monte Carlo checks carry trial counts and SEs. Bonus D compares average stopping times with fixed-sample tests and reports achieved error rates and sampling uncertainty. Only A and D are selected for bonus credit.