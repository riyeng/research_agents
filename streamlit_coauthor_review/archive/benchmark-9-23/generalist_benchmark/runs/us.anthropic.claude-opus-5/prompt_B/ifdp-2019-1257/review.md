# Referee Report

**Manuscript:** "Fiscal Stimulus under Sovereign Risk" (Bianchi, Ottonello, and Presno), IFDP No. 1257

---

## 1. Summary of the Paper

The paper asks why fiscal policy is procyclical in many countries, contrary to the textbook Keynesian prescription, and proposes sovereign default risk as a central explanation. It has two components.

**Empirical.** Using WDI data on general government final consumption expenditure and GDP for ~100–122 countries over 1990–2016, the authors construct a country-level measure of fiscal procyclicality (the HP-filtered correlation of real per capita G and Y) and relate it cross-sectionally to sovereign risk, proxied by the *minimum* S&P sovereign rating ever received (and, in robustness, by default incidence/counts). Countries with medium and high sovereign risk exhibit correlations roughly 0.30 and 0.46–0.56 higher than always-A-or-above countries (Table 2). The relationship survives controls for income per capita and a battery of institutional/macro controls.

**Theoretical/quantitative.** The authors build a small open economy with (i) downward nominal wage rigidity plus a fixed exchange rate, generating involuntary unemployment and a role for government spending in nontradables; (ii) hand-to-mouth households facing idiosyncratic unemployment risk with imperfect unemployment insurance (parameter κ), generating an inequality-reduction motive for stimulus; and (iii) Eaton–Gersovitz endogenous default on long-term external debt with a utility cost of default. A benevolent government without commitment chooses spending, transfers, borrowing, and default. Calibrated to Spain, the risk-free-debt version of the model delivers corr(G,Y) = −0.81 and near-zero unemployment volatility; the default version delivers corr(G,Y) = +0.72 and unemployment volatility close to the data (Table 4). Policy is strongly state-dependent in debt: stimulus at low debt, austerity at intermediate debt, default at high debt. Finally, the paper shows (Proposition 2) that an imposed *current* spending cut weakly reduces the value of repayment and can trigger default, whereas a *promised future* cut ("fiscal forward guidance") lowers current spreads and raises welfare, with gains of 0.075% (non-state-contingent) to 0.088% (state-contingent) of current consumption.

---

## 2. Overall Assessment

This is a well-executed, well-motivated paper on an important question, and the central idea — that the shadow price of government funds, and hence the desirability of stimulus, is endogenous to default risk — is both intuitive and quantitatively consequential. The clean juxtaposition of corr(G,Y) = −0.81 versus +0.72 across the risk-free and defaultable-debt calibrations is a striking and memorable result, and the decomposition in equations (21)–(23) is a genuinely illuminating way to organize the "Samuelson / stimulus / austerity" trade-off. The Proposition 2 result on the perverse effects of imposed austerity is a nice, sharp normative point of direct policy relevance.

My reservations are of three kinds. First, the empirical section is thin relative to the ambition of the framing, and the cross-sectional design is vulnerable to reverse causality in a way that is not adequately confronted. Second, several key quantitative results rest on modeling choices whose role is not isolated, most importantly the assumption of a *constant* nominal wage floor $\bar W$ and the near-elimination of unemployment volatility in the risk-free benchmark. Third, the welfare gains from fiscal forward guidance are small in absolute terms, and the paper does not make clear what the reader should take away from a 0.08% number.

I would view the paper as publishable in a good general-interest or leading field journal after substantial revision. Below I organize comments by the dimensions requested.

---

## 3. Importance and Originality of the Question

The question is important and the framing is effective. The procyclicality of fiscal policy in emerging markets is a first-order stylized fact (Gavin–Perotti, Talvi–Végh, Kaminsky–Reinhart–Végh, Ilzetzki–Végh), and the austerity-versus-stimulus debate during the euro crisis gave it renewed urgency. Figure 1 is a compelling motivating exhibit.

The originality claim requires more care than the paper currently exercises. Cuadra, Sanchez, and Sapriza (2010) already established that fiscal policy is procyclical in a canonical sovereign default model, as the authors acknowledge (p. 4). The genuine novelty is the *combination* with nominal rigidities, so that the model is disciplined to have large Keynesian stabilization benefits and *still* delivers procyclicality. This is a real contribution, but the paper should state it more precisely and, crucially, should *quantify* how much the nominal rigidity changes the answer relative to Cuadra et al. At present the reader cannot tell whether the +0.72 correlation is driven by default risk interacting with the Keynesian channel or simply by the standard tax-base/financing mechanism that would appear in a flexible-price sovereign default model. **I would strongly recommend adding a third column to Table 4: a flexible-wage (or very low $\bar w$) economy with default risk.** If that economy also produces corr(G,Y) ≈ 0.7, the marginal contribution over Cuadra et al. is attenuated; if it produces something meaningfully different, the paper's claim is strengthened.

---

## 4. Relationship to the Literature

The literature review (pp. 4–6) is thorough and generous. A few gaps and imprecisions:

- The paper's core claim is that accounting for sovereign risk is "key to understand the observed procyclicality" (p. 4). But the fiscal-procyclicality literature it cites offers competing explanations — political distortions, voracity effects, institutional quality, financial development — and footnote 7 relegates these to "complementary." The empirical section (Table 2, column 4) does control for rule of law, fiscal rules, and education inequality, which is good, but the paper never confronts the possibility that sovereign risk is largely a *summary statistic* for weak institutions rather than an independent causal channel. This deserves explicit discussion.

- On fiscal rules, the connection to Hatchondo, Roch, and Martinez (2017) and Gonçalves and Guimaraes (2015) is noted, but the relationship of the "fiscal forward guidance" result to the latter is closer than the text suggests. Gonçalves–Guimaraes allow the government to commit to future spending precisely to reduce future default temptation. The authors should more carefully delineate what is new here (the state-contingency design and the non-monotonicity in the target income region seem to be the novel elements).

- Since the model is calibrated to Spain and used to interpret the euro crisis, the paper should engage more with the empirical literature on euro-area fiscal multipliers and austerity (House–Proebsting–Tesar is cited only in a footnote on multiplier magnitudes; Blanchard–Leigh-type evidence on forecast errors and austerity is absent).

---

## 5. Theoretical and Conceptual Argument

The model is internally coherent and the analytical results are correct as far as I can verify.

**Strengths.** Lemma 1 (the $\Omega(h)$ aggregation result) is elegant and does real work: it allows the inequality channel to be summarized by a single multiplicative term, so the departure from a representative-agent economy is transparent and minimal. Proposition 1 and Corollary 1 are clean, and the decomposition in (21)–(22) is pedagogically valuable. The Euler equation (23) correctly identifies that $\partial q/\partial b'$ is the object governing the austerity term through the multiplier $\eta$.

**Concerns.**

(a) *The wage floor is constant.* Footnote 16 states that $\bar W$ is taken as "an exogenous (constant) value" to "simplify numerical computations," in contrast to Schmitt-Grohé–Uribe (2016) where the floor depends on last period's wage. This is not a minor simplification. With a constant floor, the economy's unemployment is a static function of current $(c^T, h, g^N)$; there is no wage-rigidity state variable, no persistence in the rigidity, and no endogenous adjustment of the floor after a prolonged slump. Since the calibration targets the increase in unemployment before a default by choosing $\bar w$, and since the *level* of $\bar w$ then determines how often the rigidity binds across the state space, this choice plausibly drives both the size of fiscal multipliers and the asymmetry emphasized on p. 25. The authors should (i) discuss how results change with a backward-looking floor, at least in a reduced version, and (ii) report the fraction of periods in which the rigidity binds in each calibration.

(b) *The tax scheme is restrictive in a way that may mechanically generate procyclicality.* The government collects a fixed fraction $\tau$ of total income and cannot levy lump-sum taxes ($T \geq 0$, with $\underline T = 0$ in the quantitative work). Tax revenues are therefore mechanically procyclical, and a government constrained to a non-negative transfer has limited scope to smooth. The paper does not report how much of the +0.72 correlation would survive if $\tau$ were allowed to vary optimally (as in a Ramsey problem) or if $\underline T < 0$. This matters for interpretation: is procyclicality driven by *default risk* or by an inability to raise revenue? Equation (21)'s austerity term contains both channels through $\eta$, and the paper should decompose them. A useful experiment: a risk-free economy with the same restricted tax scheme but $\underline T = 0$ — does it still produce −0.81?

(c) *Default costs.* The default cost is a utility loss $\psi_\chi(y^T) = \max\{0, \psi^0_\chi + \psi^y_\chi \log y^T\}$, calibrated to spreads. Footnote 15 argues the utility-cost and output-cost specifications are equivalent under log utility, but the calibration uses $\sigma = 2$, so the equivalence does not hold. More importantly, with a *utility* cost the default decision is not directly linked to the labor market, so a default does not itself generate unemployment. Given that the paper's central substantive interest is the interaction between default risk and unemployment, the choice to model default costs as a pure utility loss rather than as an output/productivity loss in the nontradable sector is consequential and should be defended or, better, checked in robustness.

(d) *Recovery is zero and re-entry is with zero debt.* Standard in the literature, but the authors themselves flag (footnote 25) that this forces an awkward sample-selection adjustment in the simulations. Worth a sentence in the text on how this might bias the comparison to Spain, which did not default.

(e) *Markov equilibrium and multiplicity.* The paper solves a Markov-perfect equilibrium. It does not discuss uniqueness of the bond price schedule or the possibility of self-fulfilling crises, which is a live issue in this class of models (Lorenzoni–Werning is cited only for fiscal rules). Since the normative results on austerity programs hinge on how $q$ responds, some discussion of whether the computed equilibrium is robust is warranted.

---

## 6. Data and Measurement

**Strengths.** The dataset is broad, the sample construction rules are stated (footnote 8), and the appendix tables (6–15) are unusually complete — country-by-country correlations are reported, which is commendable transparency.

**Concerns.**

(a) *The dependent variable is a *level* of government consumption, not a discretionary fiscal stance.* "General government final consumption expenditure" excludes transfers and investment, and the HP-filtered correlation with GDP conflates discretionary choices with automatic and mechanical components. Given the model's object of interest is $g^N$ — purchases of nontradables — government consumption is a reasonable mapping, but the authors should acknowledge that the empirical measure is not a "policy stance" measure and, ideally, complement it with something closer to a cyclically adjusted measure, or with the cyclicality of the primary balance, or with estimated spending rules as in Anzoategui (2018). Frankel–Vegh–Vuletin's approach would be a natural alternative.

(b) *Detrending.* An HP filter with $\lambda = 100$ on annual data is a defensible convention, but the correlation of two HP-filtered series is known to be sensitive to $\lambda$ and to end-point effects, particularly for countries with trend breaks (many transition and commodity economies in this sample). Robustness to $\lambda = 6.25$, to first differences, and to a band-pass filter should be reported.

(c) *The sovereign risk measure uses the *minimum* rating over 1990–2016 — the full sample period.* This is a serious design problem. The right-hand-side variable is constructed from the same window as the left-hand-side variable, and the minimum rating is realized *after* much of the fiscal behavior being measured. If procyclical fiscal policy causes higher output volatility and worse debt dynamics — which the model itself predicts, and which the authors half-acknowledge in footnote 10 — then the regression is at least partly picking up reverse causation. The authors are appropriately modest ("descriptive and not aimed at being causal," p. 11), but I do not think a single caveat sentence discharges the obligation. At minimum: (i) construct sovereign risk from an *early* window (e.g., minimum or average rating 1990–1995 or first available rating) and fiscal procyclicality from a later window; (ii) report the correlation in first differences or over rolling subperiods; (iii) show the within-country relationship for the subset of countries with sufficient time variation in ratings. Result (iii) would be especially valuable: does a country's fiscal policy become *more* procyclical after its rating deteriorates?

(d) *Controlling for output volatility.* Column 4 of Table 2 includes output volatility, whose coefficient is large (9.50) and highly significant (Table 13). But output volatility is plausibly an *outcome* of procyclical fiscal policy in the authors' own model, making this a bad control. The paper notes the tension in footnote 10 but should report the specification with and without it side by side in the main text, not only in the appendix.

(e) *Sample attrition.* Column (4) of Table 2 has 59 observations, down from 98. The high-risk coefficient actually *rises* to 0.56 with controls, which invites the question of whether the increase reflects the controls or the change in sample. Please report column (4)'s specification on the common 59-country sample without controls.

(f) *Inference.* Standard errors are conventional cross-sectional OLS standard errors. Because the dependent variable is itself an estimated statistic with country-specific sampling error (and heterogeneous sample lengths across countries), a generated-regressand correction or at minimum weighting by the number of available years would be appropriate. Also, only R² and standard errors are reported; the magnitudes are large relative to the standard deviation of the dependent variable (0.33–0.34), which is worth noting explicitly.

---

## 7. Quantitative Strategy and Results

**Strengths.** The calibration is careful and the targets are sensible and clearly documented (Table 3, Appendix C.2). The comparison in Table 4 is informative and the model's fit on unemployment volatility (5.6 vs. 4.1 in data) and the relative volatility of G (2.0, targeted) is respectable. The state-dependence exercise (Figure 6) is a genuinely novel prediction and its consistency with Romer–Romer (2019) on fiscal space is a nice out-of-sample check. Figure 5's decomposition of multipliers versus marginal borrowing costs across $y^T$ is the clearest statement of the mechanism in the paper.

**Concerns.**

(a) *The risk-free benchmark is implausibly successful at stabilization.* Optimal policy in the risk-free economy delivers $\sigma(\text{unemployment}) = 0.6\%$ versus 4.1% in the data, and corr(G,Y) = −0.81. This is a very strong benchmark — essentially full stabilization — and it means the *entire* gap between model and data in the risk-free economy is attributed to default risk. Given that the fiscal multiplier in this model exceeds 2 over much of the state space (footnote 31 concedes this is "in the upper tail of empirical estimates"), the stabilization gains may be overstated, which mechanically inflates the measured importance of default risk in overturning them. The authors should report results for a calibration with multipliers in the middle of the empirical range (e.g., 1.0–1.5), and show how much of the risk-free/default gap survives.

(b) *Spread volatility is badly missed.* $\sigma(\text{spreads}) = 0.7\%$ against 1.4\% in the data (Table 4, Table 16), i.e., the model generates half the observed variation despite this being a calibration target. Footnote 26 attributes this to a well-known limitation of the canonical model. Fair enough, but this matters directly for the paper's mechanism: the austerity motive operates through $\partial q/\partial b'$, and under-generating spread volatility means the model likely *understates* the state-dependence of the trade-off. Conversely, the model matches corr(G,Y) = 0.72 against 0.46 in Spanish data — i.e., it *overshoots* procyclicality. These two facts should be discussed jointly: the model is too procyclical while having too little spread variation. Is this because $\tau$ is fixed, because $\underline T = 0$ binds frequently, or something else?

(c) *corr(GDP, spreads) = −0.95 in the model versus −0.38 in the data.* This is a very large discrepancy and suggests the model's spread process is nearly a deterministic function of income. Since the mechanism's bite depends on spreads being high precisely when output is low, a model in which that relationship is essentially perfect will overstate the austerity motive. Please discuss.

(d) *The Samuelson-rule counterfactual (3.5% of permanent consumption) is enormous and should be interpreted with care.* The comparison is between the *optimal* policy and a *constant*-$g^N$ rule. A constant rule is a very poor benchmark; it forces the government to over-borrow in bad states and hence to default excessively. A more informative comparison would be to a simple *responsive* rule (e.g., $g^N$ proportional to output, which is what the Samuelson rule implies analytically under separability — the text on p. 20 says the Samuelson rule implies $g^N$ is a *constant fraction of nontradable output*, but Section 5.2 implements it as a *constant level*; these are not the same, and the discrepancy should be resolved). As written, I am not sure what the 3.5% number measures.

(e) *Fiscal forward guidance gains are small.* 0.075%–0.088% of current consumption is, in absolute terms, a modest gain, and it arises from a one-period-ahead commitment at a single state (debt 20% above mean, $y^T$ at its mean). The paper presents this as an important policy result; I think the honest framing is that the *sign* and *asymmetry* (future cuts help, current cuts hurt) are the interesting findings, while magnitudes are small. Two additional things would strengthen the section: (i) unconditional welfare gains from committing to the rule ex ante, not just conditional gains at one state; (ii) multi-period commitment, since the whole point is that longer horizons should be more powerful, and the text's appeal to "1-year-ahead commitment" being feasible because budgets are hard to change (p. 38) cuts against extending the horizon.

(f) *Proposition 2 is nearly a tautology.* Restricting the choice set in the repayment problem while leaving the default problem unconstrained must weakly lower $V^R - V^D$. The result is correct and worth stating, but the paper should be candid that its content is the *quantitative* magnitude (Figure 7) rather than the logic. Relatedly, the proof's second part invokes an Inada condition on $v(g)$; with $\sigma = 2$ this holds, but the statement should say so.

(g) *Transfers and the role of $\underline T = 0$.* In the austerity experiments, transfers are held at optimal levels or adjust to balance the budget. Since $T \geq 0$ binds in some states, the imposed-austerity experiment may be doing something mechanical: forcing $g^N$ down with $T$ fixed changes the resource allocation in ways that depend on whether $T$ was at its bound. Please report how often $T = 0$ binds and whether the Figure 7 results are sensitive.

(h) *Figure 3's counterfactual.* The perturbation experiment fixes future policies and values at the Markov equilibrium. This is a legitimate and instructive comparative-static device, but note that it is not an equilibrium: if the government deviated today, the bond price schedule $q(y^T, b')$ is taken as given but the *default decision next period* would in principle be affected. The authors should state explicitly what is and is not held fixed and that this is a partial-equilibrium perturbation.

---

## 8. Do the Results Support the Conclusions?

Broadly yes, with two qualifications.

First, the abstract and introduction claim that the model "can account for this empirical pattern." The model generates procyclicality for a high-default-risk calibration and countercyclicality for a risk-free calibration — a qualitative match to the cross-country pattern. But the paper does not actually demonstrate that varying a *default-risk-relevant parameter* (e.g., $\beta$, or the default cost) traces out the empirical relationship in Figure 2(B). This would be a valuable and feasible exercise: solve the model for a grid of $\psi^0_\chi$ or $\beta$, compute implied average spreads and corr(G,Y), and overlay on the empirical scatter. As it stands, the model matches two endpoints rather than a relationship.

Second, the claim that the framework "rationalizes" Romer–Romer (2019) is reasonable but is supported only by a qualitative impulse-response comparison (Figure 6). No attempt is made to match magnitudes or to compare with Romer–Romer's estimated coefficients.

---

## 9. Robustness, Alternative Explanations, External Validity

The paper is under-supplied with robustness on the quantitative side. In addition to items already listed, I would want to see:

- Sensitivity of corr(G,Y) to $\kappa$ (the insurance parameter), $\xi$, $\omega$, and $\bar w$. The inequality channel via $\Omega(h)$ is presented as a core ingredient; how much does it matter? Setting $\kappa = 1$ would isolate it.
- Sensitivity to debt maturity $\delta$. The austerity term works through $\partial q / \partial b'$; with long-term debt and dilution, this is maturity-dependent, and the fiscal-rules literature the authors cite is explicitly about dilution. Short-term debt should weaken the mechanism.
- The role of the fixed exchange rate. The paper asserts (footnote 17, following Na et al.) that optimal exchange rate policy would undo the rigidity. Since most of the ~100 countries in the empirical sample are *not* in currency unions, the external validity of the mechanism to the cross-country evidence is questionable. Many high-sovereign-risk emerging markets have flexible or managed exchange rates, and for them the Keynesian stabilization motive the model shuts down would presumably be smaller — which would *undercut* the paper's interpretation of why they are procyclical, since one would then not need default risk to explain it. This tension between the Spain calibration and the cross-country evidence is not addressed and should be.

**Alternative explanations not adequately ruled out:**
- Political economy / voracity (the paper's own footnote 7 acknowledges these but does no work to distinguish them empirically).
- Financing constraints unrelated to default risk (e.g., limited tax capacity, shallow domestic financial markets). Since the model builds in a rigid tax scheme, it cannot separate "cannot raise revenue" from "cannot borrow safely."
- Measurement: commodity exporters may have mechanically procyclical spending because commodity revenue and GDP comove; fuel production is a control but its coefficient is ~0 (Table 13), which is surprising and merits comment.

---

## 10. Clarity, Organization, and Presentation

The paper is generally well written and well organized, and the logical flow from motivation to evidence to theory to normative analysis is effective. Section 4's analytical decomposition is a highlight. Some specific issues:

1. **Typographical errors are numerous** and should be fixed: "a recessions" (p. 1); "Our paper is also to a literature" (p. 5); "phenonomenon" (p. 5); "macroeconoomic" (fn. 11); "higer" (p. 22); "ultimatlely" (p. 36); "ergo dic" (fn. 30); "non monotonic" should be hyphenated (p. 3); "a a higher unemployment" (p. 21); missing closing brace in the objective of problem (19); Figure 6 notes describe the dashed blue line as "initial debt equal to the steady-state level" while the text says 25% above (p. 33) and the legend says "high debt" — please reconcile. Table 15's caption describes $\text{default}_i$ as a count but reports coefficients and R² *identical* to Table 14 (dummy), which strongly suggests one table is misreported. Table 13's note references "(Barro and Lee, 1996, data source:[)" — garbled.

2. **Figure 1 lacks a legend** distinguishing the individual countries from the "Average" series, and axis labels are missing.

3. **Figures 2–11 need units and clearer axis labels.** Figure 3 panel (a)'s vertical axis ("-14.75 to -14.65") is a raw value function level and is uninformative; normalize or express in consumption-equivalent units. Figure 5(a)'s multiplier goes negative — please explain.

4. **The impulse response description is inconsistent.** Text (p. 33) says the two initial debt levels are 25% below and 25% above steady state; Figure 6 notes say 75% of steady state and equal to steady state. Please fix.

5. **Section 6.2's choice of the income window** [−22%, +3%] is presented as optimal but the search procedure is not described. Please state how the interval and cut size were jointly optimized and over what grid.

6. **Table 5's column labels are mislabeled relative to the note**: the note says column 1 is the promised non-state-contingent cut and column 2 the current cut, but the table headers list "Current spending cut" first. Please fix.

7. The paper would benefit from a short **roadmap of the quantitative results** early in Section 5, and from moving some of the extensive appendix tables (6, 8–10) online.

8. Equation (23) uses $i$ for new issuance in the derivative term $\frac{\partial q_t}{\partial b_{t+1}} i$; in recursive notation this is $b' - (1-\delta)b$. Notation shifts between sequence and recursive formulations without flagging; please harmonize.

---

## 11. Summary of Principal Recommendations

**Essential:**
1. Add a flexible-wage-with-default-risk column to Table 4 to isolate the contribution of nominal rigidity relative to Cuadra et al. (2010).
2. Address reverse causality in the empirical section: construct sovereign risk from an early window and fiscal procyclicality from a later one; report within-country evidence; report specifications with and without output volatility as a control.
3. Report robustness of corr(G,Y) to a calibration with multipliers in the empirical mainstream, and discuss jointly the model's over-prediction of procyclicality (0.72 vs 0.46) and under-prediction of spread volatility (0.7 vs 1.4).
4. Clarify and separate the roles of (a) default risk and (b) the restricted tax/transfer scheme in generating procyclicality.
5. Reconcile the Samuelson-rule benchmark (constant level vs. constant share of output) and reconsider the 3.5% welfare number.

**Important:**
6. Discuss the backward-looking wage floor and report how often the rigidity binds.
7. Trace out the model-implied relationship between average spreads and corr(G,Y) across parameterizations and compare to Figure 2(B).
8. Address external validity: most high-risk countries in the sample are not in fixed exchange rate regimes.
9. Extend fiscal forward guidance to multi-period commitment and report unconditional welfare gains.
10. Report sensitivity to $\kappa$, $\delta$, and the default-cost specification.

**Editorial:** Correct the numerous typographical errors, the inconsistencies between text and figure/table notes (Figure 6, Table 5), and the apparent duplication in Tables 14–15.

---

I hope these comments are useful. The paper addresses a first-order question with a well-built model and reaches conclusions I found genuinely interesting, particularly the asymmetry between imposed current austerity and promised future austerity. With sharper delineation of the marginal contribution over the existing sovereign-default fiscal-policy literature, a more defensible empirical design, and a more thorough exploration of the quantitative results' sensitivity, it would be a strong contribution.