# Referee Report

**Manuscript:** "The Global Factor in Neutral Policy Rates: Some Implications for Exchange Rates, Monetary Policy, and Policy Coordination"
**Author:** Richard Clarida
**Venue context:** Federal Reserve IFDP No. 1244 (April 2019); prepared for the BIS Annual Research Conference; revision of NBER WP 23562.

---

## 1. Summary of the Paper

The paper asks what the presence of a *global* component in country-specific neutral real policy rates (r*) implies for (i) the conduct of optimal monetary policy, (ii) nominal exchange rate determination, and (iii) the case for international monetary policy cooperation versus the weaker notion of "coordination."

The paper proceeds in three parts:

- **Section II** presents descriptive evidence, mostly reproducing Holston–Laubach–Williams (2017) r* estimates for the US, UK, euro area, and Canada (Figure 1), comparing the US r* to a 1y4y TIPS forward (Figure 2) and the UK r* to a 1y5y linker forward (Figure 3), and constructing the "equilibrium error" from the cointegrating vector reported in HLW (Figure 4). Figures 5–6 report that this equilibrium error is correlated 0.70 with the nominal trade-weighted dollar when the error is led by 12 quarters.

- **Section III** develops a two-country log-linear DSGE model (σ = 1, Cobb–Douglas consumption aggregator, producer-currency pricing, Calvo pricing at home, exogenous supply-determined foreign output). The key analytical result is the exchange-rate decomposition in equation (3): eₜ = pₜ + xₜ + Σβ… wait, more precisely eₜ = pₜ + xₜ − Eₜ Σᵢ≥0 (r*ₜ₊ᵢ − r*F,ₜ₊ᵢ) — a PPP term, a business-cycle term, and a present value of expected neutral-rate differentials. Optimal policy is a forward-looking Taylor rule in which r*ₜ enters one-for-one (equation block (4)). Country-specific r* shocks require exchange-rate adjustment; purely global r* shocks do not, since the common policy-rate response "does all the work."

- **Section IV** generalizes to σ > 1 with b = ½ (following CGG 2002), so that cross-country spillovers arise. Equations (7)–(13) show that each country's r* then depends on *both* countries' expected productivity growth and output gaps even if national productivity processes are independent. The paper argues that this creates real value from *coordination* (information sharing and joint signal extraction about unobserved r*'s and output gaps), while the gains from *cooperation* — which requires the policy rate to respond to a weighted index of home and foreign inflation, equation (16) — are likely small and may be outweighed by costs to central bank communication and credibility.

The main claimed contributions are: (a) the structural exchange-rate decomposition featuring the present value of neutral-rate differentials; (b) the observation that global r* shocks require no exchange-rate adjustment; (c) the result that general-equilibrium spillovers generate a common component in r* even absent a common productivity factor; (d) the empirical "novel regularity" relating the HLW VECM equilibrium error to the trade-weighted dollar; and (e) the credibility/communication argument against formal cooperation.

---

## 2. Overall Assessment

This is a thoughtful, well-motivated, and genuinely useful conceptual essay by an author with deep expertise in this literature. The central organizing idea — that the *decomposition* of r* into global and country-specific components has sharply different implications for exchange rates and for the correlation of policy rates — is important, correct within the model, and under-appreciated in policy discussion. Points (b) and (c) above are the most valuable intellectual contributions, and point (c) in particular is a clean and pedagogically effective result.

However, the paper is best characterized as a **policy-oriented synthesis and exposition** rather than a paper making a substantial new theoretical or empirical contribution. Judged against a general-interest or top field journal standard (*JIE*, *JME*, *AEJ:Macro*), I would find the paper insufficient in its current form, for three main reasons:

1. **The theoretical results are close to known results.** The exchange-rate decomposition in (3) and (10) is essentially an algebraic rearrangement of the Euler equation, goods-market clearing, and the terms-of-trade condition already in Galí–Monacelli (2005), CGG (2002), and Clarida (2014). The paper is candid about building on these, but the marginal analytical content should be stated more precisely.

2. **The empirical component is very weak** — it is the one part of the paper advertised as "novel" ("We document a novel empirical regularity," Abstract), and yet it consists of two eyeballed time-series plots and a single reported correlation of 0.70 with no standard errors, no statistical inference, no stationarity discussion, and no treatment of the fact that the "equilibrium error" is a generated regressor from a filtered, unobserved-components model. As written, this result is not credible and, more importantly, is *not connected* to the theory in the paper (see §5 below). This is my most serious concern.

3. **The cooperation/credibility argument is asserted rather than modeled.** It is intuitively appealing but remains an informal conjecture; nothing in the paper's formal framework generates a cost of cooperation.

With substantial strengthening of the empirical section (or its honest demotion to "suggestive motivation") and sharper delineation of what is new, this could be a valuable contribution to a policy-oriented outlet (*JMCB*, *IJCB*, *Journal of Economic Dynamics and Control*, or a conference volume — which, given the BIS conference provenance, appears to be the intended home).

---

## 3. Importance and Originality of the Research Question

**Strengths.** The question is timely and policy-relevant. Post-2008, time-varying r* became a central input to policy communication at the Fed, BoE, and ECB, and HLW's finding of a large common component across advanced economies raised exactly the question the paper poses: does a *global* r* factor change how central banks should behave, and does it strengthen the case for cooperation? The paper's insight that answers differ sharply depending on whether an r* shock is global or idiosyncratic is a genuinely useful organizing principle, and item 7 in the Section III list ("This may look like, but is not, a globally inefficient 'currency war'") is a valuable clarification for policy debate.

**Limitations.** The originality is modest relative to the stated ambition. The abstract's framing ("The main contribution of the paper is in Section IV…") sits somewhat awkwardly with the fact that Section IV is explicitly "based on CGG (2002)," and equations (6)–(9) and (11) are stated as being derived in CGG (2002) and Clarida (2014). The genuinely new step — that σ ≠ 1 spillovers create a common r* factor from independent national productivity (equation block (12), numerical example (16)–(18)) — is worth emphasizing far more prominently and developing further, since it is the paper's cleanest original theoretical point.

---

## 4. Relationship to the Literature

The paper engages appropriately with the r* measurement literature (LW 2003, HLW 2017, Hamilton et al., King–Low, Rachel–Smith, IMF 2013) and the classic cooperation literature (Taylor 1982, Obstfeld–Rogoff 2002, CGG 2002, Engel 2009). Woodford (2010) on globalization and monetary control is cited in the references.

**Gaps that should be addressed:**

- **The global financial cycle literature is entirely absent.** Rey's work on the dilemma/trilemma, and the literature on the dollar as a global factor in risk premia and capital flows, is directly relevant: an alternative reading of Figures 5–6 is that the dollar and cross-country r* estimates are jointly driven by a global financial/risk factor rather than by the mechanism in the model. Since the paper's empirical exhibit is a dollar–r* correlation, this omission is conspicuous.

- **UIP deviations and currency risk premia.** Equation (3)/(10) is derived under an Euler equation that implies UIP up to log-linearization. Given the vast evidence against UIP at the horizons relevant for a present-value exchange-rate relation (and the "exchange rate disconnect" literature more broadly), the paper should at minimum discuss how a time-varying risk premium would enter (3) and whether it would contaminate the interpretation of Figures 5–6. This matters a great deal: much of the empirical failure of present-value exchange-rate models is attributable precisely to the omitted risk-premium term.

- **Safe-asset demand and convenience yields.** The conclusion (p. 21) acknowledges the omission of "asset market imperfections and institutional and individual desires to hold safe assets," but since these are *leading* candidate explanations for the global decline in r*, a paragraph explaining how they would modify the analysis would be valuable, not merely a disclaimer.

- Several works listed in the references (Cook–Devereux 2013 on the world liquidity trap; Ferrari–Kearns–Schrimpf 2016 on high-frequency FX transmission; Galí 2017 on forward guidance and exchange rates; Kydland–Prescott 1977) appear **never to be cited in the text.** Either integrate them or remove them.

---

## 5. The Theoretical/Conceptual Argument

### 5.1 Validity

Within its assumptions, the algebra appears internally consistent, and the special cases nest correctly (the paper notes σ = 1 reduces (7)–(13) to the Section III counterparts). The key structural relations follow from: the log-linear Euler equation, Cole–Obstfeld balanced trade, goods-market clearing (sₜ = aₜ + xₜ), PCP + LOOP (eₜ = sₜ + pₜ), and long-run PPP. The argument that the nominal exchange rate must have a unit root because time-consistent policy delivers a stationary inflation rate but not a stationary price level (p. 14) is correct and nicely stated.

### 5.2 Specific concerns and requests for clarification

**(a) The asymmetric Section III setup is doing a lot of work and is not "without loss of generality."** The paper states (p. 7) that "without loss of generality, we assume in this section the 'foreign' country operates always at its supply determined level of output" with a constant foreign price level. This is *not* without loss of generality — it removes foreign cost-push shocks, forces πF ≡ 0, and makes rF* mechanically equal to Eₜ Δa^F. The subsequent statement that "exchange rates do not need to adjust to the global component in neutral policy rates" (result 6, p. 13) then follows almost by construction, since the global factor enters r* and rF* symmetrically by assumption. Please either (i) state this as a simplifying assumption whose consequences are then traced, or (ii) show the result survives in the symmetric two-country setting of Section IV. Related: in Section IV, is result 6 still exactly true when σ ≠ 1 and output gaps differ? Equation (13) suggests the differential depends on Eₜ₊₁(xₜ₊₁ − x^F,ₜ₊₁), so global shocks with asymmetric transmission would *not* be exchange-rate neutral. This qualification should be explicit.

**(b) "No gains to cooperation" in Section III.** Point 2 on p. 12 asserts that with σ = 1 "there is no gain to policy cooperation so that the Nash best response policy rules… lead to the maximum level global welfare that can be obtained under discretion." Given the asymmetric structure of Section III (foreign output exogenous, foreign prices fixed), what is the foreign policymaker even optimizing? The claim should be attributed to CGG (2002)/Galí–Monacelli with the precise conditions (σ = 1 *and* Cobb–Douglas/unit trade elasticity, delivering the Cole–Obstfeld case), and the welfare criterion under which it holds should be stated.

**(c) Is the r* term in (3) well-defined?** Equation (3) involves Eₜ Σᵢ₌₀^∞ (r*ₜ₊ᵢ − r*F,ₜ₊ᵢ), an *undiscounted* infinite sum. The paper then notes (p. 8) that under stationarity of aₜ, "aₜ + Eₜ Σᵢ₌₁^∞ Δaₜ₊ᵢ = 0," and later (p. 13, result 5) writes "Eₜ Σᵢ₌₁^∞ r^H*ₜ = aₜ." The sum converges only because r* − rF* = Eₜ Δaₜ₊₁ telescopes under mean-reverting aₜ. This should be spelled out explicitly, because it makes clear that the entire present-value r* term is, in this model, *nothing other than −aₜ* (the relative productivity level). In other words, the "novel decomposition" in (3) is observationally equivalent to eₜ = pₜ + xₜ − aₜ. This is worth confronting head-on: is the r* present-value term genuinely adding information beyond relative productivity, or is it a relabeling? In Section IV (equation 13) the answer is more interesting because output gaps enter, but the Section III case deserves a candid note.

**(d) Dating/indexing details.** There are several places where the timing convention should be checked and made explicit: the summation in (3) begins at i = 0 while the definition r*ₜ − r*F,ₜ = Eₜ Δaₜ₊₁ is forward-dated; equation (7)–(9) use Eₜ of both Δy̅ₜ₊₁ and Δxₜ₊₁ but the coefficient σ vs. (σ−1)/2 pattern should be verified. Given transcription issues in the manuscript (see §8), I could not fully verify equations (7), (8), (11), (12), (16), and (18). **I strongly recommend an appendix with complete derivations.** In particular, in the numerical example, please verify (18): with σ = 3, φ = 1, it is not transparent to the reader how the coefficients 10/8, −2/8, 3/8, −1/8 obtain from (12) and (16), and the intermediate expression on p. 19 appears to contain typographical errors.

**(e) The "bad news, good news" discussion (p. 13–14).** The condition stated is that a positive cost-push shock appreciates the nominal exchange rate "if α… is less than λ." Please provide the derivation. From (5), the effect of uₜ on eₜ operates through ψ(1 + …) and the output-gap term −(λ/α)ψuₜ; the sign condition should be displayed explicitly rather than asserted, and it should be clarified whether it depends on ρ and β as well.

**(f) The cooperation-credibility argument is not modeled.** Section IV's central policy claim — that "the all-in cost to a regime of policy cooperation could swamp the theoretical benefits" (p. 15) — is an informal conjecture. The mechanism (a rule responding to foreign inflation is hard to communicate, eroding credibility of the domestic inflation target) is plausible and I find it intuitively persuasive, but it is asserted, not derived. Even a sketch — e.g., an imperfect-credibility setup in which private-sector inflation expectations depend on the *observed* alignment between the policy rate and domestic inflation — would transform this from an opinion into a contribution. Absent that, the language should be moderated: "we should not bemoan the absence of formal monetary policy cooperation, we should celebrate it!" (p. 15) overstates what the paper establishes. Note also the tension with the appeal to Obstfeld–Rogoff (2002)-style calibrations: if the gains to cooperation are already known to be small, the credibility argument is a second-order consideration and should be framed as such.

**(g) Coordination vs. cooperation: the information-sharing case.** The claim that central banks may have "comparative advantage in nowcasting" foreign variables and that pooling improves home r* estimation (p. 20) is sensible. But it is worth asking why this requires *coordination* rather than simply each central bank using publicly available foreign data and published foreign-central-bank forecasts, which are already widely disseminated. What is the informational friction? Is the claim about private information, or about modeling capacity? The Orphanides (2004) real-time critique is invoked (p. 20) but cuts both ways: if r* and output gaps are badly measured in real time, coordination on *shared misperceptions* could amplify rather than mitigate policy error. This deserves discussion.

---

## 6. Data, Measurement, and Empirical Strategy

This is the weakest part of the manuscript and, in my view, the principal obstacle to publication in a peer-reviewed outlet.

### 6.1 The Figure 5–6 result

The abstract advertises: "We document a novel empirical regularity between the equilibrium error in the VECM representation of the empirical Holston Laubach Williams (2017) four country r* model and the value of the nominal trade weighted dollar. In fact, the correlation between the dollar and the 12 quarter lag of the HLW equilibrium error is estimated to be 0.7."

Problems:

1. **No inference whatsoever.** A single correlation is reported with no standard error, no confidence interval, no sample size, and no sample period stated in the text. With roughly 25 years of quarterly data on two highly persistent (likely near-unit-root) series, a correlation of 0.70 is entirely consistent with spurious correlation. This needs, at minimum: a Newey–West or HAC-corrected inference procedure, a statement of the sample, and ideally a bootstrap or Monte Carlo assessment against a null of independent persistent processes. The dollar index is plotted in *levels* (65–115) against the equilibrium error in levels; the risk of spurious regression is acute.

2. **The 12-quarter lead is not justified and appears to be selected ex post.** "As shown in Figure 6, the equilibrium error appears to lead the trade weighted dollar by about 12 quarters." Why 12? Was this chosen by inspecting the cross-correlogram? If so, the reported 0.70 is a maximum over a set of candidate lags and its distribution is not that of a single pre-specified correlation. Please report the *entire* cross-correlogram over, say, −20 to +20 quarters, and adjust inference for the selection.

3. **The theory predicts no such lead.** This is the deepest problem. Equation (3)/(10) is a *contemporaneous* present-value relation: today's exchange rate reflects *today's expectation* of the future r* path. Nothing in the model implies that an r* differential leads the exchange rate by three years. If anything, a forward-looking asset price should respond *immediately* or *lead* the realized r* differential. A three-year lead of r* over the dollar is, on its face, evidence *against* the model's efficient-markets present-value structure. The paper does not acknowledge this tension. Either (i) explain what mechanism in the model or a plausible extension (learning? sticky expectations? slow-moving capital?) generates the lead, or (ii) present the result as a puzzle rather than as supportive evidence.

4. **Sign and magnitude are never mapped to the model.** The paper writes: "if today the neutral real rate at home is expected in the future to lie below the neutral real rate abroad, the nominal exchange rate today must weaken relative to domestic prices" (p. 9). But the empirical exhibit uses the level of the dollar index, not the dollar *relative to domestic prices*, and omits the pₜ and xₜ terms in (3). The correct test of (3) would be to construct the *residual* eₜ − pₜ − xₜ and relate it to the present value of r* differentials, with attention to the sign convention (is eₜ dollars per foreign currency or the reverse? the dollar index moves the opposite way). As presented, I cannot even determine whether the correlation has the sign the theory predicts. Please state the sign convention explicitly and show the mapping.

5. **The HLW equilibrium error is a generated regressor with enormous estimation uncertainty.** HLW's own r* estimates carry very wide confidence intervals (their paper is explicit about this), and the cointegrating vector coefficients are themselves estimated. Constructing an "equilibrium error" as US r* minus an index of the other three r*'s, with weights equal to (minus) HLW's estimated cointegrating coefficients, compounds two sources of estimation error. The paper reports the error to two decimals on a scale of roughly ±1.0 (Figure 4) — plausibly smaller than the standard error of the underlying r* estimates. No error bands are shown anywhere. **All r* figures (1–4) should display confidence bands**, and the paper should state whether the equilibrium error is statistically distinguishable from zero at any date.

6. **Figure 4 axis inconsistency.** The Figure 4 caption and title say "Equilibrium Error in HLW VECM," but the axis runs 0.00–4.00 and the plotted series are labeled "HW_r*_US" and "HLW_r*_index_UK,EZ,CA" — i.e., the figure shows the two *levels*, not the error. The error appears only in Figures 5–6 (range roughly −1 to +1). The text on p. 6 does explain that "the difference between these two series is the equilibrium error," but the caption is misleading. Please relabel.

7. **Figures 2 and 3 are informally evaluated.** The text notes the US r*–TIPS forward alignment is "noteworthy" while the UK relationship is "much looser." No correlations, regressions, or units/vintage details are given. The TIPS 1y4y forward is a nominal-real forward containing inflation risk and liquidity premia; the HLW r* is a slow-moving filtered trend. The "alignment" is largely a shared downward drift. If these figures are retained as motivation, label them as such; if they are meant as validation, they need actual statistics.

8. **Vintage and data documentation.** Figure 1 is stated to be "as of July 2016," yet the paper is dated April 2019 and cites HLW (2017). Which r* vintage underlies Figures 4–6? Are the TWD data the broad or major-currency index? Nominal or real? Is the sample the same across figures? A short data appendix is needed.

### 6.2 What I would recommend

Either:

**(A)** Substantially upgrade the empirics: a proper VECM estimation with the dollar included, formal cointegration tests, HAC inference, the full cross-correlogram, error bands on r*, a direct test of (3) using constructed pₜ and xₜ, and a horse race against a global-financial-cycle proxy (VIX, global risk factor, or the dollar-factor from the exchange-rate literature); or

**(B)** Be explicit that Section II and Figures 5–6 are *illustrative motivation*, remove the claim of a "novel empirical regularity" from the abstract, and reframe the correlation as a suggestive stylized fact warranting future investigation.

Option (B) is entirely respectable for a conference paper and is, I think, the honest characterization of what the current evidence supports. Option (A) would make this a considerably stronger paper.

---

## 7. Do the Results Support the Conclusions?

**Supported:**
- That r* enters the optimal rule one-for-one and that a common global r* factor mechanically correlates policy rates without cooperation (Section III, result 1; equation block (4)). Clean and correct.
- That global r* shocks require no exchange-rate adjustment *in the specific symmetric-transmission case considered* (result 6), with the caveats in §5.2(a).
- That σ ≠ 1 spillovers create a common r* component from independent national productivity (equation block (12); example (16)–(18)). This is the paper's strongest original result, conditional on verifying the algebra.
- That implementing cooperative rules requires responding to foreign inflation (equation 16), following CGG (2002).

**Not adequately supported:**
- The abstract's claim of a documented "novel empirical regularity" (see §6).
- "There could well be significant costs to central bank communication and credibility under a regime of formal policy cooperation" (abstract) — plausible, unmodeled, untested.
- "Gains to policy coordination could be substantial" (abstract) — "substantial" is not quantified anywhere. The paper offers no calibration of the welfare gain from improved r* signal extraction. Given the paper's own appeal to the literature finding *modest* cooperation gains, a symmetric skepticism should be applied to coordination gains, or a back-of-envelope calculation provided (e.g., how much does a 50 bp reduction in the r* measurement-error standard deviation improve the loss function?).
- Result 4 ("not a 'beggar thy neighbor' policy") is correct *given* Cole–Obstfeld balanced trade, but this is precisely the assumption that shuts down the expenditure-switching/terms-of-trade externality that beggar-thy-neighbor concerns are about. The conclusion is therefore assumption-driven and should be flagged as such rather than presented as a general result.

---

## 8. Robustness, Alternative Explanations, External Validity

**Alternative explanations for the empirical exhibit** are not considered at all. Candidates: (i) a global risk/financial-cycle factor driving both dollar and cross-country real rates; (ii) common trends producing spurious correlation; (iii) reverse causality, in which dollar movements affect measured output gaps and hence filtered r* estimates (the HLW filter uses output and inflation data that the dollar plausibly influences — a real endogeneity concern given that HLW's r* is extracted from an IS-Phillips curve system); (iv) fiscal/safe-asset shifts.

**Robustness within the theory** is largely absent. The paper honestly flags the special-case nature of PCP, Cobb–Douglas/CES, and Cole–Obstfeld (p. 21: "clearly special cases. Further research on the generality of the results in this paper is warranted"). I appreciate the candor, but at least one robustness direction should be explored within the paper, because the *specific* assumptions are known to be pivotal:
- **Local-currency pricing** would break eₜ = sₜ + pₜ and alter the exchange-rate decomposition materially, and would change the cooperation calculus (Engel 2009, already cited, is directly about this).
- **Departure from Cole–Obstfeld** (b ≠ ½ with σ ≠ 1, or incomplete markets) introduces current-account dynamics and a wedge in the Euler equation, which would add a net-foreign-asset term to (3) — plausibly important for the dollar.
- **Deviations from UIP** — see §4.

**External validity.** The framework is two-country, symmetric, advanced-economy, flexible-exchange-rate. HLW covers four advanced economies; whether the analysis extends to EMEs with dollar-denominated liabilities and managed exchange rates is asserted ("even including a number of emerging economies with flexible exchange rates," p. 15) but not examined. Also, the paper's framework has no ZLB, yet the sample period and the policy motivation are precisely about the post-crisis era when several of these central banks were constrained. At the ZLB, a *global* decline in r* cannot be accommodated by a common policy-rate cut, so result 6 and the "no currency war" conclusion may fail exactly when they matter most. This is a significant omission — Cook–Devereux (2013), already in the reference list, addresses the global liquidity trap and should be engaged.

---

## 9. Clarity, Organization, and Presentation

The writing is clear and the exposition is engaging; the numbered list of seven implications (pp. 12–13) is an effective device. However, the manuscript requires a thorough editorial pass.

**Equation display.** As transmitted, many equations are garbled (e.g., the utility function on p. 7, the budget constraint, equations (7), (8), (11), (12), the intermediate expression on p. 19, and equation (16) in Section IV). Some of this may be PDF-to-text conversion, but I could not verify substantial portions of the algebra. Please ensure clean typesetting and add a derivations appendix.

**Equation numbering error.** There are **two** equations numbered (16): the numerical example on p. 19 and the cooperative policy rule on p. 20. Renumber.

**Typos and infelicities** (partial list):
- Abstract: "Global shocks to r* under optimal policy require no exchange rate adjustment because passing though r* shocks" → "through."
- Abstract: "r*'s are unobserved" — apostrophe misuse recurs throughout ("r*'s", "Philipps curve").
- p. 7: "global as well as country specific **stocks** to r*" → "shocks."
- p. 7: "we also normalize the non-supply of labor" → presumably "net supply" or "time endowment."
- "Cobb-Douglass" (recurring) → "Cobb-Douglas."
- "Philipps curve" (recurring) → "Phillips curve."
- p. 12: "in the absence policy cooperation" → "in the absence of."
- p. 13: "bemoan" sentence and the exclamation marks (pp. 15, 16) are informal for a journal submission.
- p. 5: "As the HLW econometric approach uses no data on TIPS yields or forwards **so**, the alignment" — garbled.
- Figures: "Equilibiurm," "Vecm," "HW_r*_US" (should be HLW).
- Reference list: "Krugman, P. M. Obstfeld, M. Melitz, International Economics Prentice Hall Page 2011" is malformed; Rachel–Smith is listed under "Lukasz, R." (the author's given name); Galí (2008) title capitalization is inconsistent; Hamilton et al. is dated 2016 in the reference list but 2015 in the text.
- In-text citation dates for Hamilton et al. and Rachel–Smith should be reconciled.

**Figures.** All figures lack axis labels, units, sample dates on the axes, and source notes. Figures 2 and 3 have no legend clarifying units (percent, annualized?). Figures 5 and 6 use dual axes without indicating which series maps to which. Every figure needs a proper note stating source, sample, units, and construction. Confidence bands should be added where estimates are plotted.

**Structure.** I would suggest: (i) moving the empirical material to a clearly labeled "Motivating Evidence" section with appropriately hedged language, or to an expanded and rigorous Section V; (ii) adding an explicit statement early on of what is new relative to CGG (2002), Galí–Monacelli (2005), and Clarida (2014); (iii) adding a derivations appendix; (iv) adding a short subsection on the ZLB and on UIP deviations.

---

## 10. Specific Requests to the Author

1. Add a derivations appendix; verify (7), (8), (11), (12), (18) and the "bad news good news" sign condition.
2. State precisely, in the introduction, which results are new and which are taken from CGG (2002)/GM (2005)/Clarida (2014).
3. Replace "without loss of generality" (p. 7) with an accurate description of the asymmetric Section III assumptions, and state whether result 6 survives in the symmetric Section IV model.
4. Confront the observational equivalence of the present-value r* term and relative productivity aₜ in Section III (§5.2(c)).
5. Either upgrade the Figure 5–6 analysis with formal inference, the full cross-correlogram, error bands, an explicit sign convention, and a horse race against a global-risk proxy; or reframe it as suggestive and remove "novel empirical regularity" from the abstract.
6. Explain why theory would predict a 12-quarter lead, or present the lead as a puzzle.
7. Add confidence bands to Figures 1–4 and document data vintages and sources.
8. Discuss UIP/risk-premium deviations and how they enter (3)/(10).
9. Discuss the ZLB and engage Cook–Devereux (2013).
10. Engage the global-financial-cycle literature.
11. Either sketch a model in which cooperation damages credibility, or moderate the claims and label them as conjecture.
12. Quantify, at least roughly, the "substantial" gains to coordination.
13. Full copy-edit; fix duplicate equation (16); clean references; remove uncited references.

---

## 11. Recommendation

**Major revision** if the target is a policy-oriented journal or conference volume (*IJCB*, *JMCB*, *JEDC*, BIS volume). The conceptual contribution is worthwhile and the exposition is valuable, but the empirical claims must be either properly substantiated or clearly demoted, the novelty relative to CGG (2002) must be sharply delineated, and the cooperation-credibility argument must be either modeled or explicitly labeled as conjecture.

**Reject** in current form for a general-interest or top field journal, on grounds of limited marginal theoretical contribution and inadequate empirical work. The paper could reach that bar if the σ ≠ 1 "endogenous global r* factor" result were developed into a full contribution (comparative statics, calibration, quantification of the common component it generates, and a confrontation with the HLW evidence on how much of the cross-country r* comovement is *general-equilibrium-induced* rather than driven by common fundamentals). That would be a genuinely novel and interesting paper, and the seeds of it are already in equation block (12).