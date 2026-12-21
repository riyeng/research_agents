# Referee Report

**Manuscript:** "Avoiding Sovereign Default Contagion: A Normative Analysis" by Sergio de Ferra and Enrico Mallucci (IFDP 1275, February 2020)

---

## 1. Summary

The paper asks whether debtor countries that share a common pool of risk-averse creditors should coordinate their sovereign borrowing and default policies, and which arrangements are welfare-improving. The framework is a two-country Eaton–Gersovitz model with one-period debt, no recovery, and a single risk-averse representative lender, closely following Arellano, Bai and Lizarazo (2017). Because the lender's stochastic discount factor depends on its wealth, borrowing and default in one country affect the bond price faced by the other.

The model adds three features:

- country heterogeneity in default costs and endowment processes;
- a correlated bivariate AR(1) endowment process;
- a within-period leader–follower timing in which "Outskirt" (Italy) moves before "Periphery" (Greece, Portugal and Spain aggregated).

The authors study four arrangements: unanticipated bailouts, anticipated bailouts, a "central borrower," and Pigouvian taxes on debt.

The main findings (Tables 3, 5, 6) are:

- Unanticipated bailouts raise everyone's welfare slightly.
- Anticipated bailouts induce more borrowing and lower borrower welfare (−0.15%, −0.11%) while raising lender welfare (+0.42%).
- A central borrower that maximizes the sum of the two borrowers' utilities borrows less, defaults less, and raises borrower welfare (+0.06%, +0.12%) at the expense of lenders (−0.07%).
- A state-contingent Pigouvian tax on debt implements the central-borrower allocation. The tax is on average higher in the riskier country, countercyclical, and increasing in both countries' debt.

The policy conclusion is that ex-ante arrangements dominate ex-post bailouts.

**Overall assessment.** The question is relevant, and extending the Arellano–Bai–Lizarazo framework to normative analysis is a natural and useful step. In its current form, however, the paper has several substantive problems:

- The nature of the externality and the welfare criterion are not clearly characterized.
- The equilibrium concept (especially the leader–follower structure and the bailout game) is imprecisely specified, and in places internally inconsistent.
- The calibration and measurement choices limit the quantitative credibility of very small welfare numbers.
- The Pigouvian-tax implementation result is asserted rather than demonstrated.
- The manuscript contains numerous inconsistencies between text, tables and equations.

I view these as addressable, but they require a major revision.

---

## 2. Importance, Originality and Relation to the Literature

**Strengths**

- The question of whether cross-country arrangements mitigate or amplify sovereign risk is important for euro-area institutional design. A quantitative normative treatment of horizontal contagion through a common creditor is, as the authors argue, distinct from the "vertical" bailouts in Gourinchas et al. (2019) and Azzimonti and Quadrini (2018).
- Moving from the positive analysis in Arellano et al. (2017) to welfare and implementation is a reasonable contribution.

**Concerns**

1. **Relationship to the bailout and fiscal-union literature.** The literature review omits quantitative sovereign-default papers that explicitly model bailouts and official lending, conditionality, and moral hazard. Examples the authors should engage with are Roch and Uhlig (2018, JIE) on bailouts and sovereign debt crises, Fink and Scholl (2016, JIE) on bailouts with conditionality, and Tirole (2015, AER) on country solidarity. Work on fiscal unions in monetary unions (e.g., Farhi and Werning) is also relevant to the "central borrower" interpretation. Positioning relative to these papers is needed to establish what is new. In particular, the moral-hazard result for anticipated bailouts is the expected one in that literature, and the paper should explain what the common-creditor channel adds.

2. **The policy question addressed is narrower than the motivation suggests.** The introduction motivates the paper with the euro-area debate on cross-country arrangements. In that debate, however, the relevant providers of bailouts were primarily core creditor countries and official institutions (EFSF/ESM, IMF), and transfers took the form of conditional loans. The model has no core country, and its bailouts are unconditional grants between two debtor blocks (Italy bailing out Greece/Spain/Portugal and vice versa). The abstract's framing ("Should debtor countries support each other?") is more accurate than parts of the introduction and conclusion, which draw general lessons about "ex-post vs ex-ante policies." The paper should temper its policy conclusions accordingly, or extend the model.

---

## 3. Theoretical Framework and Conceptual Issues

### 3.1 Nature of the externality and the welfare criterion

This is the central conceptual issue.

**The externality is largely pecuniary and redistributive.** The cross-country spillover operates through the lender's marginal utility. A lower bond price for Periphery when Outskirt borrows more is, to a first order, a transfer between borrowers and the lender.

**The central borrower's objective excludes the lender.** The central borrower maximizes u(c_O)+u(c_P) (eq. 42). This is not "global welfare" as claimed in the introduction ("maximizes global welfare (i.e. the welfare of all the countries in the economy)") and in Section 7.3. The central-borrower result (borrowers gain, lender loses, Table 5) is therefore at least partly a story of borrowers coordinating to exercise joint market power against a lender with limited absorptive capacity. It is not necessarily a correction of an inefficiency.

**The authors should decompose the sources of the gains:**

- (i) reduced deadweight default costs (the φ output losses and exclusion), which are genuine efficiency gains; versus
- (ii) improved terms of trade vis-à-vis the lender, which are redistributive.

A Pareto-weighted planner including the lender, or a compensation test, would clarify whether the central borrower raises total surplus. With the numbers in Table 5, the sign of any aggregate is not obvious.

**The spillover also operates without default.** Because the lender's current consumption c_L falls when total purchases q_O b'_O + q_P b'_P rise (eq. 4), bond prices depend on aggregate issuance even absent default risk. Part of the "contagion" is therefore a limited-market-size effect rather than default contagion per se. A counterfactual with default-free debt would help isolate how much of the externality is about default.

### 3.2 The lender's problem

- Footnote 7 says "we do allow for the existence of risk-free assets," while the text and equation (4) contain no risk-free asset. Presumably "do not" is meant.
- With no risk-free asset, the lender's only saving vehicle is risky sovereign debt. Bond prices thus embed the lender's intertemporal smoothing motive. This mechanically strengthens the wealth channel, and the Kyle (2001) argument in footnote 7 does not resolve the point quantitatively.
- Please state the market-clearing condition (b_{L,i} = b_i) explicitly. Also clarify the arguments of q_i in eq. (7), which are written as q_i(s', b'_L) but must depend on current choices through c_L.

### 3.3 Equilibrium concept: leader–follower timing

The within-period sequential timing is justified only by country size (Section 3). This is not a strong justification. More importantly, the paper does not state whether Outskirt internalizes Periphery's reaction to its own choice b'_O.

- The forecasting rules (13)–(14), H(·) and D(·), are functions of the current state (y_O, y_P, b_O, b_P) only. This suggests Outskirt does *not* internalize the follower's reaction.
- The solution algorithm (Appendix 9.7, step 4) instead solves Periphery's problem "for every possible Outskirt's borrowing strategy b'_O." This suggests a genuine Stackelberg leader that does internalize the reaction.

These are different games with different externalities, and the Pigouvian-tax derivation depends on which is intended. Please:

- define the game precisely, including the information sets and the strategy space of the leader;
- show the leader's problem with the reaction function explicitly;
- report how results change under simultaneous moves.

The central borrower chooses both debts jointly, so part of its gain may come simply from removing the leader–follower structure rather than from internalizing the wealth externality. A decomposition would be informative.

The authors should also comment on existence and uniqueness of the Markov equilibrium, given the within-period price fixed point (Appendix, step 4a) and the multi-player strategic interaction. Is convergence of the finite-horizon iteration robust to initial conditions and grid choices?

### 3.4 Bailout game

**1. Unanticipated bailouts are not an equilibrium object.** The model is simulated for 10,000 periods with unanticipated bailouts (Table 3, column 3). This implies agents are repeatedly surprised, which is inconsistent with rational expectations. This exercise should be interpreted explicitly as a non-equilibrium benchmark (a commitment-type upper bound). The paper's conclusion that "bailouts improve welfare as long as they are not anticipated" should be framed in that light. The welfare-relevant comparison is anticipated bailouts versus no bailouts.

**2. The parameter ψ in eqs. (34) and (41) is never defined or calibrated.** It determines the split of the bailout surplus between donor and recipient. It therefore likely matters for both the extent of moral hazard and the welfare results in Table 5. Please define it, report its value, and show sensitivity.

**3. Bailout decisions and strategic use.**
- In eq. (28), Outskirt chooses 1^T_P, while its own receipt of transfers depends on a forecast of Periphery's bailout decision. It is unclear how the leader–follower timing interacts with the bailout decisions.
- It is also unclear whether a country can strategically "announce" default to extract transfers. In the anticipated case, governments may borrow into the transfer region precisely to extract T_min + ψ.
- The mechanism behind moral hazard should be made explicit. Since bailouts are mutually beneficial ex post, why does borrower welfare fall ex ante? Presumably each government fails to internalize the expected transfer cost it imposes on the other (a common-pool problem). Policy-function plots comparing anticipated bailouts with the baseline would make this transparent.

**4. Anticipated-bailout moments are hard to rationalize.**
- Outskirt's default rate doubles to 1.6%, while Periphery's falls to 0.7%.
- Spread volatility exceeds 3,000 bp for Outskirt.
- Lenders gain 0.42%, which is explained as "higher government debt translates into higher investors' wealth." Since lenders pay q for these bonds, more debt per se does not raise lender wealth. The gain must come from the risk premium or reduced default losses, and should be explained precisely.

The very large spread volatility suggests either extreme outliers or numerical issues near the default frontier. Please report distributions, not just means, and check grid sensitivity.

**5. Limited policy space.** The paper's conclusion that "ex-post policies are counterproductive" rests on one specific bailout design: unconditional grants equal to T_min + ψ. Bianchi (2016), which the authors cite, shows that bailouts combined with ex-ante macroprudential policy can be welfare improving. Natural extensions would discipline the conclusion, for example:
- bailouts combined with debt limits or taxes;
- bailouts with conditionality or repayment, i.e., loans rather than grants;
- a cap on transfers.

### 3.5 Central borrower

- In eq. (42) the continuation terms use the current d_O, d_P where next-period default decisions d'_O, d'_P appear to be intended.
- The default decisions are "taken by individual governments ... given the borrowing choices imposed by the central borrower." The governments' value functions under this arrangement are not written down, yet they determine d. Please specify them.
- Equal Pareto weights on countries of different size (A_P = 0.91) should be justified. Results under population- or GDP-weighted objectives would be informative.

### 3.6 Pigouvian tax derivation (Section 4.3)

The derivation is heuristic and has several problems.

**Problems with eqs. (48)–(50):**
- The right-hand side βE[u_c(c'_O)] ignores the default option. The envelope condition with default should involve expectations only over repayment states.
- The (1 − d_O) factors in (49) are odd for a first-order condition in a state where the country is repaying.
- In (49), the central borrower's effect on the lender's current consumption is subsumed in ∂q/∂b' without discussion.

**Inconsistencies in the text:**
- The text says τ_O "equates Periphery's borrowing policies"; it should say Outskirt's.
- The tax rebate T must be taken as given by the government for the tax to have bite. Please state this explicitly.
- The comparative statics claimed after (50) treat the derivatives ∂q/∂b' as fixed. Since these derivatives themselves depend on the debt levels, the claims are at best partial.

**The quantitative implementation claim is not demonstrated.** The paper itself notes (footnote 14) that value and price functions are not differentiable. Yet Table 6 reports state-contingent tax rates without explaining how they are computed. Please:
- describe the computation;
- solve the decentralized economy with the computed tax schedule and verify that it reproduces the central-borrower moments in Table 3;
- clarify the base of the tax (proceeds q·b') so that the mean rates of 2.6% and 6.7% can be interpreted relative to spreads.

Without these steps, the "decentralization" claim in the abstract is not supported.

---

## 4. Calibration and Measurement

**1. Debt target.** Targeting foreign-held debt with residual maturity under one year (7% and 6% of GDP) makes the model consistent with one-period debt. However, it bears little relation to the actual exposure of Italian or Spanish sovereigns, and the welfare costs of default and contagion scale with debt. The literature has largely moved to long-duration debt (e.g., the Chatterjee–Eyigungor (2012) framework the authors already cite for default costs). Long-term debt matters here in a first-order way:
- it introduces debt dilution, a distinct source of overborrowing that interacts with the cross-country externality;
- it changes the Pigouvian tax.

At minimum, the authors should discuss how their conclusions would change. Ideally they should extend the model.

**2. Aggregating Greece, Portugal and Spain into one sovereign.** This yields a single default decision for countries with very different experiences: Greece restructured, Portugal lost market access, and Spain did not lose access. The Periphery's default rate and spreads are therefore hard to map to data. Spreads for Greece are missing for 2012–2016 (footnote 17), which mechanically biases the mean spread target. Please discuss, and consider a calibration in which Periphery represents a single country.

**3. Re-entry probability.** The re-entry probability of 0.19 is based on Greece and Portugal only, but it is applied to Italy, which never lost market access.

**4. Discount factor.** The text states that "the quarterly government's discount factor β is set equal to 0.845 which correspond to the standard annual discount rate of 0.96." This is reversed: 0.96^4 ≈ 0.85, so 0.845 is an annual factor, consistent with the annual model. Moreover, β = 0.845 is low and is not "standard" in the sense of corresponding to 0.96. The impatience it implies is a key driver of overborrowing and should be acknowledged as such.

**5. Lender endowment y_L.** y_L is normalized to 1, but it governs the strength of contagion, which is the paper's central mechanism. Table 8 shows that the contagion share of spreads ranges from about 30% (y_L = 0.8) to about 10–14% (y_L = 1.2). The normalization is not innocuous. The authors should either:
- discipline y_L with data on creditor exposure to periphery debt (e.g., bank holdings relative to their wealth); or
- treat the contagion share as a calibration target.

They should also report how the *welfare* results in Table 5 vary with y_L, not just the positive moments.

**6. Output process.** The VAR uses annual World Bank GDP from 1970–2011 that is "logged, demeaned and detrended." The detrending method should be specified, and the choice to end the sample in 2011 should be explained. Please also confirm that the covariance σ_OP = 0.014 is consistent with the reported standard deviations (it implies a correlation of about 0.19).

**7. Default costs.** The specification in eq. (54) makes the loss proportional to output, so lost output is quadratic in y. The text should say this precisely.

**8. Inconsistencies between text and tables:**
- A_P is 0.92 in footnote 8 but 0.91 in Table 2.
- β_L appears as β_I in Table 2.
- Table 1's note says the sample ends in 2008Q4, while the text says 2019Q1.
- Figure 1's note says the sample ends in 2018, while the text says 2019.

---

## 5. Empirical Motivation and Model Validation

**1. Section 2 evidence.** Spreads being more correlated than linearly detrended output (Table 1) is weak evidence of contagion. Spreads are nonlinear in fundamentals, which raises their comovement near the default frontier even with common shocks. Spreads also load on common factors such as ECB policy, global risk appetite and redenomination risk. The evidence should be presented more cautiously or complemented.

**2. Counterfactual decomposition (Table 4).** Fixing one country's endowment at its mean conflates two things: (i) the common-lender wealth channel, and (ii) the removal of correlated fundamentals. With correlated shocks (σ_OP > 0), part of the measured "spillover" is common-shock comovement transmitted through the other country's endowment, not lender-wealth contagion.

A cleaner exercise would hold the lender's SDF fixed (e.g., risk-neutral or very wealthy lenders) while keeping both endowments stochastic. In addition:
- The text claims spreads in both countries fall by "roughly 25%." From the tables, Outskirt's spread falls from 103 to 66 (about 36%) and Periphery's from 231 to 173 (about 25%).
- In Appendix 9.5, the text says the Periphery's contagion share falls to "9%" with y_L = 1.2. The tables give 227 vs 257, about 12%.
- The comparison with Beirne and Fratzscher (2013) mixes "27% higher" and "27% lower" interpretations, which are not equivalent.

**3. Non-targeted moments.** The fit is reasonable, but the data default rate for Periphery (2.1%) has no clear source given the aggregation. Spread volatility for Periphery is overstated (479 vs 348).

---

## 6. Welfare Computation and Inference

- Footnote 18 defines consumption-equivalent welfare changes but does not say at what initial state or distribution welfare is evaluated. Evaluation at zero debt, at the ergodic mean, or averaged over the baseline ergodic distribution including transition dynamics can yield different answers. This matters especially for the central borrower: moving to lower debt involves a transition consumption cost that ergodic comparisons ignore. Please report welfare including transitions from the baseline ergodic distribution.
- The welfare numbers are very small (0.02%–0.15%). Please report Monte Carlo standard errors across the 200 simulations and robustness to grid size and the number of quadrature nodes. Grid sizes, convergence criteria and accuracy checks are not reported anywhere. Burn-in for the simulations is also not reported.
- Utility weights in the central borrower's objective and the welfare comparison should be reconciled with country size.

---

## 7. Do the Results Support the Conclusions?

| Conclusion | Assessment |
|---|---|
| **Moral hazard from anticipated bailouts** | Supported within the model, conditional on the specific grant design and an undefined ψ. The mechanism is not shown. The general claim that ex-post policies are counterproductive is too strong given the narrow design space. |
| **Central borrower improves welfare** | Supported for borrowers. The framing as "global welfare" is not supported, given that lenders lose and are excluded from the objective. The efficiency vs redistribution decomposition is missing. |
| **Pigouvian taxes replicate the central borrower** | Not demonstrated quantitatively. The derivation is heuristic and not valid in the non-differentiable model. |
| **Policy guidance on tax design** | Plausible qualitatively. The conditional correlations in Table 6 are modest (0.08–0.31), and the column headings are inconsistent with the text, e.g., conditioning on y_j rather than y_i. The guidance should be stated with corresponding caution. |

---

## 8. Clarity and Presentation

The paper is generally readable, but the manuscript needs careful proofreading. Beyond the issues noted above:

**Equation-level errors**
- Eq. (4) uses b'_P instead of b'_{L,i}.
- Eq. (6) uses b'_L instead of b'_{L,i}.
- Eq. (8) omits β_L from the covariance term.
- Eq. (12) prices Outskirt's bond using (1 − d_P) instead of (1 − d_O).
- Eq. (22) labels q_O but should be q_onlyO.
- Eqs. (39) and (40) are duplicated.
- Eq. (67) has q_onlyP b'_O − b_O instead of b'_P and b_P.
- A stray "3.0" appears before eq. (16).

**Definition-level errors**
- After eq. (34), T^P_min is described as "the minimal transfer that Outskirt needs to receive"; it should be Periphery.
- The sub-condition "T^O_max > 0" should read T^P_max.
- The equilibrium definition uses "def*_P."

**Text–table inconsistencies**
- The baseline Outskirt default rate is 0.8% in Table 3 but "0.7%" in Section 7.1.
- Periphery debt under anticipated bailouts is 0.08 in Table 3 but "7%" in Section 7.2.
- Section 7.3 refers to "Core" instead of Outskirt.
- Figure 4's caption contains variable mix-ups.

**Organization and labeling**
- The roadmap in the introduction does not match the section structure.
- The "Outskirt"/"Periphery" labels are confusing, since Italy is also in the periphery. Simply using "Italy" and "GPS" would aid readability.
- Figures are not self-contained: axes, the fixed values of the other state variables, and legends should be reported.

---

## 9. Summary of Requests

1. Clarify the welfare criterion. Decompose the central-borrower gains into efficiency (default deadweight losses) and redistribution from the lender. Consider a planner that includes the lender.
2. Define the leader–follower game precisely, reconcile the model with the algorithm, and report results under simultaneous moves.
3. Define and calibrate ψ. Explain the moral-hazard mechanism with policy functions. Treat unanticipated bailouts explicitly as a non-equilibrium benchmark.
4. Broaden the bailout design space (loans vs grants, conditionality, bailouts combined with ex-ante taxes or limits) before drawing general conclusions about ex-post policies.
5. Compute the Pigouvian tax properly and verify numerically that it implements the central-borrower allocation.
6. Discipline y_L and report welfare sensitivity to it. Address the one-period/short-debt calibration, ideally with long-term debt.
7. Redesign the contagion counterfactual to isolate the lender-wealth channel from correlated fundamentals.
8. Report welfare including transitions, with standard errors, and report numerical accuracy and grid robustness.
9. Fix the numerous inconsistencies and typos.

**Recommendation:** Major revision. The question is worthwhile, and the framework can deliver interesting normative results. The paper's main claims, however, require a clearer conceptual characterization of the externality, a precise equilibrium definition, and more convincing quantitative support.