# Referee Report

**Manuscript:** "Likelihood Evaluation of Models with Occasionally Binding Constraints" (FEDS 2019-028)
**Authors:** Cuba-Borda, Guerrieri, Iacoviello, and Zhong

---

## 1. Summary of the Paper

The paper asks how the combination of (i) numerical solution approximation error and (ii) misspecification of the measurement-error structure in the likelihood affects inference about structural parameters in DSGE models with occasionally binding constraints (OBCs). The authors set up a small consumption–saving model with an income-dependent borrowing limit (Section 3, eqs. 6–10), calibrate it, and use its value-function-iteration (VFI) solution as the data-generating process. Crucially, the DGP contains *no* measurement error.

They then cross three solution methods (VFI; the OccBin piecewise-linear shooting algorithm of Guerrieri–Iacoviello 2015; first-order perturbation that imposes the constraint always binds) with three likelihood constructions (an "inversion filter" (IF) in the spirit of Fair–Taylor 1983; a bootstrap particle filter (PF) with measurement error calibrated to 5% or 20% of the variance of consumption; a Kalman filter for the linearized model). Focusing on the coefficient of relative risk aversion $\gamma$ (true value 1), with 100 Monte Carlo samples of $T=100$ and $T=500$, they document:

1. The OccBin solution error biases $\hat\gamma$ upward (mode 1.21 in the illustrative sample; mean 1.29 at $T=100$, Table 1).
2. Assumed-but-absent measurement error biases $\hat\gamma$ upward *and* flattens the likelihood (mean 1.28 with 5% ME; 2.47 with 20% ME).
3. The two errors compound more than additively (mean 1.91 with OccBin + 5% ME; 3.37 with OccBin + 20% ME), and 90% credible-set coverage collapses from 88% to as low as 2%.
4. Under first-order perturbation with the constraint always binding, $\gamma$ is not identified at all (Figure 6).
5. The bias does not vanish with $T=500$; if anything, coverage worsens.

---

## 2. Assessment

### Overall

This is a well-written, carefully executed, and genuinely useful short paper. It makes a clean methodological point that many applied macroeconomists using particle filters with OBC models have probably not internalized: the near-universal practice of fixing measurement-error variances at a fixed share of observable variance is *not* innocuous when the model's nonlinearity takes the form of an endogenous regime switch, because measurement error blurs regime identification and interacts with the skewness the model generates. The demonstration that solution error and likelihood misspecification compound super-additively, and that credible-set coverage falls from 88% to near zero, is striking and worth publishing.

My main reservations are (a) the analysis is essentially a single-example numerical exercise whose generality is asserted rather than established; (b) the paper conflates several distinct sources of bias in the "measurement error" experiments (misspecification vs. finite-particle Monte Carlo error vs. failure to estimate $\Omega$) and does not fully disentangle them; and (c) the headline experiment holds $\rho$ and $\sigma$ fixed at their true values, which is not how applied work proceeds, and the appendix robustness check (Figure A.3) substantially weakens the quantitative message. These are fixable within the scope of a revision, and none is fatal.

I would recommend the paper for a good field/computational journal (e.g., *Journal of Economic Dynamics and Control*, *Computational Economics*, or as a note in *Economics Letters*-style venues) after revision. For a top-five general-interest journal the contribution is too narrow and the conceptual novelty relative to the known "mismeasured LHS variable in nonlinear models" literature (which the authors themselves cite, Hausman 2001, p. 4) is insufficient.

---

## 3. Importance and Originality

**Strengths.** The question is practically important. A large recent literature estimates OBC/ZLB models by particle filtering (Gust et al. 2017; Aruoba–Cuba-Borda–Schorfheide 2018; Bocola 2016), and essentially all of it fixes measurement-error variances. The paper's observation that this convenience assumption can bias structural parameters *upward* in a nonlinear, kinked model — and that the bias is *amplified* by solution error — is, to my knowledge, new in this specific combination. The point in the Conclusion (p. 17) that fixing $\Omega$ "is likely to result in biased estimates of the frequency at which the constraints bind, and through that channel, bias the estimates of other parameters" is the paper's most insightful sentence and deserves to be elevated.

**Limitations.** Conceptually, the individual ingredients are known: measurement-error misspecification distorts inference in nonlinear models (Hausman 2001); assumed measurement error can distort inference even in linear DSGE models (Canova 2009; Canova–Ferroni–Matthes 2014); approximation error affects likelihood-based inference (Fernández-Villaverde–Rubio-Ramírez–Santos 2006; Fernández-Villaverde–Rubio-Ramírez 2005). The novelty is therefore the *interaction*, and the paper's claim to novelty (footnote 2, p. 2) rests on that. This should be stated more precisely and modestly: the paper documents that in one OBC model the two errors compound. It does not explain *why* super-additivity should be a general feature.

---

## 4. The Conceptual/Theoretical Argument

### 4.1 The mechanism is plausible but under-formalized

Section 4.3 (pp. 13–14) and Figure 4 offer an intuition: the position of the kink in $C(Y;B_{-1})$ depends on $\gamma$; additive normal measurement error makes observed consumption more volatile and less skewed; the econometrician who imputes the extra volatility and residual skewness to the model must therefore choose a larger $\gamma$ (flatter consumption function, kink further left). This is a reasonable narrative, but it is currently only a verbal argument accompanied by a single figure of policy-function contours at $B_{-1}=1$.

**Requests:**
- Make the argument sharper. Even a stylized two-state or static version — e.g., a piecewise-linear "observation" function $c = \min(a_1 y, \, a_0 + a_2 y)$ with $a_i(\gamma)$, plus additive noise — would let you *derive* the direction of the bias in $\gamma$ analytically and show whether super-additivity with solution error follows. Without this, the paper's central claim ("the bias is greater than the sum of the biases for each error in isolation," p. 15) is a numerical coincidence in one calibration.
- The paragraph on p. 15 ("additional shifts to the left for the kink ... require disproportionately larger increases in $\gamma$") is the proposed mechanism for super-additivity. It is asserted, not shown. Please document the mapping from $\gamma$ to kink location (it is implicit in Figure 4 but only for three values) and show that it is sufficiently convex to generate the compounding.
- Relatedly: the paper attributes the bias to the *kink*. But the VFI DGP also features precautionary saving and a globally curved policy function; $\gamma$ affects both the kink location *and* curvature/volatility of consumption everywhere. Which channel drives the bias? One diagnostic: repeat the 5%-ME experiment in a version of the model where the constraint never binds (e.g., large $m$, or $\beta R$ close to 1) so that the policy function is smooth. If the upward bias largely disappears, the kink interpretation is supported; if it survives, the story is about nonlinearity generally, not OBCs specifically. This seems to me the single most valuable additional experiment.

### 4.2 Conflation of distinct issues in the "measurement error" experiments

The comparison "VFI+IF" vs. "VFI+PF with 5% ME" differs along *three* dimensions simultaneously:

1. The likelihood is misspecified (assumed $\Omega>0$ when true $\Omega=0$).
2. The filter is simulation-based, so the likelihood estimate carries Monte Carlo noise (even with $N=2\times10^6$ particles, p. A.4).
3. $\Omega$ is fixed rather than estimated.

Only (1) is the paper's intended message, and the paper is admirably clear about (3) in the Introduction (p. 4, footnote 5) and Appendix A.3. But (2) is never quantified. A reader cannot tell how much of the flattening in Figure 3's lower-left panels is misspecification versus PF sampling noise smoothing the likelihood surface.

**Requests:**
- Report a diagnostic for PF accuracy: variance of $\log \hat L$ across repeated PF runs at the same $\theta$ and data, at each $N$ and each ME level; effective sample size statistics; and a plot of $\log \hat L$ vs. $N$.
- Provide the *ideal* comparison: run the inversion filter on a DGP *with* 5% ME and a likelihood that correctly incorporates 5% ME (the IF can accommodate measurement error if $\dim(\eta)+\dim(\zeta)=\dim(y)$ — but with one observable and one structural shock plus one ME, the model becomes overdetermined for the IF, which is presumably why you cannot do this). If it is truly infeasible, say so explicitly; if there is a workaround (e.g., a second observable), it would isolate (1) from (2). Alternatively, evaluate the *same* misspecified likelihood (VFI solution, assumed 5% ME) with a very high-precision method — e.g., a fine deterministic quadrature over the one-dimensional shock and state — so that the misspecification bias can be measured without PF noise. With one state and one shock this should be computationally trivial and would strengthen the paper considerably.
- Figure 5 is a nice mirror-image experiment, but it is under-exploited: it shows only the case where the IF omits ME that is present in the DGP. Consider a $2\times2$ design over {true $\Omega$} $\times$ {assumed $\Omega$} to map the bias as a function of the *gap*, which is the object of interest.

### 4.3 Is $\Omega$ fixed or estimated? The appendix undercuts the headline

Appendix A.3 jointly estimates $\gamma,\rho,\sigma$ and finds the posterior mode of $\gamma$ falls from 3.96 to 1.59 for that sample (p. A.7). That is a large attenuation. Yet the paper's headline numbers (Table 1) all condition on $\rho,\sigma$ known, which no applied researcher ever does. I find the current framing somewhat unbalanced.

**Requests:**
- Move the joint-estimation exercise into the main text and run it across all 100 Monte Carlo samples, reporting the same statistics as Table 1 (mean, credible-set bounds, coverage, average percentile of the truth). One sample is not enough to support the claim that "the results are still suggestive of a substantial bias" (p. A.7).
- More importantly: estimate $\Omega$ too. The Introduction acknowledges (footnote 5, p. 3) that if $\Omega$ is estimated the PF is unbiased *conditional on the model*, but the model is then still misspecified because the true $\Omega=0$ is on the boundary. What happens if the researcher estimates $\sigma_\zeta$ with a prior that does not exclude zero? Does the likelihood push $\sigma_\zeta\to 0$ and recover $\gamma\approx 1$ (in which case the paper's message becomes "don't fix $\Omega$," a cleaner and more actionable recommendation), or does the interaction with solution error keep $\sigma_\zeta$ away from zero? This is the most policy-relevant version of the experiment and its absence is the paper's biggest substantive gap.

### 4.4 The "divorced information sets" argument

The discussion on pp. 8 and 17 — that measurement error in the observation equation is "by construction disregarded by the agents" and that this is "a curious omission" — is thought-provoking but, as stated, conflates two things. Measurement error is typically intended as error in the *statistical agency's* data construction, not in agents' perception of their own consumption. Agents in the model are not assumed to observe $y_t$; they observe $s_t$. There is no internal inconsistency in the model per se. The genuine issue is different and the authors should say it more precisely: when the econometrician's likelihood attributes observed variation to noise the model does not generate, inference about model parameters is distorted — and in OBC models the distortion operates through regime identification. The rhetorical framing about information sets ("it seems more difficult to justify in economic applications," p. 8) is a separate philosophical claim and, I think, a weaker one. I would trim it.

---

## 5. Model, Data, and Measurement

There are no data; the exercise is a Monte Carlo. The model (Section 3) is transparent and well suited to the purpose. A few specifics:

- **Calibration (Section 3.2, p. 10–11).** $\gamma=1$, $m=1$, $\rho=0.9$, $\sigma=0.01$, $R=1.05$, $\beta=0.945$, constraint binding 60% of the time. This is reasonable, but *all* results are conditional on this one point in parameter space, and the binding frequency is the most obvious candidate for driving the results. Please report sensitivity to (i) binding frequency (e.g., 20%, 80%) via $\beta$ or $m$; (ii) $\sigma$, since the signal-to-noise ratio at fixed ME share is what matters; (iii) $\rho$. Without this, the reader has no way to judge whether the striking coverage numbers in Table 1 are typical or extreme.
- **Note an internal tension:** with $R=1.05$ and $\sigma=0.01$ per period the timing convention is unclear. The text says "we set the maximum borrowing at one year of income" (p. 10) and the standard deviation of $\ln Y$ is 2.5 percent. Is a period a year or a quarter? If annual, $T=100$ and $T=500$ correspond to 100 and 500 years, which is not a realistic sample length for the applied problem the paper is addressing. Please clarify and, if annual, comment on what $T=100$ means empirically.
- **Observables.** Only consumption is observed. In practice researchers observe several series; with more observables the regime is better identified and the bias might shrink substantially. Since one of the paper's four concluding recommendations (p. 18, item 3) is precisely to use more shocks than observables, an experiment with two observables (e.g., consumption and debt, or consumption and income) would be informative and would test the robustness of the main finding to the amount of information available.
- **Grid bounds (Appendix A.1).** The debt grid runs from 25% below to 8% above steady state with 200 nodes; income is 15 Tauchen nodes over $\pm 3$ s.d. Two concerns. (i) Please verify that the ergodic distribution does not put mass near the boundaries — with $\rho=0.9$ the Tauchen truncation at $\pm 3$ unconditional s.d. is standard but the *conditional* dynamics near the edges can be distorted, and this matters because the DGP simulation and the inversion filter both rely on the same discretization. (ii) 15 income nodes is coarse for a solution that is meant to be the accuracy benchmark; the reported Euler errors of $10^{-5}$ (Figure A.1) are encouraging but are evaluated on the grid. Please report Euler errors off the grid, and show that results are unchanged with, say, 40 income nodes.

---

## 6. Empirical Strategy, Estimation, and Inference

- **Inversion filter details.** Appendix A.2.1 is helpful. But: the IF requires inverting $f$ and computing $|\det \partial\eta_t/\partial y_t|$. You initialize states "at their true values" (p. A.3). That is a favorable treatment relative to the PF, which initializes from a simulated steady-state distribution (p. A.4). Since the benchmark likelihood is the IF/VFI, this asymmetry in initialization could contribute to the differences in Figure 3. Please either equalize the initial-condition treatment or show that results are insensitive (e.g., discard the first 20 observations from the likelihood for both filters).
- **Monotonicity/invertibility.** You note (p. A.3) that the consumption policy is monotone in income given the state, so inversion is well defined. Please state this as a checked property over the whole relevant state space, not just at $B_{-1}=1$ as in Figure 1, and confirm that the root-finder never encountered multiple roots in practice.
- **Jacobian computation.** For VFI you use "a multi-point finite difference method" (p. A.3). At a kink the derivative is not defined and finite differences straddling the kink will be inaccurate. How often does this bind, and how sensitive is $\log \hat L$ to the step size? This matters because the IF is the *benchmark* against which everything else is judged.
- **Inference.** Table 1 reports mean point estimates, average credible-set bounds, and coverage. Good. But: (i) report medians and standard deviations across Monte Carlo draws, not only means — with a bounded prior on $[0,4.5]$ and severe bias, the 20%-ME distributions are surely piling up near the upper bound (mean 3.37 with upper bound 4.21 for OccBin+ME20 at $T=100$), which makes means hard to interpret and suggests the prior support is binding. Widen the support or report the mass at the boundary. (ii) The "average percentile of the true value" is a nice diagnostic; please define it precisely in the note (percentile of $\gamma=1$ in the posterior of each sample, averaged?). (iii) No Monte Carlo standard errors are reported for any Table 1 entry; with 100 replications, coverage estimates have s.e. of roughly 3 percentage points, which should be stated.
- **MCMC.** 20,000 draws with 10,000 burn-in from a random-walk Metropolis, run 100 times $\times$ 6 specifications $\times$ 2 sample sizes, with a PF using $2\times10^6$ particles inside — this is a very large computation, and I would like some evidence it is reliable. Please report acceptance rates, convergence diagnostics, and (critically) whether the PF likelihood noise causes the chain to get stuck (a well-known pathology of PMCMC with noisy likelihoods). If the chains are short relative to the noise, the credible sets in Table 1 may be contaminated by MCMC error as well as by the substantive effects you wish to document.
- **Figure 6 / non-identification.** The claim that "$\gamma$ is not identified" under first-order perturbation with the constraint always binding is correct and instructive: at the binding constraint the Euler equation is not used, so consumption is determined by (6)–(7) independently of $\gamma$. But then the linear/Kalman case is not really about "approximation error" in the usual sense — it is about a solution method that drops the equation containing the parameter. This is worth saying explicitly, since a reader might otherwise conclude that linearization per se destroys identification of risk aversion. Note also that an *unconstrained* linearization (constraint always slack) would deliver a different and probably more informative comparison; consider adding it.

---

## 7. Do the Results Support the Conclusions?

Mostly yes, with qualifications.

**Supported:** (i) OBC solution error biases $\hat\gamma$ upward in this model; (ii) fixing $\Omega>0$ when the truth is $\Omega=0$ biases $\hat\gamma$ upward and flattens the likelihood; (iii) the two together produce larger bias than either alone; (iv) coverage of nominal 90% credible sets degrades severely; (v) the problems do not vanish as $T$ grows.

**Not fully supported:**
- "The bias resulting from this interaction is greater than the bias associated with each error in isolation" (Conclusion, p. 17). Demonstrated at two ME levels in one calibration; presented as a general finding. Needs the sensitivity analysis in §5 above and, ideally, an analytic argument.
- "Measurement error ... can be just as pernicious as an inaccurate model solution" (p. 4). This is a statement about magnitudes that depends entirely on how large the assumed ME is and how inaccurate the solution is; both are free parameters of the experiment. Please phrase as a conditional statement with the relevant numbers.
- "Imposing that the variance of measurement error is a fixed fraction ... is likely to result in biased estimates of the frequency at which the constraints bind" (p. 17). This is an appealing mechanism but is *never measured*. You can easily compute, for each estimated specification, the model-implied binding frequency at the estimated $\hat\gamma$ and compare to the true 60%, and/or compute the filtered probability that the constraint binds at each $t$ under each filter and compare to the truth (which you know). This would convert a conjecture into evidence and would substantially strengthen the paper. I regard it as the second most valuable addition after the "no-kink" control experiment.
- The practical recommendations in Section 5 (p. 18) are sensible but under-supported by the paper's own evidence. Item 1 (few ME, many particles) is not tested at varying $N$; item 3 (more shocks than observables, no ME) is not implemented at all; item 4 (SMM) is not implemented. The paper would be more useful if at least item 1 were quantified — e.g., a table of bias and coverage across $\{$ME share$\} \times \{N\}$ showing the frontier.

---

## 8. Robustness, Alternative Explanations, External Validity

- **Alternative explanation to rule out.** Could the upward bias in $\hat\gamma$ under assumed ME be driven simply by the *variance* mismatch (observed consumption variance exceeds model variance once ME is subtracted incorrectly) rather than by skewness/kink location? A simple decomposition: compare the ME-based likelihood to a likelihood computed on data *artificially* rescaled so that variances match, or examine whether a model without the constraint but with a nonlinear (but unkinked) policy exhibits the same bias. As noted above, the smooth-policy control experiment would go a long way.
- **External validity.** The paper is honest that "results are certainly conditional on this particular example" (p. 2). But the practical target is medium-scale ZLB models with many observables, many shocks, and multi-dimensional states — where relative magnitudes could differ substantially (more observables help identify regimes; higher-dimensional states worsen PF performance). Some discussion of which direction each of these forces pushes would improve the paper's usefulness.
- **The choice of $\gamma$ as the object of interest.** $\gamma$ is unusual in that it is the parameter that determines whether the Euler equation matters at all; hence the dramatic non-identification result in Figure 6. Results for a parameter that enters both regimes symmetrically (e.g., $m$, or $\beta$) would be a valuable complement and would tell readers whether the problem is generic or specific to parameters that are "switched off" in one regime. Estimating $m$ seems especially natural given the paper's claim about biased inference on binding frequency.

---

## 9. Clarity, Organization, Presentation

The paper is clearly written and pleasant to read; the layered structure of Figure 3 (solution error across columns, ME down rows) is an effective design. Specific suggestions:

1. **Abstract** is too terse — two sentences of setup and one of findings. Add the headline quantitative results (bias in $\hat\gamma$, coverage collapse from 88% to near zero) and the super-additivity finding.
2. **Introduction** is long relative to the paper (pp. 2–5 of an 18-page paper) and spends much of its length on literature and on justifying the choice of filters. Consider compressing the survey material and moving the "practical options" preview forward.
3. **Equation numbering.** The Euler equation is equation (9) on p. 10, but Appendix A.1.1 refers to "the Euler equation for consumption of Equation (10)." Fix.
4. **Figure 3** axes: the likelihood scale 180–280 log points is the same in all panels, which is good for comparability, but the flattening claim (p. 15: "the likelihood changes about 40 log points" vs. "only 2 log points") is hard to verify visually. Add a companion figure plotting each likelihood *normalized to its own maximum* so curvature is directly comparable, or report the implied Hessian/standard errors.
5. **Figure A.2** (sampling distributions of the mode) is referenced in the main text (footnote 20) and is arguably more informative than parts of Table 1; consider promoting it. Its note is also copied from Figure 3 and mentions "vertical lines in each panel denote the peaks of the likelihood contours," which appears not to apply.
6. **Figure 5 note** says the IF "incorrectly excludes measurement error," and the panel legends read "Minimal/Some Solution Error, No Measurement Error" — but the DGP in that figure *has* 5% ME. The titles are confusing; relabel to indicate what is assumed by the filter vs. what is in the DGP.
7. **Figure 4** would be more informative if it also plotted the *distribution* of consumption implied by each $\gamma$ (highlighting the skewness channel), since that is what the likelihood actually responds to.
8. **Table 1** would benefit from an additional column reporting the model-implied binding frequency at the mean estimate, and from Monte Carlo standard errors.
9. **Typos/minor.** "Occbin" vs. "OccBin" vs. "OCC" used inconsistently across figures and text; `"”VFI"` stray quotation marks in notes to Figures 1 and 6; "conjuction" (p. 16); footnote 3's description of the IF ("a transformation of the probability density function chosen for the innovations") could cite the Jacobian formula (A.2.1, eq. 12) directly. The acknowledgments thank "Arthur Lewbel" — presumably Arthur Lewbel or Arthur Turrell; please verify.
10. **Appendix A.2.2, eq. (20):** the exponent and normalization use $\sigma_e$ while the text defines $\sigma_\zeta$; harmonize notation. Also, the sentence "This increases the variance of $p(y_t|s_t^{(i)})$ across particles and there also that of the weights" is garbled.

---

## 10. Summary of Principal Requests

**Essential:**
1. A control experiment with a smooth (non-kinked) policy function to establish that the bias is specific to the OBC/kink, not to nonlinearity in general.
2. Disentangle misspecification bias from particle-filter Monte Carlo error (e.g., high-precision quadrature evaluation of the misspecified likelihood in this low-dimensional model), and report PF accuracy diagnostics.
3. Estimate $\Omega$ (or $\sigma_\zeta$) rather than fixing it, and report whether the bias survives. This determines whether the recommendation is "use small ME" or "estimate ME."
4. Extend the joint estimation of $\gamma,\rho,\sigma$ (Appendix A.3) to all Monte Carlo samples and report it in the main text, since it materially attenuates the headline bias.
5. Quantify the claim about biased inference on the binding frequency — compute model-implied binding frequencies at the estimates and/or filtered regime probabilities.

**Important:**
6. Sensitivity of results to binding frequency, $\sigma$, $\rho$; and to a second observable.
7. MCMC diagnostics; Monte Carlo standard errors in Table 1; evidence that the $[0,4.5]$ prior support is not binding.
8. Equalize initial-condition treatment across IF and PF; document Jacobian accuracy at the kink.
9. Sharpen or formalize the mechanism generating super-additivity.
10. Report results for a parameter other than $\gamma$ (e.g., $m$).

**Minor:** the presentation items in §9.

---

I want to close by emphasizing that I find the core message valuable and the execution competent. The paper identifies a real and under-appreciated hazard in a fast-growing empirical literature, and the coverage numbers in Table 1 are the kind of result that should change practice. With the additional experiments above — particularly the smooth-policy control, the estimated-$\Omega$ case, and the binding-frequency diagnostic — the paper would move from a suggestive cautionary tale to a convincing and well-identified methodological contribution.