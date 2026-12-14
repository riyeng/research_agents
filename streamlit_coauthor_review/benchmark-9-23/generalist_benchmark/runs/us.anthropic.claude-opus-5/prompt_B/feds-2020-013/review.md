# Referee Report

**Manuscript:** "Inflation at Risk" (FEDS 2020-013), by David López-Salido and Francesca Loria

**Recommendation:** Major revision (the paper has a good idea and is nicely executed descriptively, but the central claims are under-identified and over-interpreted relative to what the evidence can support).

---

## 1. Summary of the paper

**Question.** How do standard Phillips-curve determinants — labor market slack, inflation inertia, long-run inflation expectations, relative import prices — plus credit spreads shape not only the conditional mean but the *entire conditional distribution* of near-term inflation? The authors label the tail features "Inflation-at-Risk" (IaR).

**Method.** The paper fits quantile regressions of average annualized core inflation over quarters $t$ to $t+4$ on a constrained augmented Phillips curve (eq. 2), where the coefficients on lagged four-quarter inflation and long-run expectations are constrained to sum to one (footnote 13, following Koenker–Ng 2005). Estimated quantiles at $\tau \in \{0.05,0.25,0.75,0.95\}$ are then smoothed into a skewed-$t$ density following Azzalini–Capitanio (2003) and Adrian, Boyarchenko, and Giannone (ABG, 2019). From the fitted densities the authors compute probabilities that average inflation falls below thresholds (1%, 2%, 0%). Samples: U.S. 1973:Q1–2019:Q1 (core CPI baseline; core PCE and Stock–Watson CSI in Appendix C), euro area 1999:Q1–2017:Q4 (core HICP). Inference via "blocks-of-blocks" bootstrap (Appendix B); density calibration via Rossi–Sekhposyan (2019) PIT tests.

**Main findings.**
1. Full-sample: the unemployment gap has modest, mildly asymmetric effects; relative import prices matter mainly for the upper tail; inflation inertia drives the median and upper tail while long-run expectations drive the lower tail ($\hat\lambda_{0.1}=0.96$ vs. $\hat\lambda_{0.9}=0.42$, Fig. 2); credit spreads lower both tails ($\hat\delta_{0.1}=-0.19$, $\hat\delta_{0.5}=-0.02$, $\hat\delta_{0.9}=-0.19$).
2. Post-2000: inertia loses its role to expectations; credit spreads affect mainly the *lower* tail in the U.S., roughly symmetrically in the euro area (Fig. 8).
3. Counterfactual exercise (Fig. 7): pre-2000 coefficients applied to post-2000 data would have implied near-certain deflation during the ZLB period — the "missing disinflation" — while post-2000 coefficients imply near-zero deflation odds.
4. Omitting credit spreads from the quantile model causes the predictive density to fail the Rossi–Sekhposyan calibration test, placing too little mass in the left tail (Fig. 4).
5. External validation: options-implied probabilities of CPI inflation below 1% (Kitsul–Wright), purged of oil/energy/food effects, track the model-implied probabilities; and the loading of options-implied probabilities on the credit spread weakens as the threshold rises (Fig. 16).

---

## 2. Assessment of the research question

The question is timely and policy-relevant, and I agree with the framing motivation: central banks care about the probability of undershooting (or overshooting) targets, not only about the modal forecast, and "flat Phillips curve" discussions conducted entirely in terms of conditional means are potentially incomplete. Draghi's quote is a nice hook.

However, the *originality* is more limited than the introduction suggests. Quantile regressions for inflation with macro conditioning variables exist (Manzan–Zerom 2013; Korobilis 2017; Wolters–Tillmann 2015; Busetti–Caivano–Rodano 2015; Tagliabracci 2018; Ghysels–Iania–Striaukas 2018 — all cited by the authors), and the skewed-$t$-fitting-on-quantiles machinery is taken wholesale from ABG (2019). The genuinely new ingredients are (i) the credit spread in a *quantile* Phillips curve, (ii) the U.S./euro-area comparison, and (iii) the options-based external check. These are worthwhile but incremental. The paper would be strengthened considerably by being more explicit and modest about the marginal contribution relative to these papers, and by stating precisely what the quantile-Phillips-curve specification adds over, say, Manzan–Zerom or Korobilis.

I also note that the paper never delivers on the sharpest version of its own claim. The abstract and Section 1 assert that "the recent muted response of the conditional mean of inflation to economic conditions does not convey an adequate representation of the overall pattern of inflation dynamics." But the post-2000 estimates in Figure 8 show OLS and the three quantile slopes largely overlapping in their confidence bands for the unemployment gap, expectations, and relative prices; the *only* variable for which the authors claim a statistically meaningful asymmetry is the credit spread (p. 23: "in the U.S. financial conditions are the only significant source of asymmetry in the inflation distribution"). The paper's headline message should be recalibrated to match this: the finding is about credit spreads, not about the Phillips curve generally.

---

## 3. Theoretical/conceptual framework

**Concerns.**

(a) *There is no model.* The paper is billed as offering "a new empirical perspective to existing macroeconomic models" (abstract), and Section 2.1 invokes Gilchrist–Schoenle–Sim–Zakrajšek (GSSZ, 2017) and Chevalier–Scharfstein (1996) to motivate why credit conditions should move the inflation *tails*. But the argument on p. 6 is loose. GSSZ is a mechanism about *cross-sectional* heterogeneity in price setting: liquidity-constrained firms raise (or fail to cut) prices, unconstrained firms cut. That mechanism has an ambiguous sign for aggregate inflation and, crucially, it maps into the cross-sectional dispersion of price changes, *not* into the conditional distribution of aggregate inflation across time. The leap from "rich heterogeneity in price settings" to "tails of the aggregate inflation distribution" (p. 6) is asserted, not derived. The parenthetical "when the model is solved at third (or higher) order so as to capture changes in skewness" is a gesture, not an argument — and note that the sign it would predict (constrained firms *not cutting* prices) points toward *less* downside inflation risk from tight credit, i.e., the *opposite* of the paper's empirical finding. The authors should confront this tension directly. As written, the theory section is in tension with the paper's own results.

(b) *The homogeneity constraint.* Footnote 13 imposes $(1-\lambda_\tau)+\lambda_\tau = 1$ with $\lambda_\tau \in [0,1]$ at each $\tau$. This is a strong restriction with quantile-specific consequences: it forces the quantile function to shift one-for-one with the level of inflation/expectations, which mechanically limits how the *shape* of the distribution can respond to those two variables. Since two of the paper's four headline findings concern precisely $\lambda_\tau$ (the claim that expectations drive the lower tail and inertia the upper tail), the reader needs to see unconstrained estimates. Please report the unconstrained model, and report a test of the restriction quantile-by-quantile.

(c) *Interpretation of $\lambda_{0.1}\approx 1$.* On p. 9 and again in Section 5 the authors interpret $\hat\lambda_{0.1}=0.96$ (full sample) and "not statistically different from unity across all quantiles" (post-2000 U.S., p. 23) as meaning expectations govern the left tail. But $\pi^{LTE}_t$ is an extremely smooth, near-trending series over 1973–2019 (it falls from ~8% to ~2%). A coefficient near one on a slow-moving trend in a quantile regression of a persistent variable is close to saying "the left tail tracks the low-frequency level of inflation." Given the constraint in (b), $\lambda$ is essentially identified off the relative contribution of a trend and a four-quarter moving average of the dependent variable — a setting where near-collinearity and the trend/unit-root properties of the regressors make the coefficient hard to read structurally. I would like to see (i) the correlation matrix of regressors by subsample, (ii) results with $\pi^{LTE}$ demeaned/detrended or replaced by a survey-based level plus deviation decomposition, and (iii) some discussion of the statistical properties of quantile regression when regressors are highly persistent (the paper is silent on this).

(d) *$h$-step-ahead overlapping dependent variable.* $\bar\pi_{t,t+4}$ is a four-quarter moving average, so the regressions involve heavy overlap and serial dependence in the "quantile residuals." The block bootstrap (Appendix B) is a reasonable response, but the paper should be explicit that the estimated $\tau$-quantiles of $\bar\pi_{t,t+4}$ are *not* $\tau$-quantiles of one-quarter inflation, and that the smoothing induced by averaging mechanically compresses the tails. Statements such as "non-zero probabilities of deflation" (p. 15, 2009:Q4) refer to the probability of *average* inflation over four quarters being negative — a much stronger event than a single negative quarter. This distinction should be flagged prominently, as policy readers will otherwise misread the numbers.

---

## 4. Data and measurement

The data appendix is commendably detailed. A few issues.

(1) *Long-run inflation expectations, pre-1990.* Appendix A states that from 1990:Q4 onward Consensus Economics 6–10 year CPI forecasts are used, and "before that date we use the series from Blanchard, Cerutti, and Summers (2015)." What exactly is the BCS series (it is itself a constructed proxy)? Splicing two different constructions at 1990:Q4 — squarely in the middle of the sample, and near the subsample break the paper emphasizes — is potentially consequential. Given that $\lambda_\tau$ is a headline parameter, please show that results are robust to (a) using only the post-1990 Consensus data, (b) the SPF and Michigan alternatives mentioned in footnote 26 (report these, don't just assert similarity), and (c) different splicing choices.

(2) *Euro-area expectations.* Appendix A says euro-area long-run expectations are "France and Germany" Consensus forecasts. This is a proxy, not an area-wide measure, and the paper's key euro-area claim is that expectations play a *smaller* role in the left tail than in the U.S. Some of that gap could be measurement error in the euro-area proxy (attenuation bias). This alternative explanation must be addressed.

(3) *Euro-area natural rate.* $u^*_t$ is an HP filter of the unemployment rate itself with $\lambda=1600$ (Appendix A). This is problematic: an HP-filtered gap on a short sample (1999–2017) with a large structural break in 2008–2013 will suffer severe end-point problems precisely in the period of interest, and will mechanically mean-revert the gap. The U.S. uses CBO NROU, so the two economies' slack measures are not comparable — yet the paper draws a direct comparison of $\theta_\tau$ across economies (p. 21). Please use an external euro-area NAWRU (e.g., European Commission/OECD) and re-examine.

(4) *Credit spread comparability.* The U.S. uses the GZ spread; the euro area uses Gilchrist–Mojon (2018) bank credit spreads. These differ in construction and in levels/volatility. The cross-country comparison of $\delta_\tau$ (Fig. 8, bottom row; Fig. 11) therefore conflates differences in the economy with differences in the spread measure. At minimum, standardize the spreads (unit variance within sample) before comparing magnitudes, and report both.

(5) *Options-implied probabilities.* Section 6 uses Kitsul–Wright (2013) probabilities for *headline* CPI inflation and compares them to model-implied *core* probabilities after a GLM "purification" on oil surprises, energy inflation, and food inflation. Two problems. First, option-implied densities are *risk-neutral*; Kitsul–Wright themselves document substantial and time-varying inflation risk premia in these contracts. The paper does not adjust for this and does not even mention it. This substantially weakens the "external validation" framing — the level and even the dynamics of the risk-neutral probability of low inflation can diverge from the physical probability for reasons unrelated to the paper's mechanism. Second, "purifying" a probability by regressing it on contemporaneous energy and food inflation and setting negative fitted residuals to zero (p. 33) is ad hoc. The truncation at zero is not innocuous — it will mechanically produce agreement with a model-implied probability that is itself often near zero. Please show the untruncated residual, the raw series, and a version using core-CPI options if available.

---

## 5. Empirical strategy, identification, and inference

This is the weakest part of the paper, and the place where revision is most needed.

(a) *Nothing is identified causally, yet the language is causal.* The paper repeatedly uses causal verbs: financial conditions "carry substantial downside inflation risks," tight credit "generated times of substantial and persistent downside risks to inflation" (Conclusion), credit conditions "pushed down the lower inflation quantile" (p. 26). The estimation is a reduced-form predictive quantile regression. Credit spreads are forward-looking prices that respond to expected future demand, expected default, risk appetite, and — importantly — expected monetary policy. A high GZ spread in 2008:Q4 is at least partly a *forecast* of the recession, so a negative $\delta_{0.1}$ may simply reflect that credit spreads are a good leading indicator of demand-driven disinflation risk. That is a useful predictive fact, but it is not evidence that "changes in credit conditions are key to understand the dynamics of the inflation tails" in the structural sense the theory discussion (Section 2.1) invokes. Either soften the language throughout to predictive/conditional-distribution language, or provide an identification strategy (e.g., orthogonalize the spread against contemporaneous and lagged activity, use the excess bond premium as the *baseline* rather than a robustness check, or instrument).

Relatedly: the EBP results in Figure D-2 are *not* a robustness check for the same object. The GZ spread contains predictable default risk; the EBP is the component orthogonal to default risk and is the object the cited literature treats as the "financial shock" proxy. If the authors want a credit-*supply* interpretation, the EBP should be the headline specification, and the reader should be told whether the asymmetry survives with EBP in the post-2000 subsample specifically (Figure D-4 shows subsample bars but the text does not discuss them).

(b) *Omitted variables, especially monetary policy.* The specification contains no measure of the policy stance, and no measure of aggregate demand other than the unemployment gap. During 2008–2015 the ZLB binds, spreads spike, the unemployment gap is huge, and the Fed conducts LSAPs. Attributing left-tail movements to "credit conditions" (Figs. 10, 11, 14) when the policy stance is omitted is not persuasive — the historical decompositions in Figure 10 are decompositions *within a possibly misspecified model*, and the shares (66%, 27%, 5%, 2%) should not be presented as if they were structural. I would ask for: (i) a specification including a real-rate or shadow-rate measure; (ii) an explicit statement in the text that the decompositions are descriptive and conditional on the specification.

(c) *Subsample splitting is chosen, not tested.* The break at 2000 is imposed (p. 17), justified by eyeballing the scatter clouds in Figure 2 ("grey" vs. "black" points). No structural break test is reported. Given how central the 1973–1999 vs. 2000–2019 contrast is to Sections 4 and 5, please implement a test for a break in the quantile process (e.g., Qu 2008-type tests for structural change in quantile regression, or at minimum a bootstrapped Wald test on $\hat\beta_\tau^{(1)} = \hat\beta_\tau^{(2)}$), and report sensitivity to alternative break dates (1995, 1998, 2001).

(d) *Sample size and tail estimation.* The post-2000 U.S. subsample has roughly 77 quarterly observations, the euro-area sample roughly 76. With five regressors, estimating the 5th and 95th conditional quantiles — which is what the skewed-$t$ fit requires (Section 2.2) — means the extreme quantiles are being pinned down by a handful of effective observations. The paper reports 68% bootstrap intervals for the 10th/50th/90th quantiles (Fig. 8, B-1) but never reports intervals for the 5th/95th quantiles that actually feed the density, and never propagates quantile-estimation uncertainty into the fitted densities or into the IaR probabilities. **This is a first-order omission.** Every density (Figs. 5, 12, 13) and every probability path (Figs. 7, 14) is presented as a point estimate. Figure 14's claim that the euro-area probability of inflation below 1% was "slightly above 80 percent" versus "around 30 percent" without the spread is exactly the kind of statement that requires an error band. Please bootstrap the entire pipeline (quantile estimation → skewed-$t$ fit → probability) and report bands.

Relatedly, the choice of 68% rather than 90/95% intervals in Figures 8 and B-1 is unusual for an economics journal and should be justified or changed; with 68% bands, "statistically significant" asymmetries are being claimed at roughly a one-standard-error threshold.

(e) *Quantile crossing.* Footnote 4 cites Chernozhukov–Fernández-Val–Galichon (2010) on non-crossing, but the paper never states whether crossing occurs in its estimates, nor whether any rearrangement was applied. Given the constrained specification and small subsamples, this matters for the skewed-$t$ fit. Please report.

(f) *The Rossi–Sekhposyan test as implemented.* The authors acknowledge (note to Fig. 4 and footnote 24) that the critical values are derived for a *fixed* rolling window but they use an *expanding* window, so "confidence bands should be taken as general guidance." They then, in footnote 24, say the rolling-window version confirms the result but the results are "available upon request." For a claim this central — that the no-credit-spread model is *rejected* while the baseline is *not* — the correctly-implemented version must be in the paper, not in an unreported appendix. Also: the initial window is 20 years, so the evaluation sample starts around 1993 and is ~26 years of overlapping 4-quarter observations, i.e., roughly 26 independent observations. The test has very little power here, so "the baseline passes" is weak evidence in its favor; this should be said. Finally, the test is applied to the *whole* density; given that the claim is about the left tail, a tail-focused evaluation (e.g., quantile scores / weighted CRPS at low quantiles, or Diebold–Mariano comparisons of quantile loss between the two models) would be far more informative and should be added.

(g) *The "counterfactual" in Figure 7.* The exercise is: apply pre-2000 coefficients to post-2000 data. Two issues. First, it is labeled "counterfactual," but it is simply out-of-sample extrapolation of a model whose regressors (notably $\pi^{LTE}$, which falls from ~4% to ~2%) now sit far outside their estimation support at the relevant quantiles — a linear-in-$x$ quantile model extrapolated in this way can easily produce "deflation with probability one," which is what Figure 7 shows. That is a statement about extrapolation fragility as much as about economics. Second, the authors themselves note (p. 19) that this result "had already been explored and established by Blanchard, Cerutti, and Summers (2015)" for the mean. The genuine increment is the distributional analogue, which is fine, but the exercise should be presented with appropriate caveats and with a check on whether the regressor values lie inside the pre-2000 support.

(h) *Section on skewness (eqs. 7–9, Appendix E).* The derivation is not right as written. In moving from (7) to (8) the authors apply Leibniz's rule but drop the boundary term (the upper limit $\bar\pi^*$ is fixed, so that term is indeed zero — fine), yet then the chain rule is applied as $\partial f/\partial \bar\pi \cdot \partial \bar\pi/\partial x_t$, which treats the *integration variable* $\bar\pi_{t,t+k}$ as a function of $x_t$. That is a category error: inside the integral, $\bar\pi_{t,t+k}$ is a dummy variable of integration, not a function of $x_t$. The correct statement is that $x_t$ enters through the parameters $(\mu_t,\sigma_t,\eta_t,\kappa_t)$, and the derivative is $\int^{\bar\pi^*}\sum_j (\partial f/\partial\theta_j)(\partial\theta_j/\partial x_t)\,d\bar\pi$ — exactly the dependence the authors say they "abstract from" (p. 30). Step (9) then substitutes $\beta_{OLS}$ for $\partial\bar\pi/\partial x_t$, which is inconsistent with the paper's own premise that the effect is quantile-specific. The qualitative point — that the marginal effect of $x_t$ on $\Pr(\bar\pi<\bar\pi^*)$ depends on the local density mass, hence on skewness — is correct and intuitive, and Figure E-1 illustrates it fine. But the algebra should be redone properly or replaced by the numerical illustration alone.

---

## 6. Do the results support the conclusions?

Partially.

**Supported.** (i) The conditional distribution of one-year-ahead inflation exhibits substantial variation in shape over 1973–2019, including in the post-2000 low-mean period (Figs. 5, 9). This is a clean descriptive contribution. (ii) Credit spreads have predictive content for the lower tail of U.S. inflation that is larger than for the median or upper tail in the post-2000 sample (Fig. 8, bottom right). (iii) The U.S./euro-area contrast in the left tail's post-crisis recovery (Fig. 9) is striking and worth documenting.

**Not adequately supported.**
- "Changes in credit conditions are *key* to understand the tail-risk dynamics of inflation" (abstract, conclusion). Given (a) no identification, (b) no policy-stance control, (c) no uncertainty bands on the probabilities, and (d) the fact that in the euro area the effect is described as *symmetric* across quantiles (p. 23) — i.e., a level shift, not a tail phenomenon — the word "key" and the tail framing are too strong. In the euro area, the finding is that credit spreads shift the whole distribution; that is a conditional-mean result dressed in distributional clothing.
- "A feature overlooked by much of the literature" (abstract). GSSZ (2017) and Gilchrist–Zakrajšek (2015) are explicitly about firm-level heterogeneity in price setting under financial constraints; the authors themselves quote them anticipating distributional effects (p. 6). "Overlooked" overstates the gap.
- The external validation in Section 6. Without a risk-premium adjustment, and with an ad hoc purification plus truncation, the "very suggestive" co-movement in Figure 15 (bottom) is not strong evidence. Figure 16's rescaling is particularly problematic: the coefficient for the below-1% probability is *rescaled to match* the quantile-regression slope on the lowest quantile (note to Fig. 16), after which the authors observe that "the estimated slopes are very similar to each other." This is circular — the level is imposed by construction, so only the *pattern across thresholds* is informative, and that pattern (weakening as the threshold rises) is a single qualitative fact with wide confidence intervals in the left panel. Please restate the claim as the (weaker) pattern result and drop the "very similar" language.

---

## 7. Robustness, alternative explanations, external validity

Strengths: Appendix C (core PCE, Stock–Watson CSI), Appendix D (oil vs. import prices; corporate bond spread, EBP, NFCI) are genuine efforts, and the transparency about the core-PCE credit-spread results being *inconsistent* with core CPI in the full sample (Appendix C text, and $\hat\delta_{0.1}=+0.09$, $\hat\delta_{0.9}=+0.38$ in Figure C-2) is creditable. But this fragility deserves discussion in the main text, not burial in an appendix: for the Fed's preferred inflation measure, the full-sample sign of the credit-spread effect on the tails *flips*. The authors' reply is that subsample stability resolves it (Figs. C-3, C-4) — but then the claim is that the credit-spread/tail relationship exists only post-2000, in a ~77-observation sample dominated by one episode (2008–2012). This is essentially a single-event identification, and the paper should say so.

Alternative explanations that should be addressed explicitly:
1. **One-episode driving.** Drop 2008:Q1–2010:Q4 (and separately 2011–2013 for the euro area) and re-estimate. If $\delta_{0.1}$ collapses, the interpretation must change.
2. **Credit spread as demand forecaster.** Add expected/realized GDP growth or the ABG-style NFCI-plus-growth specification; does $\delta_{0.1}$ survive?
3. **Nonlinearity vs. heteroskedasticity.** Much of what quantile regressions pick up can be pure conditional heteroskedasticity (spread high ⇒ inflation more volatile) rather than genuine asymmetry. A location-scale model $\pi = x\beta + (x\gamma)\varepsilon$ would reproduce fanning quantiles with no skewness channel. Please report a test against a location-scale alternative; otherwise the "asymmetry" claim is not separated from "volatility."
4. **Small-sample tail bias.** With ~77 observations, the 5th/95th conditional quantiles are severely downward/upward biased in a way that inflates the apparent tail movements.

External validity: the euro-area sample is short, the measurement is non-comparable (points 3.2–3.4 above), and no other economies are examined. The claim in the abstract that the finding holds "in the United States and in the Euro Area" is therefore thin; and as noted, the euro-area result is not a *tail* result by the authors' own description.

---

## 8. Clarity, organization, presentation

The paper reads well in places and the narrative arc (Great Inflation → Volcker → Great Moderation → GFC → euro-area sovereign crisis) is engaging. But presentation needs substantial work.

**Figures — serious problems.**
- **Axis labels are missing almost everywhere.** Figures 3, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, and most appendix figures have no axis labels in the version supplied. In Figure 6 and its appendix analogues, the six panels are not labeled with which coefficient they display — the reader must infer from ordering. Figure 8 and B-1 have no row labels for variables. Figure 14's two rows are distinguishable only from the caption. Figure 16 has no $y$-axis units. This must be fixed.
- **Figure 2** plots "partial fitted regression lines" against scatterplots of raw $\bar\pi_{t,t+4}$ on a single regressor. These are not comparable objects: the lines are conditional on other covariates, the dots are not. The visual impression of fit (or of the slope) is therefore misleading. Please either plot added-variable (partial residual) scatters or drop the raw dots.
- **Figure 5**'s inset "inverse CDF" panels lack axis labels and the mapping to the main panel is unclear. Figures 12/13's right columns are titled "Skewness" in the figure heading but the note says they are inverse CDFs; these are different objects. Fix the labeling.
- **Figure 10** presents shares (66%/27%/5%/2%) computed after "the share of the constant term is distributed across the inflation determinants based on their relative shares" (note to Fig. 10). This is an arbitrary allocation rule that can materially change the reported shares, and there is no discussion of sensitivity. Either drop the percentages or show robustness to alternative allocations (e.g., leaving the constant as a separate bar).
- Several figures (7, 14, C-9, F-1, F-2) have no legends identifying line colors beyond the note.

**Tables.** There are none. A paper whose central claims are about specific coefficients should report a table of point estimates and standard errors for all quantiles and both subsamples, for both economies, and for the robustness specifications. Reading $\hat\delta_\tau$ off figure captions is unacceptable for replication.

**Text.**
- Numerous typos/garbled words: "bully financial markets" (p. 11, presumably "bullish"), "we will further study" (Conclusion, tense), "Inffation" in the Ghysels et al. reference, "an analysis forsaken by much of the literature" (Conclusion — "forsaken" is odd; presumably "forgone" or simply "neglected"), "a favorite whipping boy" (p. 17) is informal for a Fed working paper.
- Footnote 3 ("Readers may glean some lack of novelty in this label") is a strange self-deprecation; either own the label or drop the footnote.
- Section 4 opens by referring to "two distinct subsamples" and then Figure 6's note says "(i) 1973-1999 and (iii) 2000-2019" — the "(iii)" suggests a three-subsample version was cut; clean this up (it recurs in Figures C-3, C-4, D-3, D-4, D-5).
- Section 4's text on p. 17 says the results "point to a greater role for the labor market recovery and well-anchored inflation expectations in supporting average inflation," which does not follow from the sentence that precedes it about credit conditions increasing deflation odds. Rewrite.
- The paper never states the number of observations for any specification. Please add.
- Consistency: is $\pi^*_{t-1}$ (eq. 2) the average of the four quarters ending at $t-1$ or at $t$? Section 2.1 says "average inflation over the previous four quarters" but the subscript is $t-1$. Define precisely, and state whether there is overlap between $\pi^*_{t-1}$ and $\bar\pi_{t,t+4}$ (there should be none, but the reader cannot verify).

---

## 9. Specific requests, in priority order

1. **Report uncertainty for the objects you interpret.** Bootstrap the full pipeline (quantiles → skewed-$t$ → probabilities); put bands on Figures 5, 7, 9, 11, 12, 13, 14. Report 90% (not 68%) intervals in Figures 8/B-1 and add 5th/95th quantile estimates.
2. **Add tables** of coefficients and standard errors for all specifications.
3. **Test the break at 2000** rather than imposing it; show sensitivity to the break date.
4. **Test the homogeneity constraint** and report unconstrained estimates.
5. **Address the single-episode concern**: drop 2008–2010 (U.S.) and 2011–2013 (EA); report.
6. **Make the EBP specification the baseline** for any credit-supply interpretation, or drop the structural language.
7. **Add a policy-stance variable** and a demand/activity variable; show $\delta_{0.1}$ survives.
8. **Test location-scale vs. genuine asymmetry.**
9. **Fix the euro-area $u^*$** (external NAWRU) and the expectations proxy; standardize spreads for cross-country comparison.
10. **Fix or replace the derivation in eqs. (7)–(9).**
11. **Implement Rossi–Sekhposyan with the correct (fixed rolling) window** in the main text; add tail-focused scoring rules (quantile loss / weighted CRPS) comparing baseline vs. no-spread.
12. **Address risk premia** in the options-implied probabilities; remove the truncation in the purification step; restate Figure 16's claim as a pattern, not a level match.
13. **Fix all figure labeling.**
14. **Recalibrate the abstract and conclusion** to the credit-spread-specific, post-2000, predictive nature of the finding; moderate "overlooked by much of the literature."

---

## 10. Overall

The paper takes a sensible and topical idea — look at the whole conditional distribution of inflation, not just its mean — and executes a competent ABG-style implementation on a Phillips-curve specification, with a nice U.S./euro-area comparison and an imaginative options-based cross-check. The descriptive material in Figures 5, 9, and 11 is genuinely informative, and the honest reporting of the core-PCE discrepancy in Appendix C is to the authors' credit.

But in its current form the paper's conclusions outrun its evidence in three ways: there is no identification behind causal language about credit conditions; there is no uncertainty quantification behind the densities and probabilities that constitute the paper's headline output; and the distributional claim that survives scrutiny is narrow (post-2000, U.S., core CPI, credit spreads) rather than the broad "Phillips curve lives in the tails" story in the abstract. The conceptual motivation from the financial-frictions literature also points in the opposite direction from the empirical result, which the paper does not confront.

None of these problems is fatal. Items 1, 2, 5, 7, and 14 above are the essential ones; with those addressed and the framing recalibrated, this could be a useful and publishable contribution. I would be happy to look at a revision.