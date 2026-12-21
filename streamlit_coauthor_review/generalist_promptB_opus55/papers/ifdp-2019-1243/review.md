# Referee Report

**Manuscript:** "Understanding Persistent Stagnation" by Pablo Cuba-Borda and Sanjay R. Singh (IFDP 1243, February 2019 version)

---

## 1. Summary

The paper asks whether persistent zero-lower-bound (ZLB) stagnation, with Japan as the leading case, is better understood as:

- an **expectations-driven liquidity trap**, the "BSGU" steady state of Benhabib, Schmitt-Grohé and Uribe, which is locally indeterminate; or
- **secular stagnation**, a permanently negative natural rate, which is locally determinate.

To nest both in one representative-agent framework, the authors modify the Euler equation so that steady-state output and the real rate are negatively related. They do this mainly through linear bonds-in-utility, following Michaillat and Saez (2018). The resulting term δC in the Euler equation lets the natural rate fall below zero.

**Analytical results (Section 2).** The two-equation model combines this Euler equation with the downward nominal wage rigidity (DNWR) of Schmitt-Grohé and Uribe (2017). Three propositions follow:

- **Proposition 1:** if γ > β, the BSGU steady state is eliminated.
- **Proposition 2:** if δ > 1 − β, a unique, determinate secular-stagnation steady state exists.
- **Proposition 3:** if γ < β, a BSGU steady state coexists with the targeted steady state.

**Policy implications.** Comparative statics (Table 1, Appendix B) show that government spending, neo-Fisherian rate increases and positive supply shocks have opposite effects in the two traps. A "minimum wage" (γ = 1) is presented as robust: it eliminates the BSGU trap and raises output under secular stagnation.

**Quantitative results (Sections 3–5).** An An–Schorfheide-type NK model with Rotemberg pricing and the same Euler wedge is calibrated to Japan. It is log-linearized around each ZLB steady state and estimated by Bayesian methods on 1995Q4–2012Q4 data on output, consumption and inflation. Marginal data densities favor BSGU (−280.9 vs −286.2), but only when sunspot–fundamental correlations are freely estimated. Under orthogonality or no sunspots, secular stagnation is preferred (Table 5, Figure 9).

**Overall assessment.** The question is important and policy-relevant. A tractable representative-agent laboratory in which both narratives coexist is a useful contribution, and the analytical section is clear and pedagogically valuable. However, I have substantive concerns in four areas:

1. the conceptual mapping between "fundamentals vs. expectations" and "determinacy vs. indeterminacy";
2. the robustness and rigor of the analytical claims, especially the policy prescription;
3. the calibration strategy, which makes the two estimated models differ in more than the hypothesis being tested;
4. the interpretation of the empirical horse race, whose verdict hinges entirely on an equilibrium-selection choice the paper does not discipline.

---

## 2. Importance, Originality and Relation to the Literature

**Strengths**

- Distinguishing expectations-driven from fundamentals-driven permanent traps is a first-order question for monetary and fiscal policy. The point that the two can generate observationally similar transitions (Figure 3) yet imply opposite policy responses is valuable.
- Showing analytically that γ > β is sufficient to rule out the BSGU steady state, even with the textbook Euler equation (Section 2.4.5, Figure 6), is a clean and useful observation relative to Schmitt-Grohé and Uribe (2017).
- To my knowledge, an explicit likelihood comparison of the two permanent-trap hypotheses for Japan is new.

**Limits on the claimed novelty**

- The policy reversals across determinate and indeterminate traps are largely known from the temporary-trap literature the paper cites (Mertens and Ravn 2014; Aruoba et al. 2017b) and from Schmitt-Grohé and Uribe (2017). The novelty is the permanent fundamentals-driven trap in a representative-agent setting, which builds directly on Michaillat–Saez, Michau and Ono–Yamada.
- The paper should state more precisely what is new relative to those papers. Michau (2018) and Michaillat–Saez already study the interaction of wealth-in-utility with the ZLB, including multiplicity.
- The modified Euler equation implies "discounting" of future consumption in the log-linearized Euler equation, with coefficient roughly 1 − δC. This links to the broader literature on discounted Euler equations and forward-guidance puzzles. A brief discussion would help readers see how the wedge affects dynamics beyond the steady state.

---

## 3. Conceptual and Theoretical Issues

### 3.1 The definitions conflate the source of stagnation with local determinacy

The paper's central organizing claim (Introduction; Section 6) is that "the two hypotheses differ in the local determinacy of the equilibrium" and that "the local determinacy property is the source of different policy implications." But the definitions are inconsistent across the paper:

- **Section 2.2:** secular stagnation is defined by unemployment, ZLB and local determinacy. The BSGU trap is additionally required to have a positive natural rate.
- **Conclusion:** the two are defined purely by determinacy.

Section 4.2 makes the problem concrete. Point C in Figure 7 is a determinate ZLB steady state with unemployment and a *positive* natural rate. It coexists with the targeted steady state, so it is reached through expectations, not fundamentals. The authors exclude it "by definition."

Yet by the paper's own logic, where comparative statics follow from the relative slopes of AD and AS, policy at point C should behave like secular stagnation. Point C therefore undercuts the mapping "expectations-driven ⇔ indeterminate ⇔ reversed policy effects." What actually governs policy effects is the local slope configuration, not whether fundamentals or beliefs are the source.

I recommend that the authors:

- adopt one consistent taxonomy throughout;
- analyze point C rather than set it aside, since it is the most interesting case for the paper's central question;
- clarify that "policy robustness to the source of stagnation" really means robustness to the local slope configuration.

### 3.2 An uncharacterized region of parameter space in the simple model

Propositions 1–3 cover (δ < 1 − β, γ > β), (δ > 1 − β, γ > β) and (δ < 1 − β, γ < β). The case **δ > 1 − β with γ < β** is not treated.

Writing the ZLB branch as Π = β/(1 − δY) and the AS as Π = γ + (1 − γ)Y, the difference f(Y) is convex with f(0) = β − γ > 0 and f(1) = β/(1 − δ) − 1 > 0. Depending on parameters, this gives zero or two ZLB steady states, with possibly no steady state at all.

This region is where fundamentals and expectations interact: a negative natural rate *and* flexible wages. It is arguably the empirically relevant case, and it bears directly on whether real-time identification is possible. It should be characterized, and the "minimum wage is robust" claim should be checked there.

### 3.3 Rigor of the proofs

- **Proposition 1 proof.** It states that "since the downward sloping portion of the AD is strictly convex, it cannot intersect the downward sloping portion of the AS curve." Both relevant portions are *upward* sloping (the ZLB branch of AD and the unemployment branch of AS). The proof is easily repaired with the convexity argument above (f(0) < 0, f(1) < 0, f convex ⇒ no root). As written, however, it is incorrect.
- **Determinacy claims.** The claims in Propositions 2–3 are central to the paper's thesis, yet they are "left to the online appendix," which is not provided. The model has a backward-looking state (w_{t−1}) and a constraint that binds strictly at the unemployment steady state. The statement that Blanchard–Kahn conditions are "equivalent to the AD curve being steeper than the AS curve" should be shown explicitly in the paper.
- **Appendix C.** Propositions 4–6 are stated with "proofs available upon request." Proposition 6 refers to an undefined parameter "a = γ," and the text mixes ΠAS = a with γ. Either provide proofs or drop the appendix.

### 3.4 Micro-foundations of the wedge

**Zero net supply.** With b = 0 in equilibrium, the "liquidity premium on government bonds" interpretation is strained: there are no government bonds, and δ enters only through V′(0) = 1. Section 2.4.2 partly addresses this, but the economic interpretation of δ in a zero-supply economy needs a clearer statement.

**Uzawa–Epstein interpretation (Section 2.4.1).** The proposed β(C) = (βR/Π + δC)/(R/Π) makes the discount factor a function of the real interest rate. This is not a preference primitive; it is reverse-engineered to reproduce the target equation. The claimed equivalence is therefore not a genuine alternative micro-foundation. In addition, decreasing marginal impatience (β′ > 0) is acknowledged to raise stability issues once capital is introduced.

**Interest-income tax interpretation.** This delivers a *multiplicative* wedge, 1 = β(1 − τ(C))R/Π. It is not identical to the additive wedge 1 = βR/Π + δC, so the dynamic implications differ.

The paper should either temper the equivalence claims or show precisely which steady-state and dynamic properties are shared.

### 3.5 The "minimum wage" policy

The policy is modeled as γ = 1, i.e., W_t ≥ W_{t−1}. This is perfect downward nominal wage rigidity, not a minimum wage in the usual sense of a statutory nominal or real floor.

**Under secular stagnation.** With γ = 1 the AS is flat at Π = 1 and output equals (1 − β)/δ < 1. Output rises relative to γ < 1, but unemployment persists permanently. Calling the policy one that "reduces the severity" is accurate; the "robust policy" framing in the Introduction oversells it.

**Missing considerations.** The analysis is purely steady-state. It does not discuss:

- transitional dynamics;
- welfare;
- the cost of perfectly rigid wages when shocks require real-wage adjustment;
- whether the result survives in the quantitative model with Rotemberg pricing, where DNWR is absent.

Footnote 15 acknowledges that the result does not generalize. This caveat should be reflected in the abstract and introduction, which present the minimum wage as "robust to the source of stagnation."

### 3.6 Comparative statics under indeterminacy

The BSGU comparative statics (Table 1, Section 2.5) assume that "inflation expectations do not change drastically to push the economy to the full-employment steady state." This is a selection assumption, and the reversal results are conditional on it. It should be stated as such in Table 1.

Separately, the explanation of the fiscal multiplier via the movement of Π_kink (Section 2.5.1) is confusing. On the ZLB branch the relevant effect is the rightward shift Y = G + (1 − β/Π)/δ. The location of the kink is immaterial to the local comparative static.

---

## 4. Calibration and Measurement

### 4.1 The discount factor

β is fixed at 0.89 quarterly "for the sake of transparency" (Section 4.1), and at 0.77 in the illustrative model. A quarterly β of 0.89 implies an annualized pure time-preference rate of roughly 60%. A large δ is then needed to bring the natural rate near zero.

This choice is not innocuous:

- **Phillips curve.** β enters the Phillips curve (equation 14) and governs forward-lookingness in price setting.
- **Euler equation.** δC̃^τ determines the degree of discounting in the log-linearized Euler equation. Both affect determinacy, impulse responses and likelihoods.
- **Consistency with Section 2.4.5.** That section argues that δ > 0 allows "an empirically plausible steady state real interest rate, while imposing realistic restrictions on the extent of downward wage rigidity." But the elimination condition γ > β in Proposition 1 does not depend on δ. Making the condition less demanding therefore requires a low β, which is itself implausible as a preference parameter.

The authors should:

- justify β = 0.89 or estimate it;
- show how the results (existence of each steady state, MDD ranking, IRFs) change for β closer to conventional values.

### 4.2 The two models differ in more than the hypothesis

In Table 3, the two calibrations differ in δ (0.1319 vs 0.1290) and in φ (1,200 vs 631). The Phillips-curve slope κ is therefore about four times larger under BSGU (0.011 vs 0.003). This is because φ is chosen to hit the inflation target in each steady state.

The marginal likelihood comparison thus conflates the stagnation hypothesis with a substantial difference in price rigidity. At a minimum:

- report the comparison holding κ fixed; and preferably
- estimate φ, and possibly δ, rather than calibrate them, so that the data inform these parameters under each hypothesis.

### 4.3 Proximity to the regime boundary

Because Π* = 1.0025 (about 1% annual), the regime threshold is r* = −1% (Section 5.4). The secular-stagnation calibration sits at −1.1% (Table 3), only 0.1 pp from the boundary where the ZLB kink meets the steady state.

The authors should discuss:

- the accuracy of a first-order approximation so close to the kink;
- the sensitivity of the secular-stagnation likelihood to this choice.

Figure 9 helps here, but its discontinuity at −1% deserves interpretation.

### 4.4 Internal inconsistencies in the calibration description

- **Inflation target.** Text: "zero inflation target Π* = 1." Table 2: Π* = 1.0025. Section 5.4: "inflation target is fixed at 1%."
- **Frisch elasticity.** Table 2 labels η as the "Inverse Frisch elasticity" = 0.85, while the text says the Frisch elasticity is 0.85.
- **Risk aversion.** τ is labeled the "Intertemporal elasticity of substitution" but enters the utility function as the CRRA coefficient, i.e., the inverse IES.
- **Targets.** The text targets r* = −1% and π = −1%; Table 3 reports −1.1 for both.
- **Utility sign.** Utility in Section 3.1 has −δB/(AP), which implies disutility from bonds and would yield −δC̃^τ in the Euler equation. Equation (13) has +δC̃^τ.
- **Section 5.1** lists τ, β, δ, φ, ν as calibrated "in Section 4.2"; they are calibrated in Section 4.1.

### 4.5 Data and observables

**Measurement equations.** These are not reported. It is unclear:

- whether output and consumption enter as growth rates, levels relative to trend, or ratios;
- whether they are per capita (relevant given Japan's demographic decline, which is itself a candidate secular-stagnation force);
- which inflation measure is used, and how the 1997 consumption-tax increase is handled.

**Steady-state output gaps.** The implied gaps (−4.7% and −2.4%) are not confronted with any data counterpart.

**The ZLB assumption.** The sample imposes R_t = 1 throughout 1995Q4–2012Q4. Japanese policy rates were not at zero over this entire period: they were somewhat positive in the mid-1990s and were raised in 2006–2008. The sample also spans several unconventional-policy regimes. The authors should:

- justify the "permanent ZLB, no transitions" assumption for this period;
- show robustness to dropping 2006–2008 or starting the sample later.

**Figure 1.** The trend construction (a backward-looking 10-year MA of growth) mechanically embeds the stagnation itself in the trend for Japan. This should be noted.

---

## 5. Empirical Strategy and Inference

### 5.1 The headline result hinges on equilibrium selection

The paper is commendably transparent that the ranking reverses with the selection criterion (Table 5, Figure 9). Read this way, however, the central empirical conclusion is that **the data do not discriminate between the hypotheses independently of an equilibrium-selection assumption** for which the paper offers no economic discipline.

Specifically, the BSGU advantage comes almost entirely from a sunspot whose correlation with the markup shock is 0.93. A near-perfectly correlated sunspot effectively gives the markup shock an additional, freely parameterized propagation channel through expectations.

The authors should:

1. **Explain economically** why sunspots should co-move with markup shocks, and what this correlation means for the narrative of self-fulfilling pessimism.
2. **Report the implied effective propagation** of the markup shock under the baseline selection versus orthogonality. Show whether the BSGU model "wins" because it can replicate dynamics the determinate model cannot, or simply because it has more free parameters (MDD penalizes complexity, but only relative to the prior).
3. **Discuss a continuity-type or other principled reference solution.** The paper cites the continuity solution of Lubik and Schorfheide (2004) but does not use it. Because the two steady states are not adjacent in parameter space, continuity may not be well-defined here; this itself should be stated.
4. **Temper the language.** Phrases such as "the BSGU trap narrative best fits the Japanese malaise" (Introduction) and "the expectations-driven narrative is the driver of stagnation in Japan" (Conclusion) should be reconciled with Section 5's own statement that "either of the hypotheses is plausible."

### 5.2 Prior specification and reporting

- **Prior on correlations.** Section 5.2 describes uniform "uninformative" priors on [−1, 1]. Section 5.4 says the priors are "centered around zero (… ‘orthogonality solution’)." These are not the same thing, and a uniform prior on correlations is not uninformative about the implied covariance matrix. Please clarify, and check positive-definiteness constraints.
- **Degree of indeterminacy.** This is not reported. The number of sunspots and the dimension of the M matrix should be stated and justified.
- **MDD computation.** The method used to compute marginal data densities (e.g., modified harmonic mean, SMC) and its numerical standard errors are not reported. Several differences in Table 5 are small: −286.2 vs −286.16, and −278.9 vs −280.9. Note also that fixing corr(z,ζ) = 0 *raises* the MDD above baseline. The precision of these numbers matters.
- **Frequentist language.** σ_ζ is described as "statistically different from zero." Under an inverse-gamma prior with positive support, this is trivially true and is not a meaningful Bayesian statement. Consider posterior odds against σ_ζ near zero instead, or simply report the posterior.
- **Figure 9 notation.** The caption alternates between "log-posterior mode" and "likelihood," and uses σ_u for the sunspot standard deviation (σ_ζ elsewhere).

### 5.3 Impulse responses (Figure 8)

- The figure lacks panel titles and axis labels.
- The text refers to "red," "blue," and "solid green" lines inconsistently.
- Under BSGU, the IRFs to fundamental shocks depend on the selected sunspot correlations. Some of the "different transmission mechanisms" therefore reflect selection rather than the steady state itself. Showing BSGU IRFs under the orthogonality solution alongside the baseline would clarify this.
- The mechanism given for expansionary markup shocks under secular stagnation ("higher markups put upward pressure on nominal wages") is unclear. A markup increase lowers real wages; the relevant channel is presumably higher inflation lowering the real rate at the ZLB. Please revise.

---

## 6. Robustness, Alternative Explanations and External Validity

- **Supply side.** The quantitative model replaces DNWR with Rotemberg pricing, so the analytical results on wage rigidity, including the minimum-wage policy, are never tested quantitatively. Either add DNWR to the estimated model or restrict the claims.
- **Transitions.** Excluding transitions between steady states, and expectations of eventual exit, is restrictive for a 17-year sample. Discussing what a regime-switching or nonlinear treatment (as in Aruoba et al. 2017b) would add, even if left to future work, would help.
- **Alternatives within the paper's framework.** Neither model includes unconventional monetary policy, fiscal consolidation or the role of government debt in positive supply. Footnote 13 notes that positive debt supply changes price-level determinacy; the empirical relevance of this for Japan, with very high public debt, deserves discussion.
- **External validity.** Figure 1 motivates the paper with the US and euro area, but only Japan is studied. Either temper the motivation or briefly discuss what the framework would imply for the other economies.

---

## 7. Clarity and Presentation

**Overall.** The analytical Section 2 is well organized, and the AD–AS graphical device is effective. The paper would benefit from careful proofreading.

**Language and wording**

- "Peril-ou-s"; "can ﬁnds"; "it eliminate"; "two stagnation hypothesis"; "inﬂationary expectations" (meaning deflationary).
- The phrase "upper hemi-continuous in the lower bound on inflation rate γ" (p. 11) is asserted without explanation.

**Errors in the text**

- Section 2.2: "The intersection of the dashed red line (AD) with the solid blue line (AS) depicts the result of proposition 1" should refer to Proposition 2.
- Section 2.4.1 refers the reader to "section 2.4.4" as "the following section."
- The opening of Section 4.2 ("In the last section, we show …") does not match the content.

**Figures and tables**

- Figure 7 lacks axis labels.
- Figure 1 lacks panel identifiers (US, EA, Japan) in the extracted version.
- Table 1's "Higher productivity: Y*↑" should be defined for the simple model, where labor is inelastic.

**Structure**

- Several promised results are deferred to "ongoing work" or "future work" (footnotes 4, 9, 10, 19). Consider trimming these to keep the paper focused.

---

## 8. Recommendation

The paper addresses an important question with a tractable and potentially influential framework, and the analytical insight on bounds on deflation is useful. In its current form, however:

1. the conceptual mapping between source of stagnation and determinacy is not internally consistent (point C; inconsistent definitions);
2. key theoretical claims rest on missing proofs, and one proof is misstated;
3. the calibration (β = 0.89; different φ across models) confounds the hypothesis test;
4. the empirical verdict depends entirely on an undisciplined equilibrium-selection choice, while the abstract and conclusion state it more strongly than the evidence supports.

I would recommend a **major revision**. Priorities, in order:

1. a consistent taxonomy and analysis of the determinate positive-r* ZLB steady state;
2. full proofs of the determinacy results and characterization of the δ > 1 − β, γ < β region;
3. re-estimation with φ (and ideally β, δ) estimated or held common across hypotheses, with sensitivity to β;
4. a substantive discussion, and ideally an economic justification, of the sunspot–markup correlation, together with appropriately tempered conclusions;
5. clarification of the data, measurement equations, MDD computation and the numerous notational inconsistencies.