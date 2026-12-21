# Referee Report

**Manuscript:** "Likelihood Evaluation of Models with Occasionally Binding Constraints" (Cuba-Borda, Guerrieri, Iacoviello, and Zhong; FEDS 2019-028)

---

## 1. Summary

The paper asks how two sources of error interact when the likelihood of a DSGE model with an occasionally binding constraint is evaluated:

- **Solution approximation error.** This arises from using OccBin or a first-order perturbation instead of an accurate global solution.
- **Likelihood misspecification.** This arises from assuming a fixed amount of measurement error in a particle filter when the DGP has none.

The laboratory is a partial-equilibrium consumption–saving problem.

- Log income follows an AR(1).
- An impatient household (βR < 1) faces a borrowing limit B_t ≤ mY_t.
- The constraint binds roughly 60% of the time in the ergodic distribution.

The Monte Carlo design is as follows.

- The DGP is the model solved by value function iteration (VFI), with no measurement error.
- Consumption is the only observable, and the single income innovation is the only shock.
- The only estimated parameter is γ (true value 1); ρ and σ are fixed at their true values.

The paper compares several solution/filter pairs:

- VFI and OccBin, each combined with an inversion filter (IF).
- VFI and OccBin, each combined with a bootstrap particle filter (PF) assuming measurement error of 5% or 20% of the variance of consumption.
- A linearized solution combined with the Kalman filter.

The main findings are:

1. OccBin + IF biases γ upward. The paper attributes this to OccBin ignoring precautionary saving.
2. Imposing non-existent measurement error biases γ upward and flattens the likelihood (Figure 3; Table 1).
3. The combined bias exceeds the sum of the two individual biases.
4. Credible-set coverage collapses away from the VFI/IF benchmark, and the bias does not vanish at T = 500.
5. Under linearization at the constraint, γ is not identified (Figure 6).

The paper closes with practical recommendations (Section 5).

The question matters. Many applied papers do combine global or piecewise-linear solutions with particle filters and a hard-wired measurement-error share, often with little discussion. A clean, transparent cautionary example has value, and the paper is short and readable.

In its current form, however, the design leaves the most practically relevant counterfactual unexamined, and several of the mechanisms are asserted rather than demonstrated. Some conceptual claims also need tightening.

---

## 2. Overall Assessment

**Strengths**

- **Relevant topic.** The paper targets an under-discussed practical issue: the default of fixing measurement-error variance in particle-filter applications to models with regime-dependent dynamics.
- **Transparent design.** There is one parameter, one observable, and one shock. The likelihood contours can be visualized directly (Figure 3), and the economic intuition (location of the kink in the consumption function, Figure 4) is appealing.
- **Mirror-image experiment.** The paper includes the reverse case (Figure 5), where the DGP has measurement error but the inversion filter ignores it. This shows the issue is about misspecifying measurement error in either direction.
- **Coverage reported.** Table 1 reports frequentist properties of Bayesian credible sets, not just point estimates.

**Main concerns**

- **Missing benchmark.** The central counterfactual, estimating the measurement-error variance rather than fixing it, is missing.
- **Unequal comparison with the inversion filter.** The IF is initialized at the true states while the PF is not, and several numerical details of the "exact" benchmark are unclear.
- **Unsubstantiated interaction claim.** The "compounding/superadditivity" claim is not given a precise metric or a theoretical basis, and part of it may be driven by the bounded prior.
- **Untested mechanism.** The proposed mechanism (regime confusion via the kink) is plausible but never directly tested, for example through regime-classification accuracy or pseudo-true values.
- **Overreaching conceptual argument.** The argument that measurement error "divorces the information set of the econometrician from that of the agents" is, in my view, overstated and partly misplaced.
- **Limited external validity.** This follows from the single-observable, single-parameter design, in which income is unobserved.

My recommendation is **major revision**.

---

## 3. Major Comments

### 3.1 The key experiment, estimating Ω, is absent

The introduction (p. 4) acknowledges that if measurement error is part of the DGP and its variance is estimated, the particle-filter analysis is well posed. The paper's headline result is that fixing Ω at 5% or 20% when the true Ω = 0 biases γ. Figure 5 shows the converse: fixing Ω = 0 when the true Ω > 0 also biases γ.

Taken together, these results say that misspecifying a parameter of the observation equation biases estimates of other parameters. That is not surprising in itself. What practitioners need to know is the following.

- **(a)** When Ω is estimated jointly with γ (with a prior that places mass near zero, or a lower bound dictated by particle degeneracy), does the bias disappear?
- **(b)** If Ω must be bounded away from zero for numerical reasons, how large is the residual bias as a function of that bound?
- **(c)** When the DGP does contain measurement error, how do PF-with-estimated-Ω and IF-with-no-ME compare?

Without (a)–(c), the recommendations in Section 5 are not well grounded. Recommendation 2 (use the IF) is risky if real data contain measurement error, as Figure 5 itself shows. I strongly encourage a 2×2 (or larger) design crossing {DGP with/without ME} × {ME fixed / ME estimated / no ME}.

### 3.2 Comparability of the inversion filter and particle filter

**Initial conditions.** Appendix A.2.1 states: "We initialize the states at their true values." The PF, by contrast, draws initial particles from a simulated ergodic distribution (Appendix A.2.2, step 0). This gives the IF an informational advantage that is infeasible in practice. With T = 100 and a persistent state (debt), the advantage may be non-negligible.

The bias attributed to "likelihood misspecification" is therefore partly confounded with initial-condition information. The authors should do one of the following:

- initialize both filters identically, for example by integrating the IF over the ergodic distribution of B_0 and Y_0, or by treating initial states as parameters in both; or
- show that the difference is immaterial.

**Validating the PF.** A natural check is to show that, as the assumed measurement error goes toward zero (with N increased accordingly), the PF likelihood shape converges to the IF likelihood shape. This would confirm that the two implementations are consistent and that the gap really reflects Ω rather than implementation differences.

**Monte Carlo noise.** The paper does not report:

- the variance of the PF log-likelihood estimator at the chosen N = 2,000,000;
- whether common random numbers were used across γ in Figure 3;
- how resampling was triggered (step 4 is described as "optional");
- how the PF was embedded in the random-walk Metropolis sampler for Table 1 (e.g., pseudo-marginal MH, as suggested by the Andrieu et al. citation).

These details matter for interpreting the "flatness" of the likelihood and the coverage numbers. Given the computational cost implied (100 samples × 2 sample sizes × 4 PF configurations × 20,000 MCMC draws × 2 million particles), please describe the implementation and report convergence diagnostics.

**Likelihood levels.** Figure 3 plots IF and PF log-likelihood levels on the same axis. The IF likelihood is a density for y with no measurement error, whereas the PF likelihood is a density for y with measurement error. Their levels are not directly comparable, only their shapes. The discussion of "40 log points" vs. "2 log points" (p. 15) is about curvature and is fine. Still, normalizing each curve (e.g., subtracting its maximum) would avoid misreading the figure.

### 3.3 The numerical accuracy of the "exact" benchmark needs more documentation

The VFI uses 200 debt nodes and 15 Tauchen income nodes (Appendix A.1). Several questions follow.

- **Continuous vs. discrete income.** How are continuous-valued income draws handled, both in simulating the DGP and in inverting the policy function? If the DGP is simulated with discrete Tauchen states, then the Gaussian likelihood in equation (12) is itself misspecified relative to the DGP. If continuous draws are used, the interpolation scheme (in both B and Y) must be specified.
- **Euler error claim.** Euler errors of order 10^{-5} are claimed. That is unusually accurate for VFI with choices restricted to (or interpolated on) a 200-point grid. Figure A.1 appears to plot errors only along the debt dimension, presumably at a fixed income. Please report errors over the ergodic distribution (mean and max), and state whether the choice of B_t is continuous.
- **Jacobian computation.** The Jacobian for the VFI case is computed by "a multi-point finite difference method." If the policy function is piecewise-linearly interpolated, the Jacobian is discontinuous at nodes. The resulting likelihood may be non-smooth in γ, which matters for the MCMC.

Because the IF/VFI combination is the yardstick for every other result, its accuracy should be documented carefully. A useful check is to confirm that the VFI/IF results are insensitive to doubling the grid density.

### 3.4 The "compounding" claim needs a metric and a basis

Section 4.4 claims that the combined bias is greater than the sum of the separate biases.

- **Single-sample evidence is marginal.** The single-sample numbers are 0.34 + 0.21 = 0.55 vs. 0.61, which is barely superadditive.
- **Table 1 evidence is stronger but needs standard errors.** At T = 100 the biases are 0.28 + 0.29 vs. 0.91; at T = 500 they are 0.28 + 0.23 vs. 0.78. Monte Carlo standard errors should accompany these numbers.
- **Prior truncation contaminates the ME20 cells.** For the ME20/OccBin cells, posterior means of 3.37–3.55 and upper bounds of 4.17–4.21 sit close to the upper bound (4.5) of the uniform prior. Truncation mechanically compresses means and alters coverage. Please widen the prior support, or report modes/MLEs alongside means.

**What would make the claim meaningful.** Superadditivity is not invariant to reparameterization (e.g., γ vs. log γ vs. the IES 1/γ), so the paper needs to justify why additivity in γ is the right benchmark. The heuristic offered (p. 15–16) is that shifting the kink further requires disproportionately larger increases in γ. If so, the interaction is simply a manifestation of curvature in the mapping from γ to kink location. The paper should:

- plot the kink location (or the binding frequency) as a function of γ, under both VFI and OccBin; and
- show that this curvature quantitatively accounts for the interaction.

As written, "compound each other" is a central selling point but is only loosely established.

### 3.5 Make the mechanism explicit: pseudo-true values and regime classification

The intuition in Section 4.3 is that measurement error makes it harder to infer which regime is in effect. This is plausible but untested, and the argument about skewness on p. 14 is hard to follow. Two additions would make the paper much more convincing.

**(i) Pseudo-true values.** Since bias persists at T = 500, the estimators appear to converge to pseudo-true values that minimize the Kullback–Leibler divergence. These can be computed directly from a very long simulated sample for each configuration. They would separate finite-sample effects from asymptotic misspecification bias and make Table 1 much easier to interpret.

**(ii) Regime inference.** Report the filtered probability that the constraint binds under each filter, compared with the true regime path, together with the implied unconditional binding frequency at the estimated γ. The conclusion (p. 17) claims that fixed measurement error "is likely to result in biased estimates of the frequency at which the constraints bind." This is never shown and should be documented directly.

### 3.6 Interpretation of γ across solution methods; the linear case is degenerate by construction

**Interpretation of γ.** With CRRA utility, γ governs both risk aversion and the inverse IES. Under OccBin, which ignores precautionary motives, γ enters only through intertemporal substitution in the slack regime. Under VFI it also governs prudence. The upward OccBin bias is therefore a substitution of the IES channel for the missing precautionary channel. The paper should say this explicitly. It bears on the interpretation of "risk aversion" estimates in OccBin-based empirical work, which is a substantively interesting point that is currently underdeveloped.

**The linear case.** When the constraint is imposed always to bind, consumption is pinned down by the budget constraint and γ drops out entirely. The non-identification in Figure 6 is therefore a tautology of the design, not a finding about linearization in general. It should be presented as such. It might also be more informative to consider a linearization that does not impose the constraint, or a model in which γ affects dynamics in both regimes. Note also that the linear case is absent from Table 1, and Figure A.2 is referenced but its content is not shown in the manuscript.

### 3.7 External validity and choice of observables

**Choice of observables.** Only consumption is observed and income is latent. In virtually any empirical application of such a model, income would be observed, and regime identification would then be far easier. The difficulty of inferring the regime, which drives the results, is partly an artifact of this choice. I suggest:

- adding income as a second observable (with a second shock or measurement error so the model remains exactly determined for the IF); or
- discussing explicitly how the results would change.

**Robustness to the joint-estimation case.** The robustness exercise in Appendix A.3 (joint estimation of γ, ρ, σ) uses a single sample and only the VFI/PF20 configuration. Yet it shows the γ bias falling from about 3.96 to 1.59 once ρ and σ are freed, while ρ and σ themselves become biased. This is important. It suggests that in realistic applications the misspecification spreads across parameters rather than concentrating on γ. It deserves a Monte Carlo treatment and a place in the main text, not a footnote.

**Calibration of measurement error.** Measurement error is calibrated at 5% and 20% of the variance of consumption. Twenty percent of the variance is about 45% of the standard deviation. That is large relative to the consumption movements that distinguish the regimes, given σ = 0.01. Some discussion of how these shares compare with the empirical literature the paper criticizes (footnote 4) would help readers assess relevance.

### 3.8 The conceptual argument about information sets is overstated

Sections 2.2 and 5 argue that measurement error disregarded by agents is "a curious omission" and that "if assuming measurement error is reasonable, it should also be reasonable to assume that agents … would consider the possibility of revisions to their observations."

I do not find this persuasive. Standard measurement error captures discrepancies between model concepts and statistical-agency aggregates, such as sampling error, definitional mismatches, and seasonal adjustment. A household knows its own consumption, so there is no reason its decision problem should incorporate the statistical agency's error. Separating the econometrician's information from the agents' information is the standard and logically coherent treatment, not a curiosity.

The paper's numerical points do not depend on this argument. I recommend toning it down, or recasting it narrowly as the point that measurement error used purely as a numerical device to avoid degeneracy has no economic counterpart. The latter version is defensible.

Relatedly, the statement on p. 4 that "if measurement error is part of the DGP and the variance of the measurement error is estimated…, the particle filter delivers an unbiased estimate of the likelihood" conflates two things:

- the unbiasedness of the PF *estimator* of the likelihood, which holds for any fixed model including a misspecified one; and
- correct *specification* of that likelihood.

Please rephrase.

### 3.9 Practical recommendations

The recommendations in Section 5 would be stronger if tied to evidence produced in the paper. Several concrete additions are possible.

- **Option 1 (small ME, many particles).** Show how the bias declines as Ω → 0 for a given N. Also compare a better proposal distribution (e.g., a conditionally optimal or auxiliary PF) or a tempered PF, which the paper cites (Herbst and Schorfheide, 2019). In this model the bootstrap proposal is likely the binding constraint, and with an exactly determined model a fully adapted proposal may be straightforward.
- **Option 3 (extra structural shocks, no ME).** This would be easy to illustrate here, for example with a preference shock.
- **Option 2 (IF).** State the caveat from Figure 5 explicitly.

---

## 4. Minor Comments

1. **Section 4.4, first sentence.** "Figure 3 illustrates the interaction between measurement error and misspecification error" should read "approximation error and misspecification error."
2. **Appendix A.1.1.** The Euler equation is referred to as Equation (10); it is Equation (9).
3. **Figure 3, Figure 6, Figure A.3.** Axis labels read "Parameter ." and "Parameter ;" / "<". The Greek symbols did not render.
4. **Figure 5 panel titles.** The panels read "No Measurement Error" although the DGP in that figure contains measurement error. Please clarify what the titles refer to.
5. **Table 1.** Define "Average Percentile True Value γ" precisely. I read it as the average posterior CDF evaluated at the true γ, which should be about 50 under correct specification. A histogram of these probability integral transform values would be more informative than the mean. Please also add Monte Carlo standard errors; with 100 replications, a coverage rate of 88 has a standard error of roughly 3 points.
6. **Section 4.1.** State how the "representative" sample was chosen.
7. **Section 3.2.** Report the binding frequency under the OccBin solution as well, and its sensitivity to γ.
8. **Footnote 17.** Simulations start at the deterministic steady state and the last 100/500 of 2,000 observations are retained. Please confirm the burn-in is sufficient given the persistence of debt.
9. **Appendix A.2.2, equation (20).** σ_e and σ_ζ are used interchangeably. There is also a missing parenthesis in "p(y_t|s_t^{(i)}" and a typo ("and there also that of the weights").
10. **Appendix A.2.2, "Importance of measurement error."** The statement that with exactly as many shocks as observables "only a finite number of states can exactly match the observables" is imprecise. The issue is that the bootstrap proposal assigns zero probability to the measure-zero set of consistent states. Please rephrase.
11. **Equation (12).** This presumes n_y = n_η. State this explicitly and note the sign convention for the Jacobian term.
12. **Monotonicity claim (Appendix A.2.1).** The claim that the consumption policy is monotonic in income (hence invertible) is made via Figure 1 at a single debt level. Verify it over the whole state space.
13. **Section 1.** "As the quality of the solution deteriorates, some parameters become more difficult to identify." Only γ is estimated, so "some parameters" should be "the parameter γ," or the claim should be supported with more parameters.
14. **Section 3.1.** Specify whether income Y in the borrowing limit is current or lagged (current, per equation (7)), and the timing convention for R B_{t−1}.
15. **References.** Ljungqvist and Sargent (2004) and (2012) appear as separate entries; harmonize. "Section 2.2" should cross-reference the Appendix A.2 details.
16. **Footnote 18.** It points to Appendix A.3 but understates its implications; see comment 3.7.
17. **Figure A.2.** It appears in the manuscript only as a caption; please include the figure.
18. **Typos.** "The panels in Figure 3 depicts" (p. 12); "allow to visualize" (p. 13); "conjuction" (p. 16); "aﬀect their coverage" → "affects" (p. 17).

---

## 5. Recommendation

The paper raises a useful practical warning, and its simplicity is an asset. Its contribution currently rests on a single comparison: fixed, non-zero measurement error versus a perfectly specified benchmark with privileged initial conditions. Its most interesting claims (compounding errors, regime confusion, biased binding frequencies) are illustrated rather than established.

The paper would be substantially strengthened by:

- the estimated-Ω experiments (3.1);
- equalizing initial conditions and validating the PF against the IF (3.2);
- documenting the benchmark's accuracy (3.3);
- computing pseudo-true values and regime-classification diagnostics (3.4–3.5);
- clarifying the interpretation of γ (3.6);
- at least one richer observable design (3.7).

I therefore recommend a **major revision**.