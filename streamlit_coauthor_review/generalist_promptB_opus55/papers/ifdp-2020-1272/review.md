# Referee Report

**Manuscript:** "Piecewise-Linear Approximations and Filtering for DSGE Models with Occasionally Binding Constraints" (Aruoba, Cuba-Borda, Higa-Flores, Schorfheide, Villalvazo; IFDP 1272, February 2020)

---

## 1. Summary

The paper proposes an integrated approach to solving and estimating DSGE models with a single occasionally binding constraint (OBC). It has three components.

**Solution.** Each approximated control is represented by a piecewise-linear, continuous (PLC) function of the states with a single kink (Sections 3–4):
- The kink locus x₁ = δ′X₂ is the hyperplane on which the constraint is exactly binding.
- Continuity and consistency with the constraint function h(·) reduce the free coefficients to k(n+1) (eqs. 21–25).
- The free coefficients are chosen by minimizing squared equilibrium residuals over a Smolyak grid (Section 4).

**Canonical form and filter.** The solution is written as a two-regime VAR in which the regime is determined by whether a rotated innovation η₁,t crosses a state-dependent threshold ζ(s_{t−1}) (eq. 30). With a linear Gaussian measurement equation, the conditionally optimal proposal p(s_t | y_t, s_{t−1}) is a two-component mixture of truncated normals. This allows direct sampling and yields a "conditionally optimal particle filter" (COPF) (Proposition 1). The authors also discuss:
- the limit of vanishing measurement error, where the COPF approaches an inversion filter;
- the case in which the regime is perfectly observed (eq. 50).

**Applications.**
- *Simulated data from a small NK model with a ZLB (Section 6).* The COPF with 150–250 particles produces less variable log-likelihood estimates than a bootstrap particle filter (BSPF) with 1,000 particles. Embedded in a random-walk Metropolis–Hastings (RWMH) sampler, it produces much less autocorrelated chains.
- *U.S. data, 1984–2018 (Section 7).* The model is estimated in about 13.5 hours on a single core. The government-purchases component of ARRA is evaluated ex post, with an implied cumulative multiplier of roughly 0.8, only modestly above a non-ZLB benchmark of about 0.65.

## 2. Overall Assessment

The paper addresses a practically important problem: likelihood-based estimation of nonlinear DSGE models with OBCs at manageable computational cost. Its most original and convincing element is the filtering result. Recognizing that a piecewise-linear transition with a regime threshold in a rotated innovation yields a closed-form, directly samplable optimal proposal is elegant and useful. It also clarifies how particle filtering and the inversion filter are connected (Section 5.3, "Vanishing Measurement Errors").

The paper is weaker in two areas:
1. **The solution method.** Its accuracy is asserted rather than documented.
2. **The empirical application.** It is suggestive but rests on several restrictive modelling and measurement choices, and its inference is incomplete.

There are also a number of algebraic and notational errors in the canonical form and the proposition that should be corrected before the results can be safely reused by others. I view the paper as a promising methods contribution that requires a major revision.

---

## 3. Major Comments

### 3.1 Accuracy of the PLC solution is not documented

The paper's central claim (Introduction, p. 2) is that the PLC solution "is able to capture an important aspect of the decision rule nonlinearity." No evidence on solution accuracy is provided. Section 4 states that "there is no sense in which the PLC rules become more accurate 'asymptotically,'" which makes direct accuracy evidence essential. I would ask for:

- **Euler-equation and Phillips-curve residuals.** Report them in levels and in units such as basis points of consumption, over the ergodic distribution and specifically in and near the ZLB region.
- **Comparison with a global benchmark.** Compare against the Chebyshev/stitched solution of Aruoba et al. (2018), which the authors note uses an essentially identical model and motivated the PLC form. Useful objects include decision rules, ZLB frequency and expected duration, impulse responses at and away from the ZLB, and government-spending multipliers.
- **Comparison with an EPFP/OccBin-type solution.** This would locate PLC within the existing toolkit.

The motivation offered — that the Chebyshev rules "appeared to be almost piecewise-linear" — needs to be shown, ideally at the estimated parameters and at parameters generating long ZLB spells.

### 3.2 Economic restrictions in the binding regime may be violated by the continuity construction

In the model of Section 2, consider periods in which the ZLB binds. Then R_t is pinned at the bound. The current-period equilibrium conditions (12)–(14) and the next-period state do not depend on R̂_{t−1}, ŷ_{t−1}, or e_{R,t} except through the (non-binding) shadow rate. The exact binding-regime decision rules for ŷ_t and π̂_t should therefore be (approximately) invariant to these three states.

The PLC construction does not impose this:
- α²₂,₁ (the coefficient on R̂_{t−1}) is free.
- The binding-regime coefficients on ŷ_{t−1} and e_{R,t} are pinned down by continuity via (25), i.e., α²₂,₂ = (α₁,₁ − α₂,₁)δ + α₁,₂.
- These will in general be non-zero unless the non-binding coefficients satisfy specific restrictions along the kink.

This matters substantively. If the PLC solution lets monetary-policy innovations affect output and inflation at the ZLB, two results are hard to interpret:
- the filtered ε̂_{R,t} during 2009–2011 (Figure 4, top right);
- the "Fiscal + Monetary" row of Table 3.

I ask the authors to:
- (a) report the estimated binding-regime coefficients on R̂_{t−1}, ŷ_{t−1}, and e_{R,t};
- (b) discuss whether these restrictions can or should be imposed (e.g., by changing which coefficients are treated as free);
- (c) verify that the counterfactual monetary-policy results are not driven by this artifact.

Relatedly, at the ZLB the interest-rate observation is uninformative about ε_{R,t} except through the truncation. The authors should explain how much of the filtered "negative monetary policy innovations past 2009:Q2" (p. 39) is identified by data rather than by the prior, the truncation, and the solution structure.

### 3.3 Solution algorithm details and robustness

Section 4 leaves several implementation choices unspecified or insufficiently justified:

- **Grid size.** The Smolyak level, the number of grid points M relative to the k(n+1) = 16 free coefficients, and the sensitivity of the solution to these choices are not reported.
- **Grid scaling.** The grid spans the 10th–90th percentiles of each state, and the R̂_{t−1} dimension is scaled using observed interest-rate data, with the ZLB at the 10th percentile.
  - This excludes precisely the deep-ZLB region (large negative d_t) that drives the empirical results.
  - It also makes the solution depend on the data and possibly on θ.
  - Clarify whether the grid is recomputed for each θ, and assess sensitivity to wider bounds.
- **Integration and differentiation across the kink.** The residuals contain a max operator (eq. 15) and the decision rules are kinked.
  - The M2 monomial rule (33 nodes) is designed for smooth integrands.
  - "Jacobians evaluated analytically" is not well defined at the kink.
  - Please document integration accuracy near the kink (e.g., against a dense Gauss–Hermite rule) and explain how non-differentiability is handled.
- **Multiplicity and convergence.** The least-squares problem may have multiple local minima. Initialization at the log-linear solution may bias the solver toward the linear rule. Report failure rates and any checks across θ draws.
- **Regime labeling.** The positivity check on c(ϑ) (p. 15) is good practice. How often does it fail during MCMC, and what is done when it does?

### 3.4 Errors in the canonical form and in Proposition 1

Several expressions appear incorrect or inconsistent. Because these formulas are the paper's main reusable contribution, they need careful correction.

**Threshold (Section 3.4).** Non-binding requires log(r*π*) + φ₀ + φ₁′s_{t−1} + φ_ε′ε_t > 0. Dividing by ‖φ_ε‖ gives η₁,t < ζ only if ζ is also divided by ‖φ_ε‖. As written, ζ(s_{t−1}) omits this normalization.

**Sign of η₁,t.** η₁,t is defined with a minus sign, but the first row of the rotation matrix defining η_t has a plus sign.

**Eq. (46).** ν_t^j should be y_t − A₀ − A_s(Φ₀ + Φ₁s_{t−1}^j), with a "+" inside.

**Proposition 1, step 2.** s̃_t^j = Φ₀ + Φ₁s_{t−1}^j + η_t^j omits Φ_η(·).

**Measurement-error scaling.** The use of ς is inconsistent:
- (32) uses ςΣ_u;
- (47) and (A.5)–(A.7) mix |Σ_u| and |ςΣ_u|, and exp(−½ν′Σ_u⁻¹ν) without ς.

**Proof of Proposition 1.**
- (A.7) uses ν_t(n) where ν_t(b) is meant.
- The prior term is written exp(−½η′Ωη) rather than with Ω⁻¹.
- (A.8) writes p(s_{t−1}) where p(η_t) is meant.

**"Vanishing Measurement Errors" (p. 26).** The text says "as ς → ∞" but means ς → 0.

**Known-regime case.** Clarify how the reduced rank of A_sΦ_η(b) is handled (with R fixed, the four observables are driven by effectively three shocks). Specify how the Dirac-delta construction preserves unbiasedness of the likelihood estimator, which PMCMC validity (p. 32) relies on.

### 3.5 Evaluation of the filter: fairness and relevance of comparisons

**Data-generating process.** The simulated data in Section 6 are generated from the PLC solution itself. The exercise therefore isolates filtering error but says nothing about how PLC approximation error affects inference. This is the concern emphasized by Cuba-Borda et al. (2019) and Atkinson et al. (2020), both cited. A Monte Carlo with data generated from a global solution and estimation via PLC+COPF would considerably strengthen the paper.

**Runtime claims.** The abstract and introduction claim the COPF "drastically speeds up computations" and reduces variance "holding the runtime fixed."
- In Section 6.1 the COPF (M = 250, 2.6s) is slower than the BSPF (M = 1,000, 1.8s).
- In Section 6.2 total runtime falls only from 10.2 to 7.7 hours.

The real gain is in statistical efficiency per unit of time. Please report effective sample sizes or inefficiency factors per hour for all parameters, and make the abstract's language consistent with this.

**Measurement-error scale.** Comparisons are run at ς = 0.1 (and 0.05), whereas the empirical application uses ς = 0.001. At ς = 0.001, with four observables and four shocks outside the ZLB, the COPF is nearly an inversion filter. Two comparisons are therefore natural:
- the BSPF at a comparable measurement-error scale (likely infeasible, which is itself informative);
- an inversion filter applied to the PLC solution, which should be very fast outside the ZLB.

The case for the COPF over a pure inversion filter rests mainly on ZLB periods, when shocks outnumber informative observables. This should be made explicit.

**Missing PMCMC details.** Section 6.2 does not report:
- the number of draws;
- the starting values;
- the burn-in;
- whether initial states were estimated, as in Section 7, or fixed at true values, as in Section 6.1.

Including seven initial states in θ may materially affect mixing.

**Text error.** On p. 32 the text says "the standard deviation for the COPF ranges from 3 to 5"; this should refer to the BSPF.

**Prior–DGP mismatch.** In Table 1, the DGP values of rAnet (0.22) and piAnet (0.50) lie outside the 90% prior HPD intervals ([0.39, 1.64] and [0.87, 4.14]). This should be acknowledged, as it affects the interpretation of Figure 3.

### 3.6 Empirical application: model, measurement, and inference

**Fixed policy-rule coefficients.** ψ₁ = 2.6 and ψ₂ = 0.98 are fixed at values from Aruoba and Schorfheide (2016). Multipliers away from and near the ZLB depend directly on the policy rule. At minimum, a sensitivity analysis is needed; ideally, these coefficients should be estimated.

**Government spending specification.** Spending is specified as a share of output, G_t = (1 − 1/g_t)Y_t (eq. 6). Two consequences need discussion:
- G responds endogenously to Y, so the dollar-for-dollar multiplier in Section 7.2 mixes the exogenous impulse with endogenous spending responses.
- The model is Ricardian with lump-sum taxes, separable preferences, and no capital.

Both matter for the finding that the ZLB raises the multiplier only modestly (0.8 vs. 0.65). The authors should relate this finding to the expected ZLB duration implied by the estimated model and to the PLC approximation, since flatter binding-regime rules may understate state dependence.

**Treatment of the ARRA shock.**
- *Not all government purchases.* The "contracts, grants and loans" component includes grants to state and local governments and loans, which are not all purchases.
- *Timing and anticipation.* ARRA is modelled as a single unanticipated innovation in 2009:Q2 decaying at ρ_g = 0.982. Actual disbursements were spread over three years and largely anticipated (Table A-2). Anticipation effects are known to be important at the ZLB.
- *Inconsistent scale.* σ_g is reported as 0.0024 (fn. 10), 0.0026 (posterior mean), and 0.0025 (DGP). δ^ARRA = 0.0077 is called "a shock to the demand shock process" (p. 38) but applied to g.
- *Eq. (51) units.* Check that ρ_g^{t−T*}δ^ARRA is in the same units as ĝ (i.e., whether σ_g is already embedded).

**Measurement.**
- *Consumption.* Consumption is constructed as Y − G and thus includes investment and net exports. This is a substantive mismatch with the model, in which Y = C + G plus adjustment costs.
- *Detrended consumption–output ratio.* The ratio is linearly detrended, yet (34) contains the intercept −100 log g* and g* is estimated very tightly (Table 2). Please clarify how g* is identified from a detrended series.
- *Treatment of the ZLB in the data.* Setting R = 0 for 2009:Q1–2015:Q4 is reasonable but should be discussed alongside the "known regime" assumption in eq. (50).

**Inference and reporting.**
- *Parameter uncertainty.* All policy results are at the MAP. Please report posterior credible bands for the multipliers and counterfactual paths.
- *Filtered vs. smoothed shocks.* An ex post analysis would more naturally use smoothed shocks, or draws from p(S_{1:T} | Y_{1:T}), than filtered shocks. Explain the choice.
- *Measurement-error covariance.* Σ_u is never reported.
- *Posterior summaries.* In Table 2, several MAPs sit at or very near the upper HPD bound: κ (0.17 vs. 0.17), ρ_d (0.97 vs. 0.97), σ_d (0.0361 vs. 0.037), piAnet (3.34 vs. 3.36). This suggests strongly skewed posteriors, a likelihood ridge, or incomplete mixing of a single chain. Convergence diagnostics (multiple chains, inefficiency factors) should be provided.
- *Inflation target.* The posterior mean inflation target of 2.94% looks high relative to average GDP-deflator inflation over 1984–2018 and should be discussed.

**Unshown benchmark.** The non-ZLB benchmark multiplier of "around 0.65" (p. 40) is not shown in Table 3, and its construction is not described. It should be reported alongside the main results, since it underpins the paper's substantive conclusion.

**Counterfactual definitions.** Table 3 notes, the text on p. 39 ("To measure the effect of the combined fiscal and monetary policy, we set the counterfactual monetary policy shocks to zero"), and Algorithm 2 give partly conflicting descriptions. Please state precisely which shocks are set to zero in the baseline and counterfactual paths for each row. Also note that the "Fiscal + Monetary" ratio divides the combined effect by the fiscal change only, so it is not a fiscal multiplier.

### 3.7 Interpretation as bounded rationality

The second interpretation of PLC rules as boundedly rational behaviour (Section 4, p. 21) is not developed. There is no argument for why agents would choose rules that are linear apart from one kink, nor how expectations would then be formed. I suggest either:
- developing this interpretation (e.g., relating it to the residual-minimization criterion as an agent's objective); or
- removing it.

---

## 4. Minor Comments

**Model presentation (Sections 2–3).**
- *Shock ordering.* The ordering of ε_t differs between Section 2 ([ε_z, ε_g, ε_d, ε_R]) and Section 3.4 ([ε_z, ε_d, ε_g, ε_R]).
- *Dimension of γ₂.* In eq. (29) and the line that follows, γ₂′ lists 5 elements while X₂ has 6.
- *Notation.* The text alternates between ρ and ρ_R.
- *Section 3.2.* "h[g(X₂), …]" should read ℓ(X₂). The text alternates between b(ϑ) and B(ϑ).
- *Steady state.* The main-text formula for y* (p. 10) and the appendix formula should be reconciled. Appendix A writes "0.5φ ∗ (π* − π̄)²" with a stray asterisk.
- *Mapping to φ.* Table 1 parameterizes the Phillips curve slope κ, while the model is written in terms of φ. State the mapping in the main text.

**Introduction.**
- Grammar: "We can then compares… and iterates" (p. 2).
- Spelling: "contraint" (p. 1) and "targed-inflation" (p. 10).

**Text–figure–table consistency.**
- Section 6.1 uses M = 250 particles and Section 6.2 uses M = 150; the introduction cites 150. Be consistent about which is recommended.
- Figure A-1 is referred to as "Figure A-2" in the text.
- Figure 4: the panels are unlabeled in the manuscript as provided. Please add titles and units for each panel. The notes describe "red dashed lines", but the text says the vertical line marks 2009:Q2; clarify.

**Exposition of results.**
- Report the share of particles falling into "Case 4" (no regime rationalizes y_t) when ς is small, and the frequency of zero likelihood estimates during MCMC.
- Fn. 8 compares with a linearized pre-ZLB estimation; a table with these estimates would be informative.

**Scope and related work.**
- The literature review could more directly contrast PLC+COPF with the OccBin + inversion filter, the Holden (2019) approach, and the Boehl (2019) approach on speed and accuracy, ideally in a common table.
- Discuss scalability to (i) more than one OBC (2^m regimes and multiple thresholds would break the scalar-truncation structure of Proposition 1) and (ii) larger models. The claim of scalability (p. 5) is currently unsupported.

---

## 5. Recommendation

**Major revision.**

The filtering contribution is novel, elegant, and likely to be adopted. To be publishable, the paper must:
1. document the accuracy of the PLC solution against a global benchmark and assess its consequences for inference (Comments 3.1, 3.5);
2. address whether the continuity construction delivers economically sensible binding-regime rules (Comment 3.2);
3. correct the algebra in Section 3.4, Proposition 1, and the appendix (Comment 3.4);
4. strengthen the empirical application through sensitivity to fixed policy parameters, a more careful treatment of ARRA timing and measurement, posterior uncertainty for the multipliers, and convergence diagnostics (Comment 3.6).

Alternatively, the authors could reposition the paper as primarily a filtering/methods contribution and present the ARRA application as an illustration with appropriately tempered conclusions.