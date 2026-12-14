# Referee Report

**Manuscript:** "Avoiding Sovereign Default Contagion: A Normative Analysis"
**Authors:** Sergio de Ferra and Enrico Mallucci (IFDP No. 1275)

---

## 1. Summary of the Paper

The paper asks a normative question that the positive literature on sovereign default contagion has largely left open: *given* that sovereign debt crises spill over across borrowers who share a common pool of risk-averse lenders, which cross-country arrangements can mitigate the resulting externality and raise welfare?

The framework is a two-country, one-period-debt sovereign default model in the Eaton–Gersovitz tradition, augmented with risk-averse international lenders (as in Lizarazo 2013; Pouzo and Presno 2016) who hold claims on both borrowers. Because lenders' marginal utility enters the pricing kernel for both bonds (equations 7–8), a default or a large issuance in one country changes the price schedule facing the other — the "horizontal" contagion channel. The model departs from Arellano, Bai and Lizarazo (2017) in three respects: no debt restructuring/bargaining, country heterogeneity in default costs and endowment processes, and a Stackelberg timing structure in which "Outskirt" (calibrated to Italy) moves before "Periphery" (calibrated to Greece+Portugal+Spain).

The paper then studies four policies: (i) unanticipated bailouts (bilateral transfers offered after a default announcement, within the interval $[T_{min}, T_{max}]$ that makes both parties weakly better off); (ii) anticipated bailouts; (iii) a "central borrower" that chooses both countries' debt to maximize the sum of the two countries' utilities while governments retain default authority; and (iv) Pigouvian debt taxes designed to decentralize the central borrower's allocation.

Main findings. Unanticipated bailouts raise welfare slightly for all agents (Table 5: +0.02% for Outskirt, +0.08% for Periphery, +0.07% for lenders). Anticipated bailouts generate moral hazard: debt/GDP rises from 7% to 9% (O) and 6% to 8% (P), spreads rise dramatically (103→285 bp and 231→300 bp), bailout frequencies roughly double, and both borrowers lose welfare (−0.15%, −0.11%) while lenders gain (+0.42%). The central borrower issues less debt, defaults less, and raises both borrowers' welfare (+0.06%, +0.12%) at the lenders' expense (−0.07%). The implied Pigouvian tax averages 2.6% (O) and 6.7% (P), is countercyclical, and increases in both countries' debt (Table 6).

---

## 2. Assessment of the Research Question

The question is well-posed and policy-relevant. The euro-area experience — the ESM, the debate over fiscal rules, the "no bailout" clause and its de facto suspension — makes a normative treatment of cross-border contagion timely. The paper's central conceptual insight, that the *ex-ante* vs. *ex-post* distinction is decisive because ex-post transfers are individually rational but collectively self-defeating, is a genuine contribution, and the explicit mapping from the pecuniary externality to a state-contingent Pigouvian debt tax (equation 50) is the paper's most valuable analytical product.

That said, the qualitative results are largely anticipated by theory. That anticipated bailouts induce moral hazard is the textbook prediction; that a planner internalizing a pecuniary externality borrows less is the standard result in the overborrowing literature (Bianchi 2011; Bianchi 2016 in the bailout context). The paper's contribution therefore rests on *quantification* — and here, unfortunately, the magnitudes are so small (welfare changes of 0.02%–0.15% of consumption) that it is hard to read a strong policy conclusion from them. The abstract and conclusion state confidently that "ex-ante interventions should be preferred to ex-post intervention," but the estimated welfare differential between the central borrower (+0.06%/+0.12%) and unanticipated bailouts (+0.02%/+0.08%) is on the order of a few hundredths of a percent of consumption, without any reported standard errors or simulation uncertainty. **This is my single most serious substantive concern: the paper's headline policy recommendation is not supported by the precision of the numbers presented.** At minimum the authors must report Monte Carlo standard errors across the 200 simulations for all welfare numbers in Table 5, and temper the conclusions accordingly.

---

## 3. Relation to the Literature

The literature review (Section 1) is competent and correctly positions the paper relative to Arellano–Bai–Lizarazo (positive vs. normative), Bianchi (2016) (domestic financial-sector vs. cross-country sovereign bailouts), and Gourinchas–Martin–Messer and Azzimonti–Quadrini (vertical vs. horizontal contagion). The distinctions drawn are accurate and useful.

Three gaps:

1. **The overborrowing/pecuniary-externality literature is not engaged.** The central borrower's first-order condition (49) contains precisely the extra term $u_c(c_P)\frac{\partial q_P}{\partial b_O'}b_P'$ that is the pecuniary externality; the Pigouvian tax in (50) is the standard macroprudential-tax formula. The paper should connect explicitly to Bianchi (2011), Korinek, and the sovereign-debt overborrowing literature (e.g., Hatchondo–Martinez–Roch on fiscal rules, cited only in a footnote 20). Doing so would clarify what is *new* here: the externality operates through the lenders' SDF across *sovereign* borrowers rather than through domestic prices.

2. **Constrained efficiency is never defined.** The central borrower is a particular planner: it chooses $b_O', b_P'$ taking default decisions as decentralized best responses and taking the pricing function as given (equations 45–46). It is not clear whether this is the constrained-efficient allocation, nor how it relates to the alternative benchmarks (planner who also chooses default; planner who internalizes the price schedule's dependence on future policies). Since the Pigouvian tax is derived from this particular planner, the reader needs to know what notion of optimality it implements. Also, the planner maximizes $u(c_O)+u(c_P)$ with equal weights, which is a substantive normative choice given that the two blocs differ in size ($A_P = 0.91$) and riskiness; the sensitivity of results to Pareto weights should be reported.

3. **The lenders' welfare is included in the tables but excluded from the planner's objective**, with no discussion. In the central-borrower experiment borrowers gain +0.06%/+0.12% and lenders lose −0.07%. Whether the arrangement is globally Pareto-improving or merely redistributive is never addressed, yet it bears directly on the paper's policy message (and on the political economy of implementation, since the lenders are in part euro-area residents).

---

## 4. The Theoretical/Conceptual Argument

**Strengths.** The model is internally coherent and the recursive equilibrium definitions (Section 3.5) are stated carefully. The bailout-feasibility conditions (25)–(27) are transparent and the decomposition into three sub-conditions is a nice expositional device. The decomposition of the bond price into credit risk and risk premium (equation 8) is helpful.

**Concerns.**

- **The Stackelberg assumption needs justification and a robustness check.** The stated rationale (p. 7) is that Italy is the largest economy in the periphery. This is not an argument for sequential move timing — size does not imply first-mover advantage. Since the hierarchy is imposed rather than derived, and since it is a non-trivial modeling choice (the leader internalizes $\partial \hat b_P'/\partial b_O'$ through the forecasting rules 13–14, the follower does not), the authors should show that the main results survive under simultaneous Nash play. Without this, one cannot tell how much of the cross-country asymmetry in Tables 3–6 is driven by timing rather than by the calibrated heterogeneity.

- **The lender's problem is under-specified in an important way.** Footnote 7 states "In our model we do allow for the existence of risk-free assets" — from the context this appears to be a typo for "do *not* allow." But the absence of a risk-free asset or any storage technology is consequential: it means the lender's consumption is mechanically pinned down by $y_L$ plus net flows from the two sovereigns, so the SDF moves one-for-one with sovereign repayments. This almost certainly *amplifies* the contagion channel relative to a setting where lenders can smooth. The Kyle (2001) citation in that footnote establishes that risk-free assets do not eliminate the channel qualitatively, but says nothing about magnitude — which is exactly what a quantitative normative paper needs. Relatedly, $y_L = 1$ normalizes lender income to roughly the size of *one* borrower's endowment, implying an implausibly undiversified global investor. Table 7 varies $y_L \in \{0.8, 1.2\}$, a very narrow range. The relevant sensitivity check is $y_L$ an order of magnitude larger; Table 8 already shows contagion falls from ~30% to ~9–14% as $y_L$ rises from 0.8 to 1.2, which suggests the entire quantitative result is highly sensitive to this normalization. **This needs to be confronted head-on, not relegated to an appendix.** As it stands, the claim on p. 21 footnote 15 that "contagion patterns with $y_L=1$ are consistent with empirics" is doing a great deal of work, and it rests on a single comparison to Beirne–Fratzscher.

- **The bailout protocol is ad hoc in ways that matter.** In the anticipated-bailout case, transfers are set at $T = T_{min} + \psi$ (equations 34, 41), but $\psi$ is never defined, never given a value in Table 2, and its role is never discussed. Is it a fixed parameter? A surplus-sharing rule? This is not a minor omission: the split of the bailout surplus determines the strength of the moral hazard, and hence the paper's central result. Similarly, the timing of unanticipated bailouts — governments choose debt, then "learn that they can implement cross-country transfers" as a surprise (p. 14–15) — is a device, not a policy. It is fine as a decomposition exercise isolating the moral-hazard channel from the insurance channel, but the paper should say so explicitly rather than present it as a policy option; the text in the abstract and conclusion ("bailouts are welfare improving only when they are not anticipated") reads as though the unanticipated case were implementable.

- **Equation (48) versus (49): the derivation of the tax is incomplete.** Equation (48) is the decentralized FOC with the tax; (49) is the planner's. But (49) has $(1-d_O)$ multiplying terms on the left and is written as an equality with $\beta E[u_c(c_O')]$ — it is not obvious how the default indicators enter, and the derivation is compressed to the point of being unverifiable. Also, the tax $\tau_O$ in (50) is set to equate the *private* FOC to the *planner's*, but the planner's FOC includes the cross-effect on $q_P$ *evaluated at the planner's allocation*, while the private FOC is evaluated at the private allocation. The fixed-point logic (the tax must be such that the resulting decentralized allocation coincides with the planner's) should be stated. Footnote 14 correctly flags non-differentiability; given that the entire tax formula relies on differentiability, the authors should explain how they compute $\partial q/\partial b'$ numerically and whether the simulated "optimal tax" in Table 6 in fact reproduces the central borrower's allocation. **This verification — simulate the decentralized economy with $\tau$ from (50) and show it replicates Table 3's last column — is missing and should be added.** Without it, the claim that "Pigouvian taxes can successfully replicate central borrower's policies" is asserted, not demonstrated.

---

## 5. Data and Measurement

The empirical section (Section 2) is thin but serves its limited purpose. Figure 1 and Table 1 document that cross-country spread correlations exceed output-shock correlations in pairwise comparisons — a suggestive but weak argument, since spreads are forward-looking asset prices and detrended log GDP is not, and since a single common latent factor (e.g., euro-area redenomination risk, ECB policy expectations) could generate both patterns without any borrower-to-borrower contagion. The paper should acknowledge this alternative explanation.

Several measurement issues:

- **Table 1 caption inconsistency.** The caption says correlations are computed "between the first quarter of 2001 and the last quarter of 2008," while the text (p. 6) says "from 2001 till the first quarter of 2019." Please reconcile. Given the crisis occurs after 2008, this matters a great deal for interpretation.
- **Figure 1 caption** says "between 2001 and 2018" while the axis extends to 2020q1. Minor, but please fix.
- **Greece is dropped from Figure 1** "due to scaling issues" yet is included in the Periphery calibration bloc and in Table 1. A log scale or a second panel would be preferable to exclusion.
- **The debt target is 7%/6% of GDP**, defined as "foreign-held debt with a residual maturity of less than one year" (Table 2 footnote). This is a defensible way to map one-period debt to the data, but it is a very small number relative to actual periphery debt burdens (>100% of GDP for Italy and Greece), and it means the model's welfare calculations concern a small slice of the actual debt stock. Given that the welfare effects are already tiny, the authors should discuss whether the exercise understates the stakes, and ideally move to long-duration debt (Chatterjee–Eyigungor, already cited for the default cost function) where default risk and issuance incentives are quantitatively very different.
- **Frequency confusion.** Table 2 and p. 22 state the model is calibrated to *annual* data (VAR on annual GDP 1970–2011; $\beta_L$ from annual German bond returns), yet p. 22 says "The *quarterly* government's discount factor $\beta$ is set equal to 0.845 which correspond to the standar annual discount rate of 0.96." $0.845$ is not a quarterly counterpart of an annual $0.96$ — it is roughly $0.96^4$, i.e., an *annual* rate consistent with a quarterly $0.96$. Meanwhile $\beta_L = 0.995$ is described as replicating an "average annual real return." A $\beta_L$ of 0.995 implies a 0.5% annual risk-free rate; combined with $\beta = 0.845$ this is a very large discount-factor wedge. Please state the model frequency unambiguously and verify internal consistency.
- **Re-entry probability $\lambda = 0.19$.** The text derives this from Greek and Portuguese market-access episodes averaging "a little longer than five years," giving $1/5.3 \approx 0.19$. But the Portuguese episode described (2011q1–2013q2) is 2.5 years, and identifying "market exclusion" with official-sector programs is contestable — both countries continued to issue short-term paper. More importantly, using in-sample crisis durations to calibrate an unconditional re-entry hazard is problematic. Sensitivity to $\lambda$ should be reported.
- **Output process estimated 1970–2011** while spreads and debt targets use 2001–2018. Why the mismatch? Using a pre-euro sample for the shock process while targeting euro-era spreads is inconsistent, especially since the estimated $\sigma_{OP} = 0.014$ (correlation of shocks) is central to distinguishing common shocks from contagion.
- $\rho_{OP} = -0.13$ and $\rho_{PO} = -0.03$ are negative. No standard errors are given; are these distinguishable from zero? Negative cross-autocorrelations are economically odd for two tightly integrated blocs and deserve comment.

---

## 6. Empirical Strategy / Quantitative Method

**Strengths.** The solution algorithm (Appendix 9.7) is documented in unusual and commendable detail, including the nested fixed point on bond prices and lender marginal utility. The backward-induction approach following Hatchondo–Martinez–Sapriza (2010) is appropriate. Table 3 Panel B shows the baseline matches several non-targeted moments reasonably (default rates, spread volatility, spread–output and NX–output correlations), which is a real strength and lends credibility to the positive side of the model.

**Concerns.**

- **The contagion-quantification exercise (Section 6.2, Table 4) is not a clean decomposition.** Setting one country's endowment permanently flat at its mean removes not only spillovers but also that country's entire default risk, its debt issuance, and the volatility it contributes to lender wealth. The resulting 25% spread reduction therefore conflates (a) the contagion externality, (b) the change in the lender's unconditional risk exposure, and (c) general-equilibrium effects on the surviving country's own borrowing incentives. The comparison to Beirne–Fratzscher's 27% is presented as validation, but the two objects are not the same. The authors should consider a decomposition that holds the other country's issuance/default process fixed but severs the SDF linkage (e.g., price the bonds with a counterfactual SDF that ignores the other country's payoff), which would isolate the pricing channel.

- **Welfare computation.** Footnote 18 defines the consumption-equivalent as solving $W(c^*(1+\Delta)) = W(c^{**})$. This is ambiguous: is $\Delta$ a permanent proportional shift applied to the entire consumption path, computed from an ergodic-distribution-weighted expected value function, or is it computed at a particular state? Welfare comparisons across regimes with different ergodic distributions of debt require care about the initial condition. Please specify. Also, since the regimes differ in debt levels, the comparison at the *same* initial $(b_O, b_P)$ versus at each regime's own ergodic mean can give different answers; both should be reported.

- **No standard errors anywhere.** With 200 simulations of 10,000 periods, Monte Carlo standard errors are easy to compute and essential given the magnitude of the effects. Table 5 in particular is uninterpretable without them.

- **Grid and accuracy.** No information is given on grid sizes for $y_O, y_P, b_O, b_P$, the number of quadrature nodes, or convergence tolerances. Given the four-dimensional state space plus a nested price fixed point, computational accuracy is a genuine concern — especially for the derivative $\partial q/\partial b'$ used in the tax formula, which is notoriously sensitive to grid resolution in default models. Please report these and provide an accuracy check (e.g., Euler-equation residuals, or robustness of Table 6 to grid refinement).

- **Internal inconsistency in reported default rates.** Table 3 Panel B gives baseline default rates of 0.8% (O) and 1.7% (P), but the text on p. 27 says "default rates drop from 0.7% to 0.4% in Outskirt." Similarly Table 4's counterfactual gives 0.5% for O, and Table 7 reports 0.7% for O at both $y_L=0.8$ and $y_L=1.2$ whereas the baseline ($y_L=1$) is 0.8%. And p. 29 says debt/GDP rises "from 6% to 7% in the Periphery" under anticipated bailouts while Table 3 reports 0.08 (i.e., 8%). Please audit all numbers in text against tables.

- **Puzzling result requiring explanation.** Under anticipated bailouts, spread volatility explodes to 3052 bp (O) and 2407 bp (P) — an order of magnitude above baseline. This is a remarkable number that goes unmentioned in the text. Is it economically meaningful (bailout expectations generating extreme price swings near the default boundary) or a numerical artifact? Either way it demands discussion.

- **Table 3 mislabeling:** the row labeled "Bailout Rate O" and "Bailout Rate P" under the *unanticipated* column reports 0.3%/1.8%, but the text (p. 29) says the incidence "jumps from 0.3% to 1.3% in Outskirt and from 1.8% to 2.7% in Periphery," treating these as the unanticipated-case values — consistent. However, it is unclear whether "Bailout Rate O" means bailouts *received by* or *given by* O. Please clarify the convention here and for "Mean Transfer/GDP O."

---

## 7. Do the Results Support the Conclusions?

Partially.

- The **moral-hazard result for anticipated bailouts** is the most robust finding: debt rises, spreads rise, bailout frequency rises, borrower welfare falls. The direction is clear and consistent across moments. This supports the paper's main qualitative message.
- The **central borrower result** is directionally supported but the welfare gains (+0.06%, +0.12%) are very small, and the lenders' loss means the arrangement is not unambiguously Pareto-improving.
- The **ranking of ex-ante over ex-post policies** is *not* established with the precision claimed, for the reasons in §2 above. The comparison relevant to policy is anticipated bailouts (the only implementable bailout regime) versus the central borrower, and here the ranking is clear in sign; but the paper's framing repeatedly compares against the unanticipated benchmark, which is not a policy.
- The **Pigouvian tax characterization** (higher for riskier borrowers, countercyclical, increasing in debt) is a genuinely useful output, but as noted, the paper does not verify that the tax implements the planner's allocation.

---

## 8. Robustness, Alternative Explanations, External Validity

- **Alternative explanation for observed comovement (common factors) is under-addressed.** Section 2 offers only the informal spread-vs-output correlation comparison. Since the entire normative exercise presumes the contagion channel is quantitatively important, more effort here would pay off.
- **Alternative contagion mechanisms.** The paper acknowledges (p. 4) that it abstracts from monetary-policy channels (Bianchi–Mondragon; de Ferra–Romei) and from domestic bank holdings of sovereign debt (Azzimonti–Quadrini). But domestic bank-sovereign nexus was arguably *the* dominant euro-area channel. If the true channel is different, the Pigouvian tax formula (50) — which depends specifically on $\partial q_P/\partial b_O'$ operating through the lender SDF — will be misspecified. A paragraph on how the policy prescriptions would change under alternative channels would strengthen external validity.
- **Sensitivity analysis is too narrow.** Only $y_L$ is varied, over $\pm 20\%$. Essential additional checks: lender risk aversion $\sigma_L$ (currently forced equal to borrowers' $\sigma=2$ — why?), $\lambda$, the default-cost parameters, Pareto weights in the planner's objective, simultaneous vs. sequential timing, and $\psi$ in the bailout rule.
- **The two-country/two-bloc aggregation** (Italy vs. GR+PT+ES as a single agent) is a strong restriction: it assumes the three "Periphery" countries default and borrow jointly, which contradicts the paper's own premise that individual borrowing decisions generate cross-country externalities. Some discussion of what is lost is warranted.

---

## 9. Clarity, Organization, and Presentation

The paper's structure is logical and the model exposition is generally readable. However, the manuscript requires substantial editorial work before it is ready for submission.

**Structural issues:**
- Sections 4 and 7 both describe the policies; Section 4 is theory, Section 7 is results, but the text repeats itself considerably. Consider consolidating.
- The abstract omits the Pigouvian tax properties, which are among the more useful takeaways.
- The Pigouvian tax section (4.3, 7.4) is the shortest but arguably the most novel; it deserves expansion.

**Equation/notation problems:**
- Equations (39) and (40) are *identical* duplicate constraints in the $W^{T_O}$ problem — one should be deleted.
- Equation (34): $\psi$ undefined (see §4).
- Equation (25) uses $V$ and $V^d$ (Periphery value functions) but is introduced as Periphery's indifference condition while the transfer is labeled $T_{min}^P$; then (26) uses $W$, $W_{onlyO}$. Then condition (27) mixes $T^P_{max}, T^P_{min}$ with a stray reference to "$T^O_{max} > 0$" in the sub-condition discussion. Please make the notation consistent.
- Equation (12) writes the price of *Outskirt's* debt as a function of $(1 - d_P)$ — this appears to be a typo; it should be $(1-d_O)$. The same error recurs in (31) and (37). Given these are the paper's core pricing equations, this must be corrected.
- Equation (13)/(17): the forecasting rule is written $H(y_O,y_P,b_O,b_P)$ in (13) but $H(y_O,y_P,b_P)$ in (17) — presumably correct (no $b_O$ after default) but worth a word.
- Equation (56)/(10): the value function $W^{nd}$ depends on $b_P$ in (10) but the continuation uses $\hat b_P'$; the forecasting rule's arguments should include $b_O'$ since Outskirt moves first and Periphery observes $b_O'$. As written, $H(y_O,y_P,b_O,b_P)$ does not condition on $b_O'$, which contradicts the Stackelberg structure and the equilibrium definition in §3.5 (where Periphery's problem takes $\{b_O'^*\}$ as given). **This is a genuine inconsistency in the model's statement, not just notation**, and needs to be fixed.
- Equation (53): the utility function is written $U(C_i) = c_i^{1-\sigma}/(1-\sigma)$ with inconsistent capitalization.
- Equation (54): $\varphi_i \equiv 1 - \max\{0; \varphi_{i,1} + \varphi_{i,2}A_iy_i\}$. With the calibrated $\varphi_1 < 0, \varphi_2 > 0$ (Table 2), this is *decreasing* in output, meaning the retained fraction of output falls as output rises — i.e., default costs are increasing in output, as intended (Chatterjee–Eyigungor). But then in (16) consumption in default is $\varphi_O A_O y_O$: with $\varphi_{O,1}=-0.151, \varphi_{O,2}=0.175$ and $y=1$, $\varphi_O = 1 - 0.024 = 0.976$, a 2.4% output cost. Please verify and report the implied average output cost of default, and compare it to the literature.
- Equation (67) in the appendix: "$c_P = A_Py_P + q_{onlyP}b_O' - b_O$" — the subscripts should be $P$, not $O$.
- Equation (62), (70): $c_P = \varphi_P A_P y$ — the $y$ should be subscripted $y_P$.

**Typos and language** (a non-exhaustive list; the manuscript needs a careful proofread):
- Abstract: "bailouts induce moral hazard **an** reduce welfare" → "and".
- p. 1: "have **finally began** to acknowledge" → "begun"; and "finally" is an odd editorializing word.
- p. 4: "On the theoretical front, Kyle (2001)…" — Kyle and Xiong (2001) is the standard "Contagion as a Wealth Effect" reference; please verify authorship against the reference list, where it appears as Kyle alone.
- p. 7: "the biggest **countries**" → "country"; "**i.e** Greece" → "i.e.,".
- p. 12: "Once again, **3.0** equation (16)" — stray text.
- p. 21: "the **standar** annual discount rate".
- p. 22: "**Output**" appears as a dangling word at the end of a paragraph.
- p. 29: "bailouts induce more **hazard**" → "moral hazard".
- p. 30: "welfare, instead, declines as lower government debt translates **is** lower" → "into".
- p. 22: "affects the borrowing terms of the other **county**".
- p. 26: "defaults **as** the defaults and is excluded" (p. 27) — garbled.
- Table 2: "Cost Parameter" rows list $\varphi^O_1$ etc. while the text uses $\varphi_{O,1}$; harmonize. Also "$AP$ 0.91" in Table 2 vs. "$A_P = 0.92$" in footnote 8 vs. "0.91" in the text — reconcile.
- Section 7.3 refers to "**Core** and Periphery's borrowing policies" — the country is called Outskirt throughout.
- Table 6 column header $\rho(\tau_i, b_j)|y_j = \bar y_j$ — should the conditioning be on $y_i$ and $b_i$ as well? Please clarify what is held fixed.
- Figure 4 caption: "as a function of output $y_O$ and given Periphery's output $y_P$ and policy $b_O'$" — presumably given $b_P$, not $b_O'$. Panel B similarly.
- Figure 2 caption refers to "productivity" while the model has endowments.
- Figures 2, 3, 4, 6, 7: axis labels, units, and legends are not described in the text sufficiently for the reader to interpret them; Figure 6 in particular (the event-study around bailouts) is the most informative exhibit and belongs in the main text, not the appendix.
- Footnote 7: "we **do** allow for the existence of risk-free assets" — almost certainly should be "do not." This reverses the meaning of the footnote.

---

## 10. Recommendation and Priority List

The paper addresses an important question with a serious quantitative model and produces one clean, credible result (moral hazard from anticipated cross-country bailouts) plus a useful characterization of the corrective tax. However, in its current form the manuscript is not ready for a general-interest journal. The welfare magnitudes are too small and too imprecisely reported to support the stated policy ranking; the sensitivity of contagion to the lender-endowment normalization is a first-order threat to the quantitative conclusions; the Pigouvian tax is characterized but not verified; and there is a substantial number of internal inconsistencies, notational errors, and mismatches between text and tables that must be corrected.

**Priority revisions (in order):**

1. **Report Monte Carlo standard errors for all welfare numbers** and recalibrate the strength of the policy conclusions accordingly.
2. **Confront the $y_L$ normalization.** Extend the sensitivity analysis to a plausibly diversified lender ($y_L$ an order of magnitude larger, and/or a risk-free asset/storage technology) and show what survives. Tables 7–8 suggest this is where the quantitative results live.
3. **Verify the Pigouvian tax.** Simulate the decentralized economy with the tax from (50) and show it reproduces the central-borrower allocation in Table 3.
4. **Fix the model statement:** the $(1-d_P)$ vs. $(1-d_O)$ errors in (12), (31), (37); the omission of $b_O'$ from Periphery's information set / Outskirt's forecasting rules; duplicate equations (39)–(40); the undefined $\psi$.
5. **Audit every number in the text against the tables** (default rates, debt ratios, $A_P$, sample periods in Figure 1 / Table 1 captions).
6. **Clarify the welfare metric** (initial condition, ergodic weighting) and report both same-initial-state and ergodic-mean comparisons.
7. **Robustness:** simultaneous-move timing; lender risk aversion; Pareto weights; $\lambda$; report grid sizes and accuracy diagnostics.
8. **Improve the contagion decomposition** in Section 6.2, or at least discuss carefully why it is not a clean measure of the externality and why the comparison to Beirne–Fratzscher is not apples-to-apples.
9. **Engage the pecuniary-externality/overborrowing and fiscal-rules literatures** explicitly, and define the notion of constrained efficiency that the central borrower implements.
10. **Discuss lenders' welfare** and whether the proposed arrangements are Pareto-improving.
11. **Thorough proofread** and promotion of Figure 6 to the main text.

I would encourage the authors to persevere: the ex-ante/ex-post distinction and the tax characterization are worth developing, and with the quantitative foundations shored up this could become a useful contribution to the debate on euro-area fiscal architecture.