# Referee Report

**Manuscript:** "Global Spillovers of a China Hard Landing" (IFDP No. 1260)
**Authors:** Ahmed, Correa, Dias, Gornemann, Hoek, Jain, Liu, and Wong

---

## 1. Summary of the Paper

The paper asks how a severe financial-stress episode in China, accompanied by a sharp growth slowdown, would spill over to the rest of the world — with particular attention to the United States. The paper proceeds in five steps:

1. A descriptive review of China's financial vulnerabilities (Section 2): rising nonfinancial private credit (>200% of GDP), a large and interconnected shadow-banking sector, rising household leverage, and shrinking (though still substantial) fiscal and reserve buffers.

2. A descriptive/quantitative mapping of China's linkages with the rest of the world (Section 3), including a novel "systemic importance ranking" index (Figure 4) and a detailed accounting of U.S. financial-sector direct and indirect exposures to China (Tables 1–5).

3. A Diebold–Yilmaz (2009, 2012) generalized variance-decomposition exercise on weekly equity returns for 22 countries (Section 4.1), showing that the share of one-week-ahead forecast-error variance in U.S., AFE, and EME equity markets attributable to Chinese shocks has risen but remains small (2–5%).

4. An event study of five discrete China-originated events in 2013–2016 (Section 4.2, Table 6), showing that the associated global asset-price moves correspond roughly to the 1% tail of the historical distribution.

5. A two-stage SVAR (Section 5) that identifies "domestically-originated" Chinese GDP shocks by ordering Chinese GDP last in a nine-variable recursive system, then feeds the identified shocks into a series of bivariate SVARs to trace effects on regional GDP. Two calibrated stress scenarios (4% and 8.5% output loss relative to baseline, mapped to the 50th and 80th percentiles of historical crisis-related growth losses) are simulated.

6. A set of SIGMA DSGE simulations (Section 6) that impose the SVAR-implied EME GDP path and then layer on additional corporate- and currency-risk-premium shocks calibrated to the 2015–16 event-study estimates, with and without an effective lower bound (ELB) on AFE policy rates.

**Main findings.** A China hard landing acts like a global demand shock: the dollar appreciates, U.S. long-term yields fall, EMBI spreads widen sharply, the VIX rises, and commodity prices fall steeply. Output losses are ordered: EME commodity exporters (~¾ of China's loss) > other EMEs (~½) > AFEs excluding the U.S. (~⅓) > U.S. (modest, ~1¼% in the severe SVAR scenario). Once "amped-up" financial spillovers are layered on in SIGMA, the U.S. loss roughly triples to about 3% (≈ one-third of China's loss), and AFE losses reach ~3¾%, with the ELB accounting for an additional ~1 percentage point of AFE output loss.

---

## 2. Overall Assessment

This is a well-written, policy-relevant paper that assembles an impressive amount of institutional and quantitative detail. The exposure tables (Tables 1–5) and the event study (Table 6) are genuinely useful contributions that I have not seen elsewhere in comparable detail, and the combination of three complementary methods is a sensible response to a question no single method can answer.

However, as a contribution to the *research* literature — as opposed to a high-quality policy staff memo — the paper has significant weaknesses. The central identification strategy is fragile, the mapping from the event study to the DSGE calibration is not disciplined, and the key headline number (the tripling of the U.S. output loss) rests on calibration choices that are never made transparent. The authors themselves concede in the introduction that Dieppe et al. (2018) and Gilhooly et al. (2018) "use similar empirical methodologies... obtaining results quite consistent with ours" (p. 3), which sharply narrows the claimed marginal contribution to (i) the U.S. focus and (ii) the systemic-importance index. Both of those need to be developed considerably further to carry the paper.

My overall recommendation for a general-interest economics journal would be **reject**; for a field journal in international economics or a policy-oriented outlet (e.g., *Journal of International Money and Finance*, *China Economic Review*, *IMF Economic Review*, *Journal of Policy Modeling*), I would recommend **major revision**, conditional on the identification and calibration concerns below being addressed. The paper is already valuable as an IFDP.

---

## 3. Importance and Originality of the Question

**Strengths.** The question is important and remains so. China's size, its credit-driven growth model, and the acute market reactions in August 2015 and January 2016 make the counterfactual exercise of clear interest to policymakers, and the paper is right that the traditional presumption that EME shocks reach advanced economies mainly through trade may now be obsolete.

**Concerns.**

- **Marginal contribution is understated and under-defended.** The paper explicitly states its results are "quite consistent with" two prior papers using "similar empirical methodologies" (p. 3). The stated distinguishing contributions are the U.S. focus and evidence on growing linkages. But the U.S.-specific analysis is largely descriptive (Tables 1–5) plus one additional row in the SVAR/DSGE output; and the "growing linkages" evidence is a ranking index whose construction is ad hoc (see Section 6 below). The authors should either (a) sharpen a genuinely new methodological or substantive contribution, or (b) reposition the paper as a synthesis/policy piece and drop the claim to novelty.

- **The paper explicitly declines to assess the probability of a hard landing** (p. 1, "Without attempting to offer the likelihood of a hard landing"). This is defensible, but it means the paper produces conditional magnitudes without any way to weight them. Given that the scenarios are calibrated to the 50th and 80th percentiles of *historical crisis* outcomes, and given China's atypical institutional features (closed capital account, state-dominated banking, large state balance sheet — all of which the authors themselves emphasize in Section 2), the relevance of the historical crisis distribution to China is a first-order question that is simply asserted away.

- **Section 2 is almost entirely narrative.** The "vulnerabilities" discussion does no analytical work in the paper except to motivate the scenario magnitudes. Footnote 1 ("Almost half of the eleven countries that have sustained this level of debt experienced a financial crisis within five years of crossing this threshold") is a striking claim that carries substantial weight, yet it is relegated to a footnote with no source, no list of countries, and no discussion of selection or base rates. With n = 11, this is very thin. Either document it properly in an appendix or de-emphasize it.

---

## 4. Relation to the Literature

The literature review (pp. 3) is unusually brief for a paper of this length and is essentially a list of citations with one sentence of commentary. Specific gaps:

- There is no discussion of the **global VAR literature** beyond a footnote dismissal (fn. 14, citing an unpublished Ericsson, Husted, and Seymour (2014) manuscript). The GVAR approach of Dees, di Mauro, Pesaran, and Smith and its many China applications is the natural benchmark, and the dismissal ("this methodology limits the number of variables per country/economic block") is weak — the paper's own two-stage approach imposes a *much* stronger restriction by ignoring all cross-correlations among second-stage outcomes (also conceded in fn. 14).

- No engagement with the **commodity-price/China-demand literature** (e.g., the literature identifying global demand components of oil prices), despite commodity prices doing much of the work in the transmission mechanism.

- No engagement with the **global financial cycle / risk-appetite literature**, which is precisely the channel the paper's headline conclusion emphasizes. If the claim is that China now transmits through global risk sentiment, the paper needs to situate itself relative to work on the U.S.-centric global financial cycle and to ask whether "China risk" is a distinct factor or is being confounded with a common global factor.

- The shadow-banking citations (Section 2) are appropriate but the connection to the quantitative exercise is nil.

---

## 5. Validity of the Conceptual Argument

**Strengths.** The economic logic — trade/commodity channel plus a financial/risk-sentiment channel, with the U.S. relatively insulated on the trade side but exposed on the financial side, and AFEs constrained by the ELB — is coherent and plausible. The ELB point (Section 6, Figure 13 Panels E–F) is a genuinely valuable insight: the asymmetry in policy space is a first-order determinant of relative spillovers, and this is exactly the kind of result a structural model should be used for.

**Concerns.**

- **The core internal tension is never resolved.** Section 4.1 finds that Chinese equity shocks explain only 2–5% of forecast-error variance abroad (Figure 7). Section 4.2 finds that five hand-picked events generated 1%-tail asset-price moves. Section 6 then uses the *event study* numbers, not the *variance-decomposition* numbers, to calibrate financial spillovers — tripling the U.S. output loss. But this is precisely the selection problem: if you select the five most dramatic China-related market days in a 20-year window, you will by construction find tail moves. The relevant question is *whether China caused them*, and whether a China hard landing would look like those days. The paper does not confront this. Indeed, the 1%-tail benchmark is almost tautological given the selection rule.

- **Relatedly, the paper's own evidence argues against the calibration.** Section 3.2 documents that direct U.S. exposures are small (10% of Tier 1 capital), that indirect exposures via U.K./Singapore banks are small (2% and 1% of U.S. Tier 1), that U.S. non-bank holdings of Chinese assets are 0.2% of total portfolio, and that MMF exposure is $5.6bn. The paper then concludes "adding in indirect exposures does not seem to significantly make the United States more at risk" (p. 8). Yet the headline result depends on large financial spillovers to the U.S. The paper needs an explicit mechanism — pure risk-sentiment contagion, correlated portfolio rebalancing, information/confidence effects — and it needs to explain why that mechanism does not show up in the variance decompositions. At present the conclusion rests on asserting a channel that the paper's own exposure evidence cannot rationalize.

- **The "domestic vs. foreign" decomposition of Chinese GDP is conceptually strained.** Section 5.1.1 defines any Chinese GDP innovation not explained contemporaneously by eight global variables as "domestic." But the paper's stated scenario trigger is a *financial* crisis in China (Section 2), and the SVAR contains no Chinese financial variable — no credit growth, no Chinese equity prices, no Chinese interest rate, no RMB exchange rate, no capital-flow measure. The identified shock is therefore a residual Chinese GDP innovation of unknown origin: productivity, policy, property, credit, measurement error in Chinese data, or anything else. Yet the paper uses it as if it were a China *financial-stress* shock. This is a substantive mismatch between the object identified and the object of interest. A credit or financial-conditions shock plausibly has different global transmission (through risk premia and capital flows) than a productivity shock (through trade and commodity demand). The exercise should either include Chinese financial variables or be re-labeled and re-interpreted much more cautiously.

---

## 6. Data and Measurement

**Strengths.** The exposure data (FFIEC 009, 031, FR Y-9C, FFIEC 002, SEC Form N-MFP, BIS CBS, IMF FSI) are appropriate and carefully described, including the caveat in footnote 6 that FFIEC 009 gives a conservative measure. The event-window timing convention (footnote 12) is described with commendable care.

**Concerns.**

- **Chinese GDP data.** The paper uses official quarterly Chinese GDP growth with no discussion of its well-known measurement problems (smoothing, possible over-reporting, revisions, short history of the quarterly series). Since the key identified shock is the residual in Chinese GDP growth, measurement error in this series directly contaminates the shock. At minimum: report robustness using an alternative activity proxy (electricity, rail freight, a Li-Keqiang-type index, or an existing "China activity" index).

- **Sample period is never stated for the SVAR.** Section 5.1 says "quarterly data" and nine variables with lag order unspecified in the text (Appendix A has order p but never says what p is). The sample start/end dates, lag selection criterion, and number of observations are missing. Given that the EMBI global series begins in the late 1990s and quarterly Chinese GDP is short, the effective sample may be only ~70–80 quarters for a nine-variable VAR with a constant, trend, and crisis dummy. This is a serious degrees-of-freedom problem that is never acknowledged. **This must be reported.**

- **Country groupings are undefined.** "AFE," "EME ex. China," "EME commodity exporters," "EME commodity importers," "G7," and "world trade excluding Asian EMEs" are used throughout Figures 9, 11, A1 and Tables 7–8 without a list of constituent countries or the aggregation weights (PPP? market? trade?). Likewise, Section 4.1's "13 advanced economies, 6 emerging markets" are never named. An appendix table listing all country groups and weights is essential for replicability.

- **The systemic-importance index (Figure 4) is ad hoc.** Ranking countries on each series, averaging *ranks* within category, re-ranking, then averaging ranks across three categories discards all information about magnitudes. A country can move from rank 15 to rank 6 either because it grew or because others shrank; and rank changes are not comparable across the distribution. More importantly: the three categories are weighted equally with no justification, the underlying series are not listed exhaustively, and the missing-data rules (fn. 5) mean the composition of the index changes over time within a "sample of 176 countries." The index is not used in any subsequent quantitative exercise, so it does not affect the results — but since it is advertised as "a distinguishing contribution" (p. 3), it needs either serious methodological development (cardinal measures, sensitivity to weights, comparison to established measures of trade/financial centrality) or demotion.

- **Table 6 percentiles.** The "1% Tail," "5% Tail," and "Most Extreme Value" columns are said to be "computed from the overall historical experience discussed in the previous subsection," but the sample window for these distributions is not stated, and it is unclear whether the tails are one-sided or two-sided, and whether the five event days are included in the distribution used to compute them (they should be excluded, or the comparison is circular). Note also that several event moves are *not* in the 1% tail: e.g., the U.S. corporate spread changes (3, 2.9, 3.7, 4.6 bp) are far inside even the 5% tail (4.6 bp); Japan's 10Y moves are all inside the 5% tail; the EMBI+ moves in Events 2–4 (8, 13, 15 bp) are at or inside the 5% tail. The text's claim that the spillovers "roughly corresponds to the 1 percent tail of the distribution for each financial asset" (p. 11, emphasis added) is therefore **not supported by Table 6** and should be corrected.

---

## 7. Empirical Strategy, Identification, and Inference

### 7.1 The recursive ordering

The identifying assumption is that Chinese GDP growth responds within the quarter to all eight global variables but affects none of them within the quarter (Section 5.1.1; fn. 16). This is a strong assumption and is likely violated for at least the financial variables. Chinese GDP data are released with a lag, but *news* about Chinese activity (PMIs, monthly IP, trade data, official statements) arrives continuously and moves oil, metals, the dollar, the VIX, and EMBI spreads *within the quarter*. Indeed, the paper's own event study (Section 4.2) demonstrates that China news moves global asset prices *within hours*. The SVAR ordering and the event study are thus mutually inconsistent, and the inconsistency runs in the direction of biasing the SVAR estimates.

Requested: report results under alternative orderings (Chinese GDP first; Chinese GDP after the real variables but before the financial variables); report a sign-restriction or external-instrument alternative; discuss the likely direction of bias.

### 7.2 Ordering among the eight global variables

The ordering of the other eight variables (fn. 16) is not motivated at all — U.S. yields first, then dollar, VIX, EMBI, oil, metals, G7 GDP, trade. This places all financial variables ahead of all real variables, i.e., real activity cannot affect yields or commodity prices within the quarter. That is implausible. Because the paper reports the response of *all* variables to the China shock, and because the generalized-variance-decomposition insight does not apply here, the FEVDs in Table 7 and the IRFs in Figure 8 are ordering-dependent. Robustness to orderings is required.

### 7.3 The two-stage procedure

This is the most serious econometric problem.

- **Generated-regressor problem.** The second-stage bivariate SVARs use the first-stage *estimated* shocks as data. Footnote 18 concedes that the reported confidence intervals are a "lower bound" because "we did not account for the fact that the China GDP shocks were estimated in the first stage." This is not a minor caveat — it invalidates all reported inference in Figure 9, Figure A1, and Table 8, which include the paper's central cross-country results. The correction is straightforward (bootstrap the two stages jointly) and should be implemented.

- **Omitted-variable inconsistency across stages.** In the second stage, the bivariate system contains only the China shock and one outcome variable. But the outcome variables (U.S. GDP, AFE GDP, EME GDP) are certainly correlated with the eight global variables in the first stage. The bivariate IRF therefore conflates the "direct" effect of the China shock with the effect operating through omitted global variables, and — more problematically — the implied general-equilibrium responses across regions are mutually inconsistent (fn. 14 concedes this). Since the paper then *adds up* implications across regions and compares them to the China loss, the internal consistency of the accounting is unclear. At a minimum, check whether the implied regional GDP responses are consistent with the first-stage G7 GDP and world-trade responses. (They may not be: Figure 11's severe scenario has AFE output down >3¼% and EME ex-China down ~6%, which is a very large global demand contraction; is it consistent with the first-stage G7 and trade responses?)

- **Putting the estimated shock "first in the causal ordering"** (Section 5.1.2) is fine if the shock is truly exogenous, but as noted it is a residual from a possibly mis-ordered first stage.

### 7.4 The scenario construction

- The scenarios (4% and 8.5% output loss) are calibrated from a cross-country crisis distribution using Reinhart–Rogoff (2011) and Laeven–Valencia (2013). The methodology (fn. 19: average annualized growth two years before minus two years after) is crude — it does not net out global conditions, does not adjust for pre-crisis booms, and mechanically confounds crisis effects with trend growth declines. For China, whose trend growth is falling independently, this matters.

- **More importantly, the scenarios are implemented as "a sequence of shocks to China's GDP growth rate that generate a response of China's GDP equal to that assumed in each scenario"** (p. 15). This is a Lucas-critique problem of the first order. A large, persistent, engineered sequence of same-signed shocks is not something the historical data contain; the linear VAR is being extrapolated far outside the support of the estimating sample (the severe scenario is an 8.5% output loss, whereas the unit shock is 1pp of q/q growth). The paper's Appendix B evidence that dropping the GFC dummy triples the U.S. response is direct evidence of exactly the nonlinearity that invalidates this extrapolation. Some assessment of the extrapolation is needed: e.g., is the sequence of required shocks within, say, 2–3 standard deviations of the estimated shock distribution? How many standard deviations is the largest required shock?

- **The GFC dummy is doing enormous work** and the paper's handling of it is unsatisfying. Appendix B reports that the long-run U.S. response is "more than three times larger" and the AFE response "twice as large" without the dummy. The paper then argues both sides (pp. 22–23) and leaves the reader to choose. But this is not a matter of taste: the dummy removes the single most informative episode for estimating crisis-time transmission — exactly the object of interest. Dummying out 2008–09 and then simulating a crisis is close to self-contradictory. At minimum, the paper should (a) report the *quantitative* scenario results (Figures 11–12) under both specifications, not just the unit-shock IRFs, and (b) be explicit that the "no-dummy" estimates are an equally defensible baseline. Note also that the argument in Appendix B — "if a China GDP slowdown could lead to a crisis similar to the GFC, then the estimates in Section 5 should be seen as a lower bound" — undercuts the Section 6 exercise: if the no-dummy SVAR already delivers a ~3x larger U.S. response, then the SIGMA exercise that also delivers a ~3x larger response may be a restatement rather than independent corroboration. The relationship between these two routes to the same amplification should be made explicit.

### 7.5 The Diebold–Yilmaz exercise

- A 52-week rolling window on a 22-variable weekly VAR is heavily over-parameterized unless the VAR order is 1 and even then (22 × 22 = 484 coefficients with 52 observations). Section 4.1 describes the method with a two-variable illustration but never states the actual specification: number of variables in the estimated VAR (22? or bivariate China–country systems?), lag order, or how the group aggregates in Figure 7 are formed. Please state the specification precisely; if the 22-variable VAR is estimated on 52 observations, the estimates are not credible and either the window must be lengthened, a shrinkage/factor approach used, or bivariate systems used.

- **Non-synchronous trading.** Weekly frequency partially mitigates but does not eliminate the problem that Asian markets close before U.S. markets open. With weekly data and the generalized decomposition, the direction of contemporaneous causality between China and the U.S. is essentially undetermined.

- The one-week-ahead horizon (Section 4.1) yields the smallest possible spillover shares. Longer horizons (4, 13, 26 weeks) are standard in this literature and should be reported.

- Only *return* spillovers are reported. Diebold–Yilmaz (2012) emphasize *volatility* spillovers, which are typically much larger and are arguably the right object when the concern is risk-sentiment contagion. This is a natural and cheap robustness check that would directly address the tension in Section 5 above.

### 7.6 The SIGMA simulations

This is the least transparent part of the paper, and it produces the headline result.

- **The calibration of the additional financial shocks is not reported.** Section 6 states that simulations are "re-run... with additional shocks to the corporate and currency risk premiums in the U.S. and AFE blocks, calibrated to capture both flight-to-safety flows and other spillovers to global financial markets motivated by the China 2015-16 episode." *No numbers are given.* How large are the corporate-spread shocks? How persistent? How were they mapped from Table 6's overnight asset-price moves (which are *daily* moves of 3–5 bp in U.S. corporate spreads!) into quarterly risk-premium shocks large enough to triple U.S. output losses? The gap between a 4.6 bp one-day corporate-spread move and a 2-percentage-point additional U.S. GDP loss is enormous and completely unexplained. **This is the single most important missing piece of the paper.** A table reporting the shock paths, their targets, and the mapping is required; ideally with sensitivity analysis showing how U.S. output losses vary with the size of the risk-premium shocks.

- **Circularity in the EME block.** The paper says the EME GDP responses in SIGMA are "by construction identical to the ones embedded in the SVAR analysis" (p. 17). But SIGMA has only an aggregate EME block that includes China, whereas the SVAR distinguishes China from EME ex-China. How is the aggregation done, and does the China loss enter the SIGMA EME block? If yes, is trade with China double-counted? If no, where does the China trade channel to the U.S. come from? This needs clarification.

- **The "initial conditions" shocks** (fn. 21) place the world economy in a mid-2018 configuration using an unspecified set of shocks. Since the ELB result depends on where AFE policy rates start, this choice is consequential and should be documented.

- **Interpretation of the ELB exercise.** The three-line comparison in Panels E–F is nice, but the "re-scaled" simulation (black line) is described only as rescaling shocks "to match the same targets as in the main simulation" — which targets? EME GDP? The exercise as described is hard to follow.

- **No sensitivity to SIGMA parameters.** Trade elasticities, the financial-accelerator parameters, and the Taylor-rule coefficients all matter for the magnitude of spillovers. None are reported or varied.

---

## 8. Do the Results Support the Conclusions?

Partly.

**Supported:**
- The qualitative pattern — global-demand-shock-like responses, dollar appreciation, commodity collapse, EMBI widening, and the ranking of output losses across regions — is robustly supported by the SVAR and is consistent with prior work.
- The descriptive conclusion that U.S. banks' *direct* exposures to China are modest is well documented.
- The ELB asymmetry result is a legitimate implication of the model.

**Not adequately supported:**
1. **"Output losses in the United States would triple from being modest to become about one-third of the hit to Chinese GDP"** (p. 2). This depends entirely on undisclosed SIGMA risk-premium calibrations. As written, the reader cannot evaluate it.
2. **"The spillovers from the China market turbulence roughly corresponds to the 1 percent tail... for each financial asset"** (p. 11). Table 6 contradicts this for U.S. corporate spreads, Japanese yields, and (for events 2–4) EMBI+.
3. **"The primary channel of transmission to the U.S. could well be adverse financial spillovers"** (Abstract). This is an assumption imposed on SIGMA, not a finding. The paper's own equity variance decompositions (2–5%) and exposure tables point the other way. The abstract's hedging ("could well be") is appropriate, but the conclusion (p. 19) states it more firmly and should be softened.
4. **"A distinguishing contribution of our paper, is that we provide evidence of the growing importance of China's economic and financial linkages"** (p. 3). The evidence is a rank-based index (Figure 4) and cross-sectional exposure snapshots; there is very little *time-series* evidence on linkage growth beyond Figure 4 and the Figure 7 rolling windows. Given how central this claim is to the paper's positioning, it is thin.
5. The conclusion that AFEs are hit harder than the U.S. partly because of the ELB is model-dependent and the paper should note that it is sensitive to the assumed absence of effective unconventional policy — as Panels E–F in fact illustrate.

---

## 9. Robustness, Alternative Explanations, External Validity

**Alternative explanations not addressed:**

- **Common global factor.** The 2015–16 episode coincided with the oil price collapse, the Fed's liftoff approach, and a broad EM risk repricing. The event study attributes overnight moves to China news, but the four 2015–16 events cluster in a period of severe global commodity and EM stress. Without a control for contemporaneous non-China news (e.g., a placebo set of comparable non-China global risk events; or examining whether the *cross-section* of asset responses is consistent with a China-specific factor rather than a general risk factor), the causal attribution is weak.

- **Reverse causality in the 2015–16 episode.** The paper's own narrative (Section 4.2, events 2–5) describes a devaluation and capital outflows that were themselves partly a *response* to global conditions (Fed expectations, dollar strength). If China was partly transmitting rather than originating, the calibration overstates China-specific spillovers.

- **Policy response in China.** The scenarios implicitly assume Chinese authorities do not offset the shock. Given Section 2's emphasis on the government's "substantial resources," and given that the historical crisis distribution comes from countries with far less state control over the financial system, some discussion of Chinese policy offset is warranted — and matters for whether the 50th/80th percentile calibration is too severe or not severe enough.

- **Linearity.** Beyond the GFC-dummy discussion, there is no formal treatment of nonlinearity/state dependence, despite the paper's evident awareness that it matters (Appendix B).

**Robustness checks I would want to see (roughly in priority order):**
1. Full joint bootstrap of the two-stage SVAR inference (essential).
2. Alternative orderings; Chinese financial variables (credit growth, Chinese equity, RMB, capital flows) added to the first stage.
3. Scenario results (Figures 11–12) with and without the GFC dummy.
4. Report the SIGMA risk-premium shock calibration and its sensitivity.
5. Diebold–Yilmaz: longer horizons, volatility spillovers, stated specification.
6. Alternative Chinese activity measures.
7. Subsample stability of the SVAR (pre- vs. post-2008; pre- vs. post-WTO accession).
8. Table 6: exclude event days from the tail computation; add a placebo set of non-China tail days.

**External validity / interpretation.** The results are inherently conditional and the paper is generally careful to say so. But the paper should be clearer that the exercise is a *scenario projection under linearity and a fixed policy rule*, not a forecast, and that the confidence intervals in Figure 9 (already described as a lower bound) imply that even the sign-and-ranking conclusions carry meaningful uncertainty.

---

## 10. Clarity, Organization, Presentation

The prose is clear and the paper reads easily. Organization is logical. However, presentation needs substantial work.

**Figures and tables:**
- Figures 1–13 and A1 are referenced but the figure images are not interpretable from the text alone; axis units, sample periods, and scenario labels must be stated in captions. In particular, Figure 13's six panels are described in the text but the caption gives no information.
- Figure 11/12/13 units: "percent deviation from baseline" vs. "percentage points" is used loosely. The text says AFE output falls "more than 3¼ percent" (SVAR, p. 16) and "about 1½ and 3¾ percentage points" (SIGMA, p. 18) — please standardize.
- Figure 13 panel labels use "medium adverse"/"medium"/"mild" interchangeably with "adverse." Section 5.2.3 says "adverse"/"severely adverse"; Section 6 says "medium adverse"/"severely adverse" and then "mild and severe" in Figure 12 discussion (p. 16). Please use one set of labels throughout.
- Table 7 has an obvious formatting error: the row labelled "1" contains only "79.9" and the row labelled "2" begins with "0.0"; it appears the horizon-1 row for the eight global variables (all zeros by construction, given the ordering) has been dropped or misaligned. Please fix.
- Tables 1–5 report "Tier 1 capital" shares without stating the denominator (aggregate U.S. G-SIB Tier 1? all reporting BHCs?). Table 5 Panel A's column headers are garbled in the manuscript as supplied.
- Table 8's "EME Commodity Importer GDP" at horizon 1 is 5.9% while China GDP contributes 0.1% to commodity exporters at horizon 1 — worth a sentence of comment, since it looks anomalous.

**Notation and exposition:**
- Equation (1) in Section 4.1: $r_t = (r_{US,t}, r_{CN,t})$ should be a column vector; $\varepsilon \sim (0,\Sigma)$ should specify the distribution or state that only second moments are used. The forecast-error variance expression uses $a_{US,CN}$ and $a_{US,US}$ without defining them as the horizon-1 elements of $A(L)$.
- $Q_t$ is time-subscripted in Eq. (2) and footnote 10, which is confusing for a fixed-window VAR; and the claim in fn. 10 that the generalized decomposition is "unique" needs care — the generalized FEVD shares do not sum to one across sources, which is why Diebold–Yilmaz normalize rows. Please state whether normalization was applied.
- Appendix A never states the lag order $p$, the sample, or the estimation method.

**Writing errors to fix:** p. 3 "A distinguishing contribution of our paper, is that"; p. 6 "China has become more connected the United States"; p. 6 "maybe quite important" → "may be"; p. 9 "We analyze the significance of equity market using"; p. 9/10 "the this exercise"; p. 13 "How much of the fluctuation in global variables ... be explained"; p. 14 "push these yields lower)." stray parenthesis; p. 14 "The results are presented in Tables 8"; p. 14 "that of AFEs and the United States" (repeated); p. 16 "Turning to the effects on financial variables (Figure 12)." sentence fragment; p. 16 "the VAR could be  underestimating" double space; p. 18 "from an debt-sustainability issues"; p. 18 "the effects of constraint policy" → "constrained"; p. 19 "although there is weak direct financial linkages"; p. 22 "Figure A1 replicate the results ... and addx the results".

---

## 11. Summary of Principal Recommendations

**Must address:**
1. Correct the inference in the second-stage SVARs (joint bootstrap). Footnote 18 currently concedes that all reported confidence intervals in Figures 9 and A1 and Table 8 are invalid.
2. Report the SIGMA shock calibration explicitly, with the mapping from Table 6 event-study moves to risk-premium shocks and a sensitivity analysis. The headline result is currently unverifiable.
3. Report the SVAR sample, lag order, number of observations, and country-group definitions.
4. Correct the claim on p. 11 that the event moves correspond to the 1% tail "for each financial asset."
5. Either add Chinese financial variables to the first-stage SVAR or substantially re-interpret what the identified "domestic China GDP shock" represents, and stop describing it as a financial-stress shock.
6. Report the scenario results with and without the GFC dummy, and reconcile the Appendix B amplification with the Section 6 amplification.
7. Robustness to SVAR ordering, including orderings that allow contemporaneous China→global-financial-variable effects (which the event study shows exist).
8. State the Diebold–Yilmaz specification; add longer horizons and volatility spillovers.

**Should address:**
9. Either develop or demote the systemic-importance index (Figure 4).
10. Engage seriously with the GVAR literature and the global-financial-cycle literature; expand the literature review.
11. Address the selection problem in the event study (placebo events; control for contemporaneous non-China news).
12. Discuss Chinese data quality and offer a robustness check using an alternative activity indicator.
13. Assess how far outside the historical shock distribution the scenario shock sequences lie.
14. Standardize scenario labels and units; fix Table 7 formatting; copy-edit throughout.

---

## 12. Closing

I want to emphasize that I found this a useful and readable paper. The institutional detail in Sections 2 and 3, the exposure tables, and the event study constitute a valuable resource, and the ELB asymmetry result in Section 6 is a real insight. The problems I have identified are chiefly about *transparency and discipline* in the quantitative exercises rather than about the plausibility of the story. If the authors report the SIGMA calibration, fix the inference, and confront the tension between the small historical equity spillovers and the large assumed crisis-time financial spillovers, the paper would be considerably stronger and its central message — that the U.S. is exposed to China mainly through global risk sentiment rather than through direct exposures — would rest on much firmer ground.