# Referee Report

**Manuscript:** "Time-varying uncertainty of the Federal Reserve's output gap estimate" (FEDS 2020-012)
**Author:** Travis J. Berge

---

## 1. Summary of the Paper

The paper asks how precisely the output gap can be measured, both in real time and ex post, when the object of interest is never observed. The author assembles a real-time panel of Federal Reserve Board staff (Greenbook/Tealbook) output gap estimates covering backcasts, nowcasts, and forecasts (horizons h = −12 to +8), and treats the collection of vintage estimates for a given calendar quarter as noisy measurements of a single latent output gap. The measurement model is a one-factor stochastic-volatility (FSV) state-space model: each vintage estimate loads on a common latent factor with horizon-specific loadings and autocorrelated idiosyncratic errors, and both the factor innovation and each idiosyncratic error have log-volatilities following independent random walks (equations 1–5). Estimation is Bayesian MCMC, with the standard Kim–Shephard–Chib mixture approximation for the volatility blocks (Appendix A2).

Three sets of results follow. (i) Descriptive statistics (Tables 1–2) on revisions computed over a fixed 12-quarter window show noise-to-signal ratios of roughly 0.2–0.35 for backcasts, ~0.47 for nowcasts, and above 1 for forecasts beyond about six quarters; the Tealbook compares favorably to a battery of univariate filters. (ii) Model estimates (Figures 2–5) of the latent gap, its time-varying volatility, and horizon-specific measurement uncertainty; the 90% credible interval for the 2013Q3 nowcast is about 1.4 pp wide and widens to about 5.5 pp at the eight-quarter horizon. Forecast uncertainty is countercyclical. (iii) An auxiliary recursive VAR (Section 5) in which innovations to the latent factor and to its log-volatility are inserted; gap innovations generate persistent, "demand-like" responses in output, employment, and wages but muted inflation responses, while volatility innovations generate contractionary responses. Innovations extracted from HP- and Hamilton-filter-based FSV models produce responses the author characterizes as counterintuitive, which he interprets as evidence favoring the Tealbook gap.

---

## 2. Assessment

This is a careful, well-executed empirical paper on a question of genuine policy relevance, and the central methodological idea — using the *cross-vintage* dimension of a judgmental forecast to identify a latent gap and its time-varying measurement uncertainty *without* having to designate a "true" vintage — is clever and, to my knowledge, new in this literature. The extension of Orphanides–van Norden and Edge–Rudd from nowcasts to the entire forecast/backcast path is a real contribution, since as the author correctly notes (p. 2) policy is set on the expected path, not the current quarter. The dataset assembly (Appendix A1.1, Table A1) is a public good. The paper is generally clearly written and the exhibits are informative.

That said, I have substantive concerns about identification in the factor model, about the interpretation of the latent factor, and — most seriously — about the VAR exercise in Section 5, which I think does not support the claims made for it. My overall recommendation for a general-interest or good field journal would be **major revision**. For a working-paper series the paper is publishable as is, but the issues below should be addressed before journal submission.

---

## 3. Importance and Originality

The question is important. Output gap mismeasurement is central to the Orphanides critique of activist policy, to the design of robust policy rules, and to current debates about the post-2008 and post-2020 supply side. Providing horizon-specific, *time-varying* uncertainty bands around a judgmental gap forecast is exactly the input that Reifschneider–Tulip-style fan charts and Orphanides-style attenuation rules require.

The originality is moderate-to-good. The FSV machinery is off the shelf (Pitt–Shephard; Del Negro–Otrok; Clark–McCracken–Mertens), and the "successive vintages as noisy measures" idea is close to Jacobs–van Norden (2011), which the author cites. What is new is (a) the application to the full horizon profile of a judgmental gap, (b) the avoidance of a "final" benchmark vintage, and (c) the stochastic volatility on both the latent gap and each horizon's measurement error. I would encourage the author to sharpen the statement of the incremental contribution relative to Jacobs–van Norden and Clark–McCracken–Mertens in the introduction; at present the differences are asserted rather than demonstrated.

---

## 4. Relation to the Literature

The literature discussion is competent but has gaps.

- **Unobserved-components / multivariate gap models.** The paper's framing — "many prominent output gap estimates ... are produced judgmentally, so there is no formal statistical model from which to derive measures of uncertainty" (p. 1) — is fair for the Tealbook, but the paper never engages with the sizable literature that *does* produce model-based gap uncertainty (e.g., Laubach–Williams-type or Kalman-filter UC models). A reader will want to know how the credible intervals here compare to the filter uncertainty in such models, and whether the two are measuring the same thing. As it stands, the reader has no external benchmark for whether a 1.4 pp 90% interval on the nowcast is large or small.

- **Measurement-error models for data revisions.** Jacobs–van Norden (2011) is cited only in passing (p. 9) in connection with spillovers. Their taxonomy of "news" vs. "noise" revisions is directly relevant: the model here imposes that revisions are pure *noise* (the measurement errors are independent of the factor by construction, eq. 4). If Tealbook revisions are partly *news* — i.e., the staff's estimate is an efficient conditional expectation and revisions reflect genuinely new information — then the model is misspecified, and the "measurement error" variance conflates staff error with the arrival of information. This distinction deserves explicit discussion and, ideally, a test. It matters a great deal for the interpretation offered on p. 14 ("the share of uncertainty due to macroeconomic uncertainty ... and the irreducible portion of the forecast variance").

- **Output-gap-based policy attenuation.** Orphanides (1998) is cited, but the paper stops short of the natural payoff: given the estimated time-varying horizon-specific uncertainty, how much should the gap coefficient in a policy rule be attenuated, and how does that attenuation vary over the cycle? This would substantially raise the paper's policy relevance at modest cost.

---

## 5. The Model and Conceptual Argument

### 5.1 What is the latent factor?

The author is commendably candid that the factor is "not a 'true' output gap ... it is the output gap implied by the estimates ŷ" (p. 10). But the paper then slips repeatedly into treating the factor as if it were the truth. Two examples:

- Section 5.3 defines "macroeconomic uncertainty shocks" as "shocks to the variance of the **true** latent output gap" (p. 30, Discussion; emphasis added).
- The variance decomposition in the middle panel of Figure 3 is described as splitting forecast variance into "the variance of the common factor — a measure of macroeconomic uncertainty and **the irreducible portion of the forecast variance**" (p. 14).

This last claim is not right as stated. $e^{h_{ft}}$ is the conditional variance of the innovation to the *common component of staff estimates*, not the conditional variance of the true gap around the staff's information set. There is no sense in which it is "irreducible": a better forecaster with more information could have a smaller innovation variance. Likewise, the idiosyncratic variance $e^{h_{it}}$ is not a measure of staff forecast error relative to truth; it is the horizon-$i$ vintage's deviation from the common component of *all* vintages. If all vintages are biased in the same direction — which is exactly what happens if, say, potential output is persistently mismeasured, the central concern of this literature — the factor absorbs the error and the idiosyncratic variances understate true uncertainty. **This is the paper's most important conceptual limitation and it needs to be stated prominently, not buried.** The uncertainty measures here are lower bounds on uncertainty about the truth, and are better described as measures of *disagreement across vintages* than of accuracy.

### 5.2 Identification of the factor at the ends of the horizon profile

The factor loadings in Figure 4 are insignificant (90% CIs include zero) for horizons beyond +5, and the loading is fixed at 1 at h = −12. Two problems follow.

First, the normalization choice is consequential. Setting $\lambda_{-12} = 1$ means the factor is anchored to the *12-quarter backcast*, i.e., the most heavily revised, most "ex post" estimate. Combined with the AR(1) idiosyncratic errors and the AR(2) factor, this makes the latent gap essentially a smoothed version of the ex-post staff estimate. That is a defensible object, but it undercuts the claim (p. 4, p. 19) that the approach "sidesteps having to assume a particular vintage is true." In effect, a particular *horizon* is assumed to be an unbiased measure with loading exactly one. A robustness exercise normalizing on the nowcast (or normalizing the factor variance instead of a loading) would be valuable, and I would expect the credible intervals in Figures 2 and 5 to change.

Second, if $\lambda_h \approx 0$ for $h > 5$, then the long-horizon forecasts are essentially uninformative about the factor and the model is close to unidentified in that region. It is then unsurprising that forecast uncertainty is enormous — this is partly mechanical. The paper should report how much the latent factor and its volatility change when $H$ is reduced from 8 to, say, 4 or 5.

### 5.3 Zero-mean measurement errors and unbiasedness

The assumption that $E[e_{it}] = 0$ for all $i$ (p. 9) is a strong restriction: it rules out horizon-specific bias, in particular the possibility that long-horizon gap forecasts are systematically optimistic. Table 1 shows mean revisions of −0.17 at h = 4 and **−0.51 at h = 8**, with the author noting the bias is not statistically meaningful given the large standard deviation. But with N = 57 and a standard deviation of 2.39, the test has very low power; failure to reject is weak evidence of unbiasedness. Moreover, the sample includes one enormous negative outlier (−8.4 pp, 2009Q2), so the mean is not robust. More importantly, the citations offered for unbiasedness (Messina et al.; Reifschneider–Tulip; Berge–Chang–Sinha) concern *observable* variables (GDP growth, unemployment, inflation), not the gap, whose bias properties depend on potential output mismeasurement — a quite different matter. I would like to see either (i) a specification allowing horizon-specific intercepts identified by a different normalization, or (ii) a serious defense of the restriction, or at minimum (iii) an explicit acknowledgment that estimated forecast uncertainty conditions on unbiasedness and would be larger otherwise.

### 5.4 Random-walk log-volatilities and the missing-data structure

Two technical points:

(a) The log-volatilities follow driftless random walks (eq. 5). Over a 30-year sample with 21 series this is standard practice, but it means the model cannot distinguish a permanent level shift in uncertainty from a transitory spike, and it makes the "share of variance" decompositions in Figure 3 sensitive to the $\sigma_i$ priors. Table A4 shows an IG(1/2,1/2) prior for $\sigma_i^2$ whose 95th percentile is 254 — this is not "extremely flat" in a benign sense; it is a prior with enormous mass on wildly variable volatilities. Given that the posterior medians for $\sigma_i$ cluster tightly around 0.38–0.50 (Table 3), the data are evidently informative, but a sensitivity check with a tighter, more conventional prior (e.g., as in Primiceri) should be reported.

(b) The missing-data problem is severe and is not adequately quantified. Table A1 shows that the *complete* path is available only from May 1996, and the near-term path only from August 1987. So for 1984–1987 the model has exactly *one* observation per quarter (the nowcast), and for 1987–1996 only a few. The author acknowledges this ("the credible intervals widen at both ends of the sample," p. 11), but the reader is never told how many non-missing series feed each quarter. **Please add a figure or table showing the number of available vintage estimates by quarter.** Without it, the reader cannot tell whether, e.g., the estimated decline in factor volatility from 1984 to the early 1990s (bottom panel of Figure 2) is economic (the Great Moderation) or an artifact of the data becoming richer. Similarly, the strikingly wide pre-1990 intervals in Figure 10 are almost certainly a data-availability artifact, yet the comparison with HP/Hamilton in that figure — which use *complete* real-time GDP vintages throughout — is not apples-to-apples. This asymmetry should be flagged wherever Figure 10 and Figure 11 are discussed.

---

## 6. Data and Measurement

The real-time data work is careful and well documented (Appendices A1.1–A1.4). A few comments:

1. **The 12-quarter revision window.** Fixing $\tilde v = v + 12$ is a sensible way to avoid designating a final vintage, and I like it. But it is not innocuous: the chosen window determines the reported noise-signal ratios, and 12 quarters is short relative to the horizon over which potential output estimates are revised (annual NIPA revisions, benchmark revisions, and — crucially — the multi-year reassessment of potential after 2008). Table 1's nowcast noise-signal ratio of 0.47 would almost certainly be larger with $i = 20$ or 24. Please report sensitivity to $i$.

2. **Sample-period comparability.** The paper repeatedly notes that its noise-signal ratios are smaller than Orphanides–van Norden's and attributes this to sample period (p. 7). But the difference also reflects the different revision window and the different "final" benchmark. A short paragraph disentangling the three sources of difference would strengthen the descriptive section considerably.

3. **Univariate filter comparison (Table 2).** Estimating the trend models always beginning in 1960Q1 while GDP vintages start in 1965Q4 (fn. 14) means the early filter estimates use very short samples; this should be noted. Also, the Hamilton (2018) filter is a *forecast-error* regression and is not designed to deliver a "gap" comparable to an HP cycle; some discussion of whether the low noise-signal ratio in Table 2 reflects genuine stability or simply a less cyclical object would help. Relatedly, the Mueller–Watson (2017) implementation is not described at all — which bandwidth/frequency window is used? This is not reproducible as written.

4. The manuscript as supplied has no reported title/author on the FEDS cover page in the extracted text ("Title: Unknown"), and several tables have garbled numeric formatting from the PDF (e.g., "3⁄ percentage point" on p. 16, "43/4" on p. 17, and the reversed axis labels in the figures, e.g. "001 57 05 52 0"). These are presentation artifacts but should be fixed.

---

## 7. Empirical Strategy in Section 5 (the VAR exercise)

This is where I have the most serious reservations, and I think the section as currently written overreaches.

### 7.1 Generated regressors and the two-step procedure

The VAR uses posterior median estimates of the factor innovation and of the log-volatility innovation as if they were data. No account is taken of the (large!) estimation uncertainty in these objects. Given that the paper's *central message* is that the gap is very imprecisely estimated, it is internally inconsistent to then plug a point estimate of its innovation into a VAR and report bootstrap confidence bands that ignore that imprecision. At a minimum, the author should re-estimate the VAR over a set of draws from the FSV posterior and report bands that integrate over both sources of uncertainty. I would expect the bands in Figures 7, 9, and 11 to widen materially, which bears directly on the model-comparison conclusions in Section 5.4.

### 7.2 Are these "shocks"?

The factor innovation $u_{ft}$ is, by construction, a *reduced-form* innovation to a latent variable extracted from staff forecasts. Table 4 shows it is correlated 0.48 with Fernald TFP, −0.53 with the excess bond premium, −0.41 with realized volatility, and 0.25 with Romer–Romer. The author reads this as showing the gap is "an amalgamation of many different macroeconomic shocks" (p. 19) — fine. But then ordering this amalgamation third in a recursive VAR and calling the result an impulse response to "an output gap innovation" is hard to interpret structurally. The responses in Figure 7 are labeled "consistent with what may be denoted an aggregate demand shock" (p. 21), yet the author also notes output settles "at a permanently higher level, consistent with the positive correlation between output gap and TFP innovations" — i.e., the response has a large supply component. A *demand* shock that permanently raises output is a contradiction in terms in most frameworks. The interpretation should be much more agnostic.

The Romer–Romer correlation of 0.25 is genuinely puzzling and the author flags it as "surprising" (p. 20) — as well he might, since RR shocks are constructed to be orthogonal to Greenbook forecasts of output, unemployment, and inflation. A positive correlation between a *contractionary* policy surprise and a positive gap innovation is a red flag for the construction of one or both series. Note that the author has *extended* the RR series himself using the Wu–Xia shadow rate as a proxy for the intended funds rate at the ZLB (Appendix A1.3) — a nontrivial and debatable step. Please report the correlation over the pre-ZLB sample only, and discuss.

### 7.3 The model-comparison claim (Section 5.4 and the abstract/conclusion)

The paper's most quotable claim is that the HP- and Hamilton-based gaps produce "counterintuitive" responses, hence "the output gap measured by those models in real-time is gravely mismeasured" (p. 30). I do not think the evidence supports this.

- The comparison is confounded by **sample**: the Tealbook-FSV baseline is 1984–2013, while the HP/Hamilton FSV models are 1962–2018. The author himself shows (Figure 11, "Tealbook (1964–)") that the *Tealbook* responses change substantially on the long sample — core CPI goes from muted to "very strong," and hours/employment/output overshoot. So sample period, not filter choice, drives much of the difference.
- The comparison is confounded by **data availability**: the Tealbook panel is very thin before 1996 (see §5.4 above), while HP/Hamilton panels are complete.
- The criterion is **informal**. "Less comprehensible" (p. 3), "puzzling," and "counterintuitive" are not testable standards. The author explicitly motivates the paper by criticizing the existing literature's inflation-forecasting criterion as impracticable (p. 1) and offering a "new framework to discriminate between various output gap estimates." But the replacement criterion is the author's prior about impulse response signs. That is a weaker, not a stronger, standard. If the goal is discrimination, a formal loss function is needed — e.g., out-of-sample predictive accuracy for a vector of macro variables, or a formal test of sign restrictions.
- Finally, the *logic* is problematic. The Tealbook is a judgmental forecast that *conditions on* the staff's read of employment, wages, prices, and financial conditions. It would be astonishing if innovations extracted from it did *not* line up sensibly with subsequent movements in those same variables. The HP filter, by contrast, uses only GDP. Finding that the Tealbook-derived innovation "explains" employment and wages better is close to tautological and says little about which object better measures the gap. I would recommend either substantially weakening the claim or replacing this section with a genuine predictive horse race.

### 7.4 Uncertainty shocks (Section 5.3)

Placing the volatility innovation *last* is described as "conservative" (p. 25), but with a recursive scheme, last-ordering means the uncertainty shock is defined as the component orthogonal to contemporaneous movements in *everything else including the gap itself* — and yet the third panel of Figure 9 shows the *gap* responding negatively on impact. If the gap is ordered third and the uncertainty shock last, the contemporaneous response of the gap should be zero by construction. Either the ordering is not as described, the plotted variable is not the same object, or there is an error. **This needs clarification.** More generally, the claim that the responses are "qualitatively similar or perhaps somewhat larger than" those in Bloom (2009) and Jurado et al. (2015) is asserted without any quantitative comparison; given scale differences in how uncertainty shocks are normalized, a like-for-like comparison is needed.

### 7.5 Minor VAR issues

- Lag order is never reported. Neither is whether variables enter in levels or growth rates (Table A3 says "Log" — so levels of logs, in a VAR with a shadow rate and a stationary gap innovation). With a 20-quarter horizon, cointegration/unit-root considerations matter for the long-run responses that the paper interprets substantively (e.g., "output settles at a permanently higher level," p. 21).
- Table A3 lists real consumption, real investment, the GDP deflator, and industrial production, none of which appear in the reported VARs. Please align the appendix with the specifications actually estimated.
- The variance decomposition (Table 5) is interpreted as "output gap shocks are associated with large fractions of forecast error variance for real activity" (p. 22). Since the gap innovation is extracted from forecasts that condition on real activity, this is again close to mechanical. The comparison to employment's own contribution is helpful but the interpretation should be more guarded.
- "The response of the policy rate to the output gap is very close to the one-to-one response prescribed by the Taylor (1999) rule" (p. 21) — Taylor (1999) specifies a coefficient of 1.0 on the *gap* in a rule for the *level* of the funds rate; an impulse response of the policy rate to a gap innovation is a different object (it embeds the persistence of the gap and the inflation response). The comparison as stated is not valid.

---

## 8. Do the Results Support the Conclusions?

Partly.

**Supported:** (i) The descriptive result that Tealbook gap uncertainty rises sharply with horizon, with noise-signal ratios crossing one around h = 6, is solid and novel. (ii) The result that backcast uncertainty is low and nowcast uncertainty moderate, broadly confirming Edge–Rudd on an extended sample including the Great Recession, is credible. (iii) The finding that *forecast* uncertainty is countercyclical (top panel of Figure 3) is interesting and, I think, robust to the concerns above, since it is driven by the well-identified short/medium horizons. (iv) The point that a substantial share of nowcast uncertainty is attributable to the common factor rather than horizon-specific error is interesting, subject to the reinterpretation in §5.1.

**Not supported as stated:** (i) That the estimates measure uncertainty about the *true* gap (§5.1). (ii) That the Tealbook gap is demonstrably superior to filter-based gaps (§7.3). (iii) That the volatility of the factor is a measure of "macroeconomic uncertainty" comparable to Jurado et al. — it is the conditional volatility of the common component of Fed staff gap estimates, which is a narrower and more particular object. (iv) The claim in the abstract that "increased macroeconomic uncertainty ... produces pronounced negative responses to other macroeconomic variables" — "produces" implies causality that a recursive VAR with a generated regressor cannot deliver.

---

## 9. Robustness, Alternative Explanations, External Validity

The robustness appendix (Figures A1–A6: alternative orderings, pre-recession sample, total CPI, alternative shocks) is a genuine strength and the results are reassuringly stable. The convergence diagnostics (Figure A7, following Primiceri and Baumeister–Peersman) are appropriate and reassuring.

Robustness checks I would like to see added:
1. Sensitivity of Tables 1–2 to the revision window $i$.
2. Sensitivity of the FSV results to the normalization ($\lambda_{-12} = 1$ vs. alternatives).
3. Sensitivity to $B$ and $H$ (especially reducing $H$ given the insignificant long-horizon loadings).
4. Sensitivity to the $\sigma_i^2$ prior.
5. A version with horizon-specific intercepts (or a direct test of horizon-specific bias).
6. The number of non-missing series per quarter (a data-coverage exhibit).
7. VAR bands integrating over FSV posterior uncertainty.
8. Comparison of the estimated credible intervals to filter uncertainty from a standard UC model, as an external benchmark.

On external validity: the exercise is US-specific and Tealbook-specific. Since the method requires a long archive of vintage judgmental gap *paths*, its portability is limited, though the ECB/BoE/IMF and CBO all publish vintage gap paths. A sentence on portability would be useful.

---

## 10. Clarity, Organization, Presentation

The writing is generally clear and the structure logical. Specific issues:

- **Figures are hard to read.** Axis labels appear reversed/garbled in the extracted text (e.g., Figure 3 middle panel "001 57 05 52 0"); the y-axes of many panels use "4.0 / 2.0 / 0.0 / 2.0− / 4.0−" formatting that renders as mirror-image. Figures 7, 8, 9, 11 and A1–A6 have small panels with very different vertical scales, making cross-panel comparison difficult. Consider harmonizing scales within a figure and moving some robustness figures online.
- **Figure 2 has no units problem but does have a labeling problem:** the title says "1984Q1–2015Q3" while the text and the vertical dashed line indicate the last Tealbook is 2013Q4. Similarly the top panel of Figure 3 is labeled "1984Q1–2013Q3" but Figure 2 "2015Q3." Please reconcile.
- **Typos/errors:** p. 11, "although because the decline is modest" (incomplete sentence). p. 14, "the variance of the forecast itself.The panel" (missing space). p. 14, first mention of the decomposition says "two parts" but then lists the common-factor variance and "the variance of the forecast itself," which is confusing — presumably the second part is the *idiosyncratic* variance. Appendix A2 final line says "using a thinning factor of 1" whereas p. 11 says 10; please reconcile. p. 6 footnote 7 reports the largest positive revision as 3.6 percent while Table 1 reports a max of 3.00 at h = 0 and 3.13 at h = 4 — clarify. Appendix A1.1 URL has "1.1162" where it should presumably read "10.1162."
- **Section 6 is titled "Discussion" but functions as a conclusion**; consider retitling and adding a short paragraph on policy implications (see §4 above on attenuation).
- The abstract's opening question "What is the output gap and when do we know it?" is catchy but the paper does not really answer "what is the output gap"; Section 5's title makes the same promise. Consider reframing as "what does the Federal Reserve's output gap measure?"

---

## 11. Summary of Principal Recommendations

**Essential:**
1. Reframe the interpretation of the latent factor and its volatility throughout: these are measures of the common component of, and disagreement among, staff vintage estimates — not of the true gap. Delete or heavily qualify "true latent output gap" and "irreducible."
2. Document data coverage by quarter and re-assess which time-series features (notably the 1984–1992 volatility decline and the wide pre-1990 intervals in Figure 10) are artifacts.
3. Substantially weaken or rebuild Section 5.4. The Tealbook-vs-HP/Hamilton comparison is confounded by sample, data coverage, and information set, and the evaluation criterion is informal. Either construct a formal predictive/loss-based comparison or present the section as suggestive.
4. Address generated-regressor uncertainty in the VARs by integrating over FSV posterior draws.
5. Clarify the apparent inconsistency in Figure 9 between the stated recursive ordering and the impact response of the gap.
6. Report sensitivity to the revision window $i$, the loading normalization, $H$, and the volatility priors.

**Desirable:**
7. Engage with the news-vs-noise distinction (Jacobs–van Norden) and, if possible, test it.
8. Provide an external benchmark for the magnitude of the estimated uncertainty (e.g., a standard UC model).
9. Deliver the policy payoff: implied attenuation of the gap coefficient in a Taylor-type rule as a function of horizon and time.
10. Fix figure rendering, reconcile sample labels and thinning factor, and align Appendix A3/A4 with the specifications actually estimated.

The core contribution — horizon-specific, time-varying uncertainty around the full path of the Fed staff's gap forecast — is worth publishing and will be cited. The paper would be considerably stronger if its claims were scaled back to what the model can actually identify.