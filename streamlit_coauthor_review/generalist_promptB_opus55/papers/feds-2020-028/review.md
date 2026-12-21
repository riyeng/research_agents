# Referee Report

**Manuscript:** "Sowing the Seeds of Financial Imbalances: The Role of Macroeconomic Performance" (Afanasyeva, Jerow, Lee, Modugno; FEDS 2020-028)

---

## 1. Summary

The paper asks whether strong macroeconomic performance ("running hot") precedes and helps cause the build-up of financial imbalances in the United States since the 1960s. It combines four approaches:

1. **Narrative review (Section 2, Table 1, Figure 1).** The authors survey eleven-plus episodes of financial disturbance. They argue that the onset of most episodes falls in periods when the CBO output gap is positive or the unemployment gap is negative.
2. **In-sample bivariate BVAR analysis (Section 3.1).** This pairs three slack measures (CBO output gap, unemployment gap, year-on-year real GDP growth) with the Chicago Fed NFCI, the ANFCI, and four subindexes. It reports generalized impulse responses (Figure 4) and Granger-causality tests (Table 2).
3. **Pseudo out-of-sample forecast comparisons (Sections 3.2–3.3, Tables 3–4, Figure 5).** Bivariate VARs are compared with univariate ARs. The slack measures are also compared with financial spreads (term spread, TED, EBP). Conditional forecasts are presented for two expansions.
4. **Five-variable SVAR (Section 3.4).** This is identified with impact sign restrictions plus one narrative sign restriction (a contractionary monetary shock in 1979Q4). It delivers IRFs of the NFCI nonfinancial leverage subindex to demand, cost-push, and monetary shocks (Figures 6–8), and a historical decomposition (Figure 9).

The headline conclusions are:

- Strong activity predicts subsequent increases in "financial imbalances," particularly nonfinancial leverage.
- This predictability survives out of sample only for nonfinancial leverage.
- Demand and supply shocks are quantitatively important drivers of nonfinancial leverage, often more so than monetary policy shocks. The pre-GFC period is the exception, where monetary shocks loom large.

The question is policy-relevant, and the paper is clearly motivated by the Yellen (2017) quotation. Combining narrative, predictive, and structural evidence is a sensible research design. The most interesting and robust-looking result is the out-of-sample predictability of the nonfinancial leverage subindex (Tables 3–4). In its current form, however, the paper has substantial problems in four areas:

- the measurement and sign interpretation of the "imbalance" variables;
- the inferential value of the narrative evidence;
- the econometric treatment of the forecast comparisons;
- the identification in the SVAR, which as specified cannot separate demand shocks from credit/financial shocks.

The latter is the paper's central causal claim. I detail these points below and recommend a major revision.

---

## 2. Importance, originality, and relation to the literature

**Importance.** Whether expansions themselves generate vulnerabilities, independent of policy, matters for:

- the debate about "running the economy hot";
- the design of countercyclical macroprudential tools;
- the interpretation of financial-cycle indicators.

**Originality claim.** The introduction states that "much less is known about the empirical regularities underlying this causality direction" and that "our paper fills this gap" (p. 1). This overstates the novelty. The procyclicality of credit and leverage, and the observation that credit booms tend to occur during expansions, are well documented. The paper itself cites Adrian and Shin (2010), Claessens et al. (2012), Schularick and Taylor (2012), Borio (2014), and Drehmann et al. (2012). The authors should state more precisely what is new relative to this work. I see three candidates:

- (i) the use of the NFCI subindexes;
- (ii) the out-of-sample predictive evaluation;
- (iii) the structural decomposition of shocks.

**Missing literature.** The paper would benefit from engaging with work linking household and corporate debt build-ups to subsequent downturns and crisis risk, and with the growth-at-risk literature built around the NFCI. The paper's premise is that nonfinancial leverage is a vulnerability. Showing that the subindex predicts adverse outcomes is therefore needed to close the argument, and that literature is the natural place to anchor it.

**Theory.** The discussion of theory (Gorton–Ordoñez, Bordalo et al., Cao–L'Huillier) is useful but loosely connected to the empirics. These models deliver distinct testable predictions:

- TFP-driven booms;
- extrapolative expectations;
- information acquisition.

The SVAR distinguishes only "demand" from "cost-push" shocks. The paper should either map these theories onto its identified shocks or temper the claim that the results "provide empirical support for such models" (p. 4).

---

## 3. Measurement of financial imbalances: a first-order concern

**3.1 Sign conventions and interpretation.** The paper repeatedly interprets positive responses of all NFCI components as a "build-up of financial imbalances" (abstract; p. 2; Section 3.1). Yet footnote 7 states that "increasing risk, tighter credit conditions, and declining leverage are consistent with tightening financial conditions." Under the NFCI's convention, positive values indicate tighter-than-average conditions. If so, then the positive GIRFs in Figure 4 have the opposite meaning from the one claimed:

- a positive response of the NFCI, Risk, and Credit subindexes to an output-gap impulse implies that financial conditions tighten 8–12 quarters after a boom;
- a positive response of the (financial) Leverage subindex would correspond to declining leverage.

That is a very different statement from "strong economic growth is followed by a build-up of financial imbalances across all dimensions." The hump peaking at 8–12 quarters is also consistent with a simple business-cycle story: a positive gap is followed by monetary tightening and, eventually, a downturn in which financial conditions tighten.

The authors need to:

- (a) state explicitly the sign convention of each index and subindex as used;
- (b) explain whether the nonfinancial leverage subindex follows a different convention (positive = higher leverage);
- (c) rewrite the interpretation of Figure 4 and Table 2 accordingly.

**3.2 Conditions versus vulnerabilities.** The NFCI is a measure of financial conditions, mostly prices and spreads, not of vulnerabilities or imbalances. The paper asserts that "a range of empirical evidence has linked it to financial stability risks" (p. 2) but provides no citation or evidence. Easy financial conditions and accumulated vulnerabilities are conceptually distinct; indeed the vulnerabilities literature the authors cite (Aikman et al. 2017) draws this distinction. The authors should justify why each subindex measures an *imbalance*. The nonfinancial leverage subindex is closest to a vulnerability measure, which may explain why it behaves differently, but this deserves explicit discussion.

**3.3 Construction of the nonfinancial leverage subindex.** The paper never describes which series enter this subindex. This matters for the interpretation of every result in Sections 3.2–3.4:

- whether they are debt growth rates, debt-to-GDP or debt-to-income ratios, or levels;
- how they are weighted;
- whether they are transformed for stationarity.

Two mechanical concerns follow:

- If the components are credit *growth* rates, the predictive relationship with GDP growth may partly reflect the well-known co-movement of credit flows and activity rather than a vulnerability build-up.
- If they are ratios to GDP, a positive demand shock mechanically lowers the ratio on impact. That would make the positive response in Figure 7 harder to interpret without knowing the construction.

Please document the components and, as a robustness check, replicate the key results with transparent alternatives, e.g., household and nonfinancial corporate debt-to-GDP (gap or growth) from the Financial Accounts. Footnote 3 mentions "different measures of … nonfinancial leverage" but no such results are reported.

**3.4 The ANFCI.** The ANFCI is constructed by purging the NFCI of variation explained by current and past economic activity and inflation. That slack Granger-causes the ANFCI (Table 2, p-values ≈ 0.000) is therefore not straightforward to interpret. Is it a feature of the purging regression's specification, or of the use of different activity measures? This needs a sentence of explanation, or the ANFCI should be dropped.

**3.5 Real-time status of the NFCI.** The NFCI is re-estimated over the full history each week, so the historical series used in the pseudo out-of-sample exercise is not what a forecaster would have observed. Combined with the issues in Section 5, this means Section 3.2's framing ("useful in real time") is not yet supported. If NFCI vintages are unavailable, the authors could use the underlying component series, or reconstruct the nonfinancial leverage subindex recursively, at least for the key results.

---

## 4. Narrative approach (Section 2, Table 1, Figure 1)

The narrative is readable and helpful context, but its evidentiary weight is limited for several reasons.

**4.1 No base rate.** The shaded "hot" periods are defined as quarters in which *either* the output gap is positive *or* the unemployment gap is negative. This covers a large share of the sample. Without reporting that share, the statement that "the onset of almost all financial disturbances falls within the shaded areas" (p. 1) cannot be evaluated. If, say, half of all quarters are shaded, finding 9 of 11 onsets in shaded periods is only modest evidence. Please report the unconditional share and a simple test (e.g., a binomial or permutation test of onset dates against shaded periods).

**4.2 Onset versus build-up, and reverse timing.** The thesis concerns the *seeds*, i.e., the build-up. The narrative, however, dates only the *onset* of disturbances and explicitly does not date the build-up (p. 5). Onsets that occur near business-cycle peaks are almost mechanically likely to fall in periods with a still-positive gap, because disturbances themselves end expansions. This is a reverse-causality or timing confound that the narrative cannot disentangle.

**4.3 Ex post gaps.** CBO gaps are two-sided and repeatedly revised. Post-crisis downward revisions to potential can make pre-crisis periods look "hot" ex post. The narrative should at least show robustness to real-time gap estimates, or to growth-based definitions that do not involve potential output.

**4.4 Internal inconsistency.** The introduction claims that "a commonality across all episodes is strong economic growth" (p. 1). The concluding paragraph of Section 2 instead states that the build-up "has been mainly attributed to financial innovation," that "the role of economic expansions, per se, is less obvious from the narratives," and that disturbances "tended to occur" in above-potential periods (p. 8). The episode descriptions also do not uniformly support the "running hot" characterization:

- **1974 and 2005–07.** Growth "averaged around 2 percent" in each, which is hardly buoyant.
- **Latin American debt crisis.** Onset was in 1982, in a deep recession.
- **Euro area crisis (2009–2011).** This occurred amid large slack.
- **Mexican crisis.** No "overheating episode" is listed for it in Table 1.

The framing in the abstract and introduction should be aligned with what the narrative actually shows.

**4.5 Selection and coding.** The selection of episodes, and the mixing of domestic and foreign-origin disturbances, should be made systematic. One option is to adopt an existing chronology (e.g., Romer and Romer's financial distress series, or the episodes in Bordo–Haubrich) and code macro conditions in a pre-specified window before each.

**4.6 Table 1 presentation.** Table 1's column structure is difficult to read; the "Overheating Episode" column does not align clearly with the episodes. Figure 1 would benefit from vertical lines with dates rather than text labels.

---

## 5. In-sample analysis (Section 3.1, Figure 4, Table 2)

**5.1 Specification inconsistencies.** The text says the 18 BVARs use four lags and the Giannone–Lenza–Primiceri prior. The note to Table 2 says the lag order is chosen by AIC. The authors should clarify:

- which specification underlies each result;
- how a Granger-causality *p-value* is computed within a Bayesian VAR.

**5.2 GIRFs are not causal objects.** A GIRF to an output-gap impulse is equivalent to a Cholesky decomposition with the gap ordered first. It conflates the gap's own innovation with the contemporaneous correlation with the financial variable. Language such as "an increase in the output gap is clearly associated with a future expansion" (p. 10) is acceptable, but "highly statistically significant" responses should not be read as effects of macroeconomic performance.

**5.3 Reverse direction.** Much of the literature (including GZ 2012 and Brunnermeier et al. 2019, cited here) finds that financial variables predict activity. The paper should report Granger causality in *both* directions. If causality is bidirectional, the directional claim of the paper is weakened and the interpretation should reflect feedback.

**5.4 Bivariate omitted variables.** The obvious confounders in a bivariate system are monetary policy and inflation. A positive gap predicts policy tightening, which may in turn drive NFCI movements. At minimum, trivariate systems including the policy rate (or a shadow rate) should be shown.

**5.5 Claims versus Table 2.** The Leverage subindex is *not* significant for the unemployment gap (p = 0.141) or GDP growth (p = 0.217). This contradicts the abstract's "across all dimensions."

**5.6 Economic magnitude.** Please translate the GIRFs into interpretable units, e.g., the response to a one-standard-deviation gap in standard deviations of the index. The gap is in percentage points while the NFCI is in standard-deviation units, so the "one-unit" impulse is not easily interpreted.

---

## 6. Out-of-sample analysis (Sections 3.2–3.3, Tables 3–4, Figure 5)

**6.1 Suspicious identity of results across slack measures.** In Table 3, for the NFCI, the y-o-y growth, output gap, and unemployment gap models produce identical RMSFE ratios at all horizons (1.24/1.24/1.24; 1.06/1.06/1.06; 1.13/1.14/1.14). The Risk panel has identical entries for growth and output gap. Near-identity between the growth and "output gap" columns recurs throughout Tables 3–4.

This suggests either a coding error or that the "real-time output gap" is nearly collinear with y-o-y GDP growth. The text indicates that it is constructed, following Stock and Watson (2019), as growth relative to a one-sided EWMA with a 15-year half-life. If so, it is essentially demeaned GDP growth, not an output gap. In that case it is not an independent robustness check and should not be labeled an "output gap." Please verify the computations and describe the construction precisely.

**6.2 "Real-time" terminology.** The one-sided filter removes look-ahead from the trend but still uses final-vintage GDP and unemployment data. Footnote 3 claims robustness to real-time vintages, but no results are shown. These should be reported in an appendix, together with the NFCI-vintage issue raised in Section 3.5 of this report.

**6.3 Inappropriate test for nested models.** The VAR nests the AR. The Diebold–Mariano test has a non-standard distribution under the null for nested models and is typically undersized. The authors should use the Clark–West (or Clark–McCracken) adjustment. They should also report the HAC treatment for overlapping multi-step forecast errors (h = 4, 8).

Formatting compounds the problem. The table notes say that bold indicates rejection, but bolding is not visible in the version I received; only p-values appear. Please make significance unambiguous.

**6.4 Overfitting signals and estimation details.** Many ratios exceed 1, some substantially (1.95 for Credit/unemployment gap at h = 4; 1.43 for ANFCI at h = 8). The authors should clarify:

- whether the out-of-sample VARs are the BVARs (with shrinkage) or OLS;
- how lags are chosen recursively;
- how the AR benchmark is specified.

**6.5 Horizon pattern versus in-sample dynamics.** The in-sample GIRF for nonfinancial leverage peaks at 8–12 quarters, yet the forecast gains are largest at h = 1 (ratio 0.65) and smallest at h = 8 (0.84). Large one-step gains point more toward contemporaneous co-movement, possibly mechanical, between activity and the subindex than toward slowly built imbalances. Please discuss, and report longer horizons (12 quarters).

**6.6 Slack versus spreads (Table 4).** The claim that slack measures are "superior" to spreads is not formally tested. At h = 4 the term spread (0.75, p = 0.02) and TED (0.80, p = 0.01) perform comparably to slack (0.69–0.74). The authors should:

- test slack-VAR versus spread-VAR directly (non-nested DM, or model confidence sets);
- estimate trivariate VARs including both, to show that slack has marginal content given spreads.

The TED spread definition is also inconsistent between the introduction (Treasury bill vs. LIBOR, stated in the wrong order) and Section 3.3 (Eurodollar vs. Treasury), and the EBP sample starts in 1973; please harmonize.

**6.7 Sub-sample stability.** Given major changes in household finance (mortgage market, securitization), the authors should report rolling or sub-sample RMSFE ratios. Fluctuation tests (e.g., Giacomini–Rossi) would show whether the gains are concentrated around 2000–2008.

**6.8 Conditional forecasts (Figure 5).** This exercise is weak as evidence:

- It conditions on the *realized* future output gap, so it is not a forecast in any operational sense.
- It covers only two episodes, starting in 1997. Why not the 1980s expansions, which are within the out-of-sample window?
- It is judged only visually ("quite accurate," "narrow" bands), with no comparison to the unconditional forecast. The relevant question is whether conditioning on the gap path improves on the unconditional forecast.
- If the subindex includes GDP-scaled ratios, conditioning on output mechanically shapes the forecast.

There is also a labeling error: the text refers to "episodes of macroeconomic slack" (p. 16), when the episodes are ones of *no* slack. The policy recommendation regarding the countercyclical capital buffer (p. 16) does not follow: the CCyB targets bank resilience, whereas the evidence concerns household and corporate leverage, and no link to crisis or tail risk is established. I would remove the recommendation or substantially qualify it.

---

## 7. Structural analysis (Section 3.4, Table 5, Figures 6–9)

This section carries the paper's causal claim and requires the most work.

**7.1 Demand shocks are not separated from credit/financial shocks.** No financial or credit-supply shock is identified. A positive credit-supply shock (looser lending, rising leverage) typically raises output and prices on impact. It therefore satisfies the "demand" sign pattern in Table 5. The finding that "demand shocks" raise nonfinancial leverage (Figure 7), and their prominent role in the historical decomposition (Figure 9), may therefore reflect credit shocks driving activity: the reverse of the causal direction the paper wants to establish.

This is a fundamental identification problem for the paper's thesis. Possible remedies:

- (a) identify an additional financial shock, e.g., one under which leverage (or the EBP, inverted) moves on impact in a way that distinguishes it from non-financial demand shocks;
- (b) impose that nonfinancial leverage does not respond, or responds with the opposite sign, on impact to non-financial demand shocks;
- (c) use the ratio of leverage to output or relative magnitudes to separate the shocks;
- (d) add narrative restrictions on demand shocks (e.g., fiscal or military-spending episodes).

At minimum, the authors must acknowledge this limitation prominently.

**7.2 Demand versus monetary shocks.** Leaving the federal funds rate unrestricted under the demand shock (Table 5) means a draw can classify an expansionary monetary shock as a "demand" shock: prices up, output up, rate down. The joint orthogonality with the identified monetary shock does not prevent this mixing within the admissible set. The paper's stated aim is precisely "to disentangle the effects of different policy shocks from the effects of macroeconomic conditions" (p. 3). Restricting the policy rate to rise (weakly) on impact after a demand shock, consistent with systematic policy, would sharpen the separation. The authors should show robustness to this restriction.

**7.3 Weak narrative restriction.** Only one narrative restriction is imposed: the *sign* of the monetary shock in 1979Q4. Antolín-Díaz and Rubio-Ramírez (2018) show that the identifying power of the Volcker episode comes largely from historical-decomposition restrictions, e.g., that the monetary shock was the most important contributor to the change in the federal funds rate in that quarter. A sign-only restriction is considerably weaker. Consider:

- adding the historical-decomposition restriction;
- adding other well-documented episodes (e.g., those used by AD-RR);
- reporting how much the narrative restriction changes the IRFs relative to traditional sign restrictions alone.

**7.4 Inference details.** Several points need clarification or correction:

- **Importance weights.** AD-RR show that narrative restrictions require importance re-weighting of accepted draws to target the correct posterior. Was this done? The acceptance rate (3,032 of 3.75 million, footnote 13) is very low, which also raises concerns about posterior precision.
- **Prior on rotations.** The implicit prior on IRFs induced by the uniform rotation prior should be acknowledged.
- **Band terminology.** Bands are described as "68% HPD credible sets" but also as "16th to 84th percentiles" (p. 19). These are different objects; pointwise percentile bands are not HPD sets.
- **Units.** Units on several axes are unclear. Federal funds rate responses span −40 to 60, presumably basis points, and NFCI nonfinancial leverage responses span −30 to 10, presumably scaled by 100. The commodity price panel in Figure 6 is missing tick labels. The monetary shock is scaled to 250 bp, an unusually large size; please explain the choice and also report the response to a one-standard-deviation shock.
- **Variable definitions.** The text speaks of restrictions on "inflation and output growth" (p. 17), while the variables enter in log levels. The impact signs coincide, but the wording should be consistent.

**7.5 Sample and policy-rate measurement.** The 1971Q3–2019Q3 sample spans the change in operating procedures and the 2008–2015 zero-lower-bound period, when the effective funds rate is uninformative about the stance of policy. A shadow rate, or a sample ending in 2007Q4, should be the main or a prominently reported specification. Footnote 12 mentions that the latter gives "quantitatively similar results"; please show them.

**7.6 Historical decomposition (Figure 9).** This is a historical decomposition, not a "historical variance decomposition." Several issues arise:

- The Fry–Pagan median-target draw is a single model; uncertainty around the contributions is not displayed.
- The claims that demand and supply shocks are "crucial" and "in many cases more important" than monetary shocks (pp. 3, 22) are made visually, without quantification. Please report, for each "hot" episode, the cumulative contribution of each shock to the change in leverage, with credible intervals.
- The "Other" residual, comprising two unidentified shocks, appears sizable. It should be discussed, since it plausibly contains the financial shocks discussed above.

**7.7 Interpretation of the supply-shock results.** The introduction states that leverage "increases following a positive demand, negative supply shock" (p. 3). Figure 6, however, shows leverage *falls* after an adverse cost-push shock. The authors should clarify the terminology: a favorable supply shock raises leverage.

A further point: under adverse supply shocks, output falls and the economy is not "running hot." The supply-shock channel therefore does not straightforwardly support the "running hot" thesis unless the authors are arguing that favorable supply shocks (e.g., the late 1990s productivity boom) drive leverage. If so, they should make that argument explicit, since it connects naturally to Gorton–Ordoñez and Cao–L'Huillier.

**7.8 Link between reduced-form and structural parts.** The predictive analysis uses gaps; the SVAR uses log GDP. The authors should state how the structural findings explain the reduced-form predictability. For example, does the predictive content of slack disappear once demand and supply shocks are controlled for?

The conclusion that predictability is "rooted in factors beyond the conduct of monetary policy" (p. 4) is also too strong. Systematic monetary policy is part of the transmission of demand shocks, and the paper's own result that monetary easing raises leverage is, if anything, the channel the Yellen quotation emphasizes. The paper's conclusion (p. 23) invokes "running the economy too hot" as policy-induced, which is closer to the monetary-shock result than to the demand-shock result.

---

## 8. Do the results support the conclusions?

| Claim | Assessment |
|---|---|
| Onsets of financial disturbances occur when the economy runs hot | Partially supported. Lacks a base rate, has timing confounds, and conflicts with the authors' own Section 2 summary. |
| Strong growth is followed by build-up of imbalances across all NFCI dimensions | Not supported as stated. Sign conventions suggest tightening for several subindexes, and the Leverage subindex is insignificant for two of three slack measures. |
| Slack robustly predicts nonfinancial leverage out of sample | Promising and the strongest result. Needs nested-model tests, true real-time data, verification of the identical table entries, and sub-sample stability. |
| Slack dominates spreads | Not formally tested; comparable at h = 4. |
| Business-cycle shocks drive leverage, beyond monetary policy | Not identified. "Demand" shocks are observationally equivalent to credit-supply shocks under the current restrictions. |
| Leverage build-up implies financial-stability risk / CCyB relevance | Not demonstrated in the paper. |

A key missing link is between the outcome variable and actual financial instability. The paper never shows that increases in the nonfinancial leverage subindex predict crises, tail outcomes for GDP, or tightening of financial conditions. Adding such evidence, even reduced-form, would substantially strengthen the "seeds of imbalances" interpretation. Examples include the subindex's predictive content for downside GDP quantiles, or for the onset dates in Table 1.

---

## 9. External validity

The analysis is restricted to the U.S. and to a single index whose components and weights are estimated. Cross-country evidence using credit-to-GDP measures, which are available for long panels, would greatly increase the generality of the finding and connect it to the Schularick–Taylor tradition the paper cites. At minimum, the authors should discuss whether the result is specific to the post-1980 U.S. household credit cycle, given the importance of the 2000s housing boom.

---

## 10. Presentation

The paper is short and generally readable, but it needs considerable polishing.

**Robustness and appendix.**
- Footnotes 3, 8, 9, and 12 assert robustness results that are not shown; these belong in an appendix.

**Sample periods.**
- The paper refers to the "past 60 years" and "since the 1960s," while the quantitative analysis begins in the 1970s and forecast evaluation in 1980. Please be precise about which sample supports which claim.

**JEL codes.**
- G21 (banks) is odd given the focus. E32, E44, and G01 seem more apt.

**Typos.**
- "ﬁanncial" in the Yellen quote; "particpants"; "Fianncial"; "Ctunch"; "Jounral"; "Feredal"; "Insolvenices"; "Histrorical"; "Furthemore"; "builds-up."

**References and citations.**
- The Riksbank citation is 2014 in the text and 2015 in the references.
- Bordo et al. is 2000 in Table 1 and 2001 in the references.
- Aikman et al. is 2020 in footnote 4 and "Forthcoming" in the references.
- Feldberg et al. (2013) is listed but not cited.
- Field (2017) lacks book details.
- The Romer reference lacks a year.
- Adrian and Liang (2018) is listed as *Journal of Banking and Finance* 14(1): 73–131. The volume, pages, and journal appear mismatched; please check.

**Figures and tables.**
- Figure 3's x-axis starts in 1977, though the NFCI is available earlier and the estimation starts in 1973.
- Figure 2's "normalized" GDP growth should be defined.
- Tables 3–4 should mark significance visibly.

---

## 11. Recommendation

**Major revision.** The research question is important and the out-of-sample predictability of nonfinancial leverage by activity measures is an interesting, potentially useful finding. However, the paper currently overstates what its evidence shows. The priorities for revision are:

1. clarify the sign conventions and construction of the NFCI subindexes, and reinterpret Section 3.1 accordingly;
2. put the narrative evidence on a quantitative footing with base rates, and reconcile its framing;
3. verify Tables 3–4, use nested-model tests and genuinely real-time data, and formally compare slack with spreads;
4. re-identify the SVAR so that demand shocks are separated from credit-supply and monetary shocks, and quantify the historical decomposition with uncertainty;
5. demonstrate that the nonfinancial leverage subindex is in fact a vulnerability, i.e., that it predicts adverse financial or macroeconomic outcomes.

If these issues are addressed, the paper could make a useful empirical contribution to the policy debate on the financial-stability consequences of strong economic performance.