# Referee Report

**Manuscript:** "Institutional Investors, the Dollar, and U.S. Credit Conditions" (Niepmann and Schmidt-Eisenlohr, IFDP 1246, April 2019)

---

## 1. Summary

The paper argues that a dollar appreciation tightens credit conditions for U.S. corporates through what the authors call a **"secondary market channel."** Institutional investors (mutual funds, CLOs, foreign entities) have replaced U.S. banks as the main buyers of syndicated C&I loans (Figure 1). The paper's claim is that these investors cut their demand for loans when the dollar strengthens, which lowers secondary-market prices and liquidity, and banks respond by originating fewer and safer loans.

The evidence draws on several confidential and proprietary sources:

- **FR Y-14 loan-level data**, 2011:Q3–2017:Q4. Aggregate originations of 16 banks fall by about 10% per one-SD (2.5-point) rise in the broad dollar index (Table 2). New-loan PDs fall (Table 4).
- **SLOOS**, 1990–2017. Net tightening rises with the dollar in non-recession quarters (Table 3). "Secondary-market liquidity" is the only easing reason correlated with the dollar (Tables 5–6).
- **Held-for-sale (HFS) heterogeneity.** Banks with higher HFS shares are more dollar-sensitive (Tables 7, 16).
- **LSTA secondary-market data.** Prices fall and bid-ask spreads widen with the dollar (Table 8), more so for loans priced below 97 (Table 9), and more so as U.S. banks' buyer share declines (Table 10).
- **EPFR loan mutual funds.** Funds experience outflows when the dollar appreciates (Table 11).

Further analyses include:

- an IV using dollar responses to foreign monetary policy announcements (Table 13);
- tests of alternative channels: trade exposure, demand, borrower risk, foreign operations, and funding costs (Tables 14–20);
- a decomposition into EME and AFE dollar indices (Tables 21–22);
- a corporate bond extension (Table 23).

The question is important and timely. The data assembly is impressive, and the paper links bank-side, market-side and investor-side evidence in a way few papers can. However, in its current form the paper does not convincingly establish the following:

1. that the dollar *causes* the documented changes, rather than proxying for global risk appetite or for specific 2014–16 shocks (oil, EM stress);
2. that the secondary-market channel, rather than a broader risk-off channel, is the mechanism;
3. that several key results are statistically robust once inference is done appropriately.

Several quantitative claims are also either mechanical or internally inconsistent. I detail these concerns below and recommend a **major revision**.

---

## 2. Importance, originality, and relation to the literature

**Strengths**

- The shift of C&I credit intermediation toward non-banks is well documented (Irani et al. 2018; Ivashina and Sun 2011). The paper's macro-financial question—whether this shift has created new transmission channels for global shocks into U.S. credit supply—is genuinely interesting and policy-relevant.
- Linking the "dollar as global risk factor" literature (Avdjiev et al.; Bruno and Shin) to *domestic* U.S. credit supply via a market-structure change is novel.

**Positioning issues**

- **What the dollar represents.** The paper is ambivalent about whether the dollar is a *cause* or an *indicator*.
  - The abstract and introduction use causal language: "a stronger dollar weighs negatively on U.S. economic activity through the secondary market channel," "a new channel through which the dollar affects the U.S. economy."
  - Section 5.2, by contrast, concedes the dollar may move endogenously with intermediary risk aversion (Gabaix and Maggiori; He et al.) and describes it as a "barometer."
  - If the dollar is a barometer, the contribution is that U.S. corporate credit supply now loads on a global risk factor via non-bank buyers. That is still valuable, but it is a different claim. The paper should take a clear stance and align the title, abstract and conclusions with what the evidence can support.
- **Pipeline-risk literature.** The relation to Bruche, Malherbe and Meisenzahl (2017) is acknowledged only in footnote 28 and the conclusion. Pipeline risk is central to explaining why *on-balance-sheet* originations respond to secondary-market conditions, so it deserves more explicit treatment and testing.
- **Literature on what drives loan funds and CLOs.** The paper should engage with research on what drives leveraged-loan fund flows. Loan funds hold floating-rate assets and their flows are often linked to interest-rate expectations and retail sentiment. The paper should also discuss CLO issuance cycles.

---

## 3. Conceptual framework

There is no model, and the mechanism is described only verbally. A simple framework would discipline the analysis and generate sharper, testable predictions. For example:

- a bank that originates loans for distribution and bears pipeline risk;
- facing a downward-sloping investor demand curve that shifts with a global factor.

Predictions such a framework could deliver include:

- **Facility type.** Effects should be concentrated in institutional term loans (TLB) that are distributed. They should be weaker for revolvers and TLAs that banks typically retain.
- **Distribution intensity.** Effects should be stronger for lead arrangers and leveraged loans than for small middle-market loans that are never syndicated.
- **Timing.** Prices and spreads should move first; standards and originations should follow.

Currently, several findings sit uneasily with the narrow mechanism:

- **Effects outside the syndicated market.** Credit standards for *small-firm* C&I loans and *commercial real estate* loans also move with the dollar (Table 25). These loans are largely not traded in the leveraged-loan secondary market. This points toward a broader risk-off or credit-supply channel rather than the secondary-market channel specifically.
- **Pre-/post-2008 pattern.** The SLOOS–dollar correlation is, if anything, larger before 2008 (1.229) than after (0.785) (Table 24). This sits awkwardly with the argument in Table 10 that the relation strengthened as institutional participation grew.
- **Asymmetry in the reasons data.** Secondary-market liquidity as a *tightening* reason is unrelated to the dollar (footnote 22). Only the easing reason is correlated. The explanation offered ("reporting incentives and practices") is ad hoc.
- **Investor terminology.** The investor side mixes "institutional investors," "global investors," "foreign investors," and "non-bank investors." The EPFR funds analysed are U.S.-domiciled loan mutual funds with a largely retail investor base. They invest exclusively in U.S. loans. Why their flows should respond to the *EME* dollar index (Table 22) via the Bruno–Shin balance-sheet mechanism is unclear. That mechanism concerns intermediaries with EM dollar-debt exposure. The paper needs to specify *which* investors are hypothesized to respond, and *why*.

---

## 4. Data and measurement

1. **Summary statistics.** There is no descriptive statistics table. I could not find means or SDs of:
   - the dependent variables;
   - the HFS share and its cross-bank dispersion;
   - the PD measure;
   - loan counts by facility type;
   - the LSTA sample composition.

   These are needed to interpret magnitudes, for example the interaction coefficient of −0.852 to −1.294 in Table 7.

2. **Origination measure.** Originations are measured using *utilized* exposures (Tables 1–2). Utilization also reflects drawdowns on newly booked commitments, which are demand-driven. Results should be shown for *committed* exposures as well. The definition of a "new loan" (footnote 14) should be clarified, as should how renewals, refinancings and amendments are treated.

3. **HFS share as a proxy for secondary-market reliance.** Y-9C loans held for sale include residential mortgages and other non-C&I categories. A bank with a large mortgage pipeline would score high on this proxy without being a major C&I distributor. The HFS share is also likely correlated with size, investment-banking activity and trading—characteristics that could independently generate dollar sensitivity. I suggest the following:
   - use C&I-specific HFS where available;
   - use lead-arranger or syndication intensity from SNC or Y-14;
   - include interactions of the dollar with bank size and trading assets.

4. **PD truncation.** The construction of the weighted-average PD drops PDs above 10% (footnote 21). Since the paper's claim is about shifts away from risky borrowers, the authors should show results without this truncation.

5. **LSTA sample.** It is unclear which loans enter the sample, how often they are quoted, and how entry and exit are handled. The 97-of-par riskiness proxy is based on the *average* price of the loan, which is partly endogenous to the outcome. An ex-ante rating or spread-at-issue measure would be preferable.

6. **Share of U.S. banks as buyers (Table 10).** This is an annual series from Irani et al. (2018). The sample is stated to run from March 2007 to December 2017. Yet the text says the threshold at which the correlation flips (26%/23%) was "first crossed around 2001." That claim lies outside the estimation sample and is an extrapolation.

---

## 5. Empirical strategy, identification, and inference

### 5.1 Statistical inference (major)

**(a) Very small samples in the core aggregate regressions.** The headline Y-14 result rests on 25 quarterly observations (Tables 2, 4, 19, 27).

- With controls, the dollar coefficient is significant only at the 10% level (Table 2, col. 2), and the adjusted R² falls to 0.059 (−0.000 in col. 4).
- In Table 27, the dollar coefficient is insignificant in columns 2 and 4.
- Heteroskedasticity-robust SEs with T = 25 and up to 15 regressors are unreliable, and the fit is not "remarkably high" by any reasonable standard once degrees of freedom are accounted for.
- I recommend:
  - small-sample corrections, such as HC3 or wild bootstrap;
  - reporting the number of effective degrees of freedom;
  - randomization or placebo inference, for example using placebo exchange rates or leads and lags of the dollar.

**(b) Clustering when the regressor varies only over time.** In the panel regressions, the main regressor (ΔDollar) varies only at the time level, but standard errors are often not clustered by time.

- **Tables 7 and 18** use robust SEs on bank-quarter panels. Clustering by quarter is needed (ideally two-way by bank and quarter, given few banks). The symptom is visible: the dollar SE is 0.008 in Table 18, col. 1 (628 obs.) versus 0.0145 in the aggregate Table 2. This is despite essentially the same underlying time variation.
- **Table 14** clusters by industry×quarter, and the SE shrinks from 0.0151 (col. 1) to 0.0062 (col. 2).
- **Table 16** clusters by bank-time with 57 million observations. The HFS interaction varies at the bank×time level, so clustering by time—or two-way by bank and time—is the minimum. With roughly 16–30 banks, few-cluster corrections are required. Even as reported, the key interaction is significant only at 10%.
- **Table 21, cols. 8–9** report SEs roughly ten times smaller than the corresponding Table 8 estimates (e.g., 0.000033 vs. 0.00026 on the dollar; 0.00029 vs. 0.0029 on ΔlogVIX). This suggests the stated "clustering as in baseline" was not applied. Please verify.

**(c) Multiple testing in Table 5.** Sixteen regressions are run (8 reasons × tightening/easing). One coefficient is significant at 1% and another (industry-specific problems, tightening) at 10%. Taken alone, this does not establish that secondary-market liquidity is "the only" relevant reason. A multiple-testing adjustment, or a joint framework, would strengthen the claim.

There is also a selection issue. The dependent variable is the share of *easing* banks citing a reason, conditional on easing. When the dollar appreciates, fewer banks ease, so the composition of the denominator changes with the regressor.

### 5.2 Specification choices

**Recession exclusion.** The SLOOS correlation is insignificant in the full sample (Table 3, cols. 1–2; the coefficient is −0.076 with controls). It becomes significant only after dropping NBER recessions and the GFC.

- The rationale ("normal times") appears post hoc.
- From that point onward, *all* regressions exclude recessions.
- Footnote 19 states that results are similar when only the GFC is dropped; this should be shown.
- The authors should explain why the channel would switch off, or reverse, in recessions—precisely when non-bank demand might be expected to collapse most.

**SLOOS levels versus changes.** The dependent variable is the *level* of net tightening, regressed on its lag (coefficient ~0.9) and on the *change* in the dollar.

- With the lag coefficient near one, this is close to a regression of Δ(net tightening) on Δdollar.
- The specification and its implied long-run effect should be made explicit.
- Robustness to alternative dynamics should be shown.

**Implied long-run effects of the Y-14 specification.** The Y-14 specification regresses Δlog(originations) on Δdollar. Taken literally, this implies a *permanent level* effect of the dollar on the flow of originations.

- The 20-point rise from 2014:Q1 to 2017:Q1 would then imply a decline in originations of about 0.04 × 20 = 0.8 log points, or roughly 55%. This is clearly not what happened.
- This suggests mean reversion or misspecification.
- The "$100 billion" counterfactual in Section 3.4 is therefore not well grounded.
- Distributed-lag or local-projection specifications would clarify the dynamics.

### 5.3 Confounders: the 2014–16 episode and oil (major)

The Y-14 sample is dominated by a single large dollar cycle, the appreciation of 2014–16. That episode coincided with:

- the oil price collapse;
- severe stress in energy-heavy leveraged-loan and high-yield markets;
- China/EM turmoil;
- large retail outflows from loan funds;
- the Fed's lift-off.

The paper's own robustness tables show that the evidence is fragile to the oil price.

- In Table 31, which adds the oil price:
  - the dollar coefficient on the aggregate LL100 index becomes insignificant at both frequencies (−0.00067, −0.00093);
  - bid-ask spread coefficients become insignificant (0.00257, 0.00274);
  - the quarterly loan-level price coefficient becomes insignificant;
  - point estimates fall by one-half to two-thirds relative to Table 30 (e.g., −0.00294 → −0.00093; 0.00687 → 0.00274).
- Footnote 34's claim that "the point estimates are little changed" is therefore not accurate for the secondary-market results.
- Table 30, column 2 also shows an insignificant quarterly aggregate price coefficient even without oil.
- In Table 32, column 3, the U.S.-bank-share interaction loses significance under the extended controls, for both prices and spreads (col. 6). This undermines the institutional-investor result in Table 10.

I strongly recommend:

1. excluding energy, mining, and commodity-related borrowers in the Y-14, LSTA, and bond analyses;
2. excluding 2014:Q3–2016:Q1, or showing results separately by dollar episode;
3. controlling directly for energy-sector loan prices or high-yield energy spreads;
4. using longer samples wherever possible (LSTA from 1998; SLOOS from 1990) to show the result is not driven by one episode.

### 5.4 Demand-side controls

The trade-intensity test (Table 14) is useful but limited.

- "No-trade" industries are likely services and other non-tradables. These sectors can still be affected by dollar-related demand through supply chains and general equilibrium.
- The test does not address commodity exposure.
- Text and table column references do not match: the text refers to columns (3)–(4) and (5)–(6), whereas the table places these splits in columns (4)–(5) and (6)–(7).

Controlling for changes in drawdowns of existing lines (Table 15) is a weak demand proxy; utilization also responds to credit-supply tightening.

The most compelling demand control is the borrower×time fixed-effects specification (Table 16). That result, however, is marginally significant, uses an unusual {−1, 0, 1} dependent variable, and suffers from the clustering issues noted above. A cleaner approach would be a Khwaja–Mian style regression on multi-bank borrowers, with log changes in exposure as the outcome, borrower×time FE, and bank-clustered inference with few-cluster corrections.

### 5.5 The foreign monetary policy IV (Table 13)

**Instrument strength.**

- No first-stage F-statistic is reported.
- Only the EMU surprise is individually significant in the first stage.
- The first-stage R² of 0.188 includes the lagged dependent variable.
- Weak-instrument-robust inference (Anderson–Rubin, conditional likelihood ratio tests) should be reported.
- The IV fails for originations and secondary-market prices; the paper attributes this to low power but provides no first-stage diagnostics for those samples.

**Exclusion restriction.** The argument that the only direct effect works through U.S. interest rates—and therefore biases against the authors—is incomplete.

- Foreign monetary easing (for example, ECB or BoJ QE) directly affects the portfolio choices of foreign investors who buy U.S. loans and CLO tranches. It also affects global risk appetite. Both effects operate without going through the dollar.
- The source paper for the instrument, Cieslak and Schrimpf (2019), is explicitly about *non-monetary* (growth) news in central-bank communication. Such news plausibly moves global risk sentiment and U.S. credit conditions directly.
- The direction of the resulting bias is not obvious.

**Internal consistency.** The text and table disagree on the instrument set: the text refers to "five advanced countries" in one place and lists six in another (including Switzerland), while Table 13 lists five plus the U.S.

### 5.6 The 2SLS in Table 12 is mechanical

The authors instrument secondary-market prices with the dollar and conclude that combining the first-stage and IV coefficients "deliver[s] exactly the same effect" as the reduced form. This implies the channel "can fully explain" the dollar–lending link.

In a just-identified IV with a single instrument and no additional covariates, the IV coefficient equals the reduced form divided by the first stage. Multiplying it back by the first stage necessarily reproduces the reduced form; here, −0.00285 × 14.13 ≈ −0.0403. This is an identity, not evidence.

The exclusion restriction—that the dollar affects originations *only* through loan prices—is assumed rather than tested, and is precisely what is at issue. Notably, the direct OLS relation between originations and prices is small and insignificant (Table 12, col. 1: 2.001, SE 3.498). This statement should be removed or reframed. A more informative exercise would test whether the dollar retains explanatory power *conditional on* secondary-market conditions, acknowledging the obvious endogeneity.

### 5.7 Mutual fund flows

**Confounding rate expectations.** Loan funds are floating-rate vehicles whose flows are known to respond to interest-rate expectations. The rate-related controls in Table 11 are indeed highly significant. Flows should be shown controlling for:

- expected policy-rate paths, such as fed funds futures;
- high-yield fund flows;
- the oil price.

**Sign and timing inconsistencies.**

- Footnote 30 reports a *positive* quarterly coefficient (0.0012), which seems inconsistent with the stated outflows.
- The text says performance is controlled "in the preceding month" in one place and "in the previous quarter" in another.

**Scaling to all non-bank buyers.** Extrapolating to all non-bank buyers ($11.9bn) assumes that CLOs respond like open-ended funds. CLOs have locked-in term funding and are structurally less run-prone. Direct evidence on CLO issuance, purchases, or warehouse activity against the dollar would be far more informative than extrapolation.

---

## 6. Do the results support the conclusions?

**Supported (subject to the inference caveats above):**

- Over 2011–2017, U.S. bank C&I originations, loan prices, and loan-fund flows co-move with the dollar.
- The co-movement is stronger for riskier loans and bonds.

**Not yet adequately supported:**

1. that the relation is causal from the dollar;
2. that the secondary market is the operative channel, rather than a generalized risk-off or credit-supply shock that also moves the dollar (given Table 25 and the oil sensitivity);
3. that the channel "can fully explain" the lending response (Section 5.6);
4. that the rise of institutional investors created the channel (Table 10 is identified off a trending annual variable and is not robust in Table 32);
5. the aggregate quantification (Section 3.4).

**Section 5.** The EME/AFE decomposition yields mixed results:

- for Y-14 originations, neither index is significant;
- before 2008 the AFE index matters for SLOOS, after 2008 the EME index does;
- the two indices are highly collinear.

The narrative that EM dollar-debt exposures drive investor behaviour remains speculative. This is acknowledged, but the abstract and conclusion state the institutional-investor mechanism more confidently than the evidence permits.

**Other interpretive stretches:**

- **Bank funding costs (Table 20).** Funding costs *fall* when the dollar appreciates. The interpretation that banks' "willingness to pay goes down" is speculative. Flight-to-quality into U.S. money markets is an equally natural explanation.
- **Existing-loan ratings (Table 17).** The absence of rating migrations on existing loans is weak evidence against a risk channel. Internal ratings are sluggish (as footnote 39 acknowledges, citing Plosser and Santos 2018). Moreover, falling secondary-market prices may themselves reflect higher perceived credit risk.

---

## 7. Additional suggestions

1. **Facility-type heterogeneity in Y-14.** Show effects separately for:
   - term loans versus revolvers;
   - leveraged versus non-leveraged loans;
   - syndicated (SNC-matched) versus bilateral loans.

   This is the single most direct test of the channel, and the data support it.
2. **Timing tests.** Using daily or monthly data, show that prices and spreads move before standards and originations; test leads of the dollar as placebos.
3. **Placebo outcomes.** Report the consumer and residential real estate SLOOS regressions mentioned in footnote 20.
4. **Horse race with global risk measures.** Include global factors—such as a Miranda-Agrippino–Rey global factor, EM spreads (EMBI), and global equity returns—alongside the VIX and EBP. This would show whether the dollar has incremental content beyond global risk appetite.
5. **Long-sample LSTA evidence.** Show the secondary-market regressions for 1998–2017 split by sub-period. This would provide a more convincing test of the "rising institutional share" hypothesis than the interaction with a trending series.
6. **VAR (Figure 3).**
   - Justify the recursive ordering.
   - Note that ~100 monthly observations with 9 variables and 2 lags is parameter-heavy.
   - Correct the sign language: higher NFCI denotes *tighter* conditions, so the text's "decrease of the NFCI Credit" appears to be a misstatement of the positive IRF shown.

---

## 8. Presentation

The paper is readable, but it contains numerous errors that make verification difficult.

**Incorrect table references.**

- "Table 8 explores this result further" should refer to Table 6.
- The pre/post-GFC split is cited as "Table 26" but appears in Table 24.
- The text says "Table 27 through 32" for robustness; please check these references against the tables.

**Text–table mismatches.**

- **Section 3.1.** The extensive-margin coefficients are reported as "−0.3" and "−0.1"; the tables show −0.0305 and −0.0098. The "75–80 percent" share also differs across columns: it is roughly 76% without controls and 88% with controls.
- **Section 4.2.** The excess bond premium coefficients are stated as "−0.02 versus −0.4 and −0.5"; Table 19 shows 0.030, −0.395, and −0.429.
- **Table 9.** Contains a stray "c1" row (also in Table 32).
- **Table 1.** The labels ("F Easing," "W. Easing") are not defined. Footnote 16's timing convention is confusing. The text's "next three months" claim is unclear.

**Typos.** Examples include "autogression," "suprises," "exlusion," "idex," "simliar," "go though," "insure," and "EFPR" (for EPFR).

**Missing reporting.**

- No summary statistics.
- No first-stage F-statistics.
- No number of clusters.

---

## 9. Overall assessment

This is a creative and potentially important paper that combines unusually rich supervisory and market data to document a new link between the dollar and U.S. corporate credit conditions.

The current evidence, however, rests heavily on:

- very short time series;
- inference that does not properly account for time-level variation in the regressor;
- a single dollar episode confounded by the oil and EM shocks;
- interpretive steps that are either mechanical (Table 12) or not robust (Tables 31–32).

A revision should:

1. correct the inference throughout;
2. confront the oil/2014–16 confound directly;
3. exploit facility-level heterogeneity to test the secondary-market mechanism specifically;
4. strengthen or reframe the IV;
5. take a clear stance on whether the dollar is a cause or an indicator of global risk appetite.

If these issues can be addressed, the paper could make a valuable contribution. In its current form, I recommend **major revision**.