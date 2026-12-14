# exp-12 review: COMPLETE

Run: 20261107_022604_6f623b9ee1
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A transparent, well-organised Bayesian comparison showing that a belief-function (FM) model has a higher marginal data density than every NK specification in US, UK and Canadian data across three samples. The margins are about 63, 5 and 141 log points by the tables; the text reports the full-sample margin as 32. The finding is a credible, bounded empirical extension of earlier US-only work. Two headline interpretations go beyond the design. First, the best NK competitor already shares FM's sunspot structure, so the advantage reflects the closing equation bundled with an I(1)-versus-stationary gap structure against a minimal NK benchmark. That does not isolate the replacement of the Phillips curve. Second, the claim that shocks and policy explain 'all' cross-country differences follows mechanically from leaving those blocks free. The density comparison also needs estimator-precision, prior-sensitivity and initialisation diagnostics to establish comparability between unit-root and stationary models. Determinacy is asserted from conditions that do not apply at the estimates, and several text–table inconsistencies need correction. Novelty is MEDIUM empirically and LOW in the methodological, theoretical and policy domains; insight is LOW. Repair is substantial but possible within the current data and models.

## Rationale

SCOPE AND PROCESS. Three reviewers (Econometrician, Theorist, Data_Scientist) completed PRE assessments, two debate rounds and POST assessments, and every call succeeded. No issue was retracted. Four issues were narrowed by their originators: I000007, I000012, I000014 and I000017. I000027 was also narrowed at POST and peers have not tested that version, and the narrowed I000012, I000014 and I000017 likewise had no further response opportunity. All three independent POST judgments are RESUBMIT with repair scope 2. The supplied manuscript text is truncated at the start of Section VI and omits the appendices. Statements attributed to Section VI and to Tables 5–8 therefore rest on reviewer quotation and could not be checked here. Everything else below was checked against Sections I–V and Tables 1–4.

STRENGTHS AND BEST-CASE CONTRIBUTION. The paper states a clean, falsifiable comparison. Two small DSGE systems share an IS curve and a Taylor rule and differ only in the closing equation: an NK Phillips curve versus a belief function on nominal GDP growth. Both are estimated on the same observables for three countries and three samples, giving 18 log marginal data densities. Results that cut against the authors are reported, including the pre-Volcker NK case where the unconstrained model wins. Priors and posteriors are tabulated, data sources are named, and footnote 7 corrects an earlier mis-citation. The FM model has the highest density in every sample. From Table 3 the margins over the best NK entry are about 62.8 (full sample), 5.1 (pre-Volcker) and 141.4 (post-Volcker) log points. The strongest credible contribution is an international replication of the earlier US-only finding: a cointegrated FM specification with a common private-sector block fits US, UK and Canadian data better than a minimal three-equation NK model. That fact is informative and survives the debate.

SOUNDNESS: CENTRAL CONCERNS.

(1) What the ranking identifies (I000001, I000011, I000020, with I000002). The debate produced the most important clarification. In every sample the best NK competitor is the indeterminate NK model (Tables 3.B and 3.C), which uses the same reclassified forecast error η2 and free covariances as FM (Section IV). Extra sunspot flexibility therefore does not explain FM's lead, as A000001 and A000002 showed and as the narrowing of I000007 and I000014 reflects. What remains is the closing equation bundled with the unit-root structure it implies. Section III itself states that the FM reduced form is a VECM with an I(1) gap and the NK reduced form is a VAR with a stationary gap around a single linear trend. The NK benchmark is also minimal. Eq. (3.a) is purely forward-looking, with no indexation, trend inflation or drifting target, yet Figures 2–3 show large low-frequency movements in inflation and rates. No stationary-gap FM, non-stationary or drifting-target NK, or unrestricted VECM/BVAR reference is estimated. The headline reading that the evidence favours Keynesian economics 'without the Phillips curve' is therefore not identified. What is supported is 'this cointegrated belief-function model beats a minimal stationary NK model'. I treat this as the decisive interpretive problem. It narrows rather than negates the contribution.

(2) Reliability and comparability of the marginal data densities (I000003, I000013, I000022, I000026, I000028, I000029, I000031). These are the paper's only model-selection criterion.
- They come from Geweke's modified harmonic-mean estimator, with no numerical standard errors, second estimator or prior sensitivity.
- Prior–posterior conflict is visible. For a, the prior 90% interval is [2.67, 4.32] while the posterior is [5.22, 6.55].
- The η prior, Beta(0.9, 0.05), already excludes zero.
- According to the reviewers' reading of Table 8.B, the r̄ posteriors reach the Uniform[0, 0.1] bound in the post-Volcker sample.
- The paper does not say how the Kalman filter is initialised for the I(1) FM states versus the stationary NK states. This matters when log densities of unit-root and stationary models are compared directly.
- The trend intercept c_y is calibrated by OLS on the same data (footnote 10) and its uncertainty is ignored.
Reviewers agree the 63- and 141-point margins probably survive estimator noise. The 5-point pre-Volcker margin and the constrained-versus-unconstrained comparisons are exposed. The initialisation concern is an unverified omission, so confidence is moderate, but it bears directly on comparability and is cheap to resolve.

(3) Cross-country attribution (I000005, I000012, I000023). The second headline finding is stated in the abstract and introduction and, by reviewer quotation, as 'all' differences in Section VI. Only the private-sector parameters (a, ρ, η for FM) are pooled. Policy coefficients, trend growth, shock persistences, variances and sunspot covariances are free by country, so they can absorb any residual difference. A higher MDD for the constrained model reflects an Occam penalty on a small block. It is not a demonstration that shocks and policy account for the differences. No variance decomposition or counterfactual is offered, and the treatment of cross-country shock correlation in the joint likelihood is unstated. The Data_Scientist's challenge (A000007) correctly showed that some country-specific parameters do differ in Table 4.B, notably UK ση2. Even so, the text's claim that ρd and ρs are 'estimated precisely enough ... to reject' equality conflicts with their overlapping intervals, which I confirmed in Table 4.B. The finding is overstated rather than empty.

SOUNDNESS: SUPPORTING CONCERNS.
- Determinacy (I000006, I000015). Eq. (7) holds only for a = 1, and at the estimates (λ > µ > 0, e.g. US 1.53/0.40) it would indicate determinacy. Eq. (8) requires λ = µ. The claim that the FM Taylor principle is violated in all three countries at a ≈ 5.8 therefore rests on an unreported numerical check, and the FM prior is placed in the indeterminacy region by design. The claim may hold, but it is not demonstrated.
- Sample treatment (I000009, I000025, I000027, I000030). The US break date is applied to the UK and Canada without testing. The paper does not say whether the 1979Q3–1982Q3 quarters, which it calls inconsistent with its policy rule, enter the full-sample headline estimate.
- Measurement (I000008, I000016, I000019, I000021).
  - Section III.A defines the gap with the opposite sign to Eq. (9).
  - The trend intercept is calibrated while the slope is estimated.
  - The post-Volcker growth slopes look low (Appendix values per reviewers).
  - Inflation construction, units and frequency conversion are undocumented across heterogeneous country sources.
- Interpretation (I000007, I000014, I000010, I000018).
  - The 'uniqueness restored' language sits uneasily with an estimated dynamically indeterminate model that relies on a free η2 highly correlated with the supply shock (ρs,η2 of 0.63–0.79).
  - The explanation of why FM fits better is not tested.
  - The implied long-run slope µ/(1−λ) in Eq. (5) is negative at every estimate and is never discussed.
- Reporting errors (I000004, I000017, I000024), verified:
  - The full-sample margin is stated as 32 but is 62.8 by Table 3.
  - Only two, not three, of the Table 3.A constrained-versus-unconstrained gaps exceed 15 (18.5, 13.1, 34.9).
  - The post-Volcker start is given as 1982Q4 in Section II and as 1983Q1 in the appendix (per reviewers).
  - The US r̄ interval in Table 8.B is unordered (per reviewers).
  - The 'eight times' σs/ση2 claim does not hold for the UK (about 5).
  These are local fixes.

NOVELTY, assessed by domain and not aggregated.
- Empirical: MEDIUM. Extending the comparison to two further countries with a pooled-private-sector design and both NK determinacy regions is a bounded but real advance using public data and standard tools.
- Methodological: LOW. The solution method (Bianchi–Nicolò), the estimation software (DYNARE) and the MDD estimator are imported. A trend in the measurement equation and cross-country pooling are incremental.
- Theoretical: LOW. Section III explicitly reproduces the earlier paper. The only additions are the footnote-7 correction and the free sunspot covariances.
- Policy: LOW. Implications are deferred to other papers, with no experiment here.
The reviewers agree on all four.

INSIGHT: LOW. The organising story is coherent: static indeterminacy gives cointegration, dynamic indeterminacy gives apparent price stickiness, and countries differ in shocks and policy. It is asserted rather than isolated, and the paper does not draw out what the shared η2 structure implies about where the fit advantage comes from.

REPAIR SCOPE. Level 2, as all reviewers agree. The data, model family and Bayesian framework can be retained, but substantial new estimation is needed: discriminating model variants, MDD robustness, documented initialisation and detrending, sample checks, and a scoped or tested attribution claim.

VERDICT. RESUBMIT. The empirical regularity is credible and worth reporting, so REJECT is not warranted. The two headline interpretations, 'without the Phillips curve' and 'all cross-country differences are due to shocks and policy', are not identified by the current design. The density comparison also lacks the diagnostics needed to establish comparability across a unit-root and a stationary model. These require more than local edits, so ACCEPT is not warranted either. The paper can either add the discriminating estimates or narrow its claims to what the design supports.

## Author letter

Dear Authors,

Thank you for a clearly structured and transparent study. Comparing a belief-function closure with a Phillips-curve closure, on three countries and three samples, with constrained and unconstrained private sectors and both NK determinacy regions, is a useful extension of your US-only work. Reporting all 18 densities, including the pre-Volcker case that goes against you, is commendable. The reviewers agree that FM's density advantage over the best NK specification is a real and informative finding. They also agree that the paper currently claims more than its design identifies. We invite a substantial revision.

1. Separating the closing equation from the unit-root structure. In every sample your best NK competitor is the indeterminate NK model (Tables 3.B and 3.C), which uses the same η2 forecast-error shock and free covariances as FM (Section IV). Sunspot flexibility therefore does not explain FM's lead. The remaining differences are the closing equation and the I(1)-versus-stationary gap structure it implies, which you yourselves describe as VECM versus VAR (Section III). The NK benchmark is also minimal: Eq. (3.a) has no indexation, trend inflation or drifting target, despite the low-frequency movements in Figures 2–3. To support 'without the Phillips curve' you would need some combination of:
- a stationary-gap FM or belief-function variant;
- an NK model with a stochastic trend or drifting inflation target, plus indexation or habit;
- an unrestricted VECM/BVAR reference.
Otherwise, please narrow the title, abstract and conclusions to the claim that a cointegrated FM specification outperforms a minimal stationary NK specification.

2. Reliability and comparability of the marginal data densities. Please:
- supplement the modified harmonic-mean estimator with a second estimator, such as bridge sampling;
- report numerical standard errors across chains;
- provide prior-sensitivity results and prior–posterior plots, especially for a (posterior well outside its prior 90% interval), η (whose prior already excludes zero) and r̄ (whose posteriors appear to reach the Uniform[0, 0.1] bound);
- state how the Kalman filter is initialised for the I(1) FM states versus the stationary NK states, and show the density gaps survive a common treatment of initial observations;
- treat the trend intercept c_y identically across models, estimate it or show sensitivity to it, and resolve the gap sign inconsistency between Section III.A and Eq. (9).
The pre-Volcker margin of about 5 log points and the constrained-versus-unconstrained comparisons are the most exposed.

3. The cross-country attribution. Only a, ρ and η are pooled, while policy, growth, shock and covariance parameters vary freely by country. The data therefore cannot show that shocks and policy account for all differences. Please either support the claim, through variance decompositions, counterfactual swaps of shocks or policy rules, tests of further pooling restrictions, and an explicit treatment of cross-country shock correlation, or soften it. Replace 'could not reject' with Bayes-factor language. The sentence saying ρd and ρs are 'estimated precisely enough ... to reject' equality conflicts with the overlapping intervals in Table 4.B.

4. Determinacy. Eq. (7) applies only at a = 1, and at your estimates (λ > µ > 0) it would indicate determinacy. Eq. (8) applies only when λ = µ. Please verify determinacy numerically over posterior draws at the estimated a ≈ 5.8, report the posterior probability of determinacy, and present the exploratory determinacy-region results mentioned in Section IV.

5. Sample treatment. State whether 1979Q3–1982Q3 enters the full-sample estimates, and report the full-sample ranking with those quarters excluded. Justify or test the US-based 1979Q3 break date for the UK and Canada.

6. Interpretation. Reconcile the 'uniqueness is restored' language with an estimated dynamically indeterminate model whose dynamics are selected by a free η2 that is highly correlated with the supply shock (ρs,η2 of 0.63–0.79). A zero-covariance FM estimate would show how much of the fit depends on this. Please also:
- report and interpret the estimated steady-state manifold, including the negative long-run slope µ/(1−λ) implied by Eq. (5) at all estimates;
- support the claims that the data 'strongly favour' γ = 1 and that a = 5.8 is 'in line with previous studies';
- document data transformations and units: inflation construction, annualisation, monthly-to-quarterly conversion, and rate definitions.

7. Corrections.
- The full-sample margin is 62.8 log points by Table 3, not 32.
- Only two of the three Table 3.A gaps exceed 15.
- The post-Volcker start date differs between Section II and Appendix B.
- The Table 8.B US r̄ interval is unordered.
- The 'eight times' σs/ση2 statement does not hold for the UK.
- 'Federal funds rate' is used for what are 3-month bill rates.

We hope these comments help sharpen what is already a clear and interesting comparison.

## Revision path

(1) Identify the source of FM's advantage. Estimate a stationary-gap FM/belief-function variant and an NK model with a stochastic trend or drifting inflation target (plus indexation or habit), and report an unrestricted VECM/BVAR benchmark. Alternatively, narrow the title, abstract and conclusions to 'a cointegrated FM specification beats a minimal stationary NK specification'.
(2) Recompute MDDs with a second estimator such as bridge sampling. Report numerical standard errors, prior sensitivity (a, η, σs, and the r̄ upper bound) and prior–posterior plots.
(3) Document Kalman-filter initialisation for I(1) versus stationary models and show the density gaps are robust to a common treatment. Treat c_y consistently or estimate it, fix the gap sign convention, report implied gap paths, and explain the low post-Volcker growth slopes.
(4) State whether 1979Q3–1982Q3 is in the full sample, report a full-sample result excluding it, and test or justify the break date for the UK and Canada.
(5) Test or soften the cross-country attribution with variance decompositions or counterfactual swaps, further pooling tests and explicit cross-country shock correlation. Use Bayes-factor language consistent with Table 4.B.
(6) Verify FM determinacy numerically at posterior draws and report the exploratory determinacy-region results.
(7) Recast the uniqueness and belief-shock narrative. Estimate a zero-covariance FM. Report the estimated steady-state manifold and its negative long-run slope, and support or drop the claims about γ = 1 and a = 5.8.
(8) Document data construction and units for all three countries, and correct the numerical and date inconsistencies (62.8 vs 32, two vs three gaps >15, 1982Q4 vs 1983Q1, the unordered Table 8.B interval, the 'eight times' ratio, the fed funds wording).

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The paper offers a transparent, replicable likelihood comparison, and its qualitative result is consistent across countries and samples. The headline claims go beyond what the design can isolate. The comparison confounds the Phillips-curve replacement with the imposition of non-stationarity versus a stationary gap around a deterministic trend, and it uses a minimal NK benchmark. MDDs come from the harmonic-mean estimator with no numerical error or prior-sensitivity reporting. The cross-country conclusion that 'all differences' are due to shocks and policy follows from letting those blocks vary freely. There are also numerical inconsistencies, including a full-sample margin that appears to be about 63 log points rather than the reported 32. The project is salvageable with substantial additional analysis, so it is a resubmission case rather than a rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the Bianchi–Nicolò solution method for indeterminate DSGE models, Geweke's harmonic-mean estimator and DYNARE. The only new ingredients are estimating the trend within the Kalman filter and imposing cross-country parameter restrictions. |
| empirical | MEDIUM | Extending the FM vs NK likelihood comparison to the UK and Canada, with pooled private-sector parameters and sub-samples, is a bounded but real empirical advance. The magnitude of the evidence is in doubt because of the design issues noted. |
| theoretical | LOW | The theory section reproduces the earlier paper (FM equations, steady states, determinacy conditions) with only a correction of a previously mis-cited inequality and a modified treatment of sunspot covariances. |
| policy | LOW | The policy implications (permanent effects of demand management, central-bank conduct differing across countries) are asserted or referred to other papers. They are not derived or quantified here. |

Insight: LOW — The paper offers a stylised explanation of why FM fits better (static plus dynamic indeterminacy) and a simple decomposition into private-sector, shock and policy differences. These explanations are asserted rather than demonstrated with diagnostics, so illumination is limited.
Repair scope: 2 — The same estimation framework and data can be kept. The paper needs substantial new analysis: a stronger and fairer NK benchmark, robustness to trend and stationarity treatment, reliable MDD computation with prior sensitivity, symmetric determinacy treatment, and cross-country diagnostics. Most of this fits the current design, though it could change the headline results.
Revision path: (1) Show that the FM advantage is not just an artefact of imposing I(1) versus I(0) and a deterministic linear trend. Examples: allow stochastic or broken trends in potential output for both models, give NK a persistent-gap or trend-inflation specification, or report unit-root-robust diagnostics. (2) Add richer NK benchmarks (persistent cost-push or inflation-target shocks, indexation or habit) and a determinate FM variant. (3) Replace or supplement the modified harmonic mean with a more reliable MDD estimator (e.g. bridge sampling) and report numerical standard errors, prior-sensitivity analysis, and prior–posterior comparisons, especially for a and η. (4) Reconcile the numerical inconsistencies (full-sample gap of 32 vs about 63 log points, the sample start date, the malformed interval, and 'federal funds rate' wording). (5) Test or justify the break date for the UK and Canada, and check sensitivity to the excluded window. (6) Support the cross-country claim with variance decompositions or counterfactual exercises, check sensitivity to cross-country shock correlation, and temper the 'all differences' wording. (7) Verify determinacy conditions at the estimated parameters, not only in the special cases. (8) Narrow the explanatory claims, or test them directly.

### Theorist: OK

Verdict: RESUBMIT
The empirical exercise is coherent and the headline MDD ranking (FM ahead of NK) is large in the full and post-Volcker samples. The paper's interpretive claims go well beyond what the design supports, however. The FM-versus-NK comparison pits a nonstationary/cointegrated system against a minimal stationary NK model. The two sides also differ in the number of free shock parameters, and the comparison rests on a harmonic-mean estimator reported without error bounds. The cross-country attribution is by construction a residual: it comes from pooling three private-sector parameters while leaving all shock processes and policy parameters free. It is also overstated relative to the posterior intervals reported. The claims about determinacy and equilibrium uniqueness are supported neither by the stated conditions nor by the model as estimated. There are several verifiable numerical and textual inconsistencies. None of these defects is fatal to the project, but they require meaningful re-analysis and recalibration of claims.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimation machinery (Bianchi–Nicolò indeterminate-DSGE solution, Dynare MCMC, Geweke harmonic-mean MDD) is imported from prior work. The only additions are the one-step trend/measurement equation and the cross-country parameter-pooling design. |
| empirical | MEDIUM | Extending the FM-versus-NK comparison to U.K. and Canadian data, adding a constrained cross-country specification, and including both NK determinacy regions are useful, bounded advances. The sample, data and evidence base are standard and modest. |
| theoretical | LOW | The model, steady-state analysis, determinacy conditions and belief-function closure are reproduced from Farmer and Nicolò (2018) and Farmer (2012). The new content is the correction of the earlier misstatement and the explicit treatment of the sunspot covariances. |
| policy | LOW | Policy implications (permanent effects of demand management; the natural rate hypothesis fails) are asserted by reference to other papers. They are not derived or tested here. |

Insight: LOW — The paper offers a conjectured explanation for the FM model's fit. Dynamic indeterminacy is said to generate apparent price stickiness, and static indeterminacy is said to generate cointegration. The intuition is appealing, but it is asserted ('We believe') and is not isolated empirically. For example, the paper offers no counterfactual that switches off static or dynamic indeterminacy. The paper also does not examine what the estimated cointegration manifold implies.
Repair scope: 2 — Repair requires substantial work within the current framework. This includes a fairer set of NK benchmarks (e.g., allowing trending or time-varying inflation targets), robust MDD computation with prior-truncation correction and sensitivity checks, formal tests of the cross-country claim, and verification of the determinacy claims. A new model or data set is not needed.
Revision path: (1) Add stronger and fairer NK benchmarks and a model-free VECM/BVAR benchmark, so the FM/NK gap can be attributed to the Phillips-curve-versus-belief-function difference rather than to a unit-root versus stationarity restriction or to extra free shock parameters. (2) Report MDDs with a second estimator (e.g., bridge sampling or Chib–Jeliazkov) with numerical standard errors, correct for prior truncation in the determinate NK, and show prior sensitivity. (3) Replace the 'we could not reject' language with proper Bayes-factor reasoning, and test explicitly whether policy and shock parameters differ across countries. Soften 'all differences are due to shocks and policy.' (4) Document numerically the determinacy region for the estimated parameters (a≈5.8, λ≠µ) rather than citing conditions valid only for a=1 or λ=µ. (5) Reconcile the 'unique equilibrium' language with the sunspot shock and covariance parameters. Interpret the large ρ_{s,η2}. (6) Fix numerical inconsistencies (32 vs. 62.8 log points; '15 log points in three comparisons'; gap-sign definition; interval-overlap statements). (7) Report the estimated cointegrating relations and test their implications.

### Data_Scientist: OK

Verdict: RESUBMIT
This is a bounded empirical extension whose headline result, FM beating NK by large data-density margins, rests on a data construction that is not fully documented. The two issues that matter most are (i) the detrending and intercept calibration, which treats the models asymmetrically, and (ii) the stationary-NK vs. non-stationary-FM contrast, which can generate the density gap regardless of the Phillips-curve question. The cross-country 'shocks and policy rules explain everything' conclusion also assumes cross-country independence. Several numerical and sample-date inconsistencies reduce confidence in the reporting. None of this invalidates the project, and repairs are feasible with the same data and models.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The solution and estimation methods (Bianchi–Nicolò for indeterminacy, DYNARE MCMC, Geweke modified harmonic mean) are taken from prior work. The new ingredients are a one-step trend in the measurement equation and cross-country parameter constraints, which are incremental. |
| empirical | LOW | The contribution is an extension of an existing U.S. result to the U.K. and Canada, with a cross-country parameter-restriction test. It uses public data and is useful, but the confounds in the detrending and in data construction limit what the extension adds. |
| theoretical | LOW | Section III explicitly reproduces the model, steady-state and determinacy analysis from Farmer and Nicolò (2018). The only new items are a corrected determinacy inequality (footnote 7) and the treatment of the sunspot covariances. |
| policy | LOW | Policy implications (permanent effects of demand management, no natural rate) are asserted by reference to other papers. This paper does not estimate any policy counterfactual. |

Insight: MEDIUM — The paper offers a coherent conceptual story: static indeterminacy gives a cointegrated, non-stationary gap, and dynamic indeterminacy gives apparent price stickiness. It also gives a clear way to read cross-country differences as shocks plus policy rules. That story is not separated empirically from the stationarity/detrending difference between the models, so the illumination is bounded.
Repair scope: 2 — The repairs are re-estimation and robustness work within the existing data and models. They include documenting transformations, handling the trend/intercept consistently, adding NK variants with stochastic trends or drifting targets, reporting MDD numerical error, and relaxing cross-country shock independence. None requires a new paper.
Revision path: (1) Document every series transformation (levels vs. growth, annualisation, YoY vs. QoQ inflation, monthly-to-quarterly conversion of rates, seasonal adjustment, vintage) and show that units and timing are comparable across countries and consistent with the model's quarterly timing and with x_t = π_t + Δy_t. (2) Replace the OLS-calibrated intercept with a jointly estimated or consistently de-meaned trend, with a possible productivity-slowdown break, and report implied output gaps. Explain the low post-Volcker gy values for the U.K. and Canada. (3) Add NK benchmarks that allow equivalent non-stationarity (stochastic trend or drifting inflation target, or a stationary-gap FM variant) so that the FM advantage is not just unit-root vs. stationary. (4) Report MDD numerical standard errors across chains and alternative estimators (e.g. bridge sampling), and check prior sensitivity. (5) Allow correlated shocks across countries, or test the independence assumption, before concluding that differences are due to country-specific shocks. (6) Justify the 1979Q3 break for the U.K. and Canada, and fix the numerical inconsistencies (32 vs. ~63 log points, sample dates, table interval errors).

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The paper delivers a clear, replicable likelihood comparison whose qualitative ranking (FM above NK) is consistent across three countries and samples. The post-Volcker and full-sample margins are large. The debate sharpened my view. The best NK competitor in every sample is indeterminate and shares FM's η2 construction, so extra sunspot parameters do not explain the headline margin. The ranking therefore reflects the closing equation together with the I(1)/cointegrated structure it implies, and the authors' own Section VI explanation says as much. The design cannot attribute the gap to replacing the Phillips curve as opposed to allowing non-stationarity. The NK benchmark is minimal, with no trend inflation, indexation or stochastic trend. MDDs come from the harmonic-mean estimator with no error bounds or prior sensitivity. Likelihood initialisation for the I(1) versus stationary models is unreported, and the trend intercept is data-calibrated. The cross-country 'all differences' claim follows from leaving shock and policy blocks free. Several text–table inconsistencies are confirmed, including a full-sample margin of about 63 versus the reported 32. These problems materially weaken the interpretive claims but not the existence of a large fit advantage for this FM specification. The project is salvageable within the current framework with substantial additional estimation, so RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimation machinery is imported: the Bianchi–Nicolò solution for indeterminate models, DYNARE MCMC and Geweke's modified harmonic-mean MDD. The only new elements are placing the trend in the Kalman measurement equation (with the intercept calibrated) and imposing cross-country parameter restrictions. The harmonic-mean estimator and the calibrated intercept add fragility rather than methodological advance. |
| empirical | MEDIUM | Extending the FM-versus-NK density comparison from US data to the UK and Canada, across three samples and with pooled private-sector blocks, is a bounded but real empirical advance using standard tools. Its evidential force is limited by the stationarity confound, the minimal NK benchmark and unreported MDD precision. The margins are large in two of three samples. |
| theoretical | LOW | Section III explicitly reproduces the FM/NK model, the steady-state analysis and the determinacy conditions from Farmer and Nicolò (2018). New content is limited to a footnote correcting a previously mis-cited inequality and the treatment of the sunspot covariances. |
| policy | LOW | Policy implications (permanent effects of demand management, no natural rate) are asserted by reference to other papers. No counterfactual, impulse response or policy experiment is provided here. |

Insight: LOW — The static-plus-dynamic indeterminacy story (cointegration plus apparent price stickiness) is an appealing organising idea. It is asserted ('We believe') and never isolated empirically. The record shows that the best NK models are indeterminate and share FM's η2 construction. The operative contrast is therefore the closing equation and the I(1) structure it implies, not uniqueness or sunspot flexibility. The paper does not draw this out. It also does not examine what the estimated steady-state manifold implies (the long-run output–inflation slope µ/(1−λ) is negative at all estimates).
Repair scope: 2 — The same data, models and Bayesian framework can be kept. Repair needs substantial new estimation. This includes NK and FM variants that separate I(1) from the closing equation, a richer NK benchmark, a more reliable MDD estimator with numerical error and prior sensitivity, documented initialisation and data construction, break and sample-date checks, and a properly scoped cross-country claim. It could change how the headline is interpreted, but not the design.
Revision path: (1) Separate the Phillips-curve replacement from the unit-root/stationarity contrast. Estimate a stationary-gap FM variant, an NK model with a stochastic trend or drifting inflation target (plus indexation or habit), and ideally an unrestricted VECM/BVAR benchmark. Otherwise narrow the title and abstract to 'a cointegrated FM specification beats a minimal stationary NK specification'. (2) Replace or supplement the harmonic-mean MDD with bridge sampling or Chib–Jeliazkov. Report numerical standard errors, prior sensitivity (including the r̄ upper bound and the a prior), and prior–posterior plots. Use Bayes-factor language rather than 'could not reject'. (3) Document the Kalman-filter initialisation for the I(1) FM states versus the stationary NK states. Show the density gaps are robust to a common treatment of initial observations. Treat the trend intercept c_y consistently across models, ideally jointly estimated or with sensitivity to it. (4) State whether the full-sample estimates include 1979Q3–1982Q3. Report a break-robust full-sample check, and justify or test the 1979Q3 date for the UK and Canada. (5) Verify FM determinacy numerically over the posterior at a≈5.8 and λ≠µ. Report the posterior probability of determinacy and the exploratory determinacy-region results. Eq. (7) holds at the estimates when a=1, and Eq. (8) requires λ=µ, so neither applies. (6) Support or retract the 'all cross-country differences are due to shocks and policy' claim. Use variance decompositions or counterfactual swaps, pool additional blocks, and address cross-country shock correlation. (7) Correct the numerical inconsistencies (62.8 versus 32; two rather than three gaps above 15; 1982Q4 versus 1983Q1; the unordered Table 8.B interval; the 'eight times' statement; the 'federal funds rate' wording). Document the data transformations and units. (8) Report the implied output-gap paths and the long-run output–inflation relation implied by Eq. (5), and test the cointegration implications directly.

### Theorist: OK

Verdict: RESUBMIT
This is a clean, falsifiable likelihood comparison, and FM beats the best NK specification in every sample. The margins are about 63 log points in the full sample, 5 pre-Volcker and 141 post-Volcker. The debate sharpened what the evidence can and cannot support.

1. The best NK entry in every sample is the indeterminate model. It shares FM's reclassified forecast error η2 and its free covariances (Tables 3.B–3.C, Section IV). Extra shock flexibility therefore cannot explain the headline margins.
2. What remains different is the closing equation together with its unit-root consequence. The authors themselves attribute the FM advantage to static indeterminacy that mimics cointegration. The design never separates "belief function instead of Phillips curve" from "I(1) gap instead of stationary gap". The NK benchmark is also minimal, with no trend inflation, indexation or stochastic trend. Conclusions about "Keynesian economics without the Phillips curve" are therefore overbroad. The fit ranking itself remains informative.
3. The cross-country conclusion that "all" differences come from shocks and policy is not tested. Only a, ρ and η are pooled. Shock and policy parameters are free by country, and cross-country shock correlation is not addressed. I narrowed my own text-versus-table claim: the Table 4.B intervals do show some real cross-country differences, for example ση2 for the UK. The attribution problem and the ρd/ρs overreach remain.
4. The determinacy claim ("Taylor principle violated for all three countries") is not derived from displayed conditions. Eq. (7) is for a=1, and at the estimates λ>µ>0 it would imply determinacy. Eq. (8) needs λ=µ. The conclusion rests on an unreported numerical check.
5. Several measurement and computation choices are unreported or asymmetric:
   - the harmonic-mean MDD has no numerical standard errors;
   - the OLS-calibrated c_y and its sign convention are inconsistent;
   - the Kalman-filter initialisation for I(1) versus stationary states is not stated.
   These are unverified rather than demonstrated artefacts, so I weight them moderately.
6. Reporting errors are minor and fixable, although the headline "32" is wrong and should be about 63.

The work is salvageable within the current data and model framework, so the verdict is RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The tools are imported from prior work. The one-step trend and the cross-country pooling design are incremental. |
| empirical | MEDIUM | Extending the FM-versus-NK density comparison from the US to the UK and Canada, with a cross-country parameter-restriction contrast and sub-samples, is a useful but bounded empirical advance. The data are standard public series. Confounds in detrending, non-stationarity and benchmark choice limit what the extension establishes. |
| theoretical | LOW | The model, steady-state analysis and determinacy conditions are reproduced from the earlier paper. The additions are small. |
| policy | LOW | Policy messages (permanent effects of demand management, no natural rate) are asserted by reference to other work and are neither derived nor quantified here. |

Insight: LOW — The paper offers a coherent conceptual story. Static indeterminacy gives cointegration, dynamic indeterminacy gives apparent price stickiness, and cross-country differences are read as shocks plus policy rules. The story is asserted rather than demonstrated. The debate showed that the best NK benchmark shares FM's sunspot structure, which makes the operative difference the unit-root structure rather than the Phillips-curve replacement. The paper does not draw out or test this. It also never examines the implications of its own steady-state manifold, such as the negative long-run slope µ/(1−λ).
Repair scope: 2 — The same data and model family can be kept. Substantial new estimation work is needed:
- a fairer NK benchmark (stochastic trend, drifting target, indexation), plus a stationary-gap FM or other design that separates the unit-root contrast from the Phillips-curve replacement;
- a reliable MDD estimator with numerical standard errors and prior sensitivity;
- documented initialisation and detrending;
- tests of the cross-country attribution;
- numerical verification of determinacy.
The results could change, but the paper is not a different paper.
Revision path: 1. Separate the unit-root question from the Phillips-curve question. Estimate a stationary-gap FM or belief-function variant, and give NK a stochastic trend or drifting inflation target, with indexation or habit. Report an unrestricted VECM/BVAR reference. Since the best NK is already indeterminate with η2, concentrate on the closing-equation and I(1) contrast.
2. Recompute MDDs with a second estimator such as bridge sampling. Report numerical standard errors across chains, prior-sensitivity analysis, and prior-posterior comparisons for a, η and r̄, including whether r̄ hits its Uniform[0,0.1] bound.
3. Document the Kalman-filter initialisation for I(1) versus stationary states and show MDD robustness. Treat c_y consistently across models, with a sensitivity check. Fix the gap sign convention, report implied gap paths, and explain the low post-Volcker g_y for the UK and Canada.
4. Support or soften the cross-country attribution. Add counterfactuals or variance decompositions, test other pooling restrictions, address cross-country shock correlation, and replace 'could not reject' and 'estimated precisely enough to reject' language with Bayes-factor reasoning consistent with Table 4.B.
5. Verify determinacy numerically at the posterior draws (for example the posterior probability of determinacy), not via conditions valid only for a=1 or λ=µ. Report the exploratory determinacy results.
6. Recast the uniqueness and belief-shock narrative. Estimate a restricted-covariance FM to show how much of the fit depends on η2. Report and interpret the estimated cointegrating manifold, including its negative long-run slope.
7. Check the 1979Q3 break for the UK and Canada, and check the full-sample ranking excluding 1979Q3–1982Q3. Correct the numerical and date inconsistencies, including 32 versus about 63 log points, the two-versus-three >15 gaps, the unordered interval and the σs ratios.

### Data_Scientist: OK

Verdict: RESUBMIT
The paper offers a clear, tabulated likelihood comparison with a consistent qualitative result. The FM model has the highest density in all samples, and the post-Volcker and full-sample margins are large. The central interpretation goes beyond what the design identifies. The best NK competitor is itself indeterminate and shares FM's η2 structure, so extra sunspot parameters do not explain the gap. The remaining difference is the closing equation bundled with an I(1) versus stationary gap around one calibrated linear trend. Several data and measurement features are undocumented or asymmetric across the two model classes: transformations and units, the likelihood initialisation, the calibrated intercept alongside implausibly low estimated post-Volcker growth for the UK and Canada, and the full sample spanning the acknowledged break. MDDs rest on a harmonic-mean estimator with no error bounds, and posteriors hit prior bounds in places. The cross-country attribution is largely a by-product of freely varying shock and policy parameters. Reporting errors (32 vs ~63 log points, miscounted comparisons, an unordered interval, sample dates) reduce trust but are fixable. The large post-Volcker margin may well survive the checks, so the project is salvageable with substantial re-analysis of the same data and models.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The solution method (Bianchi–Nicolò), the estimator (DYNARE MCMC) and the MDD estimator (Geweke harmonic mean) are all imported. The only new ingredients are a trend placed in the measurement equation with a calibrated intercept, and cross-country parameter pooling. Neither is a methodological advance, and the calibrated intercept adds a concern. |
| empirical | MEDIUM | The paper extends the earlier US-only FM-vs-NK comparison to the UK and Canada. It adds a cross-country restriction test on the private-sector block and reports 18 densities across three samples, with NK estimated in both determinacy regions. These are new empirical facts built from public data with standard tools, so the advance is bounded but real. The data construction and detrending confounds noted in the issues limit how much the extension establishes. |
| theoretical | LOW | Section III explicitly reproduces the model, steady-state and determinacy analysis from the earlier paper. The new elements are the corrected determinacy inequality (footnote 7) and freely estimated sunspot covariances (footnote 8). |
| policy | LOW | Policy implications are asserted by reference to other papers. No counterfactual or policy experiment is conducted here. |

Insight: LOW — The static-plus-dynamic-indeterminacy story (VECM versus VAR; persistence from self-fulfilling beliefs) is coherent, and the pooled-private-sector, country-specific-shocks-and-policy decomposition is a clean organising idea. The story is asserted ('We believe'), not isolated. The best NK rivals are also indeterminate and share the same η2 structure, which undercuts the 'belief function restores uniqueness' narrative. The model's own long-run slope µ/(1−λ) is negative at the estimates and is never examined. Illumination is therefore limited.
Repair scope: 2 — The repairs are re-analysis within the current data and model family. They include documenting data transformations and likelihood initialisation, a consistent or jointly estimated trend, NK or FM variants that separate I(1) from the Phillips-curve replacement, MDD robustness (standard errors, an alternative estimator, prior and bound sensitivity), break-robust full-sample results, and rewording the cross-country attribution. This is substantial work but not a new paper.
Revision path: (1) Document every data transformation (inflation computed QoQ or YoY, annualised or not, rate units, monthly-to-quarterly conversion, vintage). Show that π, R, Δy and r̄ are in commensurate units across countries. Release code and data. (2) State the Kalman-filter initialisation for the I(1) FM state versus stationary NK states, and show that the density gaps survive a common treatment (diffuse or common training sample). (3) Replace the OLS-calibrated c_y with a jointly estimated or consistently demeaned trend, report implied gap paths, and explain the low post-Volcker g_y for the UK and Canada. (4) Isolate the source of the FM advantage: add a stationary-gap FM and an NK with a stochastic trend or drifting inflation target, plus an unrestricted VECM/BVAR benchmark. (5) Report MDD numerical standard errors and a second estimator (bridge sampling or Chib–Jeliazkov), prior-sensitivity checks, and a check on the r̄ upper bound. (6) Test the 1979Q3 split for the UK and Canada and report a full-sample estimate that excludes 1979Q3–1982Q3. (7) State whether shocks are independent across countries and test it. Weaken 'all cross-country differences' to what the pooled-block design supports. (8) Verify determinacy numerically at the posterior draws and reconcile the uniqueness language with the estimated η2 shock. (9) Fix the numerical and text inconsistencies: 32 vs 62.8 log points, 'three comparisons >15', sample start dates, the unordered Table 8.B interval, and overlapping-interval claims.

## Current issue record

### I000001 / version 1

Originator: Econometrician; stance: MAINTAIN
The FM–NK comparison confounds the Phillips curve with the unit-root structure. FM implies an I(1) output gap cointegrated with inflation and interest rates, while the NK model implies a stationary gap. The 'gap' is defined as the residual from a single linear time trend over 1961–2007 (Eq. 9), which is a strong restriction given well-known trend breaks (e.g. the 1970s productivity slowdown). Any misspecification of the trend appears as persistent, apparently non-stationary gap variation, which the FM-VECM can absorb and the stationary NK model cannot. The large log-density gaps (e.g. 140 post-Volcker) may therefore reflect unit-root versus trend-stationary restrictions rather than the replacement of the Phillips curve with a belief function. No NK variant with a flexible trend or unit-root component is estimated, nor any FM variant with a stationary gap, to isolate the source of fit.
The better fit of the FM model may come mainly from letting the data wander without a fixed anchor, while the NK model is forced to a rigid trend. That is not the same as showing that dropping the Phillips curve helps.
Severity: 7.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000002 / version 1

Originator: Econometrician; stance: MAINTAIN
The 'NK-model' benchmark is the minimal three-equation model with an AR(1) supply shock, an IS curve with a lagged real-rate term (η), and a Taylor rule with smoothing. It has no indexation, no persistent inflation-target or trend-inflation component, and no richer inflation-persistence mechanism. Over 1961–2007, inflation and nominal rates show large low-frequency movements (Figures 2–3), which this benchmark handles poorly. Showing FM beats this particular NK specification does not support the broad claim of Keynesian economics 'without the Phillips curve', or that the FM-model outperforms NK modelling in general.
The paper beats a bare-bones version of the standard model. It does not show that the belief-function approach beats a reasonably flexible standard model.
Severity: 6.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
All model rankings rest on log marginal data densities from Geweke's modified harmonic-mean estimator, which is known to be unstable (potentially infinite variance) when posteriors are non-elliptical. No numerical standard errors, replication across chains, or alternative estimators are reported. Marginal data densities depend directly on priors, and the paper uses model-specific priors (e.g. prior on a with 90% interval [2.67,4.32] versus FM posterior [5.22,6.55]; η prior Beta(0.9,0.05)). No prior-sensitivity analysis is reported. Evidence for the constrained versus unconstrained specifications (differences of 13–35 log points in FM) is likewise prior-dependent, and prior-posterior conflict suggests the priors are not neutral. The narrowest margin, 5 log points in the pre-Volcker sample, is especially fragile.
The headline numbers come from a computation method that can be unreliable, and they also depend on how the prior beliefs were chosen. The paper gives no evidence on how stable these numbers are.
Severity: 6.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
Reported numbers are internally inconsistent. The full-sample FM advantage is stated as 32 log points (and 'more than 30' in the abstract), but Table 3 gives FM constrained 5466.5 against best NK 5403.7, a difference of about 62.8. The pre-Volcker (5.1) and post-Volcker (141.4) differences match the text. The post-Volcker sample is described as starting 1982Q4 in Section II but 1983Q1 in Appendix B. Table 8.B reports ¯r for the US as 0.084 with a 90% interval of [0.060, 0.010], where the upper bound is below the lower. The FM and NK equations and text refer to the 'federal funds rate' while the UK and Canada use T-bill rates.
Some numbers in the text and tables do not match each other, so readers cannot be sure which are right.
Severity: 3.0; confidence: 8.5
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The second headline finding, that cross-country differences are 'well explained by' or 'all' attributable to shocks and central-bank behaviour, is not tested. Policy-rule parameters, shock persistence and volatilities, and sunspot covariances are left free for each country. They can therefore absorb any cross-country difference in the data, so the 'equal private-sector' result mainly says that a three-parameter private block (a, ρ, η) is not needed to vary. Equality is assessed only through MDDs. There is no variance decomposition, counterfactual swapping of shocks or policy rules across countries, or any test of the claimed attribution. The UK and Canada are small open economies modelled as closed, and cross-country shock correlation (e.g. oil shocks, US monetary spillovers) is not modelled; if independence across countries is assumed in the joint likelihood, the evidence is overstated. The wording 'all of the cross country differences' is stronger than the evidence.
Because the shock and policy settings were allowed to differ freely by country, they will absorb whatever differs. The paper has not shown that these really are the reasons the countries differ.
Severity: 6.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The treatment of determinacy is asymmetric and not verified at the estimates. FM priors are placed entirely in the indeterminacy region, and the claim that the determinacy-region likelihood 'is zero' is reported only from unpresented exploratory US estimates. NK is estimated in both regions. The reported FM 'Taylor principle' conditions (Eqs. 7–8) are derived only for special cases (ρR=0, η=0, a=1 or λ=µ), yet are used to conclude that the condition is violated at estimates with η≈0.92 and ρR≈0.6–0.9 and λ≠µ. Footnote 7 also notes that a previous version of this inequality was mis-stated. The determinacy classification of the estimated FM model in each country is therefore not demonstrated.
The paper says its model is indeterminate in all three countries, but it forces that in the prior and checks it with formulas that do not apply to the estimated parameter values.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000007 / version 2

Originator: Econometrician; stance: MAINTAIN
The FM model has a sunspot forecast-error shock η2 with its own variance and three free correlations, so it has four shocks and only three observables. The posteriors show high ρ_{s,η2} (0.72, 0.79, 0.63), so η2 acts largely as a rotation of the supply shock. The indeterminate NK model shares this structure, so extra flexibility cannot by itself explain the FM advantage over the best NK competitor. It could still explain the advantage over determinate NK, and the paper's comparison with that model is therefore not a pure Phillips-curve contrast. No restricted-covariance FM (zero correlations, as in the earlier paper), prior–posterior comparison or identification diagnostic is reported. The paper therefore cannot say how much of the fit, and of the 'belief' interpretation, depends on the freely estimated contemporaneous inflation response (footnote 8).
The extra adjustable shock in the FM model is shared by the best rival model, so it does not explain the headline win. But the paper still does not show that this shock is a genuine 'belief' shock rather than a re-labelled supply shock.
Severity: 3.5; confidence: 4.2
Late: False; later valid response opportunities: 2

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
The intercept of the trend (cy) is 'calibrated' from country-specific least-squares regressions of log GDP on a time trend, then treated as fixed in estimation, while the slope is estimated. This uses the data twice, and the uncertainty in the intercept is ignored in the posterior and in the MDD. The justification is that the intercept is not identified under FM, but it is unclear whether the same procedure is applied to NK, where it is identified, and whether this gives either model an advantage. The calibrated intercepts shift across samples (Tables 1, 5, 7), so the gap's level anchor differs, which matters in a model where the gap level is hysteretic.
A key trend number is fixed using the same data that is later used to evaluate the models, and its uncertainty is ignored.
Severity: 4.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Econometrician; stance: MAINTAIN
The sample split uses the US break date (1979Q3) for all three countries, with a 1979Q3–1982Q3 exclusion. Break evidence is cited only for the US (Beyer and Farmer, 2007). The UK and Canada had different monetary regimes (e.g. changes in the UK in the 1970s and 1990s, and inflation-targeting regimes in the early 1990s). No tests of structural breaks for these countries or sensitivity to alternative break dates are reported. This affects the sub-sample rankings (including the narrow 5-point pre-Volcker margin) and the claim that the same private-sector block applies in each sub-period. The sample also ends in 2007 to avoid the zero lower bound but excludes ZLB episodes without evidence on sensitivity.
The same US-based dividing date is applied to Britain and Canada without checking that it suits them.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: Econometrician; stance: MAINTAIN
Several explanatory statements are asserted without evidence. (i) The reason FM outperforms ('static and dynamic indeterminacy') is not tested by switching either property off. (ii) The claim that 'the data strongly favour' γ=1 is not accompanied by reported estimates or densities. (iii) The claim that η=0.92 is 'significantly different from 0' and that the data 'strongly prefer' the generalised IS curve is weak since the prior (Beta(0.9,0.05), 90% interval [0.81,0.97]) already excludes zero and is centred near the posterior. (iv) The parameter a = 5.8 is described as 'in line with previous studies' without citation, and is far from the prior mean.
The paper tells a story about why its model works, but it does not run the checks that would confirm the story, and some estimates mostly repeat the prior.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000011 / version 2

Originator: Theorist; stance: MAINTAIN
The FM-versus-NK ranking is confounded. The FM reduced form is a VECM allowing an I(1) output gap, inflation and rates. The NK counterpart, including the indeterminate version, has a unique steady state and a stationary gap around a linear trend and constant r̄. The best NK entries in Table 3 are indeterminate and share FM's sunspot-shock structure. So the extra η2 parameters are not what separates FM from the best NK. The remaining difference is the closing equation together with the unit-root structure it implies. In 1961–2007 inflation and rates show large low-frequency movements (Figs. 2–3), and the NK benchmarks have no trend inflation, time-varying target, indexation or habit. The MDD gap therefore cannot be attributed to a belief function replacing the Phillips curve as opposed to allowing non-stationarity. No stationary-gap FM, stochastic-trend NK or unrestricted VECM/BVAR benchmark is reported. The conclusion that Keynesian economics 'without the Phillips curve' is preferred is correspondingly overbroad.
The favoured model can handle drifting data and the rival model cannot by construction, and the rival is a bare-bones version. A win here does not show the belief function beats the Phillips curve.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000012 / version 2

Originator: Theorist; stance: NARROW
The conclusion that 'all of the cross country differences' are due to shocks and monetary policy is not identified. Only three private-sector parameters (a, ρ, η) are pooled. Trend growth, shock persistences, shock variances, covariances and Taylor-rule parameters are all country-specific. They can absorb any misspecification in the pooled block. A higher MDD for the constrained model reflects an Occam penalty on a small block and is not a test that private-sector behaviour is the same ('could not reject'). No variance decomposition, counterfactual swapping of shocks or policy rules, or test of the other pooling restrictions is reported. The text's claims about statistical differences are only partly supported by Table 4.B. Some shock and growth parameters do differ across countries (for example UK ση2 0.013 versus US 0.006 and Canada 0.008). But the claim that ρd and ρs are 'estimated precisely enough to reject' equality conflicts with their heavily overlapping 90% intervals (ρd 0.71, 0.70, 0.80; ρs 0.95, 0.93, 0.94). In NK pre-Volcker the unconstrained model has the higher MDD (2082.7 versus 2079.4), which weakens the pooling claim for NK.
The paper pools only a few parameters and lets every shock and policy parameter vary freely, so it cannot show that shocks and policy alone explain cross-country differences. Some of its statements about which parameters differ are not matched by its own intervals.
Severity: 6.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000013 / version 1

Originator: Theorist; stance: MAINTAIN
Marginal data densities are the sole model-selection criterion, yet they are computed with Geweke's modified harmonic-mean estimator. This estimator is notoriously unstable for non-Gaussian or irregular posteriors, which indeterminate, near-unit-root DSGE posteriors are likely to be. No numerical standard errors, alternative estimators, or convergence diagnostics are reported. Priors are consequential for MDDs, and none of the following is shown: sensitivity analysis, any adjustment for truncating the NK prior to the determinacy region, or whether the priors are equally informative across models. The pre-Volcker FM advantage (5.1 log points) is small and may be inside estimator error. Several priors appear to conflict with the data. The posterior for a (5.8, [5.22, 6.55]) lies outside the prior 90% interval [2.67, 4.32], and the footnote-6 claim that imposing β = 1/(1+ρ) would strengthen the results is not documented.
The headline numbers come from a measurement method that is known to be unreliable, and no error bars or robustness checks are shown. The smallest gap (5 log points) could easily be noise.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000014 / version 2

Originator: Theorist; stance: NARROW
Section III.B–C says that modelling beliefs as a new fundamental 'resolve[s] both dynamic and static indeterminacy' and that 'equilibrium uniqueness is restored'. The estimated FM model is nonetheless dynamically indeterminate and requires a freely estimated forecast-error shock η2 with its own variance and unrestricted covariances (ρ_{s,η2} = 0.72, 0.79, 0.63). The belief function with γ=1 selects only the steady-state manifold. The dynamics are pinned down by the estimated ση2 and the covariances. The best NK competitor is also indeterminate and uses the same η2 construction. The operative contrast in the headline comparison is therefore not 'unique versus indeterminate'. It is a belief-function closing equation versus a Phillips curve, between two indeterminate models. The abstract and Section III framing, including the 'prices are sticky because people believe' mechanism, should be recast accordingly. No restricted-covariance FM (zero covariances) or identification diagnostic separates the sunspot/belief interpretation of η2 from a reduced-form free inflation innovation correlated with supply shocks.
The paper says the belief function gives a unique equilibrium, but the estimated model still needs a free extra shock, and the best rival model needs the same one. The wording about uniqueness and a belief-driven sticky-price mechanism overstates what is shown.
Severity: 4.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000015 / version 1

Originator: Theorist; stance: MAINTAIN
The claim that the FM Taylor principle is violated in all three countries is not backed by a derived condition that applies to the estimated parameters. Condition (7) is stated only for a = 1 and is only sufficient. Condition (8) is valid only for λ = µ. The estimates have a ≈ 5.8, λ ≈ 1.3–1.5 and µ ≈ 0.26–0.51, so λ ≠ µ and a ≠ 1. The text says it 'found' violation but shows no calculation, eigenvalue check, or posterior probability of the determinacy region. The statement that the likelihood mass in the determinacy region 'is zero' rests on unreported 'exploratory estimates.' The priors are in any case placed in the indeterminacy region by design, so finding indeterminacy partly reflects the prior and sampling restriction. A sufficient condition cannot establish violation in general.
The paper says the central banks fail the stability test for the FM model, but the formulas it gives do not apply to its estimated numbers, and the numerical check is not shown.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: Theorist; stance: MAINTAIN
The measurement of the output gap is inconsistent and data-dependent. Eq. (9) defines y_obs = c_y + g_y t + y, so the gap is log GDP minus trend. Section III.A defines the gap as 'the difference between the estimated trend and the logarithm of real GDP,' the opposite sign. The intercept c_y is not estimated but calibrated by country-specific least-squares regressions on the same sample, 'to improve convergence' (footnote 10). The slope is estimated jointly. Because the FM output gap is I(1), the trend–gap split is not identified, and the calibrated intercept effectively chooses a reference path for the gap. The same data then enter the likelihood, and the MDD is conditioned on a data-dependent choice that is not penalised. Whether the same calibrations are applied identically in the NK models, and how the MDD comparison depends on c_y, is not shown. The text also says the gap is 'the residual of a regression,' which is not what the joint estimation does.
The way the output gap is built is described inconsistently, and part of it is chosen by fitting the same data used to compare the models. That could affect the comparison.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000017 / version 2

Originator: Theorist; stance: NARROW
Several quantitative statements do not match the tables. (i) The abstract and Section V give the FM advantage over the best NK alternative in the full sample as 'more than 30'/'32 log points'. Table 3 gives 5466.5 (FM constrained) versus 5403.7 (best NK, constrained indeterminate), about 62.8. (ii) The text says that 'in three of the model comparisons' in Table 3.A the constrained model beats the unconstrained by more than 15 log points. The gaps are 18.5, 13.1 and 34.9, so only two exceed 15. (iii) The post-Volcker sample starts in 1982Q4 in Section II but 1983Q1 in Appendix B. (iv) Table 8.B reports a US r̄ interval [0.060, 0.010] that is not ordered. (v) Section V says σs is 'eight times larger' than the policy shock and ση2. Table 4.B gives σs/ση2 of about 9 (US), 5 (UK) and 7 (Canada). The pre-Volcker and post-Volcker margins (5.1 and 141.4) match the text.
Some numbers quoted in the text, including the headline full-sample gap, do not match the tables. They are fixable but reduce confidence in the reporting.
Severity: 3.0; confidence: 8.5
Late: True; later valid response opportunities: 0

### I000018 / version 1

Originator: Theorist; stance: MAINTAIN
The paper does not examine the empirical implications of its own steady-state manifold. From Eq. (5) the long-run relation is π̄ = (r̄−ρ)/(1−λ) + [µ/(1−λ)] ȳ. With the estimated λ > 1 and µ > 0 the slope µ/(1−λ) is negative, so permanent increases in the output gap are associated with permanently lower inflation. That is an inverse long-run relationship that sits uneasily with a Keynesian narrative about demand-driven employment. The paper does not report the implied cointegrating vectors, test the cointegration restrictions, or show the hysteresis and permanent-effects predictions that motivate the model. The explanation offered for why FM fits better ('we believe') is therefore not tied to testable implications of the estimated model.
The model implies a particular long-run link between output and inflation, and the paper never checks what the estimates imply for it. Its explanation of why the model fits better stays speculative.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The output gap is the residual of log GDP on a linear trend. The intercept c_y is fixed from a country-specific OLS regression on the same data, and the slope g_y is estimated jointly. This double use of the data pairs an OLS intercept with a different slope, and the pairing is only tolerable if the gap is I(1), as in the FM model. A stationary NK gap cannot absorb such a mismatch. The reported slopes look inconsistent with sample growth in some subsamples, e.g. post-Volcker g_y of about 0.004 for the U.K. and Canada against 0.008 full-sample and 0.011 pre-Volcker for Canada. If the trend is poorly matched to the data, the implied 'output gap' drifts, which favours the non-stationary model. The footnote says the calibration was chosen 'to substantially improve convergence', and the time origin used for each subsample is not specified.
The trend line used to define the output gap is partly fixed from the data and partly estimated, and some estimated growth rates look too low. A model that lets the gap wander forever can live with this, whereas the competing model cannot.
Severity: 6.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000020 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The NK models imply a stationary gap and a unique stationary steady state, while the FM model has an I(1) gap and a continuum of steady states. Inflation and nominal rates are fitted in levels over 1961–2007 with a single constant-slope trend and no drifting inflation target or trend break. The data-density gap can therefore reflect stationary vs. unit-root dynamics, which the authors acknowledge in the conclusion, not the belief function vs. the Phillips curve. Without a stationary-gap FM or a non-stationary NK benchmark, the title claim 'evidence for Keynesian economics without the Phillips curve' is not isolated. The result is also sensitive to priors that differ across models, e.g. the FM priors that place the model in the indeterminacy region and the supply-shock prior σ_s of 0.1, which is justified by pre-Volcker oil shocks but applied to all samples.
The better-fitting model is the one that allows the data to wander permanently. The paper does not show that the benefit comes from replacing the Phillips curve, as opposed to simply allowing non-stationarity.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000021 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The data transformations are undocumented, and the sources are heterogeneous. U.S. CPI is a price index (CPIAUCSL), while the U.K. and Canadian CPI series IDs are OECD series that may already be growth rates. The paper never states how inflation is computed (QoQ vs. YoY, annualised or not), what the units of the interest rates are, or how the monthly Canadian IMF T-bill series (INTGSTCAM193N) is aggregated to quarters. The U.S. series is a secondary-market bill rate and the U.K. series an OECD treasury yield. The model equations treat R_t, π_t and the quarterly Δy_t as commensurate (e.g. x_t = π_t + Δy_t, and prior ranges for r̄ in [0,0.1]). A YoY inflation measure would induce overlapping-window serial correlation that the model does not contain. The model refers to the 'fed funds rate' while T-bill rates are used. Cross-country inconsistencies in construction would spuriously show up as country differences in shocks or policy coefficients.
The paper does not say how inflation and interest rates were turned into the model's variables, and the three countries use different source series. If they were built differently, some 'cross-country differences' could just be measurement differences.
Severity: 5.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: Data_Scientist; stance: MAINTAIN
All model comparisons use Geweke's modified harmonic mean estimator. This estimator is known to be unstable for non-Gaussian or multimodal posteriors, which is plausible here given indeterminacy-region priors, boundary parameters and sunspot covariance parameters. No numerical standard errors, multiple-chain checks, or alternative estimators are reported. Some conclusions rely on small differences: the pre-Volcker FM edge is only about 5 log points, and one NK comparison (unconstrained vs. constrained, −3.3) goes the other way. The claim that parameters 'could not be rejected' to be equal across countries is also inferred from MDD differences, not from a formal test.
The model scores come from an estimator that can be noisy, and no check of that noise is given. This matters most for the small differences, such as the pre-1979 sample.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000023 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The joint three-country estimation and the conclusion that 'all of the cross country differences ... can be attributed to differences in shocks and to the way that central banks responded' depend on an unstated treatment of cross-country shock covariance. If the likelihood treats the country blocks as independent given common private-sector parameters, then global shocks (oil price shocks, the source of the large σ_s highlighted in the text) are modelled as separate country shocks, which can inflate the evidence for the constraint. Not rejecting equality of private-sector parameters in an MDD comparison does not establish that those parameters are the same, nor that shocks and policy account for all differences. Other candidate causes are not tested, including the policy-regime break date, the shock sequences and measurement differences.
The paper says differences between countries are due only to their shocks and central bank behaviour. It does not say whether the three countries' shocks are allowed to be correlated, even though they all faced the same oil crises.
Severity: 5.5; confidence: 4.5
Late: False; later valid response opportunities: 4

### I000024 / version 1

Originator: Data_Scientist; stance: MAINTAIN
There are several internal inconsistencies in the reported numbers and dates. (a) The abstract and Section V state a full-sample FM advantage of '32 log points'/'more than 30', but Table 3.A's constrained FM (5466.5) minus the best NK (5403.7) is about 62.8. (b) The second subsample is given as starting 1982Q4 in Section II and 1983Q1 in Appendix B. (c) The text says that in three comparisons in Table 3.A the constrained model beats the unconstrained by more than 15 log points, but the FM differences are 18.5, 13.1 and 34.9. (d) Table 8.B reports ¯r for the U.S. as 0.084 with interval [0.060, 0.010]. (e) The text says the AR parameters are estimated 'precisely enough ... to reject' equality, which reads as a missing negation, given the overlapping intervals.
A few numbers and dates in the text do not match the tables, including the headline gap in the full sample.
Severity: 3.0; confidence: 8.5
Late: False; later valid response opportunities: 4

### I000025 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The sample split at 1979Q3 and the excluded window 1979Q3–1982Q3 are justified by a structural break test (Beyer and Farmer) on U.S. data and the Volcker disinflation. The same dates are applied to the U.K. and Canada without testing, although the central-bank regimes and inflation timing differ and the paper's thesis is that policy conduct differs by country. The 'pre-' and 'post-Volcker' labels therefore may not correspond to U.K./Canadian regimes. The exclusion rule is justified by money-growth targeting at the Fed only. The excluded quarters are also high-inflation observations, which affects subsample comparisons.
The pre/post split is based on a U.S. event and is applied to the U.K. and Canada without checking that it fits them.
Severity: 3.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000026 / version 1

Originator: Econometrician; stance: MAINTAIN
The MDD comparison between a model with an I(1) output gap (FM) and a stationary one (NK) depends on how the Kalman filter initialises the non-stationary states. The unconditional variance is infinite for I(1) states, so the likelihood and the marginal data density depend on an arbitrary or diffuse initial-state choice. The manuscript does not say how initial conditions are set for FM versus NK, or whether the same convention is applied. Together with the OLS-calibrated trend intercept (a 'reference path for the output gap', footnote 10), the initial conditions determine the first observations' contribution to the likelihood. They therefore affect log-density differences of tens of points and are not penalised or reported. No sensitivity of the FM–NK density gap to the initialisation convention or to the first observations is shown.
One model lets the output gap wander permanently and the other does not. How the model is started up at the first data point can change the score of the wandering model, and the paper does not say how this was handled.
Severity: 5.0; confidence: 4.0
Late: False; later valid response opportunities: 2

### I000027 / version 2

Originator: Econometrician; stance: NARROW
The abstract's 'preferred specification' margin comes from the full sample, described as 1961Q1–2007Q4. Section II says 1979Q3–1982Q3 is dropped from the sub-samples because Fed money-growth targeting is 'inconsistent with our formulation of the central bank reaction function'. The paper does not say whether those quarters are excluded from the full-sample estimation. The full-sample models also impose a single policy and private-sector parameter set across the break the authors themselves date. If the quarters are included, a non-stationary model with a free sunspot shock can absorb the regime shift as permanent shocks, whereas a stationary single-regime NK cannot. The full-sample log-density gap (about 63 by the tables) is then not clean evidence about the belief function versus the Phillips curve. No full-sample estimate excluding these quarters, and no break-robust specification, is reported.
The paper says one stretch of the early 1980s cannot be described by its interest-rate rule and drops it in the sub-samples. It does not say whether that stretch is kept in the full-sample comparison it highlights, and it does not show the result holds either way.
Severity: 4.0; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000028 / version 1

Originator: Theorist; stance: MAINTAIN
The log marginal data densities of an I(1)-gap model (FM) and stationary models (NK) are compared without any description of how the likelihood is initialised. For the nonstationary FM state, the Kalman-filter initial condition is not the unconditional distribution. It requires a diffuse or arbitrary initial variance or an assumed initial state. The unit-root component's level at the start of each sample is the very hysteresis object the model emphasises. The log-likelihood level, and hence the MDD, can shift by tens of log points with that convention. The stationary NK models have a well-defined initial distribution, so the treatment is not symmetric. The post-Volcker sample begins after a three-year exclusion window, so its initial gap is unrelated to the pre-window path, and the intercept cy is calibrated by OLS on the subsample. The paper does not say whether the same cy and the same initialisation are used for the NK models, how the first observations enter the likelihood, or whether the MDD is robust to this choice. The very large post-Volcker margin (about 141 log points) and the implausibly low UK and Canadian gy there (0.004) are exactly where such an artefact would matter most. Without this information the log-density gaps are not shown to be comparable across a unit-root and a stationary model.
Comparing a model whose key variable can wander forever with one that cannot requires care about where each model starts. The paper does not say how this was handled. Part of the score gap could come from the starting-point convention.
Severity: 5.5; confidence: 4.5
Late: False; later valid response opportunities: 2

### I000029 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The paper does not say how the likelihood is initialised for the nonstationary FM model versus the stationary NK model. FM states are I(1) or have a continuum of steady states, and the intercept c_y is calibrated 'to improve convergence'. Under a Kalman-filter likelihood, the density of the first observations depends heavily on the prior for the initial state. A stationary model uses its unconditional distribution. A unit-root model needs a diffuse, or arbitrary, initialisation anchored on the OLS-calibrated gap path. The reported log marginal data densities (e.g. 141.4 post-Volcker) are comparable only if both models condition on the same data with comparable treatment of initial observations. Neither the initial-state treatment nor the number of presample observations used is reported, and no check is given that the FM-vs-NK gap survives conditioning on a common training sample. With only three observables and 3.7 to 4.7 decades of data, a mismatch in how the first few quarters are scored could contribute materially to the headline gaps. The calibrated c_y fixes the level of the initial gap in FM, but in stationary NK it is just a mean.
The paper does not say how each model's starting point is handled when computing the fit score. A model that can drift forever and one that must return to a fixed anchor are not scored on equal terms unless the start is treated the same way.
Severity: 6.0; confidence: 4.0
Late: False; later valid response opportunities: 2

### I000030 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The headline 'more than 30 log points' result comes from the full 1961Q1–2007Q4 sample (Table 3 full-sample row). This is the sample that spans the policy break the authors acknowledge, with a single-regime Taylor rule, and apparently the 1979Q3–1982Q3 quarters that they exclude from the sub-samples because that period 'is inconsistent with our formulation of the central bank reaction function'. The text does not say whether those quarters are dropped from the full-sample estimation. A nonstationary FM model can absorb a regime shift in the inflation and interest-rate level through its I(1) component, whereas a stationary single-regime NK model cannot. The full-sample gap (about 63 in the tables) can therefore partly reflect an unmodelled break and the excluded money-targeting episode, rather than the belief function versus Phillips curve. No comparison is given of the full-sample gap against what sub-sample models imply. The sub-sample gaps are 5.1 and 141.4, and the sub-sample log densities are not additive with the full-sample one because the observations differ.
The paper's headline comparison uses the whole period, which includes a policy regime change and perhaps a stretch that the authors themselves say their model cannot describe. The model that can drift may simply cope better with that.
Severity: 4.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000031 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Several posteriors sit at or near prior bounds, and the paper gives no information to show that this does not drive the log densities. The prior for the Taylor-rule intercept r̄ is Uniform[0,0.1]. In the post-Volcker FM estimates, Canada's r̄ is 0.082 [0.057, 0.100], with the upper end at the prior bound. The US interval is printed as [0.060, 0.010], which is unordered and probably a typo for 0.100, which would also put the US at the bound. The post-Volcker US mean (0.084) is much larger than the full-sample (0.012) and pre-Volcker (0.019) values. r̄ is not separately interpretable. By Eq. (5), it combines with the level of the I(1) gap, whose anchor is the OLS-calibrated c_y, so a large r̄ may offset a gap level far from zero. This is consistent with the concern about the calibrated intercept in I000019 and I000008. The units of r̄, π, R and g_y (annualised or quarterly) are not stated, so a unit mismatch cannot be excluded (see I000021). The σs prior (90% interval [0.06, 0.15]) also sits above the full-sample posteriors (0.053–0.063). No prior–posterior plots, no summary of implied gaps, and no check of MDD sensitivity to widening the r̄ bound are reported. Truncation at a bound makes the MDD depend on the prior's support, and this matters most in the post-Volcker sample where the margin is largest.
Some estimated values press against the edge of their allowed range, and the paper does not show whether this changes the model-fit scores. The units and the implied output gap are also not reported, so a reader cannot tell if the values are sensible.
Severity: 3.5; confidence: 4.0
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 15

Total tokens: 1349973

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
