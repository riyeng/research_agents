# Referee Report

**Manuscript:** "Time-varying uncertainty of the Federal Reserve's output gap estimate" (FEDS 2020-012)

---

## 1. Summary

The paper asks how precisely the output gap can be known, in real time and after the fact, and how that precision varies over time and across forecast horizons. It uses vintage Tealbook (Greenbook) output gap estimates, combining the Edge & Rudd (2016) nowcasts with the Philadelphia Fed Greenbook gap files.

The paper proceeds in four steps:

1. **Descriptive revisions.** It documents revisions at horizons from −16 to +8 quarters using a fixed 12-quarter revision window (Table 1). It compares these with six univariate detrending methods applied to real-time GDP (Table 2).
2. **Factor model.** It proposes a single-factor model with stochastic volatility (FSV). Each quarter's vector of 21 vintage estimates (B = 12 backcasts, the nowcast, H = 8 forecasts) loads on a latent factor $f_t$. Both $f_t$ and the horizon-specific errors follow AR processes with random-walk log-volatilities (eqs. 1–5). The model is estimated by MCMC.
3. **Uncertainty results.** The paper reports:
   - the latent gap and its volatility (Fig. 2);
   - horizon-specific error volatilities, variance shares and model-based noise-to-signal ratios (Fig. 3);
   - factor loadings (Fig. 4);
   - October 2013 uncertainty bands (Fig. 5);
   - forward-looking and recursive variants (Fig. 6).
4. **Macroeconomic content.** Innovations to $f_t$ and to its log-volatility enter recursively identified VARs (Figs. 7–9, Table 5). They are correlated with standard identified shocks (Table 4). The same exercise is repeated on FSV factors built from real-time HP- and Hamilton-filter vintages (Figs. 10–11).

**Main claims:**
- Tealbook revisions are much smaller than those of statistical filters at backcast and nowcast horizons but very large at forecast horizons.
- The latent gap is procyclical but uncertain even ex post, and its uncertainty rises at turning points.
- Tealbook-gap innovations generate "sensible," demand-like VAR responses, while HP/Hamilton-based innovations do not.
- Shocks to output-gap volatility are contractionary.

## 2. Overall assessment

**Strengths.** The question is important for monetary policy. The dataset is valuable: full-path Tealbook gap vintages are underused, and extending Edge & Rudd (2016) beyond the nowcast to the whole backcast/forecast path is a genuine contribution. The fixed revision window (ṽ = v + 12 rather than ṽ = V) is a sensible improvement that avoids treating the latest vintage as truth. Allowing horizon-specific, time-varying error variances is a natural and potentially useful extension of the real-time gap literature.

**Weaknesses.** The paper's central inferential claims rest on an interpretation of the latent factor and its credible sets that the model does not support. Three conceptual problems stand out:

- The model imposes a pure "noise" structure on what are, at most horizons, conditional forecasts, which should have a "news" structure.
- The credible bands measure dispersion across vintages of a single producer, not uncertainty about the true gap.
- The VAR-based "plausibility" criterion for discriminating among gap measures is neither formal nor well identified.

There are also numerous internal inconsistencies in reported numbers, sample dates and algorithm details. These need to be resolved before the results can be fully evaluated.

The descriptive part (Section 2) is publishable-quality material. The model and the VAR sections require substantial rethinking. My recommendation is a **major revision**.

## 3. Major comments

### 3.1 News versus noise: the measurement model is misspecified for forecasts

Eq. (1) treats each vintage estimate as the latent gap plus a zero-mean error: $\hat y_t = \lambda f_t + e_t$. This is the classical "noise" structure. Tealbook forecasts (h > 0), and arguably nowcasts, are better viewed as conditional expectations. For an efficient forecast, the error is orthogonal to the forecast itself ("news"), not to the truth. Forecasts of a stationary gap mechanically shrink toward the unconditional mean as h grows. The paper cites Jacobs & van Norden (2011), whose framework nests both news and noise, but adopts only the noise component.

This matters for most of the reported results:

- **Factor loadings.** The pattern in Fig. 4 (loadings declining with horizon, with 90% intervals including zero beyond h = 5) is exactly what one expects if long-horizon forecasts are smoothed expectations that revert toward zero. It need not mean they are "noisy." Interpreting the loadings as "weights in a combined forecast" (p. 9) and the decline as greater forecast "uncertainty" (p. 14–15) conflates the two.
- **Unbiasedness.** With $\lambda_h \neq 1$, $\hat y^h_t$ is not an unbiased measure of $f_t$, even though the text justifies the zero-mean error assumption by appeal to unbiasedness of Tealbook forecasts (p. 9).
- **Bands around Tealbook projections.** The bands in Fig. 5 (bottom) are built by adding simulated measurement errors to the Tealbook projection (fn. 11). Under a news structure, the correct predictive distribution is not "forecast + noise with the estimated noise variance."
- **Noise-to-signal ratios.** The ratios in Table 1 and Fig. 3 at forecast horizons above 1 partly reflect that a forecast revised 12 quarters later becomes a backcast. That is a forecast error, not a revision in the Orphanides–van Norden sense.

**Requested.** Please either adopt a specification that nests news and noise (e.g., along Jacobs & van Norden lines), or restrict the noise interpretation to backcasts. In either case, discuss explicitly what the forecast-horizon loadings and error variances mean.

### 3.2 What uncertainty do the credible sets measure?

All 21 inputs are produced by the same staff using broadly the same methodology. Any persistent, common error in the staff's view of potential output is therefore absorbed into $f_t$. The credible sets on $f_t$ (Figs. 2, 5) measure how precisely the staff's own consensus across vintages is pinned down. They do not measure uncertainty about the true gap.

The paper partly acknowledges this (p. 10: "The factor is not a 'true' output gap"). However, the Abstract, Section 4.1 ("irreducible"), Section 5.3 and the Discussion repeatedly describe $f_t$ and $h_{ft}$ as the "true latent output gap" and "macroeconomic uncertainty."

The HP/Hamilton exercise (Section 5.4) illustrates the problem. Those factors have "quite narrow credible intervals" (p. 27) because mechanical filters change across vintages only through data revisions and endpoint effects. Narrow bands therefore reward internal consistency, not accuracy; an estimator that always reports zero would have no uncertainty at all.

This undermines the claim (p. 1) that the framework helps "discriminate between various output gap estimates." The paper should:

- state clearly and consistently what $f_t$ and its credible sets represent;
- remove language describing them as uncertainty about the true gap; and
- consider some external anchor for accuracy, e.g., ex-post relationships with unemployment or inflation, or a comparison across independent producers such as CBO, SPF or other central banks.

### 3.3 Interpretation of $h_{ft}$ as "macroeconomic uncertainty"

$e^{h_{ft}}$ is the variance of innovations to an AR(2) process fitted to a smoothed latent factor. It is closer to a realized-volatility measure of the staff's revisions to the cyclical position than to the ex-ante conditional volatility of forecast errors used by Jurado et al. (2015). The figures and Table 4 raise further doubts:

- **Limited variation.** Fig. 2 shows little variation in this volatility outside the Great Recession.
- **Weak link to established measures.** In Table 4, the uncertainty innovation is *negatively* correlated with Baker–Bloom–Davis policy uncertainty (−.19). It is essentially uncorrelated with realized S&P volatility (.09), VXO innovations (.09) and the excess bond premium (.05).

The paper should reconcile these correlations with the "macroeconomic uncertainty" label. It should also address several technical points:

- the (lack of) identification of $\sigma_f$ in roughly 120 quarters;
- whether posterior smoothed innovations to a random-walk log-volatility are serially correlated; and
- whether "orthogonality" to level shocks (p. 25) holds in the posterior, or only by assumption in the prior model.

The claim in the Abstract that "output gap uncertainty increases at business cycle turning points" rests on visual inspection of Fig. 3. A formal summary would help, e.g., the posterior probability that volatility in recession windows exceeds that in expansions.

### 3.4 Identification and interpretation of the VAR evidence

**Generated, two-sided regressors.** The VAR inputs are posterior (smoothed) innovations from a full-sample model. They use information after t, which compromises the recursive timing assumptions. Uncertainty from the first stage is ignored in the Kilian bootstrap bands. Please use filtered rather than smoothed innovations; the real-time recursive estimates of Section 4.2 could supply these. Please also propagate first-stage uncertairty, e.g., by running the VAR over posterior draws.

**Mechanical content.** The Tealbook gap is, to a large extent, staff GDP (or unemployment) relative to a slowly moving potential. A one-for-one contemporaneous GDP response (p. 21) and strong labor-market responses are therefore partly mechanical. They do not validate the gap as an economic concept.

**Shock labeling.** Table 4 shows that the innovation is a blend of TFP, financial, uncertainty and monetary shocks. That makes the "aggregate demand shock" label (p. 21) hard to sustain. The positive long-run level effect on GDP, attributed to the TFP correlation, also cuts against a demand interpretation.

**"Sensible" responses as a criterion.** Plausibility of impulse responses is informal and depends on what one expects a priori. The paper should either offer a more formal criterion, e.g., out-of-sample predictive content for inflation, wage growth or unemployment, or substantially soften the conclusion that HP/Hamilton gaps are "gravely mismeasured" (p. 30).

**What enters the VAR.** It is unclear whether the VAR contains the innovation $u_{ft}$ or the level $f_t$. The text says "innovation," yet Fig. 7 plots a persistent "response of output gap." Section 5.3 discusses the "cumulative change in the policy rate … one-to-one with changes in the estimated output gap." If the VAR contains innovations, the Taylor (1999) comparison requires the implied response of the gap level, not of the innovation. Please clarify and report lag length and the treatment of nonstationary levels.

**Ordering.** Ordering the S&P 500 and the shadow rate first means neither can respond on impact to the gap innovation. This should be discussed relative to the claims about the policy response. Separately, extending the Romer–Romer series through the ZLB using shadow-rate changes as a proxy for intended changes (App. A1.3) is ad hoc and deserves a caveat.

### 3.5 Comparison with HP/Hamilton gaps is not like-for-like (Section 5.4, Fig. 11)

- **Sample.** The baseline Tealbook VAR uses 1984–2013, while the HP/Hamilton FSV factors are estimated over 1962–2018. The paper itself notes that the Tealbook responses change markedly when the sample is extended (p. 27), including a strong delayed inflation response. Comparisons must therefore be made on a common sample.
- **Inputs.** The filter-based FSV models have no forecasts (H = 0 presumably). The early-sample Tealbook factor rests on a single nowcast per quarter.
- **Units.** The policy-rate panel of Fig. 11 is scaled ±40 pp, which suggests a units error.

Please harmonize samples and input structures before drawing conclusions about relative merit.

### 3.6 Model specification details that affect results

**Error dependence across horizons.** The idiosyncratic errors are independent across i. Yet $\hat y^{v}_{t}$ at horizon h and $\hat y^{v}_{t+1}$ at horizon h+1 come from the same vintage. Vintage-wide revisions, such as NIPA comprehensive revisions or re-estimation of potential growth, induce cross-horizon dependence that the single factor cannot absorb.

The AR(1) in eq. (3) runs over target date t for fixed horizon i. It is not "vintage-to-vintage" spillover as described on pp. 9 and 15. Please clarify, and consider a vintage effect or a second factor.

**Normalization.** The loading on h = −12 is set to one, but this backcast is unavailable for the last three years of the sample and largely missing before 1996. In those periods, the level and scale of $f_t$ are pinned down by the other loadings and the AR dynamics.

Fig. 5 shows the 2013Q3 factor lying *above every Tealbook estimate* for that quarter. Under the stated unbiasedness assumption this is hard to rationalize, and it suggests the endpoint factor is driven by the normalization and the negative unconditional mean (µ ≈ −0.77, Table 3). Please explore alternative normalizations, e.g., the nowcast loading or an average of the backcast loadings, and report sensitivity.

**Priors.** The prior mean for (φ1, φ2) = (1.5, −1) implies complex roots of modulus one, i.e., the boundary of the stationary region. This prior is not "standard and not tightly specified." Please justify it or show robustness.

**Missing observations.** With 127 nowcasts and very sparse backcasts before 1996, many results in the first half of the sample (Fig. 3) are identified mainly by the prior and dynamics. The paper should indicate which periods are effectively data-poor, e.g., by shading in the figures.

### 3.7 Missing validation of the uncertainty bands

The paper's main deliverable is a set of horizon-specific, time-varying uncertainty bands, yet they are never validated. The recursive exercise (Section 4.2) offers a natural test. Using the real-time model, one could check whether the 70/90% bands for vintage v contain the estimate from vintage v + 12, by horizon (coverage), or compute PIT histograms. This would substantially strengthen the paper and partially address 3.1 and 3.2.

### 3.8 Statistical claims in Section 2

The statement that one "could not reject a null hypothesis of unbiasedness based on output gap revisions" (p. 9; also p. 6) is not accompanied by any test. Revisions with a 12-quarter window are heavily overlapping and serially correlated, so HAC-based tests are needed. Moreover, mean-zero revisions between vintages do not imply that estimates are unbiased for the truth.

The N.obs row in Table 1 varies (57–71), and the backcast sample begins in 1993 while the nowcast sample begins in 1984. Cross-horizon comparisons are therefore confounded with sample composition, since the 1980s nowcasts likely had larger revisions. Please report Table 1 (and the Tealbook memo line in Table 2) on a common sample as well.

## 4. Minor comments and internal inconsistencies

1. **Thinning.** The thinning factor is 10 in Section 3.1 but 1 in Appendix A2.
2. **Sampler steps.** The steps listed in Section 3.1 omit the factor-loading draw described in App. A2.
3. **Parameter count in App. A3.**
   - Φ occupies "elements 21–24" (four parameters) for three coefficients.
   - ρ occupies 12 slots (25–36) for 21 horizons.
   - Σ has 23 slots for 22 variances.
   - The inverse-RNE values in Fig. A7 are all ≤ 0.15. Inefficiency factors are normally ≥ 1, which suggests the measure is mis-defined or mislabeled.
4. **Measurement equation in App. A2.** The KSC measurement equation is miswritten: "$\phi(L)f_t = e^{h_{it}/2}$" lacks the shock, and the transition is written as $h_{ft} = h_{ft-1} + \log\eta_t^2$. The $\chi^2$ term belongs in the log-squared measurement equation.
5. **Credible-interval widths.** The Discussion reports the nowcast 70% interval as about 1.5 pp and the 8-quarter 70% interval as more than 4 pp. Section 4.1 reports 90% intervals of about 1.4 pp (factor) and 3.4 pp (Tealbook) for the nowcast, and 5.5/7 pp for h = 8. Please reconcile and distinguish factor bands from Tealbook bands.
6. **Last vintage.** The final vintage is "December 2013" (p. 4, Table A1) but "October 2013" elsewhere.
7. **Plot ranges.** Figs. 2 and 3 extend to 2015Q3 or show an axis to 2015 although the data end in 2013Q3. Please clarify whether these are model projections. Table 4 and the VARs run to 2013Q4.
8. **Recursive-exercise start date.** The recursive exercise starts in "1998Q1" (p. 18) but "the fourth quarter of 1997" (p. 18).
9. **Extended-sample start date.** The extended sample is dated "1962Q4" (p. 27) but labeled "Tealbook (1964−)" in Fig. 11.
10. **First nowcast vintage.** Table A1 lists "January 1951" as the first available nowcast vintage. This appears to be an error.
11. **Table 2 anomalies.** The quadratic-trend noise-to-signal ratio *increases* with backcast depth; please comment. For the linear and broken trends, the SD- and RMSE-based ratios differ by a factor of about 2, implying large mean revisions that deserve discussion.
12. **Table 4.** The notes say the p-values come from regressions of the *output gap* innovation on each shock. Please clarify how the uncertainty-column p-values are computed. The VXO sample starts in 1986Q3, not 1984.
13. **Variance-share formula (Fig. 3, middle panel).** The formula mixes innovation variances of $f$ and $e$, which have different persistence. A decomposition of unconditional or h-step variances would be easier to interpret as a share of "forecast uncertainty."
14. **Vintage selection.** One Tealbook per quarter is used, discarding roughly half of the vintages. The text also defines the window as "24 Tealbooks," which presumes eight per year. Please clarify how vintages are selected and whether results change using all Tealbooks.
15. **Data splicing.** Please discuss splicing the Edge–Rudd nowcasts with the Philadelphia Fed files, and changes over time in the staff's gap concept and potential-output methodology.
16. **Notation.** The notation on p. 4 ("where v ∈ t") and in the definition of $\hat y_t$ (p. 8), where v is not defined relative to t, is hard to follow. A schematic table of the data layout (target date × vintage) would help greatly.
17. **Typos.**
    - p. 2: "These changes output gap uncertainty"
    - p. 11: "although because the decline is modest"
    - p. 16: "it's"
    - p. 23: "the whether"
    - p. 27: "over over"
    - p. 6: "signal-noise" vs "noise-signal" used inconsistently
    - Robustness VAR-9 figures (Fig. 8) lack confidence bands, so "robust" is hard to assess.
18. **Literature.** The paper would benefit from engaging with:
    - the news-versus-noise literature on data revisions (e.g., Mankiw & Shapiro's work and Aruoba's work on revision properties);
    - VAR estimation with revised data; and
    - real-time evaluations of other central banks' staff output gaps.

    These would sharpen the positioning of the contribution relative to Garratt et al. (2008, 2014), Edge & Rudd (2016) and Clark, McCracken & Mertens (2018).
19. **Policy implications.** Orphanides (1998) is cited for attenuation under gap uncertainty. A brief quantitative illustration of what the time-varying bands imply for a policy rule would make the policy contribution concrete.

## 5. Conclusion

The paper assembles an interesting dataset and asks a policy-relevant question. The descriptive evidence on horizon-specific revisions is a clear contribution. However, the FSV model's measurement structure, the interpretation of its credible sets and volatility as uncertainty about the true gap, and the VAR-based discrimination among gap measures all require substantial rethinking, with matching changes to the claims. Resolving the internal inconsistencies, validating the uncertainty bands out of sample, and harmonizing the cross-method comparison would make the contribution considerably more convincing.