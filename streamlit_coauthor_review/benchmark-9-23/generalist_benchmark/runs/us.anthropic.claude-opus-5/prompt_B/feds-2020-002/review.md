# Referee Report

**Manuscript:** "Monetary Policy and Birth Rates: The Effect of Mortgage Rate Pass-Through on Fertility"
**Authors:** Fergus Cumming and Lisa Dettling (FEDS 2020-002)

---

## 1. Summary

The paper asks whether pass-through of monetary policy to mortgage interest rates affects household fertility. The setting is the UK during the 2008–09 monetary easing, when Bank Rate fell 4.5 percentage points. The authors exploit a distinctive institutional feature of the UK mortgage market: nearly all mortgages are short-horizon products (typically 2–5 year initial fixed or tracker periods) that revert to a Standard Variable Rate, with prohibitive prepayment penalties during the initial period. Consequently, whether a household's payment fell immediately, later, or not at all was largely determined by the origination date and initial-period length chosen before the shock.

The empirical design aggregates the universe of births in England and Wales (ONS Vital Statistics), dated to quarter of conception, to the local authority (LAU) × age-group × quarter level, and merges these with a *simulated* measure of "exposure" — the share of households in a cell on an adjustable rate — constructed from the FCA Product Sales Database using only the stock of mortgages as of June 2008 and their contractual reset dates, scaled by 2001 Census home-ownership rates. The key regressor is exposure × cumulative change in Bank Rate, in a specification with LAU, age-group, and quarter fixed effects plus a rich set of LAU × age-group mortgage/demographic controls and time-varying local unemployment and house prices (equation 2).

Main findings: a 1 pp fall in Bank Rate raises birth rates by about 5 percent among fully exposed groups (Table 4, col. 1: 0.0513), roughly 2 percent at the mean exposure share. Effects are larger for lower-income, higher-LTI, higher-LTV groups (Table 5), consistent with liquidity constraints. An event-study version (Figure 5) shows no differential pre-trends over 2005Q1–2008Q1. Counterfactual simulations (Figures 6 and 7) suggest the UK would have experienced a Great Recession "baby bust" absent easing, and that the change in birth rates turns positive once roughly 25–30 percent of mortgages are ARMs — above the US floating-rate share.

---

## 2. Overall Assessment

This is a creative, well-executed, and genuinely novel paper. The institutional setting is close to ideal for the question, the data are of high quality, and the identification strategy is thoughtfully constructed with attention to the most obvious endogeneity threats (the "simulated exposure" device is exactly right). The paper is well written and the exposition of the UK mortgage market (Section 3) is unusually clear and useful.

My reservations are not about the core idea but about (i) the magnitude of the estimated effects, which strike me as implausibly large relative to the size of the cash-flow shock and relative to the paper's own benchmark literature; (ii) an important internal inconsistency between the reported elasticities and the aggregate counterfactuals; (iii) some unresolved specification/inference issues (in particular the near-collinearity of exposure with a group-specific time trend, and the absence of a placebo group); and (iv) a series of counterfactual and cross-country exercises in Section 5.4 that are substantially weaker than the core analysis and, as written, oversell the conclusions. With serious attention to (i)–(iii) and a substantial toning down or reworking of (iv), this could be a strong publication in a good general-interest or field journal.

---

## 3. Importance and Originality

The question is original and important. To my knowledge no prior paper links monetary policy pass-through to fertility using administrative micro-data. The paper sits at the intersection of two active literatures — mortgage rate pass-through to consumption (Di Maggio et al. 2017; Flodén et al. 2017; La Cava et al. 2016) and the cyclicality of fertility (Dehejia and Lleras-Muney 2004; Dettling and Kearney 2014; Schaller 2016) — and makes a plausible claim to novelty in both. The framing in terms of ARM vs. FRM prevalence and monetary transmission (Auclert 2019; Rubio 2011; Calza et al. 2013) is appropriate and gives the paper broader macro relevance than a narrow fertility paper would have.

The claim in the introduction (p. 6–7) that the results reveal a "supply-side" mechanism for monetary policy, and that changes in completed fertility could affect the natural rate via dependency ratios (citing Lisack et al. 2017; Rachel and Smith 2017), is intriguing but is asserted rather than demonstrated. I would recommend keeping this but flagging it more explicitly as speculative.

---

## 4. Conceptual Framework

Section 2 is compact and adequate for the purpose. Two comments:

**(a) The framework does not discipline the empirics.** The model discussion (Becker 1960; Hotz et al. 1997) delivers only the qualitative prediction that lower payments raise fertility, with tempo/quantum effects depending on permanence and liquidity constraints. It would be valuable to be more explicit about what magnitude a reasonable calibration would imply. This matters because the estimated effects are large (see §7 below): a back-of-the-envelope that maps a £258/quarter payment reduction (1.7 percent of income) into a fertility response, using standard income elasticities, would help the reader judge plausibility.

**(b) The treatment of the real rate is too quick.** Footnote 12 dismisses the intertemporal channel on the grounds that real-rate variation was smaller than nominal and would affect all families. But the *relative* price of children over time is affected by the real rate for mortgagors and non-mortgagors alike, and the quarter fixed effects absorb only the common component. More importantly, the paper's own argument that the shock was perceived as permanent (p. 9) sits somewhat uneasily with the claim that mortgage payments fell — a permanently lower policy rate implies a permanently lower payment stream, which is a large wealth effect for ARM holders. The authors should state more clearly whether they interpret their estimate as a cash-flow effect, a wealth effect, or a combination, since the interpretation of the liquidity-constraint heterogeneity in Table 5 depends on this.

**(c) Composition of the mortgagor vs. non-mortgagor margin.** The exposure measure multiplies the ARM share among mortgagors by the 2001 home-ownership rate. But the "no mortgage" group pools renters and outright owners, and renters are affected by monetary policy through rents, which respond to landlord financing costs and to house prices. If rents in high-ARM-share areas responded differently, the control group is contaminated. This deserves a sentence and, ideally, a check using local rent data.

---

## 5. Data and Measurement

The data are a genuine strength. The PSD covers essentially the universe of originations, and the Vital Statistics data give exact conception dates. The construction procedure is documented carefully in the Data Appendix, and the authors are commendably transparent about imputation.

Concerns:

**(a) Missing initial periods are a first-order measurement issue.** The Appendix states that **52 percent** of fixed-rate mortgages are missing the initial period, and this field is the single most important input into the exposure measure (it determines the reset date). The authors impute with an ordered probit and, alternatively, drop the missing observations (Table 6, col. 3, where the coefficient falls from 0.0513 to 0.0449). Tables A3–A4 are helpful but they compare *marginal* distributions; they do not establish that reset timing is missing at random *conditional on* the LAU × age cell, which is the relevant dimension for this design. Two additional checks would strengthen the paper considerably:
- Report the share of each LAU × age cell whose exposure is imputed, and show the main estimate interacted with (or split by) high vs. low imputation intensity.
- Since reporting appears to be lender-specific, show that lender market shares are uncorrelated with LAU-level fertility trends, or instrument/reweight accordingly.

**(b) The 2001 Census ownership rates are eight years stale.** Footnote 21 argues a lag is desirable to avoid endogeneity, which I accept in principle, but 2001 ownership rates by age group are a poor proxy for 2008 ownership in a period of large housing-market change, particularly for the 16–24 group where ownership collapsed. Measurement error here attenuates and, if it is differential across LAUs (e.g., London), could bias. The 2011 Census became available; a check using 2011 (or the English Housing Survey) as a robustness exercise, even if lagged endogeneity is a concern, would be reassuring.

**(c) Missing stock of pre-2005 mortgages.** The authors estimate the PSD flow 2005–2008 covers 80–85 percent of the stock, and the missing loans are virtually all on the SVR (i.e., exposed). This means exposure is understated by an amount that varies across cells; Table 6 col. 2 addresses this with a backward-aging imputation from 2015 stock data and finds no change, which is reassuring, but the identical point estimate (0.0513) to three decimals in column 2 is surprising and should be verified — is this a typo, or does the imputation genuinely leave the estimate unchanged?

**(d) Age matching.** The PSD records the "lead borrower" age but not sex. The baseline assigns this to the mother; column 1 of Table 6 uses father's age and finds a slightly larger coefficient. Given that in the UK the lead borrower is disproportionately male and higher-earning, the mother's-age assignment introduces systematic mismatch. I would recommend making the father's-age version (or a version that uses the couple's mean age) the baseline, or at least reporting both prominently.

**(e) Payment change table.** Table 1 is informative, but the header "Impact of a 100bp fall in mortgage interest rates" for Panel 1 and the text's statement that a 1 pp fall reduces payments "£258 per quarter on average, equivalent to 1.7 percent their household income" (p. 20) are inconsistent with the earlier claim on p. 3 that a 1 pp drop lowered payments "by 12 percent on average" — Table 1 reports 9.5 percent. Please reconcile.

---

## 6. Empirical Strategy, Identification, and Inference

**(a) The identifying variation is essentially a group-specific trend in exposure.** This is my central methodological concern. Bank Rate fell almost entirely between October 2008 and March 2009 and was flat at 0.5 percent thereafter. Therefore, over the 2008Q3–2011Q2 sample, $\Delta\text{bankrate}_{2008Q2,t}$ is close to a step function that is constant from 2009Q2 onward, and the interaction $\text{exposure}_{lat} \times \Delta\text{bankrate}$ is, post-2009Q2, essentially proportional to $\text{exposure}_{lat}$ — which is mechanically rising over time in every cell as fixed periods expire. In other words, $\beta_1$ is identified largely from the *rate at which exposure grows* in a cell interacted with a common post-period, not from the timing of the rate cuts per se. This has two implications:

1. The design is much closer to a "differential exposure growth × post" DiD than the paper's framing suggests. Any omitted variable that makes cells with faster exposure growth (i.e., cells where more 2006-vintage 2-year and 3-year fixes were concentrated) also have differentially growing birth rates over 2009–2011 will be attributed to monetary policy. Exposure growth is determined by the *vintage composition* of mortgages in the cell, which is a proxy for the local house-purchase/remortgage boom of 2005–2007. Areas with intense 2006–07 transaction activity may differ in unobserved ways (in-migration of young families, new housing construction, composition of the female population) that affect birth rates in 2009–2011. The LAU × quarter fixed effects in column 3 help but do not solve this, because the variation there is within-LAU across age groups, and age-composition shifts are precisely a concern.

2. It would be very helpful to see a specification that isolates the *high-frequency* timing variation more sharply — e.g., restricting attention to the 2008Q3–2009Q2 window (partly done in Table 4 col. 4) but with *cell-specific linear trends* in exposure partialled out, or using as the regressor the *innovation* in exposure (the quarterly reset flow) rather than the level, with cell-specific trends included. If $\beta_1$ survives the inclusion of LAU × age-group linear time trends, I would be considerably more confident.

**(b) The event study needs to be reconciled with the main specification.** Figure 5 is the paper's strongest defence and is encouraging. But (i) it is estimated in levels while the baseline is in logs, and the magnitudes are not directly comparable to Table 4; (ii) the text (p. 22) says the gap grows "from essentially zero in 2005-2008 to 15 additional births per 1000 women by 2011," which — even scaled to mean exposure of 3.6 per 1,000 on a base of 21 — implies a ~17 percent increase in the birth rate by 2011, versus the 7.5 percent cumulative figure quoted in the abstract/introduction. These numbers need to be reconciled explicitly; (iii) the figure is not reproduced with coefficient values, and the statement "only 2 of the 12 coefficients are statistically different from zero" at the *99 percent* level is weaker evidence of no pre-trend than it sounds — two of twelve significant at 1 percent is more than one would expect by chance. Please report a formal joint test of the pre-period coefficients and a test of a pre-period linear trend.

**(c) Inference.** Standard errors are clustered at the LAU level (343 clusters), which is appropriate for the cross-sectional dimension. However: (i) the treatment variable has an important *common* time-series component ($\Delta$Bank Rate is a single national time series), so the effective number of independent treatment shocks is small; some discussion of, or robustness to, two-way clustering (LAU and quarter) or wild-bootstrap inference would be appropriate. (ii) The reported t-statistics are extremely large (0.0513/0.0042 ≈ 12). Such precision in an aggregated fertility regression invites scrutiny; a randomization/permutation inference exercise (randomly reassigning exposure profiles across LAU × age cells) would be a persuasive check.

**(d) Weighting and specification.** Regressions are weighted by births in the cell, so London and large urban LAUs dominate. Table 6 col. 5 shows the unweighted estimate (0.0473) is similar, which is good. It would still be useful to know whether the result is driven by particular regions (e.g., is it robust to dropping London?).

**(e) Controls that may be "bad controls."** $X_{la}$ includes LTV, LTI, tenure, and income measured in 2008Q2 — these are fine as pre-determined. But $E_{lt}$ includes contemporaneous local house prices and unemployment, which are themselves partly *outcomes* of the mortgage-payment shock (Cumming 2018 shows local employment responds to mortgage cash flows). Conditioning on them may therefore remove part of the treatment effect — the authors acknowledge this in the introduction (arguing their estimate is a lower bound), but it should be stated in Section 4.2 as well, and a specification without $E_{lt}$ reported.

**(f) No placebo outcome.** A natural and cheap falsification test would be to examine an outcome that should *not* respond to mortgage payments in the same way — for example, deaths, marriages, or (better) birth rates among a demographic group that is mechanically unexposed but co-located, or births to mothers in the same LAU whose partners are in a non-owning income bracket. The paper has no placebo. I strongly recommend adding one.

**(g) Anticipation/strategic timing.** The argument on p. 5 and p. 18 that only 10 percent of households expected rate falls, so anticipation is implausible, is convincing regarding *strategic* selection. But the relevant concern is not anticipation of policy; it is that couples planning children choose particular contract lengths or remortgage at particular times for reasons correlated with fertility timing (e.g., remortgaging to release equity ahead of a planned birth). The controls for initial ARM choice, tenure, and purchase/remortgage status are helpful. A direct test — e.g., showing that initial-period length is unrelated to *subsequent* fertility in a pre-2008 sample where no shock occurred — would be much more convincing than the survey-expectations argument.

---

## 7. Do the Results Support the Conclusions? Magnitudes

I am not persuaded that the magnitudes are plausible, and this needs to be addressed head-on.

**(a) Implied elasticity.** A 1 pp cut reduces payments by £258/quarter, or 1.7 percent of gross income (Table 1, p. 20), and raises births by 5 percent among the exposed. That is an implied income elasticity of fertility of roughly **3**. The paper's own comparison set implies much smaller elasticities: Kearney and Wilson (2018) find a 3.8 percent earnings increase raises births 6 percent (elasticity ≈ 1.6); Black et al. (2013) find a 10 percent income increase raises births 7 percent (elasticity ≈ 0.7). The paper describes its estimates as "comparable to effects estimated in the literature" (p. 20), but by its own numbers the estimate is roughly 2–4 times larger than the closest quasi-experimental benchmarks, and several times larger than most cyclical-fertility elasticities. The Milligan (2005) and Cohen et al. (2013) comparisons are not apt: those are *price* subsidies explicitly conditional on having a child, which should generate far larger responses per pound than an unconditional cash-flow change. This paragraph should be rewritten honestly, and the authors should engage with why their estimate is large — e.g., permanence of the shock, the specific nature of housing as an input, or upward bias.

**(b) Internal inconsistency in the aggregate counterfactuals.** The abstract and introduction state the easing produced "14,500 additional babies... in 2009" and "increased birth rates by 7.5 percent over the following three years." But the point estimate at mean exposure (0.21 in 2008Q3, rising to 0.43 by 2010Q3) times 4.5 pp implies roughly 4.8 percent in 2008Q3 rising to **9.9 percent** by 2010Q3 — with a three-year average well above 7.5 percent, and the figure would be nearly 10 percent in the later quarters. Meanwhile 14,500 births on a UK base of roughly 700,000 annual births is about 2 percent. These three numbers (2 percent, 7.5 percent, 14,500) are not obviously mutually consistent, and no calculation is shown. Please provide a transparent appendix table showing exactly how each aggregate figure is computed.

**(c) Sanity check against the aggregate data.** Figure 1 and Table 2 show UK birth rates rising from 20.5 to 21.3 per 1,000 between 2008Q3 and 2010Q3 — about **4 percent**. The model attributes roughly 5–10 percent to monetary policy over this window, requiring counterfactual declines of 1–6 percent from other sources. Figure 6 does exactly this, but the counterfactual decline is generated largely by the *estimated* house-price and unemployment coefficients from a specification (Table 7 col. 3) in which the quarter dummies flip sign upon inclusion of the exposure interaction (from +2 to +6 percent in col. 1 to −4 to −11 percent in col. 3). That sign flip is a red flag: it means the exposure interaction and the aggregate time pattern of births are strongly collinear, and the decomposition into "monetary policy effect" vs. "prevailing national trend" rests entirely on the identifying assumption. The paper should be explicit that Figure 6 is *not* an independent validation but a mechanical restatement of $\beta_1$, and should present the sensitivity of the counterfactual to plausible ranges of $\beta_1$.

**(d) The 5-percent-at-100-percent-exposure extrapolation.** Footnote 26 concedes 100 percent exposure is out of sample; actual exposure ranges roughly 3–77 percent. All headline statements ("5 percent") are extrapolations. It would be preferable to lead with the in-sample-relevant magnitude (the effect at mean exposure, or the effect of moving from the 25th to 75th percentile of exposure) and relegate the 100-percent figure to a footnote. Relatedly, linearity in exposure is assumed but never tested; please show a specification with a quadratic or binned exposure interaction.

**(e) Tempo vs. quantum.** The authors are appropriately candid that they cannot resolve this (Section 5.4/Conclusion). The three pieces of "suggestive evidence" (p. 5–6) are weak: perceived permanence is inferred from a survey question about the next year; Figure 8's absence of a decline among 35–44 year olds is hard to interpret given secular postponement trends; and the Sommer (2016) citation is theoretical. I would state plainly that the paper estimates a timing response and that quantum effects are unresolved, and remove the supply-side/natural-rate speculation from the abstract-level claims.

---

## 8. Section 5.4: Extensions

These three subsections are the weakest part of the paper and, in my view, should be cut back substantially.

**5.4.1 (Baby bust counterfactual).** As noted in §7(c), this is a restatement of the main coefficient, not corroborating evidence. The claim that the paper is "the first study" to examine the cyclicality of UK fertility over the Great Recession is plausible but the specification in Table 7 col. 1–2 is not designed for that question (12 quarters, no pre-period, quarter dummies absorbing national cycles). Additionally, the interpretation of the house-price coefficients in footnote 31 — "a £10,000 decrease in house prices leads to 15 percent decrease in births for owners" — is very large and seems inconsistent with the Dettling and Kearney (2014) benchmark cited in the same footnote (7.5 percent for a £10,000 *increase*, in a different currency and period). The scaling of the house-price variable is also unclear: Table 3 reports "Median House Price (£1000s) 18.46" with SD 8.15, which cannot be £18,460; presumably the units are £10,000s. Please fix.

**5.4.2 (ARM-share simulation, Figure 7).** This requires assuming a counterfactual joint distribution of ARM shares across cells and extrapolating $\beta_1$ across the full 0–100 range. The text asserts the threshold is 25 percent (p. 26) while the introduction says 30 percent (p. 4) — please reconcile. More fundamentally, the exercise treats the ARM share as a policy parameter while holding fixed everything that co-varies with mortgage market structure (pass-through magnitude, credit standards, house-price dynamics, the equilibrium level of rates). The Lucas critique applies with full force. I would present this as a purely illustrative partial-equilibrium calculation, with much heavier caveats, or drop it.

**5.4.3 (US–UK comparison).** Figure 8 is a nice descriptive exhibit and worth keeping. But the interpretation on pp. 27–28 stretches well beyond what two time series can support. The "predictions" about age groups are constructed after seeing the data, and the many differences between the two countries in this period (housing bust severity, foreclosures, Hispanic immigration dynamics, the level and composition of the US fertility decline, Medicaid/ACA changes, differences in the timing of the recession itself) offer numerous alternative explanations. Note also that the US and UK easing episodes are *not* contemporaneous (the paper says the Fed cut in late 2007–early 2008, the BoE in late 2008–early 2009), which weakens the visual comparison. I would frame this strictly as motivating description and remove causal language ("the US might not have experienced as severe of a baby bust," p. 29).

---

## 9. Presentation and Clarity

The paper is generally well written and the institutional section is a model of clarity. Specific items:

1. **The manuscript as supplied has no title on the cover page metadata** ("Title: Unknown") — presumably a conversion artifact.
2. **Table 4 header/notes.** Column 2 is labelled as adding LAU × age FE, but the row markers indicate "LAU Fixed Effects" checked only in columns 1 and 4, which is confusing. Please make the FE/control rows fully explicit and internally consistent. Also, the note to Table 5 and Table 6 does not state the specification used (presumably col. 1 of Table 4) — please state it.
3. **Table 4 column 2 anomaly.** With LAU × age fixed effects, $X_{la}$ is fully absorbed, yet Appendix Table A1 col. 2 reports coefficients for the time dummies but zeros/blank for age dummies — fine — while also omitting $E_{lt}$ house-price levels ("0.0000 (.)"). Please clarify what is and is not identified in each column.
4. **Units.** House prices in Table 3 and Table 7/A1 need consistent, clearly stated units (see §8 above). The interpretation of $-0.0262$ on "House price" in Table 7 is impossible to assess without this.
5. **Figures 1 and 8** appear to be duplicative (Figure 1 is described identically to Figure 8 in the notes). Consider merging, or clarify what differs.
6. **Figure 5** should report the underlying coefficients in an appendix table and state the sample (the text says 2005Q1–2011Q4 in equation 3 but then refers to divergence "through to the end of 2013," p. 22).
7. **Table 2** labels "Exposure (% households)" — clarify that this is the simulated measure of equation (1), not an observed quantity.
8. **Typos.** p. 20 "fertilty"; p. 25 footnote 32 "wealsofactorin"; p. 23 "Column 1 of Table 6 displays the results" should be Table 7; p. 22 "Figure 4" referenced on p. 19 where Figure 2 is meant (Bank Rate path); "Standards errors" in several table notes; "accomodative" p. 7; p. 43 "Stastistics".
9. **Appendix Table A2** is cited in footnote 8 to support the claim that births prompt vehicle purchases. The estimate (4.1 pp for mortgaged households) is from a cross-sectional comparison with income and age controls, not a within-household design, and should be described as suggestive only.
10. The back-of-envelope on p. 6 (£130 million in additional 2009 spending) rests on an explicitly "strong assumption" and adds little; I would either drop it or move it to a footnote.

---

## 10. Summary of Principal Recommendations

**Essential:**
1. Address the collinearity between exposure and cell-specific time trends. Report the main estimate with LAU × age-group linear trends, and/or using the quarterly reset *flow* rather than the exposure level.
2. Reconcile and transparently document the headline magnitudes (5 percent / 2 percent / 7.5 percent / 14,500 births / event-study levels). Provide the arithmetic.
3. Rewrite the external-validity paragraph on p. 20 to acknowledge that the implied income elasticity (~3) is substantially larger than the closest quasi-experimental benchmarks, and discuss why.
4. Add a placebo/falsification exercise and a permutation-inference check.
5. Report the main specification without contemporaneous $E_{lt}$ controls, and discuss the "bad control" issue explicitly.
6. Strengthen the missing-initial-period analysis (imputation intensity by cell; lender-based checks).
7. Formal joint test of pre-trends in the event study; harmonize logs vs. levels with Table 4.

**Desirable:**
8. Test linearity in exposure; lead with in-sample magnitudes rather than the 100-percent extrapolation.
9. Robustness to 2011 Census ownership rates; to dropping London; to two-way clustering.
10. A pre-period test that initial-period length does not predict subsequent fertility.
11. Substantially compress and heavily caveat Sections 5.4.2 and 5.4.3; reframe 5.4.1 as a mechanical implication of $\beta_1$ rather than corroboration.
12. Clarify the wealth-vs-cash-flow interpretation and its implications for the Table 5 heterogeneity.
13. Fix units, table notes, cross-references, and typos as listed in §9.

---

## 11. Conclusion

This is an imaginative paper that uses excellent administrative data and a well-motivated institutional setting to answer a question no one has previously addressed. Its core empirical exercise is carefully constructed and the "simulated exposure" device is a genuine methodological strength. My main concerns are that the identifying variation is closer to a differential-trend design than the paper acknowledges, that the estimated magnitudes are large relative to comparable evidence and are not internally reconciled across the paper's various aggregate claims, and that Section 5.4 draws inferences well beyond what the exercises can support. These are addressable. I would encourage the authors to prioritize the robustness and magnitude-reconciliation issues above (items 1–7) over the extensions, which currently dilute rather than reinforce the paper's contribution.