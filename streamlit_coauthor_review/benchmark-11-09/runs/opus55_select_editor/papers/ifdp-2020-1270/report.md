# exp-12 review: COMPLETE

Run: 20261107_022604_b600e974bf
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

The paper's linked firm-trade data yield new and credible facts on the incidence of the 2018–19 import tariffs. They show that firms facing tariffed imports account for most U.S. export value and are concentrated among the largest firms. The paper also reports a timely relative association between import-tariff exposure and weaker export growth. The causal reading is not yet secured. The DiD rests on a single pre-year in which exposure already predicts faster growth, and it cannot separate tariffs from the 2019 cycle. The supply-chain attribution, including the '60% smaller' counterfactual, rests on an untested contrast between noisy coefficients with an ambiguous estimand. The aggregate and welfare language and the peak-quarter magnitudes overstate what relative estimates show. All of these are repairable with existing data: a longer pre-period and event study, date-varying exposure, cyclicality controls, formal tests and intervals, robustness to clustering and weighting, and recalibrated claims. With these, the paper could make a solid, bounded empirical contribution.

## Rationale

Basis of this assessment. The supplied manuscript text ends early in Section 3.2, around Eq. (5) and the start of the differenced equation. Every coefficient cited below for Tables 5–16 therefore comes from the reviewers' record, and I could not check those values against the excerpt. Statements that are visible in the excerpt were checked directly. These include the abstract's claims, the introduction's statements that the paper 'demonstrates that U.S. import tariffs restrained U.S. exports', that supply-chain accounting 'would likely increase the welfare costs', and that the export decline 'would have been 60% smaller'. They also include the Eq. (4) cost-measure definition and the count-share rationale.

Strengths and strongest contribution. All three reviewers agree on what the paper does well, and the excerpt supports them. The paper links confidential 2016 LFTTD–LBD data to tariff schedules. This yields incidence facts that public data cannot provide: the shares of importers, exporters, employment and export value touched by the 2018–19 tariffs, the concentration of incidence among the largest firms, and implied duties per worker by sector. The nested narrow ⊆ baseline ⊆ broad exposure design is transparent and well motivated. Fixing exposure on 2016 patterns sensibly limits concerns about anticipation and endogenous sorting. The estimating framework is demanding: country×time, HS6×calendar-quarter and section×time effects, plus a retaliation control. The strongest credible contribution is twofold. First, a set of new descriptive incidence facts. Second, a timely reduced-form finding that HS6 products whose exporters were more exposed to tariffed same-heading imports had relatively weaker export growth in 2018–19. A practical template for pairing lagged micro moments with current public trade data is a bounded additional contribution.

Soundness: central concerns.

(1) Identification of the causal DiD. This is covered by I000001 v2, I000008 and I000017, which are possible duplicates. All three originators maintained or narrowed the issue, and nobody rebutted the core. Identification rests on a single pre-year, 2017. In that year ITE has a significantly positive association with growth (+0.077). The post-only coefficient is −0.035*, and the pooled DiD of about −0.117 is approximately their difference. A large share of the headline is therefore the disappearance of a 2017 growth premium. The implicit counterfactual is that the premium would have persisted. No ITE-specific leads, no pre-2017 window and no placebo dates are offered. Footnote 25's pre-trend reassurance concerns a different exposure object. This additive check is approximate, because the post-only regression has a different fixed-effect structure. The qualitative point nonetheless stands across all three reviewers.

The debate narrowed the timing sub-claim. Early-2018 'pre-tariff' effects appear in Table 10 col. 3 but not under HS2 fixed effects in col. 4. There the effect rises from 2018Q4, which is broadly consistent with the tariff waves. Disagreement remains on whether the col. 4 path discriminates tariffs from the 2019 cycle. The Theorist points to a 2019Q1 dip. The Data Scientist notes that a 2019Q2–Q3 peak is not inconsistent with a phase-in, because the base quarters are untreated. I do not adjudicate this. Both sides agree that a time-invariant ITE cannot separate tariff timing from the 2019 manufacturing slowdown. The related concerns about confounding by product type (I000002) and thin-product composition of the comparison group (I000026) reinforce the identification concern. Neither was engaged in debate, and that silence is not evidence for or against them.

This concern is potentially serious. If the 2017 premium was cyclical, little more than the marginal post-only association remains. It is nonetheless testable with data the authors say exist, namely public monthly exports from 2016 and earlier, and with the current design. That is why it points toward meaningful repair rather than rejection.

(2) The supply-chain mechanism and the '60%' counterfactual. This is covered by I000003, I000009 v2 and I000018 v3, which converged. The 60% compares an insignificant residual coefficient (−0.052, se 0.039) with a significant baseline coefficient (−0.131, se 0.048). There is no equality test and no interval. A rough delta-method interval reported by a reviewer spans roughly 0% to over 100%. The estimand is also ambiguous. The figure is correct for the reassigned 0.10 exposure mass. Applied to the total fitted effect of exposure to any tariffed import, the reduction is about 21%. The Econometrician (A000013) cautioned that both figures are points in a wide, unreported set.

I000030 is related and adds a further point. The cross-measure gradient that is used to argue that 'tighter linkage matters more' appears to come from the pre-period coefficients, which rise with narrowness, while the post-only coefficients are not monotone. I000019 adds that foreign-demand or mirror channels are not separated from exporter-side input disruption. I000020 adds that the tariff-dose cost measure only partly corroborates the main result. The Theorist acknowledged the significant pooled ITE-Cost coefficient and lowered confidence. The paper itself concedes that it identifies only a reduced form. Together these concerns mean the supply-chain attribution in the title, abstract and introduction is asserted more than demonstrated.

(3) Scope and magnitude of the headline. I000005 and I000022, which are possible duplicates, argue that with country×time fixed effects the estimates are relative cross-product differences. They cannot support 'demonstrates that U.S. import tariffs restrained U.S. exports' or welfare claims; both phrases are visible in the excerpt. I000011 v2 notes that '2 pp' comes from the peak quarter (2019Q3) of the less saturated column. Pooled estimates imply roughly 1–1.2 pp, and the AVE varies widely across measures and retaliation elasticities. I000021 was narrowed after the baseline AVE row was reproduced. It is now a documentation and sign-convention problem, plus the point that the AVE is a 12-month-change equivalent and not a tariff level.

Soundness: supporting and local concerns. These do not threaten the central result.
- Clustering at HS6 while exposure is defined through HS4 headings (I000004, I000014, I000024).
- An unweighted, survivor-only log-change outcome that drops the exit margin the paper itself invokes (I000004, I000012 v2).
- A count-share exposure that includes wholesalers and re-exporters and is unvalidated for persistence (I000006, I000010).
- The ITE-Cost index mismatch: import source versus export destination (I000013). The mismatch is visible in the Eq. (4) wording.
- Documentation gaps on the export series, HS vintage and Table 4 versus Table 5 units (I000027 v2, I000028 v2, I000029).
- A functional-form extension (I000031).
- Numerous text–table inconsistencies (I000007, I000016, I000025). Several are visible in the excerpt. The introduction gives '43% of exports and 24% of exporters' while Section 2.4 gives 43% and 13%. The data period is stated as '2016 through June 2019' in one place and '2017 through 2019Q3' in another.

Procedural notes. No issues were retracted. Debate calls succeeded in both rounds for all personas. Several issues raised during debate (I000026, I000029, I000030) and the late I000031 received no engagement. They remain current but less tested.

Novelty. All reviewers converge on the following assessment. Empirical novelty is MEDIUM, driven mainly by the unique incidence facts and secondarily by a timely but fragile reduced form. Methodological novelty is LOW: the design is a shift-share-like continuous-exposure DiD that adapts existing offshoring definitions, and the 'novel methodological contribution' rests on an unvalidated persistence premise. Theoretical novelty is LOW: Appendix A is an accounting aggregation that implies Γ0 = 0, which the record reports Table 6 rejects (I000023). Policy novelty is MEDIUM: the results bear on taxing intermediates, but aggregate and welfare implications are unquantified.

Insight. Insight is MEDIUM. Framing import tariffs as a supply-chain shock to exports is illuminating, and the nested measures could discriminate which linkage margin matters. As executed, though, the discriminating variation is largely pre-period.

Repair scope. All three reviewers assess repair at level 2: substantial re-analysis within the existing data and design. This includes a longer pre-period and event study, wave- and date-varying exposure, cyclicality controls, formal tests for the decomposition, and recalibrated claims. No new design is needed.

Verdict. RESUBMIT. The descriptive contribution is credible. The causal estimate and the supply-chain attribution are not yet secured. The repairs are feasible within the same paper, and all three independent POST judgments concur.

## Author letter

Dear authors,

Thank you for a timely and policy-relevant paper. The reviewers agree that linking the 2016 LFTTD and LBD to the tariff schedules gives genuinely new facts. These include how much of U.S. export value, employment and trading activity was touched by the 2018–19 import tariffs, how concentrated that incidence is among the largest firms, and the implied duty burden by sector. The nested narrow/baseline/broad exposure design is a transparent way to ask whether tighter import–export linkages matter. The reduced-form negative association between exposure and relative export growth is a useful early finding. We are inviting a substantial revision, not rejecting the paper, because the central concerns can be addressed with your existing data and design.

1. Identification. The pooled DiD is identified against a single pre-year, 2017. In that year ITE is significantly and positively associated with export growth (about +0.077), while the post-only association is about −0.035. Much of the headline estimate therefore reflects the disappearance of a 2017 growth premium. The implicit counterfactual is that this premium would have persisted, and the current evidence cannot distinguish that from a cyclical upswing followed by the 2019 global manufacturing slowdown. Footnote 25 concerns a different exposure object. Reviewers noted that the early-2018 effects disappear under HS2 fixed effects, which is reassuring on timing. They did not agree that the remaining quarterly path discriminates tariffs from the cycle. Please do the following:
- Extend the outcome data before 2017 and report ITE-specific event-study leads and lags, plus placebo dates.
- Construct exposure that varies by tariff wave, implementation date and rate, and test whether effects follow implementation.
- Add product-characteristic-by-time controls (BEC intermediate or capital status, import intensity, cyclicality) and placebo outcomes.
- Report the distribution of each ITE measure: the share of zeros, its relation to the number of exporters per product, and correlations among the nested measures. Show robustness to excluding thin products.

2. Mechanism and the '60% smaller' counterfactual. The figure compares an insignificant residual coefficient with a significant baseline coefficient, with no test of equality and no interval. It is correct for the reassigned 0.10 of exposure mass. It would be roughly 21% relative to the total fitted effect of exposure to any tariffed import. Please:
- Test equality of the coefficients and give a delta-method or bootstrap interval.
- State which estimand you mean, or remove the claim from the abstract, introduction and conclusion.
- Note that the cross-measure ordering appears in the 2017 coefficients, so argue linkage tightness from post-period or event-study variation.
- Discuss, and where possible test, alternative channels such as foreign-demand or mirror effects, and the weaker quarterly profile of the cost-based measure.
- Clarify why ITE-Cost is indexed by import source but merged on export destination.

3. Scope and magnitude. With country×time and section×time fixed effects, your estimates are relative cross-product differences. Please recast 'demonstrates that U.S. import tariffs restrained U.S. exports' and the welfare statement accordingly. Report average post-period effects (roughly 1–1.2 pp from the pooled estimates) alongside the 2019Q3 peak, and prefer or at least report the more saturated specification. For Table 13, please:
- Document the sign convention and which means and SDs feed it.
- Present the AVE as the equivalent of a 12-month tariff change, not a level comparable to MFN rates.
- Show sensitivity to the retaliation elasticity.

4. Inference and measurement. Please make the following checks:
- Cluster at HS4 or section.
- Add value-weighted regressions, an extensive-margin or PPML outcome, and a binned dose-response.
- Show value-weighted exposure and results excluding wholesalers and re-exporters.
- Document the export series (total versus domestic exports), outlier handling, attrition at each sample step, and the HS-vintage treatment, including the unchanged-codes check you mention.
- Either align Appendix A with the baseline HS4 measure and the nonzero pre-period coefficient, or present it explicitly as an accounting device.

5. Consistency. Please reconcile the text–table mismatches, including:
- 43%/24% versus 43%/13%, and 10% versus 11% of exporters.
- 11.2% versus 11.5%.
- SD 0.12 versus 0.13.
- 'about 0.04 percentage points' per SD (≈0.4 pp).
- The Europe-exclusion statement versus Table 16.
- The sample period ('2016 through June 2019' versus 2017–2019Q3).
- The '2018Q3–2019Q4' counterfactual window, and the import/export tariff wording in Section 4.2.
- The $900 per-worker denominator.

We hope these suggestions help sharpen what is already a valuable contribution.

## Revision path

1. Pre-trends and dynamics. Extend the public monthly export data before 2017. Estimate an ITE-specific event study with leads, lags and placebo dates. Show whether the +0.077 2017 association reflects a persistent trend or a transitory or cyclical premium.
2. Timing and confounding. Build exposure that varies by tariff wave, date and rate, and test whether coefficients track implementation. Add product-characteristic×time controls (intermediate or capital status, import intensity, cyclicality) and placebo outcomes.
3. Comparison group. Report the ITE distributions: the share of zeros, dependence on exporter count, and correlations and unique variation among the nested measures. Add thin-product robustness (a minimum-exporter sample, N_p×time controls) and a binned dose-response.
4. Decomposition. Test equality of the residual and baseline coefficients in Table 14. Provide an interval for the '60%' and state its estimand (the reassigned 0.10 mass versus the roughly 21% total-effect reduction), or drop the headline. Argue the linkage-tightness gradient from post-period or event-study variation, not pooled DiD.
5. Mechanism. Address foreign-demand and mirror channels. Clarify the ITE-Cost construction (import source versus export destination, undefined cells, common sample). Explain its quarterly profile.
6. Inference and outcome. Re-cluster at HS4 or section. Add value-weighted and extensive-margin or PPML specifications. Add value-weighted exposure and a version excluding wholesalers and re-exporters.
7. Magnitudes. Report average post-period effects alongside the peak quarter, and use or report the more saturated specification. Document Table 13 inputs and sign. Present the AVE as a 12-month-change equivalent, with sensitivity to the retaliation elasticity.
8. Framing. Recast aggregate, welfare and 'demonstrates' language as relative reduced-form evidence. Align or relabel Appendix A.
9. Documentation. Fix all text–table inconsistencies. Add a data appendix on the export series concept, attrition, HS vintage (showing the unchanged-codes check), and the unit and weighting of Table 5.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The incidence facts from linked firm-trade data are valuable and credible. The causal claim that import-tariff exposure reduced export growth through supply chains rests on a DiD with only one pre-year. That pre-year shows a significant positive relationship between exposure and growth. The headline DiD estimate of about -0.11 is mostly the swing from the +0.077 pre-period coefficient, while the post-period cross-sectional coefficient alone is about -0.035 and only marginally significant. The timing is not tightly tied to tariff implementation, and 2019 coincides with a global manufacturing slowdown. The paper uses neither the dates nor the rates of the tariffs. Three exposure measures with very different ranges give nearly identical coefficients, which is more consistent with ITE proxying a product-type characteristic than with proportional transmission of tariff exposure. The decomposition and the 60% counterfactual rely on insignificant coefficients without tests. Inference is clustered below the level at which exposure is shared. The aggregate, welfare and AVE statements overreach relative-effect estimates. These problems are repairable within the same project, so the paper is a resubmit candidate and not a rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a continuous-exposure difference-in-differences with an exposure share built from historical micro data, much like a shift-share exposure. The 'novel methodological contribution' is mainly a data-combination strategy. Its key premise, that 2016 firm-level exposure remains representative later, is asserted rather than validated. |
| empirical | MEDIUM | The linked firm-trade and employment data produce new incidence facts: shares of exports, firms and employment affected, firm size, duties per worker, and the nested supply-chain exposure shares. The product-level DiD on exports is a timely but standard application. Its causal content is weaker than the descriptive content. |
| theoretical | LOW | The Appendix is an accounting aggregation of a firm-level friction into a product-level exposure share. It has no behavioral structure and generates no testable restrictions beyond a sign prediction. |
| policy | MEDIUM | The paper documents that tariffs concentrated on intermediates reach most export value and the largest firms. This is relevant to tariff design in the presence of supply chains. The welfare and policy statements are not quantified and depend on the causal interpretation, which is not firmly established. |

Insight: MEDIUM — The paper frames import tariffs as a supply-chain shock to exports and provides intuition for why the share of affected exporters, scaled by relative size, is the relevant aggregate object. The nested exposure measures permit a natural 'closeness of linkage' decomposition. The mechanism (cost versus disruption versus uncertainty) is left open, and the interpretive leap from exposure shares to a supply-chain effect is thinly supported.
Repair scope: 2 — The main fixes can be made with data the authors already have or can readily access. They need a longer pre-period and an event-study with leads. They need exposure variation by tariff wave and date, product-by-time controls for cyclical sensitivity, value-weighted exposure, and re-clustering. They also need formal tests of the decomposition and a recast of the aggregate and AVE claims. This is substantial re-analysis of the same paper, not a new design.
Revision path: (1) Extend the pre-period well before 2017, since public monthly export data allow it. Present an event study with leads and lags, and show that the 2017 positive exposure coefficient is not mean reversion or cyclical. (2) Exploit tariff-wave timing and rates. Build time-varying exposure by wave and test whether effects follow implementation dates, including a placebo for 2018Q1-Q2. (3) Add controls for product-level cyclical sensitivity and other time-varying shocks correlated with ITE: BEC category×time, import intensity×time, and HS4 or finer×time fixed effects. Show robustness to dropping Europe. (4) Report value-weighted exposure and a test that 2016 exposure persists in later firm data. (5) Cluster at HS4 or section, or use two-way clustering. Check robustness of the log-difference outcome by weighting, winsorizing, and handling zeros (PPML or extensive-margin outcomes). (6) Provide standard errors and formal tests for the decomposition and the '60%' counterfactual, or drop it. (7) Recast aggregate, welfare and AVE statements as relative, cross-product effects. Show how the AVE changes under alternative trade elasticities. (8) Fix the textual and tabular inconsistencies.

### Data_Scientist: OK

Verdict: RESUBMIT
The firm-trade linked data and the tariff-incidence facts are valuable, and the product-level result is interesting. However, the causal and mechanism claims are not secured by the evidence. Identification rests on a single pre-year in which the exposure measure already has a significant positive relationship with growth. The headline magnitude is taken from the strongest quarter. The broad, baseline and narrow measures give similar coefficients, so the 'supply chain' attribution is not cleanly isolated. The counterfactual '60% smaller' leans on an insignificant coefficient. Outcome construction (unweighted, survivors only) and exposure construction (unweighted counts) limit interpretation, and several reported numbers are internally inconsistent. These are repairable within the same paper through re-analysis and recalibration of claims.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | Building a 2016 firm-based exposure share and interacting it with post-period indicators in a difference-in-differences is a shift-share-style design. Combining lagged confidential moments with timely public data is a useful application, but the 'novel methodological contribution' claim is modest. The appendix aggregation model is a simple accounting device, not a new method. |
| empirical | MEDIUM | The linked LFTTD-LBD data give new facts on the firm-level incidence of the 2018–19 tariffs (size, sector, duties per worker, share of exports by importers of tariffed goods). The product-level link to export growth is a new but noisily identified result. |
| theoretical | LOW | The appendix is a reduced-form aggregation identity with no behavioral model of supply-chain adjustment. It offers little theoretical advance and leans on assumptions (constant size-adjustment factor, δ in [0,1]). |
| policy | MEDIUM | The paper documents that tariffs concentrated on intermediates hit the largest trading firms and suggests that analyses of direct price effects omit export spillovers. Policy relevance is high, but the welfare claim is qualitative and rests on the causal magnitude, which is uncertain. |

Insight: MEDIUM — Framing the tariffs as a supply-chain shock that propagates to exports, and the nested exposure measures that try to separate linkage tightness, are illuminating. The empirical test of the mechanism is weaker than the narrative, and the AVE comparison to retaliatory tariffs is intuitive but fragile.
Repair scope: 2 — Most repairs fit within the existing data and design: pre-trend or event-study checks using earlier public export data, value-weighted exposure, formal tests of differences between nested measures, alternative clustering, extensive-margin outcomes, and honest recalibration of headline magnitudes. These require substantial new analysis but not a new design or data source.
Revision path: (1) Extend the public export data back to 2015–16 and show event-study coefficients with a 2018 reference and flat pre-trends. Add controls or interactions for cyclical sensitivity, intermediate versus final goods and the 2019 global manufacturing slowdown. (2) Report value-weighted and employment-weighted exposure and exclude wholesale or re-exporter firms. Show how ITE correlates with exporter count, HS4 composition and BEC category, and test equality of coefficients across nested measures. (3) Align the cost measure with the exporter's destination, or drop the cost-channel language. Use time-varying exposure that reflects actual tariff timing. (4) Report value-weighted and extensive-margin results, include zero or entry/exit flows, and report average post-period effects rather than the largest quarter; reconcile the AVE across measures. (5) Re-do inference with clustering at HS4 or section and account for the generated regressor. (6) Correct numerical inconsistencies and state assumptions behind the duties-per-worker figures; consider releasing the HS6-level ITE series. (7) Qualify the supply-chain mechanism and the 60% counterfactual unless the residual-measure inference can be supported.

### Theorist: OK

Verdict: RESUBMIT
The topic is timely, the firm-level exposure construction is useful, and the descriptive incidence results are informative. The headline claim is that import tariffs, through supply chains, lowered U.S. export growth by about 2 percentage points, with a counterfactual in which a 60% smaller effect would arise if tariffed products were not in supply chains. This rests on a single-year 2017 baseline whose own coefficient is positive and opposite in sign to the post-period effect, with no longer pre-trends, no event-study leads, and an exposure measure that does not vary with tariff timing. The coefficients are nearly identical for the broad measure, which is not supply-chain-specific, and for the narrow measure, which undercuts the 'supply chain' attribution. The cost-based measure produces a timing pattern at odds with ITE. The AVE numbers do not reproduce from the tabulated coefficients and have sign and scale inconsistencies, and several headline figures are inconsistent across the text and tables. The appendix model neither derives nor disciplines the baseline measure. None of this makes the paper unsalvageable. A reframed, better-identified version using existing data could deliver a credible bounded result: a robust negative relative association between exposure and export growth, with a plausible but not isolated supply-chain interpretation.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The nested HS6/HS4/any-product exposure measures adapt existing offshoring definitions. The 'novel methodological contribution' is the use of lagged firm moments with contemporaneous public data in a shift-share-like exposure design. That is a sensible practical device but a modest one, and the paper does not show it is validated against firm-level outcomes. |
| empirical | MEDIUM | The linked firm-trade incidence facts (shares of exports, employment and duties per worker at affected firms) are new descriptive evidence. The export-growth spillover estimates are an early attempt to quantify the supply-chain spillover of the 2018–19 tariffs. The causal interpretation is limited by the identification concerns below. |
| theoretical | LOW | Appendix A is an accounting aggregation of firm-level export attenuation, not a behavioral model. It yields no equilibrium, comparative statics or testable restrictions beyond the sign of the coefficient. It does not derive the baseline HS4 measure. |
| policy | MEDIUM | The finding that tariffs concentrated on intermediates may depress exports is relevant to trade-policy design and to evaluating the tariffs' costs. The reduced-form nature of the evidence, and the gap between a relative effect and an aggregate or welfare effect, limit its policy reach. |

Insight: MEDIUM — The paper offers a clear intuition: tariffs on intermediates are taxes on exporters' inputs and supply relationships. It shows that a large share of export value sits inside exposed firms, and it uses the nested exposure measures to ask which linkage margin matters. The decomposition and the retaliation-equivalent AVE comparison are helpful framing devices. The illumination is bounded because the 'supply chain' mechanism is asserted more than isolated. Broad exposure, which is not supply-chain-specific, gives about the same coefficients, the cost measure does not line up in timing, and the model does not discipline the interpretation.
Repair scope: 2 — The repairs fit within existing data and design. They include an explicit event-study and placebo analysis with longer pre-periods, time-varying tariff-timing exposure, controls for the global manufacturing and cyclical product exposure, alternative demand-side channels, clustering at HS4 or section, and recomputed AVE and decomposition numbers. This is more than rewording, but it does not require a new paper.
Revision path: (1) Extend the pre-period (e.g., 2014–2017) and report an event study with year or quarter leads, plus placebo 'tariff' dates, to show ITE does not predict growth reversals unrelated to tariffs. Control explicitly for cyclical or global-value-chain sensitivity (e.g., product-level exposure to the 2019 manufacturing slowdown, intermediate-goods status, and destination×product-type demand shocks). (2) Build time-varying exposure from actual tariff implementation dates and rates by HS4/HS6, so quarterly coefficients reflect tariff timing rather than a fixed shifter. (3) Reconcile the equality of broad, baseline and narrow coefficients with the supply-chain interpretation. Formally test equality of decomposition coefficients and report confidence intervals for the '60%' counterfactual, or drop it. (4) Address foreign-demand and mirror channels, such as reduced Asian assembly demand for U.S. parts caused by U.S. tariffs on those countries' exports. Provide evidence on whether the cost-based measure has the dose-response the cost channel predicts, and define ITE_Cost's p–c indexing clearly. (5) Recompute Table 13 and fix its sign, the SD used, and the coefficient/column sources. Make the headline magnitude consistent across the abstract, text and tables, and distinguish peak-quarter from average effects. (6) Cluster at HS4 or section, and report the effects on the extensive margin. (7) Rewrite the welfare and aggregate claims as relative, reduced-form effects. Correct the inconsistent incidence numbers and the '$900 per affected worker' interpretation. Either align Appendix A with the baseline measure or present it as accounting only.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The linked firm-trade incidence facts are valuable, and the negative relative association between exposure and export growth is a reasonable early finding. The causal claim and the supply-chain mechanism are not yet secured. First, the headline DiD is almost exactly the reversal of a significant +0.077 exposure differential in the single 2017 pre-year: 0.077 + 0.035 ≈ 0.112, against -0.117. No leads or longer pre-window exist, and the only pre-trend citation concerns a different exposure object. The debate sharpened this. The early-2018 coefficients appear only in the less saturated Table 10 column 3. Under HS2 effects the pattern is closer to the tariff waves, so the timing argument is weaker than I first wrote. Even so, the 2019Q2–Q3 peak is not separable from the global slowdown. Second, the '60% smaller' counterfactual rests on an untested contrast between -0.052 (se 0.039) and -0.131 (se 0.048). The ratio is statistically indistinguishable from 0% and from 100%. It covers only the reassigned 0.10 of exposure, whereas the total fitted exposure effect would fall by about 21%. The debate also showed that similar univariate coefficients across nested measures are partly expected, so I no longer treat them as evidence of a generic proxy. The defect is that the design cannot discriminate between readings. Third, the headline magnitude is a peak-quarter figure from the more favorable specification, and the aggregate and welfare language overreaches relative estimates. Several text/table mismatches exist. The Table 13 AVE rows are largely reproducible if undisclosed regression-sample moments are used, so that concern is documentation, not computation error. These are repairable within the same paper, which supports RESUBMIT and not REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a continuous-exposure DiD on year-on-year growth, built from a 2016 firm-based exposure share and interacted with post-period indicators. This is shift-share-like. The nested narrow/baseline/broad measures adapt existing offshoring definitions. The claimed 'novel methodological contribution' is mainly pairing lagged confidential moments with timely public data, and the premise that 2016 exposure stays representative is asserted, not validated. |
| empirical | MEDIUM | The linked firm-trade and employment data yield new incidence facts: 84% of export value sits at firms with any tariffed import, 43% under the baseline definition, and about $900 per worker in implied duties. The product-level export-growth DiD is a timely application. Its causal content is weaker than the descriptive content because the identification is fragile. |
| theoretical | LOW | Appendix A is an accounting aggregation of a firm-level friction into a product-level exposure share. It has no behavioral content. It implies no exposure effect before φ_t > 0, yet Table 6 shows a significant positive 2017 coefficient, and the appendix does not address this. It also describes the broad measure, not the baseline HS4 measure. |
| policy | MEDIUM | The finding that tariffs concentrated on intermediates reach most export value and the largest firms is relevant to tariff design with supply chains. Quantified welfare and AVE statements depend on a causal reading that is not secured, and the estimates are relative and not aggregate. |

Insight: MEDIUM — Framing the import tariffs as a supply-chain shock to exports is useful. The nested exposure measures give a transparent way to ask which linkage margin matters. The interpretive step from exposure shares to a supply-chain effect is thinly supported. The cross-measure gradient largely reflects the 2017 pre-period coefficients, the 60% attenuation is an untested ratio of noisy estimates, and the cost measure does not corroborate the timing.
Repair scope: 2 — The repairs fit within the same project and mostly the same data. They need a longer pre-period and an event study with leads. They need exposure that varies by tariff wave and date, and controls for product cyclicality. They also need formal tests and uncertainty for the decomposition and the 60% claim, re-clustering and weighting or extensive-margin checks, and narrowed claims. This is substantial re-analysis, not a new design.
Revision path: (1) Extend the pre-period before 2017 using public monthly export data. Report event-study leads and lags and placebo dates, so the +0.077 exposure coefficient in 2017 can be separated from a transitory or cyclical premium. (2) Build exposure that varies by tariff wave, date and rate. Test whether coefficients follow implementation timing, and add controls for product-level cyclicality and intermediate-goods status interacted with time. (3) Test B_residual = B_baseline and give a delta-method or bootstrap interval for the 60% figure. State the denominator, either the reassigned 0.10 mass or total fitted exposure damage, or drop the claim. Examine how measurement error in the baseline share moves the split. (4) Re-cluster at HS4 or section. Add value-weighted regressions, extensive-margin or PPML outcomes, and report the distribution of ITE and its relation to exporter count. (5) Report average post-period effects alongside the 2019Q3 peak. Document which moments and sign convention enter Table 13. State that the AVE is an equivalent 12-month tariff increase. (6) Recast aggregate, welfare and mechanism language as relative reduced-form effects. (7) Fix the text/table inconsistencies, including the Europe statement, the per-SD magnitude, and the SD 0.12 vs 0.13 discrepancy.

### Data_Scientist: OK

Verdict: RESUBMIT
The linked firm-trade data yield credible and new incidence facts, and the product-level result is a useful early reduced-form finding. The causal and mechanism claims are not yet secured. Identification rests on one pre-year, and that year already carries a significant positive exposure coefficient. The pooled DiD is close to the sum of the +0.077 pre-period coefficient and the -0.035 post-only coefficient. The cross-measure ordering also comes mostly from the pre-period. The headline 2 pp and AVE figures are peak-quarter and specification-favorable. The 60% counterfactual is a ratio of an insignificant to a significant coefficient with no uncertainty or test. In debate, several of my own points weakened. The timing evidence is specification-dependent: early-2018 effects appear in Table 10 col. 3 but not col. 4. The Table 13 baseline row reproduces and the other rows are probably an undocumented-inputs problem. The Table 4 versus Table 5 gap is an expected product-versus-firm weighting difference. The footnote 34 check mitigates the HS-vintage concern. Near-identical coefficients across nested measures do not show a generic proxy. What remains is a set of repairable identification, measurement and calibration problems within the same project. This calls for resubmission, not rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a continuous-exposure difference-in-differences. The exposure is a shift-share-like share built from 2016 confidential firm moments and interacted with post-period indicators. The nested HS6/HS4/any-product definitions adapt existing offshoring definitions. The paper's 'novel methodological contribution' is a data-combination idea, pairing lagged firm moments with timely public trade data. The key premise, that 2016 exposure remains representative later, is asserted and not validated. |
| empirical | MEDIUM | Linking confidential firm-trade data to employment data gives new incidence facts: 84% of export value sits in firms with any tariffed import, 65% of manufacturing employment is at affected firms, and implied duties are about $900 per worker. The product-level export-growth estimates are timely, but their causal content is weaker than the descriptive content because of the single pre-year and the unvalidated mechanism. |
| theoretical | LOW | Appendix A is an accounting aggregation, not a behavioral model. It describes the broad definition (any imports hit), not the baseline HS4 measure. It implies no ITE term before the tariffs, yet Table 6 shows a significant positive pre-period coefficient. It generates no restrictions beyond a sign. |
| policy | MEDIUM | The paper documents that tariffs fall on intermediates and on the largest trading firms. It argues that analyses of direct price effects omit export spillovers. This is relevant to tariff design. The welfare and aggregate statements are not quantified and rest on a relative reduced form. |

Insight: MEDIUM — Framing the import tariffs as a tax on exporters' supply relationships is useful. The nested exposure measures offer a transparent way to ask which linkage margin matters. The record shows the nesting design cannot discriminate cleanly. The cross-measure ordering comes largely from pre-period coefficients, the residual contrast is untested, and the y/y coefficient is an increment. The intuition is therefore stronger than the evidence that supports it.
Repair scope: 2 — The repairs fit the current data and design. They include a longer pre-period and event study, wave-specific exposure, product-by-time cyclicality controls, an exposure-distribution and thin-product audit, value-weighted exposure, HS4 clustering, formal tests and intervals for the decomposition, a documented Table 13, and recalibrated headline claims. This is substantial re-analysis, not a new paper.
Revision path: (1) Extend the public monthly export series before 2017 and report an event study with leads, plus cyclicality controls (product-by-time interactions, BEC class, import intensity). Show the +0.077 pre-period coefficient is not mean reversion. (2) Build wave-specific, date-aware exposure so the quarterly path can be tested against tariff timing. Report an average post-period effect (about 1 pp) beside the peak-quarter figure. (3) Report the ITE distributions: share of zeros, dependence on exporter count, and correlations among nested measures. Add robustness on thin products (minimum-exporter sample, N_p×time controls) and a binned or semiparametric dose-response. (4) Test B1 = B2 in Table 14 and give an interval for the 60% figure. State the estimand (the reassigned 0.10 mass versus total fitted exposure effect, about 21%). Otherwise drop the headline. (5) Document Table 13: the sign convention, the moments used (product-level versus sample-weighted), and one SD value. Clarify that the AVE is a 12-month growth equivalent. (6) Clarify the ITE_Cost definition (import source versus export destination) and its sample. (7) Add a data-appendix attrition table, the export series concept, and the HS-vintage treatment of import codes, with the unchanged-codes check shown. Report value-weighted exposure and exclusion of wholesalers or re-exporters. (8) Cluster at HS4 or section, and add zero-flow and extensive-margin checks. (9) Fix the text-versus-table inconsistencies, and recast aggregate and welfare statements as relative cross-product effects.

### Theorist: OK

Verdict: RESUBMIT
The firm-trade incidence facts are valuable, and the product-level result is a credible, timely relative association. The causal and mechanism claims are not secured. The headline DiD is largely the reversal of a significantly positive 2017 exposure loading. It is identified against one pre-year, with no ITE-specific leads, a static exposure, and a peak that coincides with the 2019 slowdown. The footnote-25 reassurance concerns a different exposure object. The cross-measure gradient also comes from the pre-period coefficients. The '60% smaller' counterfactual is an untested ratio of an insignificant coefficient to a significant one, with an ambiguous estimand. Treated at the point estimates, non-linkage exposure contributes more of the total fitted effect than linkage exposure does. The appendix model does not generate the pre-period term. Magnitudes, the AVE conversion and some descriptive numbers need recalibration or documentation. The peers' rebuttals corrected my earlier overreach on the coefficient-similarity inference and on the Table 13 rows, and I have narrowed accordingly. None of this requires a new design. A re-analysis and reframed claims on the same data could deliver a bounded, credible paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a shift-share-like continuous-exposure DiD. It uses nested count-share exposure measures adapted from the offshoring literature and built from lagged confidential moments. Pairing lagged micro moments with timely public data is a sensible device. The premise that 2016 exposure stays representative is asserted and not validated. |
| empirical | MEDIUM | The linked firm-trade and employment data yield new incidence facts that public data cannot give: shares of exporters, export value and employment touched by the new import tariffs, and duties per worker. The product-level export-growth DiD is timely but identified only against one noisy pre-year. The descriptive facts carry more of the novelty than the causal estimate does. |
| theoretical | LOW | Appendix A is an accounting aggregation of a firm-level export friction into a product-level exposure share. It has no behavior, no equilibrium and no comparative statics. The baseline HS4 measure is not derived from it. Its structure implies no ITE effect before φ_t > 0, which Table 6 contradicts. |
| policy | MEDIUM | The finding that tariffs concentrated on intermediates reach most export value and the largest firms is relevant to tariff design. The aggregate and welfare implications are not quantified. The relative cross-product estimates do not identify them. |

Insight: MEDIUM — Framing import tariffs as a supply-chain shock to exporters is useful. The nested exposure measures offer a transparent route to asking which linkage margin matters. The illumination is bounded. The pre-period coefficients generate the cross-measure gradient, the decomposition contrast is untested, and the appendix does not discipline the interpretation. Beyond a reduced-form negative association, the mechanism is asserted more than shown.
Repair scope: 2 — The repairs fit within the existing data and design, but they are substantial. They need an extended pre-period and event study with leads, time-varying exposure by tariff wave, product-type controls and placebo outcomes, and tests with confidence intervals for the decomposition. They also need HS4 or section clustering, value-weighted and extensive-margin checks, and recalibrated headline, AVE and aggregate claims.
Revision path: (1) Extend the pre-period well before 2017 with the public monthly export data. Present an event study with leads and lags, and show that the +0.077 pre-period loading is not a cyclical or mean-reverting pattern. (2) Build time-varying exposure from tariff-wave dates and rates, and test whether effects follow implementation, including the 2019 slowdown. Add product-type-by-time controls (intermediate or capital goods, import intensity, cyclicality) and placebo outcomes. (3) Test B1 = B2 in the nested decomposition and report a delta-method or bootstrap interval for the '60%'. State whether the 60% refers to the reassigned 0.10 of exposure mass or to the whole effect (about 21%). Report the correlation structure and variation unique to each nested component, and the sensitivity to measurement error in baseline ITE. (4) Separate the pre-period gradient from the post-period gradient when arguing about linkage tightness. (5) Document the inputs and sign convention of Table 13, including which ITE means and SDs are used. Report average post-period effects alongside the peak 2019Q3 quarter, and use the more saturated specification for the headline. Present the AVE as an equivalent 12-month tariff change, not a level comparable to MFN rates. (6) Cluster at HS4 or section. Add value-weighted exposure, extensive-margin outcomes, a binned dose-response and a thin-product sensitivity check. (7) Reconcile the descriptive inconsistencies between text and tables. Recast the aggregate, welfare and mechanism language as relative reduced-form evidence. Either align Appendix A with the baseline measure and the Table 6 result, or present it as accounting only.

## Current issue record

### I000001 / version 2

Originator: Econometrician; stance: NARROW
The pooled DiD identifies Γ1−Γ0 from a single pre-year (2017) in which ITE has a significantly positive coefficient on year-on-year growth (0.077***, Table 6), while the post-only coefficient is -0.035* (Table 7). The sum, about 0.112, almost reproduces the pooled -0.117 (Table 9). Roughly two-thirds of the headline is therefore the disappearance of a 2017 growth premium. The counterfactual is that high-ITE products would keep growing about 7.7 pp faster each year. The paper provides no argument or test for this, nor lead coefficients, a pre-2017 window or placebo dates, although public monthly export data are available from 2016. Footnote 25 cites an event study for a different exposure object, tariffed products, not ITE. The positive 2017 premium is rationalized as general supply-chain integration, yet it equally fits differential cyclicality: a 2017 upswing followed by the 2019 global manufacturing slowdown. ITE is time-invariant and ignores tariff dates and rates, so the 2019Q2–Q3 peak cannot be separated from the cycle. The timing evidence is specification-dependent. In Table 10 column 3, 2018Q1–Q2 are -0.090*/-0.108**, but under HS2 effects (column 4) they are small and insignificant, with the effect rising from 2018Q4. That later pattern is broadly consistent with tariff waves but is not discriminating evidence against the cycle.
Most of the 'effect' is highly exposed products going from growing faster in 2017 to not doing so afterwards. With one earlier year, this cannot be told apart from a normal cyclical swing, such as the 2019 global manufacturing slowdown.
Severity: 6.8; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000002 / version 2

Originator: Econometrician; stance: MAINTAIN
Exposure is not as-good-as-random, and the 'quasi-natural experiment' argument (election surprise, 2016 pre-determination) addresses anticipation of timing, not conditional parallel trends across products. ITE is plausibly correlated with product-level characteristics (intermediate and capital goods, import intensity, manufacturing, China-related sectors, cyclicality) that faced other 2018–19 shocks. Controls are coarse: section×time and country×section fixed effects, with HS2 in some columns. The paper provides no product-characteristic×time controls and no placebo outcomes. It does not address non-tariff foreign retaliation or the contemporaneous Section 232 steel and aluminum measures. The only pre-trend evidence cited for the design (footnote 25) concerns a different exposure object. Table 6 shows ITE is significantly related to 2017 growth, so the exposure measure does not look balanced on pre-period dynamics. I no longer rely on the similarity of coefficients across the nested measures as evidence for a generic-proxy reading. With nested correlated shares, similar univariate coefficients are expected under a linkage-specific effect plus a smaller general effect. The remaining point is that the design cannot rule out confounding by product type, and no test is offered.
Products that are highly exposed may simply differ in ways that made them more vulnerable to the 2019 slowdown. The paper does not control for those differences or test for them with placebo outcomes.
Severity: 6.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
The decomposition of the effect by linkage closeness and the headline '60% smaller' counterfactual rely on coefficients that are not statistically distinguishable. The 60% figure is computed from -0.052 (broad residual) versus -0.131 or -0.142/-0.123 (ITE and its components). The broad-residual coefficient is insignificant (SE 0.039), and no standard error or test is reported for the 60% or for the difference in coefficients. Insignificance is used to conclude that 'it is mainly variation at the HS4 level ... driving the results', although the point estimate is about 40% of the baseline effect. The nested measures are highly collinear. The counterfactual also treats the estimated coefficients on different exposure components as structural parameters that remain invariant when exposure is reassigned.
The claim that supply-chain linkage accounts for more than 60% of the damage rests on comparing one significant and one insignificant estimate without testing whether they differ or giving a margin of error.
Severity: 5.2; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
Inference and outcome construction are fragile. Standard errors are clustered at HS6, but the tariffed-import set defining exposure is common across all HS6 products in an HS4 heading. The exposing firms also overlap across products, so errors are plausibly correlated at HS4, section, or across related products. Many headline results are only marginally significant: Table 7 at 10%, Table 10 col. 4 for most quarters, Table 16 Europe at 5%. The outcome is a 12-month log change with a very large dispersion (SD 1.27 versus means of -0.02 to 0.04). It is unweighted, so noisy small flows may dominate. It drops country-product pairs with zero exports in either month and so excludes the extensive margin (export exit), which the paper itself lists as a response channel. Exposure shares for HS6 products with few exporters are mechanically noisy.
The uncertainty in the results is probably understated, and the outcome measure ignores firms that stop exporting entirely, one of the main ways the paper says tariffs could matter.
Severity: 4.8; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The DiD with country×time and sector×time fixed effects identifies a relative effect, differenced against less-exposed products (ITE near 0) and a 2017 baseline. It does not identify an aggregate effect on U.S. exports. The control group is itself potentially affected, since the broad measure covers 84% of export value and the baseline about 43%. Spillovers across products and general-equilibrium effects are absorbed or contaminate the comparison. Nevertheless the paper motivates the exercise with aggregate export weakness, says it 'demonstrates' that tariffs restrained exports, and says accounting for supply chains 'would likely increase the welfare costs'. The AVE conversion also divides by the retaliatory-tariff coefficient (θ≈-1.06), which is low compared with typical trade elasticities. The ratio is therefore highly sensitive to θ, and the comparison with MFN tariffs (almost 4%) is fragile. Estimates are 12-month growth effects expressed relative to 2017 growth, and they are interpreted loosely as level or tariff-equivalent effects.
The numbers say that more exposed products did worse than less exposed ones, not how much total exports fell because of the tariffs. The 'tariff-equivalent' figures depend heavily on one low elasticity.
Severity: 5.3; confidence: 6.8
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
ITE counts the share of HS6 exporters that import any tariffed product within the same HS4. This does not establish that imported goods are used as inputs to exports. Exporters in the same heading may be wholesalers or re-exporters. The unweighted firm count is dominated by many small exporters, while product-level export growth is dominated by large exporters. The paper's own Appendix indicates that size heterogeneity matters, yet no value-weighted exposure is estimated. The persistence of 2016 exposure is asserted ('very persistent') but not checked, for example against later vintages of the firm data. The cost measure ITECost is indexed by imports from country c but merged with exports to destination c, and it is defined relative to imports, not to exporters' costs. It yields a timing pattern at odds with ITEp (significant only in 2019Q1, Table 15). The authors attribute this to non-cost channels, which cannot be tested. The 'supply-chain mechanism' label is therefore unvalidated.
The exposure measure may not capture real supply-chain links, and the cost-based version, which should capture direct duty costs, gives a different timing pattern. The paper therefore cannot say what the exposure effect really reflects.
Severity: 5.0; confidence: 5.2
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
Several statements do not match the tables. (i) Section 4.1 says a one-SD increase in ITE lowers growth by 'about 0.04 percentage points', but -0.035 is the per-unit coefficient, giving about 0.4 pp per SD. (ii) Section 4.4 says excluding Europe gives a coefficient 'about 30% more negative', but Table 16 col. 5 is -0.073, smaller in magnitude than the others (about -0.11). Europe is thus an important driver of the effect and not evidence of an 'outsize impact'. (iii) Section 4.2 says 'foreign export tariffs had a large and negative impact ... through supply chains' where import tariffs are meant. (iv) Headline magnitudes use Table 10 col. 3 (-0.18 in 2019Q3) rather than the more saturated col. 4 (-0.149). (v) Small discrepancies: 10% versus 11% of exporters in Table 4, and SD 0.12 versus 0.13.
Some sentences misdescribe the paper's own tables, and the headline uses the larger of two estimates.
Severity: 2.2; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Identification rests on a single pre-period year (2017) in which ITE_p already has a significantly positive relationship with export growth (Table 6: 0.077***, 0.058**, 0.087**). Product fixed effects and HS6-calendar-quarter effects absorb the level of this relationship, so the DiD coefficient measures the reversal of a 2017 relationship. In the post sample without those fixed effects, the ITE coefficient is only −0.035* (Table 7). The pooled DiD of about −0.11 is therefore roughly the sum of a positive 2017 loading and a modest negative post loading. No pre-trend or event-study test with earlier years is shown, although public monthly export data appear to be available from 2016 per the Introduction. High-ITE products are import-intensive intermediate and manufacturing products, which are plausibly more cyclically sensitive. A 2016–17 rebound followed by the 2019 global manufacturing and trade slowdown would mechanically produce the same pattern (mean reversion). Section×time effects remove only between-section differences, not within-section HS6 differences in cyclicality.
Products with higher exposure were already growing faster in 2017, and the 'effect' is largely that this advantage faded. The design cannot rule out that this reflects a normal cooling of cyclical products rather than tariffs.
Severity: 7.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: Data_Scientist; stance: NARROW
The claim that supply-chain linkage explains over 60% of the effect rests on comparing a significant baseline coefficient (-0.131, se 0.048) with an insignificant residual (-0.052, se 0.039). No test of equality, confidence interval or delta-method standard error is reported. The residual is about 40% of the baseline, and the intervals overlap. The nested measures are correlated, so a univariate broad coefficient blends linkage and residual effects. The similarity of univariate coefficients is therefore uninformative either way, and I withdraw the earlier reading of it as evidence of a generic proxy. The 60% compares only the reassigned 0.10 mass. Over all tariffed-import exposure at product means, the reduction is about 21%. The counterfactual also treats coefficients as invariant to reclassification. The 'closer linkage matters' interpretation should be presented as untested, or supported with an equality test and interval.
The claim that the damage would be 60% smaller without supply-chain links rests on comparing a noisy estimate with a significant one, without testing whether they differ. The data cannot tell the two readings apart.
Severity: 5.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000010 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The exposure measure ITE_p is an unweighted count of exporters in an HS6 product that import any tariffed product in the same HS4 heading. This captures many exporters that are not producers using inputs: wholesalers and re-exporters whose imports and exports are the same goods. Table 3 shows wholesale carries the highest implied duties per worker. A count share gives equal weight to a $2,500 exporter and a top exporter, although the paper stresses that large firms dominate trade and that affected firms are larger. The appendix shows the aggregate effect depends on the trade-weighted share, but the count share is used on the assumption that the size-adjustment term is common across products. The paper asserts, but does not show, that value-weighting would add measurement error. The text does not discuss LFTTD firm-ID coverage, matching of exporter to importer IDs, or how exporter counts behave in thinly traded HS6 products (high sampling variance in the share). Unobserved factors such as drawback and exclusions are also not considered. Measurement quality is untested.
The exposure number treats every exporting firm the same and counts firms that merely resell goods. It may not measure how much a product's exports really depend on tariffed inputs.
Severity: 5.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000011 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The headline magnitude (2 pp; AVE of almost 2% and almost 4%) is the peak 2019Q3 coefficient from the less saturated specification (Table 10 col. 3, Γ = −0.180). (1) In the more saturated col. 4 (HS2 fixed effects), 2019Q3 is −0.149 and the early-2018 quarters are small and insignificant (−0.020, −0.052, −0.034). The pooled post-2018Q3 and post-2017Q4 estimates (Tables 8–9, −0.085 to −0.117) imply about 1 pp at the mean exposure of 0.10, roughly half the headline. (2) The early-2018 'pre-tariff' effects of −0.090* and −0.108** appear only in col. 3, so they are specification-dependent. This is a weaker timing concern than I first stated. The peak at 2019Q2–Q3 coincides with the global manufacturing slowdown, which cannot be separated from tariff timing with a time-invariant ITE. (3) The AVE conversion varies strongly with the exposure measure (Table 13: about 0.8% narrow, 1.65% baseline, 8% broad at the mean) and with the retaliation elasticity, which ranges from −0.82 to −1.62 across Table 16 columns. 'Robust to all three exposure measures' holds for the sign and the coefficient but not for the implied magnitude. The abstract and conclusion should report a range and an average post-period effect, not only the peak quarter in the favorable specification.
The 'about 2%' figure is the single largest quarter under the specification that gives the larger number. Averages are about half as big. The sign is stable, but the size is less firmly known than the abstract suggests.
Severity: 5.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000012 / version 2

Originator: Data_Scientist; stance: NARROW
The outcome is the 12-month log change in monthly HS6-country exports. It is defined only where exports are positive in both t and t-12, has SD 1.27 against a mean near 0.02, and is analyzed unweighted. This drops entry and exit of flows, the margin the paper itself lists as a response channel, so the selection bias is of unknown sign. Equal weighting lets small and noisy flows dominate, and the results are described for the 'typical product' with no value-weighted or aggregate dollar translation. The y/y coefficient identifies an increment between t-12 and t, not a cumulative level effect. This matters for interpreting the AVE, which is an equivalent 12-month change. I withdraw the claim that the 2019 comparison base is already treated: within the sample the base quarters are mostly untreated.
The export-growth data drop flows that start or stop, and every product-country flow counts equally even if tiny. The result describes a typical small flow, not total U.S. exports.
Severity: 4.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000013 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The cost-based measure ITE^Cost_pc is defined as implied duties divided by total import value for an HS6-source-country pair (import side), but it is entered in regressions on exports by HS6-destination country and then described as 'duties paid by exporters'. The country index refers to the import source, not the export destination, and the denominator covers all importers of p, not exporters of p. The ITE^Cost results are weak and non-monotone (significant only in 2018Q4–2019Q1, insignificant in 2019Q2–Q3 when the baseline effects are largest; Table 15), which sits uneasily with the conclusion that the cost channel is 'muted' because ITE captures a 'more varied set of responses'. This reading is untested. The paper therefore cannot tell direct input-cost pass-through from other mechanisms (switching costs, uncertainty), yet draws on both as interpretation.
The cost-based measure seems to match tariffs to the wrong country dimension and to the wrong firms. Its results do not support the story, but the paper explains them away rather than testing them.
Severity: 4.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Standard errors are clustered at HS6, but ITE_p is built from HS4-heading tariff coverage and shared across HS6 products within a heading, and shocks (tariff lists, retaliation lists, industry demand) are correlated within HS4 or sections. ITE is also a generated regressor, estimated from the 2016 firm counts (noisy for products with few exporters), and sampling error in it is not taken into account. Inference may be overstated, especially for marginal results (e.g. 10% significance in Table 7, and Table 14 coefficient differences).
The standard errors may be too small because products within the same heading share the same tariff exposure and shocks, and the exposure itself is estimated with noise.
Severity: 3.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The implied-duties and incidence statistics rest on strong, only partly stated assumptions: a full year at April 2019 rates on 2016 import bundles, complete pass-through, and no re-sourcing. They also ignore exclusions, duty drawback and FTZ for exporters, which bear directly on exporters paying tariffs. The denominator for 'per worker' is ambiguous (all workers in the sector versus workers at affected firms). The 84% of exports and $900 per worker apply to 'any' tariffed import, which is far from supply-chain exposure.
The dollar-per-worker and '84% of exports' figures are rough upper bounds, not measures of actual costs or supply-chain exposure.
Severity: 3.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Several numbers are internally inconsistent: the share of affected import value is 11.2% in the text and 11.5% in Table 1; the Introduction attributes '43% of exports and 24% of exporters' to the same-HS4 measure while Table 4 gives 43% and 13% (24% is the broad measure); the share of exporters under the narrow measure is 10% in the text and 11% in the table; the SD of ITE is 0.12 in the text and 0.13 in Table 5; the text says 'one standard deviation lowers growth by about 0.04 percentage points', yet the coefficient −0.035 is per unit of ITE; the Table 2 note refers to standard deviations that are not shown; Table 13 reports negative AVEs while the text reports positive ones; the sample period is stated as 2016–June 2019 in the Introduction and 2017–Sept. 2019 elsewhere; and the counterfactual refers to '2018Q3–2019Q4' although the sample ends in 2019Q3. Table 8's pooled indicator is >2017Q4 while the later tables use >2018Q3.
Several figures in the text do not match the tables, which makes it hard to trust the details of the data work without checking.
Severity: 2.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000017 / version 1

Originator: Theorist; stance: MAINTAIN
The difference-in-differences identification is fragile. ITE_p is a time-invariant product-level shifter, and the post-tariff coefficient is identified against a single pre-year (2017 year-on-year growth). Table 6 shows ITE is significantly and positively associated with 2017 export growth (0.077), so exposure is correlated with differential pre-period growth. A level surge in high-ITE products during the 2017 trade recovery would mechanically reverse into negative relative growth in 2018–19, even absent tariffs. Quarterly coefficients are only post-period interactions relative to a pooled 2017 base, so there is no event-study test of leads or placebo. Exposure counts importers of any HS4 product, so ITE plausibly proxies for global-value-chain and intermediate-goods intensity, whose exports are cyclically sensitive to the 2019 global manufacturing slowdown. Section×time effects absorb only coarse (21-section) shocks. Because ITE uses all tariffs imposed through Aug 2019 regardless of when each applied, the rising coefficients in 2019Q2–Q3 are not identified from tariff timing and could reflect cyclical timing. The 'quasi-natural experiment' and 'unanticipated' assertions do not address these threats, since the election-surprise argument speaks only to anticipation of the measure.
The comparison year (2017) is not a clean baseline: highly exposed products were growing faster then, so a later slowdown could simply be a reversal or a global manufacturing downturn rather than a tariff effect.
Severity: 7.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000018 / version 3

Originator: Theorist; stance: MAINTAIN
The '60% smaller' counterfactual is a ratio of an insignificant coefficient to a significant one, with no uncertainty and no test of equality, so it does not support the supply-chain attribution it is used for. (1) Residual-only exposure has B2 = -0.052 (se 0.039) and baseline has B1 = -0.131 (se 0.048). The implied attenuation is 1 − B2/B1 ≈ 0.60. A rough delta-method standard error from the reported SEs, ignoring the covariance, is about 0.33. That gives a 95% interval of roughly [-0.05, 1.25]. This is approximate, and the negative covariance expected between coefficients on nested correlated regressors would widen it. The 60% is therefore statistically indistinguishable from 0% and from more than 100%. The authors do not report a test of B1 = B2. (2) The estimand is ambiguous. For the 0.10 reassigned mass, the paper compares -0.142×0.04 − 0.123×0.06 ≈ -0.013 with -0.052×0.1 ≈ -0.005, a 60% reduction for that mass. If it is read, as the introduction and conclusion do, as a reduction in the damage from all tariffed-import exposure, the denominator should include the 0.46 mass of residual-only exposure, which contributes about -0.052×0.46 ≈ -0.024. The total fitted effect is about -0.037, and the counterfactual puts all 0.56 at -0.052, about -0.029, a reduction of about 21%. At the point estimates, non-linkage exposure contributes more of the total fitted effect than linkage exposure does. (3) The direction of bias in the split is ambiguous. Baseline ITE is a noisy count share, and attenuation in it would shift loading onto the correlated residual component, which would overstate B2 and understate the 60%. Conversely, an omitted generic product-type confounder would load on both. The nested design cannot separate these. The counterfactual also assumes coefficients are invariant to reassignment of exposure.
The headline that damage would be 60% smaller without supply-chain links is a ratio of two noisy estimates that has never been tested. Its plausible range runs from roughly nothing to more than everything. Depending on what 'damage' is meant to cover, the number is also closer to 20%.
Severity: 5.5; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000019 / version 1

Originator: Theorist; stance: MAINTAIN
Alternative channels correlated with ITE are not separated from the claimed U.S.-exporter input-cost or supply-chain channel. The reduced form cannot distinguish U.S. exporters' own supply-chain disruption from foreign-demand or mirror effects. For example, U.S. tariffs on partner-country goods in an HS4 heading would reduce those countries' demand for U.S. parts and components in the same heading. Excluding China, Europe or other regions one at a time (Table 16) does not remove such third-country assembly links, and results are said to be 'in line' even though dropping Europe moves the coefficient by about 30%. The exposed products are, by construction, in headings where U.S. imports were taxed and where partners (and the U.S.) have intense trade networks. Retaliation controls capture only ad valorem tariffs, not non-tariff retaliation or Section 232 / 301 demand effects. The paper concedes it identifies 'only the reduced form' and takes no position on transmission, yet the title, abstract and conclusion state a supply-chain mechanism.
A fall in exports of related products could come from foreign buyers losing demand for U.S. parts, not from U.S. exporters' own import costs. The design cannot tell these apart.
Severity: 5.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000020 / version 1

Originator: Theorist; stance: MAINTAIN
The one measure with tariff-dose variation, ITE_Cost, does not corroborate the main pattern. It is significant only in 2018Q4–2019Q1 (−0.330*, −0.357**) and insignificant in 2019Q2–Q3, exactly when ITE effects are largest. The paper explains this away as other 'non-monetary' costs, which makes the mechanism unfalsifiable. ITE_Cost is also defined at a product-country pair 'borne by exporters buying a product p from source country c', yet is merged to export growth by destination country c, which is conceptually unclear. Nothing shows that effects rise with the tariff rate or the importing intensity, which a cost or supply chain channel would predict. A binary-count exposure with no tariff-rate content cannot establish an AVE-type 'tariff-like' effect.
When the paper uses the actual size of the tariff cost, the timing of effects is different and weaker, so the claim that tariffs hurt exports through supply chains is not backed by a cost-response pattern.
Severity: 5.0; confidence: 4.5
Late: False; later valid response opportunities: 4

### I000021 / version 2

Originator: Theorist; stance: MAINTAIN
The AVE and magnitude reporting need clarification. (a) Eq. (9) gives a positive number for negative Γ and θ, yet Table 13 reports negative AVEs while the text quotes positive ones. (b) The baseline row reproduces from Table 5 moments (about 1.7% against 1.65% at the mean), so the headline 'almost 2%' and 'almost 4%' figures are not in doubt on arithmetic grounds. The broad and narrow rows (6.6/8.6 and 0.8/2.1 from Table 5 moments, against 8.01/10.18 and 0.81/2.62 reported) are reproduced only if the ITE means and SDs are regression-sample moments (an implied broad mean ITE of about 0.68). The paper does not say which moments enter Table 13, and the text uses SD 0.12 in one place and 0.13 in another. (c) The text says a one-SD increase lowers growth by 'about 0.04 percentage points', but -0.035×0.12 ≈ -0.004 log points, about 0.4 pp. (d) The abstract's '2 percentage points' is the peak 2019Q3 point estimate (-0.18×0.10), not an average. The pooled Table 8 estimate implies about 1.2 pp. (e) The AVE equates a product-level share effect on 12-month growth with the retaliation elasticity from country-product tariff variation, so it is an equivalent 12-month tariff increase. A comparison with MFN tariff levels is not like for like.
Some headline conversions are not documented well enough to be checked. The sign of the tariff-equivalent figures is flipped in one table, the inputs are not stated, and the '2%' is a peak-quarter figure. The main baseline figures do check out.
Severity: 3.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000022 / version 1

Originator: Theorist; stance: MAINTAIN
The conclusions overreach the relative, reduced-form estimates. With country×time and section×time fixed effects, the estimates are cross-product differentials and cannot account for the aggregate decline in U.S. export growth that motivates the paper (Figure 1). They also cannot support the statement that accounting for supply chain linkages 'would likely increase the welfare costs' of the tariffs. A fall in export growth is not a welfare measure, and no general-equilibrium, input-substitution, exchange-rate or domestic-offset analysis is provided. The statement 'U.S. import tariffs restrained U.S. exports' is stated without qualification. Statements such as 'foreign export tariffs had a large and negative impact on U.S. export growth through supply chains' (Sec. 4.2) are also garbled in attribution.
The results show that more-exposed products grew less than less-exposed ones, not that tariffs reduced total exports or raised welfare costs by a stated amount.
Severity: 4.5; confidence: 6.8
Late: False; later valid response opportunities: 4

### I000023 / version 2

Originator: Theorist; stance: MAINTAIN
Appendix A, said to show that ITE is 'consistent with' firm-level heterogeneous effects, does not support the baseline measure. D_it is 'any imports of firm i hit by a new tariff', which corresponds to the broad measure, not the HS4-matched baseline. The model has no behavior: nothing links δ_i to input shares, tariff rates, substitution possibilities or HS-code proximity. The coefficient B_t depends on size-weighted heterogeneity, which varies across products and countries and is plausibly correlated with ITE, yet the estimation treats it as a common γ_t. The common phase-in φ_t is incompatible with product-specific tariff timing. The model uses count-based shares, which equal the value-weighted object only if the covariance term vanishes, while the text argues the covariance amplifies. In addition, the model's own structure implies no ITE term before the tariffs (φ_t = 0 in 2017, Eq. 13), i.e. Γ0 = 0. Table 6 rejects Γ0 = 0 at the 1% level. The main text accommodates this by saying ITE also captures general supply-chain integration, which is outside the model. Eq. (13) also shows that the y/y coefficient identifies the increment B_tφ_t − B_{t−12}φ_{t−12}, not the level B_tφ_t, which the text and AVE treat loosely. The model therefore disciplines neither the pre-period term nor the post-period interpretation. There are also notational inconsistencies (r̃ vs r in δ̃, 'R̃_ict').
The appendix is an accounting identity, not a model of supply chains. Its own logic predicts no relationship between exposure and growth in 2017, but the data show a strong one, and the appendix does not explain it.
Severity: 4.3; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000024 / version 1

Originator: Theorist; stance: MAINTAIN
Inference is likely too optimistic. Standard errors are clustered at HS6, but the exposure measure is defined through HS4 headings (an exporter at HS6 p counts as exposed if it imports any tariffed product in H), so ITE and the residuals are correlated across HS6 products in the same HS4/HS2 and across the common tariff-schedule changes. With treatment varying largely at HS4 and section-time controls only at the section level, HS4 or section clustering is the natural level. Quarterly estimates with 7 interactions and several specifications are interpreted from significance patterns (e.g., 2018Q3 insignificant, 2018Q4 significant only in one column) without multiplicity caveats. The outcome is a log change that drops flows with zeros, ignoring the extensive margin, which is exactly where exit from exporting is claimed to matter.
Standard errors probably do not reflect how similar products in the same heading move together, so some significance claims may be overstated.
Severity: 3.5; confidence: 4.8
Late: False; later valid response opportunities: 4

### I000025 / version 1

Originator: Theorist; stance: MAINTAIN
Descriptive incidence statements are inconsistent or mislabeled. The abstract and Sec. 2.3 describe $900 'per worker' as the cost 'for all affected firms' or the 'typical affected firm', but Table 3 divides the tariff bill of affected firms by all workers in the sector. Converting this to 1.5% of the 'average wage bill' uses the pay figure for tariffed importers. The introduction says exporters with same-category exposure were '43% of exports and 24% of exporters', while Table 4 shows baseline 43% / 13% and 24% / 84% for the broad measure; narrow is '30%/11%' in the table versus 'close to one-third (10%)' in the text. Import value share is 11.2% in text and 11.5% in Table 1. The duty imputation assumes full pass-through and no adjustment from 2016 import bundles, even though the paper's argument is that firms adjust.
Some summary numbers in the abstract and introduction do not match the tables or mix different denominators, and the dollar-per-worker figure is not what the text says it is.
Severity: 3.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000026 / version 1

Originator: Data_Scientist; stance: MAINTAIN
ITE_p is a share of exporter counts, and its distribution and dependence on the exporter count N_p are never reported. Table 5 gives baseline mean 0.10 / SD 0.13 and narrow mean 0.04 / SD 0.07. For a non-negative share, SD above the mean implies strong right skew with a large mass at zero. For thin HS6 products (few exporters) the share takes only a few discrete values (0, 1/2, 1) and is sampling-noisy. The 'unexposed' comparison group (ITE≈0) is therefore likely dominated by thin or specialized products, or by products with no importing exporters. Their growth volatility and cyclicality plausibly differ from thick, high-N products. No evidence is shown on the share of zeros, the relation of ITE to N_p, or controls such as N_p×time or ITE estimated on a minimum-N sample. Because the identifying contrast is high versus near-zero ITE, differences in product thickness and volatility could generate the DiD without any tariff effect, and measurement error in ITE is heteroskedastic by N_p.
The 'unaffected' products used as a comparison group may mostly be niche products with very few exporters, which behave differently for reasons unrelated to tariffs. The paper does not show who is in the comparison group.
Severity: 5.0; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000027 / version 2

Originator: Data_Scientist; stance: NARROW
Table 4 (firm shares of 11%/13%/24%) and Table 5 (product-cell means of 0.04/0.10/0.56) are defined over different units and are not reconciled. The gap is expected if exposed firms export more HS6 lines, because the cell-level count share then weights firms by product scope. This does not contradict the count-share rationale, which concerns robustness to export-value outliers. But readers need to know the unit of observation and weighting of Table 5, and how ITE relates to the number of products per firm. This also bears on which moments feed Table 13.
The paper reports 24% of exporters exposed but an average product with 56% of exporters exposed. This is probably explained by exposed firms selling many products, but the paper should say so.
Severity: 2.8; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000028 / version 2

Originator: Data_Scientist; stance: NARROW
The join between 2016 firm import transactions and the 2018–19 tariff lists is not documented with respect to HS vintage. Section 2.1.2 matches 8-digit lines directly, footnote 20 notes the 2017 revision affecting hundreds of 6-digit codes, and footnote 34 says import codes were merged without concording. The authors state that restricting to unchanged import codes gives similar results, but the result is not shown. The paper should state the vintage of the 2016 import codes and show the check, especially for the narrow same-HS6 measure.
Product codes changed in 2017 and the paper matches older import records to later tariff lists by code. The authors say a check gives similar results, but they do not show it.
Severity: 2.5; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000029 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The outcome data are not documented well enough to assess measurement. The paper does not state which Census public-use series is used (domestic versus total exports, so whether re-exports of foreign goods are included), the valuation basis, how tiny and outlying flows are handled (log-change SD is 1.27 against means of about 0.02), or how many HS6 products and country-product-month cells remain after dropping changed HS codes and non-positive flows. Re-exports would not be affected by the supply-chain channel in the same way as domestic production. No attrition table is given for the sample-selection steps (unchanged HS6 codes only, positive in both t and t−12). The sample counts are rounded for disclosure only.
It is unclear exactly which export figures are used, whether re-exports and tiny shipments are included, and how many observations each cleaning step removes. This limits how far readers can trust the outcome data.
Severity: 3.0; confidence: 4.5
Late: False; later valid response opportunities: 2

### I000030 / version 1

Originator: Theorist; stance: MAINTAIN
The cross-measure ordering that the paper uses to argue that tighter linkage matters more is largely generated by the pre-period coefficients, not by post-tariff behavior. Pre-period Γ0 (Table 6) rises monotonically with narrowness: broad 0.058, baseline 0.077, narrow 0.087. Post-only Γ1 (Table 7) is not monotone: broad −0.044, baseline −0.035, narrow −0.053. The implied DiD (Γ1−Γ0) is about −0.10, −0.11 and −0.14. This matches the pooled estimates in Table 9 (−0.114, −0.117, −0.132). The gradient in the DiD therefore comes from the 2017 growth premium, not from the post-tariff response. In the post-only cross-section the baseline (HS4) measure has the smallest effect and the broad measure a larger one than baseline, which is the opposite of 'linkage tightness drives the effect'. The nested-measure design is presented as the test of the supply-chain mechanism (Sec. 3.1, 4.2.1). If its discriminating variation is pre-period heterogeneity, it cannot support the mechanism claim. It would instead indicate that the measures differ in their 2017 cyclical or trend loadings.
The paper argues that closer import-export links produce bigger effects. But the ordering across exposure measures appears before the tariffs, in 2017. After the tariffs, the ordering does not follow link tightness. So the evidence for the supply-chain mechanism is weaker than it looks.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000031 / version 1

Originator: Theorist; stance: MAINTAIN
The headline and the AVE assume that the effect is linear in ITE. The abstract compares products 'relative to products with no exposure', and Table 13 evaluates the effect at the mean and at mean+SD. The regressor is a share with SD at or above its mean for the baseline and narrow measures (0.10/0.13 and 0.04/0.07). It is therefore highly right-skewed, so the slope can be driven by a thin high-ITE tail, and by thin-product cells where the share is noisy. No binned, piecewise or semiparametric dose-response is shown, and no test of linearity or monotonicity. The 'no exposure' comparison and the mean+SD figures rest on linear extrapolation. Under a convex or threshold response, the effect at the mean could differ from the slope-implied effect.
The paper assumes each extra bit of exposure does the same damage. With very skewed exposure, a few highly exposed products could drive the estimate, and the 'typical product' number might not hold.
Severity: 3.0; confidence: 4.8
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 15

Total tokens: 1796615

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
