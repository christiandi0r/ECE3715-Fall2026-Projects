# Final-project audit — December 5, 2026

Reviewed against all ten pages of the ECE 3715 final-project handout and the acceptance checklist. GitHub baseline: `75fc3a7db02f8e77473504f64efdab458ed47d8e`.
All technical deliverables below are complete. **The recorded demo and README link remain incomplete:** the team confirmed that no recording exists yet.

## Required work

| Requirement | Evidence in the submitted work |
| --- | --- |
| Step 1.1–1.3: general LLR, explicit cancellation, optimal rule | Step 1 retains quadratic and log-determinant terms, expands the equal-covariance cancellation, and identifies w and threshold. |
| Step 1.4–1.5: covariance direction and plot | Printed w = [1, 0], mean difference [4, 2], threshold 2; explanation and both arrows in Figure 1. |
| Step 2.1–2.2: deflection and Bayes error | Projection means/variances, delta squared = 4, delta = 2, and Q(1) derivation. |
| Step 2.3–2.5: optimal/naive verification and excess errors | One million samples per class, SEs, signed differences, paired comparison, and both relative-error denominators. |
| Step 2.6: MP2 connection | Scalar standardized-separation/SNR connection. |
| Step 3.1–3.2: ROC helper and analytic ROC | Custom pooled-score sweep, ties/endpoints, deterministic tie test and independent sklearn check, Q-function derivation. |
| Step 3.3–3.5: curves, gaps, three AUC methods | Figures 2–3 show analytic/empirical optimal and naive ROCs and chance; gap table and analytic/quadrature/empirical AUC differences. |
| Step 3.6–3.8: tail probabilities, operating point, radar | Three required P_FA values, trial-count justification and SEs; minimum-error point in Figure 3; low-P_FA argument against AUC alone. |
| Step 4.1–4.3: coefficients, conic and grid contour | Printed A, b, c, determinants and eigenvalues; polynomial/helper checks; Figure 4 uses the zero LLR contour and both linear comparisons. |
| Step 4.4–4.6: three rules and variance information | Fresh one million samples per class; Bayes, reused, pooled errors; paired relative-loss SEs; variance interpretation. |
| Step 5.1–5.3: estimation, independent test, sweep | Correct 2N−2 pooled divisor; separate fixed 100,000/class test set; 2,000 training draws at all six N; mean, median, SD and SE. |
| Step 5.4–5.5: spread, skew, approach to Bayes | Figures 5–6; percentile bars identified as spread; skewness uncertainty; test-set Bayes offset; empirical and exact relative excess at every N; first qualifying N = 500. |
| Step 5.6–5.7: singularity and dimension | Prediction 2N−2 >= d before simulation; 1,000 draws at each N in d = 10; singular-error handling; d = 50 and covariance parameter-count/1/sqrt(N) discussion. |
| All five required shared functions | Implemented in finallib.py and imported by both notebooks; unequal covariance, pooled-score ROC, erfc Q function and binary empirical error. |
| Part II explicit model | Track A5: D Bernoulli(pi), X = dD + Z, independent standard Gaussian Z; assumptions and parameters stated. |
| Part II derivation | LLR, ROC/AUC, Bayes PPV, 1% prevalence crossover, threshold tradeoff and mismatch calculation shown algebraically. |
| Part II numerical verification | Trial counts, SEs, signed differences, Wilson intervals; independent population cohorts and stress test. |
| Part II limitations | Synthetic distributions, known parameters, perfect labels, independent people, chosen variance shift, no patient dataset, limits of Monte Carlo uncertainty. |
| Selected Bonus A | 10,000 rules; deterministic operating coordinates lie below the optimal ROC to stated quadrature tolerance; disagreement comparison and finite-family limitation. |
| Selected Bonus D | Wald test; achieved P_FA and P_M with separate SEs; average stopping times and error-matched fixed-sample benchmarks, uncertainty and overshoot limitations. |
| Optional B and C | Preserved and checked as optional extensions; no credit requested, so only two bonuses are selected. |

## Acceptance checklist

| Item | Status and evidence |
| --- | --- |
| Clean execution, no manual cell steps | PASS: separate fresh processes/new Jupyter InProcessKernel; 32 Part I and 7 Part II code cells, sequential, zero errors. Socket restrictions prevented an external Jupyter kernel launch; that launch mode was not tested. |
| Drawn, hard-coded seed | PASS: 791607502 in both setups and README. The historical November 27 draw is documented in the existing project record; it was not redrawn or independently reconstructed. |
| One active child stream per part | PASS: child (0,) for I and (1,) for II, no default_rng below setup; optional SciPy CDF explicitly receives the existing child. |
| Runtime limits | PASS: full execution 49.37 s and 5.36 s; notebook timers 48.94 s and 4.95 s; no cache required. |
| Standalone 4–6 page report.pdf | PASS: five pages, editable report.tex, Part II abstract/derivation/results/limitations/citations and one Part I calibration paragraph. |
| Recorded-demo link | **PENDING: team must record, share, and add the actual link.** demo_script.md specifies each speaker and screen action. |
| Figure labeling | PASS: all 15 figures have titles/numbers/axes and legends for multiple series; notebook checks and visual review; report embeds the same five Part II figures. |
| Figure interpretation | PASS: notebook interpretations follow figures; report text introduces and interprets each figure before it appears. |
| Handout benchmarks | PASS with explicit discrepancies: all check-yourself tables compared, including rounded naive AUC, unequal-covariance simulation references, and Step 5 reference means/medians/spreads. No invented reference SE or forced match. |
| Monte Carlo uncertainty | PASS: event/ranking/mean estimates carry counts and appropriate SEs; Wilson intervals for zero/one singularity fractions. Percentiles and histograms describe repetition spread rather than inference on a population quantile. |
| Prose matches run | PASS: report tables checked against final saved outputs; Part II numerical summary reproduced exactly. Dynamic notebook interpretations use current values. |
| Track and contributions | PASS: README names Track A5 and individual work, including Arun's original bonuses. |
| Track C approval | NOT APPLICABLE: Track A5 is explicitly offered in the handout. |

## Corrections made during this audit

- Corrected the cross-class-tie term in the AUC SE calculation; added a Part II tie/endpoints check. Continuous-score AUC results were unchanged.
- Replaced the normal-null skewness SE with a sixth-moment influence-function SE for the skewed Step 5 distribution. Skewness is 2.700343, SE 0.300908.
- Removed unsupported reference-error significance claims in Step 5. A shared test set can shift every fitted detector's empirical error together; exact model errors and the Bayes-rule test-set offset are printed separately.
- Replaced noisy conic coordinates and unsupported significance claims in Bonus A with deterministic conditional quadrature. All 10,000 rules satisfy the ROC inequality within 3e-7 tolerance; maximum reported conic quadrature error is about 2e-8. Sampling checks remain separate, with uncertainty.
- Expanded Bonus D uncertainty: separate false-alarm/miss rates, stopping-time SEs, and covariance-aware uncertainty for the achieved-error sample-count comparison. Wald formulas remain explicitly labeled approximations.
- Added missing trial counts, SEs and signed differences to auxiliary tables; ensured the optional SciPy CDF check uses the assigned random stream.
- Added missing Step 5/bonus figures and tables; saved both complete executed notebooks; replaced stale status text and the old report filename with report.pdf plus editable source.

## Numerical reconciliation and remaining limits

The optimal Part I error is 0.1584765 versus 0.158655254 theoretically, with SE 0.000258226 and signed difference −0.000178754. The optimal AUC is 0.921714557 versus 0.921350396, with SE 0.000183171 and difference +0.000364161. The Step 4 Bayes error is 0.0884435 (SE 0.000198403); it is compared to the handout's simulation reference, not labeled an exact closed-form target.

The fixed Step 5 test set gives the true Bayes rule error 0.15786, compared with 0.158655254 analytically (SE 0.000815287). That sampling offset explains small below-Bayes empirical values at large N; exact fitted-rule errors never beat Bayes. The handout's Step 5 means, medians and SDs are rounded results of a different simulation, so exact matching is neither expected nor manufactured.

Part II AUC is 0.999490046 versus 0.999498979, SE 0.00000659913, difference −0.00000893302. At prevalence 0.1%, PPV is 0.090151931 versus 0.090163934, SE 0.001937432, difference −0.0000120033. Two of seven pointwise Wilson intervals exclude their targets; this is disclosed in both notebook and report.

The PDF was compiled from report.tex with Tectonic and all five rendered pages were visually reviewed for layout, labels, tables, captions and references. All 15 generated figures were reviewed, including the five embedded in the PDF. Automated checks are reproducible with `python verify_submission.py`; execution provenance is in results/part1_audit_execution.json and part2_audit_execution.json. Runtime depends on the machine and tested package versions are recorded.

Before Canvas submission: record the demo using the updated script, verify sharing permissions, replace the pending README status with the link, and submit once for the team. No video or Canvas submission was fabricated.
