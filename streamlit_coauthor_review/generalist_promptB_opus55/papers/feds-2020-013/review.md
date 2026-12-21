# Referee Report on "Inflation at Risk" (López-Salido and Loria, FEDS 2020-013)

## Summary

The paper applies the "Growth-at-Risk" methodology of Adrian, Boyarchenko and Giannone (2019, ABG) to inflation.

**Method.**
- The authors estimate linear quantile regressions of average four-quarter-ahead core inflation. The specification is a Blanchard–Cerutti–Summers-type Phillips curve (eq. 2) with these regressors:
  - lagged four-quarter inflation and long-term survey expectations, with a homogeneity restriction;
  - the unemployment gap;
  - relative import-price inflation;
  - a credit spread (Gilchrist–Zakrajšek for the U.S., Gilchrist–Mojon for the euro area).
- A skewed-t distribution is fit period by period to the 5th, 25th, 75th and 95th fitted quantiles. From it the authors compute "Inflation-at-Risk," the probability that inflation falls below or above a threshold.

**Main claims.**
1. Variation in the conditional inflation distribution is substantial even after 2000, despite a muted conditional mean.
2. In the full U.S. sample (1973–2019), long-run expectations dominate the lower tail, while lagged inflation and import prices dominate the upper tail.
3. Comparing 1973–1999 with 2000–2019, inertia disappears and expectations become dominant. The counterfactual exercises speak to the "missing disinflation/inflation" puzzle.
4. In 1999–2017, credit spreads mainly depress the lower tail in the U.S. but shift the whole distribution in the euro area.
5. Omitting spreads leads to a miscalibrated predictive density (Rossi–Sekhposyan test).
6. Options-implied (caps/floors) inflation probabilities, after "purification" of oil, energy and food effects, line up with the model's U.S. probabilities and display a similar credit-spread gradient.

**Assessment in brief.** The question is policy-relevant and the paper is a natural, timely extension of ABG. However:
- the core financial-conditions result rests on a short sample dominated by a single episode;
- inference is weak and formal asymmetry tests are missing;
- several counterfactual and decomposition devices are constructed in ways that mechanically inflate the role of credit spreads;
- there are a number of technical errors (in the PIT definition, the skewness derivation, and the use of "skewness" terminology);
- the causal language substantially exceeds what a reduced-form predictive regression can deliver.

My recommendation is a major revision.

---

## 1. Importance, originality, and relation to the literature

**Importance.** Tail risks to inflation are a first-order concern for central banks, particularly near the effective lower bound. Pairing a Phillips-curve structure with ABG's density machinery is a sensible way to organize the discussion, and the U.S./euro-area comparison is potentially informative.

**Originality.** The incremental contribution relative to existing work should be stated more precisely. The paper itself cites:
- quantile/density inflation forecasting: Manzan and Zerom (2013), Korobilis (2017), Ghysels, Iania and Striaukas (2018);
- euro-area applications: Busetti, Caivano and Rodano (2015), Tagliabracci (2018);
- inflation persistence across quantiles: Wolters and Tillmann (2015).

Given this, the novelty seems to lie in two elements: (i) including credit spreads in a quantile Phillips curve, and (ii) the U.S./EA comparison.

The introduction states that the financial-frictions literature has "hardly paid any attention" to tails. That may be true, but the paper should then engage more seriously with what those models actually predict.

**Tension with Gilchrist et al. (2017).** In GSSZ, liquidity-constrained firms *raise* prices when external finance becomes expensive. This mechanism is invoked precisely to explain the missing disinflation. Taken at face value, it implies that tight credit generates upside, or at least offsetting, pressure on inflation.

The paper's central finding is the opposite: spreads depress the lower tail. Section 2.1 mentions heterogeneity across constrained and unconstrained firms and gestures at higher-order solutions ("when the model is solved at third (or higher) order"), but there is no argument for why aggregation would produce a fatter *left* tail. I would ask the authors to do one of the following:
- articulate a mechanism (e.g., demand-side effects of credit shocks dominating the GSSZ cost-side channel);
- show reduced-form evidence that discriminates between demand-channel and cost-channel interpretations; or
- reframe the contribution as purely predictive.

## 2. Interpretation: prediction versus causation

The quantile regressions are predictive regressions with endogenous, forward-looking regressors. Credit spreads are well known to contain information about future real activity (Gilchrist–Zakrajšek 2012). In a specification that controls only for the *current* unemployment gap, the spread will naturally load on expected future slack, recession probability, and the monetary policy stance (which is omitted entirely, as is any ZLB indicator).

Despite this, the paper repeatedly uses causal language, including:
- "tight financial conditions carry substantial downside inflation risks";
- "their dramatic increase was mainly the reflection of soaring credit spreads";
- "monetary policy … avoided deflation risks by supporting the job market and easing credit conditions" (end of Section 4);
- "tighter credit conditions contributed to pushing the entire inflation distribution to the left" (Section 5).

None of these statements is identified by the empirical design. At a minimum, I would ask for the following:

- **Separate information about future slack from a financial channel.** Add controls for expected future activity, for instance SPF/Blue Chip unemployment or GDP forecasts, or the ABG/Kiley conditional GaR measures. Report whether the spread coefficient on the lower tail survives.
- **Use the excess bond premium as the baseline financial variable.** EBP purges default-risk fundamentals and is arguably closer to a "financial" shock. Appendix D shows only full-sample EBP results, with no confidence bands, and no 2000–2019 subsample (Figures D-3 to D-5 cover only 1973–1999 vs. 2000–2019 bars, without uncertainty).
- **Control for monetary policy.** Include a shadow rate or policy-stance measure, at least in the post-2000 sample.
- **Tone down causal language** throughout the abstract, introduction, Sections 4–5, and conclusion, unless identification is added.

## 3. Data and measurement

1. **Timing of the dependent variable and regressors.** The dependent variable is described as the average between *t* and *t+4*, and the relative-price regressor is $(\pi^I_t-\pi_t)$. If $\pi_t$ enters both sides, there is a mechanical negative correlation between regressor and outcome.
   - Please state precisely whether $\bar\pi_{t,t+4}$ covers quarters *t+1,…,t+4*.
   - Please confirm that all regressors are in the information set at *t*.
   - Clarify also whether $\pi^*_{t-1}$ covers *t−4,…,t−1* or *t−3,…,t*.
2. **Real-time issues.** The out-of-sample PIT evaluation (Figure 4) uses ex-post data. These include the revised CBO NAIRU, which is particularly important after 2008 (footnote 30 notes the short- vs long-term NAIRU difference), and current-vintage price indices. Since the forecasting claim is central, a real-time or quasi-real-time exercise would strengthen it considerably.
3. **Long-term expectations.**
   - U.S.: the paper splices the BCS series before 1990:Q4 with semiannual Consensus forecasts. How are the semiannual observations converted to quarterly frequency?
   - Euro area: expectations are proxied by Consensus forecasts for France and Germany only (Appendix A.2). This is a questionable proxy for EA-wide expectations, especially given the paper's emphasis on de-anchoring after 2012. ECB SPF five-year-ahead expectations would be a natural alternative.
4. **Euro-area natural rate.** $u^*$ is a two-sided HP trend with λ=1600. This absorbs much of the persistent slack after 2009 and 2012 and has well-known end-point problems. It likely biases the EA unemployment-gap coefficient toward zero and attributes the residual to past inflation or spreads. Please use the EC/OECD NAWRU or a one-sided filter, and report sensitivity.
5. **Inconsistent definitions.**
   - Core HICP is described as "excluding energy and unprocessed food" (Section 5) but as "excluding energy, food, alcohol and tobacco" (Appendix A.2).
   - The oil-price-surprise data description in Appendix A.1 appears to be a copy-paste error ("Probabilities are inferred from inflation caps and floors contracts as in Baumeister and Kilian").
6. **CPI methodology breaks.** Core CPI before 1983 (homeownership treatment) is not methodologically comparable to later data. Footnote 27 says current-methods results are "available upon request." Given that the full-sample results combine the two regimes, these results should be reported.

## 4. Econometric specification and estimation

1. **Constant term.**
   - Equation (2) contains no intercept.
   - Yet the note to Figure 10 refers to "the share of the constant term."
   - The homogeneity restriction makes sense only if the dependent variable and the price terms are in comparable levels.

   Please write down exactly what is estimated. If an intercept is included, the "shutting down credit spreads" counterfactual becomes even more consequential (see Section 6 below).
2. **Inequality-constrained estimation and inference at the boundary.** λ is constrained to [0,1] (footnote 13). Several estimates are close to the boundary: $\hat\lambda_{0.1}=0.96$ for CPI, and $\hat\lambda_{0.9}=0.96$ for PCE. The U.S. 2000–2019 estimates are described as "not statistically different from unity across all quantiles." Bootstrap inference is not valid at or near a boundary without adjustment. This matters because the "expectations dominate" conclusion depends on these estimates.
3. **Quantile crossing.** Linear quantile regressions with five regressors on ~76 overlapping observations may well cross, particularly at the 5th/95th quantiles in the post-2000 subsamples. Please report whether crossing occurs, and whether a rearrangement step (Chernozhukov, Fernández-Val and Galichon 2010, which the paper cites) was applied.
4. **Skewed-t fitting.**
   - Four parameters are matched to exactly four quantiles (5, 25, 75, 95), so the fit is exactly identified and the median is not used. Yet much of the narrative is about the median, and the figures show 10/50/90.
   - κ is stated to lie in $\mathbb{Z}^+$, an integer restriction that needs explanation.
   - Please report the fit error and whether the fitted distribution matches the 10th/50th/90th quantiles used elsewhere.
5. **Choice of the 2000 break.** The break date is imposed rather than tested. A quantile-regression structural-break test (e.g., Qu 2008; Oka and Qu 2011), or at least sensitivity to the break date, would help. Note also that the euro-area comparison uses 1999–2017, while the U.S. "2000–2019" subsample runs to 2019:Q1. This makes the U.S. results in Sections 4 and 5 not directly comparable.

## 5. Statistical inference and the robustness of the headline result

This is my most important concern. The headline claim, that credit spreads mainly affect the lower tail, does not survive scrutiny of the paper's own estimates.

**Full sample (Figure 2).** The estimates are $\hat\delta=(-0.19,-0.02,-0.19)$ at the 10th, 50th and 90th quantiles. The effect is therefore *symmetric in the tails*, not lower-tail-concentrated. The text acknowledges subsample instability, but the abstract and introduction do not reflect this.

**Core PCE (Figure C-1).** The full-sample spread coefficients are *positive*, $(0.09,0.09,0.38)$, and the λ pattern is reversed relative to CPI: $(0.41,0.75,0.96)$ vs. $(0.96,0.47,0.42)$. This flatly contradicts the claim in Section 3 that core PCE results are "qualitatively the same." Even in the 1999–2017 sample, footnote 30 concedes that PCE effects "are more symmetric."

**Post-2000 sample.** The asymmetry is identified from roughly 70–76 quarterly observations, with an overlapping four-quarter dependent variable and essentially one large spread episode (2008–09; two for the EA). At the 10th quantile, only about seven or eight observations lie below the fitted line. The concern that the result is "the GFC quarter" is acute. Footnote 30 asserts robustness to a 1995:Q1–2007:Q4 sample, which excludes the main spike. If true, this is informative and should be shown, with confidence bands. A leave-out-2008:Q3–2009:Q4 exercise would also be useful.

**Inference.**
- Quantile slopes are shown with 68% intervals (Figure 8, B-1, C-5), while OLS uses 95%. Please report 90/95% intervals for both, to make comparisons meaningful.
- Statements of asymmetry require formal tests of slope equality across quantiles, which are not reported: e.g., $H_0:\delta_{0.1}=\delta_{0.5}=\delta_{0.9}$, via Koenker–Bassett Wald tests or bootstrap tests of differences.
- The statement that in the U.S. "financial conditions are the only significant source of asymmetry" (Section 5) is not backed by any test.
- Bootstrap tuning: the block length $l=m=\sqrt[3]{T}\approx 4$ is about the length of the overlap in the dependent variable. Please show sensitivity to longer blocks.
- The verbal description in Appendix B ("divide y and X into l consecutive blocks of all possible m-tuples") is hard to follow.
- Centering the intervals "around the point estimate" should be explained (percentile vs. basic bootstrap).

## 6. Counterfactuals, decompositions, and predictive evaluation

1. **"Shutting down" credit spreads by setting them to zero** (Figures 3, 11, 12, 13, 14) is not a meaningful counterfactual.
   - The GZ spread is always positive (roughly 1–8 pp).
   - Setting it to zero shifts the conditional quantiles by $\hat\delta_\tau\cdot cs_t$ in every period, including tranquil ones. This is a level effect driven by an out-of-support value.
   - This largely explains why the "no-spread" model "would have assigned zero probability to inflation running below 1 percent" (Section 5), and why the gap "grows over time" (Section 3.1).
   - A meaningful counterfactual would hold spreads at their sample mean, or at a pre-crisis value, or would use a model *re-estimated without spreads*.
2. **PIT test (Figure 4).**
   - Equation (6) defines the PIT as $F^{-1}(\cdot)$, which is incorrect: the PIT is the conditional CDF evaluated at the realization.
   - The "black" model (estimated with spreads, then constructed without them) fails calibration essentially by construction; it is not a sensible competitor.
   - The relevant comparison is the model estimated without spreads (green). The text says only that it "performs worse … except on the upper tail," without stating whether it is rejected.
   - The expanding-window caveat means the critical values are not valid. Footnote 24 reports a rolling-window version "available upon request" that should be in the paper.
   - Absolute calibration tests should be complemented with relative-accuracy measures: quantile scores, CRPS, log scores, or tail-weighted scores (Gneiting–Ranjan), with Diebold–Mariano/Giacomini–White tests. Comparisons against simpler benchmarks are also needed, e.g., a quantile AR or a model with only expectations.
3. **Historical decompositions (Figure 10).**
   - The "shares" are computed from levels of variables multiplied by slopes, with the constant redistributed proportionally.
   - Variables measured in levels, such as expectations near 2%, will mechanically dominate gap variables averaging near zero.
   - The resulting percentages are therefore not interpretable as contributions to *variation*.
   - I suggest decomposing deviations from sample means, or reporting variance decompositions.
   - The U.S. paragraph also discusses the recovery of the *left* tail but then quotes shares for the *upper* quantile (66/27/5/2 percent). Please clarify.
   - The EA paragraphs are internally inconsistent: first past inflation is said to hold down the lower tail (42%), and then "lack of recovery in inflation expectations has driven most of the downward trend in the lower tail after 2012."
4. **Section 4 counterfactuals.**
   - The claim that the pre-2000 model predicts "disinflation, and even deflation, with probability one" during the ZLB points to extrapolation of 1973–1999 coefficients to a regime with very different regressor values. It is not evidence about the "missing disinflation" puzzle per se.
   - The second "counterfactual" (post-2000 model over the post-2000 sample) is simply the in-sample fit.
   - Please clarify which line is which in Figure 7: the text refers to both a "yellow dash-dotted" and a "green straight" line as the pre-2000 economy.

## 7. Theory and the skewness derivation (Section 5, eqs. 7–9; Appendix E)

The derivation is not correct as stated.

- The text abstracts from the dependence of $(\mu,\sigma,\eta,\kappa)$ on $x_t$. Yet the entire point of the quantile approach is that the shape parameters depend on $x_t$.
- It then invokes "a linear regression quantile model for the mean," producing $\beta^{OLS}$, which mixes OLS and quantile objects.
- More fundamentally, for a pure location shift, $\int_{-\infty}^{\bar\pi^*} \partial f/\partial \pi \, d\pi = f(\bar\pi^*)$. Equation (9) therefore reduces to (minus) the slope times the density *at the threshold*. It is not a "cumulated" amplification effect, and skewness matters only through its effect on $f(\bar\pi^*)$.

A correct statement would differentiate $F(\bar\pi^*;\mu(x),\sigma(x),\eta(x),\kappa(x))$ with respect to all parameters. Alternatively, it would work directly from the quantile representation: the change in probability equals $\partial Q_\tau/\partial x$ evaluated at the τ for which $Q_\tau=\bar\pi^*$, times the density there.

**Skewness terminology.** The paper repeatedly describes a fatter left tail as "right-skewed" (Sections 3.2 and 5, Appendix E). The conventional term is left- (negatively) skewed. Conversely, in Section 4 the deflationary pre-2000 counterfactual is described as "left-skewed." Please correct throughout, as this currently reverses the meaning of several statements.

## 8. External validation (Section 6)

This section is interesting, but the procedures largely guarantee agreement.

1. **The "purification."**
   - The options-implied probability is regressed on oil surprises and energy/food inflation via a logit GLM.
   - The residual is then treated as a probability, with negative values set to zero.
   - The residual removes the intercept, so its level is not comparable to the model's probability.
   - Truncation at zero is ad hoc.
   - In addition, the options-implied distributions are risk-neutral. Kitsul and Wright (2013) emphasize the role of risk premia, which are themselves likely correlated with credit spreads. A purified probability that co-moves with spreads may therefore reflect risk premia rather than physical tail risk.
2. **The slope comparison (Figure 16).** The financial-market coefficient for P(π<1%) is *rescaled to match* the lowest-quantile slope. "The estimated slopes are very similar" is therefore true by construction for that point. Only the relative pattern across cutoffs is informative, and it should be presented as such, with an appropriate standardization (e.g., both in standard-deviation units).
3. **Frequency and timing.** These regressions are at monthly frequency, while the quantile model is quarterly, and the cutoffs differ (headline 1-year vs. core average). These mismatches should be acknowledged.
4. **Captions.** The captions of Figure 15 and Figure F-1/F-2 describe probabilities of inflation "above 1%," while the text discusses "below 1%." Figure F-2 also refers to the "top panel" twice.

## 9. Presentation

- **Notation.** The notation alternates between $t+k$ and $t+4$, and between $\bar\pi^*$ as a threshold and as a realization (eq. 6).
- **Definition of Inflation-at-Risk.** The paper defines IaR as a probability (Section 2.3). Footnote 16 then defines IaR(τ) as a quantile, and Figure 1 refers to a "4 percent confidence level." Please choose one definition.
- **Figures.**
  - Many figures lack legends in the rendered version (e.g., Figures 6, 8, 14, 15, 16), and panel identification relies on the text.
  - Several notes state "against a given financial variable" for non-financial panels.
  - Subsample notes refer to "(i) 1973–1999 and (iii) 2000–2019."
  - The Figure 14 note reverses the color coding relative to the text.
  - Figure 2 reports point estimates only; the main-text figure should carry intervals.
- **Typos.** "Schoreide" (Schorfheide); "bully" (bullish); "Inﬄation"; "portraits"; "Unites States"; "debate the on"; "more prolonged to the more limited role" (Introduction).
- **Missing tables.** A table summarizing coefficient estimates, intervals, and asymmetry-test p-values for each sample and inflation measure would replace much of the verbal description and make the robustness claims verifiable.
- **"Available upon request."** Many results are deferred this way (rolling-window PIT, current-methods CPI, oil/real exchange rate, alternative expectations series, 1995–2007 sample). Several of these bear directly on the main claims and should be included in an appendix.

---

## Overall assessment

The paper asks a good question and applies a useful tool. The descriptive message, that the conditional distribution of inflation moves more than its conditional mean, is plausible and of interest to policymakers.

However, the central empirical claim, that tight financial conditions specifically generate downside inflation tail risk, rests on several fragile foundations:
- it is not supported in the full sample;
- it is reversed for core PCE in the full sample;
- in the post-2000 sample it is identified largely from the GFC;
- it is reported with 68% bands and no asymmetry tests;
- it is reinforced by counterfactuals (spread set to zero) and decompositions that mechanically exaggerate the role of spreads.

The technical errors (PIT definition, eq. 9, skewness terminology) and the causal interpretation of predictive regressions also need to be addressed.

**Priority revisions:**
1. Formal asymmetry tests, with 90/95% bands.
2. Robustness of the spread asymmetry to excluding the GFC, to using EBP in the post-2000 subsample, and to controlling for expected future activity and monetary policy.
3. Counterfactuals at mean or pre-crisis spreads, and/or re-estimated models.
4. Relative out-of-sample density evaluation, ideally in real time.
5. A corrected derivation and terminology.
6. A reconciliation of the findings with the GSSZ mechanism the paper invokes.
7. Improved euro-area measurement of slack and expectations.

With these changes the paper could make a solid contribution. In its current form, the conclusions are stated more strongly than the evidence supports.

**Recommendation: Major revision.**