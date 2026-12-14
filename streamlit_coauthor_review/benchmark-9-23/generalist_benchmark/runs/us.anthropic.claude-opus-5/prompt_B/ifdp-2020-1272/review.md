# Referee Report

**Manuscript:** "Piecewise-Linear Approximations and Filtering for DSGE Models with Occasionally Binding Constraints"
**Authors:** Aruoba, Cuba-Borda, Higa-Flores, Schorfheide, Villalvazo
**IFDP No. 1272, February 2020**

---

## 1. Summary

The paper makes a methodological contribution to the solution and likelihood-based estimation of DSGE models with a single occasionally binding constraint (OBC), with the ZLB as the running example.

Two components:

**(i) Solution method ("PLC").** The authors posit that agents' decision rules are *piecewise-linear and continuous* in the state vector, with a single kink located at the locus in the state space where the constraint just binds. Sections 3.1–3.2 show that the continuity requirement plus consistency with the (linear) constraint function $h(\cdot)$ reduce the free parameters from $2nk + (n-1)$ to $k(n+1)$ — i.e., the coefficients of the non-binding-regime rule plus the loading on the "trigger" state $x_1$ in the binding regime (eq. 23–25). Section 3.4 shows the resulting solution can be written as a two-regime VAR in which the regime is determined endogenously by whether a *rotated* shock innovation $\eta_{1,t}$ falls below a state-dependent threshold $\zeta(s_{t-1})$ (eq. 30). Free coefficients are chosen by minimizing the sum of squared Euler/pricing equation residuals on a sparse Smolyak grid (Section 4).

**(ii) Conditionally optimal particle filter (COPF).** Because the state transition is piecewise-linear and the measurement equation is linear (eq. 32), Proposition 1 shows that the conditionally optimal proposal $p(s_t \mid y_t, s_{t-1})$ is a *two-component mixture of truncated Gaussians*, from which one can sample directly. The mixture weight $\lambda^j_t$ is the ex post probability that the constraint binds for particle $j$, and the incremental weight $\tilde\omega^j_t = D^j_t(n) + D^j_t(b) = p(y_t \mid s^j_{t-1})$, which is independent of the mutation draw — the defining property of conditional optimality. The paper also handles the special case in which the interest rate observation reveals the regime exactly (eq. 50), and shows the filter degenerates gracefully to an inversion filter as measurement error variance $\varsigma \to 0$.

**Findings.** In Monte Carlo (Section 6), the COPF with $M=250$ delivers log-likelihood approximations with much lower dispersion than a BSPF with $M=1{,}000$, and the advantage *grows* as $\varsigma$ falls (Figures 1–2). Embedded in an RWMH sampler, the COPF ($M=150$) raises the acceptance rate from 4% to 30%, reduces autocorrelation at lag 100 from ~0.9 to ~0.2, and shortens run time (Figure 3). In the empirical application (Section 7), the model is estimated on 1984:Q1–2018:Q4 U.S. data in 13.5 hours on a single core. The ex post ARRA government-spending multiplier is ≈0.8, versus ≈0.65 away from the ZLB; a counterfactual exercise concludes the Fed had little room to add stimulus over and above the rule.

---

## 2. Overall Assessment

This is a well-executed, useful paper by authors with deep expertise in this literature. The central insight — that the piecewise-*linear* structure of the decision rules delivers a *closed-form, directly samplable* conditionally optimal proposal — is genuinely clever and, as far as I can tell, new. Proposition 1 and Appendix B are correct and clearly derived. The demonstration that a nonlinear DSGE model with a ZLB can be estimated on a laptop in half a day is a real practical contribution and will be used.

My reservations are of three kinds: (a) the paper does not establish, either theoretically or numerically, how much accuracy is lost by imposing piecewise linearity, which is the *substantive* cost of the method; (b) several important robustness/diagnostic exercises for the filter are missing; and (c) the empirical application is underdeveloped relative to the methodological part and its headline conclusions are not adequately defended. I view (a) as the most serious. The paper is publishable in a good field journal (*JEDC*, *QE*, *Journal of Applied Econometrics*, or possibly *JME*) but requires substantial additional work.

---

## 3. Importance and Originality

The research question — how to make likelihood-based estimation of OBC models tractable — is important and timely. The ZLB episode of 2009–2015 (and now 2020) has made the practical need obvious, and the field currently faces an unpalatable trade-off: global solution + bootstrap PF (Gust et al. 2017; Aruoba, Cuba-Borda and Schorfheide 2018) is accurate but requires clusters; OccBin + inversion filter (Guerrieri–Iacoviello 2017; Atkinson, Richter and Throckmorton 2020) is fast but imposes a square system and has known accuracy problems (Cuba-Borda et al. 2019). The paper occupies a sensible intermediate position.

Originality: the COPF derivation is the paper's most original element and is a clean, non-obvious result. The PLC solution itself is more incremental — it is essentially a restriction on the class of global approximations, motivated ex post by the observation in Aruoba et al. (2018) that Chebyshev solutions "appeared to be almost piecewise-linear" (p. 21). The endogenous regime-switching-VAR representation (eq. 30) is a useful reframing but is close in spirit to Benigno et al. (2016), which the authors cite and distinguish.

---

## 4. The PLC Solution: Main Concerns

### 4.1 No accuracy assessment of the solution itself

**This is my primary concern.** The paper never quantifies the approximation error of the PLC solution. The authors are admirably candid that "there is no sense in which the PLC rules become more accurate asymptotically" (p. 21), and offer a bounded-rationality reinterpretation as a fallback. But candor is not a substitute for measurement. The paper needs:

- **Euler-equation error metrics** on a simulated ergodic distribution, comparing PLC to a high-accuracy global solution (Chebyshev/Smolyak with higher-order terms), reported separately for (i) the interior of the non-binding region, (ii) the neighborhood of the kink, and (iii) deep inside the binding region. The last is where I would most expect PLC to fail: at the ZLB the interest rate is pinned at zero, and the Euler equation forces strong curvature in $\hat c$ and $\hat\pi$ as a function of $\hat d_t$. A linear rule in the binding region seems unlikely to capture this well for large adverse discount-factor shocks.
- **Comparison of simulated moments and, crucially, of the likelihood and posterior** from PLC versus a more accurate global solution on the *same* simulated data. The design of Cuba-Borda et al. (2019) or Atkinson et al. (2020) is the natural template: simulate from an accurate solution, estimate with PLC, and report bias in $\kappa$, $\rho_d$, $\sigma_d$, and the ARRA multiplier. Without this, a reader cannot judge whether the PLC/COPF combination buys speed at the cost of the very biases that Cuba-Borda et al. and Atkinson et al. document for cruder methods.

The paper's own Section 1 (pp. 5–6) reviews exactly this literature and notes that Atkinson et al. find "biases in some key parameters, such as the degree of price rigidities." It is therefore doubly incumbent on the authors to check whether PLC inherits these biases. As it stands, the paper's Monte Carlo (Section 6) simulates data *from the PLC model itself*, so the solution method is correctly specified by construction. This tests the filter, not the solution.

### 4.2 The Monte Carlo is not a test of the solution method

Related to the above but worth stating separately: Section 6 sets $\pi^*=0.5\%$ annualized to generate a 22% ZLB frequency, then filters and estimates using the same PLC solution. Figures 1–3 are therefore informative about COPF vs. BSPF *conditional on the model being right*, and nothing else. The paper should not be read (and the abstract/introduction should not encourage reading it) as validating the solution.

### 4.3 Existence, uniqueness, and the sign of $c(\vartheta)$

Section 3.3 (p. 16) notes that "we check that $c(\vartheta)$ is indeed positive every time we solve the model," and footnote 4 explains the choice of $x_1 = \hat R_{t-1}$. Several issues:

- What happens when $c(\vartheta) \le 0$, or when the solver fails, during the MCMC? Are such draws rejected? If so, the prior is being truncated in a way that is not documented, and the reported posterior is not the posterior of the stated model. Please report the frequency of such events in the empirical run.
- Holden (2019), which the paper cites, is precisely about existence and uniqueness in OBC models. The PLC restriction is a *strong* one — it imposes a single kink and a single linear hyperplane boundary. The authors should discuss: (i) under what conditions the minimized residual is close to zero (i.e., a PLC solution approximately exists); (ii) whether the minimization can have multiple local minima and whether initializing at the log-linear solution reliably finds the "targeted-inflation" branch; (iii) whether the deflationary equilibrium discussed in Aruoba and Schorfheide (2016) can be captured or is ruled out by construction. The paper asserts on p. 10 that it focuses on the targeted-inflation equilibrium, but does not discuss whether the solver could converge elsewhere.
- Relatedly: is the sum-of-squared-residuals minimum ever *large*? The paper never reports the value of the objective function at the optimum. This is the most direct available diagnostic and should be reported (e.g., the distribution across posterior draws of the RMS residual, in units of, say, annualized consumption growth).

### 4.4 Choice of $x_1$ and the geometry of the kink

The method requires designating *one* state as the "trigger" variable $x_1$, with the kink then being a hyperplane $x_1 = \delta' X_2$. Footnote 4 says the choice is natural but that "in principle, one of the other state variables could have been chosen." Two questions: (i) Is the solution invariant to this choice, or does it only look invariant because everything is linear? I believe it is invariant given the PLC restriction, but the paper should say so explicitly and prove it, since otherwise the method appears arbitrary. (ii) The true kink locus in an OBC model is generally *not* a hyperplane once decision rules are nonlinear; imposing linearity of $\ell(X_2)$ is an additional approximation whose cost is not assessed. Please quantify the distance between the PLC hyperplane and the true kink locus from an accurate global solution.

### 4.5 Grid and integration choices

Section 4's grid scaling (10th–90th percentiles, with the lower bound for $\hat R_{t-1}$ set at the ZLB) is sensible but ad hoc. Given that the objective is a *sum* of squared residuals over a fixed grid, the resulting coefficients depend on grid density and extent. Please report sensitivity of (a) the PLC coefficients, (b) the log-likelihood, and (c) key posterior moments to the Smolyak approximation level and the grid bounds. Footnote 5's interpretation of the Smolyak sum as a proxy for integrating residuals against the ergodic distribution is a stretch — the Smolyak weights are interpolation weights, not ergodic probabilities, and the grid is a fixed hypercube rather than the ergodic set. Either defend this more carefully or drop the claim.

---

## 5. The COPF: Assessment

This part of the paper is strong. Proposition 1 and its proof (Appendix B) are correct and transparent. The treatment of the "perfectly observed regime" case (eq. 50 and Appendix B(i)) via a Dirac mass is handled correctly, and the $\varsigma \to 0$ limit analysis (pp. 27–28, Appendix B(ii)) with the four-case taxonomy is illuminating and pedagogically valuable — the observation that Case 4 ($\bar\eta_1(n) \ge \zeta$, $\bar\eta_1(b) < \zeta$) implies the data are inconsistent with $s^j_{t-1}$, and that the likelihood may be driven to zero, is exactly the kind of insight practitioners need.

Some concerns:

### 5.1 Particle degeneracy diagnostics are absent

Conditional optimality minimizes the variance of $\tilde w^j_t$ *given* $\{s^j_{t-1}\}$; it does not prevent degeneracy across $j$, because $p(y_t \mid s^j_{t-1})$ can still vary enormously across particles — particularly in a model where some particles are on the "wrong side" of the ZLB and cannot rationalize $y_t$ at all (the Case-4 scenario). With $M=150$ and $\varsigma = 0.001$ in the empirical application, this seems a real risk. Please report:
- Effective sample size (ESS) / inverse-ESS over the sample, especially at 2008:Q4–2009:Q1 and 2015:Q4 (entry/exit from the ZLB).
- The fraction of particles falling into "Case 4" by date.
- The number of times the likelihood approximation returned zero (or a numerically negligible value) during the MCMC.

Given that the ZLB regime is *observed* in the application, entry and exit dates are the natural stress points, and the reader deserves to see the filter's behavior there.

### 5.2 $M = 150$ with $\varsigma = 0.001$ is aggressive and undefended

In the Monte Carlo, $\varsigma$ is 0.2, 0.1, and 0.05. In the empirical application it jumps to 0.001 (Table 2 notes) — two orders of magnitude smaller than anything in Section 6 — while $M$ falls to 150. Figure 2 shows COPF accuracy *improves* as $\varsigma$ falls, which is reassuring, but 0.001 is far outside the range examined. Please extend Figure 2 to $\varsigma = 0.001$ and report the standard deviation of $\ln \hat p(Y\mid\theta)$ at the posterior mode and at draws in the tails, under the empirical specification. Also report an $M$-sensitivity exercise (e.g., $M = 150, 500, 2000$) showing posterior means/HPDs are stable.

Relatedly: the measurement errors are essentially zero, so they are no longer "capturing the discrepancy between model and data" (p. 29) in any economically meaningful sense — they are a numerical device. The paper should say so plainly, and should discuss what happens when the model genuinely cannot fit an observation (e.g., the 2020 collapse, or the 2008:Q4 quarter). Also: the scale of $\Sigma_u$ itself is never reported. Is it a fraction of the sample variance of each series? Please state $\Sigma_u$ explicitly.

### 5.3 Unbiasedness and PMCMC validity

Page 33 asserts "particle filter approximations of likelihood functions are unbiased," citing Andrieu, Doucet and Holenstein (2010). This is correct for the standard generic PF, but the paper should verify it explicitly for the *perfectly-observed-regime* variant with the Dirac mass (eq. 50 and Appendix B(i)), where the target density involves a singular component. The PMCMC validity argument rests entirely on unbiasedness, and the singular case is not covered by the textbook result. Please provide an argument (or a numerical check: does the mean of $\hat p(Y\mid\theta)$ across independent filter runs converge to a benchmark, e.g., a very-large-$M$ run?).

### 5.4 Comparison set is too narrow

The BSPF is acknowledged as a "naive" benchmark (p. 3, p. 29). The relevant comparisons for a reader deciding what to use are:
- An **auxiliary/tempered PF** or a PF with a partially-adapted proposal (e.g., Herbst–Schorfheide's tempered PF) — a fairer intermediate benchmark.
- The **inversion filter** (Guerrieri–Iacoviello / Atkinson et al.), which is the actual competitor in applied work and which the paper's own $\varsigma\to0$ analysis shows is a limiting case of COPF. In the empirical application $n_y = n_\epsilon = 4$, so the inversion filter is directly applicable. How do estimates and run time compare? This comparison is essentially free and would substantially strengthen the paper.
- A **Kalman-filter-based** benchmark on the linearized model is reported in footnote 8 but only in words. Please put it in a table.

### 5.5 Presentation issues in Section 5

- Eq. (48): the truncation is written as multiplying the density by an indicator, which is a kernel, not a normalized density. Please write it as a properly normalized truncated normal (the proof does this correctly; the statement of the Proposition does not).
- Step 2 of Proposition 1: "$\tilde s^j_t = \Phi_0(n) + \Phi_1(n)s^j_{t-1} + \eta^j_t$" — the $\Phi_\eta(n)$ matrix is missing. Same in the $b$ branch. Please correct.
- Eq. (39)/(45): the notation switches between $\tilde w^j_t$ and $\tilde\omega^j_t$. Unify.
- Section 5.2, "This can lead to a large variance of the incremental weights $\tilde\omega^j_t$" — again $\tilde w$ vs. $\tilde\omega$.
- Proposition 1 statement: "$\eta_{1,t}$ is a scalar" should be stated as an assumption on the *ordering/rotation*, which is constructed in Section 3.4; a cross-reference would help.
- The claim "It can be shown that conditional on $\{s^j_{t-1}\}$ the proposal density $g^*_t$ minimizes the variance" (p. 24) should cite Doucet–Johansen (2011) or similar.

---

## 6. Empirical Application

### 6.1 Data and measurement

- **The consumption–output ratio measurement (eq. 34) is problematic.** "Consumption" is defined as $Y - G$ and therefore *includes investment and net exports* (p. 36). The model has no investment. So the fourth observable is really "one minus the government share," which the authors then treat as directly observing $\hat g_t$ — i.e., the government spending process is observed *without error up to $\sigma_{u,c}$* and $\rho_g$, $\sigma_g$ are estimated essentially from a univariate AR(1) on the detrended government share. This is defensible as a device, but it means (i) the estimate $\hat\rho_g = 0.982$ (near unit root, Table 2) is doing a great deal of work in the multiplier calculation, and (ii) the linear detrending of $100\log(1-G/Y)$ over 1984–2018 is a strong assumption whose sensitivity is never checked. Please report results with (a) a different detrending (e.g., no detrending plus a deterministic trend in $g^*$; or one-sided HP), and (b) $\rho_g$ fixed at a lower value.
- **The ZLB treatment**: setting $R^o_t = 0$ exactly for 2009:Q1–2015:Q4 (p. 36) discards the fact that the effective FFR was 12–20bp for much of that period, and — more importantly — that the *steady-state* level $400\log R^*$ is estimated from the same data. Since the b-regime imposes $R_t = 0$ exactly, the model must attribute the entire 2009–2015 episode to a binding constraint rather than to a low but positive rate. This is standard but the interaction with the estimated $r$ (=0.64 annualized, quite low) should be discussed.
- **The exit from the ZLB (2015:Q4/2016:Q1)** is a sharp transition. How does the filter handle it? Please show filtered states and ESS around that date.

### 6.2 Fiscal policy analysis

The ARRA exercise is interesting but underdeveloped and several of its conclusions are not adequately supported.

- **The counterfactual is not internally consistent as an ex ante object.** Eq. (51) subtracts $\rho_g^{t-T^*}\delta^{ARRA}$ from the *filtered* $\hat g_{t|t}$. But agents' decision rules, by construction, embed expectations about the whole future path of $g$. Subtracting a deterministic decay path from filtered $\hat g$ and re-simulating the decision rules is *one* way to construct a counterfactual, but it presumes that the ARRA innovation was (a) a one-time surprise in 2009:Q2 and (b) perceived as decaying at $\rho_g$. Both are strong. Given that $\hat\rho_g = 0.982$, the "temporary" ARRA shock is essentially permanent in the model, which is at odds with the actual ARRA (an explicitly temporary program whose disbursements, per Table A-2, are largely exhausted by 2011). Figure A-1's fit of the ARRA disbursement profile to a $\rho_g$-decay path is, frankly, not close — the data fall while the simulated path stays roughly flat. This mismatch should be acknowledged and its consequences for the multiplier explored (e.g., by feeding in the actual disbursement sequence as a sequence of innovations rather than a single impulse).
- **Anticipation.** ARRA was debated publicly for months before February 2009 and disbursed over years. Treating it as an unanticipated one-period innovation in 2009:Q2 with no news component almost certainly understates the multiplier's dependence on expected duration — a point emphasized in the very literature the paper cites (Hills and Nakata 2018 on policy inertia; Christiano–Eichenbaum–Rebelo on expected ZLB duration).
- **The multiplier is defined in levels of $Y$ and $G$ (dollar-for-dollar) but the model is detrended.** Eq. for $\mu_H$ uses $Y^o$ and $G^C$; but $A_t$ differs across intervention and counterfactual paths only through $z_t$, which is held fixed, so this should be fine. Please state explicitly how $Y$ levels are reconstructed (the text says "$IRF(x_t\mid\cdot) = \ln x^I_t - \ln x_t$" in Algorithm 2, eq. A.13, which is in logs, not levels — the mapping to the dollar-for-dollar $\mu_H$ needs to be spelled out).
- **No uncertainty bands.** All multipliers (Table 3) and counterfactuals (Figure 4) are reported at the MAP estimate. Given a full posterior sample, there is no excuse for not reporting posterior distributions of $\mu_1, \mu_4, \mu_8$. The differences in Table 3 (0.79/0.76/0.73 vs. 0.76/0.81/0.86) are small enough that they are almost certainly not distinguishable from zero, which undercuts the interpretive discussion on pp. 40–41.
- **The "0.65 away from the ZLB" number** (p. 40) is stated without any description of how it was computed — what state was conditioned on? Was it an unconditional average, a steady-state-initialized impulse response? Please document it and put it in Table 3 with bands. As written, the paper's conclusion that "the presence of the ZLB only generates a modest increase in the multiplier" rests on an undocumented comparison.
- **The headline claim about monetary policy** — "there was very little room for the Federal Reserve to stimulate the economy with conventional monetary policy over and above what the policy rule implied" (p. 6) — is an interesting result but follows mechanically from the filtered $\hat\epsilon_{R,t}$ being small in absolute value relative to the (large negative) $R^*_t$ implied by the discount-factor shock. Since the model has no unconventional policy, no term premia, and no forward guidance, the negative filtered $\epsilon_{R,t}$ is a residual absorbing all of QE/forward guidance (as the authors themselves note on p. 40). It is therefore not clear what "conventional" vs. "unconventional" means in this model, and I would substantially soften this claim. At minimum, report the counterfactual $R^*_t$ path (the "shadow rate") so readers can judge.
- **Fiscal financing.** The model has lump-sum taxes and passive fiscal policy, no distortionary taxation, no rule-of-thumb consumers, and separable preferences (acknowledged on p. 6). A multiplier of 0.8 in such a model is essentially a statement about the intertemporal substitution and Phillips-curve parameters. Please be explicit that this is a "wealth-effect-only" multiplier and that the ZLB amplification channel is muted by the estimated $\kappa=0.12$ and $\rho_R=0.82$.
- **Table 2 vs. Table 1.** $\sigma_d$ posterior mean is 0.0270 with MAP 0.0361 and HPD [0.0170, 0.0370] — the MAP sits essentially at the upper HPD boundary, and the prior 90% HPD was [0.005, 0.020], i.e., the posterior is entirely outside the prior HPD. Similarly $\rho_d$ posterior mean 0.95, MAP 0.97, HPD [0.93,0.97] with MAP at the boundary. These patterns suggest either a very asymmetric/multimodal posterior or an MCMC that has not mixed well in the $(\rho_d,\sigma_d)$ block. Please report trace plots, multiple chains with dispersed starts, and a convergence diagnostic. The near-boundary MAP for two parameters is a red flag, especially since these are exactly the parameters driving the ZLB episode and hence the multiplier.
- $\hat\rho_g = 0.982$ with HPD upper bound 0.997 is also nearly non-stationary; since the multiplier calculation uses $\rho_g$ directly in eq. (51), this matters.

---

## 7. Robustness, Alternative Explanations, External Validity

- **Scalability.** The paper repeatedly claims the method "offers scalability even without multicore processing" (p. 6). But the number of free PLC coefficients is $k(n+1)$ and the residual minimization is over a Smolyak grid whose size grows with $n$; the COPF requires inverting $\varsigma I + \Phi_\eta' A' \Sigma_u^{-1} A \Phi_\eta$ per particle per period. No scaling experiment is provided. Please demonstrate on a medium-scale model (e.g., Smets–Wouters with a ZLB) or at minimum report how solution time and filter time scale with $n$, $k$, and $n_\eta$ in a controlled experiment. Without this, the scalability claim is unsupported.
- **Multiple constraints.** Section 3 explicitly restricts to "a single occasionally binding constraint" (p. 11). Many applications of interest (ZLB + collateral constraint; ZLB + irreversible investment) have two. With two constraints there are four regimes and the mixture in Proposition 1 has four components with two-dimensional truncation regions. Is direct sampling still feasible? A paragraph on the extension (or an honest statement that it is not straightforward) would help readers assess scope.
- **Sensitivity to fixed parameters.** $\psi_1 = 2.60$ and $\psi_2 = 0.98$ are fixed at Aruoba–Schorfheide (2016) values. Both enter $c(\vartheta)$ and hence the kink geometry, and both strongly affect the ZLB multiplier. Fixing them is convenient but the multiplier results should be reported under alternative values (e.g., $\psi_1 = 1.5$). Similarly $\eta = 0.72$ and $\nu = 0.1$.
- **ESS/likelihood behavior out of sample.** Extending the sample to 2020–2021 would be a natural stress test of the method (a second ZLB episode plus extreme outliers) and, given that the paper is from 2020, a revision should at least discuss it.

---

## 8. Clarity, Organization, Presentation

Generally well written and well organized. The generic-then-specific structure of Section 3 works. Specific items:

1. **Section 3 notation is heavy and occasionally inconsistent.** Eq. (22) is repeated verbatim as eq. (27). The function $g(X_2)$ appears immediately above eq. (22) ("the condition $h[g(X_2), X_2, \ldots]$") where $\ell(X_2)$ is meant, and $g$ is also used for the government spending shock and for the PLC approximating function $g(X;\vartheta)$ in Section 4 and for the proposal density $g_t(\cdot)$ in Section 5. Please introduce distinct symbols.
2. $a(\vartheta)$/$B(\vartheta)$ vs. $c(\vartheta)$/$D(\vartheta)$ (eqs. 24–26) are the *same* objects. Eq. (24) also mixes $B'(\vartheta)$ in the display with "$b(\vartheta)$" in the following text. Consolidate to a single pair of symbols.
3. On p. 13, "Counting all unknowns and restrictions, we have $k(n+1)$ degrees of freedom" — footnote 3's arithmetic gives $2nk + n - 1 - (k+1)(n-1) = kn + k + \ldots$; please verify and display the algebra, since this count is central.
4. Section 3.3: "$\gamma_2' = [\log(r_*\pi_*), -(1-\rho)\psi_2, (1-\rho)\psi_2, 0, 0]$" has 5 elements but $X_2$ has 6 ($1, \hat y_{t-1}, \hat z_t, \hat d_t, \hat g_t, e_{R,t}$). Also $\gamma_y' = [(1-\rho)\psi_1, (1-\rho)\psi_2]$ but the ordering of $y=(\hat y,\hat\pi)$ was given as $\hat y$ first, so the loadings appear swapped. Please check. Likewise, $e_{R,t}$ appears in $X_2$ and in eq. (29) without $\sigma_R$, whereas eq. (15)–(16) define $e_{R,t}=\sigma_R\epsilon_{R,t}$; a consistency pass is needed.
5. Eq. (18) writes $h = \gamma_1 x_1 + \gamma_2'X_2 + \gamma_y'y$ and eq. (26) uses $\sum_i \gamma_y^i(\cdot)$; fine, but eq. (29) has $\hat R_{t-1}$ with coefficient $\rho$ while $\gamma_1=\rho$ — consistent, but the sign convention ($h>0 \Leftrightarrow$ slack) should be restated at eq. (29).
6. "We can then compares the initial guess" (p. 1) — typo. "targed-inflation" (p. 10) — typo. "Rather than providing detailed algebraic expressions ... we will provide an outline" (p. 16) — please provide the explicit $\Phi$ matrices in the appendix; they are needed for replication.
7. Figure 1 and Figure 2 axes/legends: in Figure 2 the text says "the standard deviation of the log-likelihood approximation of the COPF is around 1 whereas the standard deviation for the COPF ranges from 3 to 5" (p. 33) — the second "COPF" should be "BSPF."
8. Figure 3 caption reports COPF run time 7:39:20 and BSPF 10:10:27, but the text (p. 33) says 7.7 and 10.2 hours; consistent, fine. However the text also reports the empirical COPF run as 13.5 hours with $N=55{,}000$ (Table 2 note says "drop first 10%", text on p. 37 says "discarding the first 5,000"). 10% of 55,000 is 5,500. Please reconcile.
9. Table 2 note: "$\varsigma = 0.001$" vs. Section 6's values; flag the difference in the text.
10. Figure 4 has eight panels but the caption describes rows generically; please label each panel (variable name, units) and state which are levels vs. growth rates.
11. Appendix A: the steady-state expression for $c_*$ has unbalanced parentheses and an exponent $1/(\tau+1/\eta)$ applied ambiguously. Please typeset carefully.
12. Appendix B: "we consider to special cases" — typo. Eq. (A.10) is missing a closing brace on the indicator.
13. The abstract and introduction should state the paper's key *limitation* (no asymptotic accuracy guarantee) alongside its strengths, since the authors acknowledge it on p. 21.

---

## 9. Summary of Principal Requests

**Essential:**
1. Quantify PLC approximation error against a high-accuracy global solution: Euler errors by region of the state space; simulated moments; and a misspecification Monte Carlo in which data are generated from the accurate solution and estimated with PLC/COPF (report parameter bias and multiplier bias).
2. Report filter diagnostics for the empirical application: ESS over time, Case-4 frequency, likelihood-variance at $\varsigma=0.001$, and $M$-sensitivity of posterior moments.
3. Report MCMC convergence diagnostics; investigate the near-boundary MAP estimates of $\rho_d$ and $\sigma_d$.
4. Add posterior uncertainty bands to all multipliers and counterfactuals; document how the "0.65 non-ZLB multiplier" is computed.
5. Compare against the inversion filter (feasible here since $n_y=n_\epsilon$) and at least one non-naive PF, not just the BSPF.
6. Verify the unbiasedness/PMCMC-validity argument for the perfectly-observed-regime variant with the Dirac component.

**Important:**
7. Discuss existence/uniqueness of the PLC solution; report the residual objective at the optimum; document handling of $c(\vartheta)\le 0$ and solver failures during MCMC.
8. Establish (or discuss) invariance to the choice of the trigger state $x_1$; assess the cost of imposing a linear kink locus.
9. Grid and integration robustness (Smolyak level, bounds, monomial vs. Gauss-Hermite).
10. Revisit the ARRA counterfactual: use the actual disbursement sequence; discuss anticipation; reconcile Figure A-1's poor fit; soften the monetary-policy-room claim.
11. Sensitivity to fixed parameters ($\psi_1,\psi_2,\eta,\nu$) and to the consumption-ratio detrending.
12. Provide a scalability experiment or drop/qualify the scalability claim; add a paragraph on multiple constraints.

**Minor:** the notation, typo, and cross-reference items in Section 8 above; publish the explicit $\Phi(\cdot)$ matrices.

---

## 10. Recommendation

**Major revision.** The COPF result is a genuine and useful contribution, the exposition is largely clear, and the demonstration of single-core feasibility is valuable. But the paper currently asks readers to adopt a solution method whose accuracy cost is never measured, and it draws substantive fiscal-policy conclusions without uncertainty quantification or sensitivity analysis. Both are fixable with existing tools and the authors' own posterior sample. With items 1–6 addressed, I would expect to recommend acceptance.