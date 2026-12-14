# Referee Report

**Manuscript:** "Variance Risk Premium Components and International Stock Return Predictability"
**Authors:** Juan M. Londono and Nancy R. Xu
**IFDP No. 1247, April 2019**

---

## 1. Summary of the Paper

The paper has two parts.

**Empirical part (Sections 3–4).** The authors decompose the U.S. one-month variance risk premium (VP) into a downside component (DVP) and an upside component (UVP), where "downside/upside" refers to whether the terminal index price falls below or above the current price. The risk-neutral legs are computed from S&P 500 option prices using the Andersen–Bondarenko (2009) corridor-type formulas (eq. 3); the physical legs are fitted forecasts of downside/upside realized semivariances (Barndorff-Nielsen, Kinnebrock and Shephard, 2010), with seven alternative forecasting specifications explored (Table 1). The authors document four "stylized facts": DVP is large, positive, persistent (AR(1) = 0.78) and countercyclical; UVP is small, borderline positive on average, transitory (AR(1) = 0.22), procyclical, and prone to large negative spikes. They then run predictive regressions for excess USD returns on 22 country indices at horizons 1–12 months, and find (i) the two-component model always beats the total-VP model on AIC, BIC and adjusted R², for all 22 countries and all horizons (Table 5); (ii) DVP predicts with a hump peaking at 4–6 months; (iii) UVP predicts best at 1–3 months; (iv) both survive controls for the U.S. term spread and dividend yield.

**Theoretical part (Section 5).** A reduced-form, no-arbitrage, affine international asset-pricing model with external habit (Campbell–Cochrane) preferences and Bekaert–Engstrom–Xu (2017) "bad environment–good environment" gamma shocks. The U.S. pricing kernel is driven by four orthogonal shocks (upside/downside macro, upside/downside pure risk aversion), delivering closed-form expressions for VP (eq. 33) and for country-*i* equity risk premia (eq. 34), the latter with country-specific integration coefficients. State variables (θp, θn from industrial production; qp, qn from the BEX risk-aversion index) are filtered by Bates (2006) AML. A 90-moment GMM system estimates time-varying loadings of DVP and UVP on the four state variables; a second-stage minimum-distance step matches the 22 × 2 × 12 empirical predictive coefficients. Headline findings: qp (upside risk aversion) explains ~41% of DVP variation; θn (downside macro uncertainty) dominates UVP (VARC = 106%); financial integration (credit/GDP) is the more important transmission channel for DVP, real integration (trade/GDP) for UVP.

---

## 2. Overall Assessment

This is an ambitious paper that combines a careful measurement exercise, a broad international predictability study, and a structural interpretation. The measurement work in Section 3.2 is genuinely useful, and the observation that UVP is a *short-horizon* predictor while DVP is a *medium-horizon* predictor is, as far as I can judge, new and interesting. The model in Section 5.1–5.2 is elegantly parsimonious and the closed-form sign analysis following eq. (33) is instructive.

However, I have serious reservations about (a) the statistical inference in Section 4, (b) the internal consistency of the "stylized facts" with the estimated measures, (c) the identification and credibility of the two-stage GMM/minimum-distance exercise in Section 5.3, and (d) the overall length, organization, and self-containedness of the manuscript. In its present form I would judge the paper below the bar for a top general-interest or top finance journal; with a substantial revision, particularly a much more disciplined empirical section and a far more honest treatment of the model estimation's limits, it could be a solid contribution to a good field journal (*Journal of Financial Econometrics*, *Journal of Banking and Finance*, *Journal of International Money and Finance*), or, if the authors were willing to split the paper, the empirical half could target *JFQA* or *Management Science*.

I organize my comments as major and minor.

---

## 3. Importance and Originality

The research question — whether the asymmetry of the variance premium carries distinct information for global equity risk premia, and what economic forces drive each side — is worth asking. The variance premium literature is mature enough that "VP predicts returns" is no longer news; refining the object and asking *which part* predicts *at which horizon* is a natural and potentially informative next step.

The originality claims are, however, overstated in places:

- Abstract and p. 5: "The international predictability of the VP components is, to the best of our knowledge, new to the literature." The authors themselves cite Held, Kapraun, Omachel and Thimme (2018), "Up- and downside variance risk premia in **global equity markets**." The paper needs to explain precisely what Held et al. do and do not do, and where the incremental contribution lies. As written, the reader cannot tell.
- p. 9: "Our paper is, to the best of our knowledge, the first one to document that the set of predictors of the total realized variance and its upside and downside semivariances can be different from each other." This is a modest claim about a forecasting regression; I would soften it. Patton–Sheppard-type work on semivariance forecasting is not cited at all.

I would also note that the *economic interpretation* claim ("DVP is driven by risk aversion, UVP by downside uncertainty") is essentially a decomposition of an already-existing BEX risk-aversion series into its tail components. Since BEX (2017) already conclude that "risk aversion explains almost 90% of U.S. VP" (quoted on p. 5), the marginal news here is that it is *upside* risk aversion and that it loads mostly on *DVP*. That is a refinement, not a new insight, and the framing should acknowledge this.

---

## 4. Major Comments

### 4.1 Inference in the predictive regressions is not credible as presented

This is my most serious concern about the empirical section.

**(a) Overlapping returns, a persistent regressor, and no small-sample correction.** The left-hand side is *h*-month overlapping log excess returns; the right-hand side includes DVP with monthly AR(1) = 0.78. Newey–West standard errors in this setting are well known to be severely undersized (Ang–Bekaert 2007; Hodrick 1992). At *h* = 6 and *h* = 12, with T = 324, the effective number of non-overlapping observations is 54 and 27 respectively. The paper reports three-star significance for DVP at *h* = 6 in the pooled regression (0.2676***, Table 6) with an R² of 1.61%. I would want to see, at minimum: (i) Hodrick (1992) 1B standard errors, (ii) a bootstrap that preserves the persistence of the predictor and the overlapping structure under the null of no predictability, and (iii) the reverse-regression delta method or the Campbell–Yogo/Amihud–Hurvich bias correction. Absent these, I cannot assess whether *any* of the results in Tables 4–8 are statistically meaningful.

**(b) The panel standard errors in Table 8 are implausibly small.** Compare Table 6 (model 2) and Table 8 (model 4). In Table 6, the *h* = 6 DVP coefficient is 0.2676 with NW SE 0.0524. In Table 8, adding two controls, the *h* = 6 DVP coefficient is 0.3138 with NW SE **0.0043** — a twelvefold reduction in the standard error from adding two regressors. Similarly the term-spread SE is reported as 0.0032 with a coefficient of −4.18, i.e., a *t*-statistic above 1,300. These cannot be right. Either the standard errors in Table 8 are mislabeled/misscaled, or the panel covariance estimator is not accounting for the enormous cross-sectional correlation of country returns (22 countries, all loading on essentially the same global factor). Given that all right-hand-side variables are *identical across countries* (they are all U.S. variables), the panel adds essentially **no** independent information beyond one time series, and the effective sample size for inference is T, not N×T. This point is decisive: the pooled results in Tables 6 and 8 should be re-estimated with Driscoll–Kraay or two-way clustered errors, or better, presented as a cross-sectionally averaged time-series regression with time-series-appropriate inference. The reported *p*-values of "0%" in the last column of Table 8 for the F-test of model (4) against model (2) are similarly not interpretable.

**(c) The model-comparison exercise in Table 5 is mechanically favorable to model (1) and is not a test.** Table 5 reports that model (1) beats the null on AIC, BIC *and* adjusted R² for 22/22 countries at every horizon. But look at the magnitudes: e.g., Hong Kong at *h* = 6, AIC 3177.94 vs. 3177.84, adj. R² 1.09% vs. 1.12%. Differences of 0.10 in AIC and 0.03pp in R² are noise. Reporting "100% of M(1) Outperforms" in the last row of each panel gives a misleading impression of a decisive result, when in fact for many countries and horizons the improvement is third-decimal. Moreover, the "null" (equal coefficients on DVP and UVP) is nested in model (1), so what is wanted is a *Wald test* of H₀: b_D = b_U, country by country and horizon by horizon, with valid (bootstrapped) *p*-values — not an informal AIC/BIC tally. Please replace Table 5 with such tests and report the *p*-values.

**(d) Multiple testing.** 22 countries × 12 horizons × 4 models generates a very large number of coefficient estimates. Some formal accounting (e.g., Bonferroni or the bootstrap reality-check of White (2000)) is needed before claiming "robust" predictability. The R²s are small (1–6% at *h* = 6 in Table 4) and the DVP coefficients are insignificant for many countries at *h* = 1 and *h* = 12 (see the confidence bands in Figure 4).

**(e) No out-of-sample evidence.** Given Welch–Goyal, a paper claiming "robust evidence that decomposing VP … significantly improves domestic and international stock return predictability" (Abstract) should report out-of-sample R²(OS) and the Clark–West test. In-sample improvements from adding a second regressor are the weakest possible form of evidence for "improvement." This is essential, not optional.

### 4.2 Internal inconsistency between the reported stylized facts and the numbers in the tables

Several claims in Section 3.2.3 do not match the tables.

- **p. 10 and elsewhere: UVP is "on average positive," "significantly positive at the 5% level."** But Table 3 Panel A reports Correl(VP, UVP) = 0.35* and Correl(UVP, DVP) = 0.11 for the chosen model, and Table 2 shows UVP has mean 0.64 with SD 3.78 and a minimum of −40.84. A mean of 0.64 with a left tail of −40.84 and T ≈ 339 implies a *t*-statistic around 3, but this is entirely driven by a highly skewed distribution; classical standard errors are inappropriate. Please report a bootstrapped test and, more importantly, the *median* and the fraction of months in which UVP < 0. The claim "on average positive, borderline significant and often negative" (Abstract) needs a quantification of "often."

- **The sign/robustness of the UVP mean is fragile across specifications and this is the crux of the disagreement with Kilic–Shaliastovich (2018) and Feunou et al. (2017).** Table 2 shows that whether average UVP is 0.51, 0.60, 0.63, 0.64 or 0.65 is essentially invariant across the seven models, yet the SD ranges from 2.48 to 9.86 and the minimum from −28.53 to −138.25. The authors attribute their disagreement with the prior literature to their choice of physical forecast (p. 10), but Table 2 shows the *mean* UVP is robust — so the disagreement must come from something else (definition of the reference return, corridor truncation, option data filters, sample period). Please diagnose this explicitly. Since a great deal in the paper rests on "UVP is positive on average whereas prior work says negative," the source of the discrepancy must be pinned down.

- **Table 2 rows are internally inconsistent with Table 1.** Table 1 selects model (7) for DVP and model (6) for UVP, and column headers in Table 2 mark the "chosen" columns. But in Table 2 Panel A the chosen column appears to be column (7) while the bolded header appears under column (7)? The formatting makes this ambiguous. More substantively: in Table 1, the adjusted R² for DVP is *highest* in specification (5) (0.45), yet specification (7) (0.38) is chosen on BIC grounds. The choice criterion should be stated once and applied consistently; and since VP measurement error propagates directly into the predictive regressions, the paper should report the main predictability results for *all seven* measures in a robustness table (not just the correlations in Table 3).

- **The VP decomposition does not add up to a standard total VP.** Table 3 Panel A reports Correl(VP, DVP) = 0.95 and Table 11 moment 10 reports E[vpD/(vpD + vpU)] = 1.019. The total VP here is *constructed* as DVP + UVP using different forecasting models on each side (model 7 for DVP, model 6 for UVP), so it is not the standard Bollerslev–Tauchen–Zhou measure. This should be acknowledged, and the "null model" in Table 4 should ideally also be run with the conventional BTZ VP so readers can benchmark against the existing literature.

### 4.3 Measurement issues in the risk-neutral and physical legs

- **Truncation/interpolation.** Equations (3) integrate from 0 to Sₜ and Sₜ to ∞. In practice the strike range is finite and the tails must be extrapolated. The paper says nothing about how the integrals are discretized, how implied-volatility surfaces are interpolated, how the 30-day maturity is constructed, or what option filters (bid-ask, volume, moneyness, zero-bid) are applied. Downside/upside variances are *far* more sensitive to tail truncation than the total, so this is first-order here, not a technicality. Please add a data appendix.

- **Jumps and the corridor definition.** The Andersen–Bondarenko approach and the semivariance measure of BNKS are not, strictly speaking, measuring the same object under P and Q: the option-based measure is a corridor variance based on *terminal* price relative to Sₜ, whereas rvᴰ/rvᵁ in eq. (4) sums squared *intraday* returns conditional on the sign of the *instantaneous* return. These are different conditioning events (terminal-price-based vs. path-based). Feunou et al. and Kilic–Shaliastovich are explicit about this; the present paper conflates them (compare eq. 2, where the indicator is on r_{t+1}, with eq. 4, where it is on r_τ). This is a genuine conceptual inconsistency that should be either corrected or defended with an explicit argument about why the two are approximately comparable.

- **Look-ahead bias in the physical forecasts.** The expected semivariances in eq. (5) are "the best *in-sample* forecast" (p. 1, Section 3). Full-sample estimated coefficients are then used to construct a predictor which is used to forecast returns over the same sample. This mechanically imports information from the future into the predictor. At minimum, provide the main results using rolling/recursive estimation of eq. (5), or the Martingale measure (column 1) which is free of this problem.

### 4.4 The structural estimation in Section 5.3 is not convincingly identified

I want to be clear that I find the *model* (Section 5.1–5.2) attractive. The problem is the empirical implementation.

**(a) Generated regressors.** θp, θn are filtered from industrial production (1947–2018) by Bates AML; qp, qn are filtered from the BEX (2017) risk-aversion series, itself the output of another structural estimation. These filtered series are then treated as *data* in the GMM system (eq. 39) and in the minimum-distance step (eq. 45), with no accounting for first-stage estimation uncertainty. The reported standard errors in Tables 12–16 are therefore understated by an unknown amount. Some sequential-estimation correction or a bootstrap over the full three-step chain is needed before any of these numbers can be taken at face value.

**(b) The GMM fit is weak precisely where it matters, and the paper glosses over this.** The authors state (p. 25) that model-implied DVP correlates 0.56 with empirical DVP and the total VP match is 0.47, and that "the matching of UVP is relatively weak." A correlation of 0.47 on the total VP is *worse* than the 0.90 that BEX (2017) report for risk aversion alone, and the model is meant to be an improvement. Please report the UVP correlation explicitly (it is conspicuously absent), and provide R² of the model-implied series on the empirical series for DVP, UVP, and VP. Failing to reject Hansen's J with *p* = 0.965 and 74 degrees of freedom (p. 25, Table 11 Panel B) is *not* evidence of a good model; with 16 parameters, 90 moments and a heavily weighted iterated GMM, J = 53.44 with such a high *p*-value more likely signals a poorly conditioned weighting matrix / near-singular moment covariance than a well-specified model. Please report the condition number of the weighting matrix and results under identity weighting.

**(c) Variance decompositions that exceed 100% and change sign.** Table 12 reports VARC figures of 106.16% (θn time-varying in UVP), −81.10% (θp time-varying in UVP), 73.98% (qn), 14.87%, −14.56%, etc. Because the eight components (four states × constant and time-varying) are strongly correlated with each other, these "shares" are not interpretable as shares. The headline "41% of the variation in DVP is driven by risk aversion" (Abstract, Conclusion) is derived from exactly this kind of decomposition and is, in my judgment, not defensible as stated. Either use an orthogonalized decomposition and state the ordering, or report incremental R² from adding each state variable, and drop the language of "explains X%."

**(d) The time-varying loadings are an ad hoc device with implausible magnitudes.** The loadings are made affine in z_t = u²_{θ,t}, the squared innovation to IP growth (eqs. 37–38). This is not derived from the model of Section 5.1 — in eq. (33) the loadings are *constants* and the time variation comes entirely from Y_t. Introducing z_t-dependent loadings is therefore a departure from the model, and it should be justified (or better, the model should be extended to generate it). The estimated coefficients are enormous — e.g., w^U_{θn,1} = −9009.524, w^D_{θn,1} = −8622.124 (Table 12 Panel A) — and the implied effects in Panel B are extreme: a one-SD rise in θn lowers UVP by 29, "almost 8 times the sample's standard deviation of UVP (3.77)" (p. 26). The authors present this as a finding; I read it as a red flag that the functional form is being used to fit a handful of crisis observations. Please report how much of the fit is driven by 2008–09 and 2011–12 (e.g., re-estimate excluding those windows) and how sensitive the conclusions are to the choice of z_t (e.g., using |u_θ|, a VIX-based proxy, or the NBER indicator).

**(e) The "qn" state variable appears to be essentially constant, which undermines the four-factor structure.** Table 10 reports qn ≈ 612.32 with ρ_qn = 0.9999, δ_qn = 0.0044 (insignificant), and Figure 12 (bottom) shows qn oscillating in a band of roughly 605–625. The authors correctly note that "the left-tail variation of the pure risk aversion shock has little time variation" (p. 23). But then qn is effectively a constant, and (i) its inclusion in eq. (40) and eq. (45) is near-redundant, (ii) the huge VARC of 73.98% assigned to the qn time-varying term in UVP (Table 12) is arithmetically driven by multiplying a near-constant by z_t — i.e., it is really loading on z_t, not on qn. This should be discussed. Similarly, θp is *fixed* at 500 in Table 9 ("500 (fix)") with ρ_θp = 0.9979, so "upside macro uncertainty" is also nearly a constant plus a very persistent component. With two of four state variables near-degenerate, the claim to have identified four distinct economic sources is weakened considerably.

**(f) The minimum-distance step is over-fit by construction.** Table 13 and Table 14 report that *every single* model-implied predictive coefficient (12 horizons × {DVP, UVP} × {U.S., panel mean}) is inside the 90% confidence interval of the empirical estimate, marked "***." Given that the empirical standard errors are large (e.g., 0.7119 for b_{US,1,U}, Table 13) and the estimation minimizes standardized squared residuals across 45 targets with 16 free parameters *per horizon* (i.e., 192 free parameters over 12 horizons), matching is nearly guaranteed. This is not a test of the model. What would be informative: (i) over-identification tests at each horizon with valid standard errors; (ii) out-of-sample or cross-validation (fit on horizons 1–6, predict 7–12); (iii) a comparison against a restricted version (e.g., constant loadings, or two state variables only) to show the four-factor structure is needed.

**(g) The transmission-channel result rests on two crude proxies and a very small cross-section.** Financial integration = credit/GDP, real integration = trade/GDP (p. 27). Credit/GDP is a measure of domestic financial *depth*, not of international financial *integration* — Lane–Milesi-Ferretti external assets+liabilities/GDP, or the Chinn–Ito / Quinn indices, would be far more appropriate. Also note the source is reported inconsistently: Table 13 says credit/GDP is from DataStream while p. 27 says World Bank. Are these time-varying or fixed at sample averages? With 22 (highly correlated, mostly advanced) countries and two collinear country characteristics, the headline result "9.66 > 1.94" and "1.29 > 0.71" (Table 16) is a comparison of two point estimates with no standard errors and no formal test. Please report standard errors on the differences and check robustness to alternative integration proxies. As it stands, I do not regard this result as established.

### 4.5 Alternative explanations and interpretation

- **Is DVP/UVP asymmetry just skewness/tail risk?** The natural competing interpretation is that DVP largely reflects the option-implied skew (put demand, crash-insurance premia) and that the "upside risk aversion" story is an artifact of the BEX risk-aversion index itself being estimated partly from option prices. If the BEX q_t series uses VIX or the variance premium as an input, then regressing DVP on functions of q_t is close to circular. The authors must state exactly which inputs enter the BEX risk-aversion estimate and address the circularity concern head-on. This is essential; the central "41% of DVP is risk aversion" claim hinges on it.

- **Currency returns.** All returns are in USD. The paper notes (p. 13) that U.S. VP predicts exchange rate changes (Londono–Zhou 2017) and that this explains a difference from Bollerslev et al. (2014) for Switzerland. But then a large part of the reported "international stock return predictability" may in fact be *currency* predictability. This is not a side issue — it goes to the interpretation of every number in Tables 4–8, and to the model, whose eq. (34) contains no exchange rate. Please report the local-currency results side by side and decompose the predictive coefficient into an equity component and a currency component.

- **Global vs. U.S.** The model assumes the U.S. kernel is the global kernel, integrated with country weights α^i (eqs. 25–27). This is a strong assumption. Some discussion of what breaks if, say, the global kernel has a non-U.S. component would be useful, particularly given the emphasis on "partial integration."

- **The claim about investor preferences.** Statements such as "during episodes of economic turmoil, investors … reveal preferences for being exposed to upside variance risk" (p. 2) and "investors … would like to be paid to hold a hedging position against variance risk emanating from the right tail" (p. 3) are strong behavioral interpretations of a sign on a measured wedge. A negative UVP is equally consistent with (i) upside realized semivariance forecasts being too high in crises because the forecasting model in eq. (5) is estimated on the full sample and mis-specified in the tails, (ii) call-option prices being contaminated by short-sale constraints/hedging flows, or (iii) simple measurement error in the corridor construction. The paper should entertain these mechanically boring alternatives before attributing preference reversals to investors.

### 4.6 Section 5.3.3's substantive claim about the sign of the risk–return relation

The finding that the ERP loads *negatively* on downside macro uncertainty at short horizons and positively beyond nine months (p. 29, Figure 16) is potentially the most interesting theoretical result in the paper, and the authors are appropriately careful in footnote 11. But the claim is derived from a minimum-distance exercise whose identification I have questioned above, and it is estimated with no standard errors reported in Figure 16 or 17. A negative short-horizon uncertainty–ERP relation contradicts a large class of models; it deserves either a much stronger empirical foundation (direct predictive regressions of returns on θn at each horizon, with valid inference) or much weaker language.

---

## 5. Clarity, Organization and Presentation

The paper is too long and insufficiently self-contained, and would benefit substantially from tightening.

1. **Structure.** The paper is really two papers. My recommendation is to shorten Section 5 drastically (keep the model and the sign analysis after eq. 33; move the three-step estimation to an appendix or a companion paper) *or* to shorten Section 4 (report only the pooled results and one or two representative countries, with all country-level detail in an appendix). At present, Figures 3–10 are eight pages of 22-panel plots that convey a single message each.

2. **Tables and figures.** Table 5 is three pages long and conveys essentially "100%" four times. Table 15 is a full page of jackknife numbers with no standard errors and no clear reading instruction; I could not reliably reproduce the authors' narrative from it (e.g., "Mean(4∼6)" for the qp column is −4.99, and the text says this is "the most negative among all other variables" — it is, but −4.23 and −5.52 appear in Panel B for different calibrations with the same qualitative reading, so what is being learned?). Table 16 similarly reports differences with no inference. Please prune aggressively, add standard errors, and add one-sentence reading guides.

3. **Missing details.** No data appendix; no description of option filters; no description of how daily VP series are aggregated to month-end; the "22 countries" list in Table 4 has 22 rows including the U.S., so is the panel 21 foreign + U.S. or 22 foreign? Section 4 says the sample is April 1991–March 2018 (T = 324) while Section 3 says January 1990–March 2018 — please reconcile and state why the return sample is shorter.

4. **Typos and editorial.** Numerous: "crisi" (p. 23); "realizationsgiven" (p. 26); "Merton et al. (1973)" (footnote 11 and references) should be "Merton (1973)"; "multicolinearity" (p. 8); "New Zeland" throughout Tables 4–5; "Section 5.3.3 ,we" (p. 22); Table 3 Panels B and C label rows "(1)…(7)" and "VP1…VP7" inconsistently; Table 2 panel labels do not make clear which column is "chosen"; Figure 16's caption says financial = trade/GDP and real = credit/GDP, which is the *reverse* of the text (p. 27) — please fix, as this is a substantive labeling error that reverses the paper's transmission-channel conclusion as stated in that figure.

5. **Notation.** The switch between {cn, cp, qn, qp} in Section 5.1–5.2 and {θn, θp, qn, qp} in Section 5.3 is confusing; unify. Equations (45) and (70) are duplicated verbatim across text and table note; keep one.

6. **Abstract.** "We show that DVP is mostly driven by the upside movements of risk aversion" — given §4.4(c) above, "mostly" is not supportable; consider "loads most strongly on."

---

## 6. Specific Requests (prioritized)

**Essential**
1. Redo all inference in Section 4: Hodrick 1B and/or bootstrap standard errors; correct panel standard errors (Driscoll–Kraay / two-way clustering); replace Table 5's AIC/BIC tally with Wald tests of b_D = b_U with bootstrap *p*-values; fix or explain the standard errors in Table 8.
2. Add out-of-sample R²(OS) and Clark–West tests for the DVP+UVP vs. total-VP comparison.
3. Address the look-ahead bias in the physical semivariance forecasts (recursive estimation).
4. Report local-currency results alongside USD results.
5. Resolve the circularity concern regarding the BEX risk-aversion index and option-implied inputs.
6. Provide a data appendix for the option-based measures (filters, interpolation, tail extrapolation, sensitivity of DVP/UVP to truncation).
7. Reconcile the conditioning-event mismatch between eq. (2)/(3) (terminal-price-based) and eq. (4) (intraday-return-based).
8. Fix the figure-16 caption/text contradiction about which ratio proxies which channel.

**Important**
9. Replace or reinterpret the VARC decompositions in Table 12 (shares > 100% and negative).
10. Account for generated-regressor uncertainty in Tables 12–16 (bootstrap the full three-step procedure).
11. Report the UVP model–data correlation; report GMM results under identity weighting and the weighting-matrix condition number.
12. Report how much of the GMM/minimum-distance fit is driven by 2008–09 and 2011–12.
13. Discuss the near-degeneracy of θp (fixed at 500) and qn (ρ = 0.9999, δ insignificant) and what it implies for the four-factor claim.
14. Use a genuine international-financial-integration proxy (Lane–Milesi-Ferretti, Chinn–Ito) and report inference on the Table 16 differences.
15. Explain precisely the incremental contribution relative to Held, Kapraun, Omachel and Thimme (2018).
16. Pin down the source of the disagreement with Kilic–Shaliastovich and Feunou et al. on the sign of average UVP.

**Minor**
17. Robustness of the main predictive results to all seven VP measures.
18. Run the null model with the conventional BTZ total VP.
19. Report medians and the fraction of negative months for UVP.
20. Prune Tables 5, 15, 16 and Figures 3–10; add reading guides.
21. Fix typos and notation inconsistencies listed in §5.

---

## 7. Genuine Strengths (for the record)

- Section 3.2 is a careful and useful contribution: the systematic comparison of seven forecasting models for downside/upside semivariances (Table 1), and the finding that the relevant predictor sets differ across tails (option-implied *total* variance helps the downside but not the upside; the last-day semivariance matters for both), is a real and citable measurement result.
- The horizon asymmetry — UVP short, DVP medium — is a clean, memorable, and (to my knowledge) new empirical pattern, and it is visible in the raw estimates (Figures 4 and 5; Table 6), not just in the structural model.
- The model in Section 5.1–5.2 is well constructed. The sign analysis of eq. (33) via the sandwich form (1 − m₂Σ)^{∘−2} − 1, and the mapping from kernel loadings on the four orthogonal gamma shocks to the signs of the two VP components, is a genuinely useful piece of economics and is the most persuasive part of Section 5.
- The paper is unusually explicit about its reduced-form nature and about where it departs from BEX (2017).

---

## 8. Recommendation

**Major revision** (for a good field journal). I do not believe the paper is publishable in its current form, primarily because the statistical inference underpinning the headline predictability claims is not valid as reported (§4.1), and because the structural estimation's identification and decomposition claims (§4.4) are not defensible at the level of precision the abstract and conclusion assert. Both are fixable. The measurement work and the horizon-asymmetry fact are worth publishing; the authors should decide whether the structural half is strong enough to carry equal billing or is better developed separately.

I would be happy to look at a revised version.