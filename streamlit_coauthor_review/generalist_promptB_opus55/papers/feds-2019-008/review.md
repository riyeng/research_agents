# Referee Report

**Manuscript:** "Stress Testing Household Debt" (Bhutta, Bricker, Dettling, Kelliher, and Laufer; FEDS 2019-008)

---

## 1. Summary

The paper asks how vulnerable the stock of U.S. household debt at end-2017 is to severe macroeconomic shocks, compared with the stock held before the 2007–09 crisis. The authors build a county-by-quarter panel for 1999–2017 covering roughly 1,500 counties. It combines:

- debt and delinquency from the FRBNY CCP/Equifax;
- wages from the QCEW;
- unemployment from BLS LAUS;
- house prices from Zillow.

They regress the eight-quarter-ahead dollar share of debt 60+ days delinquent on:

- the current delinquency rate;
- realized eight-quarter changes in the unemployment rate and log house prices, plus their interaction;
- quartile dummies for "DTI" ratios computed separately for subprime, near-prime and prime borrowers (group debt divided by total county wages);
- full interactions of the DTI dummies with the shock terms.

National CCAR scenarios are distributed to counties using county-specific betas (Section 6.1.1, eq. 1). The fitted model is then used to project delinquency from the 2002, 2004, 2006 and 2017 stocks of debt.

The headline finding is that the 2018 severely adverse scenario applied to the 2017Q4 stock yields about 7.6 percent delinquency after two years. The same scenario applied to the 2002–2006 stocks yields 8.3–9.2 percent. The authors attribute the improvement mainly to a shift of debt toward high-score borrowers. Alternative scenarios reinforce the conclusion: valuation-based housing corrections, Fuster et al.-style local reversions, and a "worst case" reassignment of shocks to high-DTI counties.

The question matters for macroprudential monitoring, and a transparent, replicable "household stress test" built on widely available data is a useful policy tool. The paper is clearly motivated and readable. My main concerns are as follows:

- the model's ability to deliver credible *out-of-sample* stress projections has not been demonstrated;
- statistical inference, especially on the comparisons that constitute the main result, is not addressed;
- several measurement choices, notably current credit scores and a place-of-work wage denominator, complicate interpretation;
- the link from delinquency rates to "financial stability" is asserted rather than analyzed.

---

## 2. Importance, originality, and relation to the literature

The question is policy-relevant and the framing as an analogue to CCAR bank stress tests is natural. The paper positions itself relative to Mian and Sufi (2010) and Fuster et al. (2018). It adds unemployment shocks, all (non-student) debt types, and credit-score-disaggregated leverage.

These are incremental but genuine extensions. The contribution would be sharpened by:

1. A clearer statement of what the county-level design buys relative to loan- or borrower-level approaches. Footnote 1 cites Hale et al. (2015) on forecast performance, but the paper does not show its own model's forecast performance against an alternative.
2. A direct comparison with Fuster et al. (2018) on the overlapping exercise (mortgage-only, house-price reversion), to show whether adding unemployment and non-mortgage debt changes conclusions.
3. Engagement with the international household stress-testing literature cited in footnote 5. Those exercises typically model debt-service ratios and buffers at the household level, and the authors should explain why the CCAR-scenario approach is preferable or complementary.

---

## 3. Major comments

### 3.1 The model is not validated out of sample, and the main comparison is largely in-sample

The paper's central claim is a comparison of predicted stress delinquency across stocks of debt. But the model is estimated on 1999–2017, including the crisis, so the 2002/2004/2006 projections are essentially in-sample fits.

Two passages overstate what the fit shows:

- The statement (Section 6.2) that the 2006 severely-adverse projection of 9.2 percent "nearly identical to the actual" 9.1 percent is "a reassuring result" is not validation. The model was fit to precisely those county-quarter outcomes, and the CCAR severely adverse path resembles the realized 2007–09 shocks.
- Figure 1 likewise shows in-sample fit of a model that includes a lagged dependent variable (coefficient 0.513). Tracking the aggregate path is not "prima facie evidence" of forecasting ability (Section 5.1).

The 2017 projection has the opposite problem. It is a genuine extrapolation: the combination of high prime shares, low subprime DTI and a large adverse shock has never been observed in the sample. The shock interaction terms are identified almost entirely from a single episode (2006–2011). The many county-quarter observations (N = 101,399) give a misleading sense of the effective sample size for these parameters.

I would ask the authors to:

- **Pseudo-out-of-sample test.** Estimate the model on data through, say, 2005Q4 (or 2006Q4 with eight-quarter-ahead outcomes truncated appropriately). Then predict the crisis given realized shocks. If identification of the shock interactions from 1999–2005 alone is too weak, that is itself informative about how much the conclusions rely on one episode.
- **Reverse exercise.** Estimate on crisis-period data and predict the post-2012 recovery period. This shows whether the score-composition channel generalizes.
- **Rolling forecasts.** Report rolling-window or expanding-window forecast errors at the county level, not just aggregate fit.

### 3.2 Statistical inference and uncertainty around the stress projections

Three problems arise here.

- **Clustering.** The dependent variable is an eight-quarter-ahead outcome observed quarterly, so residuals overlap mechanically for seven quarters. Shocks are also strongly spatially correlated because they share a national component. Table 2 does not state how standard errors are computed. If they are conventional OLS, they are substantially understated. Please use, at minimum, two-way clustering by county and quarter, or Driscoll–Kraay standard errors. Also consider clustering at a coarser time unit given the overlapping horizon.
- **Significance stars.** The stars in Table 2 appear inconsistent with the stated thresholds. For example, ∆log(HPI) × Subprime DTI Q4 is −0.035 (0.019), marked "*" at p < .05, but t ≈ 1.84. Near-prime DTI Q2 is 0.001 (0.001), marked "*". The note lists "***" but none appear. Please recheck.
- **No uncertainty on projections.** No confidence intervals are reported for any stress projection. The main result is a difference of roughly 0.7–1.6 percentage points (7.6 vs. 8.3–9.2). Readers need to know whether this difference is statistically or economically distinguishable from zero given parameter uncertainty. Please report bootstrap intervals (block-bootstrapping by time to respect the single-episode identification) for each bar in Figures 4 and 8–10 and for the 2017-minus-2006 differences. Uncertainty from the county-distribution step (eq. 1 in Section 6.1.1) should also be propagated.

### 3.3 Interpretation of the "DTI" variables and the role of current credit scores

**What the DTI variables measure.** Because the denominator is total county wages for all three groups (Section 3.2), the "subprime DTI" combines two things: the share of the population that is subprime, and debt per subprime borrower. It is better understood as a composition variable than as group-specific leverage. Two results reflect this:

- the prime DTI coefficients in Table 2 are negative;
- Footnote 17 reports that the model cannot match the post-crisis decline without the disaggregation.

This deserves explicit discussion. It would help to show results with an alternative parameterization: total DTI plus shares of debt by score group. It would also help to normalize group debt by the number of group borrowers to separate the two margins.

**Current scores are endogenous to the cycle.** Credit scores are current scores (Section 3.1), so they are mechanically related to current and recent delinquency. The 2017 snapshot is late in a long expansion, years after crisis-era derogatories aged off reports. Post-crisis score distributions also partly reflect tightened, score-based underwriting (Laufer and Paciorek, 2016, as the authors note).

The concern is that the model may attribute to "safer composition" what is in part a cyclically inflated score distribution. That distribution may deteriorate quickly under stress, and its predictive content may differ from the pre-crisis relationship (score drift). Possible remedies:

- show that the score–delinquency mapping is stable across periods, for example by estimating separately pre- and post-2010;
- report results using lagged scores;
- discuss how the "share of debt held by subprime" would itself shift within the stress horizon.

**Formal decomposition.** The explanation for lower 2017 risk is stated informally and is internally inconsistent across sections:

- the abstract cites "an improvement in debt-to-income ratios and an increase in the share of debt held by borrowers with relatively high credit scores";
- Section 6.2 states that DTI is near 2004 levels and "cannot explain" the improvement relative to the early 2000s;
- the conclusion again cites "the decline in leverage."

Please provide a formal counterfactual decomposition, for example the 2006 stock with 2017 score composition, and 2006 total DTI with 2017 composition. This would quantify each channel, including the contribution of differences in the starting delinquency rate.

### 3.4 Omission of LTV and nonlinearity in house-price effects

The authors acknowledge that LTV is omitted and argue that house-price changes capture equity variation (Introduction, pp. 3). But the effect of a given price decline on negative equity depends on starting equity. Starting equity in 2017 differs substantially from 2006, after several years of price appreciation and conservative origination. The linear ∆log(HPI) specification imposes the 2007–09 mapping from price declines to defaults onto a very different equity distribution.

The likely direction of bias is toward overstating 2017 vulnerability. That would strengthen the authors' conclusion, but it also means the quantitative estimate for 2017 is not well identified.

I encourage the authors to construct a county-level combined-LTV proxy. Options include CCP mortgage balances relative to Zillow values times owner-occupied units, or cumulative price growth since median origination date. They could include it, possibly with a nonlinear (kink or spline) specification. If this is infeasible, the paper should at least present a bounding exercise.

### 3.5 Endogeneity of realized shocks

The model conditions on realized future changes in unemployment and house prices. These are partly caused by delinquency and foreclosure, through foreclosure externalities and local demand effects (Mian and Sufi, 2014, cited by the authors). The estimated shock coefficients therefore embed feedback from defaults to shocks. In a stress test where shocks are imposed exogenously, these coefficients are not structural responses.

This is common in stress-testing models and not fatal, but it should be discussed. It affects how the CCAR scenarios should be read: as joint outcomes including feedback, or as exogenous impulses.

### 3.6 Construction of county-level scenarios

The county betas in eq. (1), Section 6.1.1, are estimated on 1999–2017 quarterly changes. They will be dominated by the boom–bust geography of the 2000s, so 2017 shocks are allocated largest to counties that were most volatile last time. This may not be where risk lies today. When the same betas are applied to the 2002–2006 stocks, they also use information from the future crisis, which helps those projections line up with realized outcomes.

The authors should:

- report robustness with betas estimated on pre-2006 data only (for pre-crisis stocks) or on alternative windows;
- describe the cross-sectional dispersion of the resulting county shocks;
- clarify how the national CoreLogic index is mapped to county Zillow indices, given different coverage and methodology (footnote 22).

**Worst-case scenario (Section 6.3.2).**

- Counties are ranked by total DTI, but the model shows that risk loads on subprime and near-prime DTI. A more natural "worst case" ranks counties by model-implied sensitivity.
- It is unclear whether unemployment and house-price shocks are reassigned jointly or independently.
- Footnote 27 reports a correlation of about 0.2 between original and worst-case shocks, which seems at odds with the text's claim that indebted counties "already tended to receive larger shocks." Please clarify which correlation is reported.
- The rescaling in footnote 26 should be described more precisely.

### 3.7 Forecast paths versus an eight-quarter-ahead model

The model predicts delinquency at t+8 given cumulative eight-quarter shocks. Figures 3, 11 and 12, however, show quarterly projected paths for 2018Q1–2019Q4. Please explain how intermediate-quarter predictions are generated. If they come from separate h-quarter-ahead models, these should be documented. Similarly, clarify whether the bars in Figures 4 and 8–10 are the t+8 value or the path maximum: the text says "maximal 2-year ahead."

### 3.8 From delinquency to financial stability

The abstract and conclusion state that household debt "poses a lower risk to financial stability." The model measures dollar-weighted delinquency, not losses, and not the incidence of losses on leveraged intermediaries. The authors acknowledge this in the introduction and conclusion, but the headline claims should be toned down accordingly.

More constructively, the paper would be substantially strengthened by translating delinquency into expected losses. This could use loss-given-default assumptions that depend on house-price paths. The paper could also allocate losses across holders (GSE/FHA/VA, banks, private-label) using available holdings data. Without this, the "financial stability" interpretation rests on the qualitative discussion of government guarantees.

---

## 4. Further comments on data, measurement and specification

1. **Wage denominator and geography.** QCEW wages are measured by place of work, while CCP debt is by place of residence. In metropolitan areas with large commuting flows, county DTI will be badly mismeasured: suburban residence counties will show inflated DTI and central counties deflated DTI. Please assess robustness using a residence-based income measure, such as BEA county personal income or IRS county AGI, or aggregate to CBSAs/commuting zones.
2. **Lagged dependent variable definition.** Table 2 labels the lagged term "Share of Borrowers 60+ DPD," whereas the dependent variable is the dollar share of debt delinquent. Please reconcile. Relatedly, consider whether results are sensitive to excluding the lagged dependent variable, which may absorb much of the persistent cross-county variation and inflates R².
3. **Quartile dummies.** It is not specified whether quartiles are defined over the pooled county-quarter distribution. Top-quartile dummies cap the measured risk of extreme leverage. This may understate tail risk in 2006, which bears on the comparison. A finer grid (e.g., quintiles or deciles) or splines would be informative.
4. **Sample composition.** Zillow coverage grows over time (Table 1: 1,421 to 1,649 counties), so later periods include smaller counties. Please show results on a balanced panel.
5. **Time effects.** Interactions are identified from both time-series and cross-sectional variation. A robustness check with quarter fixed effects would show whether the DTI–shock interactions are identified cross-sectionally. The national shock levels would no longer be separately identified, but the interactions would be.
6. **Ecological inference.** County-level interaction effects, including the "double trigger" interaction, are not evidence of household-level double-trigger behavior. The paper's framing in Sections 1 and 5.1 sometimes implies otherwise.
7. **Table 3 hypothetical.** Table 3 compares counties in the first versus fourth quartile of all three DTI measures simultaneously. Given negative prime-DTI coefficients and the likely rarity of all-Q4 counties, this is an odd benchmark. Predicted responses evaluated at the actual 2006 and 2017 county distributions would be more informative.
8. **Table 4, non-mortgage debt.** The house-price effect on non-mortgage delinquency is described as "small" (Section 5.2), yet it is roughly 0.3 pp for an additional 10 percent decline. Wealth effects, HELOC-substitution and cross-default channels are plausible and worth discussing rather than dismissing.
9. **Price-rent overvaluation.** The trend is estimated on 1978–2001 and extrapolated through 2017 (Figure 7). The 2017 "5 percent overvaluation" is likely sensitive to the trend window and specification. Please show sensitivity. Also explain how the national correction is allocated to counties. Finally, note that the lower delinquency in this scenario largely reflects a smaller assumed shock rather than a safer stock of debt; the two should be kept conceptually distinct.
10. **Reversion scenarios.** For counties with falling prices over the prior two or four years, does "reversion" imply price increases? Please specify the treatment.
11. **Other risks.** Interest-rate and payment shocks (ARM resets, variable-rate credit cards and HELOCs) and income shocks among the employed are not modeled. Neither are compositional shifts within non-mortgage debt, such as subprime auto lending. These are worth noting as limitations.
12. **Student loans (Appendix).** The appendix offers only a single figure (Figure 12) using a delinquency measure with known reporting breaks (2004, 2012) and a 90-day reporting convention. More is needed to support the statement that main results are "little changed." Useful additions would be regression estimates, a specification including student debt only on the right-hand side, and treatment of deferment and forbearance.

---

## 5. Internal consistency of reported numbers

Several quantitative statements differ across sections and should be harmonized:

- **Worst-case scenario:** about 8.25 percent (Introduction) versus "just over 8 percent" (Section 6.3.2).
- **Housing correction, 2017:** about 5 percent is described as "about half the peak delinquency rate reached by the end of 2009" (Introduction). Figure 1 and Section 6.2 put the peak near 9 percent.
- **Housing correction, pre-crisis:** the conclusion says pre-crisis corrections "would have led to a 6.5 to 10 percentage point increase," whereas Section 6.3 describes these as levels (6.5 to almost 10 percent).
- **Comparison years:** Section 6.2 cites 2003 and 2005 values that are not shown in Figure 4.
- **Characterization of the result:** "moderately lower" (abstract) versus "notably safer" (conclusion).

---

## 6. Presentation

- The introduction's roadmap repeats itself ("In the next section ... After presenting some background material in section 2...").
- The main regression is referred to as "equation 1," but the only numbered equation (1) is the county-distribution regression in Section 6.1.1. Please number equations consistently.
- Figure 7 appears without plotted content in the version reviewed.
- The Figure 2 caption refers to "top panel ... right panel."
- Typos include: "varation," "deliqnuency," "ZVHI" (ZHVI), "60+ dat," "ﬁugre is simialr," "Schulariak," "Tayor," and "200709" in the references.
- It would help to report the number of counties simultaneously in the top quartiles, the distribution of the county betas, and a map of county-level shocks under the severely adverse scenario.

---

## 7. Assessment and recommendation

The paper offers a transparent, policy-relevant framework and an intuitively plausible conclusion: the post-crisis stock of household debt is somewhat less vulnerable, mainly because of a shift in borrower composition.

However, the evidence for the main quantitative comparison is not yet convincing:

- the model is validated only in-sample;
- standard errors likely ignore overlapping-horizon and cross-sectional correlation;
- projections carry no uncertainty bands, although the headline difference is about 1–1.5 pp;
- the key composition variable relies on cyclically sensitive current scores and a mismatched wage denominator;
- the "financial stability" conclusion goes beyond what a delinquency-rate model can deliver.

For a field journal in finance or macroprudential policy, I would recommend **major revision**. The most important additions, in order of priority, are:

1. pseudo-out-of-sample validation;
2. corrected inference and confidence intervals on the stress projections and their differences;
3. a formal decomposition of the 2006 versus 2017 difference;
4. robustness to residence-based income, an equity/LTV proxy, and pre-crisis-only scenario-distribution betas;
5. either a translation into losses and their incidence or a clear narrowing of the financial-stability claims.