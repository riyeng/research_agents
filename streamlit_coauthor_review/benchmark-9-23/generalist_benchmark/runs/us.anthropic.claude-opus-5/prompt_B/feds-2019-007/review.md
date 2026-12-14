# Referee Report

**Manuscript:** "Trade Exposure and the Evolution of Inflation Dynamics" (Gilchrist and Zakrajšek, FEDS 2019-007)

**Note on calibration:** The paper is identified as a conference volume contribution for the Banco Central de Chile annual conference. I therefore calibrate my comments to the standard of a high-quality policy-oriented conference volume, while also indicating what would be required for a general-interest or top field journal (e.g., *JME*, *JMCB*, *IJCB*). Several of my more demanding comments are flagged accordingly.

---

## 1. Summary

The paper asks whether the widely documented flattening of the U.S. Phillips curve can be attributed to the rising trade exposure of the U.S. economy — the "globalization hypothesis." It brings three sets of evidence to bear.

**(i) Aggregate time series (Section 2).** The authors estimate standard accelerationist Phillips curves for headline and core PPI and CPI inflation at one- and four-quarter horizons, using the FRB/US output gap and unemployment gap (equation 1). They document structural-break evidence (Andrews 1993 sup-Wald; Elliott–Müller qLL) and 15-year rolling-window estimates showing a marked decline in the slack coefficient beginning in the mid-1980s/1990s (Figures 4–5). They then interact slack with an eight-quarter moving average of the aggregate trade share (equation 2, Tables 3–4). The interaction is negative and generally significant, especially for core PPI and for both CPI series, and the implied time path of the slope accounts for roughly half of the observed rolling-window decline.

**(ii) Industry panel (Section 3).** Using an unbalanced panel of 319 six-digit NAICS industries (1984–2017) matched from BLS PPIs and Federal Reserve industrial production, plus QCEW wages/employment from 1990, the authors estimate a panel Phillips curve with industry and time fixed effects (equation 3). The industry-level slack coefficient is small but significant (0.014–0.030) and, notably, stable across the 1984–2017 and 1998–2017 subsamples (Table 5). Splitting a balanced panel of 185 industries at a 5 percent trade-share threshold, they find a positive and significant slack coefficient for low-trade industries (0.029, employment-weighted) and essentially zero for high-trade industries (Table 6).

**(iii) FAVAR (Section 4).** To address the demand/supply identification problem, the authors estimate a FAVAR à la Bernanke–Boivin–Eliasz with four industry factors and one "financial" factor extracted from five financial indicators (GZ spread, excess bond premium, Baa–Aaa, term spread, VIX), with a block-recursive restriction (Λ₁₂ = 0). An adverse financial shock lowers output, employment, prices, and wages across industries (Figure 9). Estimating separately for low- and high-trade groups, the peak PPI inflation decline is more than three times larger for low-trade industries while output and employment responses are similar (Figure 10), yielding an inflation–output "tradeoff" ratio roughly three times larger for low-trade industries at all horizons (Figure 11).

---

## 2. Assessment of the Research Question

The question is important and policy-relevant, and it has been asked before (Ball 2006; Ihrig et al. 2010; Borio–Filardo 2007; Auer–Borio–Filardo 2017; Forbes 2018), with conflicting answers. The paper's genuine originality lies not in the aggregate time-series exercise — which is close to a replication/extension of Ball (2006), as the authors acknowledge in footnote 15 — but in (a) the use of a large panel of narrowly defined 6-digit NAICS producer prices matched to Federal Reserve industrial production indexes, and (b) the FAVAR exercise that conditions on identified aggregate demand shocks rather than reduced-form correlations. These are worthwhile contributions. The 6-digit PPI/IP match is a dataset that few others have constructed, and the cross-sectional strategy is, in principle, a far more credible source of identification than the single aggregate trade-share time series.

That said, I do not think the paper as written establishes its headline claim. My central concern (elaborated in §5 below) is that *cross-sectional* variation in trade exposure is being used to draw *time-series* conclusions about the evolution of the aggregate Phillips curve, and the mapping between the two is neither developed theoretically nor tested empirically. The paper's conclusion (p. 31) that "increased international trade and globalization do indeed appear to help explain the observed flattening of the aggregate Phillips curve" is stronger than the evidence warrants.

---

## 3. Relationship to the Literature

The literature review (pp. 1–3) is competent but thin relative to the size of the relevant literatures, and in places it is oddly selective.

**Specific gaps:**

1. **The open-economy NKPC literature is essentially absent.** The paper's verbal mechanism (p. 1: greater openness → domestic demand satisfied by imports → smaller effect of the domestic gap on domestic marginal cost) is precisely the object of the Galí–Monacelli / Clarida–Galí–Gertler class of models, and of the "global slack" literature. Crucially, several of these papers derive the *opposite* prediction: in the canonical small open-economy NKPC, the coefficient on the *domestic* output gap can be *larger*, not smaller, under openness, because the terms-of-trade channel adds to the marginal-cost effect of domestic demand. Woodford's work on the limited quantitative role of openness for the trade-off is also directly relevant. Without engaging this literature, the paper's theoretical motivation reads as informal.

2. **The industry/sectoral pass-through and import-competition literature is not cited.** There is a large literature on how import competition affects domestic producer pricing at the industry level (e.g., work on import penetration and markups, exchange-rate pass-through at the industry level). Since the paper's core new evidence is exactly industry-level price responses conditional on trade exposure, this omission is significant.

3. **Alternative explanations for flattening are mentioned in footnote 2 but never tested.** The footnote lists lower frequency of price adjustment under low inflation (Ball–Mankiw–Romer) and rational inattention (Sims; Pfajfar–Roberts). Section 2.1 (p. 11) additionally discusses anchored expectations and short-term unemployment. None of these is included as a competing regressor or interaction. Given that the trade share is a smooth, near-monotone trend over 1960–2017 (Figure 6), it is nearly collinear with *any* smooth trend — including trend inflation, the decline in unionization, the rise of IT, financial deepening, the level of the federal funds rate, the credibility of the Fed. This is the fundamental weakness of the aggregate exercise, and it needs to be confronted head-on rather than relegated to a footnote.

4. **Recent related work.** Stock and Watson (2018) is cited but not engaged; their finding that cyclically sensitive inflation behaves quite differently from headline/core aggregates bears directly on the paper's measurement choices. The citation to "Mavroeidis et al. (2001)" in the introduction appears to be a year error — the *JEL* survey by Mavroeidis, Plagborg-Møller and Stock is 2014 (the reference list also says 2001 with volume 52, which is internally inconsistent). Please correct.

---

## 4. Conceptual/Theoretical Argument

The paper is deliberately empirical, and I do not insist on a full model. But the absence of even a simple, explicit derivation creates three problems.

**(a) What is the predicted sign, and on which slack measure?** In an open-economy framework, greater openness may reduce the sensitivity of inflation to the *domestic* gap while increasing sensitivity to the *foreign* gap. If so, the correct specification includes a foreign/global slack measure. The paper never includes one, despite the introduction (p. 1) explicitly invoking this channel: "while increasing the sensitivity of domestic inflation to foreign economic slack." Borio–Filardo (2007) and Auer et al. (2017) do include global slack measures. Omitting foreign slack means the estimated interaction λ₂ may be picking up an omitted-variable effect: if global and domestic slack are increasingly correlated (or increasingly divergent) over time, the interaction with the trade share will absorb that.

**(b) Level vs. slope.** The trade-share interaction identifies a change in slope. But globalization is more commonly argued to shift the *level* of inflation (import price disinflation). Footnote 15 states that including TrdShr as a separate level regressor "had no material effect"; this deserves to be shown in a table, not asserted, since it is the natural alternative hypothesis.

**(c) The industry-level interpretation.** At the industry level, what does the coefficient λ in equation (3) identify? With industry and time fixed effects, λ is identified from *idiosyncratic* industry output fluctuations. But an idiosyncratic industry output movement is not the same object as an aggregate output gap: it reflects industry-specific demand and supply shocks, and the industry's price response to it depends on industry-specific demand elasticity, factor supply elasticity, and competitive structure — not only on price stickiness. The paper itself concedes this at the end of §3.3 (p. 25: "one should be cautious in providing a structural interpretation"), and then in §3.2 (p. 21) nonetheless compares the panel estimate directly to the *aggregate* Phillips curve slope ("broadly consistent with those based on the aggregate time-series data"). These two statements are in tension. Two coefficients that identify different objects may be numerically similar by coincidence; that similarity is not evidence of validity.

Relatedly, an industry-level slack coefficient of 0.014–0.030 is very small. A 10 pp output gap raising inflation 15 bp implies an essentially horizontal industry Phillips curve. The paper describes these as "important determinants" (p. 21) — I would not characterize a 15 bp response to a one-standard-deviation shock as economically important, and the text should be more measured.

---

## 5. The Core Identification Problem: Cross-Section vs. Time Series

This is my most substantive concern.

The paper's two pieces of evidence are (i) an aggregate time-series interaction with a trend-like trade share, and (ii) a cross-sectional difference between high- and low-trade industries. The abstract and conclusion treat (ii) as *confirming* (i) ("This flattening of the U.S. Phillips curve is supported strongly by our cross-sectional evidence"). But (ii) does not test (i). Specifically:

**(a) The cross-sectional comparison is between *levels* of trade exposure at a point in time; the aggregate hypothesis concerns *changes* in trade exposure over time.** The direct test of the paper's hypothesis is whether an industry's price response to output declined *as that industry's own trade exposure rose*. This test is feasible with the data at hand: the authors have annual, industry-specific trade shares for 1972–2017. The obvious specification is

Δ^{h+1}p_{i,t+h} = λ₁ gap_{it} + λ₂ (gap_{it} × TrdShr_{i,t-1}) + Σφ_s Δp_{i,t-s} + μ_i + η_t + ε_{i,t+h}

with *industry-specific, time-varying* trade shares, industry fixed effects, and time fixed effects — ideally also with industry-specific trends and a (μ_i × post) interaction to absorb differential level shifts. **This regression is never run.** Instead, Table 6 uses *time-invariant average* trade shares to split the sample. That discards the within-industry, over-time variation that is the paper's identifying variation of interest, and it makes the cross-sectional result vulnerable to the obvious confound: industries with high trade exposure differ systematically from low-trade industries in many respects (durable vs. nondurable, commodity intensity, capital intensity, market structure, degree of vertical specialization, product homogeneity). Any of these could generate a flatter industry Phillips curve without any role for trade per se.

I regard running the within-industry interaction regression as **essential** for the paper's claims. If the authors have run it and it is insignificant or wrong-signed, that should be reported and discussed. If industry-level trade shares are too noisy at annual frequency (the paper notes many missing 6-digit observations, p. 19), that should be stated as a limitation.

**(b) The high/low split at a 5 percent trade share is arbitrary and undermotivated.** Table 6 reports a single cutoff chosen as the employment-weighted median. Please show the result as a continuous interaction, and/or across quartiles/deciles of trade exposure, and/or with alternative cutoffs. A monotone dose–response relationship would be far more persuasive than a binary split. Currently the result rests on one partition.

**(c) The cross-sectional difference is not shown to be statistically significant.** Table 6 reports 0.029 (s.e. 0.011) for low-trade and 0.006 (s.e. 0.011) for high-trade. The *difference* is 0.023 with an implied standard error of roughly 0.016 if independent — i.e., not significant at conventional levels. Because the two subsamples are estimated separately (with their own time effects), the authors do not report a test of equality. **A formal test of H₀: λ_low = λ_high is required.** As it stands, the paper's claim that trade exposure "significantly attenuates" the response (abstract) is not backed by a reported significance test on the relevant difference. Similarly, in Figure 10/11, no confidence bands are shown for the *difference* between the high- and low-trade responses, nor for the tradeoff ratios in Figure 11. Given that these figures carry the paper's headline "three times larger" claim, the absence of uncertainty quantification around the difference is a serious gap.

**(d) Trade exposure is likely endogenous to the price-setting environment.** Industries with more homogeneous, more easily traded, more standardized products both (i) become more exposed to trade and (ii) plausibly have different pass-through and pricing behavior for reasons unrelated to trade. There is no attempt to address this. At minimum the paper should control for observable industry characteristics (durability, commodity intensity, concentration, capital intensity) or use a plausibly exogenous shifter of exposure (e.g., the China-shock / Autor–Dorn–Hanson-style instruments using other high-income countries' import growth, or tariff/NTR-gap variation). I recognize this raises the bar; for a conference volume it might suffice to show robustness to observable controls and to report the limitation candidly.

---

## 6. Data and Measurement

**Strengths.** The 6-digit PPI ↔ Federal Reserve IP match is a real asset, and the authors are commendably careful about seasonal adjustment, winsorizing at 0.5/99.5 percentiles, and the balanced/unbalanced distinction (footnote 17). Figure 7 is a nice sanity check showing that industry medians track published aggregates. Figure 8 (employment-weighted industry PPI vs. published headline/core) is a thoughtful validation of the aggregation scheme.

**Concerns.**

1. **Trade shares are measured at 4-digit NAICS but merged to 6-digit price/output data (p. 19).** This introduces classical measurement error and, more importantly, means the high/low split assigns all 6-digit industries within a 4-digit group the same exposure. The consequences for attenuation bias and for the credibility of the split should be discussed. How much of the within-4-digit variation in exposure is being discarded?

2. **The trade-share denominator is value-added output (p. 19), while imports and exports are gross.** Exports/VA and imports/VA can exceed one and are not comparable across industries with different VA/gross-output ratios. A gross-output denominator would be more standard. Also, is "trade exposure" the right concept? Import *penetration* (imports / (gross output − exports + imports)) is the standard measure of competitive pressure from abroad, and it is conceptually distinct from export intensity. Adding exports and imports together conflates two channels with potentially opposite implications for domestic price sensitivity to domestic demand. The paper should at minimum decompose into import and export components.

3. **Two different trade data sources are spliced at 2006/2007** (UC Davis/Feenstra through 2006; Census USA Trade Online 2007–2017) with crosswalks across SIC → NAICS and HTS → NAICS. Splicing effects at the industry level could be substantial. Some evidence on the continuity of the series around the splice would be reassuring.

4. **Industry-level slack measure.** Using the Hamilton (2018) filter on an industry IP index to construct [q_it − q̃_it] is reasonable, but the Hamilton filter is a two-sided/regression-based procedure. Please clarify whether it is applied full-sample (introducing look-ahead information into the regressor) and whether results survive a one-sided/real-time variant. Note the tension: the rolling-window aggregate exercise (Section 2.2) is careful about only using data in the window, but the industry gap appears to use the whole sample.

5. **Wage measure.** Average weekly earnings from QCEW (footnote 21) is a composition-sensitive measure. Cyclical composition effects (low-wage workers separating first) mechanically raise measured average wages in downturns, which would bias the estimated wage responses in Figures 9–10. This deserves at least a caveat.

6. **The aggregate trade share (Figure 6)** is total goods-and-services trade relative to GDP. For a *producer price* Phillips curve covering mainly goods-producing industries, a goods-trade / goods-value-added measure would be more appropriate and would have a very different scale. This matters for the quantitative statements in §2.2.

---

## 7. Empirical Strategy, Estimation, and Inference

**Aggregate regressions (Tables 1–4).**

- The specification is the standard accelerationist form; fine as a benchmark. However, the exercise is a reduced form and the paper should be explicit that λ is not a structural slope but a projection coefficient whose value depends on the shock mix — a point the authors raise (p. 3) but do not consistently apply when interpreting Tables 3–4.

- **Newey–West with a fixed lag length of 4 is too short for h = 4 overlapping-horizon regressions.** With h = 4, the MA structure of the error implies serial correlation of at least order 4, and a truncation lag of 4 is at the boundary. Standard practice would use a larger bandwidth (e.g., 1.5h or data-dependent Newey–West/Andrews). Given that several key interaction coefficients are significant only at the 10 percent level (Table 3, Panel A, columns 3–4), inference is fragile to this choice. Please report results with longer bandwidths.

- **The Andrews sup-Wald and Elliott–Müller tests give conflicting answers**, and the paper (pp. 10–11) describes this as "a mixed picture" but does not resolve it. This is actually informative: sup-Wald rejects strongly with breaks dated 1981–1983, while qLL — which has power against smooth variation — often does not reject. A break in 1983 coincides with the end of the Volcker disinflation, not with the acceleration in trade. If the break is in the early 1980s, that is *prima facie* evidence against a globalization explanation, since the trade share rose most sharply in the 1990s and 2000s. The rolling-window figures likewise show most of the decline occurring in the late 1980s–1990s. The paper should confront this timing mismatch explicitly rather than gliding past it. Note also that sup-Wald rejections can reflect the well-known instability of the *intercept*/trend inflation rather than of λ; the Appendix A detrending exercise partially addresses this, and indeed the qLL statistics become weaker there (Tables A-1, A-2).

- **The "accounts for about one-half of the decline" claim (p. 18)** is stated informally from visual comparison of solid and dashed lines in Figures 4–5. This should be quantified with a number and a standard error (e.g., predicted change in λ from 1978 to 2017 implied by λ̂₂ × Δ TrdShr, versus the rolling-window change), and the two should be compared formally.

- **Multiple testing / specification search.** Across Tables 3 and 4 there are 16 interaction coefficients; those for headline PPI are insignificant or marginal, while the others are significant. The text (p. 15) candidly notes headline PPI "does not seem to support strongly the hypothesis," which I appreciate. But the abstract and conclusion do not carry this nuance forward.

**Panel regressions (Tables 5–6).**

- Two-way clustering à la Cameron–Gelbach–Miller is appropriate. With 319 industries and ~100 quarters, the time dimension is short for clustering on time; some comment on the reliability of the time-cluster dimension would be useful.

- With a four-quarter-ahead LHS and lagged inflation on the RHS, and industry fixed effects, there is a Nickell-type bias concern. With T ≈ 95 this is likely small, but a comment is warranted.

- Table 5, columns (3)–(4): the authors correctly note (footnote 19) that the unbalanced panel makes the two subperiods not strictly comparable. This should be fixed by estimating both on a balanced subsample, since the *stability* of λ across subperiods is a substantive finding that runs somewhat against the paper's narrative and deserves a clean estimate.

- **This stability result is important and under-discussed.** If the industry-level slack coefficient is *unchanged* between 1984–2017 and 1998–2017 (0.014 → 0.020; 0.027 → 0.030, both rising slightly), that is evidence *against* a flattening of the industry-level Phillips curve, and hence against the time-series mechanism the paper advocates. The paper notes the fact (p. 22: "do not show the same kind of attenuation pattern") and then moves on. I would want a serious discussion of how to reconcile this with the aggregate flattening and with the paper's thesis. One reading is that the aggregate flattening is driven by aggregate/common factors (expectations anchoring, monetary policy) that are absorbed by the time effects η_t in equation (3) — which would point away from the trade explanation.

**FAVAR (Section 4).**

- The block-recursive identification (Λ₁₂ = 0 plus orthogonal innovations) is a reasonable, standard device. But the interpretation of the financial factor as an "aggregate demand shock" is asserted rather than established: the argument (p. 27) is that the shock moves prices and quantities in the same direction, which is consistent with a demand shock but also with, e.g., a news shock about future productivity, or a monetary policy shock. Monetary policy is notably absent from the aggregate block. Since the whole point is to isolate demand shocks, the absence of any policy variable (funds rate, shadow rate) from X₂t is a meaningful omission, particularly over a sample that includes the ZLB period.

- The identifying restriction that the financial factor has *no contemporaneous effect* on 740 industry-level series, including prices, is strong. Producer prices in commodity-adjacent industries plausibly respond within the quarter to a spike in the VIX or credit spreads. Robustness to relaxing this (e.g., ordering, or a proxy-SVAR using an external instrument for financial shocks) would strengthen the section considerably.

- **Estimating the FAVAR separately on the two industry groups** (p. 29) avoids constraining the factor structure, but it also means the two groups are hit by *different* estimated shocks. The "one standard deviation" shock in the low-trade system need not be the same shock, or the same size, as in the high-trade system. Comparing response magnitudes across the two systems then requires an argument that the shocks are comparable. The paper should either (i) normalize both shocks to a common observable (e.g., a 30 bp rise in the EBP, which is mentioned in the text for the pooled case but not verified per group), or (ii) estimate a single system with interaction/grouped loadings.

- **No confidence bands anywhere in Figures 9–11.** The bands in Figures 9, B-1, B-2 are *cross-sectional* dispersion (P75–P25, P95–P5), not sampling uncertainty — this is clearly labeled, to the authors' credit, but it means there is no statistical inference at all in the section that delivers the paper's headline "three times" result. Bootstrap confidence intervals for the responses, and critically for the *difference* in responses and for the tradeoff ratios in Figure 11, are necessary. The ratio in Figure 11 is a ratio of two estimated cumulative impulse responses and could be extremely imprecise, especially at short horizons where the denominator is small.

- Figure 11's construction should be described more precisely in the note than "the estimated sensitivity of producer prices to fluctuations in output induced by aggregate financial shocks." Please give the formula (presumably cumulative Δp response divided by cumulative Δq response at horizon h), and discuss the behavior of the estimator when the denominator is near zero.

- The claim (p. 30) that "the estimated drop in producer price inflation is both larger and occurs more quickly than the one estimated by VARs that use aggregate time-series data" is interesting but unsupported by any comparison. Either provide the comparison or drop the claim. It also raises a question: why should a large-panel FAVAR deliver a *larger* price response than aggregate VARs? This could reflect the block-recursive identification or the employment weighting; it deserves scrutiny rather than a passing remark.

---

## 8. Do the Results Support the Conclusions?

Partially. My reading of the evidence assembled here is:

- The aggregate Phillips curve has flattened: **well supported** (Figures 4–5, Tables 1–2), though this is not new.
- The flattening is *statistically associated* with the rising trade share: **supported for core PPI and for CPI, not for headline PPI** (Tables 3–4). But the association cannot be distinguished from association with any other smooth trend, and the break-date evidence (early 1980s) sits uneasily with the trade-share timing (1990s–2000s).
- High-trade industries have flatter Phillips curves than low-trade industries: **suggestive but not established**, because (i) no test of the difference is reported, (ii) the split is a single arbitrary cutoff, (iii) no controls for confounding industry characteristics, (iv) the within-industry over-time test is not run.
- The inflation–output tradeoff is "about three times larger" for low-trade industries: **not established**, because no sampling uncertainty is reported for the ratio or the difference, and the cross-system shock normalization is unaddressed.
- Therefore: increased trade explains the aggregate flattening. **This inference is not supported.** The cross-sectional level difference does not identify the time-series change, and the industry-level slope is shown to be *stable* over time (Table 5), which is arguably evidence against the mechanism.

The abstract's language — "can indeed help explain a significant fraction," "supported strongly by our cross-sectional evidence" — overstates what is shown. I would ask the authors to revise the abstract, introduction (pp. 2–3), and conclusion to reflect the correlational nature of the aggregate evidence and the untested inferential link between the cross-section and the time series.

---

## 9. Robustness, Alternative Explanations, External Validity

**Required additions, in rough order of importance:**

1. Within-industry, time-varying trade-share interaction (Section 5(a) above).
2. Formal test of λ_low = λ_high, and bootstrap inference for the FAVAR response differences and Figure 11 ratios.
3. Horse race against alternative explanations in the aggregate specification: include interactions of slack with (i) trend/local-mean inflation (the Ball–Mankiw–Romer channel), (ii) a measure of expectations anchoring (e.g., long-run SPF/Michigan inflation expectations dispersion or level), (iii) unionization rate, (iv) a linear trend. If the trade-share interaction survives when competing with a simple linear trend, that would be genuinely informative; if it does not, the paper's thesis is in trouble and readers should know.
4. Include a foreign/global slack measure, since the paper's own stated mechanism predicts an offsetting increase in sensitivity to foreign slack.
5. Continuous trade-exposure interaction and dose–response across the exposure distribution, rather than a binary split.
6. Controls for industry characteristics correlated with trade exposure (durability, commodity intensity, concentration, capital intensity).
7. Decompose trade exposure into import and export components.
8. Robustness to Newey–West bandwidth and to the choice of slack measure vintage (the FRB/US potential output and u* are themselves estimated with the benefit of hindsight; real-time gaps would be a useful check).
9. Alternative industry price measures: does the result hold for industries where the PPI is largely commodity-driven vs. not? Since commodity prices are globally determined and commodity-intensive industries are often trade-intensive, there is an obvious risk that "high trade exposure" is proxying for "commodity-driven prices," whose relationship to *domestic* output is mechanically weak. This alternative explanation strikes me as the single most plausible confound and is not addressed.

**External validity.** The industry evidence covers only goods-producing (mainly manufacturing) industries with IP indexes and excludes utilities. Services — the bulk of the economy and of core CPI/PCE — are absent. The paper's aggregate conclusions concern CPI/PPI overall, so the extrapolation from a manufacturing panel to economy-wide inflation dynamics needs to be flagged prominently. Given that Forbes (2018), cited by the authors, finds global factors matter mainly for food and energy and *less* for core, the restriction to goods industries is particularly consequential.

---

## 10. Clarity, Organization, and Presentation

The paper is generally well written and easy to follow. The figures are informative. Specific issues:

- **Table numbering error, p. 15:** "The resulting coefficient estimates of λ₁ and λ₂ for PPI inflation are reported in Table 3, while those for CPI inflation are reported in Table 3." The second should be Table 4.
- **Table 6, footnote label:** the footnote is labeled "a" but the in-table marker is "d" ("Sum: inflation lags^d").
- **Typo, p. 3:** "organized as follows follows."
- **Typo, p. 21:** "is estimated to have have stabilized"; also a stray period before footnote 19's superscript.
- **Reference error:** Mavroeidis, Plagborg-Møller and Stock — year given as 2001 in text and reference list, with *JEL* volume 52 (2014). Please correct.
- **Reference error:** "Bernanke and Boivin (2003) Bernanke et al. (2005)" (p. 25) is missing a conjunction/semicolon.
- **Reference error:** Roberts (1995) *JMCB* volume listed as 25; should be 27.
- **Reference:** "Ball and Mazumder (2018)" appears before "Ball, Mankiw and Romer (1988)" in the alphabetized list; also Ball–Mazumder appears twice (2011 and 2018) in non-standard order. Minor.
- **Figure 2:** The claim that the 2001 PPI decline is "due entirely" to post-9/11 price drops (p. 6) is asserted; a decomposition or at least a footnote with the arithmetic would help. More importantly, Figure 2 as an argument for a flat Phillips curve is weak — it is a set of five unconditional event studies with no control for the shocks driving each episode, and the authors' own subsequent analysis (Section 4) correctly argues that unconditional co-movement is uninformative about the slope. Consider either dropping Figure 2 or framing it purely as motivation with an explicit caveat.
- **Section 2.1, p. 11:** The discussion of missing deflation, anchored expectations, and short-term unemployment is a well-written literature summary but is disconnected from the paper's own analysis — none of these hypotheses is tested. Either integrate them into the empirical horse race (preferred) or compress this material substantially.
- **Appendix A** is a valuable robustness exercise and should be summarized more fully in the main text. Note that the detrended results (Table A-3, Panel A) *weaken* the headline-PPI interaction further, while Panel B for core PPI with the unemployment gap actually *strengthens* it markedly (0.081, s.e. 0.021). The heterogeneity across specifications deserves comment.
- The FAVAR estimation procedure is described as following "the four-step procedure outlined in Gilchrist et al. (2009)" (footnote 22) without reproducing it. For a self-contained paper, please state the steps and the number of lags p in equation (5), which is never reported.
- The number of factors (k₁ = 4, k₂ = 1) is justified by Bai–Ng criteria (footnote 23) with the claim of robustness to more factors; please show at least one alternative in an appendix.

---

## 11. Summary Recommendation

This is a serious paper by leading authors, and it assembles a genuinely valuable dataset. The aggregate documentation of Phillips-curve flattening is solid, and the FAVAR exercise is a thoughtful attempt to address the demand/supply confound that plagues most of this literature. The industry-level PPI/IP panel is an asset that could support a substantially stronger paper.

However, the central inferential step — from a cross-sectional level difference in trade exposure to a time-series explanation of aggregate flattening — is not established. The within-industry, time-varying test that would directly evaluate the hypothesis is not conducted; the key cross-sectional difference is not subjected to a significance test; the FAVAR results are presented without sampling uncertainty; and the most plausible alternative explanations (trend inflation/anchoring, commodity intensity, other smooth trends) are not confronted. The aggregate trade share is nearly collinear with a linear trend, so the aggregate interaction result is close to uninformative on its own.

**For the conference volume:** publishable after revision, provided the authors (i) add the formal tests of cross-group differences and bootstrap inference for the FAVAR, (ii) run the within-industry time-varying trade-share interaction (or explain clearly why they cannot), (iii) substantially soften the causal and "accounts for" language in the abstract, introduction, and conclusion, and (iv) add an explicit, candid discussion of the trend-collinearity problem, the early-1980s break dates, the commodity-intensity confound, and the manufacturing-only external validity limitation.

**For a general-interest or top field journal:** major revision. The full set of items in §9, especially the horse race against alternatives, a continuous dose–response in trade exposure, controls for confounding industry characteristics, and some strategy for the endogeneity of trade exposure, would be needed to sustain the paper's stated conclusions.

I hope these comments are useful. The underlying project is valuable, and I would be glad to read a revised version.