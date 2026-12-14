# exp-12 review: COMPLETE

Run: 20261107_015611_2228b2c0b3
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A useful measurement paper. It produces new horizon-specific revision facts for the Fed staff output gap and a transparent factor stochastic volatility framework built on stacked forecast vintages. Its interpretive claims currently outrun the design. The bands describe dispersion of the staff's common component rather than uncertainty about the true gap, and the forecast-error independence assumption conflicts with the model's own dynamics. The variance-share summaries appear to mix innovation and unconditional scales, and the bands are never validated against the realized revisions the paper tabulates. The VAR 'demand' and 'uncertainty' shocks use smoothed, generated innovations that are blends of other shocks. The ranking of the Tealbook gap above the HP and Hamilton filters rests on an informal, non-matched criterion. Most repairs are feasible with existing data and sampler output, so the recommendation is a resubmission with substantial re-analysis and narrower claims.

## Rationale

Summary of the record. All three reviewers (Econometrician, Data_Scientist, Historian) completed PRE, both debate rounds and POST. Each independently reached RESUBMIT with repair scope level 2. No issues were retracted.

The debate changed the record in three ways:
- The Data_Scientist conceded that comparing the factor's level credible band with the one-step innovation SD was a category error, and narrowed I000012 accordingly. The concern about the generated, smoothed regressor survives, but its magnitude is now an unquantified omission rather than a demonstrated size.
- The Historian narrowed I000024 by dropping an overstated sub-item.
- The Econometrician sharpened I000002 in round 2. Peers did not test that revised version, although they engaged the closely related I000009, which the Econometrician strengthened with a derivation of mechanical cross-horizon dependence.

Late concerns received no peer test. I000029 (no test of the turning-point claim) was raised in round 2. I000030 (data-definition revisions mixed with staff error) and I000031 (Great Moderation framing) were raised only at POST. I weigh these as plausible, lower-confidence points, not as established defects.

Strongest credible contribution. All reviewers agree on what survives:
- New horizon-specific revision statistics (h=-16 to +8) for Tealbook output gap estimates, using a fixed 12-quarter window that avoids treating any vintage as truth. The paper states that only the nowcast column updates Edge & Rudd.
- A benchmark of those statistics against real-time HP, Hamilton, Mueller-Watson and trend filters.
- A transparent factor stochastic volatility model fitted to a stacked panel of vintage/horizon estimates, yielding horizon- and time-specific dispersion.
- The finding that loadings fall toward zero beyond about five quarters.
These descriptive and measurement contributions are credible.

Soundness: four clusters of current concerns.

(1) What the factor and its bands measure (I000001, I000020, I000009, I000002).
- Section 3 concedes the factor 'is not a true output gap'. Yet the paper calls its volatility 'the volatility of the business cycle, a measure of macroeconomic uncertainty', and the discussion speaks of the 'true latent output gap'.
- With a diagonal Omega_t and a single factor, persistent errors shared across staff vintages are absorbed into f by construction.
- The Econometrician argued that, if the forecast vintages are forecasts of a persistent AR(2) state, their errors mechanically contain accumulated future innovations and (1-lambda_h)f_t. Such errors are correlated across horizons and with f, so the diagonal-Omega independence is not neutral.
- Footnote 11 builds the Tealbook-path bands by adding simulated e to the Tealbook projection. That yields a band around lambda_h·f, not around f or the realized gap.
- These points are well supported by the manuscript's own equations and Figure 4. They damage the interpretation of the uncertainty results more than the factor extraction itself.

(2) Uncertainty summaries and their validation (I000003, I000016, I000007, I000010, I000028).
- The Figure 3 notes explicitly define the variance share as λ²e^{hft}/(λ²e^{hft}+e^{hit}). These are innovation variances of highly persistent processes (φ1=1.47, φ2=-.52; ρ about .87–.91).
- A back-of-envelope using the Table 3 medians suggests a scale distortion of about 2.3. That is close to the gap between the model nowcast noise-signal ratio (about one) and Table 1's .47, which the text calls analogous. The reviewers note that the basis of the bottom panel is not stated, so the mismatch of objects is firm but the size explanation is suggestive.
- No coverage or calibration check against the realized revisions in Table 1 is reported, including the -8.4 pp 2009Q2 tail. Reviewers identified the correct object for such a test: (λ_h−1)f+e_h−e_{-12}.
- 'Could not reject unbiasedness' is asserted without a test. Naive t-ratios of about 2.4 at h=-8 and 1.6 at h=-12 are only indicative given overlapping revisions, but they show the claim needs a HAC-robust check. Horizon-specific intercepts relative to the anchor appear identifiable.
- The headline 'very uncertain, even well after the fact' is not reconciled with backcast noise-signal ratios of .22–.33 and a backcast error SD of about .3 pp.

(3) The VAR stage (I000004, I000012, I000022, I000013, I000025, I000005, I000023, I000011, I000026, I000027).
- The innovations are full-sample, smoothed posterior medians that incorporate later vintages, and they enter a recursive VAR as if observed. The bootstrap bands ignore posterior uncertainty in them.
- Table 4 shows the gap innovation is a blend of other shocks (TFP .48, EBP -.53), which undercuts the 'aggregate demand shock' and Taylor-rule readings. The judgmental gap is also built from contemporaneous GDP, employment and wage data, so some co-movement may be mechanical.
- The Table 4 comparators mix innovations with persistent levels, and no multiple-testing adjustment is applied.
- The volatility 'uncertainty shock' is a random-walk SV increment. It rises with large 2008–09 residuals, is not significantly related to any of the four uncertainty proxies, and gets no pre-2007 robustness check.
- Early-sample identification is weak: essentially one measurement per quarter before about 1993–96, the anchor h=-12 exists only from 1993, and loadings are time-invariant. End-of-sample identification is also weak, with no backcasts after 2010Q3.
- These problems place the structural readings of Section 5 in serious doubt. The descriptive co-movement evidence remains.

(4) Ranking gap measures (I000006, I000014, I000021).
- The claim that HP and Hamilton gaps are 'gravely mismeasured' rests on an undefined 'sensible versus puzzling' IRF criterion applied to models that differ in information set, horizons, samples and measurement counts.
- It sits uneasily with Table 2, where Hamilton revision noise is among the lowest.
- Figure 11 shows that the Tealbook responses themselves change with the sample.
- This undermines one of the paper's three stated contributions.

Reporting inconsistencies (I000015, I000018) are documentation problems rather than refutations, but they matter for reproducibility. The '127 nowcasts (1984Q1–2013Q3)' does not match a window of about 119 quarters. The thinning factor is given as 10 in the text and 1 in the appendix. Parameter counts do not match 21 measurement errors. Section 6 describes a 70% interval with a width that matches a 90% interval elsewhere. The final vintage is given as October 2013 in some places and December 2013 in others.

Stated novelty. Reviewers agree:
- Methodological: MEDIUM. The FSV machinery is standard, but applying it to stacked vintage/horizon panels of a judgmental gap is a bounded new ingredient. The Historian (I000019) shows the contribution paragraph overstates this: it claims prior work 'had to assume' a true estimate while citing Jacobs & van Norden's latent-truth model and multi-horizon uncertainty work without contrasting them.
- Empirical: MEDIUM, from the horizon-specific revision facts.
- Policy: LOW. The bands are motivational and unvalidated.
- Theoretical: NONE.

Insight: MEDIUM. Treating a forecast path as noisy readings of a latent object, decomposing uncertainty by horizon, and asking what the implied object co-moves with are all useful. Illumination is limited by the conflation of innovation and unconditional scales, by the unexamined meaning of the volatility 'shock', and by the informal validity criterion.

Repair scope: level 2. Most fixes use existing data and sampler output:
- posterior cross-horizon residual correlations;
- a backcast/nowcast-only re-estimate;
- recomputing Figure 3 on an unconditional basis;
- posterior-predictive coverage tests;
- HAC-robust bias tests or horizon intercepts;
- a draw-wise VAR with filtered innovations;
- truncation and subsample checks;
- a matched comparison of Tealbook with the filters.
The identification limit on shared staff error cannot be estimated away and must be handled by reframing. Respecifying the forecast measurement equation is at the upper edge of this scope.

Verdict: RESUBMIT. The central descriptive contribution holds, but the headline interpretations (uncertainty about 'the' gap, macroeconomic uncertainty shocks, demand-shock readings, superiority of the Tealbook gap) are not yet supported. The repairs keep this substantially the same paper.

## Author letter

Dear Author,

The reviewers value the new data object, Tealbook output gap vintages stacked by horizon. They also value the fixed 12-quarter revision window, which avoids declaring any vintage to be truth. The horizon-specific revision facts in Tables 1–2, the transparent factor stochastic volatility measurement model, and the finding that factor loadings fall toward zero beyond about five quarters are seen as genuine contributions. All three reviewers recommend a resubmission rather than rejection. They also agree that several headline interpretations go beyond what the design supports. The main points follow.

1. What the factor measures. The factor is identified only as the common component of staff vintages, and Omega_t is diagonal. Persistent errors shared across vintages are therefore absorbed into f. Section 3 says so correctly, but the abstract, introduction and discussion describe the factor's volatility as macroeconomic uncertainty and refer to the 'true latent output gap'. Please adopt the common-component framing throughout and discuss what shared staff error implies for your bands.

2. The measurement equation for forecasts. If the h-quarter-ahead paths are forecasts of a persistent latent state, their errors contain accumulated future factor innovations and a (1−λ_h)f term. These errors are mechanically correlated across horizons and with f. Please:
- report posterior cross-horizon correlations of e for the same quarter, using your existing draws;
- re-estimate on backcasts and nowcasts only;
- either model the forecast errors accordingly or restrict how you interpret long-horizon 'measurement error'.
Please also state that adding simulated e to the Tealbook path (footnote 11) gives a band around λ_h·f, not around f or the realized gap.

3. Uncertainty summaries. The Figure 3 variance shares are built from innovation variances of highly persistent processes. Please recompute them, and the noise-signal ratios, on an unconditional-variance basis, or report both bases. Then reconcile the model nowcast ratio (about one) with Table 1's .47, and both with the stability finding of Edge & Rudd. Please tie 'very uncertain, even well after the fact' to specific horizons and sample regions, since your backcast error is about .3 pp.

4. Validation and bias. Please test the bands against the realized revisions you already tabulate. Use posterior-predictive draws of (λ_h−1)f+e_h−e_{−12}, and include the 2009Q2 tail. Replace 'could not reject unbiasedness' with an autocorrelation-robust test, or estimate horizon-specific intercepts relative to the anchor.

5. VAR evidence. The innovations entering the VAR are smoothed, full-sample posterior medians, and their estimation error is not propagated. Please:
- use filtered or recursive innovations, or run the VAR draw by draw;
- report lag length and the treatment of non-stationary variables;
- check robustness to pre-2007 and pre-2010 truncation, especially for the volatility shock, and to the thinly measured pre-1996 period;
- assess the stability of the time-invariant loadings over that period.
Table 4 indicates the gap innovation is a blend of shocks, so please describe the responses as co-movement rather than as an aggregate demand shock or a Taylor-rule estimate. Please distinguish the factor's volatility innovation from the uncertainty measures of Bloom and of Jurado et al. before comparing magnitudes. It is not significantly related to any of the four uncertainty proxies in Table 4. Please also rebuild Table 4 so that all comparators are innovations measured over a common sample, and address multiple testing.

6. Ranking gap measures. The conclusion that HP and Hamilton gaps are 'gravely mismeasured' rests on an informal criterion applied to models with different information sets, horizons and samples. It also sits uneasily with Table 2. Please either pre-specify a criterion and use a matched comparison, or soften the claim. A turning-point test, or a rewording of the abstract's turning-point claim, would also help.

7. Positioning. Please revise the claim that prior work 'had to assume' a true gap, and state what your approach adds relative to Jacobs & van Norden (2011), Garratt et al., Aastveit & Trovik, and the multi-horizon forecast-error literature you cite. Please align the Great Moderation motivation with the modest volatility decline your 1984+ sample can show. Please correct the introduction's description of the HP-filter responses.

8. Documentation. Please reconcile the following:
- the 127 nowcasts against the stated 1984Q1–2013Q3 window;
- Table 1's observation counts, and the missing-estimate rules its notes refer to;
- the final vintage (October versus December 2013);
- the thinning factor (10 versus 1);
- the parameter counts in Appendix A3;
- the 70% versus 90% interval widths.
Please add a table showing data availability by quarter and horizon, explain how vintages are selected and how the data sources are spliced, and report prior sensitivity for the volatility parameters. Please also consider separating GDP data revisions from changes in staff judgment when interpreting revisions as noise.

We look forward to a revised version.

## Revision path

1. Reframe the estimand as the common component of Tealbook vintages throughout. Remove 'true latent gap' and 'macroeconomic uncertainty' language unless it is supported.
2. Diagnose and, where needed, relax the measurement structure:
   - posterior cross-horizon residual correlations;
   - a backcast/nowcast-only model;
   - a correlated-error or forecast-consistent specification;
   - horizon intercepts or HAC-robust bias tests;
   - a stability check on the loadings before 1996.
3. Recompute the Figure 3 shares and noise-signal ratios on an unconditional basis. Reconcile them with Table 1 and with Edge & Rudd, and recalibrate the abstract.
4. Validate the bands with posterior-predictive coverage of realized 12-quarter revisions, and clarify that the Tealbook-path bands are bands for λ_h·f.
5. Redo the VAR stage:
   - filtered or recursive innovations, or a draw-wise VAR;
   - reported lag length and stationarity treatment;
   - truncation checks (pre-2007 and pre-2010) for both the level and volatility shocks;
   - a Table 4 rebuilt on comparable innovation series with multiple-testing caution;
   - descriptive rather than structural labels for the shocks.
6. Replace the 'sensible IRF' ranking with a pre-specified, matched-sample, matched-information comparison, or drop 'gravely mismeasured'. Test or reword the turning-point claim.
7. Sharpen the literature positioning relative to the cited latent-truth and multi-horizon uncertainty work.
8. Fix the documentation and reporting inconsistencies, add a panel-availability table, run prior sensitivity, and optionally decompose revisions into data-definition and judgment components.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The revision-statistics section is solid and the FSV idea is reasonable. But the headline interpretations rest on a measurement model with questionable structure: independent errors, forecasts as proxies for the same latent object, and uncertainty metrics computed from innovation variances. They also rest on VAR responses to constructed, smoothed 'innovations' that the paper itself shows to be a blend of other shocks. The conclusion that HP and Hamilton gaps are 'gravely mismeasured' follows from an informal, non-formal criterion on non-comparable information sets and samples. The core data and idea are salvageable, but substantial respecification and validation are needed before the uncertainty and shock-response claims can be trusted.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The FSV machinery is standard and acknowledged as such. The new ingredient is applying it to successive vintage and horizon forecasts of one latent object, with vintage-specific stochastic-volatility measurement errors. This yields horizon- and time-specific uncertainty. It is a bounded, useful adaptation rather than a new estimator. |
| empirical | MEDIUM | The horizon-specific revision statistics for Tealbook backcasts, nowcasts and forecasts, using a fixed 12-quarter window, are new facts. So is the comparison with the noise of the HP, Hamilton and Mueller-Watson filters. The VAR evidence is weaker because the shocks are not credibly identified. |
| theoretical | NONE | The paper has no theoretical model or derivation. Interpretations such as hiring frictions or sticky prices are informal asides. |
| policy | LOW | Quantifying uncertainty around the Fed's own gap path is policy-relevant. However, the reported bands are not validated against realized revisions, and the Orphanides-type policy implications are only gestured at, not analysed. |

Insight: MEDIUM — Treating a judgmental forecast path as noisy measurements of a latent object, and asking how that object relates to other macro variables, is a useful reframing. The decomposition of uncertainty by horizon is also informative. The explanation of why the object should be a demand-type shock, why forecasts load near zero on the factor, and what volatility innovations mean economically is thin.
Repair scope: 3 — The measurement equation must be re-specified so that forecast errors are not treated as independent noise unrelated to factor innovations. The uncertainty metrics must be recomputed with unconditional variances. The 'shock' analysis needs a defensible identification or substantial downgrading. The model's bands need validation against realized revisions. This is new core modelling and design work, though the same paper and data survive.
Revision path: (1) Re-specify the measurement model. Allow a staff-specific component common across vintages, let forecast errors cumulate future factor innovations (or model forecasts as conditional expectations), and consider restricting the factor to backcast/nowcast information while treating forecasts separately. (2) Report uncertainty in terms of unconditional variances and recompute the Figure 3 shares and noise-signal ratios; construct bands around the factor and the forecast consistently with the loadings. (3) Validate the bands against realized 12-quarter revisions using the data already in hand (coverage, tail events such as the 2009Q2 revision), and report prior-sensitivity for the stochastic volatility. (4) Either build a credible identification for the output gap and uncertainty innovations (accounting for the smoothed, ex-post-informed construction, generated-regressor uncertainty, lag length and sample size, and the Great Recession's influence on the volatility shock) or recast Section 5 as descriptive co-movement. (5) Replace the 'sensible IRFs' criterion for discriminating among gap measures with a formal comparison on a common sample and information set, or drop the claim that the HP and Hamilton gaps are 'gravely mismeasured'. (6) Fix the reporting inconsistencies and calibrate the abstract's wording.

### Data_Scientist: OK

Verdict: RESUBMIT
The project is a reasonable and useful use of a rich, underexploited real-time data set, and its descriptive revision evidence is valuable. Several central interpretive claims are weakly supported. The uncertainty bands depend on an untested independent-error factor structure and on very sparse early-sample data. The VAR validation of the Tealbook gap uses smoothed, generated, partly mechanically linked innovations. The ranking against HP/Hamilton compares objects built on different information sets. Data-construction details are inconsistent or missing (observation counts, vintage selection, sampler settings). These problems can be addressed within the same paper, so the verdict is RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | Stochastic-volatility factor models are standard, as the paper itself cites. The new ingredient is using successive vintage and horizon estimates of one quarter's gap as noisy proxies of a latent state, with horizon-specific stochastic volatility. This gives time-varying uncertainty over the whole gap path without assuming any vintage is truth. The advance is bounded because the identification and independence assumptions are not stress-tested. |
| empirical | MEDIUM | Revision statistics for Tealbook backcasts and forecasts (not just nowcasts) at several horizons, set beside real-time HP, Hamilton and Mueller-Watson filters, are new facts. Output-gap innovations are also related to a battery of other shocks. The facts rest on a sparsely populated vintage panel with unclear sample alignment, which limits their weight. |
| theoretical | NONE | The paper offers no theoretical model or derivation. The policy motivation (Orphanides 1998) is cited, not developed. |
| policy | LOW | The paper quantifies how uncertain the staff gap path is. It also suggests that a gap-uncertainty measure relates to downturns. However, it draws no concrete implications for policy rules or communication, and those implications are not evaluated. |

Insight: MEDIUM — Judging a latent gap by the economic coherence of its innovations, rather than by inflation forecasts, is an interesting framing. The finding that the staff gap is a blend of TFP, financial-uncertainty and monetary shocks gives some interpretation. The intellectual payoff is limited because the criterion ("sensible" impulse responses) is informal and potentially mechanical, and the horizon-specific uncertainty interpretation is not tied to an explicit information structure.
Repair scope: 2 — The main repairs can be done with existing data and the existing model. They include allowing cross-vintage error correlation, prior and specification sensitivity, and documenting the sample construction and vintage alignment. They also include handling generated-regressor and look-ahead issues in the VAR stage, and building like-for-like cross-filter comparisons. This is substantial re-analysis but not a new design.
Revision path: (1) Document the vintage panel fully: which Tealbook enters for each quarter and horizon, how the two data sources are spliced, why N is 71 against about 127 nowcasts, and the exact sample for each table. Align the statistical-filter and Tealbook samples. (2) Relax or test the independence of measurement errors across vintages, the zero-mean/unbiasedness restriction, and the sensitivity to priors and to B and H. Show what identifies the factor volatility before 1996. (3) Recompute the variance-share and noise-signal measures on a consistent (level or innovation) basis. (4) For the VAR, propagate posterior uncertainty (or use draws), use filtered or real-time innovations, and address that the Tealbook gap is itself built from employment, GDP and wage data. (5) Make the Tealbook-versus-HP/Hamilton comparison like-for-like and normalise shocks. (6) Evaluate the recursive nowcast against the raw Tealbook nowcast and later vintages. (7) Temper wording such as "gravely mismeasured", "aggregate demand shock" and "very uncertain", and reconcile the text-appendix inconsistencies (thinning, parameter counts, interval levels).

### Historian: OK

Verdict: RESUBMIT
The paper offers a useful, bounded advance. It extends the real-time revisions of the Federal Reserve output gap to all forecast and backcast horizons, and it builds a factor-stochastic-volatility measurement model on vintage estimates. The multi-horizon revision evidence (Tables 1–2) and the horizon-specific, time-varying uncertainty bands (Figs. 3, 5) are the most defensible results. The weaker parts are the positioning and the interpretation. The paper claims the prior literature had to treat some estimate as 'true', but its own citations (Jacobs & van Norden, Garratt et al., Aastveit & Trovik, Clark et al.) already move toward latent-truth and multi-horizon uncertainty treatments, and it does not delineate the difference. Its rhetoric slides from 'uncertainty about the Tealbook-implied common factor' to 'uncertainty about the true output gap'. The Section 5 argument that Tealbook gaps are better than HP or Hamilton gaps rests on an undefined 'sensible response' criterion, applied to generated, smoothed innovations in a recursive VAR. Repairs are mostly reframing and additional analysis within the existing data and model, so this is a resubmission rather than a rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The ingredients are standard: factor stochastic volatility, cited to Pitt & Shephard and Chib et al.; the Gibbs sampler follows Kim–Shephard–Chib and Carter–Kohn; and latent 'true values' with autocorrelated revision errors come from Jacobs & van Norden. The new ingredient is applying them to a stacked set of vintage and horizon estimates of one quarter's gap. This yields horizon-specific, time-varying measurement-error volatilities for a judgmental forecast path, which is a bounded but real advance. The paper does not clearly separate the approach from the multi-horizon time-varying forecast-error literature it cites (Clark, McCracken & Mertens 2018; Knüppel). |
| empirical | MEDIUM | The paper extends the Edge & Rudd nowcast revision analysis to backcast and forecast horizons using Tealbook path data through 2013. It adds an updated sample that includes the Great Recession and compares against HP, Hamilton and Mueller–Watson real-time filters. The authors state that the non-nowcast horizons are new. These facts are useful and appear original within the cited record. The VAR evidence is conditional on the generated innovations and is more fragile. |
| theoretical | NONE | No new theory or formal result is offered. The paper's interpretive claims about 'aggregate demand' and 'macroeconomic uncertainty' are empirical readings, not theoretical contributions. |
| policy | LOW | Uncertainty bands around staff gap paths and the volatility of revisions bear on how aggressively policy should respond to the gap (Orphanides 1998). The paper does not carry this through to a policy-rule or welfare exercise. The paper uses only a pre-2014 Tealbook sample, so the policy implications stay suggestive. |

Insight: MEDIUM — The paper offers a useful decomposition of revision variance by horizon, a variance share attributed to the common factor versus idiosyncratic measurement error, and the observation that loadings fall toward zero beyond about five quarters. These illuminate how much of a staff gap path is signal. The conceptual bridge to 'what the output gap is' is thinner: it depends on a loosely specified standard of 'comprehensible' VAR responses, and it blurs the factor with the true gap and with a demand concept.
Repair scope: 2 — Needed: a narrower and more accurate literature positioning; reframing of what the factor measures; a formal, pre-specified criterion and like-for-like comparison for the HP/Hamilton versus Tealbook VAR exercise; and handling of generated regressors and two-sided smoothing. All can be done with existing data and model, but some re-analysis of Section 5 is substantial.
Revision path: (1) Rewrite the contribution paragraph to engage Jacobs & van Norden, Garratt et al., Aastveit & Trovik and Clark–McCracken–Mertens/Knüppel, say what the multi-horizon vintage-based FSV adds relative to each, and drop 'had to assume a particular estimate is true'. (2) State consistently, in abstract and conclusion, that the factor is the common component of Tealbook vintages, and discuss what a shared, persistent staff error would do to the reported bands. (3) Define ex ante what makes a gap-innovation response 'sensible'. Compare Tealbook, HP and Hamilton gaps on matched information sets, sample and construction, and soften 'gravely mismeasured' unless the comparison survives. (4) Use real-time (filtered) innovations or propagate posterior uncertainty into the VAR and bands, and show that results hold for these. (5) Distinguish the volatility of the gap from forecast-based uncertainty measures before comparing with Bloom and Jurado et al. (6) Correct the intro description of the HP/Hamilton VAR results and the description of what prior literature used to discriminate among gap estimates.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The revision statistics and the multi-vintage factor idea are a real, bounded contribution. The headline interpretations are not yet supported. The factor is identified only as the staff's common component, so 'uncertainty about the output gap' and 'macroeconomic uncertainty' are stronger than the design allows. The measurement equation treats forecast errors as independent noise, although they mechanically contain accumulated future factor innovations and shrinkage terms. Bands built by adding e to the Tealbook path cover lambda*f and are never checked against the realized-revision data the paper tabulates. The Figure 3 summaries likely mix innovation and unconditional scales. A back-of-envelope using Table 3 medians suggests a factor of about 2 to 2.3, but I cannot confirm which scale the figure uses. The VAR evidence relies on smoothed, generated innovations that Table 4 shows to be a blend of other shocks. The ranking of the Tealbook gap over HP and Hamilton rests on an informal criterion applied to non-matched samples and information. These problems are material but mostly addressable with existing data and sampler output, so the project is a resubmission and not a rejection. The debate narrowed one point: the comparison of level-band width with the innovation SD was a category error. That narrowing affects the generated-regressor magnitude claim, not my own issues.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The factor stochastic volatility machinery is standard, and the paper cites it as such. The bounded new ingredient is applying it to a stacked panel of vintage and horizon estimates of one quarter's gap. This gives horizon-specific, time-varying measurement-error volatility for a judgmental gap path, without declaring any vintage to be truth. The debate showed the measurement structure is not stress-tested: the diagonal Omega, the zero-mean restriction, and bands that cover lambda*f rather than f. That limits the weight of the advance, but not its existence. |
| empirical | MEDIUM | Fixed 12-quarter-window revision statistics for Tealbook backcasts, nowcasts and forecasts are new facts beyond the nowcast-only literature. The comparison with the noise of HP, Hamilton and Mueller-Watson filters adds to them. These descriptive results are the sturdiest part of the paper. The VAR evidence is more fragile because of the generated, smoothed innovations. |
| theoretical | NONE | No theoretical model or derivation is offered. The demand and uncertainty interpretations are informal asides. |
| policy | LOW | Quantifying uncertainty around the staff gap path is policy-relevant. But the bands are not validated against realized revisions, and no policy-rule or communication exercise is performed. |

Insight: MEDIUM — Treating a judgmental forecast path as noisy readings of a latent object, and decomposing uncertainty by horizon, is useful. So is the finding that loadings fall toward zero at long horizons. Asking what the gap innovation co-moves with is an interesting framing. Illumination is bounded. The debate showed that the innovation-variance versus unconditional-variance scales, the mechanical dependence of forecast errors on future factor innovations, and the fact that the factor is only the staff's common component are not confronted. The 'sensible response' criterion is informal.
Repair scope: 2 — Debate showed most repairs can be done with the existing data, model and sampler output. These include posterior cross-horizon residual correlations, coverage tests of the bands against realized revisions, recomputing Figure 3 on an unconditional basis, HAC-robust bias tests with horizon intercepts, a draw-wise VAR, truncated-sample checks, and a like-for-like HP/Hamilton comparison. Respecifying the forecast measurement equation (shared staff error, accumulated future innovations) and toning down the structural readings is substantial. The identification limit on shared staff error cannot be repaired and must be handled by reframing. The paper remains the same paper, so this is level 2 rather than the level 3 I gave before debate.
Revision path: (1) Reframe the object. State consistently that the factor is the common component of Tealbook vintages, not the true gap or macroeconomic uncertainty. Discuss what persistent shared staff error does to the bands. (2) Test the measurement structure with objects the sampler already produces: posterior cross-horizon correlations of e for the same quarter, estimation on a backcast/nowcast-only panel, and horizon intercepts or HAC-robust bias tests in place of the informal 'could not reject unbiasedness'. Either model forecasts as conditional expectations whose errors cumulate future factor innovations, or restrict the interpretation of long-horizon 'measurement error'. (3) Recompute the Figure 3 shares and noise-signal ratios on an unconditional-variance basis (or report both bases). Reconcile the result with the revision-based 0.47 and with Edge & Rudd. (4) Validate the bands. Use posterior-predictive draws of the actual Table 1 revision, (lambda_h - 1)f + e_h - e_-12, for coverage tests including the 2009Q2 tail. Say clearly that adding e to the Tealbook path gives a band for lambda*f. (5) For Section 5, run the VAR draw-by-draw or report posterior intervals of the innovations. Use filtered or recursive innovations, and report lag length and stationarity treatment. Run truncated-sample and pre-2007 checks for the volatility shock. Recast the 'aggregate demand' and 'uncertainty shock' language as descriptive co-movement. (6) Replace the 'sensible IRF' criterion with an ex ante, matched-sample, matched-information comparison, or drop 'gravely mismeasured'. (7) Fix the reporting inconsistencies (N, thinning, parameter counts, 70% vs 90%, final vintage date). Add a panel-availability table. Add a test or a rewording for the turning-point claim and calibrate the abstract.

### Data_Scientist: OK

Verdict: RESUBMIT
The paper builds a useful data object, a stacked panel of Tealbook gap vintages by horizon, and produces new horizon-specific revision facts. It also offers a tractable latent-factor summary with time-varying noise. Debate sharpened several data and measurement concerns without showing the core to be unsalvageable. (a) Sample construction is inconsistent. The 127 nowcasts do not match the stated window or Table 1's N, and the final vintage is unclear. (b) Unbiasedness is asserted from Table 1 without a test. Naive t-ratios of about 2.4 and 1.6 at the backcast horizons are indicative only, since overlap is ignored, but the claim is untested. (c) The uncertainty summaries appear to use innovation variances of highly persistent processes. A rough calculation with the paper's own Table 3 medians (unconditional/innovation SD ratio of about 4.6 for the factor and about 2 for the errors) gives a gap of about 2.3, close to the unexplained 1 versus .47 mismatch. This is suggestive but not confirmed, because the figure notes do not state the basis. (d) The diagonal-Ω structure conflicts with the model's own interpretation of forecast vintages as forecasts of a persistent latent state. This is not merely an untested simplification, and the Tealbook-path bands relate to λ_h·f rather than f. (e) The VAR stage uses smoothed generated innovations, so timing is not predetermined and estimation uncertainty is unreported. The debate corrected my earlier level-band-versus-innovation comparison, so the claim is now an unquantified omission. (f) Table 4 mixes innovations with persistent levels, and one comparator is stitched together past 2008. (g) The Tealbook versus HP/Hamilton ranking is not like-for-like. These are correctable with the existing data and model, so the verdict is RESUBMIT rather than REJECT. The descriptive revision evidence and the factor extraction survive. The structural readings (aggregate demand shock, uncertainty shock, superiority of the Tealbook gap, 'very uncertain') need to be substantially narrowed or re-supported.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | Factor stochastic volatility (SV) machinery is standard and the paper cites it as such. The bounded new ingredient is treating the stacked set of vintage/horizon Tealbook estimates of one quarter's gap as noisy measurements of a single latent state. Each horizon gets its own random-walk SV measurement error, so horizon-specific, time-varying uncertainty comes out without declaring any vintage to be truth. The advance is limited because the independence structure, the unbiasedness restriction and the reading of the bands as forecast uncertainty are not stress-tested. Debate also showed that the bands relate to λ_h·f rather than to f. |
| empirical | MEDIUM | Fixed 12-quarter-window revision statistics for Tealbook backcasts, nowcasts and forecasts (-16 to +8) are new facts beyond the nowcast-only literature. They are benchmarked against real-time HP, Hamilton, Mueller-Watson and trend gaps. The weight of this evidence is reduced by unclear sample construction (N differs by horizon, nowcast N=71 against 127 nowcasts, window inconsistencies). The VAR/shock evidence is conditional on smoothed, generated innovations. |
| theoretical | NONE | There is no theoretical model or derivation. Interpretations such as hiring frictions, sticky prices and the Taylor-rule link are informal asides. |
| policy | LOW | Quantifying uncertainty around the staff gap path is policy-relevant (Orphanides 1998). But the bands are not validated against realized revisions, the real-time usefulness claim rests only on level correlations, and no policy-rule or communication exercise is carried out. |

Insight: MEDIUM — Reframing the question as 'how does the object implied by a set of forecasts link to other macro phenomena?' is useful. So are the horizon decomposition and the finding that loadings fall toward zero beyond about five quarters. The explanatory payoff is bounded. The criterion for a 'sensible' response is informal and partly mechanical, since the staff gap is built from the same data. Persistent factors, innovation variances and unconditional variances are conflated in the uncertainty summaries. What the volatility 'shock' means economically is thin.
Repair scope: 2 — Most repairs use the existing data and model family. They include documenting the vintage panel and sample alignment; testing unbiasedness with HAC-robust tests or an intercept-augmented specification; adding cross-vintage error correlation or a backcast/nowcast-only variant; recomputing Figure 3 on an unconditional basis; calibrating bands against realized revisions via posterior-predictive draws; and a draw-wise VAR with truncation robustness. This is substantial re-analysis, but it keeps the same paper, data and design. The measurement-equation re-specification sits at the upper edge of this scope.
Revision path: (1) Fully document the panel. State which Tealbook enters for each quarter and horizon, how the Orphanides/Edge-Rudd and Philadelphia Fed sources are spliced, the observation counts (127 versus 119 quarters versus N=71), the final vintage (October versus December 2013) and the appendix indexing. Provide a quarter-by-horizon availability table. (2) Test zero-mean measurement errors with autocorrelation-robust tests, or estimate horizon-specific intercepts relative to the anchor. (3) Relax or diagnose the diagonal-Ω assumption. Report posterior cross-horizon error correlations. Re-estimate on backcasts and nowcasts only, and with a correlated-error or second-factor specification. Discuss that forecast errors contain accumulated factor innovations. (4) Recompute the Figure 3 shares and noise-signal ratios on an unconditional-variance basis, or show both bases. Reconcile them with Table 1. (5) Validate the bands. Compare posterior-predictive revisions, (λ_h−1)f + e_h − e_−12, with realized 12-quarter revisions, including the 2009Q2 tail. Clarify that Tealbook-path bands are for λ_h·f plus noise, not for f. (6) For the VAR stage, use draw-wise estimation or report posterior intervals for the innovations. Report lag length and stationarity treatment. Use filtered innovations. Truncate the sample before 2010 and before 2007 for the volatility shock. Report subsample stability of loadings and volatility before 1996. (7) Rebuild Table 4 with comparators that are all innovations over a common sample, with multiple-testing caution. (8) Make the Tealbook versus HP/Hamilton comparison like-for-like in sample and information. Fix an ex ante criterion, or soften 'gravely mismeasured', 'aggregate demand shock' and 'very uncertain'. (9) Fix reporting inconsistencies (thinning, parameter counts, 70% versus 90% intervals) and run prior sensitivity.

### Historian: OK

Verdict: RESUBMIT
The multi-horizon revision evidence and the vintage-panel FSV framework are a credible, bounded contribution, and the repairs stay within the same paper. My own concerns are about location in the scholarly record. The paper claims prior work had to treat an estimate as 'true', yet it cites latent-truth and multi-horizon uncertainty work without saying what it adds. Its language drifts from the Tealbook common component to the true gap and to macroeconomic uncertainty. It promotes an informal 'sensible response' test into a ranking of gap measures that is not like-for-like. Its 'very uncertain' headline sits uneasily beside revision results that resemble the Edge & Rudd stability finding. The debate added substantive support that the Figure 3 summaries use innovation variances, which could explain the nowcast noise-signal gap (about 1 versus .47). It also showed that the cross-vintage error independence is implausible given the factor's own persistence. One point was weakened in debate: the comparison between level bands and innovation uncertainty was conceded. Together these points call for narrower claims and additional analysis, not rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The factor stochastic-volatility machinery is standard, and the paper cites its sources (Pitt & Shephard, Chib et al., Kim–Shephard–Chib, Carter–Kohn, Jacobs & van Norden). The bounded new ingredient is applying it to a stacked panel of backcast, nowcast and forecast vintages of one quarter's staff gap. Each vintage gets its own stochastic-volatility measurement error, which yields horizon- and time-specific uncertainty. The paper never says what this adds over the latent-truth revision models and multi-horizon time-varying forecast-error models it cites, so the advance is real but narrower than the contribution paragraph implies. |
| empirical | MEDIUM | Horizon-specific revision statistics for Tealbook backcasts, nowcasts and forecasts, using a fixed 12-quarter window and updated through the Great Recession, are new facts. The paper itself says only the nowcast horizon updates Edge & Rudd. The benchmarking against HP, Hamilton and Mueller–Watson real-time filters adds to this. The VAR evidence rests on generated, smoothed innovations and is more fragile, and the sample-construction documentation is thin. |
| theoretical | NONE | The paper contains no theoretical model or derivation. The interpretive links (hiring frictions, sticky prices, Taylor-rule behaviour) are informal asides. |
| policy | LOW | Quantifying uncertainty around the staff gap path matters for policy, and the paper cites Orphanides (1998) on responding less to noisy gaps. But the bands are not validated against realized revisions, and no policy-rule, communication or welfare exercise follows. The policy content is motivational. |

Insight: MEDIUM — Treating a judgmental forecast path as noisy measurements of a latent object, decomposing revision variance by horizon, and noting that loadings fall to zero beyond about five quarters are all illuminating. Judging a gap by the coherence of its innovations is an interesting reframing. The explanation is thinner where the paper moves from the factor to 'the output gap', to 'aggregate demand' and to 'macroeconomic uncertainty'. Those moves rest on an informal 'sensible response' standard. The paper also does not reconcile its 'very uncertain' headline with its own revision results, which are close to the Edge & Rudd stability finding.
Repair scope: 2 — Most repairs use the existing data and model. These are: precise literature positioning and a consistent description of what the factor measures; a pre-specified, like-for-like comparison of Tealbook, HP and Hamilton gaps; handling of the generated and smoothed innovations in the VAR stage; and recomputation of the Figure 3 summaries on an unconditional basis. Validating the bands against realized revisions and documenting the sample construction are also needed. This is substantial re-analysis and reframing of the same paper, not a new design.
Revision path: (1) Rewrite the contribution paragraph. Drop 'had to assume a particular estimate is true' and state what the multi-horizon vintage FSV adds relative to Jacobs & van Norden (2011), Garratt et al. (2014), Aastveit & Trovik (2014) and Clark–McCracken–Mertens/Knüppel. (2) Say consistently, in the abstract and conclusion, that the factor is the common component of Tealbook vintages. Discuss how a shared, persistent staff error would be absorbed into f, and replace 'true latent output gap' language. (3) Reconcile the 'very uncertain, even well after the fact' headline with Table 1 and Table 2, which are close to Edge & Rudd's stability finding, and tie the claim to horizons and sample regions. Recompute Figure 3 on an unconditional-variance basis, or report both bases, so the model-based and revision-based noise-signal ratios are comparable. (4) Define ex ante what makes an impulse response 'sensible'. Compare Tealbook, HP and Hamilton on matched samples and information sets, and soften 'gravely mismeasured' unless the comparison survives. (5) Use filtered innovations or propagate posterior draws into the VAR. Report posterior uncertainty for the innovations themselves. (6) Distinguish the volatility of the Tealbook-implied factor from forecast-based uncertainty measures before comparing magnitudes with Bloom (2009) and Jurado et al. (2015). (7) Correct the introduction's description of the HP and Hamilton responses. Either run a formal unbiasedness test or soften the unbiasedness sentence. Align the intro's Great Moderation motivation with the modest volatility decline actually reported.

## Current issue record

### I000001 / version 1

Originator: Econometrician; stance: MAINTAIN
The factor is identified only as the common component of Tealbook vintages, with idiosyncratic errors assumed conditionally independent across vintages (diagonal Omega_t) and independent of factor innovations. Judgmental staff estimates plausibly share errors across vintages, for example persistent mistakes about potential output or trend productivity. Such shared errors load on the factor rather than on e. The reported 'uncertainty about the output gap', including the claim that the estimates are very uncertain even after the fact, is therefore only uncertainty about the Tealbook's common component. Persistent common staff error is excluded by construction. The paper concedes the factor is not a 'true' gap but then interprets it as 'the output gap', the 'volatility of the business cycle' and 'macroeconomic uncertainty', and uses it to benchmark other gap measures.
The model cannot separate the staff's repeated mistakes from the true gap, so its uncertainty bands describe the Fed's own view, not the real gap.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000002 / version 2

Originator: Econometrician; stance: MAINTAIN
Forecasts of the gap at t made h quarters earlier are modelled as lambda_h*f_t + e_h,t with e independent of the factor innovations and, via diagonal Omega, of each other. If these paths are forecasts of f_t, their errors relative to f_t contain (1-lambda_h)f_t and the accumulated future factor innovations sum_{j<h} psi_j u_{t-j}. These terms are correlated with f, with u_f, and across horizons, and their variance should scale with the factor's volatility. The estimated loadings fall to about 0.6 at two quarters and have 90% intervals including zero beyond five quarters. So long-horizon forecasts carry almost no information about f_t, yet horizon-specific 'measurement error' variances, noise-signal ratios and bands are reported for them as if they were independent noise. Because the Tealbook path equals lambda_h*f + e, adding simulated e to it (Figure 5, footnote 11) yields a band for lambda_h*f. It is not a band for f or for the realized gap. A band for f would be (path - e)/lambda_h, which is uninformative as lambda_h approaches 0. The news-versus-noise nature of the forecast errors is not tested, for example by checking whether revisions are correlated with the forecast itself.
A forecast is not just a noisy reading of today's gap; its errors include shocks that happen later, and neighbouring forecasts share them. Treating them as independent noise, and building bands around a scaled version of the gap, makes the forecast-uncertainty results unreliable.
Severity: 6.5; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
Figure 3 plots exp(h_it/2) as the 'standard deviation of the measurement error' and forms variance shares and noise-signal ratios from exp(h_ft) and exp(h_it). These are innovation variances of persistent processes: rho around 0.87-0.91 for h=0..8, and an AR(2) factor with phi1+phi2 around 0.95. The unconditional standard deviations of e and f are several times larger, by factors that differ across processes. The 'share of forecast uncertainty from macro uncertainty', the noise-signal ratios (said to be analogous to Table 1) and the statements about backcasts being '75 percent irreducible' mix quantities on non-comparable scales. They are not comparable to the revision-based ratios in Tables 1-2.
The uncertainty shares and noise-to-signal ratios appear to be computed from one-quarter shock variances rather than the full variance of the series, so they do not mean what the text says.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
Section 5 interprets recursive-VAR responses to the factor 'innovation' as an aggregate demand shock and to the volatility 'innovation' as a macroeconomic uncertainty shock. The innovations are posterior-median smoothed state errors from a model that uses later Tealbook vintages, so they embed ex-post information about GDP, employment and other VAR variables. They are not shocks in the VAR's information set, and the contemporaneous exogeneity of the gap innovation with respect to real variables is not credible. The paper's own Table 4 shows the innovation is correlated with TFP (.48), financial and policy uncertainty measures and Romer-Romer shocks, and it calls the gap 'a blend of macroeconomic shocks'. The VAR's recursive ordering does not resolve this. There is no generated-regressor correction, so the 90% bootstrap bands ignore posterior uncertainty in the innovations. The lag length is not reported and 8 variables are estimated on about 120 quarters. The 'one-to-one' contemporaneous GDP response and the Taylor-rule claim may be partly mechanical, since the Tealbook gap is a function of the data.
The 'shock' is built using information from after the fact and is a mix of other shocks, so what happens after it cannot be read as the effect of a demand shock.
Severity: 7.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The 'macroeconomic uncertainty shock' is the innovation to the factor's log-volatility from a Gaussian random-walk SV. The estimated volatility rises when large realized innovations occur, notably in 2008-09, so the volatility innovation is confounded with first-moment outcomes in an episode that is a few observations. The pre-2006 robustness check (Fig. A3) is run only for the gap-level shock, not for the volatility shock. The volatility 'shock' is a random-walk increment, yet Figure 9 describes it as dying out within a year, which is an artifact of the VAR treating the series as stationary. In 1984-1996 each quarter has few vintage observations, so factor and noise (and their volatilities) are weakly separated. The volatility slopes (decline then stable) may reflect data availability. The IG(1/2,1/2) prior on the volatility-of-volatility is very diffuse with no sensitivity analysis. Orthogonality to level shocks holds only in the model's population, not for the posterior-median series.
The uncertainty shock may mostly pick up the Great Recession and data gaps rather than a separate rise in uncertainty, and its robustness was not checked.
Severity: 6.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The conclusion that the Tealbook gap is 'more desirable as a measure of aggregate demand' and that HP and Hamilton gaps are 'gravely mismeasured' rests on whether the VAR impulse responses look 'comprehensible' or 'puzzling'. This criterion is informal and unvalidated. The Tealbook gap embeds staff knowledge of contemporaneous and later data and policy, so sensible co-movement with output, employment and the policy rate is partly built in. The HP and Hamilton FSV models use nowcast and backcast filter vintages only (no forecast vintages), so the information sets, noise structures and factor identification differ from the Tealbook model. Samples differ: the baseline Tealbook is 1984-2013 and the HP/Hamilton comparisons are 1962-. The paper itself shows (Fig. 11) that Tealbook responses change markedly over the longer sample, including a strong core inflation response and overshooting, which weakens the claim that 'sensible' responses are a stable property of the Tealbook gap. HP/Hamilton gaps are not designed as demand shocks.
Deciding that one gap measure is better because its aftermath 'looks sensible' is subjective and unfair, since the Fed's gap already reflects data and policy that the simple filters never saw.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
The model's uncertainty bands are never checked against the data available to do so. The 12-quarter-later revisions (Table 1) are an observable object for coverage tests and for checking tail events such as the -8.4 pp 2009Q2 forecast revision under Gaussian random-walk SV. There is no coverage or calibration check, no prior-sensitivity analysis, and no evaluation of whether the recursive real-time factor improves on the Tealbook nowcast. The reported claim that real-time nowcasts 'may be helpful' rests on correlation exceeding 0.9 with full-sample series. Reporting is also inconsistent. The text says 2,000 draws with thinning factor 10 whereas Appendix A2 says thinning factor 1. The parameter counts in A3 (12 rho elements, 23 sigma elements) do not match a model with about 21 measurement-error AR coefficients. The loading step is absent from the main-text sampler list. Section 6 reports a '70 percent' nowcast interval of 1.5 pp, while Section 4.1 gives 1.5 pp for the 90% interval.
The paper never tests whether its uncertainty bands match how wrong the Fed's estimates actually turned out to be, and some reported details are inconsistent.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
Several summary statements go beyond the evidence. (i) The abstract says the factor estimate is 'very uncertain, even well after the fact', but Section 4.1 attributes wide intervals to data paucity at sample ends, backcast uncertainty is small (about .3 pp), and interior intervals are narrow. (ii) Table 4 is summarized as 'considerable correlation' with many shocks despite several insignificant entries (p up to .23 for uncertainty innovations) and multiple testing. (iii) The VAR 'robustness' to other shocks is asserted from figures with overlapping bands, without quantification. (iv) The Taylor-rule 'one-to-one' response is asserted without showing the estimated cumulated response.
Some headline statements in the abstract and text are stronger than the tables and figures support.
Severity: 3.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The headline horizon-specific uncertainty measures and the factor itself are conditional on a measurement structure that is not tested. Eq. (4) makes the idiosyncratic errors of different vintages conditionally independent (diagonal Ω_t) with only own-lag AR(1) persistence. Yet the vintage estimates are successive judgmental forecasts produced by one staff process. They share information, are anchored on prior projections, and revise jointly across neighbouring quarters and horizons. Cross-vintage correlation of errors would be expected. If it exists, the factor is pulled toward the common error, the idiosyncratic variances are mis-allocated, and the credible intervals are mis-sized. Further, Figure 4 shows loadings on forecasts beyond about 5 quarters are indistinguishable from zero. The factor is therefore effectively determined by backcasts and nowcasts, and the reported "forecast uncertainty" for long horizons is largely the dispersion of the forecast series. No sensitivity of the results to relaxing independence is shown.
The model treats each Tealbook forecast of the same quarter as an independent noisy reading of the truth. But they come from the same staff and build on one another. If their errors are linked, the uncertainty bands could be wrong.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The model imposes zero-mean measurement errors with no intercept in eq. (1). The author justifies this by citing evidence on other Tealbook variables and by saying "Table 1 also indicates that one could not reject a null hypothesis of unbiasedness." No test is reported, and the revisions overlap and are serially correlated. The unadjusted means for backcast revisions are not obviously zero relative to their dispersion (e.g., h=−8: mean .21, SD .67, N=59). The forecast means (h=8: −.51 with SD 2.39) are called not meaningful only because the dispersion is large. Since the unbiasedness assumption pins the level of the factor and the sign of any bias, the claim needs a formal, autocorrelation-robust check or an intercept-augmented specification.
The model assumes the Tealbook gaps are right on average. The paper says the data cannot reject this, but it reports no test, and some backcast revisions look non-zero.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The panel is highly unbalanced, and the identification of volatility pre-1996 is doubtful. Backcasts exist only from about 1993 and complete paths from May 1996. Before that, each quarter has essentially one nowcast (and a short near-term path from 1987), so factor-innovation volatility and nowcast-error volatility are not separately identified beyond what the AR structure and priors imply. The paper acknowledges the point in Section 5.4 ("only one measurement for each quarter"). Yet it reads a "decline in output gap volatility from 1984 through the early 1990s" and a Great-Moderation-related result off the volatility path. It also feeds factor and volatility innovations from 1984 onward into the VARs. The credible-interval widening at sample ends is discussed, but the wider implication for innovation series used in the VAR is not.
For the first dozen years there is only one Tealbook reading per quarter, so the model cannot tell real changes in the gap from forecast noise. Results that use those years may reflect assumptions more than data.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000012 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The VAR stage treats FSV innovations as observed data, but they are generated, smoothed, full-sample objects. (a) The innovations to f_t and to log-volatility are posterior-median point estimates from a smoother. They use information after t, because later vintages' backcasts reflect subsequently observed GDP and employment. Their timing relative to the VAR variables is therefore not predetermined, which is a look-ahead problem for a recursive ordering. (b) The Kilian (1998) bootstrap bands treat the innovations as known and do not propagate posterior uncertainty. The size of that uncertainty is not reported. The paper gives credible bands only for the level f_t, not for its one-step innovation, and these are different objects, so the magnitude of the omission is unknown. The volatility innovation η_ft is a random-walk increment that may be noisily identified. (c) Lag length and treatment of non-stationary log levels are not reported. (d) The uncertainty-shock responses plausibly depend heavily on the Great Recession episode, and a pre-2007 robustness check is shown only for the output-gap shock. The needed fix is a draw-wise VAR or reported posterior intervals for the innovations. Until then the stated precision of the impulse responses is not established.
The 'shocks' fed into the VAR are model estimates built with later information and treated as exactly known. The paper does not show how much error this adds, so the stated precision of the responses may be too optimistic.
Severity: 5.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000013 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The paper uses the "sensibleness" of VAR responses to a gap innovation as evidence that the Tealbook gap "measures a real macroeconomic phenomenon" and is a better measure than HP/Hamilton gaps. However, the Tealbook gap is judgmental and is constructed from contemporaneous GDP, employment, unemployment and wage information. So correlations with employment, hours, wages and output (e.g., the roughly one-to-one contemporaneous GDP response, with the gap ordered before GDP) can arise mechanically rather than through any structural channel. Table 4 itself shows the innovation is a blend (TFP .48, excess bond premium −.53, Romer-Romer .25), so it is not an identified aggregate-demand shock. Calling it "consistent with ... an aggregate demand shock" and reading the policy-rate response as a Taylor-rule coefficient is not supported without identification. Univariate-filter gaps are by construction functions of GDP only, so they cannot be expected to produce the same responses.
Because the staff's output gap is built from employment, GDP and wage data, its links to those variables may be built in rather than a sign that it captures something real. Calling the innovation a demand shock goes beyond what the evidence shows.
Severity: 6.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The Tealbook-versus-HP/Hamilton comparison in Section 5.4 and the conclusion that those filters are "gravely mismeasured" are not like-for-like. The Tealbook panel has backcasts, nowcasts and 8-quarter forecasts, with judgment drawing on many variables. The statistical filters are non-dynamic: they supply only backcasts and the nowcast from GDP alone. Pre-1996 the Tealbook FSV rests on a single measurement per quarter, while the filter FSVs use 12 backcasts per quarter from 1962. The Tealbook(1964−) baseline differs in sample from the 1984− baseline, and the resulting IRFs differ materially (e.g., core inflation). The IRF comparison is not normalised across shocks with different volatilities. Credible-interval width differs strongly ("quite narrow" for HP/Hamilton) because the inputs are near-deterministic revisions of GDP, not because the gaps are more precisely measured. The judgement that some responses are "puzzling" is also subjective.
The staff gap and the HP/Hamilton gaps are fed into the model with different information, samples and numbers of readings, so differences in the outcome may come from the setup rather than the gap measure. Saying the filters are "gravely mismeasured" is too strong.
Severity: 6.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The revision tables (Tables 1–2) have unclear and inconsistent sample construction. Observation counts differ by horizon (N=57 to 71), so cross-horizon comparisons mix different subsamples. The nowcast N=71 conflicts with the roughly 100+ quarters available for 1983Q4–2010Q3 with a 12-quarter lag, and Table 1's notes cite "missing estimates as described in text", which the text does not describe. Figure 1 is captioned 1983Q4–2013Q3 though 12-quarter-later estimates cannot exist for the last 12 quarters. The text uses both 1983Q4 and 1984Q1 as the start. Tealbook backcasts start in 1993, while the statistical-filter columns in Table 2 are for 1984–2013, so the "Memo: Tealbook" row at long backcast horizons is compared over a different (more stable) period. It is not stated which of the two same-quarter Tealbooks and which GDP vintage month are matched (statistical vintages are those of the middle month of the quarter). The use of two spliced sources (Orphanides 1998 / Edge-Rudd and the Philadelphia Fed files) is not checked for definitional breaks.
The tables that compare Tealbook reliability with other methods may not cover the same quarters, and the paper does not clearly explain which observations were dropped or how vintages were lined up.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The variance-share and noise-signal summaries in Figure 3 are computed from innovation variances (the e^{h} terms): λ²e^{hf}/(λ²e^{hf}+e^{hi}), and the ratio of the measurement-error SD to the FSV gap SD. The latent gap follows a highly persistent AR(2) (φ1+φ2 ≈ .95) and the errors an AR(1) with ρ up to about .9. The relative unconditional variances can differ greatly from the innovation-variance ratios. The "share of uncertainty from macro uncertainty" and the "irreducible" interpretation, and the claim that the noise-signal message "is the same" as the nonparametric Table 1 ratios, therefore compare mismatched objects. The stated uncertainty bands for the Tealbook path are formed by adding simulated measurement errors to the Tealbook value, which treats the staff estimate as centred on the factor and ignores λ<1 and factor uncertainty. Their interpretation as forecast error bands is not established.
Some of the headline uncertainty ratios compare the size of shocks, not the size of the actual errors and gap levels. Because the series are persistent, this can distort the comparison with the earlier revision statistics.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000017 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The claim that the recursively estimated FSV nowcasts "may be helpful in real time" rests only on correlations above .9 among three persistent level series (baseline, forward-looking, recursive). No metric shows that the FSV nowcast is closer to later vintages, or less revised, than the raw Tealbook nowcast. The "real-time" label also needs care: the recursion starts with only seven Tealbooks of backcasts and nowcasts. The framing that the paper provides a usable real-time uncertainty measure should be narrowed to a descriptive in-sample characterisation unless a real-time accuracy comparison is added. Related abstract wording ("very uncertain, even well after the fact") is not clearly tied to a result, since the figures show credible bands that narrow mid-sample and the HP/Hamilton intervals are narrow.
The paper does not show that its model-based estimate would have been a better real-time guide than the staff's own number, so the usefulness claim should be softened.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000018 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The estimation description and diagnostics are internally inconsistent. The text says 2,000 draws were collected with a thinning factor of 10, while Appendix A2 says a thinning factor of 1. Diagnostics list 12 ρ elements and 23 σ elements, whereas the model with N=21 AR(1) errors would imply 21 ρ and 22 σ. Convergence is judged from one chain's autocorrelations and inefficiency factors, with no multiple-chain or R-hat check. Several formulas are loosely written (the λ conditional variance uses f_t/h_it rather than squared and scaled terms). The prior sensitivity of σ and loadings with very diffuse priors, such as IG(1/2,1/2) on σ² with roughly 120 observations, is not examined. Table A4 contains typographical errors. Discussion wording gives a "70 percent" 1.5 pp interval while Section 4.1 describes a 90 percent interval of about that width.
Several details of the estimation do not match each other between the text and appendix, which makes it hard to be sure the reported diagnostics refer to the model that was actually estimated.
Severity: 3.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: Historian; stance: MAINTAIN
The introduction claims that 'the previous literature had to assume a particular estimate of the output gap is true' and that the bulk of the literature addresses only nowcast uncertainty. Yet the paper itself cites work that relaxes both features. Jacobs & van Norden (2011) model revisions as measurement error around latent 'true' values with spillovers. Garratt, Mitchell & Vahey (2014) study output gap nowcast uncertainty. Aastveit & Trovik (2014) use a factor model for real-time gaps. Clark, McCracken & Mertens (2018) and Knüppel (2014, 2018) model multi-horizon forecast-error uncertainty. The paper does not state what the proposed model does that these do not, so the novelty claim is stated more broadly than the cited record supports. The only clear boundary is the application to a stacked set of vintage/horizon estimates of a judgmental gap.
The paper says earlier work always treated some gap estimate as the truth, but several papers it cites already treat the truth as hidden or study uncertainty across horizons. The real novelty is narrower than claimed.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000020 / version 1

Originator: Historian; stance: MAINTAIN
The abstract, introduction ('the approach here explicitly recognizes that the output gap is never observed'), and discussion ('true but latent output gap'; 'shocks to the variance of the true latent output gap') present the factor as uncertainty about the true gap. Section 3 says correctly that the factor 'is not a true output gap' but the output gap implied by the vintage estimates. Because the model identifies f only through the common component of staff estimates, with zero-mean measurement errors assumed to deliver unbiasedness, errors that are common and persistent across vintages are not identified and are absorbed into f. The reported bands therefore bound revision/dispersion uncertainty, not total uncertainty about the gap. Loadings with 90% intervals including zero beyond five quarters show that long-horizon forecasts carry little information about f. The headline ('when do we know it?') is thus narrower than stated.
The model measures how much the staff's own successive estimates disagree and revise, not how far all of them might be from the real gap. Persistent shared mistakes would not show up.
Severity: 6.0; confidence: 6.8
Late: False; later valid response opportunities: 4

### I000021 / version 1

Originator: Historian; stance: MAINTAIN
The proposed 'new framework to discriminate between output gap estimates' (Sections 5.2–5.4, and the conclusion that HP and Hamilton gaps are 'gravely mismeasured') rests on whether VAR responses to FSV innovations are 'sensible' or 'puzzling', with no ex ante criterion. Several features undercut the comparison. (i) The benchmark Tealbook gap innovation correlates 0.48 with TFP shocks and raises output permanently, so it is not a pure transitory demand concept, yet that is read as a virtue while HP and Hamilton counterparts are faulted. (ii) Tealbook staff build the gap with employment, wages and inflation information, so co-movement with those series is partly by construction; the filters use only GDP. (iii) The statistical filters give only backcast/nowcast estimates (H = 0) while the Tealbook model uses forecasts, so the FSV objects are not like-for-like. (iv) Hamilton's regression residual was not designed as an aggregate-demand shock. (v) The 'sensible' response set mixes samples (1984 versus 1962 Tealbook-FSV, which itself changes inflation responses). The paper's own Table 2 shows Hamilton revision noise among the lowest, an unreconciled tension with 'gravely mismeasured'.
The paper judges which gap measure is better by whether the resulting impulse responses look reasonable, but this test is subjective, not set in advance, and not applied to comparable inputs. It also treats the Tealbook's mix of supply and demand movements as acceptable but penalises the other filters.
Severity: 7.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: Historian; stance: MAINTAIN
The VAR exercises use FSV innovations, from a full-sample two-sided smoothed state and from stochastic-volatility innovations, as observed regressors. Smoothed innovations at t embed later Tealbook backcasts, so they are not shocks known at t. The paper checks real-time robustness only via correlations (>0.9) between the levels of the baseline and recursive gap series, not between their innovations. The confidence bands (Kilian bootstrap) treat the innovations as data and ignore posterior uncertainty and the gap between the model's measurement and the true shock, so the credible-set information in Figs. 2 and 5 is discarded. This matters for the 'persistent response' claims, the variance decompositions in Table 5, and the interpretation of Figure 9 as an uncertainty shock.
The 'shocks' fed into the VAR are estimated after the fact using later data, and their own estimation error is not carried through, so the stated precision of the impulse responses is probably overstated.
Severity: 5.5; confidence: 5.7
Late: False; later valid response opportunities: 4

### I000023 / version 1

Originator: Historian; stance: MAINTAIN
The 'macroeconomic uncertainty' shock is defined as the innovation to the random-walk log-volatility of the Tealbook-implied output gap factor. The paper then reads its VAR responses as 'consistent with' and 'somewhat larger than' those in Bloom (2009), Jurado et al. (2015) and Jo & Sekkel (2019). Those papers measure uncertainty as the volatility of the unforecastable component or via implied volatilities, and their shocks are defined differently. A volatility innovation in a smoothed factor can reflect changes in the dispersion of the staff's gap path, in the model's own treatment of vintages, or in cycle amplitude, not uncertainty in the forecasting sense. Table 4 shows it is only weakly correlated with the proxies (mostly insignificant), yet the VAR labels it uncertainty with the strong claim of orthogonality to level shocks. The quantitative comparison with the literature is not supported by the evidence shown.
What the paper calls an 'uncertainty shock' is a change in how volatile its estimated gap is. That is a different thing from the uncertainty measures in the cited studies, so comparing the size of effects is not like for like.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000024 / version 2

Originator: Historian; stance: NARROW
Several descriptions of the paper's own results are looser than the body supports. (a) The introduction says that after a positive HP-filter innovation 'equity prices, wages, employment, and output all decline'. Section 5.4 reports that for HP, hours, employment and output rise on impact before turning negative, and that the S&P 500 decline is the Hamilton-filter result. The HP wage decline is the only part clearly matched. (b) The sentence that Table 1 means 'one could not reject a null hypothesis of unbiasedness' has no reported test, although the data are overlapping and serially correlated. (c) 'Signal-noise' and 'noise-signal' are used interchangeably, which makes the horizon at which the ratio crosses one hard to follow.
A few sentences describe the paper's own results more sharply than the evidence in the body allows. They should be corrected.
Severity: 2.5; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000025 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Table 4 and the 'blend of macroeconomic shocks' conclusion mix objects of different types without saying so. The FSV 'innovation' is a one-step state error. The comparators are described as 'shocks' but include persistent levels: BBD policy uncertainty (monthly values summed to quarters), quarterly realized S&P volatility, and the level of the excess bond premium. Only the VXO is explicitly an AR(2) innovation. The Fernald series, the Hamilton net oil increase (a censored, peak-exceedance level variable) and the extended Romer-Romer series are not stated to be innovations or differenced. The Romer-Romer series is also extended past 2008 by substituting changes in the Wu-Xia shadow rate for the intended funds rate, which is not the same object as the original measure. Correlating a white-noise-like innovation with persistent levels, using different sample lengths (VXO starts 1986Q3), gives correlations whose interpretation as 'shock overlap' is unclear. The p-values come from univariate HAC regressions of the innovation on each series, and no multiple-testing adjustment is applied. The Table 4 notes also say the correlation is between 'innovation to FSV innovation' and each shock, a garbled description. The inference that the staff gap 'is an amalgamation of many different macroeconomic shocks' depends on these constructions.
The paper compares its estimated gap 'surprises' with other series, but several of those series are ongoing levels of uncertainty, not surprises, and one is stitched together past 2008 with a substitute. The claim that the staff gap is a mix of other shocks is therefore shakier than it looks.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000026 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The factor is estimated with time-invariant loadings λ over 1984–2013. Its scale is anchored by setting the h=-12 loading to one. Backcasts, and so that h=-12 series, exist only from 1993Q1, and complete paths only from May 1996. Before 1996 the factor is therefore measured almost entirely through the nowcast (plus a short near-term path from 1987). Its scale in that period relies on loadings learned from the post-1996 sample, and the loadings are assumed constant over decades in which staff methods and the forecast process changed. The paper reports no test or subsample estimate of loading stability. Loadings on forecasts beyond five quarters are already indistinguishable from zero in the pooled estimates, so any drift in how the staff mapped judgment into gap forecasts would be absorbed into the factor volatility and the measurement-error volatilities. This matters most for the claimed volatility decline from 1984 through the early 1990s and for the early-sample innovations that enter the VARs. The rest of the paper treats the h=-12 normalization as innocuous.
The model assumes the same relationship between each forecast and the underlying gap for thirty years, even though the early years have only one reading per quarter. Changes in how the staff worked could then show up as false changes in volatility.
Severity: 4.5; confidence: 4.5
Late: False; later valid response opportunities: 2

### I000027 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The end of the sample is weakly informed by data, but the analysis uses it at full weight. No backcasts exist for quarters after about 2010Q3. The latest vintage gives a nowcast and forecasts for 2013Q4 onward, and loadings on forecasts beyond five quarters include zero. So factor values and innovations after roughly 2010–2013 are driven mostly by nowcasts and the AR(2) dynamics. They are not driven by multiple vintages of backcasts, which carry the most weight. Yet the VARs and Table 4 run through 2013Q4. Figures 2 and 10 plot the factor out to 2015Q3 and 2018Q4, and the reported 'Great Recession aftermath' and the slow post-2008 recovery rely on these quarters. The paper acknowledges that credible intervals widen at the ends of the sample but does not examine what this means for the innovation series used downstream. It also does not check whether results survive truncating the sample at, say, 2010. Because the Great Recession and its recovery supply most of the variance in the uncertainty-shock analysis, the thin end-of-sample data may be consequential.
The last few years of the sample have only the staff's current-quarter guess and forecasts, with no later revisions. The model's estimate of the gap and the shocks in those years rests mostly on its own assumptions, yet those years feed into the main results.
Severity: 4.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000028 / version 1

Originator: Historian; stance: MAINTAIN
The paper positions itself against Orphanides & van Norden (2002), whose pessimism about real-time gaps it contrasts with Edge & Rudd (2016), who find the Board staff gap 'much more stable'. It then concludes that the estimates are 'very uncertain, even well after the fact'. It does not reconcile this conclusion with its own descriptive results. Table 1 gives 3-year revision noise-signal ratios of .22–.33 for backcasts and .47 for the nowcast, close to Edge & Rudd. Table 2 shows the Tealbook revisions are smaller than those of most univariate filters at the same horizons. Section 4.1 puts the 8-quarter backcast error SD at about .3 pp. The 'very uncertain' headline is driven mainly by forecast horizons, nowcast bands, and sample ends where data are sparse. The manuscript never states how its model-based nowcast noise-signal ratio (about one) squares with the .47 revision-based figure it calls analogous. A reader cannot tell whether the paper confirms, extends or contradicts the Edge & Rudd stability finding. The scholarly positioning of the main result is therefore ambiguous. The abstract should be tied to horizon and sample region, and the paper should say how its findings stand relative to Edge & Rudd.
The paper builds on research finding the Fed's gap is fairly stable, then says it is 'very uncertain'. It never explains how those fit together, so readers cannot tell whether it confirms or contradicts the earlier work.
Severity: 3.5; confidence: 6.2
Late: False; later valid response opportunities: 2

### I000029 / version 1

Originator: Econometrician; stance: MAINTAIN
The abstract states that 'output gap uncertainty increases at business cycle turning points'. The material in the record contains no formal test of this association, such as a regression of estimated band width on turning-point indicators with HAC inference. A 1984–2013 sample contains only a few turning-point episodes. In a Gaussian random-walk SV model the estimated log-volatilities rise mechanically when large residuals occur, and forecast and backcast disagreement is largest when forecasts miss turning points. The finding is therefore partly a restatement that staff forecasts fail at turning points. It does not show that gap uncertainty was higher ex ante. The volatilities are also smoothed with later vintages, so the band widening at turning points is not information available in real time. The claim should be tied to specific episodes and ex post estimates, or supported with a test and a real-time (filtered) comparison.
The paper says gap uncertainty rises at turning points, but it shows no test. The result may simply reflect that forecasts miss turning points, and it is estimated with hindsight.
Severity: 3.5; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000030 / version 1

Originator: Data_Scientist; stance: not yet stated
Table 1 revisions and the measurement errors e are interpreted as staff estimation error or noise. But a vintage v+12 quarters later differs from vintage v for several reasons. These include comprehensive NIPA/benchmark revisions to GDP levels and definitions, revisions to potential output methodology, and genuine news. The paper's introduction itself stresses GDP revisions lasting many years. The model attributes the whole difference to idiosyncratic measurement error around a common factor. No decomposition separates data-revision components from judgment revisions, for example by comparing gap revisions with revisions to GDP growth or by using fixed-definition GDP. The 'irreducible uncertainty' and 'noise-signal' interpretations, and the claim that the factor captures 'the output gap implied by the estimates', therefore blend data-definition changes with staff error. This affects what the horizon-specific bands represent, and it matters for comparison with HP/Hamilton filters, whose revisions are purely GDP-data revisions.
Part of what the paper calls staff 'noise' may simply be GDP data being redefined or revised later, which is not a staff mistake. The paper does not separate the two.
Severity: 3.5; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000031 / version 1

Originator: Historian; stance: not yet stated
The introduction motivates time-varying uncertainty by saying it 'plays a central role in understanding two key macroeconomic events of the past several decades: the Great Moderation and the Great Recession'. It cites Edge & Rudd's finding that revision volatility in 1994Q1–2006Q4 is less than half that in 1980Q1–1992Q4. The paper's own sample starts in 1984, so the 1980–1992 comparison period is mostly outside it. Section 4.1 says the model 'hints at a decline in output gap volatility from 1984 through the early 1990s' and calls the decline 'modest'. The paper reports no estimate that reproduces or tests the Great Moderation contrast it uses as motivation. Only the Great Recession increase in volatility is clearly shown. The positioning of the results against the Great Moderation literature should be limited to what the 1984+ sample can support.
The introduction uses the Great Moderation as a motivation, but the sample begins after most of the period it points to, and the paper's own volatility estimates show only a modest decline.
Severity: 2.5; confidence: 5.0
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 15

Total tokens: 1599655

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
