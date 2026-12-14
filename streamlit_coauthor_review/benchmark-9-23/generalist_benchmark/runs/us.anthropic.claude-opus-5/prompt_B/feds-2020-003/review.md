# Referee Report

**Manuscript:** "Short-term Planning, Monetary Policy, and Macroeconomic Persistence" (FEDS 2020-003), C. Gust, E. Herbst, D. López-Salido

---

## 1. Summary

The paper takes Woodford's (2018) finite-horizon (FH) planning model — in which infinitely lived households and firms formulate fully state-contingent plans only over a finite horizon and evaluate continuation values using coarse, constant-gain-updated value functions — and estimates it on U.S. data (1966:Q1–2007:Q4) using three observables (per capita output growth, GDP-deflator inflation, the federal funds rate). Estimation is Bayesian, via sequential Monte Carlo (Herbst–Schorfheide 2014).

The key substantive claim is that the FH model generates *endogenous* trend-cycle dynamics: because agents update the intercepts of their value functions in a backward-looking fashion (equations (8)–(11)), the aggregate variables can be decomposed into a purely forward-looking cyclical block (eq. 15) and a backward-looking "trend" block (eq. 19) that is driven by past cyclical outcomes. This delivers inflation persistence and hump-shaped output responses to monetary shocks without habits, indexation, or investment adjustment costs.

Main findings: (i) the posterior for ρ (the geometric parameter governing the distribution of planning horizons) is centered near 0.46–0.50, with essentially no mass above 0.75, implying most agents plan one or two quarters ahead; (ii) constant-gain parameters are small (γ ≈ 0.11–0.14), so trends move slowly; (iii) log marginal data densities favor the FH models over the canonical NK model (by ~40 log points), over Angeletos–Lian (2018) (~15 points), and over a hybrid habit/indexation NK model (~20 points); (iv) the FH model with distinct long-run policy coefficients (FH-φ̄, with φ̄_π ≈ 2.09, φ̄_y ≈ 0.05) is nearly as good as a NK model with three exogenous stochastic trends (−714.6 vs. −712.5); (v) model-implied trend inflation tracks survey long-run inflation expectations reasonably well.

---

## 2. Assessment

The paper addresses a genuinely important question and does so with a serious, competent empirical implementation. My overall view is that this is a valuable contribution that is, however, some distance from delivering on the strength of its headline claims. The central weakness is that the model-comparison exercise — on which essentially all of the paper's conclusions rest — is conducted in a setting (three observables, three shocks, small and non-nested model set) where log-MDD differences are extremely difficult to attribute to the mechanism the authors want to highlight. I elaborate below.

---

## 3. Importance and originality

**Strengths.** The question — can behavioral NK models be made empirically serious, and in particular can bounded rationality endogenize the low-frequency variation that DSGE models usually outsource to exogenous trends — is important and timely. Linking the FH mechanism to the trend-cycle decomposition literature (Nelson–Plosser, Canova 2014) is a genuinely novel and attractive angle, and to my knowledge this is the first estimation of Woodford's FH model on aggregate data. The extensions beyond Woodford (2018) — the modified Taylor principle (eq. 20), the closed-form expressions for Λ and Q (Appendix A.2), and the policy rule with a trend-dependent intercept (eq. 14) — are useful and appropriately flagged as the authors' own.

**Limitations.** The originality of the *model* is limited: this is Woodford (2018) plus a time-varying policy intercept. The contribution is therefore almost entirely empirical, which raises the bar on the empirical work. Relatedly, the paper motivates itself partly through the forward guidance puzzle (Introduction, p. 1) but never actually evaluates forward guidance in the estimated model. Given that the 1966–2007 sample deliberately excludes the ZLB/forward-guidance era, the motivation and the exercise are somewhat disconnected. The abstract's claim that short horizons "considerably dampen the effects of expected future changes of monetary policy" is an implication of the estimated ρ, not something the paper demonstrates quantitatively against evidence.

---

## 4. Relation to the literature

The positioning relative to Gabaix (2018) and Angeletos–Lian (2018) is clear and the observation in Section 6 that these models deliver an aggregate system nested in (32)–(33), while the FH model additionally endogenizes the trends, is a nice framing.

Several gaps:

- **Learning literature.** The FH model's trend block (eq. 19) is, in reduced form, very close to adaptive/constant-gain learning models of trend inflation: Orphanides–Williams, Milani, Slobodyan–Wouters, Eusepi–Preston. These are not cited beyond a generic reference to Evans–Honkapohja (2001) in footnote 1. A reader will immediately ask whether the FH structure buys anything over a conventional constant-gain learning NK model. This is the most important missing comparison in the paper.
- **Trend inflation / time-varying parameters.** Cogley–Sbordone, Ireland, Stock–Watson-style UC models, and Del Negro–Giannoni–Schorfheide-type treatments of trend inflation are all directly relevant to the claim of Section 5.4 and are absent.
- **Sims (1998) and "intrinsic persistence"** are cited in footnote 5 but the substantive point — that reduced-form persistence is weakly identified from aggregate data — is never confronted.

---

## 5. The conceptual/theoretical argument

The structural exposition (Sections 2.1–2.3) is clear and I have no complaints about the derivations as reported. Three conceptual concerns:

**(a) The "trend" is not a trend.** The objects ȳ_t, π̄_t, ī_t are stationary (indeed, when γ = γ̃ the feedback matrix is the scalar (1−γ), so ȳ and π̄ are essentially AR(1)s with root 1 − γ ≈ 0.89, plus the cycle pass-through). These are slow-moving *cyclical* components, not stochastic trends. This matters for the comparison in Table 3 and Table 5: the "Exog. Trends" model uses AR(1) trends with prior mean 0.95 (footnote 18), which are also stationary, so the comparison is internally consistent — but the paper's framing ("low frequency variation," "slow-moving trends," comparison to Nelson–Plosser) invites a reading the model does not support. I would ask the authors to be explicit about the spectral properties of the implied trends and to report the implied half-lives.

**(b) Internal consistency of the learning scheme.** Agents' value-function intercepts are updated with a fixed gain γ, and (per eq. 9 and eq. 11) the update targets are y_t − ξ_t + σπ_t and (1−α)^{-1}π_t. Because the trend block feeds back into the aggregate variables, the fixed-point/consistency properties of this scheme are not obvious. Woodford (2018) presumably addresses convergence of the slope coefficient; but the paper should state what is assumed about agents' knowledge of ξ_t (households apparently observe their own preference shock — is this innocuous?), and whether the estimated (ρ, γ) pair lies in a region where beliefs are asymptotically consistent in any sense. If beliefs are permanently and systematically wrong in a way agents could detect from the data they observe, that is a substantive concern for a model whose whole point is behavioral discipline.

**(c) Two behavioral parameters, one job.** The paper attributes model fit jointly to (i) short horizons (ρ < 1, discounting of the future) and (ii) slow value-function updating (γ small, backward-lookingness). These are conceptually distinct and, in Woodford's framework, tied together only by the assumption that both arise from the same cognitive limitation. The empirical results suggest the persistence gains come from γ, and the reduced forward-lookingness from ρ. The paper does not decompose the fit gain into these two channels. A simple and highly informative exercise would be: estimate the FH model with ρ = 1 but γ < 1 (trends but full forward-looking cycle), and with ρ < 1 but the trends fixed at steady state. Without this, the reader cannot tell whether the paper's conclusion is "short planning horizons matter" or "any backward-looking trend mechanism helps," and the abstract's emphasis on planning horizons is not established.

---

## 6. Data and measurement

The data (Appendix B) are standard and clearly documented. Three issues:

1. **Three observables, three shocks.** With only output growth, inflation, and the funds rate, the model is exactly identified in the stochastic dimension and there is very little information with which to separate the many persistence-generating parameters (ρ, γ, γ̃, ρ_ξ, ρ_{y*}, ρ_{i*}, the policy coefficients). The extremely large estimated σ_{y*} in the FH-γ̃ model (17.35, with prior mean implying s = 1) and the corner-ish κ estimates (0.00 in Exog. Trends and Hybrid NK; 0.01 in FH-γ̃) are symptoms of this. I would like to see the estimation with additional observables (e.g., a wage or hours series, or survey inflation expectations) — the latter would be especially natural given that Figure 5's bottom panel already uses survey expectations as informal validation.

2. **Sample selection.** The 1966–2007 sample is not justified beyond "a time period for which there were notable changes in trends" (p. 14). Ending in 2007 is understandable given the ZLB, but starting in 1966 (rather than 1954 or 1960) requires a rationale, especially since Figure 3 shows the FH model's advantage accumulating almost entirely after 1979.

3. **Using survey expectations as "external validation" (p. 22, Figure 5).** The comparison is suggestive but weak: the series are for different price indices, the sample is only 1984 onward in the figure, and no correlation or formal statistic is reported. Both series simply decline over the period. Please report the correlation of π̄_t with PTR_t in levels and in changes, and ideally compare with the trend inflation series implied by the Exog. Trends model — if the exogenous-trend model tracks PTR equally well, the "external validation" carries no discriminating weight.

---

## 7. Empirical strategy, identification, and inference

This is where I have the most serious reservations.

**(a) Identification of ρ and γ is asserted, not demonstrated.** Figure 2 shows the prior and posterior scatter for (ρ, γ) and the text concludes there is "substantial information about the values ρ and γ in the data" (p. 18). But a tighter posterior than prior under a uniform prior is a very weak diagnostic, and the figure does not show the *joint* shape clearly (there appears to be a negative ridge). Given that ρ and γ both control persistence, I would expect substantial trade-off. Please provide: (i) identification analysis in the sense of Iskrev or Komunjer–Ng, or at minimum (ii) prior predictive vs. posterior predictive comparisons of the autocovariance functions, and (iii) posterior contours (not scatter) for (ρ, γ), (ρ, κ), and (γ, ρ_{ξ}).

**(b) Model comparison via log MDD is doing all the work, and it is fragile.** The paper's headline conclusions are entirely comparisons of log MDDs across non-nested models with different numbers of parameters and, crucially, *different priors on the parameters that are not shared*. Marginal likelihoods are notoriously sensitive to prior scaling for such parameters. Two specific concerns:

  - The "Exog. Trends" prior (footnote 18) is described as "informative" with s = 0.1, ν = 6 on the innovation standard deviations — i.e., the authors have deliberately restricted the flexibility of the competitor model. Yet the paper repeatedly emphasizes that the exogenous-trends model is "substantially more flexible" and that the FH model's near-equal fit is therefore "impressive" (p. 21). These two statements are in tension. A prior sensitivity analysis on the exogenous-trend innovation variances is essential; my prior (so to speak) is that a looser prior would let the Exog. Trends model dominate comfortably.
  - The Hybrid NK comparison is not like-for-like. The hybrid model in eq. (34) has *external* habit and no lagged interest rate in the policy rule, and (per Table A-7) κ is estimated at 0.00 with ν = 0.87 and a = 0.98 — i.e., the estimated hybrid model has a virtually flat Phillips curve and near-full indexation, a configuration that sits at the edge of the parameter space. Footnote 12 reports that the authors did try a rule with a lagged interest rate for the FH model and it fit worse; but the standard empirical hybrid NK model (Smets–Wouters, CEE) includes policy inertia. Excluding it from the *comparison* model while including a time-varying intercept in the *preferred* model stacks the deck.

**(c) The comparison set omits the most natural competitors.** As noted above: a constant-gain learning NK model; a NK model with a time-varying inflation target; an unobserved-components/trend-inflation model. Without at least one of these, the claim that the FH mechanism specifically is what the data like is unsupported. More basically, the paper never reports a *non-likelihood* fit diagnostic. Please add: posterior predictive checks on autocorrelations and cross-correlations of the three observables at various leads/lags, spectra, and (given the emphasis on persistence) variance ratios at long horizons, comparing FH, Forward, Exog. Trends, and Hybrid NK. This would let the reader see *which features of the data* the FH model captures better, rather than only that a scalar summary is larger.

**(d) The Figure 3 exercise.** Plotting cumulative log-MDD differences over expanding subsamples is a nice idea, but the interpretation on p. 21 — that the canonical NK model fails because it "must capture the upward inflation trend in the 1970s and its subsequent reversal ... through large and persistent shocks" — is not tested. A straightforward check: does the Forward model with a time-varying inflation target close most of the gap? If so, the paper's contribution is narrower than claimed.

**(e) Policy rule and structural interpretation.** The FH-φ̄ estimates are φ_π ≈ 0.94, φ̄_π ≈ 2.09, φ_y ≈ 0.75, φ̄_y ≈ 0.05. The short-run inflation coefficient below one is striking and should be discussed against the modified Taylor principle (eq. 20): with ρ = 0.46, β ≈ 0.994, κ = 0.03, the condition requires ((1−βρ)/κ)φ_y + φ_π > ρ, which is satisfied very comfortably (the first term alone is ≈ 13). So determinacy is not an issue — but this also reveals that the determinacy condition is essentially vacuous at the estimated κ, and that the data are consistent with a very wide range of policy behavior. The paper should note this, and should be cautious about the narrative in Section 5.6 ("monetary policy was too easy in the early half of the decade," "fell behind the curve"), which depends on an estimated rule with a below-unity short-run inflation coefficient and an intercept that mechanically tracks perceived trend inflation. The counterfactual decomposition in Figure 9 is interesting but is a shock decomposition, not a policy counterfactual; the language on p. 27–28 blurs this.

**(f) Constant-parameter assumption over 1966–2007.** The paper's central narrative is about the Great Inflation and Volcker disinflation, yet the policy rule is assumed time-invariant across the entire sample. Given the large literature on policy-rule breaks, and given that the paper's story is precisely that the *same* rule combined with endogenous trend drift explains the episode, this is a substantive identifying assumption that deserves explicit defense and, ideally, a subsample check.

**(g) Inference.** The SMC implementation and the reported convergence diagnostics (Appendix C, Tables A-1–A-7) are a genuine strength and above the norm for this literature. Two notes: the number of effective draws for some parameters is very low (e.g., σ_ξ = 35, ρ_ξ = 82, φ_y = 138 in the Hybrid NK model, Table A-7; ρ = 207 in Angeletos–Lian, Table A-6), which is worth flagging in the text since these are precisely the competitor models being rejected. Also, the reported standard deviations of log MDD across runs (0.06–1.60) are small relative to the differences being interpreted, which is reassuring, but the run-to-run SD is *not* the relevant uncertainty for prior sensitivity.

---

## 8. Do the results support the conclusions?

Partly.

- **Supported:** ρ is estimated well below 1 under this model and prior; γ is small; the FH model fits these three series better than the canonical NK model and better than Angeletos–Lian and the specific hybrid model estimated here.
- **Not established:** (i) that the fit gain is attributable to *finite planning horizons* as opposed to backward-looking belief updating (no decomposition; see §5(c)); (ii) that the FH mechanism outperforms conventional learning or time-varying-target alternatives (not estimated); (iii) that "the planning horizons of most households and firms are less than two years" in any behaviorally meaningful sense — this is a statement about an aggregate discount-like parameter ρ mapped through a specific geometric distributional assumption, and Section 5.7 itself shows that a representative-agent k = 1 model fits *better* (−710.57 vs. −714.59, Table 4), which undercuts the structural interpretation of the horizon distribution. The paper acknowledges this ("this better fit may reflect that the FH-φ model uses a relatively rigid distribution," p. 29) but the abstract's claim about the distribution of planning horizons should be softened accordingly.
- **Overstated:** the "eight trillion to one" posterior odds statement (p. 20). This is a correct application of Bayes' rule but an unhelpful way to report evidence given the prior sensitivity of marginal likelihoods; I would drop it or heavily caveat it.

---

## 9. Robustness, alternative explanations, external validity

The paper has essentially no robustness section. At minimum I would want:

1. Prior sensitivity for ρ, γ, κ, σ, and (critically) the Exog. Trends innovation variances.
2. The two "channel-isolating" specifications in §5(c) above.
3. Subsample estimation (pre-/post-1984) or a check on parameter stability.
4. Alternative inflation measures (core PCE) and output measures.
5. Comparison against at least one constant-gain-learning or time-varying-target NK model.
6. Posterior predictive moment checks (see §7(c)).

**Alternative explanations** that are not ruled out: conventional adaptive learning about trend inflation; a drifting inflation target; time-varying policy rule coefficients; long-run risk/demographics driving trend r; measurement/detrending choices. The paper's own Figure 3 timing (gap opens in 1979) is at least as consistent with a policy-regime story as with a fixed-parameter behavioral story.

**External validity.** The 1966–2007 sample excludes the ZLB, the very period for which the behavioral literature's motivating puzzle is relevant. The paper should either extend the sample (with appropriate ZLB treatment) or be explicit that the estimated ρ has not been validated in the environment where it matters most for policy.

---

## 10. Clarity, organization, presentation

The paper is generally well written and the model exposition is admirably clear. Specific issues:

- **Typos and consistency.** "flexibilty" (p. 3); "seperated" (p. 20); "These better fits may reflect" / "this better fits" (p. 29); "φ_γ" for φ_y in the prior discussion (p. 16); Figure 1's note says the Small Gain lines are green, but the legend/text says orange (p. 13 text says orange; note on Figure 1 says green) — please fix. Section 5.6 refers to "FH-φ" while Tables use "FH-φ̄"; unify notation. Footnote 9 defines cyclical output as ỹ_t = y_t − ξ_t − ȳ_t, which conflicts with the "all cyclical variables are x_t − x̄_t" convention stated in the same footnote — worth a clearer statement, since eq. (15) defines x̃_t = (ỹ_t − ξ_t, π̃_t)′, which appears to double-subtract ξ. Please check.
- **Figures.** Figure 1 and Figure 4 axis labels are unreadable in places; y-axis negative signs appear to be dropped in several panels (e.g., Figure 1 top-left shows 0.0, 1.0, 1.5, 2.0 for a *decline* in output). Figure 8's units and scale for σ_{y*}-driven shocks need explanation (values up to 20–30). Figure 7's bottom panel plots "trend output level" up to 60 — in what units, and inclusive of μ^Q trend growth? Clarify.
- **Table 3** is the paper's central table but is hard to read: add the model's identifying restrictions in the header, and mark which parameters are fixed vs. not identified in each column (Table 2 does this but the reader has to flip).
- **Missing content.** There is no discussion of the model's implied unconditional moments vs. the data; no variance decomposition at business-cycle vs. low frequencies (Section 5.6 gives historical decompositions, which is not the same); and the promised "goodness of fit" language in the introduction should be replaced by "marginal likelihood," since no fit statistic in the usual sense is reported.
- The title page metadata is garbled (author list omits Herbst in the provided front matter); presumably a formatting artifact.

---

## 11. Recommendation

This is a well-executed piece of empirical work on an important question, and the trend-cycle angle on behavioral NK models is a genuinely good idea. As it stands, however, the paper's conclusions outrun the evidence: the model comparison is too narrow, the two behavioral channels are not separately identified, and the robustness of the marginal-likelihood rankings to priors and to obvious alternative models (learning, time-varying target) is untested.

**Recommendation: major revision.** The essential revisions, in order of priority:

1. Decompose the fit gain into the "short horizon" (ρ) and "slow belief updating" (γ) channels by estimating the two intermediate specifications.
2. Add a constant-gain learning NK model and/or a time-varying-inflation-target NK model to the comparison set.
3. Report prior sensitivity for the marginal likelihoods, especially for the Exog. Trends model's trend innovation priors.
4. Add posterior predictive moment/autocovariance/spectral checks so the reader can see which data features drive the ranking.
5. Include policy inertia in the Hybrid NK comparison model, or justify its exclusion.
6. Soften the claims about the distribution of planning horizons in light of Table 4, and either engage forward guidance quantitatively or de-emphasize it as motivation.
7. Address identification of (ρ, γ) directly, and clarify the internal consistency of agents' beliefs.

I would be glad to see a revised version.