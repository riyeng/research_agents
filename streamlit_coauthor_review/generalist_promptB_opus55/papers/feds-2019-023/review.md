# Referee Report

**Manuscript:** "How does the strength of monetary policy transmission depend on real economic activity?" (Sapriza and Temesvary, FEDS 2019-023)

---

## 1. Summary

The paper asks whether the bank credit channel (BCC) of U.S. monetary policy is state-dependent, specifically whether it is stronger when real GDP growth is low.

**Data and specification.** The authors use merger-adjusted Call Report data for U.S. commercial banks, 1986–2008. They estimate a Kashyap–Stein (2000) style "continuous diff-in-diff" (Eq. 1):

- The dependent variable is quarterly log loan growth, for total lending and for C&I, CRE, RRE and consumer lending.
- The regressors are four lags of the change in the effective fed funds rate, interacted with a lagged bank funding-constraint proxy.
- The funding-constraint proxy is the securities-to-assets ratio (bank lending channel) or the equity-to-assets ratio (bank balance-sheet channel).
- These interactions are further interacted with real GDP growth.
- Bank fixed effects, bank controls, and either macro/SLOOS controls or time fixed effects are included.

**Main findings.**

1. Both prongs of the BCC operate for small banks (below the 95th size percentile) in total, C&I, RRE and consumer lending, but not CRE.
2. The cumulative MP × Ratio × GDP-growth coefficient is negative, so the channel is stronger when growth is low. The authors interpret this as monetary policy being "more effective … in spurring economic activity during periods of low growth, rather than in cooling the economy."
3. In market-share-weighted regressions on all banks, a balance-sheet channel appears, but only at very low growth rates.
4. There is no evidence of a BCC in 2008–2016 using the Krippner shadow rate.

**Robustness checks.** These comprise:

- an IV using lagged GDP forecasts;
- Romer–Romer shocks;
- a below-trend output-gap subsample;
- easing versus tightening splits.

**Overall assessment.** The question is relevant and the dataset is large. However, in its current form the paper has three kinds of problems:

- **Novelty and literature.** The claimed novelty overlaps substantially with existing work.
- **Identification and inference.** The triple interaction is not credibly identified, and inference is likely substantially overstated.
- **Interpretation.** Several headline interpretations, especially regarding the aggregate "effectiveness" of policy and easing versus tightening, do not follow from the estimates.

There are also numerous internal inconsistencies between the text, the equation and the tables. I detail these below.

---

## 2. Importance, originality and relation to the literature

State dependence of monetary transmission is an important policy question, and documenting heterogeneity across loan categories is useful. However, the contribution is overstated in several respects.

**The "first time in the literature" claim (p. 5).** Jiménez, Ongena, Peydró and Saurina (2012, AER), which the authors cite only in a footnote, explicitly study how both monetary conditions and GDP growth affect loan granting differentially by bank capital and liquidity. They use loan-application data that provides much cleaner separation of supply and demand. The authors need to:

- engage with this paper directly;
- explain what the U.S. Call Report evidence adds, for example external validity, loan-category heterogeneity, or the size-weighted results;
- temper the novelty claim.

**The macro literature on state-dependent monetary policy.** For example, Tenreyro and Thwaites (2016, "Pushing on a string") find that U.S. monetary policy is *less* powerful in recessions. This sits in apparent tension with the paper's headline that policy is "more effective" when growth is low.

- Reconciling the two is an opportunity. A cross-sectional differential channel could be stronger in downturns even if aggregate effects are weaker.
- At present the paper does not acknowledge the tension.
- The Aikman et al. (2017) discussion should also be expanded.

**The "broader range of loan categories" contribution.** This builds directly on den Haan, Sumner and Yamashiro (2007). The paper should be clearer about what is new relative to that study, which also finds heterogeneous responses across consumer, real estate and C&I loans.

**The extension of the bank-lending-channel period.** Extending the period to 2008 overlaps with Cetorelli and Goldberg (2012), as the authors note in footnote 4. The incremental value here is modest.

---

## 3. Conceptual framework

**Mechanism for state dependence (pp. 2, 5, 10).** The argument runs: bank net worth is pro-cyclical, so the external finance premium is counter-cyclical, so the BCC is stronger in downturns. This is plausible for the *balance-sheet* channel. It is much less obvious for the Kashyap–Stein *lending* channel, which rests on the inelastic supply of non-reservable funding.

- In downturns, insured deposits often flow *into* banks, which would weaken the lending channel.
- The relevance of reserve requirements to marginal funding also declined substantially over 1986–2008, for example with sweep accounts.

The paper should articulate separate predictions for the two prongs. It should also say why securities holdings, a liquidity buffer, should matter more in low-growth states.

**Mapping of the hypothesis to coefficients (p. 10).** The paper states the expectations ∑θ > 0 and ∑λ < 0.

- The hypothesis about the strength of the *differential* channel concerns only λ, the coefficient on MP × C × ΔGDP.
- θ, the coefficient on MP × ΔGDP, concerns the aggregate response. With time fixed effects it is not even identified (column 4 specifications).
- The authors should clarify what θ captures and why its sign is predicted.

**"Effectiveness" of policy.** The diff-in-diff identifies *relative* lending responses across banks with different balance sheets. It says nothing about the aggregate effect of policy on lending or output.

- Borrowers may substitute toward less-constrained banks, and in time-FE specifications the level effect is absorbed.
- Statements in the abstract, introduction and conclusion that monetary policy "is more effective … in spurring economic activity" therefore go well beyond what is estimated.
- I recommend rephrasing these as statements about the *cross-sectional dispersion* of the response, or adding an explicit aggregation exercise, such as a market-share-weighted aggregation with discussion of substitution.

**Easing versus tightening.** Equation (1) is linear and symmetric in ΔFF. The claim that policy is more effective when "trying to spur growth" (p. 12) relies only on the observation that low growth tends to coincide with easing. This is not evidence of sign asymmetry.

- The direct test (Tables 3A–5A) is mixed. For the lending channel, the cyclicality is described only as "somewhat more detectable" during easing, and Table 3A shows comparable triple-interaction coefficients in several tightening columns (e.g., RRE).
- The asymmetry claim should either be supported more rigorously, for example by including separate positive/negative ΔFF terms in a single regression with formal tests, or removed from the abstract.

---

## 4. Data and measurement

**Securities-to-assets ratio.** Table 1 reports p25 = 0 and the text (p. 12) states that the 10th percentile of SEC "is zero." It is implausible that a quarter or more of U.S. commercial banks hold no securities. Kashyap and Stein (2000) report a quite different distribution. This suggests one of the following:

- a construction error, such as using a single securities line item;
- missing values coded as zero;
- a definitional choice that needs explanation.

Because the economic magnitudes (e.g., the 1.94 pp differential) are computed using the 10th–90th percentile range, this matters for both identification and interpretation. Please document the Call Report items used and show the distribution over time.

**Sample sizes are inconsistent.**

- Table 1 reports N = 523,517.
- Table 2 columns 1–4 (small banks, SEC) have 821,146 observations, while columns 5–8 (small banks, leverage) have 523,517.
- The weighted all-bank regressions (columns 9–12) have only 544,999, fewer than the small-bank SEC sample.
- Similar discrepancies appear in Tables 3–8.

The authors should explain the sample construction: missing-data patterns, trimming, how the 95th-percentile cut is applied, and why the all-bank sample is smaller than a subset.

**Variable definitions in Table 1.**

- The deposits-to-assets ratio is reported as a fraction (mean 0.857) although its units are listed as %.
- ROA is defined as "total income divided by total assets," which presumably should be net income.
- Real GDP is constructed by deflating with the PCE index rather than using chained real GDP.
- Summary statistics are reported for "Other categories" but not for CRE or consumer loans, which are dependent variables.
- Loan growth appears truncated at ±50 and the leverage ratio at roughly 6.4–18.2. The trimming and winsorization rules should be stated.
- The excess bond premium appears in Table 1 but is not discussed in the text.

**Capital measure.** The text calls equity/assets "CAR," while the tables call it the "Leverage ratio." Because risk-based capital requirements were introduced during the sample (Basel I and FDICIA, early 1990s), the authors should discuss whether the unweighted leverage ratio is the right proxy for the external finance premium. They should also show robustness to risk-based capital ratios where available.

**Loan stock changes versus lending.** Quarterly changes in loan stocks reflect charge-offs, loan sales and securitization, not only new originations.

- Charge-offs are concentrated in low-growth periods and in weaker (lower-capital) banks.
- This could mechanically generate state-dependent differences correlated with capital.
- Securitization activity also varies over the sample and with bank type (cf. Altunbas et al., 2009, cited by the authors).

Please adjust flows for charge-offs and, where possible, for loan sales/securitization.

**Bank versus holding-company level.** Many small commercial banks belong to multibank holding companies with internal capital markets. Funding constraints are arguably better measured at the BHC level. A robustness check aggregating to the BHC, or excluding BHC-affiliated small banks, would be informative.

**CRE regressions.** These display unusual statistical properties, which may indicate a problem with the CRE variable (e.g., many zeros or a constructed series):

- R² ranges from 0.31 to 0.78 in Table 3 and 0.48 to 0.77 in Table 5, against about 0.06–0.10 for the other categories.
- Standard errors are extremely small (e.g., 0.0008).
- Table 10 reports R² = 0.86–0.87 for CRE.

Please investigate.

---

## 5. Identification

**Endogeneity of the state variable and confounding heterogeneity.** The time fixed effects absorb aggregate shocks. The key coefficient, however, is identified from whether the differential response of low- versus high-C banks to ΔFF varies with GDP growth.

The main threat is that banks with low securities or capital ratios have borrowers whose credit demand responds differently to the business cycle and to interest rates. Plausible sources are:

- regional concentration;
- small-business or real-estate exposure;
- local housing cycles.

Footnote 8's argument that cross-bank differences "should not be impacted" by macro feedback is precisely what needs to be demonstrated. Suggested remedies:

- include state- (or county-) × time fixed effects, which are feasible with Call Report location data;
- interact other bank characteristics (size, deposit ratio, loan composition) with both ΔFF and ΔGDP to show the triple interaction is specific to the funding-constraint proxy;
- exploit SLOOS or other demand proxies at a more disaggregated level;
- acknowledge that loan-level or syndicated-loan data (with firm × time fixed effects) would provide sharper identification.

**Few effective episodes.** Identification of state dependence in 1986–2008 rests on a small number of low-growth episodes: 1990–91, 2001, and 2007–08 partially. These episodes coincide with other bank-specific shocks, such as:

- the early-1990s "capital crunch";
- the phase-in of Basel I and FDICIA prompt corrective action;
- the end of the S&L crisis;
- the 2001 recession's distinct sectoral composition.

These affected low-capital banks differentially in ways unrelated to monetary policy. The authors should:

- show leave-one-episode-out results;
- show results excluding 1986–1993;
- discuss the likely direction of bias.

**Monetary policy measure.** Fed funds rate changes are endogenous to expected growth and credit conditions. The Romer–Romer robustness check (Table 1A) is therefore important, and it does *not* confirm the balance-sheet channel for small banks (columns 6–10). The text acknowledges this (p. 21), but it is in tension with the paper's main conclusions and should be discussed more prominently.

Sections 5.4–5.5 assert that the output-gap/Romer–Romer specifications "strongly confirm" the benchmark, yet those results are "available upon request." They should be included, especially given the mixed Table 1A results. More recent high-frequency shock series are also worth considering.

**The IV strategy (Section 4.2, Table 9) is not convincing as presented.**

- The stated rationale, that yesterday's forecast of today's GDP growth "is not correlated with today's macro indicators," is incorrect. A valid instrument must be correlated with current growth, and the forecast contains exactly the information about expected demand that one is trying to purge.
- The exclusion restriction is not argued. Forecasts also embody expected monetary policy.
- Several elements are unclear: which endogenous regressors are instrumented (ΔGDP enters in several interactions), what the first-stage statistics are, and why "year and quarter fixed effects" are listed as instruments when time fixed effects are already included.
- Several columns report negative R² (as low as −3.85 in column 14). Alongside very large coefficients (e.g., 23.13 for the ratio in column 14), this suggests weak-instrument or specification problems.
- The text states that in weighted IV regressions only RRE is significant. In the table as printed, column 15 appears to show significant interactions while column 14 does not, and the column labels are scrambled (column order [1][3][2]…).

Please report first stages, Kleibergen–Paap statistics, and a clear statement of which variables are instrumented.

---

## 6. Estimation and inference

**Clustering.** Standard errors are clustered at the bank level only. The key variation in ΔFF × ΔGDP is purely time-series, about 90 quarters, and residuals are surely correlated across banks within a quarter. Bank-level clustering will therefore dramatically understate uncertainty. I would expect many of the "***" results with standard errors of order 0.003 to change substantially once this is addressed. Please report:

- two-way clustering (bank and quarter);
- Driscoll–Kraay standard errors;
- or a two-step approach (estimate quarter-specific cross-sectional slopes, then regress these on ΔGDP and ΔFF lags with HAC errors).

**Functional form.** The linear triple interaction implies implausible sign reversals within the sample.

- In the weighted Table 2 (columns 9–12), MP × CAR ≈ 0.73–0.78 and MP × CAR × ΔGDP ≈ −0.79 to −0.82. Evaluated at mean growth (1.25%), better-capitalized large banks would cut lending *more* after tightening (−0.70 to −0.77 at the 90th percentile).
- Table 8 (consumer) shows a similar reversal from +1.14 to −1.31.
- The text's description of the 0.73–0.78 coefficient as a "1 pp higher capital ratio would correspond to a 0.73 to 0.78 pp weaker lending decline" (p. 14) evaluates the effect at zero GDP growth, below the 10th percentile. This is misleading.

The reversal suggests either misspecification or a substantively different mechanism for large banks that deserves discussion. I recommend:

- splitting the sample into GDP-growth terciles or quintiles, or using regime dummies, and estimating the BCC coefficient separately in each;
- plotting the marginal effect of MP × C against GDP growth with confidence bands.

**Timing inconsistency.** Equation (1) interacts the lag structure with contemporaneous ΔGDP_t. The tables label the terms "GDP Growth {t−1 to t−4}." Please clarify which is estimated. This matters for both interpretation and endogeneity, since contemporaneous GDP is more problematic. The equation also uses η both for the lagged dependent variable and for the demand-control coefficient.

**Dynamic panel.** The specification includes four lags of the dependent variable with bank fixed effects. With T ≈ 90 the Nickell bias is likely small, but this should be noted.

**Reporting of cumulative effects.** Please report standard errors or p-values for the evaluated cumulative effects at the 10th and 90th percentiles shown at the bottom of each table, and for their difference. Currently only point estimates are shown.

---

## 7. Do the results support the conclusions?

**Supported findings.** The small-bank SEC results for total, C&I, RRE and consumer lending are consistent across columns. Conditional on resolving the clustering issue, they support a *differential* lending-channel response that is larger in low-growth quarters. The core arithmetic checks out; for example, Table 2 column 1 gives 0.074 − 0.038 × 0.6 ≈ 0.051, and 0.051 × 38 ≈ 1.94.

**Weaker or less consistent findings.**

- The balance-sheet channel for small banks is not supported by the Romer–Romer specification.
- For C&I, the time-FE specification (Table 3, column 4) shows an insignificant triple interaction.
- For RRE in Table 6, significance is intermittent.
- The weighted results hold only at very low growth and reverse sign otherwise.
- The abstract's characterization ("significantly stronger during periods of low economic growth"; "operated through a broader range of loan categories and banks") should be tempered accordingly.

**Post-2007 null (Table 10).** Interpreting a null as a "regime shift" requires evidence of adequate power. The 2008–2016 sample is short, the shadow rate is a model-based construct with limited variation, and balance-sheet policies operate through channels (reserves, MBS purchases) not captured by short-rate changes. Please report confidence intervals and compare them to the pre-2008 point estimates. A formal test of equality across periods would be more informative than separate significance statements.

**Quantitative statements in the text that need checking.**

- **p. 16 (RRE):** the 1.47 pp differential does not match the reported 10th-percentile coefficient (0.064) times the stated SEC range (about 38), which gives about 2.4 pp.
- **p. 17 (Table 6):** compares a "low capitalized bank … than that of a low capitalized bank."
- **p. 13:** describes the high-growth differential as "0.03 pp smaller," whereas the table implies a sign reversal (−0.005 × 5.89).

---

## 8. Robustness and additional analyses requested

1. Two-way clustered (bank and time) or Driscoll–Kraay standard errors throughout.
2. Nonparametric state dependence: GDP-growth bins or regime dummies (NBER recession, output-gap sign) instead of a linear interaction, using the full sample.
3. Geographic × time fixed effects, and interactions of other bank characteristics with ΔFF × ΔGDP.
4. Leave-one-episode-out estimates and a post-1993 sample.
5. Flows adjusted for charge-offs and loan sales.
6. BHC-level aggregation or exclusion of BHC-affiliated small banks.
7. Results using alternative state variables: unemployment gap, credit spreads such as the excess bond premium already in the data, and bank-sector net worth. This would distinguish "real activity" from "financial conditions" as the relevant state, which is directly relevant to the Aikman et al. comparison.
8. Inclusion in the paper, not "upon request," of all results described in Sections 5.4–5.6 and the "not shown" weighted lending-channel results on p. 13.
9. A clearer description of the market-share weighting. With highly concentrated weights, the weighted regressions are effectively driven by a handful of banks, and bank-clustered inference has few effective clusters. Reporting results for the top-N banks separately would help.

---

## 9. Presentation

- **Tables.** Many tables lack row labels for the first two rows (presumably MP and MP × GDP). Columns are mislabeled or out of order (Table 9), and some notes contradict the table bodies:
  - Table 2A's note says time fixed effects are included, but the table says "No."
  - Table 1A's note refers to "IV regressions" and effects "over the preceding quarter."
- **Table 4A.** Every standard error is identically 0.00744, clearly a copy error. Inference in that table cannot currently be evaluated.
- **Table 2A.** It is unclear how the 10th/90th GDP-percentile evaluations are defined within the below-trend subsample.
- **Section numbering.** There is a "4.2" with no "4.1."
- **Typos.** For example, "Kasyhap," and "quarte" in the Table 5 note. The Table 6 note is partially garbled.
- **References.** These are incomplete or inconsistent:
  - Bernanke, Gertler and Gilchrist (1999) is cited but only the 1996 paper is listed.
  - Matsuyama (2007) is missing.
  - Wieland and Yang is dated 2015 in the text but 2017 in the references.
  - "Cetorelli and Goldberg (2012a)" has no 2012b.
- **Literature review.** It would benefit from separating the motivation (hypotheses) from the description of results. Currently results are presented in the literature review (Section 1.1) before the data are introduced.

---

## 10. Overall assessment

The paper addresses a policy-relevant question with comprehensive U.S. bank data and documents interesting patterns across loan categories. However, it is not yet ready for publication, for four reasons:

1. **Novelty.** The claimed novelty overlaps with Jiménez et al. (2012), and the relation to the macro state-dependence literature is unaddressed.
2. **Inference.** Inference on the key triple interaction is almost certainly overstated because errors are clustered only by bank while the identifying variation is time-series.
3. **Identification.** Identification of state dependence rests on few episodes with major concurrent bank-specific shocks, and the IV does not resolve this.
4. **Interpretation.** The headline claims about aggregate policy "effectiveness" and easing-versus-tightening asymmetry are not implied by the estimates.

Numerous data and reporting inconsistencies also need to be resolved, including the securities-ratio distribution, sample sizes, the CRE regressions and Table 4A.

**Recommendation:** Major revision. If the authors can show that the main small-bank results survive appropriate clustering, flexible state dependence, geographic controls and episode exclusion, and they reframe the contribution more modestly and precisely, the paper could make a useful empirical contribution to a field journal in banking or monetary economics.