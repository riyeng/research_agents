# Referee Report

**Manuscript:** "Consumption Heterogeneity: Micro Drivers and Macro Implications" (Crawley and Kuchler, FEDS 2020-005)

---

## 1. Summary

The paper has two aims: (i) to measure how marginal propensities to spend vary across Danish households, and (ii) to use those measurements to quantify the redistribution channels of monetary policy in Auclert (2019).

**Method.** The authors extend the Carroll–Samwick (1997) covariance-restriction approach in three ways:
- they model income and consumption in continuous time, which addresses the time-aggregation problem of Working (1960);
- they allow the consumption response to a transitory shock to take any shape, provided it dies out within two years;
- they identify permanent and transitory parameters from the slope and intercept of variances and covariances of 3-, 4-, and 5-year growth rates (equations 3 and 5).

**Data.** The method is applied to Danish register data for 2003–2015, with expenditure imputed from income and changes in net wealth.

**Main findings.**
- The average transitory MPX is 0.50 and the permanent MPX is 0.72. The BPP method applied to the same data gives a transitory MPX of 0.12.
- The transitory MPX falls monotonically with liquid wealth, from above 0.8 in the bottom quintile to 0.23 in the top quintile.
- The relation with net worth is hump-shaped.
- Along unhedged interest-rate exposure (URE), households sort into "wealthy hand-to-mouth" mortgagors, "poor hand-to-mouth" renters, and "wealthy" liquid savers.
- Allocating residual exposures to other sectors using the national accounts, the authors estimate E_R = −0.26 and E_P = −0.75. They conclude that the interest-rate exposure channel is several times larger than the intertemporal substitution channel.

**Overall assessment.** The question is important. The data are unusually well suited to it, and the time-aggregation point is a valuable, under-appreciated contribution. The headline macro conclusions, however, rest on several links whose validity is not yet established:
- the intercept-based identification of ψ;
- the imputed-consumption measure;
- sorting variables that are measured contemporaneously with, and partly constructed from, the outcome;
- the mapping from MPX out of labor-income shocks to MPX out of interest-payment changes;
- the treatment of the roughly 58% of the relevant population excluded from the estimation sample.

I believe the paper can make a significant contribution, but it requires substantial additional work on these points.

---

## 2. Strengths

1. **Time aggregation.** Section 3.4 and Appendix A make a clear, correct, and practically important point. Annual sums of flows generate spurious positive autocorrelation, and BPP-style identification from one-period mean reversion is fragile in such data. Appendix E illustrates this sharply: modeling time aggregation while retaining the random-walk assumption gives ψ = 1.50 on the same data.

2. **Flexible transitory response.** Allowing an arbitrary g(t) within two years is a meaningful relaxation of BPP's random-walk restriction. It is well motivated by the lottery and transaction-data evidence on decay profiles.

3. **Data.** The data combine population-scale sample size, third-party-reported income and balance sheets, and loan-level mortgage reset information. Together these allow the URE and NNP distributions to be measured far better than in survey data.

4. **Closing the aggregate exposures.** Using the national financial accounts so that aggregate URE and NNP sum to zero (Table IV; Appendix D) is a real improvement on lump-sum allocation of the residual.

5. **Scope of the sufficient-statistic exercise.** The Auclert exercise relies only on covariances between MPX and exposures. The MPX–wealth gradients therefore need not be causal for the macro calculation, which is a point in the paper's favor and worth stating explicitly.

6. **Transparency.** The intuition in Figure I is helpful, and the appendices report many robustness checks.

---

## 3. Major Comments

### 3.1 Identification of ψ from an intercept is fragile and should be stress-tested more directly

The transitory MPX is identified from the intercept, 2Cov(c̃, ỹ), of a line fitted through only three nearby points (N = 3, 4, 5). Extrapolating to an intercept is sensitive to small departures from exact linearity in N. These include:
- ρ slightly below one (Appendix H, Figure H.1, already shows curvature);
- HIP-type heterogeneous growth;
- slow transitory decay.

The over-identification test is strongly rejected (fn. 18). Dismissing this rejection on sample-size grounds is not sufficient. The authors should:
- show which moments fail, for example by year, by N, and by group;
- show whether the misfit is systematically related to the groups being compared.

**Internal inconsistency.** Table F.1 reports ψ between 0.58 and 0.68 for every pair (n₁, n₂), including pairs drawn from {3, 4, 5}. Yet the headline full-sample estimate using N = 3, 4, 5 is 0.50 (Section 5). It is unclear how GMM on N = 3, 4, 5 can yield a value below every pairwise estimate from the same set. Possible explanations include a different sample, a different weighting, or a different normalization. This must be reconciled. The text also refers to "circled" cells that do not appear.

**Interpretation of the short-horizon entries.** The entries for N = 1, 2 use equations derived only for N ≥ 3. The claim that their stability "suggests the majority of the transitory consumption response is very short-lived" needs a formal justification.

**Requested checks.** I would like to see:
- a Monte Carlo in which the true process is HIP or AR(1) with ρ ∈ {0.95, 0.98}, reporting the resulting bias in ψ and φ, and specifically whether the bias differs across groups with different income processes;
- the Figure H.1-style fit reported separately by liquid-wealth quintile and URE decile.

### 3.2 Mechanical covariance between transitory income and imputed expenditure

Imputed expenditure is C = Y − P − ΔNW, so income enters the outcome directly. Any component of income that is recorded in the tax register in year t but does not reach a reported balance-sheet account by December 31 will show up one-for-one as "spending" in t, followed by negative "spending" later. Such a component looks exactly like a transitory shock with an MPX of one.

Section 7.1 focuses on errors that are uncorrelated with income changes. The more relevant risk is timing errors that are correlated by construction with transitory income. Danish-specific candidates the authors should address include:
- **Tax settlement timing.** After-tax income is presumably based on assessed tax, while residual tax payments and refunds are cash flows in the following year.
- **Accrual versus payment of income components.** Examples are holiday pay, year-end bonuses, and severance.
- **Labor-market pension contributions.** Contributions not captured in P could shift between years.
- **Undocumented saving.** Cash holdings and assets not reported by Danish institutions would also enter as spending.

These concerns matter disproportionately for ψ, because the transitory component is exactly where timing noise lives. They may also vary across groups, for instance with liquid-wealth holders' account structure.

**Suggested validation exercises:**
- re-estimate using pre-tax labor income, or income net of withheld tax only;
- use the car-register data as an outcome with no mechanical link to income;
- exploit plausibly exogenous transitory shocks, such as tax-rule changes or mass layoffs, to verify that the covariance-restriction ψ lines up with an event-study estimate in the same data.

**Footnote 49.** This footnote argues that unreported income appearing as a change in net wealth is harmless. That is true only if such income is uncorrelated with reported labor income, which is precisely what is in question for transitory shocks.

### 3.3 Sorting variables are endogenous to the outcome

**Liquid and net wealth.** Groups are formed on liquid and net wealth "measured as the mean household wealth holdings over the entire sample period" (Section 5). This selects on the outcome. Households that happened to save their positive transitory shocks accumulate deposits and are mechanically sorted into higher liquid-wealth quintiles. Households that spent them remain in the bottom quintile. This alone can generate a negative wealth–MPX gradient.

**URE.** The problem is more acute for URE. Appendix D defines household URE to include "annual savings (i.e., after-tax income minus expenditure)," that is, imputed expenditure itself, averaged over 2009–2015, which overlaps the estimation window. Households with high imputed C relative to Y, including those with positive imputation error, therefore have lower URE. This could produce the pattern in Figure VIII's top panel through measurement alone.

**Required checks.** The authors should re-estimate all heterogeneity results sorting on predetermined variables:
- liquid wealth in 2003 or 2004, or wealth lagged relative to each 5-year window;
- a URE measure based only on balance-sheet maturity structure, excluding the income-minus-expenditure term.

They should also discuss whether sorting on averages biases the sufficient-statistic covariances. Even though causality is not needed for E_R, the covariance between true MPX and true exposure is what matters, not a covariance contaminated by shared measurement error.

### 3.4 From labor-income MPX to interest-rate-exposure MPX

E_R weights each URE decile by the MPX out of transitory labor-income shocks. Changes in mortgage payments at Danish rate resets differ from such shocks in several respects:
- they are largely predictable (reset dates and auction results are known);
- they are often persistent;
- they are tied to illiquid housing wealth, and refinancing or amortization choices can offset them.

There is no guarantee that the spending response is the same. Danish loan-level reset data seem ideal for a direct test: estimate the spending response to resets of adjustable-rate mortgages and compare it with ψ by URE decile. Even a partial validation would greatly strengthen the macro conclusion.

Relatedly, Auclert's experiment is a one-period change in the real rate. The authors should discuss how persistence of the rate change, and the Danish euro peg, affect the mapping from their sufficient statistics to an actual Danish monetary-policy episode. Under the peg, Danish policy-rate changes largely follow the ECB. This arguably makes them exogenous to domestic conditions but also limits their "monetary policy" interpretation.

### 3.5 Treatment of excluded households and sample selection in the aggregation

The estimation sample has 7.7 million observations, compared with a 30–55 population of 18.1 million. The largest exclusion is households with a housing transaction within five years. These are disproportionately recent mortgagors with large, often variable-rate loans; mean URE is −28,052 in the sample versus −47,589 in the population (Table II).

Table IV has rows for "Sample," "Young," and "Old," but it is unclear how the excluded 30–55 households are treated:
- If they are omitted, aggregate exposure is understated and the "closing" via other sectors absorbs exposure that actually belongs to high-MPX households.
- If they are assigned decile MPXs from the estimation sample, that extrapolation needs justification. Recent movers may have systematically different MPX.

The same applies to self-employed households and to those dropped for negative imputed expenditure. Please document precisely how every household's exposure enters equation (8), and show sensitivity of E_R and E_P to alternative assignments.

### 3.6 Inference and robustness of the sufficient statistics

The standard errors in Table V (for example, 0.03 on E_R) appear to treat the out-of-sample MPX assignments in Table IV and the national-accounts allocations as known.

**Sensitivity to assumptions.** The authors acknowledge that the financial-sector MPX is "the most quantitatively important" assumption. I would like a table or figure showing E_R and E_P under ranges for:
- the financial-sector, pension-fund, young, and old MPXs;
- the calibrated non-household maturity of 3.65 years (Appendix D);
- the assumed five-year maturity for securities and other assets.

**Direction of the "conservative" claims.** The claims of conservatism should be checked item by item. For instance, setting the rest-of-world MPX to zero on a positive exposure (+9bn) makes E_R slightly *more* negative, not less.

**Standard errors of the MPX estimates.** Please describe how standard errors are computed for the decile-level MPX estimates themselves. Overlapping growth windows induce strong serial correlation in the moments. Clustering at the household level, and possibly accounting for year effects common across households, should be explicit.

### 3.7 Comparison with the intertemporal substitution channel

The headline claim (abstract; Section 6.4) that the exposure channel is "substantially larger" than intertemporal substitution relies on σ = 0.1 from a single study, giving σS ≈ 0.05.

Using the Havranek (2015) micro range the authors cite (0.3–0.4) gives σS ≈ 0.15–0.20, which is comparable to 0.26. The conclusion should be stated as conditional on σ, with a range reported.

The abstract's wording, "consumption growth decreases by a 1/4 percentage point," should also be clarified. In Auclert's framework this is an impact effect on the consumption level for a one-period rate change, in partial equilibrium and excluding the aggregate income channel.

---

## 4. Further Substantive Comments

1. **Interpretation of ψ.** Because c̃_T and ỹ_T each aggregate shocks from roughly [T−3, T], ψ mixes contemporaneous and lagged responses whenever f is not a delta function. Appendix B indicates some transitory persistence. The comparison with "six-month MPCs" from natural experiments (Section 5) should be tempered or formalized, for example by simulating ψ for known impulse responses f and g.

2. **Permanent MPX well below one.** The permanent MPX is 0.57 for the top liquid quintile and roughly 0.8 for the bottom quintile. The authors note that this is hard to square with theory. Alternative explanations should be investigated:
   - pension saving that responds proportionally to income;
   - consumption responding gradually to permanent shocks;
   - level-versus-log specification, since a permanent MPX below one is natural if C/Y < 1;
   - misclassification of persistent-but-not-permanent shocks.

   Under the level specification, φ ≈ C/Y is the natural benchmark. It would help to report φ relative to each group's average C/Y.

3. **Normalization using future income.** Income and expenditure are normalized by household mean income over the whole period (Section 4.1), which includes the realization of future permanent shocks. Please verify that normalizing by pre-period income does not change the results.

4. **Trimming and selection.** The paper trims the top and bottom 1% of residual income changes and drops observations with negative imputed expenditure (about 3%). Both may remove precisely the large shocks and transfer episodes that matter. The authors state that the income variances are "highly sensitive to our treatment of outliers" (Section 5), so the MPX robustness in Appendix J deserves more prominence.

5. **Durables (Section 7.2, Appendix G).**
   - The nondurable proxy subtracts ΔCarValue/0.421. A change in the value of the car stock includes depreciation and is not a purchase measure.
   - The 0.421 scaling assumes a constant car share of durables across households and across responses.
   - Neither assumption makes the resulting error "classical," and if non-car durables respond to income shocks the error is correlated with income.
   - The text says "nondurable goods make up 10% of spending," which presumably means durables.
   - Appendix G reports a top-quintile MPX of 0.25 falling to 0.17, while Section 5 reports 0.23.

6. **Time-varying risk.** Appendix I examines time-varying income variance only. Given the Danish housing bust during the sample, time variation in MPXs themselves, for example through tightening credit constraints, deserves discussion, along with a split-sample estimate (2003–2009 versus 2009–2015) if feasible.

7. **Asymmetry.** Footnote 10 notes that the estimates average positive and negative shocks. For monetary tightening, the relevant response is to negative cash-flow shocks for debtors. Splitting by the sign of the income change, even crudely, would be informative.

---

## 5. Minor Comments and Presentation

- **Equation 2 and Appendix A.** The lower-window permanent term is written ∫(s − (T − 2))dP_s; it should be (s − (T − N − 1)) for the stated variance of 1/3. Several integrals use dQ_t where dQ_s is intended.
- **Section 3.2.2.** The consumption equation reads c_t = φP_s; this should be φP_t.
- **Footnote 18.** "Sargen-Hansen" should be "Sargan–Hansen."
- **Section 6.3.** "…but will hold during a banking crisis" should read "will not hold."
- **References.**
  - The authors of "The Wealthy Hand-to-Mouth" are Kaplan, Violante, and Weidner (2014); the citation order is incorrect throughout.
  - "Manovskii and Hryshko (2017)" in fn. 2 should be checked against the reference list.
  - "Moffitt" is misspelled in the text.
- **Figure I.** The label "Solow model" for a constant-spending-share rule is unusual; "Keynesian consumption function" or "rule-of-thumb" would be clearer.
- **Figures VI–VIII.**
  - Report the number of households per group.
  - State whether the confidence intervals account for the estimated residualization step.
- **Section 3.3.** Clarify the six-month-MPX heuristic in the presence of time aggregation of consumption.
- **Group sizes.** The introduction refers to a "smaller group" of wealthy households, but URE groups are deciles by construction. Clarify what "smaller" refers to, for example the share of aggregate exposure.
- **Labeling.** Consistently distinguish MPX (total expenditure) from MPC (nondurables), particularly in the abstract and conclusion.
- **Intra-household insurance (Appendix L).** Spouse-shock MPXs are lower than head-shock MPXs. This is interesting and could be briefly discussed in the main text, because it bears on which income shocks are relevant for the earnings-heterogeneity channel.

---

## 6. Recommendation

This paper has an important methodological insight, exceptional data, and a policy-relevant application. In its current form, however, the central quantitative claims, especially E_R = −0.26 and its comparison with intertemporal substitution, are not yet sufficiently secured. The most important revisions are:
- predetermined sorting variables, with URE constructed without imputed expenditure;
- a direct treatment of mechanical timing covariance in imputed expenditure;
- resolving the discrepancy between Table F.1 and the headline ψ;
- direct validation of the MPX out of interest-payment changes using Danish mortgage resets;
- transparent handling, with sensitivity analysis, of excluded households and out-of-sample MPX assumptions in the aggregation.

I would be glad to see a revised version.