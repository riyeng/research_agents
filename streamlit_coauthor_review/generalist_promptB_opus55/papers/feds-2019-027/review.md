# Referee Report

**Manuscript:** "The Marginal Effect of Government Mortgage Guarantees on Homeownership" (Grundl and Kim, FEDS 2019-027)

---

## 1. Summary

The paper asks whether expanding government mortgage guarantees (GSE and FHA) increases homeownership.

**Identification.** The design exploits county-level changes in conforming loan limits (CLLs):
- the 2008 increases (ESA/ARRA), and
- the partial 2011 reductions (expiration of the ESA limits).

**Sample.** Pairs of adjacent zip codes straddling county borders whose CLL changes differed by at least $50,000, restricted to houses with adjusted 2006 assessed values between $500,000 and $1,000,000.

**Treatment.** Treatment intensity $T_i$ (eq. 1) is the change in the share of a house's pre-period adjusted assessed value that can be financed with a conforming loan at 80% LTV.

**Outcomes and specification.** Using CoreLogic deeds and tax records, the authors estimate house-quarter difference-in-differences and event-study regressions (eqs. 2–3). Controls are zip fixed effects, value-bin × quarter effects, and border × quarter effects. There are two outcomes:
- the imputed government-guaranteed loan amount, conditional on a sale; and
- a homeownership "transition" variable equal to +1 / –1 / 0 (eq. 4).

**Findings.**
- The 2008 increase raised guaranteed amounts by roughly $57,000 per sale for the average high-CLL house, about 35% of the pre-period mean (Table 2). The 2011 reduction lowered them by about $10,000.
- There is no robust effect on homeownership transitions (Table 4, Figure 7). This holds across alternative treatment definitions (FHA limits, 90% LTV; Figures 11–14) and heterogeneity by zip-level loan-to-income ratio (Tables 5–6).
- Effects on sales are small (Table 7).

**Conclusion drawn.** CLLs could be lowered toward pre-2008 levels with at most modest effects on homeownership. The recent nationwide CLL increases are unlikely to raise homeownership.

---

## 2. Overall Assessment

**Strengths.**
- The question is first-order for housing finance policy, and credible micro evidence on it is scarce.
- Property-level data allow tracking tenure status on both sides of a transaction and include cash sales. This is a real advantage over mortgage-level datasets.
- The border-pair design with border × quarter effects is a sensible way to handle the fact that CLL changes are a function of county median prices.
- Using both an expansion (2008) and a contraction (2011) of the CLLs is attractive.
- The paper is short, clearly motivated, and candid about some limitations (Section 5.2).

**Weaknesses.** The paper's central contribution is a null result, but the manuscript does not yet do the work needed to make a null informative. In particular, it does not:
- translate the homeownership estimates into a precisely bounded, policy-relevant elasticity (e.g., homeowners per dollar of guarantees, with confidence intervals);
- show that the design has power to detect plausible effects; or
- address several measurement and design features that could attenuate the homeownership estimate toward zero, while mechanically inflating the guarantee estimate.

Inference also appears clustered at too fine a level given where treatment varies. Finally, the policy conclusions in the Introduction, Section 5.1, and the Conclusion extrapolate considerably beyond the identified effect, which comes from high-cost border areas, $500k–$1M homes, and the 2008–2014 crisis and recovery.

I view the paper as promising but in need of a major revision.

---

## 3. Major Comments

### 3.1 The null needs to be quantified: report the implied elasticity and what can be ruled out

The Introduction (p. 4) states that "the effect of government guarantees on homeownership can then be obtained by combining both estimates," but this combination is never carried out. As written, readers are left comparing a large, significant effect on one outcome with an insignificant effect on another. The two outcomes are measured in different units and on different samples:
- guarantees are measured per sale (N = 64,744);
- transitions are measured per house-quarter (N ≈ 9.9 million).

What the paper needs:
- **A scaled ratio.** The policy-relevant parameter is something like the change in owner-occupied units per $1 million (or per $1 billion) of additional guarantees. It could be obtained as a ratio estimator or by 2SLS with guarantees instrumented by Post × $T_i$, after putting both outcomes on a common per-house-quarter basis (guarantees per sale × sale probability). Please report this with a confidence interval (delta method or bootstrap, clustered appropriately).
- **An upper bound on cumulative effects.** Report the upper bound of the 95% (or 90%) CI for the cumulative three-year effect on the homeownership rate. Express it in an interpretable metric, for example:
  - percentage points of homeownership in treated zip codes; and
  - additional owner-occupants per 100 sales, or per 100 newly eligible jumbo-conforming loans.

  A back-of-the-envelope illustrates why this matters. Table 4, col. 2 gives –0.018 pp per quarter (SE 0.013), so the upper 95% bound is roughly +0.007 pp per quarter. Over 12 post quarters this is roughly 0.09 pp. Against a quarterly sale probability of about 2.1% (Table 1), this corresponds to on the order of a few net new owner-occupants per 1,000 sales. That seems informative, but the authors should do this carefully and benchmark it against an ex ante plausible effect.
- **A plausible benchmark.** One candidate starts from the 39% first-time-buyer share among jumbo-conforming loans, combined with the share of such purchases plausibly induced by eligibility and the share of sellers exiting ownership. Without such a benchmark, "no robust effect" cannot be distinguished from "imprecise."
- **Consistent scaling.** All reported magnitudes are scaled by the average $T$ in the high-CLL group (0.157). The identifying contrast is between sides of a border with average $T$ of 0.157 versus 0.064. Scaling by $T_{high}$ therefore extrapolates linearly to a counterfactual with no treatment. Please also report effects scaled by $\Delta T \approx 0.093$, or justify the linearity.
- **Reconciling the guarantee estimates.** The raw divergence in Figure 5b is about $20,000. Even rescaled to the observed $\Delta T$, the regression estimate is closer to $34,000. Please explain the gap.

### 3.2 Measurement of homeownership: house-level tenure in a value-restricted segment may miss the relevant margin

The outcome is net tenure conversion of the specific houses in the $500k–$1M segment. The policy-relevant object is household-level homeownership. These can diverge substantially, and the gap is likely to bias toward zero:

- **Chains and trading up.** Suppose a renter buys a house from an owner-occupant who uses a newly eligible jumbo-conforming loan to trade up within the sample. The household-level gain appears elsewhere: in houses below $500k, outside the border zip codes, or in new construction. The coded transition for the treated house is 0. The paper's own statistic (39% first-time buyers among jumbo-conforming purchase loans) says nothing about whether sellers left ownership. The prevalence of owner-to-owner transactions in this segment suggests the house-level measure could miss most of the action. At a minimum, examine outcomes for houses below $500k in the treated zip codes. Figure 9 is used to show no guarantee response there, but tenure transitions for that segment are not shown.
- **New construction.** $T_i$ requires a 2006 (or 2010) assessed value, so newly built units are excluded. If CLL increases affected construction, consistent with the Anenberg et al. (2016) channel, this margin is missed.
- **Tenure changes without a sale.** Owner-occupancy status is initialized from the tax file and updated only at sales. Owner-occupants who move out and rent their homes, a large phenomenon in 2008–2012, are therefore never recorded. If CLL changes affected the ability to sell versus rent out, this matters. Please describe whether and how frequently the tax-file owner-occupancy flag is refreshed, and consider using it directly as an outcome.
- **Measurement error in the owner-occupancy flag.** The flag is constructed by matching mailing and property addresses (fn. 17). Misclassification at either end of a transaction adds noise. Validation would help, for example against HMDA occupancy for financed purchases, or ACS tract-level tenure.
- **Endogenous sample exclusion.** Houses that went through foreclosure are dropped (Section 3.1). Foreclosure is a key channel through which homeownership was lost in this period, and CLL increases plausibly affected default and refinancing opportunities. Dropping these houses conditions on a post-treatment outcome. Please show results including them, with REO and foreclosure transfers coded appropriately.
- **Units.** Figure 5c, Figure 7, and Table 4 appear to use inconsistent units. Figure 7's axis is labeled "pp" but ranges over ±0.0015, while Table 4 coefficients are around 0.02 "pp." Please reconcile so readers can assess magnitudes.

### 3.3 The government guarantee measure is imputed and partly mechanical

In CoreLogic, a loan is coded as guaranteed if it is a fixed-rate mortgage below the CLL (Section 4.2). Raising the CLL therefore mechanically reclassifies all FRMs between the old and new limits as "guaranteed," whether or not they were actually sold to the GSEs or insured by the FHA.

- The 91.4% validation figure is an unconditional average. The relevant statistic is the share actually guaranteed among loans in the jumbo-conforming range in 2008–2011, by period, for both FRMs and ARMs. Given the dysfunctional private jumbo market, this share may well be high, but it should be shown.
- The authors state that McDash-based estimates are "similar" but do not report them. Since McDash observes actual guarantee status, these estimates should appear in the paper (at least in an appendix), alongside the CoreLogic estimates. McDash coverage limitations should also be discussed.
- Several further points need clarification:
  - whether LTV and mortgage-insurance requirements are imposed;
  - how piggyback or second-lien structures are handled, given bunching at the limit (DeFusco and Paciorek, 2017);
  - whether cash purchases (GovAmt = 0) are included in the 64,744 observations.

  A rough count suggests the sample of sales should be larger. Roughly 571k houses × 2.1% × 16 quarters gives about 190k sales, so 64,744 appears to be a subset (perhaps mortgage-financed only?).
- Columns (1) and (2) of Table 2, and of Table 5, are identical to the decimal for every coefficient and SE, despite adding border × quarter fixed effects. This is surprising, especially since Table 4 changes materially, including a sign flip in the reduction sample. Please verify.

### 3.4 Inference: clustering level

Standard errors are clustered at the zip code level. However, the CLL is set at the county level, and the identifying variation is county-level CLL differences within border pairs. Residuals are likely correlated within counties: assessment practices, county-level foreclosure policies, and local labor markets.

Please cluster at the county level, or two-way by county and border pair, and report the number of clusters. Also consider:
- wild-cluster bootstrap inference if counties are few; and
- randomization or permutation inference that reassigns CLL changes across border pairs.

This matters for the guarantee results. It matters even more for the paper's claim that homeownership effects are bounded near zero, since wider intervals make the null less informative.

### 3.5 Validity of the border design and alternative explanations

The pre-period balance in Table 1 is encouraging. Several threats nonetheless deserve more attention.

- **Spillovers across the border (SUTVA).** Adjacent zip codes are close substitutes. Higher CLLs on one side may pull buyers, including would-be first-time buyers, from the other side. This inflates the guarantee contrast. For homeownership, the direction is ambiguous: displacement nets out in the difference, and the relative estimate does not identify the aggregate effect. Possible diagnostics:
  - compare inner versus outer rings of zip codes, or vary distance to the border;
  - test whether control-side outcomes deviate from non-border low-CLL areas.

  The current limitations section discusses general equilibrium at the national level but not treatment–control spillovers.
- **County-level confounds.** High-cost status is determined by county median prices. Counties with higher medians may have experienced different boom–bust dynamics, unemployment paths, and foreclosure-related policy responses. Border × quarter effects absorb shocks common to the pair but not county-specific shocks. Please show event studies for house prices (e.g., repeat sales), foreclosure starts, and local employment, as placebo outcomes.
- **Measurement of $T_i$.** House values are rescaled by the county-specific median ratio of sale price to assessed value. This rescaling factor differs discontinuously at the county line, exactly where treatment changes. Errors in this adjustment generate measurement error in $V_i$ and in bin assignment that is correlated with treatment. Robustness checks would help:
  - using a hedonic or repeat-sales imputed value; or
  - using only houses with a recent pre-period transaction price.
- **Pre-period coefficients.** The level coefficient on $T_i$ is large and significant for guarantees (–32.9 in Table 2). For homeownership in the reduction sample it is significant and of the opposite sign to the treatment effect in col. 3 (Table 4), and the sign of Post × $T$ flips with border × quarter effects. This instability warrants discussion. Please also report formal joint pre-trend tests for the event studies in Figures 6 and 7.
- **Price capitalization.** The authors invoke price capitalization (Adelino et al., 2012; Kung, 2014) as a mechanism explaining the null (fn. 10, fn. 28). This is testable in their data and should be tested. If prices rose on the high-CLL side, that is direct evidence on incidence and strengthens the paper's interpretation. If they did not, the explanation should be dropped.

### 3.6 Heterogeneity analysis

Zip-level LTI from HMDA is an imperfect proxy for credit constraints. In high-cost areas it largely reflects price-to-income ratios and is itself an equilibrium outcome. More direct proxies for the population of marginal owners would be more convincing:
- the pre-period renter share or share of investor-owned units;
- the first-time-buyer share;
- median income or credit scores (e.g., from HMDA or McDash);
- the jumbo-conforming share of pre-period originations.

Please also report the implied marginal effects at the 10th and 90th LTI percentiles with confidence intervals, rather than raw interaction coefficients, which are hard to read given the large offsetting main effects in Table 5. Note also that Post × LTI is significant in Table 6, col. 1, which merits comment.

### 3.7 External validity and policy conclusions

The identified effect is local in four respects: it comes from high-cost border regions, houses worth $500k–$1M, a period when the private jumbo market had collapsed and households were pessimistic about prices, and a temporary policy whose expiration was anticipated.

Several policy statements go further than the evidence supports:
- **Recent increases.** The 2017–2019 nationwide increases (Section 5.1) moved the baseline limit from $417k to $484k. That affects a different and likely more credit-constrained segment: homes around $520k–$600k in moderate-cost areas.
- **The feedback loop.** The "positive feedback loop" argument is speculative. The paper does not estimate price effects, and the mapping from the FHFA house price index to the CLL is not analyzed.
- **Abstract and Conclusion.** The claims that guarantees "could be considerably reduced with modest effects" should be qualified to reflect the specific margin identified.
- **Anticipation.** The temporary nature of the ESA limits (with the HERA dip in December 2008–February 2009) may have muted extensive-margin home-purchase responses relative to a permanent change. This should be discussed.

I would encourage the authors to frame the contribution more precisely as evidence on the high end of the CLL schedule, which is itself policy-relevant.

---

## 4. Minor Comments

1. **p. 18, internal inconsistency.** Table 1 reports owner-occupancy shares of 0.837 (lower CLL) and 0.829 (higher CLL). The text reverses them ("83 percent ... small ... compared to 83.8 percent ... more").
2. **p. 18, sale probabilities.** The text gives sale probabilities of 0.8% and 0.7% per quarter, but Table 1 reports 0.022 and 0.021. Please reconcile, and clarify the period (quarter vs. year).
3. **p. 18, missing reason.** The text says homeownership exceeds the national rate "for two reasons" but gives only one.
4. **Observation counts.** Table 1 reports 570,983 houses, which over 16 quarters implies about 9.1 million house-quarters, versus 9,930,192 in Table 4. Please explain. Also explain the differing N between Tables 2 and 5 (41,752 vs. 37,156) and between Tables 4 and 6 for the reduction sample. Presumably these reflect missing LTI, which raises sample-comparability questions.
5. **Footnote 15.** "$729,000" should presumably be "$729,750."
6. **Figure captions.** The captions for Figures 7, 12, and 14 say "quarter fixed effects," while the text says border × quarter effects are included. Please make the captions consistent with the specification.
7. **Post indicator for 2008.** The definition of "Post" should be clarified given the December 2008–February 2009 HERA interlude. Consider showing results that drop or separately treat that window.
8. **Repetition.** The first-time-buyer statistic (39% vs. 42% vs. 32%) appears three times (pp. 4, 9, 32) with identical footnotes. Consolidate it once.
9. **Typos.**
   - "effects on government guarantees" (abstract);
   - "both the GSE CLLs were set" (p. 8);
   - "chaning" (p. 23);
   - "Congregational Budget Office" (p. 33);
   - "their they typically earn" (fn. 30);
   - "intentisity" (Figures 11, 12);
   - "such housing market stability" (p. 5).
10. **Tone.** The C.A.R. quotation is used twice, along with a footnote on realtors' incentives. This is somewhat polemical for an academic paper; a brief mention would suffice.
11. **Value bins.** The $100k value bins interact with $T_i$, which is nonlinear in $V$. Please show robustness to finer bins (e.g., $25k–$50k) or to a flexible function of $V$ interacted with quarter. This would ensure that residual within-bin variation in $V$ is not driving identification.
12. **Refinance-only restriction.** Section 5.1 suggests restricting guarantees to purchase loans. This is not evaluated in the paper and could be omitted or clearly labeled as conjecture.
13. **Upper end of the window.** Please report the share of sample houses in the $900k–$1M range that could realistically use a conforming loan at 80% LTV. This helps clarify how much of the sample is "treatable" at all.

---

## 5. Recommendation

**Major revision.**

The design and data have genuine merit, and a credibly bounded null on this question would be valuable. To get there, the authors need to:
- formally combine the two estimates into an interpretable elasticity with confidence bounds;
- demonstrate power against plausible effect sizes;
- address the house-level versus household-level homeownership measurement issue, including chains, new construction, non-sale tenure changes, and foreclosure exclusion;
- validate the imputed guarantee measure with McDash results;
- cluster at the level of treatment assignment;
- test the price-capitalization mechanism and placebo outcomes; and
- temper the policy conclusions to match the local nature of the identified effect.