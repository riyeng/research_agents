# Referee Report

**Manuscript:** "Stress Testing Household Debt" (FEDS 2019-008)
**Authors:** Bhutta, Bricker, Dettling, Kelliher, and Laufer

---

## 1. Summary of the Paper

The paper asks whether the outstanding stock of U.S. household debt as of 2017Q4 is more or less vulnerable to macroeconomic shocks than the stock of debt that existed before the 2007–09 financial crisis. The authors propose a "household stress test" analogous to bank stress testing: they estimate a reduced-form, county-level regression of the eight-quarter-ahead share of debt balances 60+ days past due on (i) the current delinquency rate, (ii) the eight-quarter change in the county unemployment rate, (iii) the eight-quarter change in log county house prices, (iv) the interaction of the two shocks, and (v) full interactions of these terms with dummies for the quartile of the county's prime, near-prime, and subprime debt-to-wage-income (DTI) ratios (equation on p. 14). The data are a county-quarter panel for 1999–2017 built from the FRBNY/Equifax Consumer Credit Panel, QCEW wages, BLS LAU unemployment, and Zillow county home values (~1,500 counties, ~101,000 observations).

The estimated model is then used to generate out-of-sample forecasts under: (a) the Federal Reserve's 2018 CCAR baseline/adverse/severely adverse scenarios, disaggregated to counties via county-specific "beta" regressions on national changes (eq. 1, p. 19); (b) a "housing correction" scenario in which the national price-rent ratio reverts to trend; (c) county-specific two- and four-year house price reversion scenarios (following Fuster, Guttman-Kenney, and Haughwout, 2018); and (d) a "worst case" reallocation in which the largest shocks are assigned to the most leveraged counties.

Main findings: applying the severely adverse CCAR path to the 2017Q4 stock of debt yields a forecast delinquency rate of ~7.6%, versus ~9.2% when applied to the 2006Q4 stock (Figure 4). The improvement is attributed mainly to a shift in the composition of debt toward higher-credit-score borrowers (Figure 6) rather than to lower aggregate DTI (Figure 5). Under the price-rent correction scenario the 2017 forecast is ~5%, versus 6.5–10% pre-crisis, because housing appears only ~5% overvalued in 2017 versus ~45% in 2006 (Figures 7–8). The conclusion is that household debt poses lower financial-stability risk today than pre-crisis, though a severe shock would still push delinquencies substantially higher.

---

## 2. Overall Assessment

This is a useful, well-motivated policy paper that fills a genuine gap: the Fed stress-tests banks but has no comparably systematic framework for stress-testing the household sector. The data assembly is sensible, the exposition is generally clear, and the authors are commendably candid about several limitations (student loans, underwriting changes, the shifting of credit risk to the GSEs/FHA). The paper is well suited to a policy-oriented outlet (e.g., *Economic Policy Review*, *Journal of Financial Stability*, or a Fed *Notes*/monitoring publication).

However, as a contribution to the academic literature the paper has substantial weaknesses. The central problem is that the paper is essentially a *forecasting* exercise built on a specification whose stability out of sample is asserted rather than demonstrated, and whose headline conclusion rests on a mechanical extrapolation of a credit-score-composition effect estimated almost entirely off the 2006–2010 episode. The headline comparison (7.6% vs. 9.2%) is a 1.6 percentage point difference for which no standard error or forecast interval is reported anywhere in the paper. Given that the entire policy message hinges on this difference, this is a first-order omission.

Below I organize comments by the dimensions requested.

---

## 3. Importance and Originality of the Question

**Strengths.** The question — is the household sector more or less fragile than in 2006? — is clearly important for macroprudential policy, and the "stress test" framing is attractive because it produces a single summary statistic that is comparable over time and can be updated as new data arrive. The extension beyond mortgages to all non-student consumer debt, and the inclusion of an unemployment (liquidity) shock alongside the house price shock, are genuine advances over Fuster et al. (2018), which the authors correctly identify as the closest antecedent.

**Concerns.**

1. **Conceptual gap between delinquency and financial stability.** The paper's stated object is "risks to the financial system posed by household borrowing" (p. 2), but the outcome is the *share of dollar balances 60+ days past due*. These are very different objects. Financial-sector losses depend on (a) loss given default, (b) who holds the risk, (c) the aggregate-demand consequences of household distress (the Mian–Sufi channel), and (d) correlated losses across asset classes. The authors acknowledge (b) briefly on pp. 5–6 and in the conclusion, but the acknowledgment is not integrated into the analysis. A 7.6% delinquency rate on debt that is 70% government-guaranteed is a radically different financial-stability event from a 9.2% rate on privately held, highly levered, securitized debt. Indeed, on the paper's own logic the shift of credit risk to the government may matter *far more* than the 1.6pp delinquency difference the paper highlights. I would urge the authors either to (i) narrow the framing to "household balance-sheet fragility" rather than "financial stability," or (ii) attempt a rough loss-allocation exercise mapping forecast delinquencies onto private-sector exposures.

2. **Delinquency is a rate on dollar balances, not on households.** Since the crisis, debt has shifted toward high-score borrowers with large mortgages; the dollar-weighted delinquency rate can fall even if the *fraction of households* in distress is unchanged. For the aggregate-demand channel emphasized by Mian and Sufi, the household-weighted measure may be the relevant one. It would strengthen the paper to report both.

---

## 4. Relationship to the Literature

The literature discussion is accurate but thin in places.

- The connection to Mian and Sufi (2010) is described (p. 5) as "resembling" that paper but with shocks added. This understates the methodological distance: Mian and Sufi aim to *identify* a causal leverage effect; the present paper is unapologetically a fitted conditional-mean forecasting model. That is fine, but the paper should say so plainly early on rather than in passing.
- The paper cites Hale, Krainer and McCarthy (2015) in footnote 1 to justify county-level aggregation. This is helpful but the argument deserves more than a footnote, since the aggregation choice is consequential (see §6 below).
- There is essentially no engagement with the large literature on **stress-testing model instability and the "Lucas critique for stress tests"** (e.g., work on model risk in supervisory stress testing, the instability of loss-rate models estimated on a single crisis episode). Given that the paper's core exercise is out-of-sample extrapolation from a specification identified largely off 2007–09, this omission is notable.
- The forecasting literature on mortgage default at the loan level (transition models, competing-risks duration models) is not discussed at all, and no comparison is offered to what a loan-level model would deliver.
- **Missing dimension: debt service burdens and interest rates.** The DTI measure is a *stock* of debt over a *flow* of wages, which is not a payment burden. Since 2006, the mortgage rate has fallen dramatically, terms have lengthened, and the composition has shifted from ARMs/exotics to 30-year fixed. A given DTI in 2017 implies a much lower DSR than in 2006. The paper mentions exotic mortgages in passing (pp. 5, 24) but never confronts the fact that its leverage measure ignores payment burdens, and that the omitted variable moves systematically in the direction that biases the comparison. This is arguably the paper's most important measurement issue and deserves direct treatment (e.g., a DSR-based robustness exercise, or at minimum a serious discussion of the sign and likely magnitude of the bias).

---

## 5. Validity of the Conceptual Argument

The conceptual framework (§2) is sensible and standard: liquidity shocks plus negative equity ("double trigger"), with leverage and credit score as amplifiers. The empirical specification implements this with full interactions.

**Concerns.**

1. **The negative-equity proxy is weak, and this matters a great deal.** The authors argue (pp. 3, footnote 3) that cross-county variation in house price *changes* proxies for the incidence of negative equity. This is a reasonable first-order approximation *for a cohort of loans originated at similar LTVs*, but it is exactly wrong for the time-series comparison the paper wants to make. The mapping from a −30% price shock to the share of borrowers underwater depends on the *initial* distribution of LTVs, which differs enormously between 2006 (high origination LTVs, cash-out refinancing, piggyback seconds — see Bhutta 2015, which the authors cite) and 2017 (after years of price appreciation and amortization, and much lower origination LTVs). The model implicitly assumes the price-shock coefficient is time-invariant, which imposes that the price-change→negative-equity mapping is stable. It is not. This is a *second* omitted variable that moves in the same direction as the DSR issue, so the paper's conclusion of reduced risk may be conservative — but the authors cannot know without measuring it. The CCP contains mortgage balances; combined with Zillow, an approximate county LTV distribution is constructible (Fuster et al. 2018 do something of this kind). I would regard adding a county LTV or negative-equity-share measure as close to essential.

2. **Level of the credit score vs. the score distribution.** Equifax Risk Scores are dynamic and updated. As the authors note (p. 9), they reflect *current*, not origination, credit quality. This creates a subtle simultaneity: during the crisis, scores fell *because* borrowers became delinquent. The subprime DTI ratio at date *t* is therefore mechanically correlated with delinquency at date *t*, and the current delinquency rate is already included as a regressor. More importantly, the composition shift documented in Figure 6 partly reflects *score inflation/deflation* and the aging of derogatory marks off credit files, not only tighter underwriting. Is a 700 score in 2017 the same risk as a 700 in 2005? There is evidence of secular drift in score distributions; if so, the composition-shift mechanism driving the headline result is partly an artifact. The paper should address score comparability over time directly.

3. **The DTI denominator is not the right income for the relevant borrower group.** The authors concede (p. 11) that they must use *total county wages* as the denominator for all three score-group DTIs. This means the "subprime DTI" is really "subprime debt share × county aggregate leverage" — it conflates the composition of debt with the level of leverage. Since the headline mechanism is precisely a composition shift, the fact that the composition and leverage channels are not separately identified in the specification is a real concern. Consider reporting a specification that enters *aggregate* DTI and the *share* of debt held by each score group separately, so that the two channels can be distinguished. (Footnote 17 suggests the authors have explored something adjacent, but the results are not shown.)

4. **The quartile-dummy device is fragile for extrapolation.** Because DTI enters as dummies for quartiles of the *historical* distribution, the model's predictions are step functions in leverage, and the top quartile is an open-ended bin. In 2007, 31% of counties were in the top subprime-DTI quartile (p. 13); in the severely adverse forecast for 2017, counties sit where they sit. But note that the quartile cut-points are defined over the *full sample including the boom*, so the model cannot distinguish a county at the 76th percentile from one at the 99th. It also means the model cannot extrapolate to leverage levels outside historical experience — a serious limitation for a stress-testing tool whose purpose is to be applied in future years. A continuous (or spline) specification, or at minimum a check that results are insensitive to using deciles, is needed.

---

## 6. Data and Measurement

**Strengths.** The data sources are appropriate and the assembly is competent. Table 1 usefully documents substantial cross-sectional dispersion in DTI, price growth, unemployment changes, and delinquency.

**Concerns.**

1. **Aggregation to counties discards the individual-level information that matters most.** The authors have micro data on debt, scores, and delinquency at the person level. Default is a highly nonlinear function of individual leverage and equity; county averages of DTI throw away the *within-county distribution*, which is precisely what drives tail risk. Two counties with identical mean DTI but different dispersion have different expected default rates. The authors' justification (footnote 1, Hale et al. 2015) concerns *out-of-sample prediction accuracy when predictors are county-level*, which is not the same as justifying aggregation when micro data on the key regressor are available. At a minimum, the county-level model should include measures of the within-county *distribution* of debt (e.g., debt-weighted percentiles, or debt shares by score × mortgage-balance cells). This also bears on external validity: the composition shift in Figure 6 is national, and its interaction with within-county leverage heterogeneity is unmodeled.

2. **The QCEW wage denominator.** The authors are appropriately transparent (p. 11) that wages exclude transfers, proprietors' income, and capital income, and defend the choice with SCF evidence that low-DTI families rely less on wages. The defense is partially persuasive but incomplete: what matters for the *time-series* comparison is whether the wage share of income relevant to indebted households has *shifted* between 2006 and 2017. Given population aging and the growth of transfer income, it plausibly has. A robustness check using BEA county personal income (available annually, interpolated) would be straightforward and valuable.

3. **Zillow coverage changes over time** (p. 12: "Zillow's coverage has increased over time, which is why the number of counties in our dataset rises"). The panel is therefore unbalanced in a way correlated with county characteristics (small/rural counties enter later). Since the paper compares model predictions *across years* (Figure 4), a changing county composition could by itself move the predicted delinquency rate. Please re-run the cross-year comparison on a balanced panel of counties present throughout 1999–2017.

4. **Student loans.** The appendix treatment is honest but minimal: Figure 12 shows a level shift with "about the same" change in delinquency under stress. Given that student debt has grown from a trivial share to ~10% of balances, and that delinquency reporting has structural breaks in 2004 and 2012, the appendix result is not reassuring. At minimum, report the numbers (peak severely adverse forecast with and without student loans, for 2006 and 2017) rather than asserting they are similar, and discuss whether the structural breaks bias the comparison.

5. **Joint accounts.** The "subtract half the joint balance" convention (footnote 13) is standard but should be shown not to matter for the credit-score-group decomposition, since joint borrowers may have different scores.

---

## 7. Empirical Strategy, Estimation, and Inference

This is the weakest part of the paper.

1. **No standard errors on any forecast.** Tables 3 and 4 and Figures 3, 4, 8, 9, 10, 11 report point predictions with no uncertainty bands. The paper's headline claim is that 7.6% < 9.2%. Without a standard error (or a bootstrapped forecast interval accounting for parameter uncertainty *and* the county-shock-distribution step), the reader cannot judge whether this difference is statistically or economically meaningful. This should be fixed before publication. The same applies to Table 3's comparisons across DTI quartiles (e.g., 3.45 vs. 1.83) and Table 4's mortgage/non-mortgage contrasts.

2. **Inference in Table 2.** The table reports standard errors with no statement of how they are computed. With a county-quarter panel and an eight-quarter-ahead dependent variable, the residuals are necessarily serially correlated (overlapping horizons) and spatially correlated. Clustering by county alone is insufficient; two-way clustering by county and time, or Driscoll–Kraay, is needed. Please state the clustering and show sensitivity. The stars are also mislabeled: the note says `* p<.05, ** p<.01, *** p<.001` but the table appears to use `**` for a wide range of significance levels including some coefficients with SEs implying p<.001. Please correct.

3. **No out-of-sample validation whatsoever.** The paper's only evidence of fit is Figure 1 (in-sample fitted vs. actual national aggregate) and the remark (p. 20) that the 2006Q4 severely adverse forecast of 9.2% is "nearly identical to the actual level of delinquencies." But 2006Q4 is *in sample*, the actual 2007–09 shocks are in the estimation sample, and the CCAR severely adverse scenario was deliberately calibrated to resemble 2007–09. So this "reassuring result" is close to tautological and should not be presented as validation. Credible validation requires, e.g.: (i) estimating on 1999–2005 and forecasting 2006–2010 (the most informative test, and the one that would reveal whether a pre-crisis-estimated model could have flagged the crisis); (ii) leave-one-region-out or rolling-window forecasts; (iii) pseudo-out-of-sample evaluation against a naïve benchmark (e.g., AR in delinquency + shocks with no interactions). I regard (i) as essential: if a model estimated pre-2006 cannot predict the crisis, the paper's central exercise — applying a model to forecast a future crisis — is undermined, and this should be reported either way.

4. **Parameter stability.** Relatedly, the paper should test whether the coefficients on the shocks and interactions are stable across sub-periods (pre-2006, crisis, post-2010). Almost all the identifying variation in *large* house price declines and *large* unemployment increases comes from 2007–2010. The model is therefore extrapolating a single-episode response function. Chow/structural-break tests and sub-sample estimates would let readers judge how much weight to put on the forecasts.

5. **Functional form and the bounded outcome.** The dependent variable is a share in [0,1] and the model is linear. In the severely adverse × high-DTI region, the model is being pushed toward the upper tail. A logit-transformed or fractional-response specification should be reported as a robustness check.

6. **The county-shock distribution step (eq. 1, p. 19) is under-scrutinized.** County-specific $\alpha_c, \beta_c$ are estimated from one-quarter changes over 1999–2017 and then used to distribute national CCAR paths. Several issues:
 - Estimating $\beta_c$ on *quarterly* changes and applying it to a *cumulative eight-quarter* path is not innocuous if dynamics differ at different horizons.
 - The $\beta_c$ are themselves estimated with error; noisy $\hat\beta_c$ will mechanically inflate the cross-county dispersion of shocks, which, given the convexity induced by the interactions, will *raise* forecast delinquency. Some shrinkage (empirical Bayes) or an assessment of the attenuation/dispersion bias is warranted.
 - The $\beta_c$ are estimated on a sample dominated by the housing boom-bust. The counties with the highest housing betas in 2000–2010 (Sand States) are not obviously those with the highest betas today. Because the whole point of the cross-year comparison is that leverage may or may not be concentrated in high-beta counties, the stability of $\beta_c$ is material.
 - There is no residual variance in the applied county shocks — the scenarios set $\varepsilon_{c,t} = 0$. This understates cross-county dispersion relative to history, again interacting with the model's nonlinearity. Please discuss or simulate.
 - The paper notes (footnote 22) a units mismatch: CCAR uses the national CoreLogic index, the model uses county Zillow. The regression handles the level mapping, but index construction differences (repeat-sales vs. AVM-based median value) are not innocuous for a 30% shock.

7. **The "worst case" rescaling** (footnote 26) rearranges shocks and then rescales so the population-weighted mean and SD match the original. Rearranging within a fixed marginal distribution and then rescaling is a somewhat ad hoc operation; please state precisely what is held fixed and show that the result (8.25% vs. 7.6%) is not an artifact of the rescaling. Also, the statement that the effect is small "partially reflect[ing] the fact that more indebted counties already tended to receive larger shocks" is followed by footnote 27 reporting a correlation of only 0.2 between original and worst-case shocks — these two statements seem in tension and should be reconciled.

8. **Weighting.** Regressions are weighted by the number of borrowers in the county. Since the outcome is *dollar-weighted* delinquency, dollar (or debt-balance) weighting may be more appropriate for aggregating to a national dollar-weighted forecast. Please justify and check sensitivity.

9. **Endogeneity/reflection.** House prices and delinquencies are jointly determined (foreclosures depress prices). The specification regresses $D_{c,t+8}$ on $\Delta \log HPI_{c,t\to t+8}$ — i.e., the *contemporaneous-window* price change. The coefficient therefore mixes the effect of prices on defaults with the effect of defaults on prices. For a *forecasting* exercise conditional on an exogenously imposed price path this simultaneity is not fatal — but it does mean the model's price coefficient will overstate the response to an *exogenous* price shock, biasing forecast delinquencies upward in all years. Since the comparison is across years, the bias may largely cancel; but the authors should state the issue explicitly rather than leave it implicit.

---

## 8. Do the Results Support the Conclusions?

Partly.

- **Supported:** The model fits in-sample well (Figure 1, $R^2 = 0.76$); delinquency responses are increasing in DTI and there is a positive interaction between unemployment and price shocks (Tables 2–3), consistent with the double-trigger literature; the price-rent ratio is much closer to trend in 2017 than 2006 (Figure 7), so a "correction" scenario naturally produces smaller forecast delinquencies.
- **Not adequately supported:**
 - "Household debt is less risky than before the crisis" as a *financial-stability* statement (see §3.1).
 - The abstract and conclusion claim "the decline in leverage and a shift in debt holding towards higher credit score borrowers appear to have made household borrowing notably safer" (p. 24). But §6.2 (p. 21, Figure 5) explicitly states that DTI is "near 2004 levels for much of the post-2012 period" and therefore *cannot* explain the decline in risk. The conclusion contradicts the body. Please fix.
 - The 2006 validation claim (p. 20) is not validation, as argued above.
 - "Robust to alternate assumptions about the geographic distribution of shocks" (p. 25) rests on a single ad hoc reallocation exercise; "robust" is too strong.
 - The housing-correction result is essentially a restatement of Figure 7: since the scenario's price shock is *defined* by measured overvaluation, and 2017 overvaluation is small, the result is close to mechanical. The interesting question is whether the 5% overvaluation estimate is reliable — the trend in Figure 7 is fit on 1978–2001 data and extrapolated 16 years, and the confidence band is for the trend only, not for the deviation. Sensitivity to the trend specification (linear vs. stochastic trend, alternative rent measures, alternative end-date for trend estimation) is important and absent.

---

## 9. Robustness, Alternative Explanations, External Validity

Several alternative explanations for the improvement in the forecast are not ruled out:

1. **Score comparability over time** (§5.2 above) — if scores have drifted, the composition mechanism is overstated.
2. **Mechanical mean reversion in the lagged delinquency term.** $\beta_1 = 0.513$ on the current delinquency rate is large. 2017Q4 delinquency was low; 2006Q4 was also low (~2.5%). This channel is probably not the driver, but the decomposition of the 9.2→7.6 difference into contributions from (a) the lagged delinquency rate, (b) prime/near/subprime DTI quartiles, and (c) the interaction terms is not provided. **A simple decomposition table would substantially strengthen the paper** and let readers see exactly which variables produce the headline result.
3. **Omitted, offsetting factors.** DSR/interest rates, LTV distributions, product mix, loss mitigation/modification infrastructure (which did not exist in 2007 but does now and would mechanically reduce measured 60+ delinquency), forbearance practices, and the post-crisis expansion of income-driven repayment all move the comparison. The authors note two (exotic mortgages, documentation) but only qualitatively.
4. **Composition of *borrowers* vs. *loans*.** Post-crisis, many low-score households are simply *absent* from the debt market. The forecast delinquency rate falls partly because risky households were rationed out — which is a statement about credit supply, not about household resilience per se. This reinterpretation is worth stating: the "lower risk" finding is largely a credit-rationing result, and rationing can loosen quickly.
5. **External validity across time.** The tool is designed to be re-run annually. Its usefulness therefore depends on parameter stability, which is untested (§7.4).

---

## 10. Clarity, Organization, Presentation

The paper is readable and generally well organized. Specific issues:

- **Equation numbering.** The main model on p. 14 is unnumbered, while the county-shock auxiliary regression on p. 19 is labeled "(1)". The text then refers to "equation 1" in Tables 2–4 and Figures 1, 3, 8–11 meaning the *main* model. This is genuinely confusing and must be fixed.
- **Table 3 interpretation.** The text (p. 15) says the small shock is associated with "0.41 pp" in low-DTI and "0.86 pp" in high-DTI counties — "nearly double." Fine. But the last row of the text says the difference under the large-large shock is "over one and a half percentage points" (3.45 − 1.83 = 1.62). Consistent. However, footnote 16 and the memo row state the *baseline* difference is 0.91pp while the memo row shows 4.55 vs. 5.46 — please clarify that the memo row is the *level* of the delinquency rate under no shock, and note that a baseline of 4.55% in the lowest-DTI counties seems high relative to the sample mean of ~3–4%; explain.
- **Table 4 memo row** is labeled "Mean county delinquency rate (%)" whereas Table 3's analogue is "delinquency rate associated with no shock." Please harmonize and clarify.
- **Figure 7 has no visible axis labels/values in the manuscript as provided** and no numerical annotation of the 45%/5% overvaluation figures cited in the text.
- **Figure 4/8/9/10** would be much more informative with (i) forecast intervals and (ii) the *actual* realized delinquency rate overlaid for the pre-crisis years.
- **Figure 10** omits 2002 (footnote 25 explains why) but the omission makes the bar chart non-comparable to Figures 4, 8, 9. Note this in the figure.
- **Typos.** p. 16 "moving from the smaller unemployment rate shock to a larger one increases is associated with"; p. 20 "8-quarter out"; p. 22 "would only the drive delinquency rate"; p. 45 "deliqnuency"; p. 46 figure note "This fiugre is simialr"; p. 21 "Financial Crisis" capitalized inconsistently; p. 23 "suffered" formatting. Please proofread. The reference list includes Jorda, Schulariak [sic], and "Tayor" [sic] — correct to Schularick and Taylor.
- **Abstract** should report the key numbers (7.6 vs. 9.2; 5 vs. 6.5–10) rather than "moderately lower."
- Section 2's background is somewhat generic and could be compressed to make room for the additional robustness material requested above.

---

## 11. Summary of Principal Recommendations

**Essential (must address before publication):**

1. Report forecast uncertainty (bootstrapped intervals accounting for parameter uncertainty and the county-shock mapping) for all headline predictions, especially the 2006-vs-2017 comparison.
2. State and improve the inference in Table 2 (two-way or Driscoll–Kraay standard errors, given overlapping 8-quarter horizons); fix the significance-star labeling.
3. Provide genuine out-of-sample validation, including a pre-2006 estimation / 2006–2010 forecast exercise, and report sub-period parameter stability tests.
4. Provide a decomposition of the 9.2% → 7.6% difference into its constituent regressor contributions.
5. Reconcile the conclusion's claim that "the decline in leverage … made household borrowing notably safer" with §6.2's finding that DTI cannot explain the decline.
6. Remove or heavily qualify the claim that the 2006 severely adverse forecast "validates" the model (it is in-sample and the scenario is calibrated to that episode).
7. Fix equation numbering and cross-references.

**Important (would substantially strengthen):**

8. Add a county-level LTV / negative-equity-share measure, and discuss the time-varying mapping from price shocks to negative equity.
9. Address debt-service-ratio / interest-rate composition as a distinct, and possibly dominant, source of the 2006–2017 difference.
10. Address credit-score comparability over time.
11. Separate the *level* of leverage from the *score composition* of debt in the specification.
12. Balanced-panel robustness (Zillow coverage) and BEA-income robustness (QCEW denominator).
13. Sensitivity of the overvaluation measure in Figure 7 to trend specification and sample.
14. Report the student-loan appendix results numerically, and discuss the 2004/2012 reporting breaks.
15. Recast the financial-stability framing, or add a loss-allocation exercise linking forecast delinquencies to private-sector exposures.
16. Continuous/spline specification for DTI as an alternative to quartile dummies; fractional-response/logit robustness for the bounded outcome.

**Minor:** proofreading; figure axis labels; harmonizing table memo rows; reporting key magnitudes in the abstract.

---

## 12. Recommendation

The paper addresses an important question with a sensible and policy-relevant tool, and I would like to see it published. As it stands, however, the empirical support for the headline conclusion is thinner than the confidence with which the conclusion is stated: there is no measure of forecast uncertainty, no out-of-sample validation, no test of parameter stability, and no attempt to quantify two omitted variables (payment burdens and LTV distributions) that plausibly move the 2006-vs-2017 comparison. **Major revisions** are required. If the authors can deliver items 1–7 above, the paper would make a solid contribution to a policy-oriented journal; items 8–11 would be needed for a general-interest field journal in finance or macro.