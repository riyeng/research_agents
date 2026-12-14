# exp-12 review: COMPLETE

Run: 20261107_015611_a77249ad7a
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A well-chosen setting and a novel daily, bill-level dataset (benchmarked to OIS, with repo and discount-note cross-checks) produce credible descriptive facts about how Treasury bill pricing, sovereign CDS and liquidity co-moved around the 2011 and 2013 debt-limit breach dates. They also yield a useful hypothesis linking illiquidity to whether at-risk collateral can be distinguished. The headline claims go further than the evidence: separable 'safety always / liquidity only in impasses' effects, causal erosion, an information-sensitivity tipping point, and a pooling-versus-separating contrast. These rest on unclustered inference with date-level regressors, significance-difference reasoning, ex ante window dummies, an undocumented normalization across a data break, common-slope pooling, and an unvalidated decomposition. Empirical novelty is medium, methodological and policy novelty low, theoretical novelty none, and insight medium. The repairs can be made with existing data (scope 2), so the paper should be revised and resubmitted.

## Rationale

Basis of this synthesis. The supplied manuscript text is truncated partway through Section 5.2.2, so Section 6, the tables and the appendices are not visible here. Table values below are taken from the reviewers' locators. Several points are directly checkable in the visible text:
- standard errors are described only as 'robust';
- footnote 16 asserts 'quantitatively similar' bootstrapped errors without giving details;
- footnote 12 describes sub-sample normalization 'dividing by the variance' around a 2012 break;
- footnote 10 excludes CMBs partly because one 'would likely boost our estimates of the erosion';
- the 1-SD effect statements (0.95 bp and 1.6 bp) appear in the text;
- the paper claims 'to be the first to provide evidence for informational sensitivity' of T-bills.

All debate rounds and all three POST assessments completed (status OK). No issues were retracted. All three POST assessments recommend RESUBMIT with repair scope 2.

Strengths. All reviewers agree on the strengths. The paper uses a well-chosen setting: two episodes in which the safety of Treasuries was in question, studied with a daily CUSIP-level bill panel benchmarked to maturity-matched OIS. The case for OIS over the CP benchmark used in prior debt-limit work is argued. Repo and agency discount-note cross-checks are added. The authors are candid about puzzles, including the poorly explained 2011 erosion and the non-additive components. The strongest credible contribution is descriptive: bills maturing just after the breach dates repriced sharply relative to OIS; that repricing co-moved with CDS and, especially in 2013, with bid-ask widening; and the 2011/2013 contrast yields a testable hypothesis about collateral distinguishability.

Soundness. The current issue versions converge on a cluster of problems that bear on the headline claims.

(1) Inference (I000001, I000010, I000017; possible duplicates raised independently by three reviewers, unrebutted). The key regressors vary only by date. Yet inference treats 24,494 CUSIP-day rows as independent, with only robust SEs. Table 3 replicates a date-level dependent variable, and window interactions are identified from about 22 days per episode. The significance of essentially every headline contrast is therefore not established.

(2) The separability headline (I000003, I000009, I000023, all narrowed after debate; I000033 is a related wording point). 'Safety at all times; liquidity only during impasses' is read from significance-versus-insignificance patterns. The Table 2 col. 4 interaction interval contains both 'equal safety effect in window' and 'zero total in-window safety effect', and no net or equality tests are reported. The debate usefully corrected an earlier reading. Because CDS predicts bid-ask changes in the window, the shrinkage of the CDS loading once liquidity is added is what the paper's own mediation mechanism predicts, so it is not a contradiction. The current concern is that the abstract states separable effects the table cannot apportion.

(3) Identification (I000002). Yields, CDS and bid-ask spreads respond to the same news, and the windows contain other shocks (the downgrade, the shutdown, the European crisis). The estimands are therefore conditional co-movements, not effects. The debate weakened only the 'mechanical identity' variant (A000001, A000008; I000019 narrowed); common-shock and reverse-causality co-movement remain.

(4) Information sensitivity and thresholds (I000007, I000011, I000025). The tipping point is represented by an ex ante window dummy. The large-CDS-change effect vanishes once that dummy is included. A higher CDS level in 2011 coincides with milder illiquidity, so the 'necessary but not sufficient' reading rests on n=2.

(5) Pooling versus separating (I000006, I000012, I000026; I000027 narrowed). Table 4 uses all bills rather than at-risk bills. The debate showed that the implied 2013 total repo association (about 0.083) is above the normal-times slope. The table therefore indicates attenuation rather than decoupling, the contrast is significant only at 10% with unclustered errors, and the 2011 market-structure assertion is uncited. On the discount notes, the originator corrected their own reading: post-resolution excess yields are compatible with switching back. The evidence remains thin.

(6) Decomposition (I000005, I000013, I000024). The decomposition is order-dependent, non-additive, has no uncertainty bands, and leaves 2011 essentially unexplained.

(7) Normalization and units (I000004, I000015, I000020, I000018). The originator of I000020 conceded that the 2013-versus-2011 ordering likely survives in raw bp. Normalized magnitudes are still not comparable across the undocumented March 2012 break, and the '1 SD' effect sizes use mismatched yardsticks.

(8) Common slopes (I000030, I000031). One pooled slope is imposed despite strongly maturity-dependent exposure, so a few at-risk bill-days may drive the pooled coefficients.

Secondary concerns. These are discretionary windows and bands, DISP months inside 'normal' times, the CMB exclusion and the OIS interpolation (I000008, I000022, I000028); the composition of the shifting-panel liquidity average (I000032); the conflation of default compensation with convenience-yield erosion (I000014, I000021); and reporting errors (I000029).

Late and untested issues. Several issues were raised or narrowed late with no peer response opportunity (I000003, I000009, I000015, I000019, I000020, I000023, I000024, I000027, I000033). Most are narrowings of positions already debated, not new untested objections. Silence is not treated as confirmation.

Stated novelty. The reviewers agree on:
- empirical: MEDIUM (new daily, bill-level facts across two episodes with cross-asset checks);
- methodological: LOW (standard first-difference panels; OIS benchmarking is a modest, argued refinement; the attribution step is unvalidated);
- theoretical: NONE (the framework is borrowed, and 'pooling/separating' are informal labels);
- policy: LOW (a single closing remark).

Insight. MEDIUM. The 'safety necessary but not sufficient, with collateral distinguishability as the second ingredient' framing usefully organizes the episodes. It is limited by a loose mapping from regressions to theory and by reading collinearity as confirmation.

Repair scope. Level 2. The data and design can be kept. What is needed is date-level inference, net-effect and equality tests, raw-unit and leave-out liquidity measures, at-risk-specific interactions, sensitivity analysis, and substantial narrowing of the causal, threshold and equilibrium language.

Verdict. The central contribution survives as descriptive, hypothesis-generating evidence. The headline inferential and theoretical claims do not survive as stated, and repair is substantial but within the same paper. Hence RESUBMIT, not REJECT or ACCEPT.

## Author letter

Dear authors,

Thank you for an interesting and carefully motivated study. The debt-limit impasses are a valuable natural setting. Your CUSIP-level bill panel benchmarked to maturity-matched OIS, together with the repo and agency discount-note cross-checks, produces descriptive evidence the literature does not have. Bills maturing just after the breach dates repriced sharply, and in 2013 this repricing was closely tied to bid-ask widening. We also appreciated your candour about the 2011 'puzzle' and the non-additivity of the components. The reviewers agree, however, that several headline claims go beyond what the current design and inference support. We invite a substantial revision.

1. Inference. Your safety, market-liquidity and repo regressors vary only by date, but Tables 2–4 treat 24,494 CUSIP-day rows as independent, with robust SEs only. Table 3's dependent variable is a date-level series replicated across bills. Please re-estimate with date-clustered or HAC errors, or collapse to date-level regressions. Use small-cluster or wild-bootstrap corrections given about 22 window days per episode. Please also describe the bootstrap mentioned in footnote 16.

2. The 'safety at all times / liquidity only during impasses' claim. In Table 2 col. 4 the CDS window interaction cannot distinguish an unchanged in-window safety effect from a zero total in-window effect. No base-plus-interaction or equality tests are reported. Because in-window CDS predicts bid-ask changes (Table 3), the col. 4 CDS coefficient is a direct effect conditional on a plausible mediator. We read this as consistent with your mechanism, but it means the abstract's separable-effects wording is not supported. Please report net effects with covariances, cross-regime and cross-episode tests, and a total-versus-direct treatment with uncertainty. Please also explain the significant negative outside-window liquidity coefficient. Revise the abstract accordingly; outside the windows the safety effect is small.

3. Interpretation as effects. CDS, bid-ask spreads and yields respond to the same news, and the windows contain other shocks. Unless you can bring in exogenous variation (for example high-frequency event studies around Treasury announcements, lead–lag analysis, or placebo windows), please present the estimates as conditional co-movements. Also distinguish compensation for expected delay or default loss from loss of convenience yield.

4. Liquidity measurement. Please document how CRSP yields are computed from bid and ask quotes, and whether spreads are in yield units. Explain the March 2012 break; the post-break minimum suggests a change in quotation convention. Report raw-bp results alongside normalized ones, and express effect sizes in the SD of the series actually used. Provide fixed-panel or maturity-adjusted and leave-out (excluding at-risk bills) versions of the market-wide spread.

5. Heterogeneous exposure. Allow loadings to vary with distance to the breach date, using factor × window × at-risk interactions on the full panel. Show pooled results excluding the at-risk set and the peak days.

6. Information sensitivity. The tipping point is currently represented by the window dummy, and the large-CDS-change effect disappears once it is included. Either estimate a threshold or spline in safety, or state that the data cannot separate a safety threshold from bill-specific delay-risk or collateral channels. Replace 'first to provide evidence' and 'corroborate' with 'consistent with', and drop 'plausibly exogenous' unless you defend it.

7. Repo and discount notes. Estimate Table 4 with at-risk-specific interactions and date-level inference, and report total effects as well as differences from normal times. The implied 2013 total suggests attenuation rather than decoupling. Please cite evidence for the 2011 market-structure assertion or remove it. Present the discount-note evidence as suggestive unless you add quantities or formal cross-episode tests.

8. Decomposition. Add uncertainty bands that account for first-stage error, use an order-invariant or joint attribution, define the Appendix B columns, or present Figures 5–6 as descriptive only.

9. Robustness and reporting. Show sensitivity to window dates, at-risk bands, CMB inclusion, DISP periods within 'normal' times, and OIS construction. Report the asserted 6-month CDS and other robustness checks. Fix the reversed significance-star legend, the 'variance' wording and the label inconsistencies.

We believe a revised paper that presents these results as careful descriptive evidence and a sharpened hypothesis about collateral distinguishability would be a useful contribution.

## Revision path

Priority order:
(1) Date-clustered, HAC or date-collapsed inference with small-cluster corrections for all of Tables 2–4 and Appendix B.
(2) Net in-window effects, equality tests across regimes and episodes, and a total-versus-direct safety and liquidity treatment. Rewrite the abstract and introduction headline accordingly.
(3) Reframe the estimates as conditional co-movement unless exogenous or high-frequency variation is added. Separate default compensation from convenience-yield erosion in the interpretation.
(4) Document the CRSP yield and spread construction and the March 2012 break. Add raw-bp results, consistent effect-size units, and fixed-panel and leave-out liquidity measures.
(5) At-risk and time-to-breach interactions on the full panel, plus leave-out-at-risk and leave-out-peak-day estimates.
(6) A threshold or spline test in safety, or an explicit concession that the window dummy cannot separate a threshold from rival channels. Narrow the 'first' and 'exogenous' language.
(7) At-risk-specific repo regressions with total-effect tests. A cited basis for the 2011 claim. Discount-note evidence framed as suggestive.
(8) Decomposition with uncertainty bands and order-invariant attribution, or relabelled as descriptive.
(9) Sensitivity to windows, bands, CMBs, DISP periods and OIS construction. Show the asserted robustness checks and fix the reporting errors.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The design is informative and the topic is well-motivated. Several central inferences are not supported as stated. Inference ignores that the safety and liquidity regressors vary only by date, so the effective sample is small. Proxy endogeneity and window confounding prevent causal readings of 'safety/liquidity erodes the premium'. The 'safety always, liquidity only in stress' result rests on significant-versus-insignificant comparisons and a sign pattern that does not fit the narrative. The 2011–2013 and repo/discount-note comparisons rest on two confounded episodes, on pooled all-bill regressions, and on a normalization that changes across periods. These problems mostly call for re-analysis and recalibration within the same project, so the verdict is RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The tools are standard: first-difference regressions with window interactions and a residual-based attribution. Using OIS in place of CP as the benchmark is a modest design improvement. |
| empirical | MEDIUM | The paper brings a CUSIP-day panel, OIS-based benchmarking, and repo and agency discount-note spillover evidence to the 2011 and 2013 impasses. It estimates how the premium co-moves with safety and liquidity proxies, rather than with quantities or interest rates. This is a bounded but real addition to the impasse literature. |
| theoretical | NONE | The paper applies existing information-sensitivity theory and offers only a verbal pooling/separating interpretation. It develops no new model or theoretical result. |
| policy | LOW | The evidence is relevant to how debt-limit brinkmanship affects short-term funding markets and to the usefulness of identifying at-risk securities. The conclusion draws only brief, unelaborated policy implications. |

Insight: MEDIUM — Connecting the money premium's safety and liquidity components to information sensitivity gives a coherent lens. The observation that safety is necessary but not sufficient for illiquidity, with the market information structure as the second ingredient, is useful. Much of the support is suggestive rather than demonstrated.
Repair scope: 2 — The data and design can mostly be kept. The paper needs re-estimation with date-level inference (clustering or time-series methods), reassessment of the safety/liquidity interpretation, tests that target at-risk bills specifically, robustness to window and normalization choices, and a substantial narrowing of the causal and theoretical claims. Credible causal identification of the safety/liquidity split would require stronger evidence than is in hand.
Revision path: (1) Recompute all inference with date-level clustering or HAC and report the effective number of days, especially in Tables 2 and 3, which use date-level regressors on a CUSIP-day panel. (2) Fix the interpretation of Table 2 column 4 by reporting linear combinations (main plus interaction) with SEs and formal tests of cross-regime and cross-episode differences, using in-window rather than full-sample SDs. (3) Show robustness to window definitions, the exclusion of cash management bills, the bid-ask normalization (raw bp, a common scaling for 2011 and 2013), and the OIS interpolation. (4) Use at-risk versus not-at-risk interactions in the repo and agency discount-note tests, add pre-period placebo tests, and reconcile the persistent excess agency discount-note yields after resolution. (5) Add uncertainty bands to the decomposition in Figures 5–6 and either make the attribution order-invariant, for example with Shapley-type attribution, or present it as descriptive. (6) Reword the language on causal 'erosion' and on testing information sensitivity, and drop the 'first to provide evidence' claim unless it is supported by direct tests.

### Theorist: OK

Verdict: RESUBMIT
The empirical setting is informative and the descriptive comparisons are useful, but the headline claims rest on weak inference. Standard errors are only robust, despite aggregate regressors that vary over about 750 dates, 22 of them in each window. The central safety/liquidity asymmetry is read from significance differences. Table 2 column 4 implies a total in-window CDS effect of roughly -0.015, which contradicts 'safety erodes the premium at all times', and the outside-window liquidity coefficient is significant with a counterintuitive sign. The information-sensitivity interpretation depends on an ex ante window dummy, which cannot distinguish a threshold in safety from direct bill-specific delay risk. The pooling/separating story rests on a marginally significant coefficient difference, qualitative figure comparisons and anecdotal institutional claims, with two confounded episodes. The decomposition is non-additive and order-dependent. The project is salvageable within the same data through re-estimation and claim calibration, so resubmission with substantial repair is appropriate.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The approach uses standard tools: first-differenced panel regressions with window interactions, OIS-matched yield changes, and a residual-based attribution of date effects to factors. OIS replaces CP as the benchmark, a modest identification refinement that is asserted rather than tested. |
| empirical | MEDIUM | Daily CUSIP-level evidence on at-risk versus other bills, with CDS, bid-ask, repo and agency-note comparisons across two episodes, gives useful new descriptive facts. Their reliability is limited by inference and identification problems. |
| theoretical | NONE | The paper builds no model and derives no new predictions. It borrows the information-sensitivity framework and uses 'pooling' and 'separating equilibrium' as labels without specifying a game, payoffs or an equilibrium condition. |
| policy | LOW | The paper documents that debt-limit brinkmanship eroded the bill money premium, and that distinguishability of at-risk collateral may matter. Policy implications are only gestured at in the conclusion, and no counterfactual or design analysis is offered. |

Insight: LOW — The idea that large safety declines are necessary but not sufficient for illiquidity, and that collateral distinguishability matters, is a useful organizing intuition. But the mapping from regressions to the theory is loose. 'Consistent with' is used where the evidence does not discriminate among alternatives, and non-additivity is read as support rather than as an identification limit. The 'safety' effect is a default-compensation effect and is not clearly separated from the convenience-yield concept of the 'money premium'.
Repair scope: 2 — The data are largely sufficient, but substantial re-analysis is needed. This includes date-clustered or time-series-appropriate inference, formal tests of coefficient differences, joint-significance tests of in-window effects, alternative liquidity measures and a clearer treatment of collinearity. It also requires a re-specified test of the threshold or nonlinearity claim and a recast of the pooling/separating discussion as a hypothesis with modest support. The headline claims must be narrowed accordingly.
Revision path: (1) Cluster standard errors by date, or collapse to date-level and event-study inference, and report effective sample sizes. Report total in-window effects (sum of base and interaction) with tests and formal tests of coefficient equality across windows and episodes. (2) Address collinearity between CDS and bid-ask changes with joint tests, orthogonalization or lag/lead sequencing, and drop or qualify the 'safety at all times / liquidity only in impasses' language. (3) Replace the calendar-window dummy with a test of a threshold in the safety proxy, or acknowledge that the window dummy cannot distinguish information sensitivity from bill-specific delay risk. Specify what the information-sensitivity theory predicts that rival accounts do not, such as adverse-selection measures. (4) Re-examine the OIS control (coefficient about 0.5, spline interpolation at short tenors) and the mapping between 'erosion of the money premium' and default compensation. (5) Check whether the bid-ask and yield measures share quotes, and show results in raw basis points as well as in the regime-normalized units. (6) Recast the pooling/separating section, using bill-specific interactions with the repo rate, formal tests of whether discount-note excess yields track bill excess erosion, and discussion of GSE-sovereign linkage, as suggestive evidence from two episodes. (7) Narrow the novelty and exogeneity language.

### Data_Scientist: OK

Verdict: RESUBMIT
The topic and data are valuable, and the episode design with an OIS benchmark gives credible descriptive evidence that bills maturing after the breach dates repriced and that bid-ask widening was important in 2013. The headline analytical claims go beyond what the design and inference support. Standard errors treat roughly 33 bills per day as independent despite common daily regressors, and the effective sample is a few dozen impasse days. The 'one SD' effect sizes mix incompatible units. The liquidity proxy is quote-based, built partly from the same bills whose yields are explained, and normalized across a structural break in a way that can reverse cross-episode comparisons. The safety/liquidity decomposition rests on per-bill regressions with very few effective observations and collinear regressors, and it produces implausible attributions. The information-sensitivity tipping-point and pooling/separating conclusions rest on two episodes with many differences, on window dummies that cannot separate threshold effects from episode effects, and on assertions about 2011 market structure that the manuscript does not document. These issues are largely repairable with existing data and more careful design and interpretation, so a resubmission is warranted rather than rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The main tools are standard: first-differenced panel regressions, interacted event windows, date fixed effects, and a residual-based attribution. The OIS benchmark replaces the CP-based approach of earlier debt-limit papers, but this is a modest change. The two-step safety/liquidity attribution is not validated. |
| empirical | MEDIUM | CUSIP-level daily bill data are combined with sovereign CDS, bid-ask, repo and agency discount-note series across two debt-limit episodes. This yields new descriptive facts, such as the timing of illiquidity relative to CDS in 2013 and the 2011-2013 contrast in repo comovement and agency-note excess yields. The facts are bounded by only two episodes and by the measurement and inference concerns noted. |
| theoretical | NONE | The paper applies existing information-sensitivity theory and does not develop a model. The pooling/separating language is used informally with no formal setup or testable predictions derived. |
| policy | LOW | The findings bear on the market cost of debt-limit brinkmanship and on the role of operational and information features of money markets. However, the policy discussion is brief and the conclusion offers only generic remarks. |

Insight: MEDIUM — The framing is a useful one. A shock to safety is passed to the money premium directly, but its liquidity channel switches on only past a threshold. Whether the threshold is crossed may depend on whether collateral can be told apart. The 2011-versus-2013 comparison and the repo/agency-note cross-checks connect the evidence to this story. The understanding delivered is bounded because the safety/liquidity decomposition, the threshold claim and the pooling/separating interpretation rest on weakly identified or mechanically correlated evidence.
Repair scope: 2 — Most of the repair can be done within the existing data. It needs date-level inference, consistent units, a transparent liquidity measure that is not mechanically tied to yields, robustness to window and sample definitions, and a re-estimated or removed decomposition with uncertainty. It also needs a recalibrated narrative on information sensitivity and pooling/separating. It is more than a local rewrite but does not require a different paper.
Revision path: (1) Redo inference with date-clustered or Newey-West standard errors, or collapse to date-level regressions, and report the effective number of days in each window. (2) State precisely how the CRSP yield is computed from bid/ask quotes, and re-estimate with liquidity measures that exclude the at-risk bills and cannot mechanically move with the dependent-variable yield. Document the March 2012 break, show the results in raw basis points, and test the 2011-2013 liquidity comparison without the sub-sample normalization. (3) Express all effects in consistent units: daily-change coefficients with daily-change SDs, and normalized spreads with the SD of the series actually used. (4) Present sensitivity to window dates and to the at-risk maturity bands, to the CMB exclusion, and to the DISP-period contamination of 'normal times'. Report joint tests of net safety/liquidity effects inside windows rather than relying on differential significance. (5) Replace or heavily qualify the per-CUSIP decomposition: show its stability, handle collinearity (for example, joint estimation with a shared factor structure), propagate uncertainty, and stop reading non-additivity as support for the theory. (6) Test the threshold claim directly, for example with spline or threshold terms in CDS changes or levels estimated on data not defined by the impasse windows. (7) Soften the pooling/separating and substitution conclusions to hypotheses, support the 2011 claim about market structure with evidence, and show repo/agency-note results for at-risk bills specifically, including post-resolution behaviour. (8) Show the robustness checks mentioned in footnotes and fix table typographical errors.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The setting and data are valuable and the descriptive co-movement is credible. The headline inferences go beyond what the design and inference support. All key regressors vary only by date, yet standard errors are unclustered on a CUSIP-day panel. The effective sample is a few dozen impasse days, which undermines the significance patterns that carry the 'safety always, liquidity only in impasses' result. Table 2 col. 4 cannot distinguish equal safety effects in the window from a zero total in-window safety effect, and no net or cross-regime tests are provided. The debate narrowed the mechanical-link concern: unit arithmetic shows a pure definitional link cannot explain the market-average coefficient. Endogenous co-movement, window confounding, and shared undocumented quote sources remain. The pooled common-slope specification averages over very heterogeneous exposure, which may let a few at-risk bill-days drive the coefficients. The cross-episode and repo/discount-note evidence rests on two confounded episodes, on a normalization that changes across a structural break, and on all-bill Table 4 regressions. In Table 4 the 2013 total association is plausibly nonzero, so the evidence shows attenuation rather than decoupling. The information-sensitivity threshold is represented by an ex ante window dummy that cannot be separated from episode effects. These problems are repairable within the same data and project, so RESUBMIT is appropriate rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The tools are standard: first-difference panel regressions with window interactions, date effects, and a residual-based two-step attribution. Benchmarking bill yields to OIS instead of commercial paper is a modest design improvement that is argued rather than tested. The attribution step is not validated and is order-dependent. |
| empirical | MEDIUM | A CUSIP-day bill panel (24,494 observations on 185 bills) is combined with US CDS, bid-ask spreads, GC repo and agency discount-note yields across both impasses. It yields new descriptive facts. Examples are daily excess erosion for at-risk bills, the timing of bid-ask widening relative to CDS in 2013, and the 2011/2013 contrast in repo comovement. The facts are bounded by only two episodes and by the inference and measurement problems noted. |
| theoretical | NONE | No model or new prediction is developed. The information-sensitivity framework is borrowed. 'Pooling' and 'separating' are verbal labels attached to correlations, with no environment or equilibrium condition specified. |
| policy | LOW | The findings bear on the market cost of debt-limit brinkmanship and on the role of collateral distinguishability. The policy discussion consists of a single generic closing remark and offers no analysis of design implications. |

Insight: MEDIUM — The organizing idea is useful. A large safety decline may be necessary but not sufficient for illiquidity, and the information structure of repo and discount-note markets may supply the missing ingredient. This links the 2011/2013 contrast to the theory and yields a testable hypothesis. The illumination is bounded because the support is correlational and the mapping from regressions to the theory does not discriminate against alternatives. Examples of alternatives are bill-specific delay risk, dealer balance-sheet effects and episode-specific shocks. Non-additivity is read as support for the theory when it is equally a collinearity limit.
Repair scope: 2 — The data and design can largely be kept. The repair needs date-level inference, tests of net and cross-regime effects, and leave-out and raw-bp liquidity measures. It also needs at-risk-specific interactions in the pooled and repo regressions, window and sample sensitivity, and a re-specified or heavily qualified decomposition. The causal, threshold and pooling/separating language must be narrowed substantially. This is more than local rewording but does not require a different paper.
Revision path: (1) Redo all inference with date-clustered or HAC errors, or collapse to date-level regressions. Add small-cluster or wild-bootstrap corrections for the 22-day windows, and report effective numbers of days. (2) For Table 2 col. 4, report base-plus-interaction totals with covariance-based tests. Add cross-regime and 2011/2013 equality tests, and a total-versus-direct treatment of safety and liquidity given that CDS predicts bid-ask changes in the windows. Recast 'safety at all times / liquidity only in impasses' accordingly. (3) Document how the CRSP yield is computed and whether spreads are in yield units. Show leave-out (excluding at-risk bills) and fixed-panel liquidity measures, results in raw bp, and the March 2012 break's origin. (4) Allow loadings to vary with distance to the breach date through factor × window × at-risk interactions on the full panel, and show results dropping peak days and the at-risk set. (5) For Table 4 and the discount notes, estimate at-risk-bill-specific interactions with date-level inference and report totals and contrasts. Add placebo or pre-period tests and reconcile the persistent post-resolution discount-note excess yields. (6) Show sensitivity to window dates, at-risk bands, the CMB exclusion, the DISP periods in 'normal' times and the OIS interpolation. Report the asserted robustness checks. (7) Add uncertainty to Figures 5-6 or present the decomposition as descriptive only. (8) Replace the 'first to provide evidence' and 'corroborate' language with 'consistent with', and drop 'plausibly exogenous' unless supported. Correct the table typos.

### Theorist: OK

Verdict: RESUBMIT
The setting is well chosen and the descriptive evidence is informative: bills maturing just after the breach dates repriced sharply, and bid-ask widening was far more important in 2013. The headline analytical claims go beyond what the inference and design support. Standard errors are only robust although the key regressors vary by date, so the effective sample is a few dozen impasse days. The 'safety at all times / liquidity only in impasses' contrast is read from significance differences, and Table 2 col. 4 cannot distinguish equal in-window safety effects from a zero total. The debate refined this point. The shrinkage of the in-window CDS loading is consistent with liquidity mediating safety, so the table does not contradict the mechanism. It does not support a separable-effects reading, though. The mechanical-identity worry about the liquidity proxy was weakened by the unit-bound argument, leaving endogenous co-movement and compositional concerns. The threshold and information-sensitivity inferences rest on an ex ante window dummy and two confounded episodes. The pooling/separating claim rests on a pooled all-bill regression in which the 2013 repo comovement is attenuated, not eliminated. Total 2013 association is about 0.083 against about 0.156 in 2011 and 0.0233 in normal times. These problems are repairable with the existing data through re-estimation and recalibration, which keeps this a resubmission and not a rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The tools are standard: first-difference panel regressions with window interactions, OIS-matched benchmarks, and a residual-based attribution of date effects. Replacing the CP benchmark with OIS is a modest design refinement, and the attribution step is not validated. |
| empirical | MEDIUM | A daily CUSIP panel of 24,494 observations, linked to sovereign CDS, bid-ask, GC repo and agency discount-note series across two episodes, gives useful new descriptive facts. Examples are the timing of illiquidity relative to CDS in 2013 and the repo and discount-note contrasts between 2011 and 2013. The facts are bounded by only two episodes and by the inference and measurement concerns raised in the record. |
| theoretical | NONE | The paper builds no model. It borrows the information-sensitivity framework and uses 'pooling' and 'separating equilibrium' as informal labels, with no environment, payoffs or equilibrium conditions. |
| policy | LOW | The evidence bears on the cost of debt-limit brinkmanship and on why collateral distinguishability might matter. The policy discussion is a brief closing remark about market reforms and transparency, with no design or counterfactual analysis. |

Insight: MEDIUM — The organizing idea is that a safety shock passes into the premium directly, that its liquidity channel switches on only in stress, and that whether at-risk collateral can be told apart may determine how far liquidity deteriorates. This is a useful lens. The debate also showed that the shrinkage of the in-window CDS coefficient once liquidity is added is what a safety-to-liquidity channel predicts (Table 3). The coherent reading is therefore a total in-window effect that cannot be apportioned. The paper itself draws a tighter conclusion than this. The mapping from regressions to the theory remains loose, because 'consistent with' is used where the evidence does not discriminate among rivals, and the pooling/separating labels are not tested at the at-risk-bill level.
Repair scope: 2 — The data and design can largely be kept. The paper needs date-level inference, linear-combination and equality tests, a leave-out or fixed-panel liquidity measure, raw-bp and consistently scaled effect sizes, at-risk-specific repo and discount-note interactions, a decomposition with uncertainty bands or a purely descriptive recasting, and narrowed claims about causality, threshold behaviour and information sensitivity. Most of this is substantial re-analysis within the existing sample, not a new paper.
Revision path: (1) Re-estimate every regression with date-clustered or HAC inference, or collapse to date-level regressions, and report the effective number of days. Use small-cluster corrections for the 22-day windows. (2) Report net in-window effects (main plus interaction) with covariances, equality tests across regimes and episodes, and a total-versus-direct decomposition of the safety effect with and without liquidity. Reword 'safety at all times / liquidity only in impasses' accordingly. (3) Express effect sizes in consistent units: use the SD of the series actually used, state cumulative-response calculations as such, and show raw-bp results alongside the pre/post-March-2012 normalized series. Document the cause of the break. (4) Build a liquidity regressor that cannot co-move mechanically with the dependent variable: a fixed-panel or maturity-adjusted average, one excluding at-risk bills, and ideally a trade- or depth-based measure. State how the CRSP yield is computed. (5) Let loadings vary with distance to the breach date, using factor × window × at-risk interactions on the full panel, and show results with the at-risk set and peak days excluded. (6) Test the threshold claim with a specification that is not simply the window dummy, or concede that the data cannot separate a safety threshold from bill-specific delay risk. (7) For the repo and discount-note evidence, estimate at-risk-bill-specific interactions with date-clustered errors, report total effects and not only differences from normal times, and reconcile the persistent post-resolution discount-note excess yields. Frame pooling/separating as a hypothesis from two confounded episodes, and cite or drop the 2011 market-structure assertion. (8) Show window-length, band, CMB-inclusion and OIS-construction robustness, add uncertainty bands to Figs. 5–6, and correct the table legends and typographical errors.

### Data_Scientist: OK

Verdict: RESUBMIT
The paper offers a useful descriptive study of two debt-limit episodes, using a CUSIP-day bill panel benchmarked to OIS, plus repo and agency-note cross-checks. Several headline claims outrun the evidence. (1) The date-level regressors sit on a 24,494-row CUSIP-day panel with only robust SEs, so the effective sample is a few dozen impasse days. This affects nearly every significance claim in Tables 2–4. (2) The 'safety at all times / liquidity only in impasses' contrast is read from significance patterns, with no net-effect or total-versus-direct tests. The col. 4 CDS coefficient is conditional on a likely mediator, since Table 3 shows CDS drives bid-ask changes in the window. (3) The liquidity proxy and the yield share a quote source whose construction is undocumented. The proxy is a shifting-panel average that includes the at-risk bills, and it is normalized separately around an unexplained March 2012 break. (4) The tipping-point claim is identified only by an ex post window dummy. (5) The pooling/separating inference rests on an all-bills repo regression with a marginal 10% cross-episode difference, and on a thin discount-note exercise with no quantity data.

After debate, some of my own concerns shrank. The 'same price move seen twice' mechanism is too strong for the market-average regressor. The 2013 ordering of liquidity deterioration likely survives in raw basis points. The elevated post-resolution discount-note yield is not inconsistent with a switch back to bills. The core problems remain, and they are repairable with the existing data through re-inference, raw-unit results, leave-out liquidity measures, window and sample robustness, and at-risk-specific tests. The headline claims must also be recast as descriptive and hypothesis-generating, so RESUBMIT is appropriate.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The tools are standard: first-difference panel regressions with window interactions, date effects, and a residual-based attribution. The OIS benchmark in place of CP spreads is a modest design refinement. The attribution procedure is not validated, and it is order-dependent by the authors' own admission. |
| empirical | MEDIUM | A daily CUSIP-level bill panel is combined with OIS-matched benchmarks, sovereign CDS, bid-ask, GC repo and agency discount-note yields across two debt-limit episodes. It yields bounded but real new descriptive facts, such as the timing of illiquidity relative to CDS in 2013 and the 2011-2013 contrast in repo comovement. Reliability is limited by the inference and measurement concerns. |
| theoretical | NONE | The paper applies existing information-sensitivity theory. 'Pooling' and 'separating' are used as informal labels, with no model, equilibrium conditions or new predictions. |
| policy | LOW | The results bear on the market cost of debt-limit brinkmanship and on whether at-risk securities can be identified. The policy discussion is a brief closing remark. |

Insight: MEDIUM — The framing that safety is necessary but not sufficient for illiquidity, with the distinguishability of at-risk collateral as the second ingredient, organizes the 2011-2013 contrast usefully. The link between the regressions and the theory is loose, though. Non-additivity is read as support for the theory rather than as an identification limit, and 'safety' is not separated from default compensation.
Repair scope: 2 — The data and design can be kept. Required work includes date-level inference, consistent and raw-basis-point units, documentation of the CRSP yield and the March 2012 break, leave-out or fixed-panel liquidity measures, window and sample robustness, and at-risk-specific repo and discount-note tests. The decomposition needs uncertainty bands or demotion to descriptive status. The causal, threshold and equilibrium language must be narrowed. This is substantial re-analysis, not a new paper.
Revision path: (1) Re-estimate all of Tables 2–4 and Appendix B with date-clustered or HAC errors, or collapse to date-level regressions. Report the effective number of days and use small-cluster or wild-bootstrap corrections for the window interactions. (2) Document how the CRSP yield is computed from bid/ask quotes and whether spreads are in yield units. Document the March 2012 break (quotation or tick change versus a real liquidity change). Report all results in raw basis points as well as in normalized units, using consistent reference sizes (change SDs for first-difference coefficients, the SD of the series actually used). (3) Build alternative liquidity measures: a fixed-panel or maturity-adjusted average, a leave-out average excluding the at-risk set, and a depth- or trade-based measure. Show the influence of extreme quotes (the 25-SD maximum). (4) Report net in-window effects (base plus interaction) with SEs, equality tests across regimes and episodes, and total-versus-direct effects for safety. Rephrase 'safety at all times / liquidity only in impasses'. (5) Add sensitivity to window dates, the at-risk maturity bands, the CMB exclusion, the OIS interpolation and the DISP-period contamination of 'normal times'. Include placebo windows, and show the footnoted robustness checks. (6) Let exposure vary with distance to the breach date, with at-risk × window × factor interactions on the full panel, or pooled estimates excluding the at-risk set. (7) Add uncertainty to the decomposition, or present it as descriptive. Handle collinearity by joint or order-invariant attribution. (8) Test the threshold claim with a continuous or spline specification in safety. Estimate the repo test with at-risk-specific interactions and total-effect tests. Present the discount-note evidence as suggestive unless quantities or formal tests are added. Support the 2011 market-structure assertion with evidence, and drop the 'first' and 'exogenous' language. (9) Fix the table legend, labels and column definitions.

## Current issue record

### I000001 / version 2

Originator: Econometrician; stance: MAINTAIN
Safety proxies (US CDS, Spain–US CDS), the market-wide liquidity proxy and the repo rate vary only by date. The regressions in Tables 2–4 nonetheless use 24,494 CUSIP-day observations with heteroskedasticity-robust but unclustered SEs. Within-day errors across CUSIPs are strongly correlated through common shocks, and first-difference errors are likely serially correlated. The effective number of independent observations for the key coefficients is about 750 business days, and only 22 days per impasse window. In Table 3 the dependent variable is itself a date-level average replicated across CUSIPs, so N=24,494 grossly overstates precision. Reported t-statistics, including those for the window interactions that carry the headline findings (for example 1.568 on the liquidity interaction, 0.116 in Table 3, and the 2011-versus-2013 repo contrast in Table 4), are not credible without date-level clustering or HAC inference, or a collapse to a date-level regression. With so few window days, a wild-cluster bootstrap or similar small-cluster correction would also be needed. The Appendix B date-effect SEs are less affected, because date dummies absorb the common shock, but they omit first-stage estimation error when used in the decomposition.
Many of the key variables are the same for every bill on a given day, so the paper has far fewer independent data points than it counts. This makes its results look more statistically certain than they are.
Severity: 6.5; confidence: 7.8
Late: False; later valid response opportunities: 2

### I000002 / version 2

Originator: Econometrician; stance: MAINTAIN
The paper treats co-movements between CUSIP yield changes and contemporaneous changes in 5-year CDS and bid-ask spreads as the effect of safety and liquidity on the money premium (for example 'a decline in perceived safety erodes the money premium', 'liquidity affects the premium only during impasses'). No exogenous variation in either proxy is used. CDS and bid-ask spreads respond to the same news as the dependent variable. Dealers plausibly widen bid-ask spreads when yields and volatility jump, so reverse causality and common shocks are likely. A purely definitional link is less likely for the market-average regressor, since the own-quote CUSIP spread has a small in-window coefficient (Table 2 line 9, col. 4). The window-by-proxy interactions pick up everything else that changed within the 22-day windows (the Aug 5, 2011 downgrade, the euro crisis, the 2013 shutdown, the 2012 spread regime shift). The 5-year CDS is also an imperfect proxy for the risk of a delayed principal payment on bills near the breach date. The estimands are therefore descriptive correlations, not effects of safety and liquidity on the premium.
The paper shows that bill yields, CDS prices and bid-ask spreads moved together during the impasses, but they all react to the same news, so it cannot say that changes in safety or liquidity caused the yield changes.
Severity: 7.0; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000003 / version 2

Originator: Econometrician; stance: MAINTAIN
The headline 'safety erodes the premium at all times; liquidity matters only during impasses' rests on comparing significant and insignificant coefficients, and Table 2 col. 4 cannot discriminate between the competing readings. The US CDS main effect is 0.0195 and the window interaction is -0.0348 (SE 0.0314). A rough 95% interval for the interaction, [-0.096, +0.027], contains 0 (equal safety effect in the window) and also about -0.0195 (zero total in-window safety effect). The point-estimate total is about -0.015, and no linear-combination test or covariance is reported. The in-window loading of 0.105 in col. 1 (0.0132+0.0918) falls once bid-ask changes are added, which suggests that liquidity absorbs the in-window safety effect. This is the opposite of the paper's reading, and Table 3 shows the two proxies co-move in-window. The outside-window liquidity coefficient (-0.041) is significant with the opposite sign to hypothesized erosion, which is unexplained and undercuts 'liquidity only in impasses'. Cross-episode differences in liquidity sensitivity (1.88 (SE 1.95) vs 8.05 (SE 2.51), cols. 5–6) are not formally tested. Those columns are 127-observation single-bill regressions. All intervals are likely too narrow given the date-clustering problem (I000001).
The table does not show that safety matters at all times. Once liquidity is included, the safety effect in the impasse window could be zero, and the data cannot say whether it is. Comparing a significant number with an insignificant one is not a test that they differ.
Severity: 6.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
The liquidity proxy is normalized by subtracting the pre-/post-March-2012 sub-sample mean and dividing by that sub-sample dispersion (SD 0.69 bp before, 0.35–0.38 bp after; the text says 'variance'). The 2011 window lies entirely in the high-variance pre-break regime and the 2013 window in the low-variance regime. A given basis-point widening is therefore about twice as many 'standard deviations' in 2013 as in 2011. Cross-episode comparisons of liquidity effects, which the paper uses to argue that 2013 was more information-sensitive, are in different units, and the 2013 normalized bid-ask maximum of 25 SDs shows how sensitive the scaling is. Pooling the two regimes in Eq. 1 imposes a common coefficient per normalized unit. The claim that results are similar with the unnormalized series is asserted but not shown, and the structural break is itself unexplained.
The measure of liquidity is rescaled differently before and after 2012, so the same real widening looks about twice as big in 2013. That could make 2013 look more sensitive than 2011 for reasons that have nothing to do with market behavior.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The attribution of erosion to 'safety' and 'liquidity' (Eqs. 3–4, Figs. 5–6, Tables B.1–B.4) subtracts coefficients from separate regressions that exclude each block of factors in turn. The pieces are order- and specification-dependent when the factors are correlated, as the authors admit ('the components are not additive'; on the peak 2013 day 'safety does not add any explanatory power'). Components are shown as bars with no uncertainty, though they are differences of estimates, and the Appendix tables suggest the 'Liquidity', 'US Safety' and 'Combined' columns can differ in sign and size from the baseline. In 2011 the factors explain little of the erosion, which the authors call 'a bit of a puzzle'. The statements that factors 'explain most of the daily average erosion' and that safety and liquidity are 'not separable' are not formal conclusions of the decomposition. Treating the entire OIS-adjusted spread as 'money premium erosion' also conflates compensation for expected delay/default loss with a loss of moneyness.
The split of the yield jump into a 'safety part' and a 'liquidity part' shifts depending on how it is calculated and has no error bands, so the pictures of how much each mattered are not reliable.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The tests of 'pooling versus separating equilibria' in repo and agency discount notes do not isolate the mechanism. Table 4 regresses all bills' yield changes (not at-risk versus other bills) on the date-level GC repo rate, where the theory concerns the divergence of at-risk bills from repo and other bills. The 2011 and 2013 coefficients (0.133 vs 0.0599) differ at only the 10 percent level, and the 2013 coefficient is itself insignificant. Inference again ignores date-level clustering. The repo series is the dealer-survey volume-weighted mean, not collateral-specific, and has large noise at the zero lower bound. Eq. 5 enters Ωc,t in levels while the dependent variable is differenced. With only two episodes, the 2011–2013 comparison is confounded with shutdown timing, the euro crisis, Fed operations, and money-fund and regulatory changes. For discount notes, Table B.6 shows substantial excess DN yields (≈4 bps) in 2013 after the breach resolution (Oct 16–22), at odds with 'switched back', and no quantity or holdings data show substitution. The key evidence on market information structure is the GAO account, not the paper's data.
The repo and agency-note checks are meant to show that investors could tell risky bills apart in 2013 but not in 2011. But the tests look at all bills together, use weak statistics, and cannot rule out other differences between the two years.
Severity: 6.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
The claim to 'be the first to provide evidence for informational sensitivity' of Treasury bills, and that the results 'corroborate' the theory, outruns the evidence. No direct measure of information asymmetry or information acquisition is used. The 'tipping point' is represented by a researcher-chosen impasse-window dummy rather than an estimated threshold in safety. The window itself is highly collinear with the rise in CDS. The 'large CDS change' test (Table 3, col. 2–3) loses its effect once the window dummy is included. The observations that liquidity responds mostly to CDS during the impasses and that 2011 and 2013 differ are equally consistent with alternative stories, such as dealer inventory/balance-sheet risk, mechanical bid-ask widening with yield volatility, or mandate-driven avoidance of specific maturities. With two episodes, the conclusion that safety is 'necessary but not sufficient' for illiquidity is a hypothesis, not a result.
The paper says its results show Treasury bills behave like information-sensitive debt. What it shows is that bills became less liquid when default fears rose and that 2013 looked different from 2011. That fits the theory but does not test it against other explanations.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
Several key sample and measurement choices are discretionary and untested for their consequences. (i) The impasse windows (Jul 14–Aug 12, 2011; Sep 25–Oct 25, 2013) are defined by the authors and span different pre-/post-breach lengths, and include the Aug 5, 2011 downgrade. (ii) The 'at-risk' set B is defined by maturity ranges chosen ex post (Jul 28–Sep 8, 2011; Oct 10–Nov 21, 2013). (iii) Cash management bills are excluded because a 2013 CMB 'would likely boost our estimates of the erosion', i.e., an observation relevant to the main outcome is removed because it enlarges the effect, with no results shown including it. (iv) OIS is interpolated by quadratic spline from weekly and monthly tenors to match short-maturity bills. The OIS coefficient of ~0.5–0.58 (rather than near 1) suggests substantial measurement error or non-tracking at the zero lower bound, and OIS noise correlated with CDS could bias the other coefficients. The term-premium-equality assumption is asserted, not tested.
The paper picks its own time windows and groups of at-risk bills, drops a bill because it would make the effect look bigger, and relies on an interpolated benchmark rate. It does not show that the results hold with other reasonable choices.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: Theorist; stance: MAINTAIN
The abstract's claim that safety erodes the premium 'at all times' while liquidity matters 'only during impasses' is read from significance patterns in Table 2 and is not established as a statement about separable effects. In col. 4 the US CDS coefficient is 0.0195 outside the window and the interaction is -0.0348 (insignificant). The implied net in-window CDS effect is about -0.015, with no test reported and a plausible interval spanning zero. In-window CDS also strongly predicts bid-ask changes (Table 3, 0.116***). The col. 4 CDS coefficient is therefore a direct effect conditional on a likely mediator. The shrinkage from col. 1 (0.0132+0.0918) is what a safety-to-liquidity channel predicts, but it also reflects collinearity in exactly the sample where the two are said to be separable. The paper reports no total-versus-direct decomposition with uncertainty, no test of the net in-window effect, and no test of coefficient equality across regimes. The significant negative outside-window liquidity coefficient (-0.0457**, -0.0409**) has the 'wrong' sign for an erosion channel and is unexplained, which weakens 'liquidity only matters in impasses'. The supportable claim is that the in-window total effect is large, that the table cannot apportion it between safety and liquidity, and that normal-times effects are small.
The tables show that when safety and liquidity are both in the regression, safety looks unimportant during the impasses. That is partly because safety works through liquidity there. The paper's 'safety always, liquidity only in impasses' statement is more precise than the tables allow, and the right comparison of total versus direct effects is missing.
Severity: 5.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000010 / version 1

Originator: Theorist; stance: MAINTAIN
Inference is likely overstated. The safety and market-liquidity regressors (CDS, Spanish-US CDS, average bid-ask) and the date effects in Equation 2 vary only by date: Table 1 shows 750 distinct dates in total and 22 in each impasse window. The regressions are estimated on 24,494 CUSIP-day observations with 'robust' standard errors rather than errors clustered by date, although residuals are correlated across bills on the same day. Effective degrees of freedom for the key interactions are roughly 44 window days, and persistent episode-specific shocks are not accounted for. The bill-specific regressions (columns 5-6) use 127 observations and about 10 regressors, with in-window coefficients identified from about 22 days. Reported significance levels, including the 2011-2013 comparison of liquidity sensitivities (8.05 versus 1.88, the latter insignificant) and the 10% difference in Table 4, are therefore not reliable.
The same market-wide numbers are repeated across thousands of bill observations, which makes the results look far more precise than they are, since only a few dozen distinct days drive the key estimates.
Severity: 6.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Theorist; stance: MAINTAIN
The test of information sensitivity is not discriminating. The nonlinearity in the safety-to-liquidity relation is identified only by an ex ante calendar-window dummy, not by a threshold in the safety proxy. The paper's own check, large-CDS-change windows outside impasses, shows no effect once the impasse window is included (Table 3, col 3: -0.00215). The data therefore cannot separate a threshold in default probability, as in the information-sensitivity theory, from direct impasse-specific channels. Examples are bill-specific delay-of-principal risk, collateral eligibility, MMF constraints and dealer inventory management, which would raise yields and lower liquidity with no information asymmetry. Bid-ask spreads are not a measure of information acquisition or adverse selection, and no implication unique to the theory is tested. The 'sequence' claim (illiquidity follows safety) rests on visual inspection of Figure 4 and a within-window decomposition with no timing or lead-lag test. The 'necessary but not sufficient' conclusion rests on comparing two episodes. The headline claim of being 'the first to provide evidence for informational sensitivity' of T-bills is therefore not supported by the design.
Almost any story in which a debt-limit scare makes bills riskier and harder to trade would produce the same results, so they do not specifically show that Treasuries became 'information sensitive'.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: Theorist; stance: MAINTAIN
The 'pooling in 2011 versus separating in 2013' conclusion is not established. No game or equilibrium conditions are specified, and the labels are applied to correlations. Evidence comprises: (i) Table 4, where the 2011-window repo coefficient (0.133***) and the 2013 coefficient (0.0599, insignificant) differ only at the 10% level, estimated on all bills rather than the at-risk bills for which the hypothesis applies, with the model noted as differing from Equation 1 (OIS in levels in Equation 5); (ii) visual comparison of one bill's yield with GC repo (Figure 7), where the repo series is bounded by zero and varied little (2013 sd 5.6 bp); (iii) a GAO anecdote about 2013, with the assertion that in 2011 participants 'were not able to make such distinctions' left uncited; and (iv) discount-note excess yields. Table B.6 shows 2011 DN excess yields roughly flat at 4-6 bp from late July through early August while the matched bill's excess erosion spikes and collapses, so the claim that DNs 'track more closely' in 2011 is not borne out quantitatively and is untested. In 2013 DN excess yields stay around 4 bp after resolution, when substitution back to bills is said to have occurred. GSE-sovereign linkage (the August 2011 downgrade) and a 2011-specific European crisis are alternative explanations. Everything is identified from two episodes, so the cross-episode contrasts are fully confounded with episode-specific factors.
The claim that markets could tell risky bills apart in 2013 but not in 2011 is supported by a marginal coefficient difference, figures and anecdotes. Other differences between the two episodes could equally explain it.
Severity: 6.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000013 / version 1

Originator: Theorist; stance: MAINTAIN
The decomposition into safety and liquidity contributions (Equations 3-4, Figures 5-6) is not uniquely defined when the factors are correlated (Table 3) and are not additive, as the authors acknowledge. The attribution depends on whether one factor is omitted first, since residuals from a regression excluding one block are used to infer the other's share. Each factor is estimated alone, as the authors say, so the shares are not a partition. Because both factors are date-level and are absorbed in about 22 date effects per window, 'explaining' the daily erosion is a fit of 22 numbers by a few correlated series. The 2011 episode is left unexplained ('a bit of a puzzle'), and the 2013 peak-day observation that safety 'does not add any explanatory power' is then read as support for the theory, although it equally reflects non-identification from collinearity. The interpretation of this non-separability as evidence of the theory is post hoc.
Because safety and liquidity move together, the bar charts splitting erosion into 'safety' and 'liquidity' depend on how the calculation is done and cannot be treated as a real split.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Theorist; stance: MAINTAIN
The identification of the 'money premium' is not as clean as asserted. (i) Yield changes net of OIS are interpreted as money-premium changes under the assumption that term premia do not differ, yet the OIS coefficient is about 0.5 (Table 2), far from the unit loading the spread interpretation requires, implying measurement error, segmentation or non-unit pass-through. (ii) OIS tenors are weekly for the first month and monthly after, interpolated with a quadratic spline, which can create measurement error at the shortest tenors where at-risk bills mature. (iii) OIS is declared 'unaffected' by an impasse by assertion, a claim the paper criticizes in CP-based work, with no placebo (e.g., OIS vs. other risk-free benchmarks) shown. (iv) A rise in bill yields due to default compensation is a credit-risk premium, whereas the safety component of the 'money premium' in the cited literature is the convenience yield. The paper therefore conflates 'erosion of the safety premium' with compensation for expected loss, which makes the finding that CDS-based safety erodes the premium close to definitional. The CDS proxy (5-year sovereign) is also not a bill-horizon default measure, and CDS and bill yields respond simultaneously to the same news.
A rise in bill yields because default became more likely is not the same as losing the special 'safe asset' premium, and the benchmark rate used to strip out interest-rate effects is imperfectly matched and only half passes through.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000015 / version 2

Originator: Theorist; stance: NARROW
Cross-episode liquidity comparisons and effect-size statements depend on the normalization. Spreads are demeaned and scaled by different sub-sample statistics before and after March 2012 (pre-break mean 1.77, SD 0.69; post-break mean 0.99, SD 0.35), and the 2011 and 2013 windows sit on opposite sides of the break. In raw bp the 2013 window average CUSIP spread (1.16) is below the 2011 one (1.83), yet it appears more illiquid in normalized units (0.49 vs 0.092). The '1 SD increase in market illiquidity erodes the premium by 1.6 bp' statement applies the coefficient 1.568 to the CUSIP-level unit. The market-average normalized series actually used has SD 0.31 (0.25 in 2011, 0.81 in 2013), so one SD of that series corresponds to roughly 0.5 bp. Claims that liquidity deteriorated more in 2013 and the cross-episode coefficient comparisons are therefore not like-for-like. Results in raw bp are asserted as 'similar' but not shown. I no longer claim a definitional yield–spread link, because a one-sided or mid yield could pass through at most about 0.5–1 bp per bp of spread, well below the estimated in-window coefficient.
How much liquidity worsened in each episode depends on how the spread data are rescaled, and the 'one standard deviation' effect is quoted in units that do not match the series used.
Severity: 4.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000016 / version 1

Originator: Theorist; stance: MAINTAIN
Several framing claims are stronger than the design supports. The impasses are called 'plausibly exogenous shocks to market perceptions of Treasury safety' even though timing, resolution and CDS movements are endogenous to political and macro news. The window dates D and the at-risk maturity ranges B are chosen ex post. Claims to be 'the first' to show information sensitivity in Treasuries and to improve identification over CP-based work are not backed by direct tests. Statements such as 'safety is necessary but not sufficient' rest on two episodes.
Several claims about 'exogenous' shocks, novelty and 'necessary but not sufficient' conditions should be toned down to match what two episodes can show.
Severity: 3.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000017 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Inference is conducted on 24,494 CUSIP-day observations with regressors that are common to all bills on a given day (US CDS, Spanish-US CDS differential, average bid-ask, repo rate) and standard errors that are only 'robust'. There is no clustering by date and no serial-correlation correction. The effective number of independent observations for the key coefficients is the number of days (750), and for window interactions only 22 days per episode (Table 1). Table 3 regresses a date-level series (daily average bid-ask) on a date-level regressor using all 24,494 CUSIP-day rows, so the series is replicated about 33 times per day. Reported t-statistics, for example 0.116 (SE 0.0245) in Table 3 and the interaction terms in Table 2, are therefore overstated and are not valid evidence for the 'safety at all times / liquidity only in impasses' pattern.
The regressions treat about 33 bills on the same day as independent evidence about a single daily measure of market stress. The real sample is only a few dozen days around the impasses, so the significance levels are too strong.
Severity: 6.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000018 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The 'about 1 bp per standard deviation for both safety and liquidity' comparison rests on non-comparable scalings. The CDS effect is the sum of the daily-difference coefficients (0.0132+0.0918) multiplied by the full-sample CDS level SD of 9.1 bps, giving about 0.95 bp. This is interpretable as a cumulative response to a roughly 9 bp rise, which is close to the ~10 bp rise within each window, but it is not labelled as such and the SD is a full-sample level SD, while within-window CDS SDs are 2.9 and 3.5 bps (Table 1). The liquidity effect of 1.6 bp uses the coefficient on the CUSIP-level normalized spread, whose SD is 1 by construction, whereas the market-average normalized series actually used as the regressor has SD 0.31 (0.25 in 2011, 0.81 in 2013). The two 'standard deviations' are therefore defined over different distributions, and 'roughly equal safety and liquidity effects' in the abstract and introduction is an artifact of those choices. Table 3's '9.1 bps ≈ one SD of illiquidity' has the same mismatch.
The 'one standard deviation' effects of safety and liquidity are computed using different yardsticks, so saying they are about equal does not mean much.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000019 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The liquidity proxy and the dependent variable both come from CRSP end-of-day quotes. The manuscript does not state how the CRSP yield is computed from bid and ask prices or whether the spread is measured in yield units. The market-wide daily average spread includes the at-risk bills whose yields are being explained. A purely definitional link is unlikely to explain the market-average coefficient: one normalized unit is about 0.35–0.69 bp (footnote 12), against an in-window coefficient of about 1.5 bp per unit (Table 2 col. 4), and the own-quote CUSIP coefficient is small in window. The remaining concern is that quote-based spreads on a few stressed bills co-move with those bills' yield jumps (price-pressure and dealer-risk widening). Table 1 shows a normalized CUSIP maximum of 25.0 and a minimum of 0.00, which suggests extreme or stale quotes. The coefficient on 'market liquidity' may therefore partly reflect stressed-bill price pressure rather than a liquidity channel. No leave-out (excluding at-risk bills), fixed-panel, or trade- or depth-based liquidity measure is reported. This weakens the interpretation of the liquidity coefficients and the safety/liquidity decomposition, but less than a mechanical-identity reading would.
The liquidity measure and the yields come from the same quotes and include the same troubled bills. The paper does not show that the liquidity effect is not just stressed bills' prices and spreads moving together, though a pure arithmetic link looks too small to explain it.
Severity: 4.8; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000020 / version 2

Originator: Data_Scientist; stance: NARROW
Cross-episode liquidity magnitudes depend on an ad hoc sub-sample normalization around a break in the bid-ask series (mean 1.78 to 1.00 bp, SD 0.69 to 0.38 around March 7, 2012). The 2011 window lies wholly in the pre-break regime and the 2013 window in the post-break regime. Table 1 shows the post-break minimum jumping from 0.00 to 0.51 bp, which looks like a quotation or tick-convention change, not only a liquidity change. The undocumented break means a normalized unit is about 0.69 bp in 2011 and about 0.38 bp in 2013. Normalized window deteriorations (0.092 versus 0.49) and normalized coefficients (1.88 versus 8.05) are therefore not in common units and overstate the apparent magnitude gap. The ordering of the two episodes plausibly survives in raw units (window-minus-baseline mean spread of about +0.05 bp in 2011 versus +0.16 bp in 2013). The paper asserts that raw-unit results are 'similar' but does not report them. Footnote 12 also says the series is divided by the 'variance'. Pooling both regimes in Eq. 1 with one coefficient per normalized unit imposes comparability that has not been shown.
The liquidity series is rescaled separately before and after March 2012 and appears to change character at that date. The 2013-versus-2011 ordering probably holds in raw numbers, but the size of the gap in the paper's units is not reliable, and the raw results are not shown.
Severity: 4.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000021 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The 'safety' and 'money premium' constructs are not identified by the evidence. The safety proxy is a 5-year CDS spread whose horizon differs from the short-lived risk of delayed payment on bills maturing after the breach date. The paper's own references note currency-risk issues for sovereign CDS, and the 6-month CDS check is mentioned but not shown. CDS spreads, bill yields and bid-ask spreads are all responses to the same impasse news, so Eq. 1 estimates conditional co-movement rather than the causal effect of safety or liquidity on the money premium. The label 'money premium erosion' is applied to any rise in bill yields relative to OIS, which for bills maturing just after the breach date includes compensation for expected delay or default losses as well as the loss of convenience. The OIS neutrality assumption is asserted rather than tested, and the OIS curve is interpolated at the zero lower bound from weekly and monthly tenors.
The data show that bill yields, CDS and bid-ask spreads moved together around two episodes. They do not show that safety and liquidity separately drive a 'money premium', and part of what is called erosion is ordinary compensation for the risk of a delayed payment.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The impasse windows (July 14-Aug 12, 2011; Sept 25-Oct 25, 2013) and the at-risk maturity bands are chosen ex post, apparently around the observed price moves, and the interaction coefficients are identified from only about 22 days each. The sample outside the windows, treated as 'normal times', includes periods in which the paper itself says a Debt Issuance Suspension Period was in effect (May 2, 2011 onward and mid-May 2013 onward, Tables A.1 and A.2). The windows also contain other major events: the S&P downgrade on Aug 5, 2011, the European crisis, and the 2013 government shutdown. The conclusions that safety matters at all times and liquidity only inside impasses rest on this window split. They could be driven by selection of windows on the outcome or by non-debt-limit events.
The 'impasse' and 'normal' periods were drawn by hand after seeing the price spikes. The 'normal' period actually includes months when the debt limit was already binding, and the impasse windows contain other big shocks.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000023 / version 2

Originator: Data_Scientist; stance: NARROW
The headline 'safety erodes the premium at all times; liquidity matters only during impasses' is read from significance patterns in Table 2 col. 4, where the US CDS main effect is 0.0195, the window interaction is -0.0348 (SE 0.0314), and the outside-window liquidity coefficient is -0.0409**. The interaction's interval, roughly [-0.096, +0.027], contains both 0 (an equal safety effect in the window) and about -0.0195 (a zero total in-window safety effect), so the table cannot distinguish the two readings. No base-plus-interaction test, no regime-equality test and no cross-episode test of the liquidity coefficients (1.88 (SE 1.95) versus 8.05 (SE 2.51), cols. 5-6, 127 observations each) is reported. Table 3 shows CDS predicts bid-ask changes in the window (0.116***), so the col. 4 CDS coefficient is a direct effect conditional on a likely mediator. The shrinkage from col. 1 (0.0132+0.0918) is therefore expected under the paper's own mechanism but is not a separable 'safety' effect. The abstract's separability wording needs a total-versus-direct decomposition with uncertainty. The significant, wrong-signed outside-window liquidity coefficient is left unexplained. All intervals are likely too narrow given the date-clustering problem (I000001, I000017).
The paper says safety matters always and liquidity only in impasses. But this rests on one number being significant and another not, and the table cannot tell whether safety matters equally in the window or not at all once liquidity is included. The right total-versus-direct comparisons are missing.
Severity: 5.5; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000024 / version 2

Originator: Data_Scientist; stance: NARROW
The decomposition of erosion into safety and liquidity parts (Eqs. 3-4, Figs. 5-6, Tables B.1-B.4) is not reliable as an attribution. (i) The unconstrained first stage uses per-CUSIP regressions on about 127 observations with seven or more collinear regressors, and window interactions identified from at most roughly 22 days per episode. Table 2 cols. 5-6 show very large SEs and unstable coefficients (OIS 4.177, R² 0.634). (ii) Each component comes from dropping the other block, so each absorbs the omitted block's correlated variation. The shares are overlapping, and the authors concede they are 'not additive'. The paper's reading of that non-additivity as support for the theory is a collinearity result the theory does not uniquely predict. (iii) The bars in Figs. 5-6 are differences of estimates shown without uncertainty, and second-stage SEs ignore first-stage estimation error. It is unclear whether constrained or unconstrained first-stage coefficients feed the figures. (iv) In 2011 the factors explain almost none of the average erosion (Table B.1, Jul 29: 7.214 baseline versus 7.254 combined), which the authors call 'a bit of a puzzle'. The Appendix B column labels are also undefined, which makes the attribution hard to audit.
The split of the price rise into a 'safety part' and a 'liquidity part' rests on very small samples and overlapping measures, has no error bands, and explains almost nothing in 2011. It should be treated as illustration, not measurement.
Severity: 6.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000025 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The claim that Treasury bills 'become information sensitive past a safety tipping point', and that a large safety decline is a necessary condition for illiquidity, is not identified. The nonlinearity is tested only through an impasse-window dummy (Tables 2-3) and a '2 SD over 10 days' indicator. The window dummy captures calendar-episode effects, not a threshold in safety. In Table 3, the large-CDS-change effect disappears once the window interaction is included (-0.00215 vs 0.117), so these indicators cannot be separated, and the authors' suggestion that the impasses were 'plausibly exogenous' is untested. The within-window CDS variation is small (SD 2.9 and 3.5 bps). The CDS level in 2011 (about 57 bps) exceeded 2013 (about 35 bps), yet liquidity deteriorated more in 2013, which contradicts a single safety threshold and is relabelled as 'necessary but not sufficient'. With n=2 episodes, necessity cannot be established.
The paper shows that spreads widened during the two impasses when CDS rose. It does not show a safety threshold. The 'impasse' label is doing the work, and the bigger safety shock in 2011 produced less illiquidity.
Severity: 7.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000026 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The repo-market evidence for 'pooling in 2011, separating in 2013' is weak. (i) The assertion that in 2011 participants 'were not able' to distinguish collateral is not supported by any cited evidence in the text, since the GAO quote concerns 2013. (ii) The test (Eq. 5, Table 4) regresses the yield change of all bills (24,494 observations, mostly not at-risk) on the GC repo rate change, though the hypothesis concerns at-risk collateral. (iii) The coefficient difference (0.133 for 2011 against 0.0599 for 2013) is significant only at the 10% level, with uncorrected standard errors and a bounded repo rate (Table 1 min 0.0). (iv) Repo and bill rates may co-move in 2011 for reasons unrelated to collateral distinguishability, such as common funding and monetary conditions. The Eq. 5 text also uses Ωc,t in levels while the dependent variable is differenced. (v) Two episodes differ in many ways that the paper itself documents: the European crisis in 2011, the 2013 shutdown, and the bid-ask break. The cross-episode difference cannot be attributed to the information structure.
The finding that repo rates tracked bill yields more in 2011 than in 2013 is a weak and thinly tested pattern. It is then read as proof that market participants could tell collateral apart in 2013 but not in 2011, which the paper never shows directly.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000027 / version 2

Originator: Data_Scientist; stance: NARROW
The agency discount-note substitution evidence (Section 6.3, Figs. 8-9, Tables B.5-B.6) is thin and does not discriminate between episodes. The riskiest-bill comparison rests on one matched bill and its note counterparts (Fannie and Freddie), with SEs of about 1.1-1.5 bp in 2011. Notes are matched to bills by maturity date. The paper does not assess quote staleness of the Bloomberg secondary yields and has no quantity or holdings data to show substitution. In 2011 the note excess is about 4-6 bp from Jul 25 through Aug 5 (4.28 on Aug 4, 3.11 on Aug 5) and persists after the Aug 2 resolution while the bill's excess collapses, so the claim that notes 'track more closely' in 2011 than 2013 is not shown quantitatively. In 2013 the rise to about 4 bp after Oct 16 is compatible with a switch back from notes to bills, but the paper offers no formal test, no alternative explanation (for example note supply or GSE-sovereign linkage after the Aug 2011 downgrade) and no cross-episode statistical comparison.
The agency-note evidence rests on very few securities, uses only yields, and has no test comparing 2011 with 2013. It is suggestive of substitution at best.
Severity: 4.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000028 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Data construction and robustness are not documented well enough to audit the evidence. (i) The 185 CUSIPs and 24,494 observations come with no description of filters or counts by maturity. (ii) CMBs are dropped partly because one 2013 CMB 'would likely boost our estimates of the erosion', an outcome-based exclusion with no results shown including it. (iii) The handling of holidays inside first differences (for example Oct 14, 2013, when yields and OIS may reflect a multi-day change) is not described, nor is the alignment of CDS, OIS and CRSP quote timing. (iv) OIS is interpolated at the zero lower bound from weekly and monthly Bloomberg tenors by a quadratic spline, which adds measurement error to a key regressor, and annualized yields on bills a few days from maturity are sensitive to quote rounding. (v) Several robustness claims (6-month CDS, additional controls, bootstrapped SEs, no-normalization results) are asserted but not shown, and no data or code are provided.
Key choices about which bills and days are in the sample are not explained, one exclusion was motivated by its effect on the results, and several robustness claims are asserted but not shown, so the evidence cannot be fully checked.
Severity: 4.2; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000029 / version 2

Originator: Data_Scientist; stance: MAINTAIN
There are local reporting errors that make the tables harder to verify. Table 2's legend states that '*, **, and ***' denote the 1, 5 and 10 percent levels, the reverse of the convention used in the appendix tables. Table 2 column 6 line 5 reports 0.147 with SE 0.0133 and no stars, which is inconsistent with its neighbours (SE 0.0971 in column 5). Line 9 is labelled 'CUSIP bid-ask spread' without 'Norm.'. Footnote 12 says the spread is divided by the 'variance' although the text and Table 1 imply the standard deviation. Eq. 5 and Table 4 mix OIS in levels with differenced yields. Column labels in Tables B.1-B.4 ('Constrained', 'Liquidity', 'US Safety', 'All Safety', 'Combined') are not defined clearly enough to identify which block has been removed in each column.
A few table labels and typos make the numbers harder to check, and the appendix column headings are unclear.
Severity: 2.0; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000030 / version 1

Originator: Econometrician; stance: MAINTAIN
Eq. 1 pools all 185 bills with common slopes on date-level safety and liquidity factors and has no at-risk or time-to-breach interaction. The variation the paper is trying to explain is mostly cross-sectional by distance to the breach date. Excess erosion for at-risk bills is about 15–46 bp in 2013 (Table B.4), against average erosion of roughly 1–7 bp (Tables B.1–B.2), and the yield maximum is 54.9 bp (Table 1). A date-level factor can load on at-risk bills only through bill-specific coefficients, which the paper estimates on 127-observation single-bill regressions (Table 2 cols. 5–6). The pooled in-window coefficients (cols. 1–4) are therefore averages over heterogeneous exposure. They are plausibly driven by a few at-risk bill-days among the roughly 1,433 window observations (Table 1) and by a few extreme days. The paper reports no influence diagnostics, such as dropping the peak days or the at-risk set, and no triple-difference specification (factor × window × at-risk/time-to-breach) estimated on the full panel with date-level inference. The pooled results therefore do not speak cleanly to either the average erosion or the excess erosion that Figures 5–6 decompose.
The main regression gives every bill the same sensitivity to market-wide measures, but the big price jumps hit only bills maturing right after the deadline. The headline coefficients may therefore reflect a handful of bills on a handful of days, not a general relationship.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000031 / version 1

Originator: Theorist; stance: MAINTAIN
The pooled 'constrained' first stage (Eq. 1, Table 2 cols. 1–4) imposes one slope on market-wide safety and liquidity factors for all 185 bills, including bills maturing long after the breach date. The paper's own hypothesis implies strongly maturity-dependent exposure. At-risk bills show excess erosion of up to about 45 bp (Table B.4), against average erosion of roughly 7 bp. The pooled in-window interactions (e.g., 1.568 on the average bid-ask spread) are therefore probably identified largely from the few bills, among about 33 per day, whose yields spike at the same dates as the date-level regressors. This leverage cannot be distinguished from a market-wide elasticity. The per-bill estimates (cols. 5–6) differ wildly from the pooled ones in sign and size (e.g., the 2013 CDS coefficient −0.121 against a pooled +0.0195), which indicates that the common-slope restriction is rejected in spirit. The headline 'about 1 bp across the T-bill yield curve' is thus an average over heterogeneous exposures that the theory says should not be pooled. The paper makes no attempt to let loadings vary with distance to the breach date, nor to report the pooled results excluding the set B bills.
The headline numbers assume every bill responds to safety and liquidity in the same way. Yet only bills maturing near the deadline were really in danger, and a few of those bills probably drive the pooled results.
Severity: 5.0; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000032 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The market-wide liquidity regressor is the first difference of the daily cross-sectional average of normalized bid-ask spreads over 'outstanding T-bills'. The set of outstanding CUSIPs changes every day as bills are auctioned, age and mature. 185 CUSIPs generate 24,494 CUSIP-days, about 33 per day, so the average is taken over a small and shifting panel. First differences of this average therefore combine true liquidity changes with compositional jumps. Examples are the entry of a new, more liquid on-the-run bill, the exit of a maturing bill, and the exclusion of CMBs. The paper does not state whether the average is computed over a constant set of bills, weighted by size or tenor, or adjusted for remaining maturity. Spread levels clearly differ by CUSIP and by age: the CUSIP-level SD is about 0.69 bp pre-break, and the normalized max is 25. Normalization uses one sub-sample mean and SD for all CUSIPs, so it does not remove cross-sectional level differences. Because a few extreme at-risk bills enter the average, the key 2013 liquidity shock may also partly reflect composition around the breach date. The Table 2 liquidity coefficients (1.5 to 8.05) and the Table 3 safety-to-liquidity link both rely on this constructed series. A fixed-panel or maturity-adjusted average, or one that excludes the at-risk bills, is not reported.
The 'market liquidity' series is an average over whichever bills happen to be outstanding each day. When bills enter and leave, the average can jump for reasons unrelated to market liquidity, and the paper does not show it has controlled for that.
Severity: 4.0; confidence: 4.5
Late: False; later valid response opportunities: 2

### I000033 / version 2

Originator: Theorist; stance: NARROW
The abstract and introduction say a decline in safety 'erodes the money premium at all times'. Table 2 puts the outside-window CDS loading at about 0.013 (col. 1) and 0.0195 (col. 4), and the in-window loading at about 0.105 (col. 1). At the 9.1 bp full-sample CDS SD this is about 0.12–0.18 bp of yield outside the windows against about 0.95 bp inside. The body text does note the eight-fold magnification. The abstract's wording nonetheless suggests a constant safety effect and understates a regime-dependent slope. The paper does not discuss what an information-sensitivity account predicts for the safety slope itself, nor that the outside-window sample includes debt-issuance-suspension periods, so the 'normal' slope may not be normal.
Safety matters 'at all times' only in a technical sense. The effect is tiny outside the impasses and about eight times larger inside them. The body of the paper says so, but the abstract's wording hides it.
Severity: 2.5; confidence: 4.5
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 17

Total tokens: 1987552

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
