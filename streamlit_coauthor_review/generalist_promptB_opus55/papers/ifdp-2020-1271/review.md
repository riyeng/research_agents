# Referee Report

**Manuscript:** "The Elusive Gains from Nationally-Oriented Monetary Policy" (Bodenstein, Corsetti, and Guerrieri, IFDP 1271, February 2020)

---

## 1. Summary

The paper revisits the consensus, associated with Obstfeld and Rogoff (2002) and related work, that gains from international monetary cooperation are negligible. It uses a two-country, two-good New Keynesian model with Calvo prices and wages and producer-currency pricing in the baseline. It considers several financial market structures:

- incomplete markets with two nominal bonds held in fixed proportions (η = 0.5, "symmetric");
- incomplete markets with a single home-currency bond (η = 0, "asymmetric");
- complete markets;
- financial autarky.

Monetary authorities choose domestic PPI inflation either cooperatively (Ramsey, equal weights) or as players in an open-loop Nash game.

The methodological departure is to evaluate welfare **conditionally** on states drawn from the cooperative equilibrium's ergodic distribution, rather than at the deterministic steady state. The procedure:

- Simulate 250 quarters under cooperation and take the terminal state as a "transition point."
- Compare continued cooperation with a switch to Nash from period 251.
- Repeat 1,000 times.

**Main findings:**

1. Under incomplete markets, the gains from cooperation are essentially a quadratic function of the NFA position (R² = 0.99). They are negligible near zero NFA but can exceed the Lucas cost of business cycles by a multiple when |NFA| is large or the trade elasticity is far from one (Figures 2–3).
2. In a two-stage game where countries first choose their objective (global or national welfare), "deviate" is a dominant strategy at every transition point (Figure 4, Table 2). The authors interpret this as cooperation being "most fragile when most valuable."
3. Most of the gains are Pareto-efficiency gains rather than redistribution (Figure 5).
4. Flexible inflation targeting with heavy output-gap weight nearly replicates cooperation (3 bp loss), but is also dominated by deviation (Figure 6).
5. Gains are larger with a single-currency portfolio, with LCP/DCP, and with valuation (discount-factor) shocks.
6. Under complete markets and autarky, gains depend on home and foreign real wages rather than NFA (Figure 10, Section 6).

The question matters and the conditional-welfare idea is worthwhile. As currently executed, however, I have serious concerns about:

- whether the experiment isolates gains from *cooperation* rather than gains from *re-optimization*;
- the extent to which the headline magnitudes are driven by arbitrary, non-empirically-disciplined features (the bond-cost parameter, the simulation horizon, the solution method, and the welfare metric);
- the economic content of the two-stage game.

These are detailed below.

---

## 2. Overall Assessment

**Strengths**

- The paper addresses a long-standing question with policy relevance, especially given recent debates about spillovers and "currency wars."
- The core insight is sensible and potentially important: gains from cooperation are state-dependent, and steady-state evaluation can systematically understate them. It is natural in a model where incomplete markets generate persistent wealth asymmetries.
- The paper nests several financial structures and pricing paradigms in a single framework. The finding that the relevant state variable changes with market structure (NFA vs. real wages) is interesting.
- The Pareto-frontier exercise (Section 4.3) is a welcome attempt to separate efficiency from redistribution, which equal-weight comparisons at asymmetric states cannot do.
- The inflation-targeting exercise (Section 4.4) connects the theory to how central banks actually operate.

**Main weaknesses**

- The conditional experiment conflates abandoning cooperation with abandoning prior commitments.
- The magnitudes rest on a near-unit-root NFA process whose dispersion is governed by an arbitrary parameter and a finite burn-in.
- The welfare metric appears to inflate the global gain by a factor of 1/ω = 2 relative to standard practice.
- Several empirical regularities claimed as findings (the R² of 0.99) are close to mechanical under a second-order solution.
- The two-stage game is close to a prisoner's dilemma by construction and does not speak to sustainability of cooperation.
- The claim of "empirically relevant" conditions is asserted but not established.

My recommendation is a **major revision**.

---

## 3. Major Comments

### 3.1 What exactly is being compared at the transition point? (Time-inconsistency vs. non-cooperation)

This is the most important issue. Under cooperation, the Ramsey plan from t = 0 carries Lagrange multipliers on forward-looking constraints (Phillips curves, Euler equations, bond pricing). At t = 251 the paper compares two paths:

- **(a)** continuation of this plan, presumably honoring past promises, with
- **(b)** an open-loop Nash game that, as far as I can tell, starts "fresh" at t = 251 with zero multipliers on the players' own forward-looking constraints.

If so, the Nash players can exploit the predetermined state, i.e., the classic "time-0" incentive for surprise inflation or deflation. The language of the paper is consistent with this: "unanticipated deflation and an exchange rate appreciation" (p. 4), and "surprise devaluation of the stock of nominal debt" (p. 26).

The measured "gains from cooperation" and "incentives to deviate" therefore conflate two distinct things:

1. internalizing cross-border spillovers;
2. reneging on past commitments and re-optimizing given inherited expectations.

The second has nothing to do with international cooperation per se; a cooperative planner allowed to re-optimize at t = 251 would face similar temptations.

I ask the authors to:

- **(i)** State precisely how the multipliers are initialized at t = 251 under each regime and for each cell of the two-stage game. In particular, when one country "cooperates" and the other "deviates," does the cooperating country continue its old plan or solve a fresh problem with a global objective?
- **(ii)** Report the welfare of a **cooperative re-optimization** at t = 251 (fresh Ramsey with ω = 0.5). The clean measure of gains from cooperation is fresh cooperative vs. fresh Nash, or timeless-perspective cooperative vs. timeless-perspective Nash.
- **(iii)** Decompose the reported gains into a "re-optimization" component and a "non-cooperation" component.

Without this, the central quantitative claims cannot be interpreted.

### 3.2 The magnitudes rest on the dispersion of a near-unit-root NFA process

Figure 2 and the R² = 0.99 regression imply that the mean gain is approximately *a* · E[NFA²] = *a* · Var(NFA), with *a* depending on the trade elasticity. The headline result ("multiple times the cost of business cycles") is therefore governed by the ergodic variance of NFA. That variance is pinned down by two arbitrary choices.

- **Bond adjustment cost.** The bond cost parameter φ_b = 10⁻⁴ (Table 1) is introduced only "to ensure stationarity" (p. 8). With such a small value, the NFA root is very close to one, and Var(NFA) is roughly inversely proportional to the strength of mean reversion. The paper's main quantitative result is thus close to an inverse function of a parameter with no economic content.
- **Simulation horizon.** With a near-unit root, 250 quarters drawn from the deterministic steady state is unlikely to approximate the true ergodic distribution. The distribution in Figure 2 is better described as the distribution of NFA after 62.5 years starting from zero.

I request the following:

- **(a)** Report the largest eigenvalue / half-life of NFA under cooperation.
- **(b)** Show how the mean and 5/95 percentiles of gains change with φ_b (e.g., 10⁻⁵, 10⁻³, 10⁻²) and with the burn-in length (500, 1,000, 5,000 periods).
- **(c)** Discipline φ_b, σ_z, and cross-country shock correlation with data. Examples: persistence and volatility of NFA/GDP or trade-balance/GDP among large advanced economies, and real exchange rate volatility.

The abstract's claim of "empirically-relevant dynamic developments" requires this. The ergodic NFA range of ±80% of annual output for two equal-sized blocks driven only by uncorrelated TFP shocks (σ_z = 0.015, ρ_z = 0.95) seems large relative to bilateral positions among major economies. With η = 0, Figure 9 shows ±150%.

### 3.3 Accuracy of second-order approximations far from the steady state, and the "R² = 0.99" findings

**The R² findings are close to mechanical.** Under a second-order perturbation, conditional welfare in each regime is by construction a quadratic function of the state vector. The welfare difference is therefore also quadratic in states. A regression of the gains on NFA and NFA² (Section 4.1), or on real wages and their squares (Sections 6.1–6.2), having R² ≈ 0.99 is thus largely a property of the solution method.

The informative part is *which* state variable dominates the quadratic form, not that the fit is near-perfect. The text currently presents the R² as evidence that "other endogenous variables … have no meaningful role." I suggest:

- reporting the quadratic form of the welfare difference directly (the relevant Hessian blocks);
- doing a variance decomposition of the gains across states;
- toning down the interpretation of R².

**Accuracy is a separate concern.** It is unclear whether a second-order approximation around a zero-NFA symmetric steady state is accurate at NFA of 50–150% of output. Ramsey problems under incomplete markets are known to be delicate here. Please provide accuracy checks, for example:

- Euler-equation errors at representative transition points;
- comparison with a third-order solution;
- comparison with a solution re-centered around an asymmetric point.

### 3.4 The welfare metric appears to double the global gain

Appendix B defines τ as a subsidy given only to country 1's consumption that equalizes *global* welfare. This gives τ = exp[(1−β)/ω · ΔW] − 1.

A more standard metric gives the same proportional subsidy to households in both countries. With log utility, this yields τ = exp[(1−β)ΔW] − 1, which with ω = 0.5 is roughly half the reported number. Footnote 15 confirms that the reported τ ≈ −(τ₁ + τ₂), i.e., the *sum* rather than the average of country-specific losses.

How is the cost of business cycles (Section 3.2.2) normalized? If it is a per-household (both-country) measure, the comparison "multiple times the cost of business cycles" is overstated by a factor of two. Please:

- use a symmetric metric throughout, or clearly justify the asymmetric one;
- ensure the benchmark is computed in identical units;
- report the numerical value of the business-cycle cost, since Figures 3, 7, and 10 show only a line.

### 3.5 Cost of business cycles as a benchmark

Two issues arise with the benchmark itself.

- **Mismatched conditioning.** The benchmark is computed at the deterministic steady state, while the gains are computed at transition points. A consistent comparison would also report the conditional cost of fluctuations at the same transition points.
- **Small denominator.** With TFP shocks only, efficient subsidies, and optimal policy, the Lucas cost is very small. Being "multiple times" a very small number may still be economically modest. Mean gains in Figure 3 appear to be on the order of tenths of a percent of consumption for most elasticities above one.

Reporting absolute magnitudes alongside the ratio, and comparing with the welfare gap between optimal policy and simple rules, would help readers judge economic significance.

### 3.6 Choice of policy instrument in the open-loop Nash game

It is well known that open-loop Nash equilibria depend on which instrument each player is assumed to set while taking the other's instrument path as given. Candidate instruments include PPI inflation, CPI inflation, the interest rate, the money supply, and the exchange rate.

Following Benigno and Benigno (2006), the paper uses domestic PPI inflation (p. 13). Since the paper's thesis is precisely that Nash outcomes can be far from cooperation, the robustness of this distance to the instrument choice is first-order. Please:

- report results with the nominal interest rate as the instrument;
- clarify which inflation rate is the instrument under LCP and DCP, where domestic and export prices differ.

Relatedly, open-loop Nash with full commitment is only one solution concept. The "currency war" and "retaliation" narrative (Section 3.1) is inherently about feedback. At minimum, the authors should:

- discuss how results might change under feedback (Markov-perfect) Nash or discretion;
- ideally, report one case.

### 3.7 Economic content of the two-stage game and the "fragility" claim

**Dominance is close to built in.** In the first stage, a country chooses whether its policymaker maximizes global or national welfare. Since national welfare is the payoff, "deviate" being dominant is largely expected. The only way it could fail is through strategic delegation effects, à la Rogoff (1985), operating via the other player's best response. The prisoner's-dilemma structure in Table 2 is therefore not very surprising.

**The game does not establish fragility.** The claim that "cooperation is more fragile exactly when it is more advantageous" does not follow from a one-shot game in which deviation is *always* dominant. Fragility is a statement about sustainability, which requires a repeated-game or enforcement framework, comparing:

- the one-period (or one-switch) gain from deviation; with
- the discounted loss from reverting to Nash.

If both the temptation and the punishment scale with NFA², as Figures 4 and 2 suggest, the critical discount factor may be essentially invariant to the state. In that case cooperation would be *no more* fragile at large imbalances.

I strongly encourage the authors to compute the ratio of deviation gain to punishment loss across transition points. That ratio is the object that speaks to fragility.

**The novelty claim should be qualified.** The claim to assess deviation incentives "for the first time" (p. 5) should be softened, given the older game-theoretic literature the paper itself cites (Hamada 1976; Canzoneri and Henderson 1991).

### 3.8 Table 2 payoffs and symmetry

Table 2 reports payoffs at a transition point where home is a debtor with 50% of output. Yet the payoffs are exactly symmetric:

- (0.45%, −0.62%) when home deviates alone;
- (−0.62%, 0.45%) when foreign deviates alone;
- (−0.18%, −0.18%) under mutual deviation.

Given that the state is asymmetric (debtor vs. creditor), I would expect asymmetric payoffs. Exact symmetry would require country-specific welfare differences to be even functions of NFA, with no linear term. Please verify these numbers and explain.

Figures 4, 6, and 8 contain no extractable content in the version I received (only notes are shown). I therefore cannot verify the dominance claims across transition points. Please ensure these figures are legible and labeled.

### 3.9 Valuation effects in the "symmetric" portfolio

Section 4 (p. 19) states that with η = 0.5, "monetary policy cannot influence the value of NFA positions by manipulating the exchange rate ex post—ruling out surprise valuation effects." This seems inaccurate.

- By equation (4), B₁₁ = eB₁₂ when η = 0.5. A creditor thus holds *positive* amounts of both bonds.
- An unexpected home appreciation lowers the home-currency value of the foreign-currency half.
- Equation (A.46) explicitly contains the term [(1−η)e_{t−1}/e_t + η].
- Surprise inflation also alters ex-post real returns on both nominal bonds.

What η = 0.5 achieves is **symmetry** of valuation exposure across countries, not its absence. Since the mechanism described on pp. 4 and 14–15 relies on "unanticipated" movements, the authors should clarify which valuation channels are active in the baseline. They should also consider a real (indexed) bond benchmark, which would genuinely shut down ex-post nominal revaluation.

### 3.10 Equal weights at asymmetric states and the Pareto analysis

The concern raised in Section 3.2.4 is well taken: equal-weight global welfare at asymmetric states rewards redistribution toward the high-marginal-utility country. Two issues remain.

- **Coverage.** The Pareto frontier is shown for one transition point (Figure 5, top). The bottom panel uses a fitted fourth-order polynomial (footnote 16). Please report the share of global gains attributable to efficiency for the full distribution, and do so for the asymmetric-portfolio and complete-markets cases as well.
- **Construction.** It is unclear whether the frontier points are fresh Ramsey problems at t = 251 or continuations of plans with different ω from t = 0. This links back to comment 3.1.

### 3.11 Mechanisms and interpretation

**Section 3.1 / Figure 1.** The text discusses consumption and hours paths, but Figure 1 shows only inflation, NFA, and the real exchange rate. The dynamics are also more naturally described as competitive *deflation* and appreciation, i.e., terms-of-trade manipulation, than as a conventional "currency war." Adding consumption, hours, terms of trade, and wage/price dispersion would make the mechanism transparent.

**Section 5.2 (LCP/DCP).** The explanation for larger gains under low passthrough is heuristic. Under LCP, the exchange rate no longer moves relative prices of imports at the consumer level. It is not obvious why the terms-of-trade or NFA incentive strengthens. A decomposition or a simpler analytical case would help.

**Section 6.1 (complete markets).** Gains rising to multiples of business-cycle cost under complete markets contrasts with Fujiwara and Wang (2017), as the authors note in footnote 19. The "real wage imprint" intuition is vague. Please identify which features drive the difference, e.g., sticky wages, habits, the instrument choice, or transition-point conditioning versus steady state. A cleaner account of the state variables (lagged real wages, wage dispersion) would help.

**Inflation targeting (Section 4.4).**

- Report the (FIT, FIT) vs. (deviate, deviate) payoffs explicitly.
- Note that the weights (w_π = 1, w_y = 10) are unusual relative to typical central bank practice; check robustness to more conventional weights.
- Is the FIT loss evaluated relative to the flexible-price allocation conditional on the transition point?
- Figure 6's note refers to both countries choosing "cooperate"; it should say "inflation targeting."
- Interpreting deviation from FIT toward household welfare maximization as "aggressive" or "retaliatory" policy is a stretch. In the model it simply means a central bank maximizing its residents' welfare.

### 3.12 Literature positioning

The review should engage more with work on:

- terms-of-trade incentives and optimal policy in open economies, e.g., Corsetti and Pesenti on the international dimensions of optimal monetary policy;
- Benigno's work on price stability with imperfect financial integration;
- Engel (2011) on currency misalignments;
- quantitative cooperation studies in medium-scale models, e.g., Coenen, Lombardo, Smets, and Straub.

The characterization that prior papers "focus on the steady states" is somewhat imprecise. Many compute unconditional welfare, i.e., an expectation over the ergodic distribution. The relationship between the paper's mean over transition points and unconditional welfare should be made explicit (cf. Kim and Kim 2018, cited in footnote 10).

---

## 4. Minor Comments

1. **Figure 3 range.** The x-axis spans 1 to 4, but the text discusses elasticities down to 0.65 and states that gains are large below 1. Please extend the figure or reconcile.
2. **Figure 10 panel references.** Section 6.1 and Section 6.2 both refer to the "bottom left panel"; autarky appears to be bottom right.
3. **Table 1.** The labor supply entry reads "labor supply elasticity = 1 / χ" in garbled form. Please state the Frisch elasticity clearly (1/χ = 2.84). Also report the steady-state inflation rate Π̄ and the cross-country correlation of shocks.
4. **Appendix notation.**
   - Utility parameters appear as χ₀ and χ in the text but χ₀,₁ and χ₁ in (A.6) and Appendix B.
   - The discount factor definition after (A.30) is inconsistent with the main text.
   - The infinite-sum version of (A.65) uses MU₁,t+1 instead of MU₁,t+j.
   - Equation (A.35) uses Y^d_t without a country subscript.
5. **Cost of business cycles (footnote 11).** The description of the "stochastic shift factor" and the averaging over 1,000 shock vectors is unclear. Please explain precisely what is computed.
6. **Footnote 18.** The remark about the "exorbitant privilege" coming under stress is speculative. Either develop it or remove it.
7. **Section 5.3.** σ_ι = 0.00089 with ρ_ι = 0.95 on the growth rate of ι implies a near-integrated preference process. Discuss its implications for the NFA distribution, which compounds the concern in comment 3.2.
8. **Number of draws.** Report Monte Carlo standard errors for the mean gains, given 1,000 draws.
9. **Typos and other corrections.** Examples include "Insitution," "coopration," "unbrindled," "characterstics," "functon," "currcency," "persist," "autarchy/autarky" (inconsistent), and "Pidgwick Avenue" (Sidgwick). Fix the garbled table note "described in Section at quarterly frequency."
10. **Introduction.** Claims such as "for reasonable and empirically relevant calibrations" and "the cost … can rise to multiple times the cost of business cycles" should be qualified until the issues in comments 3.1–3.5 are addressed.

---

## 5. Conclusion

The paper raises a valuable point: welfare gains from monetary cooperation may be strongly state-dependent, and evaluating them only at the steady state can be misleading. The framework is rich and the findings on the state variables that matter under different financial structures are potentially interesting. The paper's contribution would be considerably strengthened by the following:

1. Separating gains from cooperation from gains from re-optimization at the transition point.
2. Disciplining the NFA dispersion with data and showing robustness to φ_b and the burn-in.
3. Correcting or justifying the welfare metric and documenting approximation accuracy.
4. Checking robustness to the policy instrument and solution concept.
5. Recasting the "fragility" claim in a framework that can actually speak to the sustainability of cooperation.

I would be happy to see a revised version.