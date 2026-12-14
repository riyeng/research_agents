# Referee Report

**Manuscript:** "Understanding Persistent Stagnation" (Cuba-Borda & Singh), IFDP No. 1243

**Recommendation:** Major revision (the paper has a genuinely useful core contribution, but the analytical results are more modest than claimed, and the quantitative section — the paper's headline empirical claim — rests on assumptions that are currently under-defended).

---

## 1. Summary

The paper asks whether the two leading explanations for persistent liquidity traps — Benhabib–Schmitt-Grohé–Uribe (BSGU) expectations-driven traps and Hansen/Summers secular stagnation — can be nested in a single representative-agent framework, whether they carry different policy implications, and which better describes Japan's post-1995 experience.

The theoretical device is a "modified Euler equation," obtained here from bonds-in-the-utility function, which yields the steady-state relation $1 = \beta R/\Pi + \delta C$ (Section 2, eq. 1). Because the steady-state natural rate becomes $1+r^* = (1-\delta)/\beta$ rather than $1/\beta$, the model admits a permanently negative natural rate and hence a *locally determinate* zero-interest-rate steady state ("secular stagnation"), alongside the familiar *locally indeterminate* BSGU steady state. Combined with a stylized downward nominal wage rigidity indexed by $\gamma$ (following Schmitt-Grohé and Uribe 2017), the paper obtains three propositions: (i) if $\gamma > \beta$ and $\delta < 1-\beta$, the target-inflation steady state is globally unique (Prop. 1, "disarming the perils"); (ii) if $\gamma > \beta$ and $\delta > 1-\beta$, the secular stagnation steady state is unique (Prop. 2); (iii) if $\gamma < \beta$ and $\delta < 1-\beta$, target-inflation and BSGU steady states coexist (Prop. 3).

Comparative statics (Table 1) reverse sign across the two traps: government spending, neo-Fisherian rate increases, and permanent productivity improvements have opposite effects under secular stagnation versus BSGU. A minimum-wage policy ($\gamma = 1$) is expansionary under secular stagnation and eliminates the BSGU steady state — the paper's proposed "robust" policy.

The quantitative section estimates a small-scale New Keynesian model (An–Schorfheide) log-linearized around each of the two stagnation steady states, using Japanese output, consumption, and inflation for 1995:Q4–2012:Q4 with $R_t = 1$ imposed. Indeterminacy in the BSGU case is handled via Bianchi and Nicolò (2017). Marginal data densities are $-280.9$ (BSGU) versus $-286.2$ (secular stagnation); the BSGU advantage disappears entirely when the sunspot–fundamental correlations are restricted (Table 5), and is driven almost wholly by $\mathrm{corr}(\epsilon_\nu, \epsilon_\zeta) = 0.93$.

---

## 2. Importance and originality

The core question — can one distinguish expectations-driven from fundamentals-driven stagnation, and does the distinction matter for policy? — is important and well posed. The observation in the introduction that the two narratives "have only been analyzed in separate theoretical frameworks" (p. 2) is accurate and the unification is a genuine service to the literature.

The two most valuable and, to my knowledge, original contributions are:

1. **The "curse of flexibility" / Proposition 1.** The demonstration that a sufficiently high lower bound on steady-state deflation eliminates the BSGU steady state *even with long-run money non-neutrality* is a clean and useful corrective. The related observation in Section 2.4.5 — that Schmitt-Grohé and Uribe's (2017) zero intercept in the DNWR function is doing essential work, and that the textbook BSGU analysis "is not complete without sketching out the assumptions on long-run nominal rigidities" (p. 23) — is a genuine insight that should be more widely appreciated. This alone justifies publication of the theoretical section somewhere.

2. **The equilibrium-selection finding.** That the ranking of the two hypotheses *flips* depending on whether sunspot–fundamental correlations are estimated or restricted to zero (Table 5, Figure 9) is a striking and honest result with implications well beyond this paper. It connects to Lubik–Schorfheide (2003, 2004), Canova–Gambetti (2010) and Justiniano–Primiceri (2008), and the ZLB application is new.

Where the paper *over*-claims originality is the modified Euler equation itself. The paper acknowledges Michaillat–Saez (2018), Michau (2018), Ono–Yamada (2018), Feenstra (1986), Fisher (2015), Canzoneri–Diba (2005), Calvo–Végh (1995), Lahiri–Végh (2003) — an impressively complete set of antecedents. But having acknowledged them, the abstract's framing ("We theoretically explore long-run stagnation at the zero lower bound in a representative agent framework") reads as more novel than it is. The paper should state plainly and early that the *device* is borrowed and that the contribution is (a) the comparison, (b) the role of long-run nominal rigidity, and (c) the estimation.

---

## 3. Relationship to the literature

Broadly good coverage, with a few gaps and one important tension.

**The tension.** Footnote 15 (p. 20) concedes that in Benigno–Fornaro (2018) there is *perfect* downward nominal rigidity and yet a BSGU-type stagnation trap exists, and that in Heathcote–Perri (2018) the same is true because of precautionary savings. Footnote 19 (p. 32) concedes that the quantitative model itself has a *third*, locally determinate, zero-rate steady state (point C in Figure 7) that the authors decline to analyze. Taken together these admissions substantially qualify the paper's headline result. Proposition 1 is not "disarming the perils" in general; it is disarming them *in a representative-agent model with a linear long-run Phillips curve and exogenous growth*. I would ask the authors to move footnote 15 into the main text, adjacent to Proposition 1, and to state the scope condition explicitly in the abstract and introduction.

**Missing engagement.** (i) The paper's definitional move — identifying "secular stagnation" with local determinacy and "expectations-driven trap" with indeterminacy (Section 6) — is a *definition*, not a result, and it is not obviously the definition used elsewhere. In Eggertsson–Mehrotra–Robbins (2019) the substantive content of secular stagnation is a permanently negative natural rate arising from demographics, inequality and deleveraging; determinacy is a by-product. The paper should defend the re-definition or soften it. (ii) The Japanese ZLB literature is thin: Iiboshi–Shintani–Ueda (2018) and Fujiwara et al. (2016) are cited only for the natural-rate target, and Aruoba–Cuba-Borda–Schorfheide (2017b) — the closest empirical antecedent — is not compared to in terms of results or fit. Since ACS (2017b) estimate a two-regime model for Japan with regime *switching*, a direct comparison of conclusions is warranted. (iii) Hansen (1939) is in the reference list but never cited in the text.

---

## 4. Validity of the theoretical argument

The propositions appear correct *given* the assumed functional forms, and the AD–AS geometry (Figure 2) is an effective expositional device. Several concerns:

**4.1 Proofs are incomplete in the submitted manuscript.** The local determinacy claims in Propositions 2 and 3 — which are the analytical *foundation* of the entire paper, since determinacy is the definitional difference between the two traps — are deferred to an "online appendix" that is not provided. The statement that determinacy "is equivalent to the AD curve being steeper than the AS curve at the stagnation steady state" (p. 12) is intuitive but is asserted, not shown, and is not obviously general (it depends on the wage-adjustment dynamics, not just steady-state slopes). Similarly, Propositions 4–6 in Appendix C carry the note "Proofs available upon request" (p. 50). For a paper whose central claim is a determinacy dichotomy, this is not acceptable; the proofs must be in the paper.

**4.2 The results are knife-edge in an economically opaque way.** The threshold conditions are $\gamma \gtrless \beta$ and $\delta \gtrless 1-\beta$. The first compares a wage-indexation parameter to a discount factor — two objects with no natural common unit. The illustrative calibration uses $\beta = 0.77$ (footnote 7, p. 10), which at quarterly frequency implies a ~135% annual real rate. The authors are candid about this in Section 2.4.5 (p. 23): "in the textbook models, $\beta$ is usually chosen to lie in the range of 0.99–0.999... In order to eliminate the BSGU steady state, one needs to assume somewhat extreme form of downward wage rigidity." This is an honest admission, but it is also a serious problem for Proposition 1's practical relevance: at $\beta = 0.99$, eliminating the BSGU trap requires $\gamma > 0.99$, i.e. essentially *complete* downward rigidity, which is close to the Benigno–Fornaro case where the result fails anyway. The claim that "the model with $\delta > 0$ has desirable quantitative features" needs to be substantiated: what value of $\gamma$ is required at $\beta = 0.99$ and the calibrated $\delta = 0.132$, and is that value consistent with micro evidence on wage rigidity (e.g., the Japanese evidence)?

**4.3 The linearity of the long-run AS curve is doing all the work and is unmotivated.** Proposition 1's proof turns on "the AS curve is linear for values of inflation less than one (by functional form assumption)" plus strict convexity of AD. This is a pure functional-form result. The quantitative model with Rotemberg pricing gives a *nonlinear* AS curve, and precisely because of that nonlinearity a third steady state (point C) appears. That is, the analytical result is fragile to exactly the modification the authors make for the quantitative work. This should be confronted head-on rather than relegated to footnote 19.

**4.4 Uzawa–Epstein derivation.** Section 2.4.1 derives the wedge from endogenous discounting with $\beta'(C) > 0$, i.e. *decreasing* marginal impatience. The paper notes (p. 16) that increasing marginal impatience is the standard assumption for stability, cites Das (2003), and asserts that "Because we do not allow for accumulation in our model, a stable steady state solution exists." This is asserted rather than shown. Given that the paper's whole point is about determinacy, a claim that a preference specification known to threaten stability is benign here deserves a proof, not a sentence. Also, the mapping $\beta(C) = (\beta R/\Pi + \delta C)/(R/\Pi)$ makes the discount factor a function of the *interest rate*, which is odd for a preference parameter and undercuts the "observational equivalence" claim away from steady state. The footnote 4/9 promise to "compare the dynamics implied by different assumptions in detail" in "ongoing work" means that the observational-equivalence claim is, in this paper, a steady-state claim only. Say so.

**4.5 The determinacy dichotomy may be an artifact.** A deeper conceptual worry: the paper's two steady states differ in determinacy, but in the modified-Euler model the AD curve at the ZLB is upward-sloping with slope $1/\delta$, while the textbook AD is flat. Determinacy at the stagnation point is then essentially a statement about which curve is steeper — i.e., about $\delta$ and $\gamma$ jointly. It is therefore possible to construct parameterizations in which a *negative*-natural-rate steady state is indeterminate or a *positive*-natural-rate ZLB steady state is determinate (indeed, point C in Figure 7 is exactly the latter). If so, "secular stagnation = determinate" and "BSGU = indeterminate" are not robust labels, and the mapping from determinacy to the *economics* (fundamentals vs. expectations) breaks down. The authors should characterize the full parameter space rather than three illustrative cases.

---

## 5. Data and measurement

This is the weakest-documented part of the paper.

- **Sources and transformations are not described.** Section 5.1 says only that the authors "use data on output, consumption and inflation from Japan." There is no statement of the source database, the price index used for inflation, whether output and consumption are per capita, whether they are in levels, growth rates, or gap form, how they are detrended, or how the observables map to the model's stationary variables $\tilde{Y}_t, \tilde{C}_t, \Pi_t$. The measurement equations are not written down. This must be fixed; as it stands the estimation is not replicable.

- **Three observables, three structural shocks + one sunspot.** Under BSGU the model has four shocks and three observables. This is not stochastically singular, but it means the sunspot shock and its correlations are identified only through cross-equation restrictions, and identification deserves discussion (see §6).

- **Sample boundaries.** Why 1995:Q4–2012:Q4? The lower bound is presumably when the call rate first fell below 25bp, but the upper bound (2012:Q4) coincides with the start of Abenomics and the 2013:Q2 inflation target adoption, which the paper mentions on p. 30. Fine, but state the reasoning. Also, Figure 1's Japan panel is indexed to 1994:Q1 while the estimation starts 1995:Q4; reconcile.

- **Figure 1's "trend."** A backward-looking 10-year moving average of GDP growth is a defensible descriptive device but it mechanically bends toward realized growth, so the visual "output remains stagnant" gap is partly constructed. This is a minor presentational point but the figure is used rhetorically in the opening paragraph.

- **Calibration targets.** The natural-rate targets ($-1\%$ annual for secular stagnation, $0\%$ for BSGU) are drawn from Fujiwara et al. (2016) and Iiboshi et al. (2018). But Table 3 reports the *implied* natural rate as $-1.1$ for secular stagnation, and $\Pi^*$ is listed as $1.0$ in the text (p. 30, "we choose a zero inflation target $\Pi^*=1$") but as $1.0025$ in Table 2. This inconsistency needs correcting, and it matters: Section 5.4 says "the inflation target is fixed at 1%," which contradicts both. Please reconcile Table 2, p. 30, and p. 39.

- **$\beta = 0.89$ is fixed "for the sake of transparency"** (p. 31). At quarterly frequency this is a ~57% annual discount rate. It is not transparent why this is acceptable; it matters because $\beta$ appears in the threshold $\gamma \gtrless \beta$ and in the Euler equation dynamics, and because the reported $\delta \approx 0.13$ then implies $(1-\delta)/\beta$ near unity essentially by construction. A robustness exercise at $\beta = 0.99$ (with $\delta$ re-solved) is essential.

---

## 6. Empirical strategy, identification, inference

**6.1 The maintained assumption of a permanent trap.** The paper assumes agents believe the ZLB binds forever, pegs $R_t = 1$, and does "not allow for transitions between steady states" (p. 34). The authors are upfront about this and offer a reasonable defense (existing models "require agents to expect recovery in the medium run"). But the cost is large and should be quantified. Japanese agents during 1995–2012 did *not* uniformly expect a permanent trap: the BoJ exited the ZLB in 2000 and 2006, and JGB forward rates embedded nonzero exit probabilities. Imposing $R_t=1$ with certainty for 69 quarters is a strong misspecification, and it is imposed *identically* on both models, so it is not obvious in which direction it biases the model comparison. At minimum, (i) discuss the 2000 and 2006 exits and whether the sample should be split; (ii) discuss how ACS (2017b), who allow switching, compare.

**6.2 The model comparison is not a like-for-like comparison.** This is my most serious empirical concern. The BSGU specification estimates ten parameters; the secular stagnation specification estimates six (p. 35). The extra four are the sunspot standard deviation and three sunspot–fundamental correlations. The marginal data density is supposed to penalize parameters, but:

- The priors are not comparable in informativeness. The correlations get $U(-1,1)$ priors — "uninformative" in the authors' words — while the sunspot volatility gets $IG(0.03, 2)$. Marginal likelihoods are notoriously sensitive to prior scale for parameters that are near-unidentified under the null. Given that the *entire* BSGU advantage ($-280.9$ vs $-286.2$, i.e. a log-Bayes factor of 5.3) evaporates when $\mathrm{corr}(\nu,\zeta)=0$ is imposed ($-296.4$), and *reverses* when all correlations are zeroed ($-332.0$), the result is being driven by one parameter estimated at $0.93$ with a flat prior. A prior sensitivity analysis is mandatory.

- More fundamentally: the BSGU model nests a richer shock covariance structure than the secular stagnation model. A fair comparison would allow the secular stagnation model comparable flexibility — e.g., correlated fundamental shocks, or an additional measurement-error/demand shock. As currently constructed, the reader cannot tell whether the data prefer *indeterminacy* or merely prefer *four shocks over three*. This is, in my view, the central weakness of Section 5, and it directly threatens the abstract's claim that "the BSGU trap narrative best fits the Japanese malaise."

**6.3 What does $\mathrm{corr}(\epsilon_\nu,\epsilon_\zeta) = 0.93$ mean?** The paper reports this and notes it drives the fit, but offers no economic interpretation. A near-perfect correlation between a markup shock and a sunspot is, on its face, a symptom of the sunspot absorbing residual variation in the inflation equation rather than of a meaningful expectational mechanism. Since the paper's own Section 5.4 conclusion is that "sunspot shocks in isolation are not enough" and that "what makes the BSGU a better fit is the different propagation of fundamental shocks under indeterminacy," the honest reading may be that the BSGU specification wins because it has an extra degree of freedom in the Phillips curve. The authors should either provide an economic interpretation or substantially soften the conclusion.

**6.4 Identification.** No discussion of identification is offered. Given four shocks, three observables, a peg on $R_t$, and a sunspot whose only role is through expectational errors, the reader needs evidence that $\sigma_\zeta$ and the correlations are identified separately from $\sigma_\nu, \rho_\nu$. Standard diagnostics (prior vs. posterior plots for all parameters, identification checks à la Iskrev or Komunjer–Ng, a Monte Carlo experiment recovering known parameters from simulated data) would help. Note that $\rho_\nu$ posteriors are near-identical across models ($0.18$ vs $0.17$) with wide bands including small values, consistent with $\nu_t$ being close to i.i.d. and hence hard to distinguish from a sunspot.

**6.5 Marginal likelihood computation and MCMC diagnostics.** No information is given on how the marginal data density was computed (modified harmonic mean? Chib–Jeliazkov? Sequential Monte Carlo?), chain lengths, burn-in, acceptance rates, or convergence diagnostics. Given that log-Bayes factors of ~5 are being used to adjudicate between economic narratives, numerical accuracy matters. Herbst–Schorfheide (2016) is cited; their diagnostics should be reported.

**6.6 Log-linearization around a ZLB steady state.** The paper log-linearizes around each stagnation steady state and imposes $R_t = 1$ throughout, so the ZLB is not an inequality constraint but a peg. This is internally consistent, but the paper elsewhere (footnote 3, citing Eggertsson–Singh 2018) stresses that log-linear approximations at the ZLB can be badly misleading. There is an unaddressed tension: the authors use the log-linear solution precisely where their own cited work cautions against it. Some quantification of approximation error — e.g., comparing the nonlinear steady state and a nonlinear solution for a subset of parameters — would strengthen the section considerably.

**6.7 Impulse responses (Figure 8).** The panels are unlabeled in the manuscript text; I cannot tell which row is output and which inflation, nor which column corresponds to which shock. The discussion in Section 5.3 attributes the markup-shock result to "Higher markups put upward pressure on nominal wages" — in this model there are no nominal wages (labor is competitive; rigidity is in prices via Rotemberg). Please correct or clarify the mechanism.

---

## 7. Do results support the conclusions?

Partially.

- **Supported:** the existence results (Props. 1–3), the AD–AS characterizations, the sign reversals in Table 1, and the finding that equilibrium selection changes the model ranking. The last of these is well supported and is arguably the paper's most robust empirical contribution.

- **Over-claimed:** (i) the abstract's "a minimum wage policy is expansionary and robust to the source of stagnation." The minimum-wage result is derived in a model with inelastic labor supply, no minimum-wage-induced rationing beyond the assumed DNWR function, and $\gamma = 1$ interpreted as a minimum wage. There is no welfare analysis, no labor-demand response, and no quantitative counterpart in the estimated model. Glover (2018) is cited but the differences are not discussed. "Robust" is too strong for a two-equation steady-state comparative static. (ii) The abstract's implication that BSGU is the preferred Japan narrative, given §6.2 above. (iii) "This is the first paper to quantitatively compare the two stagnation hypothesis for Japan" is repeated three times (pp. 4, 41, and abstract-adjacent); once suffices, and the claim should be qualified relative to ACS (2017b).

- **Unaddressed:** Table 1's neo-Fisherian row. The claim that raising $R$ is expansionary at the BSGU steady state follows from Section 2.5.2, but the modeling device — a permanent increase in the Taylor-rule *intercept* $a$ that simultaneously raises the effective lower bound — is unusual and deserves justification. In particular, the AD equation $Y = \delta^{-1}[1 - \beta(a+R)/\Pi]$ treats $a+R$ as the relevant rate while the ZLB kink "does not have any effect on the placement of the kink." This needs a clearer statement of what policy is being contemplated.

---

## 8. Robustness, alternatives, external validity

Essentially no robustness analysis is reported. I would want to see, at minimum:

1. Prior sensitivity for the sunspot parameters (§6.2).
2. A secular stagnation specification with comparable shock flexibility (§6.2).
3. Sensitivity to $\beta$ (0.89 vs. 0.99) and to the natural-rate target. Figure 9 partially addresses the latter and is helpful; extend it to $\beta$.
4. Sensitivity to the fixed $\eta, \nu, \tau, \Pi^*, g^*$ (Table 2), several of which (especially $\tau = 0.95$ and $\eta = 0.85$) directly affect the Euler and Phillips curves.
5. Sample splits around the 2000 and 2006 ZLB exits.
6. An alternative-explanations discussion. Persistent Japanese stagnation has been attributed to demographics, TFP slowdown, zombie lending, and corporate balance sheets. The paper's three shocks (government spending, markups, TFP growth) cannot speak to most of these, and the paper's narrative choice is therefore between two hypotheses within a narrow class. Acknowledge this.
7. External validity: the paper motivates with the US and euro area (Figure 1) but estimates only Japan. Given that Figure 1 shows much shorter ZLB spells for the US and euro area, the permanent-trap assumption is even harder to defend there. Either add a country or drop the broader claim.

---

## 9. Clarity, organization, presentation

The paper is generally well written and the AD–AS device makes the theory accessible. Problems:

**Substantive presentational issues**
- The online appendix with the determinacy proofs is missing; Appendix C proofs are "available upon request." Both must be included.
- Figures 1, 2, 3, 4, 5, 6, 7, 8, 10–13: axis labels, panel titles and legends are largely absent or garbled in the manuscript as submitted. Figure 8 in particular is uninterpretable without labels.
- The measurement equations, data sources, and MCMC details are absent (§5).
- Table 3's second panel reports "Natural Rate / Inflation / Output Gap" but it is unclear whether these are targets or model-implied outcomes, and "Output Gap" is not defined.
- Table 5's column headings and the statement "In the absence of correlations or when the the correlation of markups with the sunspot are set to zero, we obtain that the data is better explained by the secular stagnation hypothesis" should be cross-checked against the reported $\mathrm{prob}(BSGU|Y_t) = 0.48$ for $\mathrm{corr}(g,\zeta)=0$, which is close to even odds rather than favoring secular stagnation.

**Consistency and typos**
- $\Pi^* = 1$ (p. 30) vs. $\Pi^* = 1.0025$ (Table 2) vs. "inflation target is fixed at 1%" (p. 39).
- Section 2.2, the natural rate is written $(1+r^*) \equiv (1-\delta_t)/\beta$ in the Taylor rule on p. 8 but the rule is indexed by a *constant* $r^*$ while eq. (6) uses $r_t^*$; harmonize.
- Equation (9) and the OLG analogue (12) are identical; say so rather than restating.
- p. 13: "When $\Pi = \gamma$, $Y_{AS} = 0 > Y_{AD}$" in the proof of Prop. 3 — should this be $<$? Compare the proof of Prop. 2, which has $Y_{AS} = 0 < Y_{AD}$ under the same condition $\gamma > \beta$. In Prop. 3 the hypothesis is $\gamma < \beta$, so the inequality direction flips; please verify and make explicit which inequality is used where, since the propositions hinge on it.
- Epstein (1983) and Uzawa (1968) appear in the references but Uzawa–Epstein preferences are discussed without citing them at the relevant point; Hansen (1939) is never cited in text.
- "the two-stagnation hypothesis" (p. 41) → "two stagnation hypotheses"; "hypothesis" is used for plural in several places.
- Footnote 12's parenthetical about Garga–Singh (2016) is tangential; consider cutting.
- The introduction is long (5 pp.) and repeats the equilibrium-selection result three times. Tighten.

---

## 10. Summary of principal requests

**Essential**
1. Include the determinacy proofs (Props. 2, 3) and the Appendix C proofs in the paper.
2. Provide full data documentation: sources, transformations, measurement equations.
3. Make the model comparison like-for-like: allow the secular stagnation model comparable shock flexibility (e.g., correlated fundamentals or a fourth shock), and report prior sensitivity for $\sigma_\zeta$ and the correlations. Revise the abstract's claim about BSGU accordingly.
4. Report MCMC and marginal-likelihood computational details and convergence diagnostics.
5. Resolve the $\Pi^*$ and $\beta$ inconsistencies; add robustness at $\beta = 0.99$.
6. Move footnote 15 (Benigno–Fornaro, Heathcote–Perri counterexamples) into the main text next to Proposition 1 and state the scope of the "disarming the perils" result explicitly.
7. Label all figures properly; fix Figure 8's mechanism discussion (no nominal wages in the quantitative model).

**Strongly recommended**
8. Discuss identification of the sunspot parameters and provide an economic interpretation of $\mathrm{corr}(\epsilon_\nu,\epsilon_\zeta)=0.93$.
9. Analyze or at least characterize the third steady state (point C, Figure 7) rather than deferring it; it bears directly on whether the determinacy dichotomy is robust.
10. Defend (or soften) the definitional identification of secular stagnation with local determinacy.
11. Address the 2000 and 2006 ZLB exits and compare conclusions to Aruoba, Cuba-Borda and Schorfheide (2017b).
12. Soften the "robust minimum wage policy" claim, or support it with a welfare analysis and a quantitative counterpart.

---

## 11. Assessment

The theoretical contribution — that the existence of the BSGU steady state depends on assumptions about *long-run* nominal rigidity, and that this has been under-appreciated — is genuine, clean, and worth publishing. The equilibrium-selection result is the most interesting empirical finding and is honestly reported. Against this, the analytical results are more parameter-specific than the framing suggests (and are undercut by counterexamples the authors themselves cite), the proofs are absent, the data documentation is inadequate for replication, and the headline model-comparison result is confounded by an asymmetric shock structure across the two specifications.

With the essential revisions above — particularly (1), (2), (3) and (6) — I think this could be a solid contribution. Without a like-for-like model comparison, however, the paper's central empirical claim about Japan should not stand.