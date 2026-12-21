# Referee Report

**Manuscript:** "Fiscal Stimulus under Sovereign Risk" (Bianchi, Ottonello, and Presno; IFDP 1257, September 2019)

---

## 1. Summary

The paper asks why fiscal policy is procyclical in many countries, especially those that cannot use monetary policy, even though standard Keynesian reasoning prescribes countercyclical spending. Its answer is sovereign default risk.

**Empirical contribution (Section 2).** Using WDI data for about 100 countries (1990–2016), the authors show that the correlation between HP-filtered real government consumption and GDP rises with sovereign risk.

- Risk is measured mainly by the minimum S&P rating a country received over the sample.
- Relative to countries always rated A or above, "high-risk" countries have correlations about 0.46 higher and "medium-risk" countries about 0.30 higher (Table 2).
- The gap survives income controls and, in a smaller subsample, institutional and macroeconomic controls.
- Robustness checks use default incidence (Tables 14–15).

**Theoretical contribution (Sections 3–4).** The model is a small open economy with:

- downward nominal wage rigidity (a constant minimum wage in tradables) and a peg;
- hand-to-mouth households with imperfect unemployment insurance (Lemma 1 aggregates this into an inequality wedge Ω(h));
- a fixed proportional income tax and non-negative lump-sum transfers;
- long-term defaultable debt in the Eaton–Gersovitz/Chatterjee–Eyigungor tradition.

The government chooses spending, borrowing and default in a Markov equilibrium. The first-order condition (21) splits the spending margin into "Samuelson," "stimulus" and "austerity" terms. Proposition 1 shows that with linear technology and lump-sum taxes, full employment is always optimal.

**Quantitative contribution (Section 5).** In a Spain calibration:

- Without default risk, optimal spending is strongly countercyclical (corr = −0.81) and unemployment is very stable.
- With default risk, spending is strongly procyclical (corr = 0.72), and unemployment volatility is close to the data.
- Optimal policy depends on the debt level: stimulus at low debt, austerity at intermediate/high debt, default at very high debt.

**Policy contribution (Section 6).**

- Externally imposed current spending cuts weakly raise default incentives (Proposition 2).
- One-period-ahead commitments to future cuts ("fiscal forward guidance") lower current spreads, allow more stimulus today, and raise welfare by about 0.08%.

**Overall assessment.** The question is first-order. Integrating a Keynesian stabilization motive into a quantitative sovereign default model is a natural and valuable step beyond Cuadra–Sanchez–Sapriza (2010) and Na et al. (2018). The model is elegant, the trade-off is clearly framed, and the debt-dependence and forward-guidance results are interesting.

However, I have concerns in four areas:

- **Empirics:** the evidence is weakly connected to the mechanism, and there are internal inconsistencies in the reported results.
- **Mechanism:** the procyclicality result appears to rest substantially on the restricted tax instruments, not on default risk per se.
- **Counterfactual:** the risk-free comparison changes the discount factor dramatically.
- **Policy results:** the austerity and forward-guidance results are partly mechanical and quantitatively small.

There are also many presentation inconsistencies. I detail these below.

---

## 2. Major Comments

### 2.1 What exactly generates procyclicality: default risk or the absence of tax instruments?

Proposition 1 (Section 4.2) shows that with lump-sum taxes (and α = 1), full employment is optimal *in every period*. The proposition does not exclude default risk, so this holds even in the economy with defaultable debt.

This implies the central result is really a joint result. Default risk makes *debt-financed* stimulus costly. Procyclicality then arises only because:

- the tax rate τ is fixed;
- lump-sum taxes are ruled out (T ≥ 0 with a lower bound of zero);
- so stimulus can only be debt-financed.

In a peg with DNWR, a tax-financed (or balanced-budget) expansion has real effects. This is precisely the logic used in the proof of Proposition 1. The abstract and introduction ("Financing a fiscal stimulus is costly for risky countries…") understate how much the result depends on this restriction.

I would ask the authors to:

- **(a) State the role of limited tax instruments upfront.** Discuss the empirical and institutional rationale for treating τ as fixed over the cycle. Southern European governments in fact raised taxes substantially during 2010–2013.
- **(b) Report a version with partial tax flexibility.** For example, allow τ to be chosen each period subject to a distortion or convex collection cost. This would show how much of the gap between −0.81 and 0.72 survives.
- **(c) Explain the calibration of τ.** It is calibrated to the *volatility* of spending relative to GDP (Table 3), even though τ is a level parameter. How τ disciplines a second moment needs explanation. Given its centrality, a comparative static in τ would help.

### 2.2 The risk-free counterfactual changes β from 0.907 to 0.998

The headline comparison (Table 4) contrasts a risk-free economy with β = 0.998 against a default economy with β = 0.907 (Table 16). This raises three problems.

1. **Is the risk-free economy well defined?** With r = 0.02, β(1 + r) ≈ 1.018 > 1. In a standard incomplete-markets SOE this implies asset accumulation, not a stationary debt-to-GDP ratio of 22.4%. Please explain what pins down the ergodic debt distribution there: very long simulations, transitional dynamics, or an implicit borrowing limit? Footnote 25's 100,000-period burn-in suggests near-unit-root debt dynamics. The authors should demonstrate that the reported moments are stationary.
2. **Two changes at once.** The comparison conflates removing default risk with a large change in impatience. A cleaner decomposition would be useful: keep β = 0.907 and remove default (with a natural or ad hoc debt limit), or keep β fixed and vary the default cost.
3. **Contradictory descriptions of the recalibration.**
   - Footnote 25 says the discount factor and *tax rate* are recalibrated.
   - Footnote 27 says the discount factor and *utility weight on government spending* are recalibrated.
   - Table 16 shows ψ_g = 0.02 in both economies.

   Please reconcile.

### 2.3 Connecting the empirical evidence to the mechanism

The empirical section is explicitly descriptive (Section 2.2, last paragraph). That is acceptable, but several features make it a weak test of the proposed mechanism.

- **(a) Reverse causality and a mechanically endogenous measure.**
  - The *minimum* rating over 1990–2016 is plausibly an outcome of procyclical policy. Procyclical spending amplifies volatility (and output volatility enters Table 13 with a very large coefficient), which raises default risk.
  - A within-sample minimum of an outcome is especially prone to this.
  - Using initial-period or pre-sample ratings, or ratings before major crisis episodes, would help.
- **(b) The model's prediction is about time variation.** Section 5.3 emphasizes state dependence: the same country stimulates at low debt and contracts at high debt or high spreads. A panel test would be far more informative than a cross-section of 98 country-level correlations. For example, regress spending growth (or cyclical G) on the output gap interacted with lagged spreads, ratings, or debt, with country fixed effects. This would exploit within-country variation and partly address fixed confounders.
- **(c) The exchange-rate regime is missing.** The model assumes a peg, and the mechanism relies on it (footnotes 17 and 19). Yet many high-risk countries in Table 8 float or had flexible regimes for much of the period. The authors should:
  - control for the exchange-rate regime (e.g., Ilzetzki–Reinhart–Rogoff classification), and/or
  - show the risk–procyclicality relationship separately for pegs/currency unions.

  If the relationship is just as strong under floats, that is informative about whether the Keynesian-peg channel is what drives the data.
- **(d) Inference and sample.**
  - The standard-error type is not reported; robust errors at minimum.
  - The dependent variable is an estimated correlation from about 27 annual observations. It carries substantial, heteroskedastic sampling error, and Fisher-z transformation or weighting should be considered.
  - The fully controlled specification (column 4) drops from 98 to 59 countries. Please report column (1) on the 59-country sample so readers can separate selection from the effect of controls.
  - Output volatility is arguably a "bad control" (an outcome of both procyclicality and default risk). Show column (4) with and without it.
- **(e) Alternative explanations.** Several established explanations predict the same correlation and deserve more direct treatment:
  - procyclical capital flows and market access (Kaminsky–Reinhart–Végh);
  - tax-base volatility (Talvi–Végh);
  - commodity dependence (Céspedes–Velasco).

  The fuel-production control only partly addresses the last. A brief discussion of observational equivalence is warranted, along with what the authors' mechanism predicts that these do not. The answer may be that sensitivity of G to output varies with spreads *within* country.

### 2.4 Internal inconsistencies in the empirical results

Several reported numbers do not match each other. These need careful checking.

- **Table 15 duplicates Table 14.** Every coefficient, standard error, observation count and R² in Table 15 (number of default episodes) is identical to Table 14 (default dummy). This is implausible and looks like a copy error.
- **Table 13 contradicts its own notes.** The notes say column (1) excludes the sovereign-risk variables. Yet the row "Variables of sovereign risk included" reads "Yes" for column (1), and column (1)'s N = 59 and R² = 0.52 match Table 2, column 4 (which includes them). Column (2) has N = 66. The labeling appears reversed, and the sample difference is unexplained.
- **High-risk mean correlation.** The text says the average for high-risk countries is 0.41 (Section 2.2), but Table 8 reports a mean of 0.46.
- **Rating thresholds are stated inconsistently.**
  - Section 2.1 describes low risk as "always receiving a rating above A."
  - The regression description says "above or equal to A."
  - Medium risk is "below A but above B" in Section 2.2 and Table 2's notes, but "above or equal to B" in Table 9 and Table 12.

  Please fix definitions and confirm the classification.
- **Spain's correlation differs across tables.** Spain's spending–output correlation is 0.20 in Table 9 but 0.46 in Table 4. Presumably this reflects different detrending (HP(100) vs. log-quadratic, footnote 28) and different periods. Using different filters for the cross-country facts and for model validation is itself a concern. Please report the model statistic under the same filter used in Section 2, and vice versa.
- **Units of the coefficients.**
  - The introduction calls the differences "between 30% and 50% higher." These are differences in correlation coefficients of 0.30–0.46, not percentage increases.
  - Similarly, "0.2 percentage points larger" (Section 2.2) should be "0.2 higher correlation."

### 2.5 Calibration and model fit

- **Unemployment target.** The minimum wage w̄ is calibrated to a 2.5 percentage-point rise in unemployment in the two years before default (based on Spain 2011 vs. 2009–2010). This is a small target relative to the Spanish experience the introduction emphasizes (Figure 1). Meanwhile the high-debt impulse response produces roughly 8 pp. Please justify the target and show sensitivity of the main results to w̄.
- **Constant nominal floor.** The floor is constant rather than lagged-wage-dependent (footnote 16). Unemployment therefore arises whenever demand falls below a fixed level, and no wage normalization ever occurs. This likely affects the persistence of slack and hence the value of stimulus. A robustness check with partial wage adjustment would be informative.
- **Moments that should be reported:**
  - the default frequency and the probability of a crisis in the calibrated economy;
  - the share of time with unemployment.

  Spain did not default. The model is calibrated to average spreads of 1.05%, so the reader needs to know how frequently "Spain" defaults in the model.
- **Untargeted moments fit imperfectly.**
  - corr(GDP, spreads) is −0.95 vs. −0.38 in the data.
  - σ(spreads) is 0.7 vs. 1.4.
  - σ(GDP) is 4.3 vs. 3.5.
  - σ(unemployment) is 5.6 vs. 4.1.

  The overly tight link between spreads and output suggests the trade-off may be stronger in the model than in the data. This deserves discussion.
- **Debt measure.** Using *external* general government debt (22.8%) as the debt target is standard in this literature. But the narrative in Section 5.3 ("government debt did not exceed 20% of GDP") should state that it refers to this measure, since gross public debt was substantially higher.
- **Size of the stimulus channel.** Fiscal multipliers exceed 2 over much of the state space (footnote 31; Figure 5 also shows negative values near −1 that are not explained). Since the argument is "procyclicality even with large multipliers," large multipliers make the result conservative in one sense. However, they also inflate the welfare cost of the Samuelson rule (3.5% of permanent consumption, which is large by the standards of this literature). Please:
  - decompose this welfare number into the aggregate-demand and insurance (Ω) components;
  - show sensitivity to α, ξ and κ;
  - clarify how debt and the bond price schedule are determined under the Samuelson rule (re-solved equilibrium or fixed schedule);
  - correct the description of the alternative as replacing "the optimal countercyclical spending," since under default risk the optimal policy is procyclical.

### 2.6 Theory: sign claims and modeling choices

- **Sign of ∂Ω/∂h.** Following the derivation in Appendix B, Ω(h) = [h + (1−h)κ^{1−σ}] / (h + (1−h)κ)^{1−σ} equals 1 at h = 1 and exceeds 1 for h < 1 when σ = 2. Because u < 0 when σ > 1, welfare uΩ falls with inequality when Ω is larger. So for σ > 1, ∂Ω/∂h < 0, contrary to the statement after Lemma 1 (∂Ω/∂h > 0, ∂Ω/∂κ > 0). The economic conclusion is presumably right, but the sign statements should be expressed in terms of welfare or conditioned on σ.
- **Default costs.** Default costs are in utility, and footnote 15 justifies equivalence with output costs only under log utility, whereas σ = 2. In a Keynesian model, output costs of default would interact with the demand channel. Default could, for instance, reduce nontradable output or tradable income and worsen slack, which matters for the relative attractiveness of default vs. austerity. Some discussion or a robustness check would be valuable.
- **Omitted channels.** These would sharpen the trade-off and are central to the Eurozone narrative:
  - sovereign-to-private spread pass-through (Corsetti et al.; Bocola);
  - rollover/self-fulfilling crises.

  At minimum, discuss how they would affect the quantitative conclusions.
- **Notation and signs in the constraints.**
  - Equation (14) should read ζ_t rather than (1 − ζ_t).
  - In problem (19), the resource constraint shows "+δb" where "−δb" is required.
  - The tax T appears with opposite sign conventions in (8) versus the lump-sum transfers later.
  - Problem (20) uses T ≥ T̲ while (19) uses T ≥ 0.

  Please make these consistent.

### 2.7 Section 6: policy experiments

- **Proposition 2 is close to tautological.**
  - The first part follows directly from adding a constraint to the repayment problem.
  - The second part relies on driving ḡ toward zero under an Inada condition.
  - The statement "V^{R,Austerity}(y, b; 0) = V^R(y, b)" is incorrect as written; zero spending is not the unconstrained problem.

  The economically interesting content is quantitative (Figure 7). I suggest:
  - recasting the proposition more modestly;
  - recognizing that real-world austerity programs come bundled with official financing at below-market rates. A program combining imposed cuts with a bailout loan would deliver a much more relevant comparison, and the "backfire" result may not survive.
- **The claim that "both the government and investors are ultimately worse off" (Section 6.1)** is not demonstrated. Please show bondholder value under the imposed cut.
- **Fiscal forward guidance:**
  - *Small gains.* The maximum welfare gains (0.075–0.088%) are small, especially relative to the 3.5% Samuelson comparison. Figure 10 shows negative gains over a substantial part of the state space. The conclusion that such guidance "can be very effective" should be tempered.
  - *Who enforces the commitment.* In a Markov environment it is unclear who enforces the one-period commitment. If it is a third party, how is it credible? What happens if the government defaults at t + 1 to escape the cut? The text notes that next-period default risk *rises*.
  - *Relation to debt dilution.* The mechanism operates through long-term-debt dilution. The relationship to Hatchondo–Martinez–Sosa-Padilla's debt/spread rules should be made explicit, including a comparison of the gains to those of a debt-brake rule.
  - *Optimization over the window.* The state-contingent window [−22%, +3%] is described as "selected to maximize welfare." Please document the search, as Figure 11 is not obviously at an interior optimum on the left panel. Fix the unit error "[−0.22%, 0.03%]."

---

## 3. Minor Comments

1. **Figure 3 discussion.** The text refers to panel (a) for unemployment and to a non-existent "panel h" for borrowing. Unemployment is panel (b) and borrowing is panel (f).
2. **Figure 6.** The notes say solid red is 75% of steady-state debt and dashed blue is steady-state debt. The text says dotted black is 25% below and solid red 25% above. Please harmonize. Also, taking cross-sectional medians over paths that include default episodes mixes regimes; consider conditioning on repayment or reporting both.
3. **Table 5.** The column headers list "Current spending cut" first, while the notes describe column 1 as the promised non-state-contingent cut. Please reconcile.
4. **Footnote 22.** "The intertemporal elasticity of substitution equals the intertemporal elasticity" should presumably read "intratemporal equals intertemporal" (ξ = 1/σ = 0.5).
5. **Table 3 vs. text.**
   - α is attributed to Uribe (1997) in the text but to Uribe and Schmitt-Grohé (2017) in Table 3.
   - The autarky spell is "six years" in the text vs. "5.5 years" in Table 3.
6. **Sample periods.** Footnote 25 matches subsamples to "1980–2012," while the calibration data span various windows (1980–2011, 1996–2015, 2000–2015; Appendix C.2). Clarify which period the model moments are meant to replicate.
7. **Footnote 18.** The claim that the complementary slackness condition "does not bind" should be shown, at least briefly.
8. **Figure 4 / footnote 29.** The explanation for the spending increase near the default threshold ("runs a fiscal surplus") is unclear and needs elaboration.
9. **Numerical method (Appendix C.1).** The endowment grid (21 points) and debt grid (61 points) are coarse for a long-term-debt Markov equilibrium. Report convergence diagnostics and sensitivity to grid size. Discuss whether a Chatterjee–Eyigungor-type continuous shock was used to ensure convergence of the bond price schedule.
10. **Lemma 1 proof.** "We can express tradable consumption… as c^N = c^T η^N" should read nontradable. The aggregation also requires that unemployment insurance equalizes the ratio of *total* expenditures, which should be stated.
11. **Spending measure.** The empirical spending variable is government *final consumption*, which excludes transfers and investment. This matches the model's g^N. However, the model's σ(p^N g^N)/σ(GDP) target uses nominal spending while the correlations use real spending; please be consistent.
12. **Typos.**
    - "facing a recessions"
    - "Our paper is also to a literature"
    - "phenonomenon"
    - "whiich"
    - "higer"
    - "ultimatlely"
    - "ergo dic"
    - "Hiuxin"
    - "macroeconoomic"
    - "Mart´ın" accent formatting
    - "Born, D'Ascanio…" punctuation

---

## 4. Assessment

**Strengths:**

- An important and policy-relevant question, framed around the stimulus-versus-austerity debate.
- A clean and tractable integration of DNWR-peg Keynesian mechanics into a quantitative sovereign default model with long-term debt.
- An insightful analytical decomposition (equations 21–23).
- Interesting state-dependence results that link naturally to Romer and Romer's fiscal-space evidence.
- A novel and potentially useful "fiscal forward guidance" concept.

**Weaknesses:**

- The headline quantitative contrast appears to depend heavily on (i) the absence of flexible tax instruments and (ii) a very different discount factor in the risk-free benchmark.
- The empirical evidence is cross-sectional, uses a potentially endogenous risk measure, omits the exchange-rate regime central to the model, and contains several internal inconsistencies (notably Tables 13–15).
- The policy results in Section 6 are partly mechanical (Proposition 2) and quantitatively modest (forward guidance), and they ignore the official financing that typically accompanies austerity programs.

I believe the paper can make a significant contribution once these issues are addressed. The most important revisions are:

1. Clarifying and quantifying the role of tax inflexibility (2.1).
2. A clean risk-free counterfactual (2.2).
3. A panel or within-country test of the state-dependence prediction that conditions on the exchange-rate regime (2.3).
4. A careful audit of the empirical tables (2.4).

My recommendation is **major revision**.