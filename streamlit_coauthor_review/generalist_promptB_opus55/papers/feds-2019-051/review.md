# Referee Report

**Manuscript:** "When do low-frequency measures really measure transaction costs?" by Mohammad R. Jahan-Parvar and Filip Zikes (FEDS 2019-051)

---

## 1. Summary

The paper evaluates four families of low-frequency (daily-data) effective-spread estimators against high-frequency benchmarks:

- Roll (1984);
- Hasbrouck's (2009) Gibbs estimator, under two priors;
- Corwin–Schultz (2012), in three variants: censor-after-averaging (M), censor-before (D), truncate-before (P);
- Abdi–Ranaldo (2017), in the same three variants.

The central argument is that the non-negativity devices built into these estimators (censoring, truncation, or a half-normal prior) generate an upward bias that is a function of the efficient-price volatility. Equations (15)–(17) give the intuition using an iid-normal analogy.

The magnitude of this distortion depends on the ratio of the spread to daily volatility, which the authors call the "signal-to-noise ratio." The "D" and "P" variants are inconsistent: their bias does not vanish as T grows.

The paper's main components are:

- **Simulations (Section 3).** In a Roll-model design (Tables 1–3), when the spread-to-volatility ratio is near 5–25%, the low-frequency measures are heavily biased. Their variation is dominated by volatility, as shown by regressions of the estimate on the true spread and volatility (eq. 18).
- **U.S. equities (Section 4.1).** For S&P 1500 stocks over 2003–2017, TAQ effective spreads average about 12 bps. Monthly low-frequency measures average 26–168 bps. Adding 5-minute realized volatility to a regression of the measure on the TAQ spread substantially raises R² and reduces the spread coefficient (Tables 6–17).
- **Foreign exchange (Section 4.2).** For five EBS currency pairs over 2008–2015, the biases are even more extreme (spreads below 1 bp; measures of 13–48 bps). For Hasbrouck and the "P" measures, the spread coefficient becomes insignificant once RV is included.
- **Replication finding.** The authors report that Karnaukh, Ranaldo and Söderlind (2015) present their summary statistics in percent rather than basis points.
- **Asset-pricing simulations (Section 5).** In simulated versions of the Acharya–Pedersen LCAPM and an Ang et al. (2006)-style three-factor model, using low-frequency proxies produces biased liquidity betas and prices of risk, including sign reversals and spurious liquidity risk premia.

The authors conclude that low-frequency measures should be applied with caution to liquid assets. Where they must be used, the consistent CS measure (CSM) estimated over at least a year of data is preferable.

## 2. Overall assessment

The question is important and practically relevant. Low-frequency spread proxies are ubiquitous in asset pricing, anomaly cost evaluation, and the commonality-in-liquidity literature.

The paper's main idea is valuable: judging proxies by their unconditional correlation with high-frequency benchmarks is misleading when both the proxy's bias and the true spread covary with volatility. The clearest contributions are:

- the distinction between consistent ("M") and inconsistent ("D/P") variants;
- the demonstration that the widely recommended D/P variants do not improve with sample size.

The simulations are carefully organized, and the empirical patterns line up well with them, for example the monthly-versus-annual contrast in Tables 6–9.

That said, I have concerns in five areas:

1. **Novelty and framing.** The censoring mechanism is textbook, and the original authors acknowledge poor performance for small spreads.
2. **Alternative explanations.** The empirical bias and volatility loading may partly reflect data and benchmark issues rather than only the statistical mechanism.
3. **Interpretation.** The regression evidence supports "volatility contaminates" more clearly than "volatility primarily drives." It also points toward a constructive remedy that the paper does not pursue.
4. **Scope.** The empirical analysis covers only low signal-to-noise settings, so the question in the title ("When…?") is answered mainly by simulation.
5. **Asset-pricing exercises.** These report only mean estimates and rely on specific design choices that partly hard-wire the result.

There are also several internal inconsistencies in the text and tables that need correcting. I view the paper as promising but in need of a major revision.

## 3. Major comments

### 3.1 Positioning and novelty

The paper notes (pp. 5–6) that Hasbrouck (2009) already warned his estimator performs poorly for liquid assets. CS (2012) and AR (2017) also report simulation biases for small spreads. The mechanism in equations (15)–(17) is standard truncated/censored-normal algebra.

The genuinely new elements are:

- (a) the argument that the bias, as a function of σ, interacts with the spread–volatility correlation to inflate benchmark correlations;
- (b) the explicit empirical decomposition using RV;
- (c) the consistency distinction for D/P variants.

The introduction should foreground these and state precisely what was and was not known. "To the best of our knowledge, this issue has not been recognized" (p. 5) should be qualified, given the explicit warnings in Hasbrouck (2009) and the simulation tables in CS and AR.

### 3.2 Benchmark consistency: half vs. full spread, and the effective-vs-quoted pattern

The paper must document unambiguously that the benchmark and the estimators target the same object.

- **Target of the estimators.** In eq. (1), s is the full proportional spread.
- **Benchmark definition.** Appendix C, eqs. (33) and (35), defines the effective spread as |p − m|/m, with no factor of 2. The text states that (35) "is also used to calculate the TAQ effective spreads." If taken literally, this is a half-spread, while footnote 4 says the paper focuses on the full spread.
- **FX evidence suggestive of a half-spread.** In Table 5, effective spreads are roughly half of quoted spreads (EUR/USD: 0.505 vs 1.071), which would be consistent with a half-spread definition.
- **Implications if the benchmark is a half-spread.** The stated bias ratios would be overstated by roughly a factor of two. The regression slopes in Tables 7, 11, 15 and 18 would also need reinterpretation: a slope near 1 on a half-spread would correspond to a 0.5 loading on the full spread.
- **Comparison with KRS.** The same issue affects the comparison with KRS on p. 26, where the KRS EBS figure (0.584 bps) may itself be a half-spread.

Please also explain why, in Table 4, the effective spread exceeds the quoted spread for the DJIA 30 (4.29 vs 2.92 bps) and the S&P 500 (6.07 vs 5.62 bps). This is unusual. It may reflect volume-weighting versus time-weighting, intermarket sweep orders, or timing issues, but it should be explained.

### 3.3 Alternative (non-statistical) sources of upward bias and volatility loading in the data

The simulations isolate the censoring mechanism under an idealized Roll model. The empirical gaps, however, could partly arise from features of real data that also scale with volatility:

- **CRSP high/low prices.** These come from the consolidated tape and can include odd-lot, late-reported, out-of-sequence, or erroneous prints. Such prints inflate ranges and hence CS/AR estimates, and they are filtered out of the TAQ benchmark.
- **CRSP closing prices.** Post-2003 these are largely closing-auction prices, whose relation to the prevailing bid/ask (and to the "bounce" assumed in eq. 1) differs from continuous-session trades. CRSP also substitutes bid/ask midpoints when there is no trade.
- **Overnight returns.** These affect CS (via the CS adjustment) and RV (which includes squared overnight returns) differently. The simulation design has no overnight component.

A clean way to separate the statistical mechanism from data-construction effects is to recompute the low-frequency measures from TAQ-derived daily high/low/close prices, using the same filters as the benchmark and, ideally, continuous-session-only closes. If the bias and volatility loadings survive, the paper's interpretation is much stronger.

### 3.4 Model misspecification relative to the true spread concept

The Roll model has no adverse selection. In models with an information component (e.g., Glosten–Harris), return serial covariance identifies only the transitory component of the spread, not the full effective spread. Range-based estimators are also affected.

Microstructure theory predicts that the adverse-selection component scales with volatility. This bears directly on interpretation: part of what the paper calls volatility-induced bias could reflect model-implied relations between spread components and volatility.

At a minimum:

- discuss this issue;
- consider realized spreads or price-impact components as additional benchmarks;
- add adverse selection and serially correlated order flow to at least one simulation design.

Relatedly, the simulations fix n = 390 trades per day, while the equity sample averages 8,606 trades per day (Table 4). Range-based estimators are sensitive to discrete sampling of the extremes. Please report sensitivity of Tables 1–3 to n, and consider adding price discreteness (the one-cent tick matters for low-priced stocks).

### 3.5 Interpreting the regressions: "contaminated by" vs. "primarily driven by" volatility

The regressions show two things.

- **The spread information survives.** After controlling for RV, βES remains large and highly significant for most equity measures. Examples from Table 7, Panel A: CSM 0.81 (t = 17.9), CSD 0.66 (t = 19.6), ARM 1.05 (t = 7.58). Some within-estimation coefficients are close to 1.
- **The pattern is consistent with a roughly additive bias.** The measures appear to track spreads conditional on volatility, plus a volatility-dependent level shift.

These results support "contamination" more clearly than the abstract's statement that "it is primarily volatility that drives the dynamics." Three requests follow:

1. **Variance decomposition.** Report regressions on RV alone and a proper decomposition (partial R², or a Shapley/Owen decomposition). The increment in R² from adding RV does not by itself establish primacy when ES and RV are correlated (ρ ≈ 0.4–0.56).
2. **Measurement error in the benchmark.** Discuss errors-in-variables. Any noise in the monthly TAQ benchmark will load onto RV given their correlation. This is likely small for monthly averages, but it should be addressed explicitly.
3. **Bias correction.** Explore a constructive fix. Under the model, the bias is a known function of (s, σ, T), so one could construct a bias-corrected estimator using a daily-data volatility estimate (e.g., Parkinson or Garman–Klass). Alternatively, researchers could residualize low-frequency measures on a range-based volatility proxy. Showing whether such corrections restore a near-unit slope and a near-zero volatility loading would substantially increase the paper's practical value. It would also move the conclusion beyond "use high-frequency data."

### 3.6 Scope: answering "When?" empirically

All empirical samples have spread-to-volatility ratios of roughly 1–8.5% (Tables 4–5). Yet the paper asserts that low-frequency measures are "useful for illiquid assets," and recommends CSM with at least one year of data "for less liquid assets." Neither claim is tested empirically.

To answer the title's question, the authors should:

- Extend the equity analysis to non-S&P 1500 CRSP stocks (micro- and small-caps, where CS and AR claim good performance), and/or to 1993–2002 using monthly TAQ, when spreads were much larger.
- Bin stock-months by the signal-to-noise ratio and report bias, slope, and volatility loading by bin. This would trace out empirically the threshold that Tables 2–3 suggest lies between 25% and 150%.
- Treat the historical claims (pp. 3, 33) more carefully. They rest on average spreads in Jones (2002) and Bessembinder (1994) without corresponding volatilities. Please provide implied signal-to-noise ratios using plausible historical daily volatilities.

The exclusion of small stocks is justified on the grounds that RV is not computable for them (p. 17). However, a daily-range volatility proxy could be used for the analysis of illiquid stocks.

### 3.7 FX analysis: comparability across measures

The CS measures use Thomson Reuters quote-based high/low prices. The Roll, Hasbrouck and AR measures use EBS transaction-based high/low/close prices (p. 25). This makes cross-measure comparisons in Table 18 not like-for-like.

- **Request.** Since the authors have EBS data, please also compute CS from EBS transaction highs and lows.
- **Request.** Clarify whether the Reuters highs and lows are bid, ask, or mid. If they are midquote-based, the spread is arguably not identified from them at all.
- **Request.** Clarify the daily cutoff used for a 24-hour market.
- **Sample size.** The sample is stated as 480 exchange-rate-months in Table 18 but 479 in Table 28. Given the dropped SNB-floor months, please reconcile.

**On the KRS replication.** This is a serious claim about a published paper. Note also that KRS's primary evaluation criterion is correlation, which is unaffected by units. I recommend:

- (i) documenting the replication in an appendix table, matching their sample period and currencies;
- (ii) contacting the authors if not already done;
- (iii) keeping the main text's tone measured.

### 3.8 Asset-pricing simulations (Section 5)

These sections are suggestive but currently underdeveloped.

1. **Report the sampling distribution and rejection rates, not just means.** "Spurious inference" requires showing that standard tests (e.g., Fama–MacBeth or Shanken-corrected t-statistics) over-reject. In the "volatility risk priced" scenario, please report the fraction of replications in which λs is significant at 5%.
2. **Explain the mechanism.** In Table 19, β1 is estimated accurately. The negative λm appears to arise mainly because the net return subtracts a low-frequency spread whose level increases with volatility, and hence with β_i by construction (σi is proportional to β_i, and the spread-to-volatility ratio is constant across stocks). This mechanical channel should be stated explicitly, and its robustness checked when idiosyncratic volatility is not tied to beta. Please also specify whether the second stage uses the single net beta (AP's restricted model) or separate betas.
3. **Clarify design choices.**
   - Liquidity factor scaling: why l_t = 10√T s^m_t?
   - Cross-section size: is 26 stocks reasonable for the LCAPM?
   - Measure choice: why does Table 19 include HL but not HT, while Table 20 includes HT but not HL?
4. **Check Table 20 for transcription errors.** Several entries appear permuted across columns between Panels A and B:
   - "Liquidity risk priced," λs: A reports CSM/CSD/CSP = −11.1/−7.12/−4.18; B reports −4.18/−11.1/−8.11.
   - "Volatility risk priced," λs: A reports 2.54/−2.22/−4.60; B reports −4.60/2.56/−1.61.

   Please verify.
5. **Reconcile with the introduction.** The introduction states that liquidity risk prices range from "−10% to 2.5%" when the truth is zero (p. 4), but Table 20 reports −23.1% for RM.
6. **Consider an empirical counterpart.** Estimating the LCAPM and the three-factor model on the actual 2003–2017 sample, once with TAQ spreads and once with each low-frequency proxy, would show whether the simulated distortions matter in practice. It would also avoid the circularity of evaluating the measures inside the same Roll-model DGP that generates their bias.

### 3.9 Inference details

- **Lag selection.** State the lag choices for Driscoll–Kraay and Newey–West.
- **Annual regressions.** With roughly 14 annual cross-sections (Tables 9, 13, 17), Driscoll–Kraay and Fama–MacBeth/Newey–West standard errors are unreliable. Please acknowledge this and consider alternatives (e.g., clustering by stock, or wild bootstrap).
- **DJIA annual sample.** With 388 stock-years, conclusions such as "the coefficient on RV is essentially zero" for CSM should be presented with appropriate caution.
- **Hasbrouck sampler.** Please report its implementation details: number of sweeps, burn-in, and whether the posterior mean is used. Also clarify whether the IG prior applies to σ or σ².

## 4. Minor comments

1. **Mean vs. bias confusion (pp. 10–11).** At s = 10 bps, the text cites "35 bps for CSM to 236 bps for ARP, or 250% and 2,260%." Those bps figures are the means in Table 1; the biases are 25 and 226 bps, consistent with the stated percentages.
2. **Sample length.** T = 252 (Section 3.3, p. 14) vs T = 251 in Tables 1–3.
3. **Sample period typo.** Table 10's caption gives the sample period as "October 2013"; this should be 2003.
4. **Terminology.**
   - "Guaranteed to be positive definite" (p. 9) should read "nonnegative."
   - "Truncation before censoring (CSP)" (p. 13) should read "truncation before averaging."
   - Notation alternates between λl and λs (Section 5.2).
   - "Consistent with equations (28) and (32)" refers to an equation not yet introduced.
5. **Equations.**
   - Eq. (17) contains a stray comma.
   - The indexing t − j/nT in eqs. (25)–(26) appears to be a typo.
   - Eq. (18) should clarify whether σ_t denotes daily volatility.
6. **Typos.** "will increases," "Accurate measures of transaction are essential," "Thompson Reuters," "unusally," "loq-frequency," "devations," "calculate using."
7. **CRSP–TAQ matching.** Matching by CUSIP alone can be fragile. Consider using the WRDS TAQ–CRSP link table, and report match rates.
8. **Benchmark aggregation.** Daily dollar-volume-weighted spreads are averaged equally across days. Please discuss whether volume-weighting across days changes the results, since closing prices and ranges are not volume-weighted.
9. **Tables.** The 18-column tables are hard to read. Consider moving the full tables to an appendix and presenting key results graphically, for example:
   - bias, slope, and volatility loading plotted against the signal-to-noise ratio;
   - binned scatter plots of each measure against RV conditional on ES quantiles.
10. **Figures 1–3.** Label axes with units (percent vs bps) and state T and n in the panels.
11. **Robustness discussion.** The robustness claims relating to Appendix B (30-minute RV) are well supported. Consider also using a noise-robust estimator (e.g., a realized kernel) in place of 5-minute RV.
12. **Practical guidance.** For empirical researchers, a short summary table would be useful: which measure, what window length, and what minimum spread-to-volatility ratio.

## 5. Recommendation

**Major revision.** The core insight is useful and well illustrated: unconditional correlation with high-frequency benchmarks overstates the quality of low-frequency spread proxies because of a volatility-dependent bias.

To be convincing, the revision should:

- (i) resolve the benchmark-definition and data-construction concerns (Comments 3.2–3.3);
- (ii) temper the "primarily volatility" claim with a proper variance decomposition, and explore bias-corrected or volatility-residualized measures (3.5);
- (iii) extend the empirical analysis to higher signal-to-noise settings so the title's "when" is answered with data (3.6);
- (iv) strengthen the asset-pricing exercises with rejection rates, an explicit mechanism, and ideally an empirical counterpart (3.8);
- (v) correct the internal inconsistencies noted above.

With these changes, the paper could make a valuable contribution to the liquidity-measurement literature.