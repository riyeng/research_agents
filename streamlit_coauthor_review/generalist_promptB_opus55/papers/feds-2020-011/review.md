# Referee Report

**Manuscript:** "Evaluating the Success of President Johnson's War on Poverty: Revisiting the Historical Record Using a Full-Income Poverty Measure" (Burkhauser, Corinth, Elwell, and Larrimore; FEDS 2020-011)

---

## 1. Summary

The paper asks how much absolute poverty has declined since 1963 when measured against the standard implicit in President Johnson's declaration of the War on Poverty. The authors argue that such an evaluation must meet three conditions:

1. Reproduce the roughly 20 percent baseline poverty rate in 1963.
2. Hold thresholds fixed in real terms.
3. Count the full set of post-tax, post-transfer resources, including in-kind benefits.

They argue that no existing measure satisfies all three (Section 2; Table 2). They then construct a "Full-income Poverty Measure" (FPM) from CPS-ASEC data, 1963–2017, with these features:

- the household as sharing unit;
- a square-root equivalence scale;
- federal income and payroll taxes and credits via TAXSIM;
- the market value of SNAP, school lunch, and housing assistance;
- the market value of Medicare, Medicaid, and employer-provided health insurance (ESI);
- thresholds chosen so that 19.5 percent of persons are poor in 1963, then indexed by the PCE price index.

Components unavailable in the CPS before income year 1979 are imputed (Appendix A).

**Headline finding.** FPM poverty falls from 19.5 percent in 1963 to 2.3 percent in 2017, compared with 12.3 percent under the Official Poverty Measure (OPM).

**Supporting analyses.**
- A sequential crosswalk (Figures 3–5) and one-at-a-time sensitivity table (Table 1) attribute the gap to the sharing unit, taxes, non-health in-kind transfers, health insurance, and the price index.
- Re-anchoring the FPM, an Absolute-SPM, and the Consumption Poverty Measure (CPM) to 1980 under a common deflator yields broadly similar post-1980 trends (Figures 7–8).
- Anchoring the FPM to the 2017 OPM rate implies 66.2 percent poverty in 1963 (Figure 10).

The authors conclude that, by Johnson's standards, the War on Poverty was "largely successful."

## 2. Overall Assessment

The paper addresses a question of real policy salience. It is transparent in many respects, and it contains several genuinely useful elements:

- the crosswalk exercise;
- the explicit "anchor-to-rate" convention that prevents a broader income definition from mechanically lowering poverty (footnote 13);
- the harmonized comparison with the Absolute-SPM and CPM in Section 5.

Constructing a consistent 1963–2017 full-income series from the CPS-ASEC is a non-trivial data contribution.

However, the paper's central quantitative claim rests heavily on choices that are presented as following directly from "Johnson's standard" but are in fact substantive and contestable. The most important are:

- valuing health insurance at insurer cost;
- the household sharing unit with full pooling;
- the PCE deflator;
- the pre-1979 imputations.

As currently framed, the paper also conflates three distinct things:

- a measurement exercise (how much absolute full-income poverty fell);
- an evaluation exercise (whether the War on Poverty succeeded, which implies a causal counterfactual);
- a normative argument about how poverty ought to be measured going forward.

I believe the paper can make a valuable contribution, but it requires a major revision. That revision should substantially strengthen the treatment of health insurance, quantify uncertainty from the imputations, separate growth from policy, and moderate the interpretive claims.

## 3. The Conceptual Framework (Section 2)

**3.1 What is "Johnson's standard"?**
The paper's first condition is that the 1963 rate equals 19.5 percent. Yet the CEA (1964) standard, as documented on pp. 6–7 and footnote 3, was a dollar threshold: $3,000 for families and $1,500 for unrelated individuals in cash income. The 20 percent figure was the consequence of that threshold, not an independent target.

Re-anchoring to the rate under a different income concept, sharing unit, and equivalence scale changes both the dollar standard and the identity of the poor (as footnote 11 acknowledges). The authors cite CEA's remark that a full-income threshold "would be somewhat higher" (footnote 2) as support. That remark, however, is equally consistent with other ways of translating the standard. For example, one could hold the cash-equivalent threshold fixed and add only the full-income components the CEA explicitly had in mind.

I would ask the authors to:
- present their approach as one defensible operationalization rather than *the* measure consistent with Johnson's terms;
- show at least one alternative, such as a dollar-anchored version in which 1963 thresholds are the OPM thresholds converted to full-income equivalents using only components existing in 1963.

The framing that no other measure "is capable of accurately evaluating" the War on Poverty (p. 2) is too strong given this latitude.

**3.2 Measurement versus evaluation.**
The title and conclusions speak of "evaluating the success" of the War on Poverty. The paper, however, provides no counterfactual. Figure 9 and pp. 33–34 emphasize that median full income rose 148 percent, so much of the decline in absolute poverty plausibly reflects economic growth rather than War-on-Poverty programs. Some included components are also not anti-poverty programs in any meaningful sense:
- ESI;
- Medicare for all elderly regardless of income;
- Social Security.

A minimal step would be to report a "market income plus ESI" (pre-government) full-income poverty series under the same anchor and deflator. This would let readers see how much of the decline is attributable to taxes and transfers versus market growth. The pre-/post-transfer gap is not a causal effect either (behavioral responses), but it would be far more informative than the current framing. Absent this, I would recommend retitling and reframing as a measurement paper on absolute full-income poverty.

**3.3 The goal of the War on Poverty.**
The Johnson quote on p. 2 refers to those "on whom the gates of opportunity have been closed." This suggests objectives such as opportunity and mobility that go beyond a static resource threshold. This does not invalidate the exercise, but the conclusion that the War was "largely successful" should be explicitly scoped to the income-threshold dimension.

## 4. Measurement Issues

**4.1 Health insurance valuation (the most important issue).**
Health insurance is the largest single driver of the result:
- In Figure 4, including it moves the 2017 rate from 6.9 to 3.3 percent under CPI-U.
- In Table 1, excluding it raises the preferred estimate from 2.3 to 4.6 percent.

I have several concerns.

*(a) Mechanical exit from poverty for public-insurance enrollees.* Public insurance is valued at average insurer cost by risk class and state, and dual eligibles receive the sum of Medicare and Medicaid values (footnote 9). The 2017 FPM threshold for a single person is $9,269 (Figure 9 note). It seems likely that the imputed Medicare value alone, and in many states the Medicaid value for aged or disabled adults, exceeds this threshold. If so, essentially every elderly or disabled enrollee is non-poor by construction, regardless of cash or food resources.

The authors should report:
- the average assigned values by risk class relative to the threshold;
- the share of persons classified non-poor whose non-health full income falls below the threshold;
- FPM poverty rates by age group (children, working-age, elderly), with and without health insurance.

This decomposition is essential for readers to judge the result.

*(b) Cost is not value to the recipient.* Footnote 8 cites Finkelstein, Hendren, and Luttmer (2015), who find that only 20–40 percent of Medicaid's value accrues to recipients. Rather than adjusting, the authors present results with and without health insurance. A more informative approach would include intermediate valuations:
- a fraction of cost, such as 0.2–0.4 for Medicaid;
- a "fungible value" approach that counts health benefits only to the extent they free up resources for other needs (the Census Bureau's historical fungible-value concept is referenced in the references, Census 2015, so the authors are aware of it);
- the Meyer–Sullivan cap at one-third of expenditures (footnote 16).

The paper should explain why full market value is preferred for a poverty measure, which is a measure of capacity to meet basic needs. The Canberra Group citation (p. 7) supports including in-kind benefits in principle but does not settle their valuation.

*(c) Relative price change in medical care.* Thresholds are indexed by PCE, but health insurance values grow with per-enrollee spending. Pre-1979, values are scaled by NHEA per-recipient spending or the medical CPI (Appendix A, pp. 48–51). Because real per-enrollee health spending grew enormously over 1963–2017, a household with unchanged coverage and unchanged real cash income is recorded as moving up the distribution. Some of this reflects genuine quality and quantity improvements, but some reflects price increases and possibly inefficiency. The paper should discuss this explicitly and consider a sensitivity analysis that deflates health insurance values by a medical-specific index.

*(d) Asymmetric treatment of medical needs.* The paper criticizes the SPM's deduction of medical out-of-pocket (MOOP) spending (p. 24). Yet the FPM adds the cost of insurance without any recognition that medical needs and spending, including out-of-pocket spending, are part of what a fixed real threshold should cover. A 1963 uninsured elderly person paying medical bills from cash income is treated as having the same resources as one with identical cash income who did not face those bills. The authors need not adopt the SPM approach, but they should discuss this asymmetry.

*(e) Uncompensated care.* Footnote 8 notes that the availability of uncompensated care may have changed (e.g., EMTALA 1986) and that its omission biases the trend in an uncertain direction. This deserves more than a footnote given the stakes.

**4.2 Household sharing unit.**
Moving from family to household changes the 2017 rate from 3.9 to 2.3 percent (Table 1) and from 12.5 to 10.7 percent in the crosswalk (Figure 4). Full pooling across all household members, including roommates, boarders, and unrelated adults, combined with the strong economies of scale implied by the square-root scale, is a strong assumption.

The cited justification (cohabitation, Fry and Cohn 2011) supports including cohabiting partners. That is essentially what the SPM and CPM already do (Table 2); it does not support pooling across all unrelated household members. I suggest:
- a specification that uses the SPM-type unit (family plus cohabiting partners and their children) within the FPM;
- documentation of how the prevalence of multi-unit households changed over 1963–2017 in the CPS, since this determines whether the choice affects the trend or only the level.

**4.3 Price index.**
The case for PCE over CPI-U is reasonable and widely shared, and the paper usefully shows the full range (Figure 1; Table 1). Two points nonetheless deserve attention.

- **Scope and weights, not just formula.** The CPI–PCE gap reflects differences in scope and weights, most notably PCE's large weight on third-party-paid medical care, as well as formula differences. Whether a PCE basket is appropriate for the consumption of low-income households should be discussed. Using an index with a large medical weight to deflate thresholds while also adding the cost of health insurance to resources interacts with the issue in 4.1(c).
- **"Consistency over time."** The statement that PCE is "consistent over time" (p. 13) should be qualified or supported.

**4.4 Taxes.**
Only federal income and payroll taxes are subtracted (p. 11). Omitting state and local income, sales, and property taxes may matter at the bottom of the distribution and over time. Please discuss, and clarify the treatment of the employer share of payroll taxes relative to the inclusion of employer-paid ESI.

## 5. Data and Imputation (Appendix A)

The 1963–1978 portion of the series, including the anchor year and the most dramatic decline (19.5 to 7.0 percent by 1973; p. 15), relies entirely on imputations of ESI, Medicare, Medicaid, SNAP, school lunch, and housing subsidies, calibrated to 1979 models and administrative totals. This is ambitious and carefully described. However:

**5.1 Uncertainty is not quantified.** The paper reports no standard errors or imputation-based uncertainty for any estimate. At minimum, the authors should provide:
- sampling confidence intervals for key years (1963, 1973, 1979, 2017) and for the differences discussed in Table 1;
- multiple-imputation or bootstrap intervals reflecting the stochastic assignment of receipt;
- sensitivity of the 1963 threshold to alternative ESI imputations.

The ESI number-covered estimate relies on deflating 1979 per-recipient spending by the medical CPI, which the authors acknowledge has no strong justification (p. 50). The 1963 threshold depends directly on imputed ESI, school lunch, and housing values, so these assumptions propagate into the entire series.

**5.2 Seam at 1979.** The switch from imputed to reported in-kind data occurs exactly at income year 1979, the year the FPM reaches 4.8 percent (p. 15). Please show a diagnostic for discontinuities. One option is to apply the imputation procedure to 1979–1981 data and compare it with reported values.

**5.3 Divergence from the CPM before 1980.** Figure 7 shows the harmonized FPM falling much faster than the harmonized CPM before 1980, "especially from the early 1960s through 1972" (p. 30). This is precisely the imputation period. The authors treat post-1980 agreement as validation but do not engage with the pre-1980 disagreement. It could reflect imputation error, CEX limitations, or genuine income–consumption differences. It deserves direct discussion, because the early decline is central to the narrative.

**5.4 Specific imputation choices.**
- *Medicaid.* Medicaid is assigned to all members of AFDC/SSI families except adults not covered by those programs (p. 48). SSI did not exist before 1974, and the CPS cannot distinguish which adults were AFDC-covered. Please clarify how assistance programs before 1974 (OAA, AB, APTD) are handled. Also clarify the treatment of medically needy coverage, which states adopted differently.
- *Food stamps and school lunch.* Values are trimmed to the 5th–95th percentiles of 1979 values and then scaled to administrative totals (p. 53). Holding the 1979 benefit structure fixed across a period of major program changes (e.g., elimination of the purchase requirement in 1977) may misallocate benefits across the income distribution, which is exactly where it matters for poverty.
- *Underreporting adjustments.* Administrative totals are scaled by the 1979 CPS-to-administrative ratio, preserving 1979 underreporting rates in earlier years. Please justify this, since the paper elsewhere emphasizes that underreporting has trended (pp. 12–13).

**5.5 Underreporting and the very bottom tail.** At a 2.3 percent poverty rate, measured poverty depends heavily on the extreme lower tail, where several problems concentrate:
- misreporting;
- hot-deck imputation;
- zero or negative self-employment income;
- transitory income shocks.

The authors suggest that underreporting implies 2.3 percent is "somewhat overstated" (p. 29). That is plausible, but the composition of the residual poor is not described. I recommend reporting:
- the demographic composition of the remaining 2.3 percent;
- the share with zero or negative market income or with imputed income;
- the share with high reported assets or consumption proxies.

Reporting rates at 125 and 150 percent of the threshold would also indicate how sensitive the headline is to small changes in threshold level when the measure sits in the far tail.

## 6. Comparison with Alternative Measures (Sections 4–5)

The harmonized comparison is one of the paper's most useful contributions. It shows that the anchor year, the deflator, and health insurance account for most of the differences from the Absolute-SPM and the CPM. A few points:

- **Reversed deflator ranking (p. 28–29).** The text states that "the CPI-U-RS has a slower rate of inflation than the PCE and the Meyer-Sullivan adjusted CPI-U-RS has a faster rate of inflation." This is reversed relative to Figure 1, where the 2017 index values are CPI-U-RS 7.1, PCE 6.2, and Meyer–Sullivan 4.5. Please correct.
- **No inference in Figures 7–8.** It would be helpful to report confidence bands, or at least note sampling error, before characterizing gaps such as 8.2 versus 8.8 percent as "almost identical."
- **Health-insurance-inclusive CPM.** Meyer and Sullivan (2012b) also present a CPM including capped health insurance (footnote 16). A comparison with that variant would directly speak to concern 4.1.
- **Characterization of the SPM.** The SPM was never designed as an absolute measure, which the authors acknowledge (p. 35). Language describing the NAS panel as "arbitrarily increasing the initial poverty thresholds" (p. 34) is more rhetorical than analytical. The authors themselves concede that their own anchoring is "scientifically arbitrary" (abstract). A more even-handed tone would strengthen the paper's credibility; the selective use of the Cogan dissent contributes to the impression of advocacy.

## 7. Interpretation and Further Analyses

- **Figure 10.** The figure (66.2 percent poverty in 1963 under a 2017 OPM-rate anchor) is a useful complement and arguably more informative than the headline for current policy. Please report the implied dollar threshold and the same decomposition by component.
- **Dollar thresholds.** Report thresholds in dollars for representative household types and years throughout, not only the single-person value. For example, the implied full-income threshold for a family of four in 2017 is about $18,500 including the market value of health insurance. Readers should be able to compare this directly with OPM and SPM thresholds and with typical Medicaid and SNAP values.
- **1980–1983 increase.** The explanation (recession plus benefits not keeping up with inflation; p. 15–16) is plausible but asserted. A component decomposition of changes in the poverty gap over sub-periods would add substance.
- **Ordering of the crosswalk.** The paper acknowledges that ordering matters (p. 19). A Shapley-type decomposition averaging over orderings would provide a more defensible attribution than a single sequence plus one-at-a-time deviations.

## 8. Presentation and Minor Points

- **Abstract:** "President's Johnson's" should read "President Johnson's."
- **p. 32:** "President Johnson scientifically arbitrary" is missing the possessive.
- **Figure 3 legend:** "Offical" should read "Official."
- **Footnote 9:** "from 1979 and 2014" should read "between 1979 and 2014."
- **Citations:**
  - Meyer and Sullivan (2013a) and (2012b) are used somewhat interchangeably; please harmonize.
  - Meyer and Sullivan (2003) is listed as "The Journal of Human Services"; it should be the *Journal of Human Resources*.
  - Finkelstein, Hendren, and Luttmer (2015) is listed twice.
  - The Fisher (1994) title has "Hunder" for "Hunter."
  - The Fisher (2008) title has "Orshanky" for "Orshansky."
  - Wimer et al. 2016 versus 2017 sources should be clarified in Figure 6.
- **Appendix B notation:**
  - The expression for the unadjusted base-year threshold uses A_{r,t} where A_{r,0} appears intended.
  - The inflation-updating equation uses T_{f,h,r,0} on the right-hand side where the geographically unadjusted T_{f,h,0} appears intended.
  - Please check the subscripts throughout.
- **p. 16, $1,531 coincidence:** It is unclear whether the "exact" equality between the square-root-scale single-person threshold and the OPM weighted average reflects a coincidence or the calibration. Please clarify.
- **Table 1 note:** The note says all measures use post-tax income "except where noted"; row [6] should be explicitly flagged.
- **Figure 9:** The figure is effective. Also consider showing the 2017 distribution of non-health full income, to make visible how much of the rightward shift at the bottom is health insurance.
- **Sample definitions:** Please state the CPS-ASEC survey and income-year conventions explicitly (the 1963 income year corresponds to the March 1964 survey) and how persons in group quarters are treated.

## 9. Recommendation

**Major revision.** The data construction is valuable and the question is important. However, the headline number is driven substantially by the market-value treatment of health insurance and the full-household pooling assumption. Neither follows from Johnson's standard, and both require stronger justification and sensitivity analysis.

The essential revisions are:

1. Decompose FPM poverty by age group and by health versus non-health resources, and add intermediate health-insurance valuations.
2. Quantify sampling and imputation uncertainty, and investigate the 1979 seam and the pre-1980 divergence from the CPM.
3. Separate market-driven from policy-driven poverty reduction, or reframe the paper as measurement rather than evaluation.
4. Present the 1963 rate anchor as one operationalization among several, ideally alongside a dollar-anchored alternative.
5. Correct the factual and notational errors noted above.

With these changes, the paper would make a credible and useful contribution to the literature on long-run absolute poverty measurement in the United States.