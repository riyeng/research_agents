# Referee Report

**Manuscript:** "The Elusive Gains from Nationally-Oriented Monetary Policy" (IFDP 1271)
**Authors:** Bodenstein, Corsetti, and Guerrieri

---

## 1. Summary of the Paper

The paper revisits the long-standing question of whether international monetary policy cooperation matters. The consensus since Obstfeld and Rogoff (2002) is that the welfare gains from cooperation (equivalently, the costs of a breakdown in cooperation) are negligible — typically orders of magnitude below the cost of business cycles. The authors' central claim is that this consensus is an artifact of evaluating welfare at (or near) the deterministic steady state. When welfare is instead evaluated *conditionally* on states drawn from the model's own ergodic distribution, the cost of abandoning cooperation can be several times the cost of business cycles.

**Model.** A standard two-country, two-good New Keynesian model with Calvo prices and wages, producer-currency pricing in the baseline, consumption habits, and alternative international financial market structures: incomplete markets with two non-state-contingent bonds (symmetric portfolio, η = 0.5, or asymmetric, η = 0), complete markets, and financial autarky. Technology shocks are the baseline driving force; valuation (discount-factor) shocks are an extension. Ramsey-optimal cooperative policy and open-loop Nash non-cooperative policy are both computed under commitment, using second-order perturbation with the symbolic-differentiation approach of Bodenstein, Guerrieri, and LaBriola (2019).

**Method.** The authors simulate the cooperative economy for 250 periods, take the terminal state as a "transition point," and then compare conditional welfare from continuing cooperation with conditional welfare under a switch to Nash. Repeating over 1,000 draws yields a distribution of gains from cooperation. They also introduce a two-stage meta-game: in stage 1 each country commits to either a global or a national objective; in stage 2 an open-loop Nash game is played given stage-1 objectives.

**Main findings.**
1. Under incomplete markets, the gains from cooperation are essentially a quadratic function of the net foreign asset (NFA) position: a regression of gains on NFA and NFA² yields R² = 0.99 (Sections 4.1, 4.2).
2. Gains can reach 1.5% of permanent consumption (symmetric portfolio, trade elasticity 4; Figure 3) and ~4% with an asymmetric portfolio (Figure 7), versus a business-cycle cost of order 0.1–0.2%.
3. "Deviate" is a dominant strategy in the stage-1 game for all transition points, so cooperation is most fragile precisely when it is most valuable (Figures 4, 6, 8).
4. Most of the gains are Pareto-efficiency gains rather than redistribution, except under the asymmetric portfolio (Figures 5, 9).
5. Flexible inflation targeting with a large output-gap weight nearly replicates cooperation (loss of 3bp), but is a dominated strategy in the stage-1 game.
6. Under complete markets and autarky, the relevant state variables are home and foreign real wages rather than NFA (again R² = 0.99).

---

## 2. Overall Assessment

This is a well-executed paper on an important question, by authors with deep expertise in the relevant computational methods. The core insight — that the literature's near-universal practice of evaluating gains from cooperation at a symmetric steady state mechanically eliminates the state variables that generate strategic incentives — is genuinely valuable and, to my knowledge, correct and novel in its quantitative implementation. The finding that the gains are almost perfectly summarized by a low-dimensional function of NFA (or real wages) is a nice, interpretable result and the kind of "sufficient statistic" characterization that makes a computational paper useful to others.

That said, I have substantial concerns that I think must be addressed before publication. The most serious, in order of importance:

(A) **The economics of the "currency war" mechanism is asserted rather than demonstrated.** The paper never decomposes the welfare losses into their sources, never reports the size of the actual inflation/output/terms-of-trade distortions in the Nash equilibrium, and never establishes that a second-order local approximation is adequate at the states where the reported gains are large.

(B) **Accuracy of the second-order approximation at extreme states.** Gains of 1.5–4% of permanent consumption, at NFA positions of ±50 to ±150% of annual GDP, computed with a second-order perturbation around a *symmetric zero-NFA* steady state, are exactly where perturbation methods are least trustworthy. This is a first-order concern for the paper's headline number, not a robustness quibble.

(C) **The empirical plausibility of the states doing the work is never established.** The abstract and introduction repeatedly claim the results hold "when assessed conditionally on empirically-relevant dynamic developments" and under "reasonable and empirically relevant calibrations." But the model's ergodic NFA distribution is entirely a model object; it is never confronted with data.

(D) **The open-loop Nash concept and the two-stage game need much more careful treatment**, including discussion of whether the baseline comparison (full commitment to a new open-loop Nash path) is the economically relevant counterfactual.

I elaborate below.

---

## 3. Importance and Originality

The question is important and topical. The "keep your house in order" maxim is a real policy doctrine, and the claim that it is robust rests on a thin quantitative base (essentially Obstfeld–Rogoff 2002 and a handful of follow-ups, several of which the paper cites accurately). Demonstrating that the result is fragile to the conditioning state is a real contribution.

The originality has two components. The first — conditional rather than steady-state welfare evaluation — is genuinely new in this literature and is the paper's strongest claim to novelty. The second — the two-stage deviation game — is presented as novel ("for the first time, we offer an assessment of the incentives to deviate unilaterally from cooperation," p. 5). I would temper this. The idea that Nash equilibria may be Pareto-dominated by cooperation, and hence that cooperation is not self-enforcing, is the oldest observation in this literature (Hamada 1976; Canzoneri–Henderson 1991, both cited). What is new is the *quantification* of the off-diagonal payoffs conditional on the state. That is worth doing, but the framing overstates the conceptual increment. Please rewrite this claim more precisely.

I also found the paper's positioning somewhat conflicted. In the Conclusion the authors write: "Our results are in line with this recent literature, in that they strengthen the theoretical support for the view that the gains of full cooperation may be small relative to best practice flexible inflation targeting" (p. 31). This is a concession that the *policy-relevant* comparison — flexible inflation targeting versus full cooperation — still delivers 3 basis points. The paper's large numbers come from comparing cooperation to a *full-blown* Nash game, which no central bank currently plays. The Section 4.4 argument (inflation targeting is a dominated strategy, so the Nash outcome is the prediction) is the bridge between these two claims, and it carries enormous weight. It deserves far more than the one page it currently receives. See §7 below.

---

## 4. Relation to the Literature

The literature review (Section 1, pp. 5–6) is competent and fair. The treatment of Obstfeld–Rogoff (2002), Canzoneri–Cumby–Diba (2005), Rabitsch (2012), Banerjee–Devereux–Lombardo (2016), Korinek (2017), and Benigno–Benigno (2006) is accurate and the delineation from each is clear. The observation that Obstfeld–Rogoff's baseline sits exactly at the Cole–Obstfeld (1991) point where the gains from cooperation are minimized (footnote 21, p. 31) is a sharp and well-taken point.

Three gaps:

1. **Time-consistency / limited-commitment literature.** The paper's entire argument is that cooperation is not self-enforcing at states with large imbalances. This is a *sustainability* question, and there is a substantial literature on sustainable/self-enforcing international policy cooperation using repeated-game and limited-commitment methods. The paper's two-stage game is a one-shot device that cannot speak to whether reputational mechanisms would sustain cooperation. At minimum the paper should acknowledge this and explain why the one-shot deviation payoff is the relevant object.

2. **Devereux–Engel (2003) and Fujiwara–Wang (2017)** are relegated to footnote 19 (p. 27), but Fujiwara–Wang in particular is close to the paper's complete-markets exercise in Section 6.1 and Figure 10. The differences deserve main-text treatment.

3. **Corsetti–Dedola–Leduc (2010)** is cited as a model antecedent but its analytical results on optimal policy with incomplete markets and the role of the terms-of-trade externality could be used to interpret the numerical findings. Currently the paper is almost entirely numerical; a tighter link to known analytical results would strengthen it considerably.

---

## 5. Theoretical/Conceptual Argument

### 5.1 The verbal mechanism is plausible but unverified

Section 3.1 (pp. 14–15) gives an intuitive narrative: the creditor has low marginal utility, the cooperative planner redistributes toward the debtor, the creditor's national policymaker wants to reverse this via surprise deflation and appreciation, the debtor retaliates, and a "currency war" ensues with price dispersion and real wage misalignment as the deadweight cost.

This story is coherent, but I could not verify it from the material presented.

- **Figure 1** shows only four series over 20 quarters: home and foreign inflation, home NFA, and the home real exchange rate. Inflation falls in *both* countries, consumption and hours fall in both, and the home real exchange rate appreciates by up to ~5% before reverting. Nothing in this figure shows price dispersion, wage dispersion, output gaps, or the terms of trade. Nothing shows *why* welfare falls. Please add: Δᵖ, Δʷ, wage inflation, the output gap, the terms of trade, and consumption and hours for both countries. The text claims consumption and hours fall in both countries but does not plot them.

- The paper asserts that the deviating country is restrained because "the negative welfare consequences of the induced output movements offset the gains from altering the NFA position" (p. 26). This trade-off is central to the whole paper, but its two sides are never quantified.

- **A welfare decomposition is essential.** With a second-order solution, the authors can compute an approximate welfare-loss decomposition into terms attributable to (i) price inflation/dispersion, (ii) wage inflation/dispersion, (iii) consumption misallocation across countries, (iv) terms-of-trade misalignment, and (v) means/levels. Reporting this at, say, NFA = 0, ±25%, ±50% would transform the paper from "the number is big" to "here is why the number is big." Without it, the reader has a regression R² and a narrative, and no way to adjudicate between them.

### 5.2 The NFA-as-sufficient-statistic result

The R² = 0.99 result (p. 20) is striking and I believe it. But a caution: the quantity being regressed on is a *drawn* state from a distribution whose dispersion is itself driven almost entirely by the NFA position (Figure 2, top panel). With a single shock process and a one-dimensional slow-moving state, near-collinearity between NFA and most of the other endogenous states at the transition point is almost mechanical. The R² therefore establishes less than the text implies ("the other endogenous variables at the transition point have no meaningful role," p. 20).

A more informative exercise: hold NFA fixed and vary other states off the simulated distribution (e.g., the technology level, the lagged consumption habit stock, the price and wage dispersion measures) to trace out partial derivatives. If gains genuinely depend only on NFA, this will show it; the current regression cannot.

Relatedly, the regression specification should be reported in full (coefficients, standard errors, sample, whether NFA enters in levels or as a share of output, whether the fit is comparable across trade elasticities). "The regression yields an R² statistic of 0.99" appears four separate times in the paper (pp. 20, 25, 29, 30) with no accompanying table. Please add a table.

### 5.3 Pareto analysis

The Pareto-frontier exercise (Section 3.2.4, Figures 5 and 9) is a good instinct — the equal-weights cooperative solution does redistribute across asymmetric countries, and separating efficiency from redistribution is necessary. But the execution has a conceptual gap: the Pareto frontier is traced by varying the *cooperative* planner's weight ω. The resulting frontier is the set of cooperative allocations, not the full Pareto frontier of the economy, and the Nash point is compared to it. That is fine as far as it goes, but the authors should be explicit that this establishes "the Nash allocation is inside the set of cooperative allocations," which is nearly definitional given that cooperation maximizes a weighted average of utilities subject to the same constraints. The economically substantive statement is the *magnitude* of the distance, and the decomposition into efficiency versus redistribution. Figure 5's bottom panel does deliver this for the symmetric case, and the finding (global-welfare gain ≈ both Pareto gains) is credible. For Figure 9 (asymmetric portfolio) the authors correctly note redistribution matters more, but the discussion is thin.

Also: in Figure 5's top panel, the frontier is plotted over a very narrow utility range (home utility from −514.6 to −512.8, foreign from −508.6 to −506.8) and appears nearly linear. Given that these are levels of conditional lifetime utility, the reader cannot judge magnitudes without the consumption-equivalent translation. Consider plotting in consumption-equivalent units throughout.

---

## 6. Data and Measurement

There is no data in this paper. That is a legitimate choice for a theoretical/quantitative exercise, but it sits uneasily with the language used throughout:

- Abstract: "when assessed conditionally on **empirically-relevant** dynamic developments of the economy" (emphasis added)
- p. 2: "international spillovers and gains from cooperation are small when global imbalances are modest"
- p. 6: "under **reasonable and empirically relevant calibrations** of the model"
- p. 32: "During the last decades, the world has witnessed substantial and persistent accumulation of external debt"

The paper's large welfare numbers arise at NFA positions of ±50% to ±150% of annual output (Figures 2, 5, 8, 9). The claim that these are empirically relevant needs support. Some observations:

1. **The ergodic NFA distribution is a pure model artifact.** It depends on σ_z = 0.015, ρ_z = 0.95, the trade elasticity, and critically on φᵇ = 10⁻⁴ — the bond intermediation cost that "ensures that the distribution of the NFA position is stationary" (p. 8). With φᵇ this small, the NFA process is very close to a random walk, and the ergodic dispersion will be extremely sensitive to φᵇ. **The paper must report sensitivity of the headline results to φᵇ.** As it stands, a reader could reasonably suspect that the width of the NFA distribution — and hence the size of the reported gains — is a free parameter.

2. **Match the model's NFA distribution to data.** The obvious discipline is to compare the model's ergodic distribution of NFA/GDP with the cross-country/time-series distribution from the External Wealth of Nations dataset, and to report the gains from cooperation at NFA positions corresponding to, say, the U.S., Japan, Germany, and the euro area over 1990–2019. This would be a modest addition and would enormously strengthen the empirical-relevance claim.

3. **The trade elasticity range.** The paper explores 1+ρᶜ/ρᶜ ∈ [0.65, 4] and reports that the gains are largest at the endpoints. But the headline figures (1, 3, 4, 5, 8, 9) are almost all at elasticity = 4, at the extreme upper end and justified by a single citation to Bernard–Eaton–Jensen–Kortum (2003), a micro/plant-level trade paper. Meanwhile Figure 3 shows that at elasticity ≈ 1.5 (a common macro calibration) the gains are close to zero. The paper should be much more forthright that its headline numbers require a high trade elasticity, *or* lean more heavily on the low-elasticity case (Benigno–Thoenissen 2008; Corsetti–Dedola–Leduc 2008), where the mechanism is different (large terms-of-trade responses rather than large imbalances) and the numbers appear large even at modest NFA.

4. **The valuation shock calibration.** Section 5.3 states σ_ι = 0.00089 and ρ_ι = 0.95, chosen so that "the unconditional variance of the growth rate of ι₁,ₜ is the same as in Albuquerque, Eichenbaum, Luo, and Rebelo (2016)," with footnote 20 noting that their shock is more persistent but smaller. This re-calibration is not innocuous: preference shocks estimated to fit *asset prices* in a closed-economy setting are being transplanted to generate *international imbalances*. The resulting NFA dispersion (Figure 10, middle-right panel, gains up to ~3%) is doing real work in the paper's most policy-salient claim (that gains are nonzero even at unit trade elasticity). Please report the implied ergodic NFA distribution under valuation shocks and compare it to data. Also report the implied volatility of consumption growth, the real exchange rate, and the current account, so the reader can judge whether the shock size is plausible.

5. **No business-cycle moment matching anywhere.** The paper never shows that the model's second moments (output, consumption, inflation, real exchange rate, current account volatilities and correlations) are reasonable under either policy regime. Given that the paper's punchline is a comparison of welfare numbers to the *cost of business cycles*, and both quantities scale with the shock process, a table of model versus data moments is close to mandatory.

---

## 7. Empirical/Computational Strategy and Inference

### 7.1 Accuracy of the second-order approximation — my most serious technical concern

The paper computes Ramsey-optimal cooperative and open-loop Nash policies using second-order perturbation around a deterministic steady state in which the two countries are symmetric and NFA = 0. It then evaluates welfare at states with NFA of ±50% to ±150% of annual output, and reports welfare *differences* between two policy regimes of 1.5–4% of permanent consumption.

Several issues compound here:

- A second-order approximation is accurate locally. NFA = 150% of annual output (600% of quarterly output) is not local. The consumption differential between creditor and debtor at such states will be large, and the log-utility marginal-utility ratio strongly nonlinear.

- The welfare object is a *difference* between two separately-approximated policy problems. Approximation errors need not cancel and may be of the same order as the reported differences, particularly because the two regimes' policy functions diverge exactly in the directions (exchange rate, inflation surprises) where the approximation is stressed.

- The paper notes it uses pruning (Kim, Kim, Schaumburg, and Sims 2008; footnote 8). Pruning stabilizes simulations but does not deliver accuracy at distant states.

- The transition-point sampling procedure (250-period simulation, take the terminal state) will, by construction, over-sample the tails relative to a properly weighted ergodic average if the pruned second-order simulation has drift.

**Requests.** (i) Report an accuracy metric — e.g., Euler-equation residuals or a den Haan–Marcet-style test — evaluated at the transition points, not just near the steady state. (ii) At a small number of representative transition points (say NFA = 0, ±25%, ±50%), solve the two policy problems with a global or higher-order method, or at minimum with third-order perturbation, and report the resulting gains from cooperation alongside the second-order numbers. (iii) Report how much of the reported gain at large |NFA| survives when the sample is truncated to |NFA| < 25% of annual output. If the headline number requires the far tail of an approximation-stressed region, the reader needs to know.

I want to be clear that I do not assume the results are wrong — the mechanism is economically sensible and the quadratic-in-NFA pattern is exactly what one would expect. But the paper's entire claim is quantitative ("multiple times the cost of economic fluctuations"), and quantitative claims at extreme states computed with local methods require validation.

### 7.2 Open-loop Nash: concept and interpretation

The open-loop Nash equilibrium (Section 2.2.2, Eq. 16) is defined as a sequence {i*_j,t} such that for all t*, i*_j,t* maximizes player j's objective given {i*_j,t,−t*} and {i*_−j,t}. Two comments:

(a) **Uniqueness and existence are not discussed at all.** Open-loop Nash problems in this class can have multiple equilibria or fail to have one. The paper computes *a* solution via first-order conditions. Some discussion of whether the computed fixed point is unique, and how it was found (iteration on best responses? simultaneous solution of stacked FOCs?), is needed. The reference to Bodenstein, Guerrieri, and LaBriola (2019) helps but is not a substitute.

(b) **The economic content of the open-loop concept.** In open-loop Nash, each player commits at date 0 to a full contingent path and cannot condition on the other's realized deviations. This is a strong and somewhat peculiar restriction: it rules out precisely the punishment strategies that would sustain cooperation. The paper's claim that cooperation is fragile is therefore partly built into the equilibrium concept. The authors should (i) acknowledge this explicitly, (ii) discuss how the results would change under feedback/Markov-perfect Nash, and (iii) explain why open-loop is the right benchmark for the policy question. (The paper does say it follows the literature in this choice — but the paper's contribution is precisely to depart from the literature in other respects, so "the literature does it" is not sufficient here.)

(c) **What exactly happens at the transition point?** The paper says it compares "the conditional welfare implied by non-cooperative policies starting in period 251 with the conditional welfare implied by continued reliance on cooperative policies" (p. 16). So both countries simultaneously and credibly commit at t = 251 to new open-loop Nash paths, with the state inherited from the cooperative economy. Is the switch anticipated? (Presumably not, since it is not in the cooperative economy's information set — but then the inherited state was formed under a policy that agents believed would continue, which is fine but should be stated.) Are private agents' expectations at t = 251 fully consistent with the new regime? Is there any transition/learning? These details matter for the magnitude and should be spelled out.

### 7.3 The two-stage game

The two-stage game (Section 3.2.3, Figures 4, 6, 8) is the vehicle for the deviation-incentive claim. Concerns:

- **"Deviate is a dominant strategy for all transition points" is asserted, not shown, in most cases.** For the symmetric-portfolio case at elasticity 4, Figure 4's four panels support it. For the asymmetric case the paper says "We verified that deviate is a dominant strategy for each country regardless of the characteristics of the transition point" (p. 25) without showing the verification. For the inflation-targeting game (Figure 6) the paper says the results are "strikingly similar" but "steeper." Please report, for each case, the fraction of transition points at which deviation is profitable and the minimum deviation gain.

- **The stage-1 payoffs in Table 2 raise a question.** The deviator gains 0.45% and the cooperator loses 0.62%; mutual deviation gives −0.18% each. So the cooperate/cooperate outcome is the unique efficient one and mutual deviation is only modestly costly (−0.18% each) — yet Figure 3 reports mean gains from cooperation reaching 1.5%, and the text emphasizes gains "multiple times the cost of business cycles." I understand that Table 2 is one transition point (NFA = −50%) and Figure 3 is an average over 1,000 points, but the reader is left unable to reconcile the −0.18% in Table 2 with the much larger numbers elsewhere. Please state the global gain τ at this transition point explicitly and reconcile with Appendix B's relation −τ = τ₁ + (1−ω)/ω · τ₂. (At ω = 0.5, −τ = τ₁ + τ₂ = −0.36%, so τ = 0.36%. Figure 2's bottom panel at NFA = −50%, elasticity 4, appears to show something around 0.3–0.4%, which is consistent — but the reader has to do this arithmetic themselves. Make it explicit.)

- **One-shot versus repeated.** As noted in §4, the stage-1 game is one-shot. Nothing in the paper establishes that cooperation would not be sustained by reputation. The claim that "cooperation is more fragile exactly when it is more advantageous" (p. 5, p. 32) is exactly the configuration under which repeated-game punishments are *most* effective (large gains from cooperation = large punishment value). This tension should be addressed head-on; as written, the paper's fragility conclusion may not survive a sustainability analysis.

### 7.4 Inference and reporting

There is no statistical inference in the paper, which is appropriate. But the *simulation* uncertainty should be reported: 1,000 transition points and 250-period simulations are modest. Report Monte Carlo standard errors on the reported means, 5th, and 95th percentiles, or at least demonstrate insensitivity to doubling the number of draws and the simulation length (does the ergodic distribution in Figure 2 change if you simulate 1,000 or 10,000 periods?).

Also, the "cost of business cycles" computation (Section 3.2.2, footnote 11) relies on the difference in the stochastic shift factor between the stochastic and deterministic second-order solutions. This is a standard but very second-order-specific object; it is worth noting that it is measured with the same approximation whose accuracy I questioned above, so the *ratio* of gains-from-cooperation to business-cycle-cost may be more robust than either level. The paper should say so if true, as it would strengthen the headline comparison.

---

## 8. Do the Results Support the Conclusions?

Partly.

**Well supported:**
- The gains from cooperation depend strongly and systematically on the conditioning state, and are near zero at the symmetric steady state. This is the paper's core methodological point and it is convincingly demonstrated.
- Under incomplete markets, NFA is the dominant state variable; under complete markets and autarky, real wages are. These are clean and useful results.
- Financial frictions are not necessary for large spillovers (complete-markets case, Figure 10). Good point, cleanly made.

**Not adequately supported:**
- **"multiple times the cost of economic fluctuations"** (Abstract). This requires (i) trade elasticity ≈ 4, (ii) large |NFA|, and (iii) accuracy of a second-order approximation far from the approximation point. Item (iii) is unverified; items (i) and (ii) are not shown to be empirically relevant. The claim as stated in the abstract is not warranted by what is shown.
- **"empirically-relevant dynamic developments"** (Abstract). No data appears in the paper. This phrase should be removed or supported.
- **"cooperation is more fragile exactly when it is more advantageous."** Demonstrated within the one-shot stage-1 game only. The repeated-game counterargument is not addressed.
- **Section 4.4 conclusion that inflation targeting is dominated.** This is the load-bearing step connecting an exercise about full Nash to the actual policy world, and it receives one page and one figure (Figure 6), with the figure described as "strikingly similar" to Figure 4 rather than being discussed on its own terms. Given that flexible inflation targeting costs only 3bp relative to cooperation, the entire policy relevance of the paper rests on the claim that this regime is unstable. This section should be expanded substantially: report the full payoff matrices, explore sensitivity to (w_π, w_y), and discuss whether an inflation-targeting central bank with a *legal mandate* is really best modeled as an agent that freely re-optimizes toward the household utility function.

---

## 9. Robustness, Alternative Explanations, External Validity

The robustness section (Section 5) covers asymmetric bond portfolios, local- and dominant-currency pricing, and valuation shocks; Section 6 covers complete markets and autarky. This is a reasonable menu and the results are interesting (particularly the LCP/DCP result that low passthrough raises the gains, and the DCP + asymmetric-portfolio interaction).

**Missing robustness checks that I consider important:**

1. **φᵇ (bond intermediation cost).** As argued above, this is close to a free parameter governing the width of the NFA distribution and hence the headline results. Essential.

2. **Home bias ωᶜ = 0.88.** With 12% import share, the terms-of-trade channel is muted; but the value chosen is toward the high (closed) end for advanced economies. How do the results vary with ωᶜ ∈ [0.7, 0.9]?

3. **Price and wage stickiness ξᵖ = ξʷ = 0.75.** These are the source of the policy trade-off. Sensitivity needed, especially to lower wage stickiness, since the paper's complete-markets mechanism runs through real-wage misalignment.

4. **Habit parameter κ = 0.5.** Habits substantially alter the marginal-utility dynamics that drive the cross-country redistribution motive. Is κ doing work?

5. **Subsidies τᵖ = τʷ = 0.1.** The paper eliminates steady-state monopolistic distortions. Without the subsidies, the levels effect of monopolistic competition interacts with the policy problem. This is a standard modeling choice but the authors should note that it is not innocuous for level comparisons.

6. **Shock persistence ρ_z = 0.95 and size σ_z = 0.015.** These jointly determine the NFA distribution.

7. **Alternative sources of shocks.** Only technology and valuation shocks are considered. Markup shocks, government spending shocks, and financial/risk-premium shocks would all be natural and would test whether the NFA-sufficient-statistic result is shock-invariant.

8. **Zero lower bound.** Not mentioned anywhere. Given that the paper is motivated in part by the post-GFC environment (p. 33), and that the mechanism operates through surprise deflations and appreciations, the absence of any constraint on nominal rates is a real limitation. The instrument is domestic price inflation rather than the policy rate (p. 13), which makes it easy to miss that implied nominal rates may go deeply negative during the "currency wars." Please report the implied path of nominal rates in Figure 1 and state whether the ZLB binds at the transition points.

**Alternative explanations the paper should engage:**
- Could the large gains at high trade elasticity reflect not strategic interaction but simply that the *cooperative* policy is doing a lot of cross-country insurance that incomplete markets cannot provide, so any deviation from the planner's allocation is costly? Put differently: how much of the "gains from cooperation" would also be obtained by moving from Nash to a *non-strategic* but globally-optimal simple rule? The 3bp inflation-targeting result partly answers this (suggesting the answer is "most of it"), which paradoxically weakens the strategic-interaction interpretation. This deserves discussion.
- Is any of the gain attributable to the timing convention (an unanticipated regime switch at t = 251)? A comparison with an anticipated switch would be informative.

**External validity.** The model has two symmetric, equal-sized countries, no non-traded sector, no capital, no trade in equity, no financial frictions, and no fiscal policy. The paper acknowledges some of this. The most consequential omissions for the specific mechanism are (a) equity/FDI positions, which dominate modern gross external positions and whose returns are not manipulable by inflation surprises in the same way, and (b) the non-traded sector, which Canzoneri–Cumby–Diba (2005) showed matters.

---

## 10. Clarity, Organization, Presentation

The paper is generally well written and the model description (Section 2 and Appendix A) is careful and appears internally consistent. The appendices are unusually complete and the equation-by-equation mapping to code is commendable.

**Structural suggestions:**
1. Section 3.2 (five sub-subsections on methodology) is placed before any results and reads as a long methods list. Consider moving the mechanical definitions (consumption-equivalent variation, cost of business cycles) to the appendix and keeping only the conceptual innovations (conditional evaluation, two-stage game, Pareto approach) in the text.
2. Sections 5 and 6 together contain seven robustness exercises summarized in a single six-panel figure (Figure 10). This compresses a lot into very little. A summary table reporting, for each specification, the mean/5th/95th gains at elasticities of 1, 2, and 4, along with the business-cycle cost and the ergodic NFA standard deviation, would be far more informative than Figure 10's panels.
3. The Conclusion's "six points" (pp. 31–33) is an effective device. But the opening historical discussion of three waves of criticism (pp. 31), while nicely written, belongs in the Introduction.

**Specific presentation issues:**
- **No table of results anywhere.** Every quantitative finding is in a figure. Readers cannot extract numbers. At minimum: a main results table with means and percentiles by specification and trade elasticity; a table of regression results for the R² = 0.99 claims; the model-versus-data moments table requested above.
- **Figures 4, 6, and 8 have no axis labels or panel titles reproduced in the text provided**, and their notes are nearly identical boilerplate. Each panel should be labeled with the stage-1 action profile and the axes should be labeled. Figure 8's caption says "Two-Stage Game with Valuation Effects" but Section 5.1 is about asymmetric portfolios, not valuation shocks — the caption appears to conflate exchange-rate valuation effects with the preference "valuation shocks" of Section 5.3. This is genuinely confusing and should be fixed (and the terminology disambiguated throughout — "valuation effects" and "valuation shocks" are different objects in this paper).
- Figure 6's note begins "Noe:" (typo) and says "if both countries choose cooperate" when the stage-1 action is "inflation targeting."
- Figure 2's bottom panel: the four curves are labeled with elasticity values but the visual mapping is hard to follow; consider distinct markers/colors and a legend.
- Figure 3 and Figure 7: the text refers to the "dashed-dotted line" (mean), "dotted lines" (percentiles), and "dashed line" (business-cycle cost). Three similar line styles conveying different objects is asking for confusion. Use a shaded band for the percentile range and a solid line for the business-cycle cost.
- p. 26: "the use of monetary policy to becomes more aggressive" — typo.
- p. 18: "unbrindled" → "unbridled." p. 18: "moderates the unbrindled pursuit" — also, "internal imbalances" on p. 32 appears where "domestic distortions" may be meant.
- p. 25 footnote 18 is a nice observation about the reserve-currency privilege but is speculative and probably belongs in the text or the conclusion rather than a footnote.
- The abstract should state the key conditioning variables (NFA, real wages) and the required trade elasticity, so readers can immediately assess scope.

---

## 11. Recommendation

**Major revision.** The core idea is important and the execution is technically sophisticated. But the paper's headline quantitative claim rests on (a) an unvalidated local approximation evaluated far from its approximation point, (b) a parameter (φᵇ) whose role in generating the key state dispersion is unexamined, (c) a trade elasticity at the top of the plausible range, and (d) no contact with data despite repeated claims of empirical relevance. These are addressable, and I think the paper would be considerably stronger for addressing them.

### Priority list for revision

**Essential:**
1. Numerical accuracy validation at the transition points (Euler residuals; third-order or global solution at representative points; results restricted to |NFA| < 25% of GDP).
2. Sensitivity to φᵇ, and a defense of the ergodic NFA distribution against data (External Wealth of Nations or similar).
3. A welfare decomposition showing *which* distortions account for the losses under Nash, at several NFA levels.
4. Expansion of Section 4.4 (inflation targeting), including sensitivity to (w_π, w_y), full payoff matrices, and discussion of mandates versus free re-optimization.
5. Tables of results; regression tables for the R² claims; model-versus-data second moments.
6. Discussion of the open-loop assumption's role in generating fragility, and of repeated-game/sustainability considerations.

**Important:**
7. Enrich Figure 1 (dispersion measures, output gaps, terms of trade, consumption and hours for both countries, nominal rates).
8. Sensitivity to home bias, price/wage stickiness, habits, and shock persistence.
9. Fix the "valuation effects" / "valuation shocks" terminological conflation and the Figure 8 caption.
10. Monte Carlo standard errors / robustness to simulation design.
11. Soften the abstract and introduction to state the conditions required for the large numbers, and remove "empirically relevant" language unless supported.
12. Temper the "for the first time" novelty claim regarding deviation incentives.

**Useful:**
13. Test the NFA-sufficiency claim by varying other states with NFA held fixed.
14. ZLB discussion.
15. Editorial pass for typos and figure/table formatting.

I would be glad to look at a revision. The methodological point at the heart of this paper deserves to be established on firmer quantitative ground, and I think the authors are well placed to do it.