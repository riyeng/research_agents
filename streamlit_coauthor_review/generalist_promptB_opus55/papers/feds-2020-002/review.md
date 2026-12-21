# Referee Report

**Manuscript:** "Monetary Policy and Birth Rates: The Effect of Mortgage Rate Pass-Through on Fertility" (Cumming and Dettling, FEDS 2020-002)

---

## 1. Summary

The paper asks whether monetary policy, transmitted through mortgage interest rates, affects household fertility.

**Setting.** The paper uses the 2008–09 Bank Rate cuts in the UK, a cumulative 4.5 percentage point reduction. It exploits the UK's short fixed-rate periods and high early-repayment penalties. These features mean a household's exposure to the cut depended on whether it was on an adjustable rate or, if not, on when its fixed period expired.

**Data and design.**
- Births come from ONS vital statistics for England and Wales, dated to quarter of conception.
- Mortgages come from the FCA Product Sales Database, covering 2005–2008 originations.
- Data are aggregated to 343 local authority × 3 age-group × 12 quarter cells (2008Q3–2011Q2).
- The authors construct a "simulated exposure" measure: the share of mortgagors on an adjustable rate in each quarter, based only on mortgages outstanding in June 2008, multiplied by the 2001 Census ownership rate (Eq. 1).
- Log birth rates are regressed on exposure × cumulative change in Bank Rate (Eq. 2). The model includes LAU, age, and quarter fixed effects, time-invariant cell-level controls, and local unemployment and house prices.

**Main findings.**
- The headline coefficient is 0.0513 (Table 4, col. 1). This implies a 5% increase in births per 1pp cut for fully exposed groups and about 2% at mean exposure.
- Effects are larger for lower-income, higher-LTI, and higher-LTV groups (Table 5).
- The event study shows no clear pre-trends (Figure 5).
- A counterfactual suggests the UK would have had a "baby bust" absent the policy (Table 7, Figure 6).
- Simulations vary the ARM share (Figure 7).
- A descriptive UK–US comparison is offered (Figures 1, 8).

**Assessment.** The question is novel and interesting. The data are unusually rich. The institutional setting is well suited to studying cash-flow pass-through. However, as currently specified, the empirical design does not isolate the reset-timing variation the paper claims as its source of identification. Several of the aggregate and policy conclusions rely on extrapolations the design cannot support. I view the paper as promising but in need of substantial further work on identification, specification, and interpretation.

---

## 2. Strengths

1. **Original question.** Linking mortgage cash-flow pass-through to fertility connects two literatures:
   - the cash-flow channel of monetary policy (Di Maggio et al., Flodén et al., La Cava et al.);
   - the economics of fertility and the business cycle (Dettling and Kearney; Schaller; Lovenheim and Mumford).

   To my knowledge, this is a new outcome in the monetary transmission literature.
2. **Institutional setting.** Short fixed periods, prepayment penalties of 2–5%, and refinancing concentrated at reset (Section 3) generate plausibly predetermined variation in when households receive the rate cut. The example of two households refinancing in October 2006 with 2- versus 3-year fixes (p. 12) is a clear and compelling thought experiment.
3. **Data quality.** Near-universe administrative data on both births (with conception dates) and mortgage originations is a real asset. The simulated, frozen-at-June-2008 exposure measure is a sensible way to avoid endogenous post-shock refinancing and purchases.
4. **Transparency on limitations.** The paper is generally candid about limitations, including tempo versus quantum effects, out-of-sample extrapolation to 100% exposure (fn. 26, 30), and general equilibrium effects (fn. 32).

---

## 3. Major Comments

### 3.1 The specification does not isolate reset-timing variation

**What the paper claims.** The introduction (p. 3) states that "identification arises from variation in the timing of resets across LAU-age groups."

**What the regressor actually captures.** The regressor exposure_lat × ΔBankRate_t combines two distinct sources of variation:

- **(a) The cross-sectional level of exposure, interacted with a common time shock.** Exposure is mechanically the product of the adjustable-rate share and the ownership rate (Eq. 1). It therefore varies strongly with ownership, age, and income. Mean exposure is 17% for ages 16–24 versus 49% for 35–44 (Table 2).
- **(b) Within-cell growth in exposure as fixed periods expire.** Only this component reflects reset timing.

Because ΔBankRate rises from 0 to 4.5 within two quarters and is then flat, much of the identifying variation is simply "high-ownership/older cells versus low-ownership/younger cells, before versus after late 2008." Any shock in that window that differentially affected owners versus renters, or age groups, would load onto β1. Examples include:
- recession incidence;
- the credit crunch;
- differential house-price wealth effects;
- changes to benefits and tax credits.

**Problems with the current specification.**
- Table 4 never includes **age × quarter fixed effects**, despite large age differences in exposure and well-documented age-specific cyclical fertility.
- The control "ownership × ΔBankRate" is mentioned only in fn. 27 ("results available upon request").

**Requested analyses.** I would ask the authors to:
- add age × quarter FE;
- add ownership-rate × quarter FE, i.e., flexible interactions, not just a single interaction with ΔBankRate;
- ideally add region × age × quarter FE;
- decompose the regressor into (i) baseline exposure_la,2008Q2 × ΔBankRate_t and (ii) the increment from scheduled resets, [exposure_lat − exposure_la,2008Q2] × ΔBankRate_t. Then show that β on (ii) carries the result.

If the result survives conditioning on flexible ownership and age time trends, the paper's identification claim would be substantially strengthened.

### 3.2 Time-invariant controls cannot address time-varying confounding

The paper repeatedly emphasizes "a host of controls" for contract terms, tenure, LTV, LTI, income, and education (pp. 5, 16–17). These are all measured at baseline and enter as levels. They are therefore collinear with LAU × age FE in column 2 (Table A1, col. 2 drops them). It is unsurprising that β1 is unchanged.

The relevant threat is that these characteristics predict **differential fertility trends** over 2008–2011. The paper's own Table A1 makes this concern concrete:
- "ARM at origination" has a large, highly significant positive coefficient on birth rates (0.0397***);
- seasoning and term-length shares are large and significant;
- this indicates that mortgage-contract characteristics sort with fertility.

**Requested analysis.** The natural remedy is to interact the key baseline characteristics with quarter dummies and report how β1 moves. The key characteristics are:
- ARM-at-origination share;
- vintage/seasoning shares;
- first-time-buyer share;
- LTV/LTI bins;
- income percentiles.

### 3.3 Vintage-correlated confounders: home purchase timing and negative equity

Reset timing is determined by origination vintage and fixed-term length. Both are plausibly related to fertility dynamics.

- **Life-cycle timing.** Households commonly buy and move before having children. Cells with more 2005–06 originations (resetting in 2008–09) are at a different point in the post-purchase fertility profile than cells with more 2007–08 originations. Time-invariant seasoning shares do not capture this; an event-time-since-purchase profile would.
- **Wealth shocks.** Mortgages originated in 2007–08, near the house-price peak, at high LTVs were more likely to be in negative equity in 2009. Those mortgages also reset later. By the paper's own Table 7 (and Dettling and Kearney), house-price wealth shocks reduce owners' fertility. Low-exposure cells may therefore have experienced larger adverse wealth shocks. That would bias β1 upward.

The control "house price × ownership" does not address vintage-specific equity losses. I suggest:
- constructing a cell-level measure of house-price change since origination (or simulated current LTV) and controlling for it, interacted with time;
- providing balance tests showing that the share of resets scheduled in each quarter is uncorrelated with pre-period fertility levels and trends, conditional on fixed effects.

**Term-length choice.** The claim that contract choice reflects yield-curve slope rather than borrower characteristics (Section 3, citing Cumming 2018) is important but is asserted rather than shown here. It addresses the ARM-versus-fixed margin. It does not address the 2- versus 5-year term-length margin. A household anticipating children might rationally prefer a longer fix for payment certainty. Some evidence on this margin, for example from the known-period sample, would help.

### 3.4 The event study needs strengthening and reconciling

**Inference choices.** Figure 5 reports 99% confidence intervals. Two of twelve pre-period coefficients are nonetheless significant. Using 99% bands makes the pre-trend test less stringent. Please report 95% bands and a joint F-test of pre-period coefficients.

**Exposure measured mid-window.** Exposure is measured in 2008Q2 using mortgages originated 2005–2008. For pre-period quarters (2005–2007), the exposure measure is partly constructed from mortgages taken out during the pre-period itself. Those may be endogenous to contemporaneous fertility, for example households buying after a birth. This complicates interpretation of flat pre-trends.

**An unused placebo.** Bank Rate *rose* by roughly 1.25pp between mid-2006 and mid-2007. If the cash-flow mechanism operates symmetrically, high-ARM cells should show relative fertility declines in that period. This is a natural and informative placebo/symmetry test. Flat pre-trends during a rate-hiking period are in some tension with the mechanism unless asymmetry is argued.

**Magnitude inconsistency.** The event study implies 15 additional births per 1,000 women at 100% exposure by 2011, and 3.6 per 1,000 at mean exposure (fn. 30). Against a mean birth rate of about 21, that is roughly a 17% effect at the mean. The headline estimate implies roughly 0.36 × 0.0513 × 4.5 ≈ 8%. Please reconcile.

**Sample-window error.** The text states divergence occurs "through to the end of 2013," but the estimation window is stated as 2005Q1–2011Q4.

### 3.5 A sharper, higher-frequency design is available

The data permit a much more direct test of the mechanism. The authors observe each mortgage's scheduled reset date. They could therefore construct an event study in **event time relative to scheduled reset**, comparing cells or cohorts whose resets fall in adjacent months or quarters. They could also exploit the difference between pre-cut and post-cut resets: households resetting in mid-2008 received less benefit than those resetting in mid-2009.

**Monthly timing test.** Relatedly, the response appears very fast. Table 7 col. 3 and Figure 5 show divergence from late 2008, within weeks of the first cut. It would be reassuring to show at monthly frequency that the conception response lags actual payment changes, including the SVR pass-through lag, rather than coinciding with the general recession onset.

**Dose-response.** Rather than a binary adjustable share, the authors could use the simulated £ payment reduction per household (already computed for Table 1) as the treatment. This would:
- give a direct elasticity with respect to cash flow;
- allow a dose-response test;
- make the comparison to the income-elasticity literature (p. 20) cleaner.

### 3.6 Aggregate counterfactuals rely on a missing-intercept assumption

The cross-sectional design identifies **relative** effects. The counterfactuals in Section 5.4.1 (Table 7 col. 3, Figure 6) and the "14,500 additional babies" figure assume that zero-exposure cells were unaffected by monetary policy. They also assume the quarter fixed effects represent the no-policy path.

- **What the quarter FEs actually represent.** Under the paper's own linear specification, the quarter FEs capture the path of (extrapolated) zero-exposure cells, which are disproportionately young renters. The swing in θ_t from +2–5% to −4 to −10% between Table 7 cols. 2 and 3 is driven by this extrapolation.
- **Why this is not a "no monetary policy" counterfactual.** Setting ΔBankRate = 0 while retaining θ_t estimated *under* the policy does not correspond to an economy without monetary easing. Effects on renters through employment, house prices, and rents are embedded in θ_t.
- **The "lower bound" claim is not established.** Fn. 32 acknowledges this partly. But the "lower bound" claim (p. 8) does not follow: GE effects on renters could be negative, for example via house prices, per the paper's own Table 7.

I recommend:
- substantially toning down the "prevented a baby bust" language in the abstract and conclusion;
- presenting these exercises explicitly as partial-equilibrium illustrations conditional on stated assumptions.

**Figure 7 and the "300 percent" statement.** The same caution applies here. The statement on p. 7 and p. 19 that moving from 25% to 75% exposure "increases responsiveness by 300 percent" is a mechanical consequence of linearity in exposure, not an estimated feature. The authors should test for nonlinearity, for example with exposure bins interacted with ΔBankRate, before drawing such conclusions.

The threshold at which the birth-rate change turns positive is given as 30% in the introduction (p. 4) and 25% in Section 5.4.2.

### 3.7 Measurement of exposure

- **Cohort mismatch.** Ownership rates are taken from the 2001 Census by age group (Eq. 1). Those aged 16–24 in 2001 were 23–31 in 2008, so the age-group ownership rates describe different cohorts. For the youngest group this is a severe mismatch. Please discuss, and consider using the 2011 Census or a cohort-shifted measure as a robustness check.
- **Age matching.** Lead-borrower age is matched to mother's age (or father's age in Table 6 col. 1). Joint mortgages, partner age gaps, and the coarse age bins (16–24, 25–34, 35–44) all imply misclassification across cells. Please quantify how much exposure varies under alternative assignment rules, such as splitting weight across adjacent bins.
- **Imputed initial periods.** 52% of fixed-rate mortgages are missing the initial period, which is imputed by ordered probit (Appendix 6.1.1). Since reset timing *is* the identifying variation, this is central rather than peripheral.
  - Table A3 shows the known-period sample differs noticeably in its initial-period distribution: 8.5% versus 3.0% at 1 year or less, and 25.0% versus 28.1% at 4+ years.
  - It also differs in SVR share: 25.8% versus 19.8%.
  - The exclusion check (Table 6 col. 3) lowers β1 to 0.045. Please explain how a "known-period" sample can exclude missing periods while N remains 12,348.
  - Please also report how much of the within-cell variation in exposure growth comes from imputed versus observed terms.
- **Other definitional issues.**
  - Clarify whether Figure 4's 15–43% range refers to mortgagors or households. Table 2 reports household exposure ranging from 3% to 44%.
  - The ownership denominator is households, while the birth rate is per woman.
- **Behaviour after reset.** After reset, many households refinanced into new fixed deals (Section 3). The treatment is therefore better described as "payment reduction at reset" than "being on an ARM." Credit tightening in 2009 meant some high-LTV borrowers remained on the SVR. This heterogeneity in realized pass-through should be discussed and, ideally, measured.

### 3.8 Estimation and inference details

- **Weighting.** Weighting log birth-rate regressions by the number of births weights on a function of the outcome. Weighting by female population is the conventional and more defensible choice. The unweighted result (Table 6 col. 5) helps, but population weights should be the baseline or at least reported.
- **Lag structure.** The text writes the outcome as birthrate_{t+3} but says variables are matched "to the quarter of conception" (p. 15). Please state precisely what lag separates the measurement of exposure and Bank Rate from the conception quarter, and justify it.
- **Inference with one aggregate shock.** The identifying time-series variation is a single common shock. Standard errors clustered by LAU are very small (t ≈ 12). I suggest:
  - randomization or permutation inference that reassigns reset schedules across cells;
  - wild cluster bootstrap;
  - allowance for spatial correlation, e.g., clustering at the region level or using Conley standard errors.
- **Sample construction.** The paper says LAUs with any cell below ten observations are dropped (p. 15). Yet N = 343 × 3 × 12 = 12,348 in all main columns. Please clarify whether any LAUs were dropped and whether the panel is balanced.
- **Table 4 presentation.** The fixed-effect indicator rows are ambiguous about which columns include which controls. Column 3 (LAU × quarter FE) raises β1 by about 24%, which is not "little changed" as stated.

### 3.9 Heterogeneity claims require formal tests

Table 5 is interpreted as showing that lower-income, high-LTI, and high-LTV groups respond more. Using the reported standard errors:

| Split | Coefficients (SE) | Implied difference (approx. SE) | Significant? |
|---|---|---|---|
| Income | 0.0708 (0.0072) vs 0.0557 (0.0077) | ~0.015 (~0.011) | No, at conventional levels |
| LTV | 0.0585 vs 0.0433 (0.0116) | — | No |
| LTI | — | — | Appears significant |

Please report formal tests of equality, e.g., a pooled interacted model.

Two further points:
- Both income-split coefficients exceed the pooled estimate. This suggests the between-group variation removed by splitting matters, which connects back to Comment 3.1.
- These are ecological splits at the LAU-age level. Inference about "families who are liquidity constrained" should be framed accordingly.

### 3.10 Magnitudes and plausibility

The implied elasticity is large. A 1.7%-of-income cash-flow increase raises births by 5% among exposed households, an elasticity near 3. That is toward the upper end of the comparisons listed on p. 20, several of which are closer to 1. Moreover, scaling to the full 4.5pp cut implies roughly a 23% increase in conception rates among fully exposed households.

The paper should engage more directly with this plausibility question. It should also discuss why a temporary-but-persistent cash-flow change of this size would produce effects comparable to permanent income shocks.

**Back-of-the-envelope arithmetic.** £11,000 × 14,500 ≈ £160m, not £130m (p. 6). Please also clarify the basis for treating costs of raising a child as net new spending.

### 3.11 Alternative explanations specific to the UK in 2008–2011

Quarter FE absorb national shocks. Shocks that differentially affected high- versus low-ownership or income groups would not be absorbed. I encourage the authors to discuss and, where possible, control for:

- **Changes to child-related benefits and tax credits.** If these were means-tested and differentially affected lower-income renters (low-exposure cells), they could confound β1. I believe the Health in Pregnancy Grant was introduced in 2009 and later withdrawn, but the authors are better placed to catalogue relevant measures.
- **Migrant composition.** Rising births to non-UK-born mothers over this period may be concentrated among renters and in particular LAUs. Estimates restricted to UK-born mothers, if the registration data permit, would address this.
- **Differential recession incidence.** Job losses may have hit young renters harder than owners. Beyond LAU unemployment, age-specific local labour-market controls would help.

### 3.12 UK–US comparison

Section 5.4.3 and Figures 1 and 8 are suggestive but cannot support causal conclusions. The two countries differed in many relevant respects:
- severity of the housing bust and foreclosure exposure;
- labour-market dynamics;
- pre-existing fertility trends;
- immigration;
- the timing of policy-rate cuts.

On the last point, the description of Fed cuts as occurring "in late 2007 and early 2008" by "the same amount" should be checked. The easing cycle extended through December 2008. Also, the claim that the US had fewer ARMs is not a direct test of the mechanism.

I recommend presenting this section as motivating descriptive evidence only. The conclusion's statement that more US households obtaining lower rates would have averted a severe baby bust should be softened.

### 3.13 Tempo versus quantum and broader claims

The evidence for completed-fertility effects is thin. It rests on survey expectations and visual inspection of Figure 8. Possible additions:
- extending the outcome window beyond 2011, acknowledging contamination from new mortgage choices;
- examining whether effects are concentrated in first versus higher-order births, where data allow.

The policy discussion (pp. 7–8) on labour supply, dependency ratios, and the natural rate of interest is speculative relative to the evidence presented and could be condensed.

---

## 4. Minor Comments

**Text errors**
- p. 16: "casual interpretation" should be "causal interpretation."
- p. 19: "As shown in Figure 4, all of the changes to Bank Rate…" should refer to Figure 2 or 3.
- p. 23: "Column 1 of Table 6 displays the results" should be Table 7.
- Fn. 29: levels results are in Table 6 col. 4, not Table 5 col. 5.
- Table 7: two columns are labelled "(2)."

**Data description inconsistencies**
- Table 3 reports median house price as 18.46 (£1000s), while the text reports £180,460. Please fix the units.
- p. 17: the seasoning description ("13 percent in the third, and under 2 percent in the third or later year") is internally inconsistent.
- The introduction says about half of mortgagors had rates "directly tied to the policy rate." Table A3 implies about 41% non-fixed in July 2008, including SVR, which has only partial (two-thirds) pass-through (Table 1 note). Please be precise about pass-through by contract type.
- The introduction cites a mean payment fall of "over £1,000 a quarter." The distribution is highly skewed (median £766), so reporting the median alongside the mean would be more informative.

**Framing and transparency**
- The data cover England and Wales only. Referring to the analysis as "UK" throughout risks confusion, particularly in the aggregate counterfactuals.
- Fn. 27 and several other analyses are "available upon request." Results central to identification should appear in the paper or appendix.

**Figures**
- Figure 6's legend (dotted/dashed/solid) is inconsistent with the text description ("solid line"). Please clarify.
- Figure 7's horizontal axis is described as "horizontal access."

---

## 5. Recommendation

The paper addresses a novel and policy-relevant question with excellent data and a well-chosen institutional setting. However, the core specification does not cleanly isolate reset-timing variation from cross-sectional differences in ownership, age, and contract vintage. These dimensions plausibly carry differential fertility trends during the Great Recession. The aggregate "baby-bust prevention" conclusions also rest on extrapolation that the relative-effects design cannot deliver.

**Priority revisions:**
1. Flexible age × time and ownership × time fixed effects, plus a decomposition isolating within-cell reset-driven exposure growth (3.1–3.2).
2. Treatment of vintage-related confounders, especially negative equity and post-purchase fertility dynamics (3.3).
3. A strengthened event study, including the 2006–07 rate-hike placebo and ideally a reset-date event-time design (3.4–3.5).
4. Reframing of the aggregate counterfactuals and US comparison (3.6, 3.12).
5. Greater transparency on the imputed initial-period data that drive the identifying variation (3.7).

I would recommend **major revision**. If the core estimate survives these tests, the paper would make a valuable contribution.