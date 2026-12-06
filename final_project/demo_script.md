# ECE 3715 team video script

**Target: about 9 minutes 20 seconds. Christian → Arun → Ibrahim.**

## Before recording

- Read only the SAY paragraphs. SHOW instructions are actions for the person sharing their screen. Times are targets, not claims about measured video length; allow about 9 minutes 20 seconds including scrolling and handoffs.

- Use one screen-share session if possible. Christian speaks first, then Arun, then Ibrahim. The person speaking should control the displayed notebook or tell the screen-sharer which heading to open.

- Before recording, pull the latest project and run both notebooks from clean kernels. Save their outputs. Check the spoken rounded values against that run, especially if code or random-draw order changed. This script was reconciled with the corrected December 5 audit outputs committed alongside it.

- Keep the README, both notebooks, and the report open. Use the notebook table of contents to jump to the named headings. Enlarge the display until plot axes and the highlighted table row are readable; avoid showing the entire notebook at once.

- The live-demo moments are Christian starting Part I and Ibrahim starting Part II. Do not rerun isolated random-sampling cells during the walkthrough because that changes the saved results. You can trim idle computation time, while keeping the start and completed outputs visible.

- The repository now contains the completed report.pdf, editable report.tex, and updated README. After recording, add the actual recording link to the README and check that the instructor can open it.

## Speaking order

| Time | Speaker | Work shown |
| --- | --- | --- |
| 0:00-2:20 | Christian Ruelas | Live Part I run; Steps 1, 2 and 4 |
| 2:20-5:20 | Arun Nambiar | ROC; Step 5 training/test separation, uncertainty and singularity |
| 5:20-9:20 | Ibrahim Elsousi | Live Part II run; model, ROC, PPV, tradeoffs, limitations and report |

## 0:00-0:30 — Christian Ruelas: Introduction and live run

**SHOW:** Show the final_project folder and the README contribution table. Switch to part1.ipynb, show the setup cell, and choose Restart Kernel and Run All. Speak while it runs; wait for completion before showing results. If the wait is long, trim only the idle time and label the cut.

**SAY:**

> Hi, we’re Christian Ruelas, Arun Nambiar, and Ibrahim Elsousi. Our project studies how to make decisions from noisy measurements. Part I checks Gaussian detectors against known answers, and Part II applies those ideas to medical screening. I handled Steps 1, 2, and 4; Arun handled Steps 3 and 5; and Ibrahim handled Part II.

> I’m restarting and running Part I. The setup records our fixed seed and assigns this part its own random-number stream.

## 0:30-1:40 — Christian Ruelas: Steps 1 and 2: covariance changes the decision

**SHOW:** Go to Step 1 and Figure 1. Point at the mean-difference arrow, the optimal w arrow, and the vertical boundary. Then show Step 2’s Error-rate verification table, keeping the trial-count, standard-error, and difference columns visible.

**SAY:**

> The two class means differ by four in the first coordinate and two in the second. But the optimal direction is inverse covariance times the mean difference. That gives w equal to one, zero, so the boundary is the vertical line x-one equals two.

> The second coordinate is correlated with the first. Using the mean difference by itself does not account for that noise structure. The inverse covariance changes which direction separates the classes most effectively.

> The separation measure delta is two, giving a theoretical error probability of about 0.158655. With one million observations per class, our simulated error is 0.158477. The difference is minus 0.000179, and the standard error is 0.000258.

> The naive detector has a theoretical error of 0.172352, about 8.63 percent more errors than the optimal detector.

## 1:40-2:20 — Christian Ruelas: Step 4: unequal covariances

**SHOW:** Jump to Step 4, Figure 4. Point to the curved black boundary and the two linear boundaries. Briefly show the Step 4 error-rate and relative-loss tables; leave the trial counts and SE columns on screen.

**SAY:**

> When the class covariances differ, the quadratic terms no longer cancel. The quadratic matrix has eigenvalues with opposite signs, so the boundary is a hyperbola. We drew it by evaluating the log-likelihood ratio on a grid and plotting its zero contour.

> With one million samples per class, the quadratic rule’s error is about 0.08844. Reusing the original linear rule increases error by about 34 percent, while pooling the covariances limits the increase to about 10 percent. The curved rule uses differences in variance that a linear boundary misses.

> Arun will now show the ROC and parameter-estimation results.

## 2:20-3:15 — Arun Nambiar: Step 3: ROC and the low-false-alarm region

**SHOW:** Open Step 3. Show Figure 2, then Figure 3’s logarithmic false-alarm axis. Briefly show the custom ROC helper or its tie-test output, the AUC table, and the P_D-at-fixed-P_FA table.

**SAY:**

> I worked on the ROC calculation and the experiments with estimated parameters. Our ROC sweeps the actual pooled scores, groups equal scores together, and includes both endpoints. We checked it against scikit-learn rather than using scikit-learn to construct our result.

> The optimal detector’s theoretical AUC is about 0.92135, compared with 0.90928 for the naive detector. The table prints the simulated values, standard errors, and differences.

> AUC alone can hide performance at the operating point we need. At a false-alarm probability of one in a thousand, the optimal detector’s theoretical detection probability is about 0.138. The logarithmic plot makes that region visible. One million samples per class give us about a thousand false alarms at that operating point.

## 3:15-4:35 — Arun Nambiar: Step 5: independent testing and the Bayes comparison

**SHOW:** Show Step 5’s code where the fixed test set is drawn before the training loop. Then show Figure 5, the True Bayes rule scored on the fixed test set table, and the Noise-free exact error table. Point to N = 100 and N = 500 in the relative-excess table.

**SAY:**

> In Step 5, we estimate the means and pooled covariance from training data. We sweep six training sizes and use two thousand training draws at each size. Every detector is evaluated on a separate, fixed test set of one hundred thousand observations per class. That test set is independent of all training data.

> As training size increases, the errors and their spread decrease. These figure bars show the fifth to ninety-fifth percentiles across training draws, not confidence intervals for the mean.

> Some test estimates sit slightly below the theoretical Bayes line. That is not evidence that we beat Bayes. Even the true Bayes rule scores 0.15786 on this particular test set, compared with its theoretical 0.158655, a difference of less than one test-set standard error.

> We also compute each fitted detector’s exact error under the known Gaussian model. Those errors stay above Bayes. The smallest training size within half a percent relative of Bayes is five hundred per class: its exact mean excess is about 0.23 percent, compared with 1.13 percent at one hundred.

## 4:35-5:20 — Arun Nambiar: Step 5: skew and singular covariance

**SHOW:** Show Figure 6, the N = 10 histogram. Move to Where the estimate breaks: d = 10 dimensions and the singular-covariance table. Point to N = 5 and N = 6, and to the printed prediction.

**SAY:**

> At ten training samples per class, the test-error distribution has a long right tail. Some poorly estimated covariances produce much worse detectors, so the mean is higher than the median.

> In ten dimensions, the pooled covariance has two N minus two degrees of freedom. We predicted that it stays singular below six samples per class. The simulation confirms one thousand singular estimates out of one thousand at N equals five, and zero at six. Our code explicitly detects singular estimates and counts them as failures.

> Ibrahim will now apply the detection model to medical screening.

## 5:20-6:15 — Ibrahim Elsousi: Part II model and live run

**SHOW:** Switch to part2.ipynb and choose Restart Kernel and Run All. While it runs, show the probability-model Markdown. Once complete, show Figure II-1 and point to the threshold and the two distribution tails.

**SAY:**

> For Part II, I chose Track A5, medical screening. The question is whether a positive result is likely to mean disease when the disease itself is rare.

> This is a synthetic model. Healthy measurements follow a Gaussian distribution with mean zero and variance one. Diseased measurements have the same variance and a mean of about 4.653. We choose a threshold of about 2.326, giving exactly 99 percent sensitivity and 99 percent specificity.

> The equal variances make the log-likelihood ratio linear in the measurement. Sensitivity is the positive-test probability among diseased people. Specificity is the negative-test probability among healthy people. Neither is the probability of disease given a positive result.

## 6:15-7:00 — Ibrahim Elsousi: ROC and numerical verification

**SHOW:** Show Figure II-2 and the conditional-metrics output immediately above it. Point to sensitivity, trials, SE and difference. Then point to the printed AUC comparison. Do not rerun an isolated sampling cell.

**SAY:**

> I first generated one million observations per class to verify the conditional rates and ROC. The theoretical AUC is about 0.999499, and the simulated AUC is about 0.999490.

> For sensitivity, the simulation gives 0.989917 against a target of 0.99. The signed difference is minus 0.000083, with a standard error of about 0.000100. This shows the size of the disagreement instead of just saying the curves match.

> The high AUC means the chosen distributions are well separated. We still need prevalence to interpret a positive test.

## 7:00-8:05 — Ibrahim Elsousi: Bayes’ rule and the base-rate effect

**SHOW:** Show the PPV formula under Bayes’ rule and the prevalence crossover. Show Figure II-3 and its population table, then Figure II-4. Point to the 0.1% prevalence row and the 99 and 999 expected-count bars.

**SAY:**

> Bayes’ rule gives positive predictive value, or PPV, as prevalence times sensitivity, divided by that same quantity plus the healthy fraction times the false-positive rate.

> At a prevalence of 0.1 percent, screening one hundred thousand people produces, in expectation, 99 true positives and 999 false positives. So only about 9.02 percent of positive results correspond to disease, even though sensitivity and specificity are both 99 percent.

> Setting expected false positives equal to expected true positives gives a crossover prevalence of one percent. Below that, false positives dominate in expectation.

> We simulated two million people at each prevalence. At 0.1 percent, simulated PPV is 0.090152 versus 0.090164 theoretically, a difference of minus 0.000012 with standard error 0.001937. The PPV denominator is the number of positive tests. Two of our seven pointwise Wilson intervals miss their targets, and we report those deviations.

## 8:05-8:50 — Ibrahim Elsousi: Threshold tradeoff and model mismatch

**SHOW:** Show the threshold-tradeoff table below the prevalence experiment. Point to the 99.99% specificity row. Then show Figure II-5 and the mismatch table.

**SAY:**

> Raising the threshold increases specificity, but it also misses more disease cases. At 99.99 percent specificity, PPV rises to about 89.2 percent at the same prevalence, while sensitivity falls to about 82.5 percent.

> We also keep the original threshold and increase the healthy standard deviation from one to 1.15. More healthy measurements enter the positive tail, and predicted PPV falls from about 9.02 percent to 4.40 percent. A separate two-million-person simulation checks that result, with its trial counts, standard errors, and differences shown here.

## 8:50-9:20 — Ibrahim Elsousi: Limitations, report and close

**SHOW:** Show the Limitations and conclusions cell, then the final runtime output. Open the report and briefly show the abstract, one result figure/table, and limitations. Keep the report visible for the closing sentence.

**SAY:**

> These results rely on chosen Gaussian distributions, known parameters, independent people, and perfect disease labels. We did not use patient data. The error bars describe simulation variability, not uncertainty about a real medical test.

> Our report presents the model, derivations, results, and limitations, with a short Part I calibration paragraph. The main conclusion is that a positive test must be interpreted using prevalence, the threshold, and both conditional error rates. Thank you.

## Optional bonus inserts

The main script covers the required work. If you want to demonstrate bonuses, show only the selected ones and stay under ten minutes. The handout credits at most two. A and D are selected for credit. Arun wrote the original bonus sections and should present these optional inserts after his Step 5 segment, before handing off to Ibrahim. If rehearsal runs long, omit the bonus inserts.

### Bonus A: up to 20 seconds

**SHOW:** Arun shows Figure 7 and the quadrature-check summary.

**SAY:**

> We evaluated ten thousand random decision rules. Lines use exact Gaussian probabilities and curved boundaries use numerical quadrature. All lie below the optimal ROC within the printed numerical tolerance. Rules near the curve tend to agree with the likelihood-ratio decision. This finite experiment illustrates the result; it is not a proof.

### Bonus D: up to 20 seconds

**SHOW:** Arun shows Figure 10 and the achieved-error columns in its table.

**SAY:**

> The sequential detector accumulates evidence and stops when it crosses a decision threshold. We compare its average sample count with a fixed-sample test and report the achieved error rates. The saving is an average; individual decisions can still require many measurements.

## Notes for rehearsal, not spoken

- Step 5’s percentile bars show spread across training draws. Its SE-of-mean table is conditional on the one fixed test set; repeated training draws do not remove the uncertainty shared by that test set.
- In Part II, 0.1% prevalence is 0.001 as a probability. PPV 0.090164 means 9.0164%, not 0.090164%. Expected counts are not exact counts from every simulated cohort.
- Say “in expectation” for the one-percent crossover. Say “simulation uncertainty” for the error bars, not clinical confidence.
- You do not need to read every decimal or every derivation aloud. Point to the relevant output, state the result and explain what it means.

## Sources used to prepare this script

- [Part I notebook and saved outputs](part1.ipynb), especially Steps 1–5 and selected Bonuses A and D.
- [Part II numerical summary](results/part2_summary.json).
- [Team contributions and current status](README.md).
- [Full requirement review](SUBMISSION_AUDIT.md).
- Course handout, page 2: recorded walkthrough, roughly 5–10 minutes, every member speaks to their work.
