# Referee Report on "Bias in Local Projections" (Herbst and Johannsen, FEDS 2020-010)

## Summary

The paper argues that local projection (LP) estimators of impulse responses can be badly biased in the short, persistent samples typical of applied macroeconomics.

**Survey.** The authors review 71 empirical applications among the 100 "most relevant" Google Scholar citations of Jordà (2005).
- The median time dimension is about T ≈ 95.
- About two-thirds of these applications use panels.

**Monte Carlo evidence.** The simulations use AR(1) and AR(2) data-generating processes with ρ = 0.99 and an observed iid shock.
- LP estimates are biased toward zero, with or without lagged-dependent-variable controls.
- The bias grows with the horizon.

**Analytic approximation.** Equation (6) is a ratio-of-expectations approximation. It shows that the small-sample bias at horizon h is a weighted sum of the true impulse response at *all* horizons. The authors infer that LPs are "not local" in finite samples.

**Proposed correction.** This approximation yields a linear bias correction, θ̂_BC = (I − M_{T,H})⁻¹ θ̂_LS (equations 7–9). In simulations it removes part, but not all, of the bias.

**Further claims.**
- A block bootstrap does little to correct the bias.
- The same formula applies to fixed-effects panel LPs, so the bias does not depend on the number of entities.
- The same formula applies to a stylized LP-IV setting.

**Application.** Using Romer–Romer shocks over 1969Q1–2008Q4, the correction makes the inflation response somewhat more negative and the cumulative output decline roughly 1 percentage point smaller. The authors conclude that VARs with established bias corrections may be preferable when T is small.

## Overall Assessment

The paper addresses a practically important question for a method that has become a default tool. Its central analytic insight is simple and useful:
- The finite-sample bias of horizon-h LP coefficients depends on the whole impulse response.
- This links LP bias to Kendall-type bias in autocorrelation estimators and to Nickell bias.

The survey evidence on sample sizes is a valuable and novel motivating fact. The writing is mostly clear, and the derivations in the main text are easy to follow.

In its current form, however, the paper falls short of supporting its broader conclusions, particularly the recommendation to prefer VARs. The main problems are:

1. The approximation is not a complete first-order bias expansion, and its accuracy is asserted rather than established.
2. The source of the bias (estimating the intercept, i.e., demeaning) is not made explicit. Doing so would sharpen both the intuition and the remedies.
3. The bias correction is assessed only on mean bias, with no evidence on variance, mean squared error (MSE), or coverage.
4. There is no head-to-head comparison with VARs or bias-corrected VARs, even though the conclusion recommends them.
5. The IV section is problematic, because just-identified IV estimators typically lack finite moments.
6. The empirical application applies a correction derived without controls to LPs that include controls, and reports no measure of uncertainty.
7. The appendix derivation for the controls case appears to contain sign and inversion errors.

I view the paper as a promising contribution that needs substantial revision.

---

## Major Comments

### 1. Make the source of the bias explicit: it is a demeaning (intercept) bias

The derivation in Section 3.2 and footnote 7 shows that the entire bias comes from the second term of the sample covariance: the product of sample means, ε̄ · ȳ. This term is nonzero in expectation because in-sample shocks move in-sample values of y.

A short calculation supports this reading. In the paper's design (iid, symmetrically distributed ε independent of ν), regressing y_{t+h} on ε_t *without* an intercept gives an unbiased estimator. This follows from a sign-flip symmetry argument applied to E[ε_t ε_s / Σε²] for t ≠ s. The phenomenon is therefore the time-series analogue of Nickell bias. Section 4 notes this connection for panels, but it should be central from the start.

Stating this explicitly would accomplish four things.
- **(a) Clearer intuition for "non-locality."** The sample mean of y_{t+h} contains the cumulative effect of every shock in the estimation window. Every horizon's impulse response therefore enters the bias.
- **(b) Clearer magnitudes.** Equation (6) implies that the bias is roughly −(1/T) times a triangularly weighted sum of the in-sample impulse response.
  - With ρ = 0.99 and T = 100, this sum is very large, and so is the bias.
  - With ρ = 0.90, the cumulative response is about 10. The bias is then on the order of a few hundredths, which is modest.
  - The paper's headline "severe bias" is thus largely a near-unit-root phenomenon. The authors should say so plainly and discuss the appendix results for ρ = 0.95 and 0.90 (Figures B.1–B.4). These are currently presented without any text.
- **(c) Independence from noise.** The bias in (6) does not depend on the variance of ν, whereas the sampling variance does. Whether the bias matters in practice therefore depends on the ratio of bias to standard deviation. The paper should report this ratio, since it is what governs coverage distortions, even though inference is formally out of scope.
- **(d) Alternative remedies.** If the shock has known mean zero, one could drop or restrict the intercept. This removes the bias at the cost of variance that may be large when μ_y is large. Such options deserve discussion alongside the proposed correction.

### 2. The approximation is incomplete at first order; its accuracy needs justification

The text states (p. 8–9) that "all other terms in the Taylor-series expansion are of order O(T⁻¹)." But the retained bias term in (6) is itself O(T⁻¹), for absolutely summable θ. Asymptotically, then, the approximation captures only part of the first-order bias. The authors acknowledge this (p. 9) but argue only that "in practice, equation (6) performs well."

The omitted terms are E[ĉov]·Var(v̂ar)/E[v̂ar]³ and Cov(ĉov, v̂ar)/E[v̂ar]². For the iid-shock case, a quick calculation suggests that their leading parts cancel: both are proportional to θ_h · Var(ε²)/T with opposite signs. This would explain why Figure 4a matches the simulations so closely. The authors should derive the omitted terms formally and show that they cancel (or are of higher order) in the iid case. This would turn a heuristic into a proposition.

They should also explain why the cancellation fails with persistent controls. Figure 4b shows a visibly worse fit in that case, which matters for the empirical application (comment 6). The fourth remark following (6), that bias contributions "decrease only at a linear rate," should be stated precisely in terms of the weights (1 − j/(T − h))/(T − h − 1).

### 3. The bias correction is incomplete, and its properties beyond mean bias are unknown

**(a) Truncation is a likely cause of under-correction, and it is not discussed.** Equation (6) involves θ_{h+j} up to horizon T − 1, but M_{T,H} truncates at H. With ρ = 0.99, θ_{H+1}, …, θ_{T−1} remain large, so truncation alone should produce substantial residual bias. This would explain the "not a panacea" result in Figures 5–6. The authors should decompose the residual bias into:
- truncation error;
- estimation error in θ̂ (the correction uses biased and noisy estimates); and
- approximation error.

**(b) No evidence on variance or MSE.** The correction inverts (I − M) and relies on estimates of θ_h up to H = 50 at T = 200, which are very noisy at long horizons. It may well reduce bias while increasing variance. Results on MSE (or RMSE) by horizon, interquartile ranges, and ideally coverage are essential before a practical recommendation can be made. The statement on p. 19–20 that "our Monte Carlo evidence suggests it is beneficial to use the estimates in bias correction" is not supported by evidence on mean bias alone.

**(c) Choice of H.** The settings H = 20, 25, and 50 for T = 50, 100, and 200 are ad hoc. Sensitivity of both bias and MSE to H should be reported. The discussion of growth rates on p. 11 ("any H could be consistent with any growth rate") is muddled and should be rewritten.

**(d) Unproven properties of M.** The claim that the maximum eigenvalue of M_{T,H} is below one in modulus for all H < T − 1 is stated without proof. Note also that the weights (1 − j/(T − h)) become non-positive once j ≥ T − h. Matrix (8) appears to apply the lower-triangular weights to all columns. This is inconsistent with the summation limit in (6) whenever h is large relative to T − H, so (8) should be written to respect that limit.

**(e) Missing cases.** Figures 5–6 show the correction only without controls. Results with controls are needed, using the appendix formula, since this is the empirically relevant case.

### 4. The recommendation to prefer VARs is not supported by evidence in the paper

The introduction and conclusion suggest that researchers "may prefer methods, such as VARs … [with] well-understood, effective methods for bias correction." However, no VAR estimates are computed in the Monte Carlo study. Plagborg-Møller and Wolf (2019) is a population equivalence result, so it cannot settle finite-sample comparisons.

VAR estimators also suffer from Kendall/Hurwicz-type bias when ρ = 0.99. Kilian-style corrections are known to be imperfect near the unit root and can push estimates into the nonstationary region.

To support the conclusion, the authors should compare, on the same data-generating processes and sample sizes:
- LP;
- LP with the proposed correction;
- a VAR including the observed shock (correctly specified and misspecified lag lengths); and
- a bias-corrected VAR.

The comparison should report bias, variance, and MSE. The final sentence about "likelihood methods" should either be developed or removed.

### 5. The bootstrap comparison is not a fair benchmark, and the explanation is not demonstrated

Section 3.4 omits basic implementation details:
- the bootstrap scheme (moving block, stationary, circular);
- the number of replications; and
- the block length. "The same block length as Kilian and Kim (2011)" is not reported, and a fixed block length is unlikely to be appropriate across T = 50, 100, and 200.

The explanation offered, that blocks destroy the cross-block autocorrelation needed to capture the bias, is plausible given (6). However, it is asserted rather than shown. A useful exercise would compute the bootstrap-world analogue of (6), showing that the bias implied in the bootstrap world understates the true bias.

The natural comparator for "well-understood bias correction" is a parametric (residual or wild) bootstrap of a fitted model, as in Kilian (1998), applied to LPs. Comparing the proposed correction only with a block bootstrap understates the available alternatives.

### 6. The empirical application needs substantial strengthening

**(a) Mismatch between correction and specification.** The LPs include four lags of output growth, inflation, the funds rate, and the shock. Yet the text implies that the correction in (9) was applied, and (9) is derived for the no-controls, iid-regressor case. If the controls-case formula (26) was used, this should be stated, and that formula must first be corrected (comment 7).

**(b) Properties of the shock series.** The Romer–Romer series is not exactly iid, and the paper includes lags of it as controls. The authors should discuss whether the iid premise is approximately satisfied.

**(c) Treatment of the output response.** Output enters as a growth rate, and the response is then cumulated. Was the correction applied to growth-rate coefficients before cumulation? Output growth is not highly persistent, so the magnitude of the correction is driven by the sum of growth responses at horizons 16–50. These are exactly the horizons the text describes as positive but imprecise.

**(d) No uncertainty is reported.** Without confidence bands, or at least the sampling variability of the correction, the reader cannot tell whether the "nearly 1 percentage point" output difference or the "about 15 basis points" inflation difference is meaningful or merely reflects noise in long-horizon estimates.

**(e) Sensitivity to H and to a long-horizon window.** H = 50 with T = 160 means the longest-horizon regression uses about 110 observations. Results should be reported for alternative values of H. A simulation calibrated to this application, for example from a VAR fitted to the data, would show whether the correction is likely to improve MSE in this setting.

**(f) Unverified claim about the LHS variable.** Footnote 11 asserts that the bias "is still present" under y_{t+h} − y_{t−1}. This should be shown, since this left-hand-side specification is common in the surveyed literature.

### 7. Errors in Appendix A (controls case)

The derivation appears to contain several errors, which matter because this is the case relevant for practice and for Section 6.

- **Equation (17).** It should read ĉov[x_t, y_{t+h}], not ĉov[x_t, y_t]. The same applies to (18), (21), and (22), and the mean term should be ȳ_{t+h}.
- **Sign in (19).** E[v̂ar] equals the first term *minus* the second term; the text has "+". Equation (20) then correctly has a minus.
- **Signs in (24) and (25).** Given (20) and (22), the correction terms in Ψ_h and in (25) should carry negative signs. As written, (26) with Ψ_h = 1 does not reproduce (6), contrary to the claim that it "nests" (6).
- **Inversion in (26).** From (23), the leading factor should be Ψ_h⁻¹, not Ψ_h.
- **Description of Ψ.** Calling Ψ a "weighted average of the population regression coefficients" is imprecise.
- **Validity of the approximation.** With persistent controls, the omitted covariance terms (comment 2) are unlikely to cancel. The authors should discuss how good the approximation is in this case.

### 8. The IV section requires rethinking

**(a) Existence of moments.** Just-identified IV estimators generally do not have finite first moments under standard (e.g., Gaussian) assumptions. E[θ̂_IV] in (14)–(15) may therefore not exist, and a Taylor expansion of a ratio of expectations does not establish anything about bias. The authors should frame the analysis in terms of median bias or a higher-order approximation to the distribution. They should also acknowledge the interaction with weak-instrument bias.

**(b) Unrepresentative setup.** The setup has x_t = ε_t iid and z_t an iid instrument, implicitly treating ε_t as measured with error. This does not resemble the LP-IV applications cited, such as Stock and Watson (2018) and Ramey and Zubairy (2018). In those applications the endogenous regressor is typically a persistent variable (a policy rate, government spending), and that persistence changes the bias formula. The conclusion that the bias is "identical to equation (6)" is an artifact of the stylized setup. At a minimum, the section should be scoped accordingly, and preferably extended to a persistent endogenous regressor with supporting simulations.

### 9. The panel analysis is narrower than the claims

The derivation in (12) is straightforward: averaging identical expected moments across entities. It confirms the familiar result that Nickell-type bias does not vanish as I grows with T fixed. The broader claims, however, need support.

- **Cross-sectional dependence.** The statement that "the results generalize to a setting where the data are correlated across entities" (p. 14) is asserted without support.
- **Common shocks and time effects.** Many panel LPs use common aggregate shocks with time fixed effects, or entity-specific shocks with heterogeneous dynamics. Neither is analyzed.
- **Heterogeneous fixed effects.** The DGP contains no entity fixed effects, although the estimator includes them. A design with heterogeneous intercepts, and ideally heterogeneous persistence, would be more convincing.
- **Acemoglu et al. (2019).** The disagreement on p. 15 would be more persuasive if the authors simulated a design calibrated to that application, for example T ≈ 40 annual observations with realistic persistence.

### 10. The survey could be made far more informative

The survey is a distinctive contribution, but it records only T. Several points need attention.

**(a) Measurement.** The rule for unbalanced panels (mean T if available, otherwise the maximum) is reasonable, but the "conservative" claim would benefit from a sensitivity check.

**(b) Unsupported characterization.** The claim that "most of the papers surveyed here use … observed shocks" (p. 4) is not documented by the survey itself.

**(c) Additional fields to record.** Given (6), the relevant quantity is T relative to the persistence and cumulative impulse response of the dependent variable. Recording the following would let the authors map the literature onto the bias formula and provide a far stronger motivation than T alone:
- data frequency;
- whether the shock is observed, constructed, or identified within the LP;
- whether the left-hand-side variable is in levels, differences, or long differences;
- inclusion of lags and controls;
- maximum horizon reported; and
- panel versus time series.

**(d) Sample composition.** The "most relevant" ranking is opaque. The sample includes some non-macro applications (e.g., finance and demography) and methodological papers such as Kilian and Kim (2011) and Barnichon and Brownlees (2019). The authors should clarify inclusion criteria and whether results change when restricting to macroeconomic applications.

**(e) Frequency argument.** The argument on p. 5 that monthly data do not help because they are more persistent is plausible. It should nonetheless be made precise in calendar-time terms using (6).

---

## Minor Comments

1. **Sign condition (p. 2).** "If LP estimators across horizons have the same sign" should read "if the *true* impulse responses have the same sign," which is what (6) implies.
2. **Simulation details (p. 6).** Please state how the intercept is handled, whether pre-sample lags are used for controls, and whether the effective sample differs across h. This affects comparability across horizons.
3. **Figure 4 (p. 10).** The caption refers to "the first-order approximation in equation (5)." Please state which formula, (6) or (26), is plotted in panel (b). "Works quite well in population" is unclear phrasing.
4. **Notation for the correction.** Figures 5–6 use β̂_BC and β, whereas the text uses θ̂_BC and θ. Please harmonize.
5. **Panel notation and figures.**
   - p. 15: {θ_h}_{h=1}^H should be indexed from h = 0.
   - The legends use "i = 10" where I is meant.
   - Footnote 4 is repeated on p. 14.
6. **Figure captions.** Several state "LP estimators without controls are biased" but display both panels. The block-bootstrap captions are missing the word "when."
7. **Distribution of estimates.** Beyond means, showing the median and interquartile range of θ̂ across Monte Carlo draws would help readers gauge how bias compares with dispersion.
8. **Inference remark.** The statement in the introduction that biased point estimates "will typically be associated with biased estimates of standard errors" should either be substantiated or softened.
9. **Introduction.** A brief discussion of how the bias depends on h relative to T would help, because the effective sample shrinks with h and the expansion becomes less accurate at long horizons.
10. **Typos.**
    - p. 5: "subsequentyly", "meathods"
    - p. 7: "diminishes are short horizons"
    - p. 11: "asympotitcally"
    - p. 12: "appoximation", "within a give block"
    - p. 13: "ordinarly"
    - p. 14: "eachentity"
    - p. 15: "entitites", "Figures 10 displays"
    - p. 9: "of of"
    - p. 19: "beyond the horizons show"
    - References: the page range for Jorda (2005) contains "?"
    - Several figure axis labels appear to have lost their symbols in rendering.

---

## Recommendation

**Major revision.** The core observation is useful and likely to influence practice:
- LP bias in short, persistent samples is driven by intercept estimation;
- it depends on the entire impulse response; and
- it does not vanish with larger cross-sections.

To meet the standard of a strong journal publication, the paper should:
1. formalize the approximation and its order, and make the demeaning mechanism explicit;
2. correct the appendix derivation;
3. evaluate the proposed correction on variance and MSE, not only mean bias, and address truncation at H;
4. compare directly with VARs and bias-corrected VARs before recommending them;
5. rework or rescope the IV section;
6. align the empirical correction with the specification actually estimated, and report uncertainty; and
7. enrich the survey so that it connects to the bias formula.