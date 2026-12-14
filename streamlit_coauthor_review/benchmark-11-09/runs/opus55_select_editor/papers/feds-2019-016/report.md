# exp-12 review: COMPLETE

Run: 20261107_025741_3c555ef1ee
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A transparent, reproducible reductio. If all published factors were null N(0,1) draws filtered only on t, the fat right tail of published t-stats would require on the order of 1e14 unpublished trials per published factor. Reviewers confirmed the arithmetic. They also showed the figure is a valid lower bound, robust in direction to sampling error, dataset choice, ordinary tail thickening and finer binning. The paper overreaches, however. It infers from this rejection that publication bias is minor and that p-hacking is disproved, even though a mixture of real and selected-noise factors is consistent with the evidence, especially for t between 2 and 4. It also asserts unshown edge robustness, relies on an unbenchmarked labor metric, mixes CZ and HLZ figures in the text, and leans on simulated HLZ data. Novelty is LOW across domains and insight is MEDIUM. The required repairs are reframing and local re-analysis, with a mixture model needed only if the broader claim is kept. Verdict: RESUBMIT.

## Rationale

Soundness. The core calculation holds up, and the reviewers agree on this. Under the stated null (every factor's t-stat is an i.i.d. N(0,1) draw and publication depends only on t), the probability of publishing a random draw is 1/Σ_j(f_j/ΔΦ_j) under the Σp=1 normalization. This is dominated by the published share above 8 divided by P(N>8)≈6e-16. That reproduces the reported 1.23e-14 (HLZ) and 6.49e-15 (CZ), and Table 2 follows arithmetically from the HLZ value. Debate converged on a cleaner reading. For any selection rule on i.i.d. N(0,1) draws, the required number of draws M satisfies M ≥ n_{>c}/Φ̄(c) at every cutoff c. The c=8 figure is therefore a valid lower bound that finer partitions only tighten. The coarse top-edge-at-6 alternative (about 6.7e-9) depends on a flat publication probability above 6. Table 1 rejects that assumption, because 36–59% of the mass above 6 lies beyond 8. Several sources of uncertainty move the headline by factors of 2–4 or by tens of percent, against a gap of roughly 14 orders of magnitude: binomial sampling error in the top-bin share, the choice among CZ, HLZ and hand-collected data, and ordinary finite-df thickening of the null tail (the paper's own t_200 benchmark). Rejection of the pure-null, selection-on-t model is therefore credible.

The main defect is interpretive overreach, raised independently by all three reviewers (I000001, I000006, I000011) and unrebutted in debate. Rejecting the all-null model shows that some published factors are not null draws; about 15–17% of the mass lies above t=6. It does not show that publication bias is 'relatively minor', and it does not 'disprove' p-hacking. About half the published t-stats lie between 2 and 4, where the thin-tail argument is silent. A mixture of genuine upper-tail factors and selected noise is observationally equivalent for this exercise. No mixture model or false-discovery share is estimated. This is a substantial rephrasal: the sound analysis supports a materially narrower headline than the abstract, introduction and conclusion state.

Second-tier concerns are real but bounded:
- The statement 'Other edges lead to similar results' is asserted without results and is false for coarser edges. The headline is presented as a stable estimate when it is a one-sided tail-count bound (I000016, I000018, I000013).
- The 'ridiculous' verdict rests on assumed economist-hour rates and a dismissal of automation by assertion. A data-based benchmark is available in the paper's own reference list (about 2e6 strategies against about 8e13 draws per publication) and would probably support the conclusion (I000002, I000008).
- The Section 3.2 prose (528M, 15,000 and 145 years) uses the CZ probability while saying it uses HLZ. Table 2 and the abstract use HLZ. The 'at least 15%' claim fails for the HLZ column (14.8%). These were independently verified (I000005, I000010, I000014).
- The HLZ 'dataset' is a simulation from a fitted parametric model. The as-published hand-collected series is unused. The N(0,1) null is checked only for one portfolio construction, so 'two datasets agree' is weaker corroboration than presented (I000012, I000020).
- The level of p comes from the normalization, which makes the figures bounds favourable to the p-hacker. Uncertainty, sample construction and top-bin clustering are not documented (I000004, I000009, I000015, I000019).
- Gross contamination among the roughly 16 observations with t>8, and adaptive or over-fit search as a mechanism that is not independent N(0,1) draws, remain unexamined (I000003, I000007). The adaptive-search point was not engaged by peers and should be treated as untested rather than resolved.

Procedural notes. Several current issue versions are late narrowings with no subsequent response opportunity (I000002, I000007, I000008, I000009, I000012, I000013, I000015, I000016, I000018, I000019, I000020). All narrowed downward in severity, consistent with the debate, so silence after revision is not taken as confirmation of anything stronger. No issues were retracted. All debate calls and POST assessments succeeded.

Novelty. All three reviewers rate methodological, empirical, theoretical and policy novelty LOW, and I concur on the manuscript's evidence. The estimator is an exactly identified step-function moment match that reduces to a known tail-count fact. The data are an existing replication panel and a simulated histogram. The policy-relevant claim about publication bias is not derived. The uniqueness claim ('unique in its rigorous analysis') is not supported by the manuscript's positioning.

Insight. All reviewers rate insight MEDIUM. Translating the tail mismatch into about 1e14 unpublished trials per publication is vivid and memorable. However, the staircase 'preference' language hides that the result is a bin-free order-statistics bound (I000017), and it does not engage the mixture question on which the real debate turns.

Repair scope. Reviewers assessed repair at level 1 (Theorist) and level 2 (Econometrician, Data_Scientist). The disagreement turns on whether a mixture model is required. It is required only if the 'publication bias is minor' claim is retained. Otherwise repair is reframing plus local re-analysis on existing data.

Verdict. RESUBMIT, matching all three POST verdicts. The central narrow contribution survives. The headline interpretation must change materially, and several reporting and robustness gaps must be closed. That is more than a minor or local edit, but it remains the same paper.

## Author letter

Dear Author,

Thank you for a short, transparent and reproducible paper. The reviewers were able to reproduce your key quantities from Table 1. Under your normalization, the probability of publishing a random draw is approximately P(N(0,1)>8) divided by the published share above 8, giving about 1.2e-14 for HLZ and 6e-15 for CZ. Table 2 follows from the HLZ figure. The reviewers also agree that rejecting a pure-null, selection-on-t explanation of the upper tail is robust. Sampling error, choice of dataset and ordinary finite-sample thickening of the null tail each move the headline by far less than the roughly 14 orders of magnitude at stake.

The main request is to narrow the conclusions to what the analysis shows. Rejecting the hypothesis that every factor is a null draw implies that some published factors (on the order of the 15–17% above t=6) are not selected noise. It does not imply that publication bias is 'relatively minor', and it does not 'disprove' p-hacking. Roughly half the published t-stats lie between 2 and 4, and a mixture of genuine upper-tail factors and selected noise there is consistent with your evidence. Please either remove these claims and the uniqueness claim, or support them with a mixture or false-discovery-share analysis. Please also clarify whether the cited p-hacking papers actually assert that all factors are null.

Second, the reviewers found that your headline is best understood as a lower bound. For any selection rule on i.i.d. N(0,1) draws, the required number of draws is at least n_{>c}/Φ̄(c) at every cutoff c, and finer partitions tighten the bound. The statement 'Other edges lead to similar results' is unsupported and does not hold for coarser edges, which give much weaker bounds. Those coarse bounds rest on a flat publication probability that your own within-tail shares reject. Presenting the result this way would also make the argument more transparent than the 'preference for large t-stats' framing.

Third, the 'ridiculous' verdict currently rests on assumed economist-hour rates. A data-based comparison would be more persuasive, for example against the documented two-million-strategy search scale you cite and the number of statistically distinct trials a finite panel supports.

Fourth, please correct reporting inconsistencies. The Section 3.2 text figures (528 million, 15,000 and 145 years) follow the CZ probability, while the text says it uses HLZ and Table 2 uses HLZ. The 'at least 15%' statement fails for the HLZ column (14.8%). The abstract's '300' sits alongside 316 elsewhere.

Finally, please be explicit about several data and modelling points:
- The HLZ moments are simulated from a fitted model.
- The hand-collected as-published t-stats should serve as a primary or parallel dataset.
- Document the treatment of t<1 and negative statistics, and give bin counts.
- The normal benchmark is checked for one portfolio construction only.
- Inspect the roughly 16 observations with t>8 for data errors or near-duplicate signals.
- Discuss adaptive or over-fit search, which is not well represented as independent N(0,1) draws.
- State that the level of p comes from the Σp=1 normalization and is therefore a bound favourable to the p-hacker, and report sampling uncertainty.

We believe a revised version focused on a clearly stated tail-count bound would be a useful and memorable contribution.

## Revision path

1. Reframe the headline and abstract. The exercise shows that a pure-null, i.i.d. N(0,1), selection-on-t model cannot generate the observed upper tail, and it implies a lower bound on required search. Remove or substantiate 'disproving the theory', 'publication bias is relatively minor' and the uniqueness claim. If they are retained, add a mixture of null-with-selection and genuine factors, and report what share of the 2–4 mass could be selected noise.
2. Present the result as the bin-free bound sup_c n_{>c}/Φ̄(c). Add a table of the bound across top-edge placements. Explain that coarser edges give weaker bounds and are rejected by the within-tail shares. Delete or correct 'Other edges lead to similar results'.
3. Supplement or replace the economist-hours metric with a data-based benchmark: the cited roughly 2e6-strategy search scale, and the limit on distinct trials in a finite stock-month panel.
4. Reconcile the Section 3.2 figures with Table 2 (state which probability is used), fix the 14.8% versus 'at least 15%' statement, and align 300 and 316.
5. Use the 77 hand-collected as-published t-stats as a primary or parallel dataset. State plainly that the HLZ histogram is simulated. Document the sample (t<1 and negative values, sign handling, bin counts). Note that the null is verified only for one portfolio construction.
6. Report binomial or bootstrap uncertainty for the top-bin share. State that the absolute level of p comes from the Σp=1 normalization and is a bound favourable to the p-hacker. Clarify that the headline is an expectation that does not depend on cross-trial dependence, and document clustering among the factors with t>8.
7. Inspect the observations with t>8 for contamination or mechanical duplicates. Discuss the Gaussian tail at 8–14 sigma and the adaptive-search mechanism as departures from the model.

## PRE assessments

### Theorist: OK

Verdict: RESUBMIT
The narrow technical result is sound and reproducible: under N(0,1) nulls and selection on t alone, the observed tail implies an astronomically small publication probability. That supports the abstract's literal claim that p-hacking of null draws 'alone' cannot explain the zoo. The paper then reads this as disproving 'the p-hacking theory' and as showing that publication bias is 'relatively minor'. That step is not supported, because the tested model is a degenerate all-null special case and no mixture alternative is considered. The 'years' metric is theatrical and rests on unsupported production-rate judgments. The result is hypersensitive to the extreme normal tail, and the numerical reporting is internally inconsistent. These are repairable within the same paper by narrowing the claim and adding robustness and mixture checks, so I recommend resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The step-function selection model with a closed-form moment estimator is elementary and exactly identified. The 'implied number of discarded draws' device is a useful framing but not a new technique. |
| empirical | LOW | It repackages two existing t-stat histograms: the CZ replications and a simulated HLZ dataset. It contributes a descriptive tail fact and no new data or identification. |
| theoretical | LOW | The point that a thin-tailed null cannot produce a fat right tail under selection on t is a short, basic implication of truncated-normal selection. The paper offers no new theoretical result and does not consider mixtures of null and non-null factors. |
| policy | LOW | It bears on the debate over how much of the factor zoo is spurious, but the model rules out only the extreme all-null case. That provides limited guidance on t-hurdles or on how much to discount published factors. |

Insight: MEDIUM — Translating the tail mismatch into an implied ratio of unpublished to published tests, about 8e13 per publication, makes the failure of the pure-noise story vivid and intuitive. The illumination is bounded because the argument is essentially a one-line tail comparison. It is dressed in human-time units that are not tied to a real constraint, and it does not engage with the mixture structure that the actual debate turns on.
Repair scope: 2 — The core calculation can stay. The paper needs a narrowed headline, corrected and consistent numbers, and an explicit statement of the normalization. It also needs tail-robustness checks and ideally a simple mixture (null plus non-null) extension. All of this is feasible with the current data and design, but it is more than a wording fix.
Revision path: (1) Reframe the contribution as showing that a pure-null, normal, selection-on-t model cannot match the upper tail. Drop or heavily qualify the claim that publication bias is minor. (2) Add a mixture model in which a fraction of factors are null and subject to selection, and the rest have true effects. Report what share of the 2-4 t-stat mass could still be selected noise. (3) Show sensitivity of the headline probability to the far-tail null (t with finite df, heteroskedastic or fat-tailed returns, correlated test families), since the result is dominated by the >8 bin. Show the bin-edge robustness that is currently only asserted. (4) State clearly that the level of p is not identified, fix Eq. (5) against footnote 3, and report ratios or upper bounds rather than absolute probabilities. (5) Replace or support the human-time metric with a defensible statement about the number of independent tests available from a finite dataset, instead of asserting that supplementary results cannot be automated. (6) Reconcile all numbers between text, abstract and Table 2, and correct the 15% claim. Make clear that the HLZ moments are model-simulated.

### Econometrician: OK

Verdict: RESUBMIT
The arithmetic is simple and mostly reproducible, and the narrow result is credible: if all factors are N(0,1) noise, only selection on t, then the observed fat right tail demands an implausibly low publication probability. The headline inferences go further than that. The paper claims to disprove p-hacking as an explanation and to support minimal publication bias, yet it never considers the natural alternative of a mixture of genuine and null factors with selection. The extreme number is driven almost entirely by the Gaussian tail at t=6-8 and the share of published t>8, with no robustness to the tail of the null and no sampling uncertainty. The HLZ 'data' are model-simulated. The 'absurdity' judgment rests on an unbenchmarked human-labor mapping that ignores automated search. These problems can be addressed within the same design and data, hence RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | A step-function selection filter fitted to a histogram of published statistics by exactly identified method of moments is a standard, elementary device. The new ingredient is using the implied unconditional publication probability as a 'search-cost' calibration, which is a modest framing. |
| empirical | LOW | The data are existing replication and hand-collected t-stats, and one dataset is simulated from another paper's fitted model. The empirical fact established is the implied probability of about 1e-14 and the labor-time table. That is a bounded numerical implication of known tail facts rather than new measurement or identification. |
| theoretical | LOW | There is no new theory. The contribution is a reductio argument based on the Gaussian tail and a restrictive null model. |
| policy | LOW | The finding bears on how researchers and practitioners should interpret the factor zoo. However, the policy-relevant conclusion that publication bias is minor is not supported by the analysis (see the issue on the mixture alternative). |

Insight: MEDIUM — The paper gives a clear intuition. Thin Gaussian tails mean that any filter that is to produce many t>6 draws must almost never publish t<6, so the unconditional publication probability is astronomically small. Translating this into economist-hours makes the tension concrete. The illumination is bounded because the mechanism is essentially a restatement that large t-stats are implausible under the null, and because the labor translation rests on unbenchmarked assumptions.
Repair scope: 2 — The project is repairable within its existing framework. It needs a mixture (true plus null) extension, robustness to the null's tail and dependence, sampling uncertainty for the key probability, a benchmark for feasible search, and a narrowed conclusion. This is substantial additional analysis with the same data and basic model, but not a different paper.
Revision path: (1) Reframe the claim. State that the result rejects a pure-null, selection-only-on-t model, not 'p-hacking' generally, and drop or defend the inference that publication bias is minor. (2) Add a mixture model with a fraction of genuine factors and show what share of false discoveries remains consistent with the tail. (3) Provide robustness of the key probability to the null's tail (autocorrelation, heteroskedasticity, fat tails, microcap or data-error sources, clustering of high-t factors), for example by simulating or bootstrapping null t-stats from the actual replicated portfolios. (4) Report sampling uncertainty (bootstrap CIs) for the probabilities and labor-years, justify the normalization of p_i, and use observed rather than model-simulated HLZ t-stats if possible. (5) Benchmark feasible automated search against the 1e14 trials implied, and distinguish trials from published-quality papers. (6) Fix the numerical inconsistencies between the text and Table 2.

### Data_Scientist: OK

Verdict: RESUBMIT
The central reductio holds for what it tests: a pure-null Gaussian model with an arbitrary step-function filter implies absurdly small publication probabilities, and the arithmetic is reproducible. The weaknesses are in scope and calibration. The tested 'p-hacking theory' (every factor is null) is narrower than the literature's claims, so rejecting it does not support the stated conclusion that publication bias is minor. The data are an uneven fit to the model's object (simulated HLZ moments; replicated rather than as-published t-stats). The quantitative headline depends almost entirely on the last bin and on the 8-sigma Gaussian tail, with no sensitivity or uncertainty reported. Several numbers in the text do not match Table 2. These problems are repairable within the same paper, chiefly by reframing and by adding a mixture model.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | A staircase publication-probability model with closed-form method-of-moments estimation is a simple, exactly identified device. It is a convenient implementation of a selection model rather than a new method. The thought-experiment framing, with a Mehra-Prescott analogy, is a modest rhetorical device. |
| empirical | LOW | The paper reuses existing t-stat histograms (CZ replications; a simulated HLZ). The only new empirical object is the implied publication-probability profile and the 1e-14 ratio. There is no new data or measurement. |
| theoretical | LOW | The contribution is a reductio of one stylized hypothesis. It develops no new theory of selection or of true versus false discoveries. |
| policy | LOW | The implication for how researchers and readers should treat the factor zoo is limited and overstated relative to what the pure-null rejection supports. No actionable guidance is derived. |

Insight: MEDIUM — The paper makes the extreme-value intuition tangible: when the null tail is thin, a fat observed tail requires publication probabilities that differ by 14 orders of magnitude. Translating this into economist-years is memorable and illuminating. The insight is bounded because the object tested is a straw-man null, and the paper does not explain which intermediate (mixture) models survive.
Repair scope: 2 — The core calculation holds, but the framing and conclusions must be narrowed. The paper also needs robustness work within existing data: sensitivity to the null tail, a published-t-stat dataset, and uncertainty bands. The most informative addition is a mixture (true plus null) selection model that estimates the false-discovery share, which is a substantial extension rather than a rewrite.
Revision path: (1) Reframe the target as a pure-null, i.i.d.-N(0,1) selection model, and drop 'disproving p-hacking' and 'publication bias is minor' unless a mixture model supports them. (2) Add a model in which a share of factors has nonzero mean (or a fat-tailed true-t distribution) and a smooth monotone publication function, and report what fraction of published factors can be null. (3) Use the actual hand-collected published t-stats (CZ hand collection) alongside the replications. Do not rely on a simulated HLZ histogram without discussing its parametric origin. (4) Report sampling uncertainty for bin fractions, the actual bin-edge sensitivity, and the normalization of p. Add robustness to non-Gaussian, autocorrelated, or misspecified null tails at t>6-8. (5) Fix the text/table inconsistencies (528M vs 277.5M years; 15,000 vs 7,709; 145 vs 77). (6) Qualify the independence argument for the unpublished test universe.

## POST assessments

### Theorist: OK

Verdict: RESUBMIT
The narrow result is correct and reproducible. For any selection rule on i.i.d. N(0,1) draws, the observed share of t-stats above 8 requires an astronomically large number of draws. The debate left this core intact. Peers and I showed that ordinary tail thickening, sampling error and binning choices move the figure by far less than the 8-14 orders of magnitude at stake, and that coarser bins give a weaker bound and are contradicted by the within-tail distribution. The paper's problems are therefore claim calibration and documentation, not the core calculation. First, the paper infers from the rejected all-null model that publication bias is minor, which does not follow. A mixture of real tail factors and selected noise in the 2-4 region is observationally equivalent for this exercise. Second, the headline is presented as an edge-robust estimate when it is a one-sided bound, and the robustness claim is asserted but not shown. Third, the 'ridiculous' verdict rests on unbenchmarked labor rates, although a data-based benchmark is available and would probably support the conclusion. Fourth, there are numerical inconsistencies, the level of p depends on a normalization that is not flagged, and the HLZ data are model-simulated. These are repairable within the same paper, so I recommend resubmission and not rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The step-function publication filter, fitted exactly by closed-form method of moments, is an elementary device. The 'implied unpublished-to-published ratio' is a useful framing. In substance it is a tail-count bound, M ≥ n_{>c}/Φ̄(c), which the paper never states and which does not need the staircase estimator. |
| empirical | LOW | The paper reuses the CZ replication histogram and a histogram simulated from HLZ's fitted parametric model. It adds no new data or identification. The new empirical fact is the descriptive tail contrast and the implied 1e-14 ratio. |
| theoretical | LOW | The point that a thin-tailed Gaussian null filtered only on t cannot generate a fat observed right tail is a short implication of truncated-normal selection. The paper offers no new theory and does not consider mixtures of null and non-null factors. |
| policy | LOW | The result bears on how readers should treat the 'everything is data mining' narrative. It rules out only the all-null case, so it gives no guidance on false-discovery shares or t-hurdles. The 'publication bias is minor' implication is not derived. |

Insight: MEDIUM — Converting the tail mismatch into an implied ratio of about 8e13 unpublished trials per publication is vivid. The paper correctly traces the extreme probabilities to the thin normal tail. The illumination is bounded. The argument is essentially one tail comparison. It is packaged as an estimated 'preference' and as economist-years, not as a bin-free lower bound. It also does not address the mixture structure on which the real debate turns.
Repair scope: 1 — After the debate, the quantitative core (tail-count lower bound) is robust. The remaining defects are overreaching conclusions, an unshown edge-robustness claim, an unbenchmarked labor metric, missing uncertainty and normalization caveats, and text-versus-table inconsistencies. These can be fixed by reframing and local re-analysis on existing data. A mixture model would strengthen the paper but is an optional extension. It becomes required only if the 'publication bias is minor' claim is retained.
Revision path: (1) Narrow the claim to what is shown: a pure-null, i.i.d. N(0,1) model with selection only on t cannot reproduce the upper tail. Drop or defend 'disproving the p-hacking theory', 'publication bias is relatively minor' and the uniqueness claim, or support them with a mixture model that bounds the false-discovery share, including the 2-4 t region. (2) Present the headline as a bin-free lower bound on trials, sup_c n_{>c}/Φ̄(c). Show a table over top-edge placement and state that coarser edges give weaker bounds, replacing the unsupported 'other edges lead to similar results'. (3) Replace or supplement the economist-hours metric with a data-based comparison, such as the roughly 2e6 strategies in the cited mass-mining study and the number of statistically distinct trials a finite panel supports. (4) Report sampling uncertainty for the tail share and state that the level of p comes from the Σp=1 normalization. Note that this is near the largest scale with p≤1, so the figure is a bound. (5) Examine the t>8 observations for contamination or near-duplicate signals, and check the 8-sigma null tail under a heavier-tailed or contaminated null. Discuss adaptive or over-fit search as a departure from independent N(0,1) draws. (6) Use the as-published hand-collected t-stats as a primary or parallel dataset, and document the sample (t<1 or negative values). Be explicit that the HLZ moments are model-simulated. (7) Reconcile the Section 3.2 text figures (528M, 15,000, 145 years), which follow the CZ probability, with Table 2 (HLZ), and fix the 14.8% versus 'at least 15%' statement.

### Econometrician: OK

Verdict: RESUBMIT
The narrow result is credible and reproducible from Table 1: the standard-normal tail beyond 8 sigma, divided by the published share above 8, gives a publication probability near 1e-14. Debate showed this is a valid lower bound on the number of null draws needed, monotone in partition refinement, and not readily overturned by ordinary tail thickening or by the bin-edge choice. The paper's own t_200 benchmark moves the tail by about one to two orders of magnitude, against a gap of about 14. The central contribution therefore survives. What does not hold is the interpretive overreach. Rejecting an all-null model says nothing about the false-discovery share, so 'publication bias is minor' and 'disproving p-hacking' are unsupported, with no mixture estimated. Secondary problems are presentational or calibrational. These are the unsupported edge-robustness claim, the figure being a bound rather than an estimate, an unbenchmarked labor metric, simulated HLZ data, a heterogeneous null across datasets, and text-versus-Table 2 mismatches. All are repairable within the same paper, hence RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The step-function publication filter, fitted by an exactly identified closed-form moment match, is an elementary device. Framing the result as the implied number of unpublished trials per publication is a useful but modest presentation. Debate showed the result is equivalent to a bin-free tail-count bound, M ≥ n_{>c}/Φ̄(c), which the paper does not state. |
| empirical | LOW | It reuses the CZ replication histogram and a histogram simulated from HLZ's fitted model. The new empirical object is the implied publication-probability profile and the 1e-14 ratio, a derived implication of known tail facts rather than new data or identification. |
| theoretical | LOW | This is a reductio of one stylized hypothesis, the all-null case with selection on t. It uses the thin Gaussian tail and a counting argument. It offers no new theory of selection and no mixture of true and null factors. |
| policy | LOW | The result is relevant to how much of the factor zoo to attribute to data mining. But the policy-relevant claim that publication bias is minor is not supported by rejecting the all-null case, so actionable guidance is limited. |

Insight: MEDIUM — The paper makes the tail logic tangible. A thin Gaussian null forces publication probabilities that differ by about 14 orders of magnitude, and the economist-years framing conveys this vividly. Debate sharpened it: the result is a lower bound on required draws, derived from the Gaussian tail beyond 8 sigma, and it holds under any selection rule. The paper does not make that framing explicit. It also leaves the mixture alternatives, which are the live debate, untouched.
Repair scope: 2 — The core calculation stands and the debate largely confirmed it as a valid lower bound. Repair is substantial but within the same design. It requires narrowing the headline to rejecting the pure-null model, adding a null-plus-nonnull mixture to say something about publication bias, and reporting the bound as a function of the top cutoff. It also requires benchmarking feasible search with data-based limits, replacing the HLZ simulation with as-published statistics where possible, and fixing the text-versus-table numbers.
Revision path: (1) Reframe the contribution: the exercise rejects a pure-null, N(0,1), selection-on-t model as an explanation of the upper tail, and it gives a lower bound on required search. Drop or defend 'disproving p-hacking' and 'publication bias is relatively minor'. (2) Add a mixture model in which a share of factors is null and subject to selection and the rest have true effects. Report what share of the 2-4 t-stat mass could still be selected noise. (3) Present the headline as a bin-free tail-count bound, sup_c n_{>c}/Φ̄(c), and show the sensitivity table over top edges that is currently only asserted. Delete or correct 'Other edges lead to similar results'. (4) Examine the roughly 16 observations with t>8 for data errors, non-comparable standard errors and near-duplicate signals, and state the Gaussian-tail assumption explicitly. Report sampling uncertainty and the Σp=1 normalization. (5) Replace the economist-hours metric, or supplement it, with a data-based benchmark, such as the cited two-million-strategy search scale against about 8e13 trials per publication and the limit on distinct trials in a finite panel. (6) Prefer the hand-collected as-published statistics over the simulated HLZ histogram and document the treatment of t<1 and negative statistics. (7) Reconcile the Section 3.2 figures (528 million, 15,000, 145 years) with Table 2, and correct the '15%' statement, which the HLZ column does not meet (14.8%).

### Data_Scientist: OK

Verdict: RESUBMIT
The core reductio is correct and reproducible. Table 2 follows from the stated probability, and the debate established that the c=8 figure is a valid lower bound on the number of null draws needed, not an edge-dependent artifact. Reading that bound as a point estimate is a framing problem, not a refutation. Routine null-tail thickening cannot close a gap of roughly 14 orders of magnitude, so the qualitative rejection of a pure-null, selection-on-t model is credible. Dataset choice and sampling error move the headline only by factors of 2–3 or tens of percent. The material problems are in scope and reporting. The paper concludes that publication bias is minor, but a mixture of genuine upper-tail factors and selected noise in the 2–4 region is observationally equivalent for this exercise. It asserts edge robustness without showing it. It does not label the figure as a bound. The HLZ input is simulated, and the text and Table 2 mix two probabilities without saying so. These are fixable within the same paper, hence RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The staircase publication filter with a closed-form, exactly identified method-of-moments fit is elementary. The debate showed the headline reduces to a tail-count bound: for any selection rule on i.i.d. N(0,1) draws, M ≥ n_{>c}/Φ̄(c) at every cutoff c. That is a useful framing, but it is not a new technique, and the staircase machinery mostly repackages it. |
| empirical | LOW | No new data or identification. The inputs are an existing replication panel (CZ) and a histogram simulated from another paper's fitted parameters (HLZ). The new empirical object is the implied publication-probability profile and the roughly 1e-14 ratio, a bounded numerical consequence of a known fat-tail fact. |
| theoretical | LOW | The contribution is a reductio of one stylized hypothesis (all factors null, i.i.d. normal, selection on t alone). There is no new theory of selection, and no mixture of true and null factors is considered. |
| policy | LOW | The result bears on how skeptically to read the factor zoo. It rules out the all-null extreme but does not bound the false-discovery share, so the claim that publication bias is 'relatively minor' is not supported. It gives no usable guidance on t-hurdles or on how much to discount published factors. |

Insight: MEDIUM — Converting the tail mismatch into about 8e13 unpublished draws per published factor, and then into economist-years, is vivid and memorable. The debate also surfaced the cleaner reading, a bin-free lower bound on required search that is generous to the p-hacker. That reading is more transparent than the staircase 'preference' language. The paper does not state it and does not engage with the mixture structure on which the real debate turns, so the illumination is bounded.
Repair scope: 2 — The core calculation stands as a lower bound and is qualitatively robust. Repair means reframing it as a tail-count bound, narrowing or dropping the publication-bias-is-minor claim, and fixing the text/Table 2 mismatches. It also means showing the asserted edge robustness, adding sampling intervals, documenting the sample, and using the as-published hand-collected t-stats. Most of this is re-analysis and reporting on the existing data and design. A mixture model is only needed if the broader claim is kept.
Revision path: (1) Reframe the result as a lower bound on required search, sup_c n_{>c}/Φ̄(c), for i.i.d. N(0,1) draws under any selection rule. Report it as a function of the cutoff, and state that finer partitions tighten it and coarse flat-p partitions are rejected by the within-tail data. Replace the unsupported 'other edges lead to similar results' with this table. (2) Drop or heavily qualify 'disproving p-hacking' and 'publication bias is relatively minor'. The tests rejects only the all-null model. If the stronger claim is kept, estimate a mixture (null with selection plus genuine factors) and report the share of the 2–4 mass that could be selected noise. (3) Reconcile the text and Table 2 (528M vs 277.5M, 15,000 vs 7,709, 145 vs 77 years), which follow the CZ probability although the text says HLZ. Fix the 'at least 15%' statement (HLZ gives 14.8%) and the 300 vs 316 factor count. (4) Use the 77 hand-collected as-published t-stats as a primary robustness dataset and state clearly that the HLZ histogram is simulated. Document the sample: counts below 1 or negative, sign handling, and counts per bin. (5) Report bootstrap or binomial intervals for the top-bin share, state the Σp=1 normalization as an upper-bound-type scale, and discuss the null-tail assumption at 8–14 sigma, including inspection of the roughly 16 observations with t>8 for data errors or near-duplicate signals. (6) Replace the economist-hours metric with a data-based benchmark, comparing about 1e14 trials per factor against documented mass-mining scales such as the two million strategies already cited.

## Current issue record

### I000001 / version 1

Originator: Theorist; stance: MAINTAIN
The model tested is the degenerate case in which every factor is null (t ~ N(0,1)) and publication is a function of t alone. Rejecting it shows only that some published t-stats are not null draws. It says nothing about the share of factors that are spurious or about the strength of selection in the bulk of the distribution (t in 2-4, roughly half the sample). A mixture of true factors, which generate the upper tail, and selected noise factors, which could fill the low-t region, is not excluded. Yet the paper concludes that the exercise 'supports the idea that publication bias in the cross-section of stock returns is relatively minor' and 'disprov[es] the theory by contradiction'. These conclusions do not follow, and the manuscript does not estimate any mixture or null share.
The paper shows that not every factor can be pure luck. That does not show that few are luck, so the claim that publication bias is minor goes beyond the evidence.
Severity: 6.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000002 / version 2

Originator: Theorist; stance: NARROW
The 'millions of years' metric converts the implied ~8e13 draws per publication into economist-hours under assumed rates. It dismisses automated mining by asserting that supplementary results are 'difficult to satisfy using computing power alone', and 'ridiculous' is never benchmarked. Only the finally selected candidates need supplementary work, so the human-labor mapping is not the binding constraint. The binding constraint is the number of statistically distinct trials a finite stock-month panel can support. The paper's own reference (about two million strategies) puts documented search about 9-10 orders of magnitude below the implied ~2.6e16 draws for 316 factors. The implausibility verdict very likely survives, but it should be argued from this data-based comparison, not from the labor mapping or the Mehra-Prescott analogy, which supplies no independent benchmark.
The 'millions of years' framing uses made-up work rates. The conclusion probably still holds if the paper compares the roughly 100 trillion tries per factor it implies with the few million strategies actually mined, but the paper does not make that comparison.
Severity: 3.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000003 / version 2

Originator: Theorist; stance: MAINTAIN
The headline probability is dominated by the open bin above 8: Σ f_j/m_j is about 8.7e13 for HLZ and nearly all of it comes from f=0.054 divided by an N(0,1) mass of about 6e-16. The CLT-based normal tail at 6–8+ standard deviations is verified only for the body of one B/M portfolio, and the only robustness shown is a single t_200 comparison at 6.34. That benchmark implies the shift from ordinary finite-df thickening is small (one to two orders of magnitude) against a gap of about 14. Only gross failures of the null tail would matter, such as uncorrected standard errors or data errors. A more fundamental modelling limit is that p-hacking is represented as independent N(0,1) draws filtered by p(t). Adaptive specification search or in-sample optimization over continuous parameters is not a draw from N(0,1), and it can generate large t-stats with far fewer effective trials than the draw-count mapping assumes. The paper does not recompute the key quantity under any alternative null or search mechanism.
The tiny probability depends on assumed ultra-thin tails for pure noise. Ordinary fat-tail fixes probably will not close the gap, but the paper does not check, and searching by fitting a model is not like drawing random numbers.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000004 / version 2

Originator: Theorist; stance: MAINTAIN
In Eq. (3) the scale of p cancels, so only ratios p_i/p_j are identified. The reported levels (0.99977, 1e-10, 6.49e-15, 1.23e-14) come from the Σp̂_i=1 normalization in footnote 3, which approximately sets the maximum p near 1. Under this normalization the implied probability of publishing a random t-stat is 1/Σ(f_j/m_j). It is the largest value consistent with p≤1, so it is an upper bound on that probability and generous to the p-hacker. The manuscript does not state that these levels are normalization-dependent bounds and not estimates.
The paper only pins down publication chances relative to one another, not their absolute level. The tiny absolute numbers are best-case values, and the paper should say so.
Severity: 2.5; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000005 / version 2

Originator: Theorist; stance: MAINTAIN
The years-to-publish figures quoted in the text of Section 3.2 do not match Table 2, although the text says it uses the larger HLZ probability. The text gives 528 million, 15,000 and 145 years, against 277.5 million, 7,709 and 77 in Table 2. The text figures reproduce from the CZ probability (6.49e-15), while the '19 years' figure matches HLZ. In addition, the HLZ 'data' in Table 1 are simulated from a fitted parametric model, so the tail bins are model extrapolations and not observed t-stats. This should be stated plainly where the 'two datasets' evidence is invoked.
Several numbers in the text come from one dataset and are presented as coming from another. One of the two datasets is simulated from another paper's model, not observed.
Severity: 2.5; confidence: 8.5
Late: False; later valid response opportunities: 2

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The reductio rejects only a very specific null: every factor has zero true mean, t-stats are i.i.d. N(0,1), and publication depends only on the t-stat via a step function. Rejecting this does not support the broader conclusions drawn ('disproving the theory by contradiction', 'publication bias ... is relatively minor'). A mixture in which a minority of genuine factors generates the fat right tail, while many published t-stats in the 2-4 range are selected noise, is fully consistent with the paper's evidence and is never estimated. The tail evidence is informative about whether some factors are real, not about what share of the published mass is false. The cited p-hacking papers are described as claiming dominance of publication bias, but the manuscript does not show that they assert that all factors are noise.
Showing that 'every factor is pure luck' is impossible does not show that p-hacking is a minor problem; some real factors plus many lucky ones fits the same data.
Severity: 6.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000007 / version 2

Originator: Econometrician; stance: MAINTAIN
The headline probability is roughly P(N(0,1)>8)/f_{>8}, so it relies on the Gaussian null tail at 8 sigma. That tail is supported only by a CLT argument and a B/M-sort body check, plus one t_200 comparison at 6.34. The paper's own benchmark implies that ordinary finite-sample thickening shifts the null tail by about one to two orders against a gap of roughly 8–14 orders, so moderate fat tails, heteroskedasticity or autocorrelation are unlikely to reverse the qualitative rejection. The remaining exposure is gross tail failure: data errors or microcaps, non-comparable standard-error constructions, and mechanical or near-duplicate signals among the roughly 16 observations with t>8. The paper does not inspect these observations or recompute the key quantity under any heavier-tailed or contaminated null. The stated magnitudes are therefore presented with more confidence than the tail evidence supports, though the direction is probably robust.
The tiny probability relies on the assumption that pure noise essentially never gives t-stats above 8. Ordinary fat tails would not change the story much. But the paper never checks whether the very largest t-stats in its sample come from errors or near-duplicate signals.
Severity: 3.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000008 / version 2

Originator: Econometrician; stance: MAINTAIN
The 'millions of years' metric converts the implied trials per publication (about 1/1.23e-14 ≈ 8e13) into economist-hours under assumed production rates, and argues that automation cannot help because supplementary results are 'difficult to satisfy using computing power alone'. The 'ridiculous' threshold is never benchmarked. The manuscript's own reference (Chordia, Goyal and Saretto, about two million strategies) supplies a documented search scale about 7 orders below 8e13 per factor, and a finite stock-month panel limits the number of statistically distinct trials. The implausibility verdict therefore probably holds, but it should be argued from a data-based bound on feasible independent trials, not from the human-labor mapping. As written the verdict rests on subjective rates, and the Mehra-Prescott analogy supplies no independent benchmark.
The 'millions of years' framing depends on made-up work rates. The conclusion would likely survive if the paper compared 100 trillion tries per factor with the few million strategies that have actually been mined, but the paper does not make that comparison.
Severity: 4.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000009 / version 2

Originator: Econometrician; stance: MAINTAIN
The model is exactly identified, so fit provides no evidence, and the absolute level of p is set only by the Σp=1 normalization (the scale cancels in Eq. 3). The HLZ moments are simulated from a fitted parametric model, so the tail beyond 8 is partly that model's extrapolation. No uncertainty is reported for the headline quantities. A binomial standard error on f_{>8} (about 0.024 at f≈0.10, n=156) implies only tens of percent relative error, which is small against the claimed orders of magnitude. The omission is therefore a reporting gap rather than a threat to the order-of-magnitude result. The more consequential uncertainty is about the null tail and the top-edge choice, treated in I000007 and I000018.
The paper gives no margins of error. Sampling noise in the count of extreme t-stats is small next to the 14-order gap, so this mostly affects how precisely the numbers are stated. The reliance on simulated HLZ data and on the normalization remains.
Severity: 3.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000010 / version 1

Originator: Econometrician; stance: MAINTAIN
Several reported numbers are inconsistent. The text says that it focuses on the larger HLZ probability, but then cites 528 million years (10,000 economists at 1 per hour) and 15,000 years (10 per economist-second), whereas Table 2 gives about 277.5 million and 7,709 years for HLZ; the text figures match the CZ probability. The statement 'At least 15% of t-stats are greater than 6.0 using any of the three datasets' is not met by the HLZ column (5.9+3.5+5.4 = 14.8%). The abstract's 15 million years uses the HLZ-based rate and 316 factors, while the text quotes other versions.
A few quoted numbers in the text do not match the table or each other.
Severity: 2.0; confidence: 8.5
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The model nests only a degenerate hypothesis: all published factors have zero population mean (Eq. 1) and are filtered by selection. Rejecting it shows that a 100%-null explanation is implausible. It says nothing about the share of false discoveries, or about how much publication bias or p-hacking inflates the t-stats of a partly true set of factors. About half of the published t-stats lie in 2–4, where a mixture of true and null factors with selection is entirely compatible with the data. The paper nonetheless concludes that 'publication bias in the cross-section is relatively minor', calls the result 'disproving the theory by contradiction', and claims uniqueness in 'rigorous analysis of the p-hacking story'. The cited p-hacking papers are described as arguing that publication bias is 'dominant', not that every factor is null, so the target is a stylized strawman. The identifying inference to 'minor' publication bias is unsupported.
The paper shows that 'every factor is pure luck' cannot be right, but critics of the factor zoo never needed that extreme claim. A mix of real effects and inflated or lucky ones is untouched by the test, yet the paper concludes that publication bias is minor.
Severity: 6.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000012 / version 2

Originator: Data_Scientist; stance: NARROW
The model describes a filter acting on as-published t-stats, but estimation uses CZ's replicated t-stats, re-estimated by replicators and only for replicable predictors. The HLZ moments are a simulation from the first row of HLZ's parametric Table 5 model, so the tail beyond 6–8 is partly that model's extrapolation. The two 'datasets' are therefore not independent observations of the published tail. The 77 hand-collected as-published statistics are shown only 'for comparison'. From the Table 1 shares, using the hand-collected row would give a headline probability of about 4e-15 (my computation from P(N>8)≈6e-16 and a 14.1% share above 8). Switching datasets thus moves the result only by a factor of about 2–4. This weakens the magnitudes and the 'two datasets agree' claim, not the order-of-magnitude rejection.
The extreme t-stats driving the result come from replicated numbers and from a computer simulation of another paper's model, not from the t-stats that were actually published. This changes the exact figures by a small factor but does not overturn the conclusion.
Severity: 4.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000013 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Under the Σp_i=1 normalization (footnote 3) the headline publication probability is roughly P_null(t>8)/f_top, with f_top the share of published t-stats above 8. It is dominated by one open-ended bin. Because every term in Σf_j/m_j is non-negative, this value is an upper bound on the publication probability, and so a lower bound on required trials, for any finer partition. Ordinary null-tail thickening cannot close a gap of about 14 orders of magnitude. The paper nonetheless presents the figure as a point estimate. It reports no sampling uncertainty for f_top (about 16 of 156 in CZ), no table behind 'Other edges lead to similar results' (which fails for coarser edges), no discussion that the scale of p is set by the Σp=1 normalization, and no statement that the number is a bound. The model is exactly identified, so the 'test' is a plausibility judgment and not a statistical rejection.
The tiny probability is best read as a conservative bound, and it holds up to ordinary tail fatness. The paper should say so, give margins of error, and show the cutoff checks it only claims to have done.
Severity: 4.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000014 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Numbers in the text do not match Table 2, and the text states it uses the larger (HLZ) probability. The text says 10,000 economists at 1 factor per economist-hour need '528 million years'; Table 2 gives 277,524,922. The text says 10 per economist-second takes '15,000 years'; the table gives 7,709. The text says 1 million economists at 10 per second takes '145 years'; the table gives 77. The text figures are consistent with the smaller CZ probability. The 19-year figure matches HLZ. The text therefore mixes the two datasets without saying so.
Several figures quoted in the text differ from the table by about a factor of two because they come from a different dataset than the one stated.
Severity: 2.5; confidence: 8.5
Late: False; later valid response opportunities: 4

### I000015 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The i.i.d. justification rests on the average pairwise correlation (0.03) among published predictor returns. That statistic describes the selected published set, not tail dependence, and it masks block structure among high-t factors (families of related signals). The expected trials per publication, 1/∫pφ, depends only on the marginal null law and is unaffected by dependence among trials. Dependence does affect two things. The first is the effective number of independent published tail observations, since the nominal 100 or 316 factors overstate it. The second is the sampling precision of the bin shares f_j. The manuscript neither documents the clustering of the top-bin factors nor states that the headline is an expectation insensitive to dependence. Clarifying both would remove the ambiguity. The size of the gap means the qualitative conclusion is not at risk.
Knowing that published factors are only weakly correlated on average says little about how many truly independent high-t discoveries there are. This affects how precisely the tail share is known. It does not change the average number of tries needed per publication.
Severity: 2.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000016 / version 2

Originator: Theorist; stance: MAINTAIN
The headline probability, 1/Σ_j(f_j/m_j), is not invariant to the histogram partition. Merging bins lowers Σ f/m, and refining raises it. The manuscript asserts 'Other edges lead to similar results' but shows nothing, and this is false for coarser top edges. With the top edge at 6 and the HLZ shares, the probability is about 6.7e-9 instead of 1.23e-14, and the abstract's 15 million years falls to roughly 30 years. This does not make the reported figure an arbitrary artifact. For any selection rule applied to N(0,1) draws, M ≥ n_{>c}/Φ̄(c) holds at every cutoff c, so each edge gives a valid lower bound and finer edges give tighter ones. The flat-p-above-6 model behind the coarse figure is rejected by Table 1: about 36% (HLZ) of the >6 mass lies beyond 8, against a normal ratio of about 6e-7. The right reading is that the reported numbers are lower bounds, not point estimates. They are dominated by the open top bin and, as bins refine, by the single most extreme observation (t up to about 14), which makes them hypersensitive to the Gaussian tail at 8–14 sigma. The paper should drop the edge-robustness claim and report the bound as a function of the cutoff, with the null-tail sensitivity made explicit.
The 'millions of years' figure depends on where the last histogram bucket starts, and the claim that other cutoffs give similar answers is unsupported. Coarser buckets give much smaller numbers, but they ignore information in the data that rules them out. The paper's number is best read as a minimum search size that rests heavily on the far normal tail.
Severity: 4.0; confidence: 7.0
Late: True; later valid response opportunities: 0

### I000017 / version 1

Originator: Theorist; stance: MAINTAIN
The staircase estimator and the language of 'preference for large t-stats' obscure what the argument really is. For any selection rule applied to i.i.d. N(0,1) draws, the expected number of draws exceeding c is M·Φ̄(c). To observe n_{>c} published statistics above c requires M ≥ n_{>c}/Φ̄(c) draws, whatever the publication function. This holds with no staircase, no Σp=1 normalization and no 'exact identification'. With about 16 CZ factors above 8, it gives about 2.6e16 draws, the same order as 316/1.23e-14. The result is an order-statistics fact about the Gaussian tail. The p(t) profile adds interpretive packaging and invites a misreading: it presents the tiny p_i for t<6 as authors' and journals' 'preference', when it is just the mechanical complement of the thin tail. The framing also makes the dependence on c visible, which is the hidden source of the partition problem. It shows what the paper actually identifies, namely a bound on the number of non-null draws needed in the tail, rather than anything about the overall spurious share.
The result is really just 'a pure-luck bell curve almost never produces t-stats above 8, so you would need an astronomical number of tries to see sixteen of them'. The fitted publication-probability machinery restates this and makes it sound like an estimate of journal preferences.
Severity: 3.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000018 / version 2

Originator: Econometrician; stance: MAINTAIN
The reported probability equals 1/Σ_j(f_j/ΔΦ_j) and depends mechanically on the partition. Coarser top edges raise it (about 6e-9 with a top edge at 6, using Table 1 shares and Φ̄(6)≈1e-9) and finer edges lower it. The paper says 'Other edges lead to similar results' but shows no results, and the claim fails for coarse edges. The coarse-edge value is not a competing estimate, since a flat p over [6,∞) is rejected by the observed within-tail distribution. The accurate reading is that the number is a bound. For any selection rule applied to i.i.d. N(0,1) draws, the required number of draws is at least sup_c n_{>c}/Φ̄(c), about 3e16 at c=8, and finer edges only tighten it. The paper should present this bin-free bound, report the sensitivity table that it claims, and state that Table 2 rows rescaled to coarser edges are not meaningful alternatives. As written, the headline is presented as a robust estimate when it is a one-sided bound that depends on the extreme t-stats and on the far normal tail.
The paper says other bin choices give similar answers but shows nothing, and coarse choices give very different numbers. Even so, the paper's choice is the conservative one: finer bins make the answer more extreme. The result should be presented as a minimum number of tries needed, not as an estimate that is stable across binning.
Severity: 4.0; confidence: 7.0
Late: True; later valid response opportunities: 0

### I000019 / version 2

Originator: Data_Scientist; stance: NARROW
The estimation sample is not defined. Edges start at e1=1 with p=0 below it, and Table 1 rows sum to about 100%, so the shares appear conditional on t>1. The paper does not report how many of the 156 CZ replicated predictors or the 77 hand-collected statistics have t<1 or negative t, or how they were treated (dropped or sign-flipped). It does not show bin counts, although the top bin rests on about 16 of 156 observations. The Table 1 normal benchmark is truncated at 2.0, not at the model's own edge of 1.0. Because the headline scales with the common denominator of the f_j, dropping low-t observations changes it by a near-constant factor. The effect is therefore small relative to the claim, but the sample construction should be documented.
The paper never says how many replicated factors had very low or negative t-stats or what was done with them, and the comparison row in Table 1 is cut at a different point than the model. This is a documentation gap that likely matters little for the conclusion.
Severity: 2.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000020 / version 2

Originator: Data_Scientist; stance: NARROW
The N(0,1) null is justified for one statistic type, a t-stat on an equal-weighted long-short quintile portfolio over about 312 months. The HLZ set includes factors that 'broadly explain return patterns' and comes from heterogeneous constructions: factor risk premia, Fama-MacBeth slopes, time-series regressions and different standard-error methods. The CLT-plus-low-correlation argument does not carry over to these statistics, and the paper does not check it. The HLZ results are therefore not an apples-to-apples replication of the CZ result under a common null. The CZ panel is closer to the checked construction and gives the same order of magnitude, so the main conclusion is not at stake. What is overstated is the claim that two datasets corroborate each other under the same null.
The 'pure luck' benchmark is checked for one kind of portfolio test but applied to a mixed set of factor tests in the HLZ data. The cross-dataset agreement is weaker evidence than it looks, though the main replication panel gives a similar answer.
Severity: 3.5; confidence: 5.5
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 18

Total tokens: 1183476

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
