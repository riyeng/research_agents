# Referee Report

**Manuscript:** "Sowing the Seeds of Financial Imbalances: The Role of Macroeconomic Performance" (FEDS 2020-028)
**Authors:** E. Afanasyeva, S. Jerow, S. J. Lee, M. Modugno

---

## 1. Summary of the Paper

The paper asks whether strong macroeconomic performance ("running hot") predicts and causes a subsequent build-up of financial imbalances in the United States. It proceeds in three steps.

First (Section 2), the authors conduct a narrative meta-analysis of U.S. financial disturbances since 1960 — the 1966 and 1970 credit crunches, the 1974 banking crisis, the Latin American debt crisis, the S&L crisis, Black Monday, the junk-bond crash, LTCM/Asia/Russia, the dot-com crash, the GFC, and the euro-area crisis — and observe that the onset of nearly all of these coincides with periods in which the output gap was positive and/or the unemployment gap negative (Figure 1, Table 1).

Second (Section 3.1–3.3), they estimate 18 bivariate Bayesian VARs pairing one of three slack measures (CBO output gap, CBO unemployment gap, y/y real GDP growth) with one of six Chicago Fed NFCI series (NFCI, ANFCI, risk, credit, leverage, nonfinancial leverage). Generalized impulse responses (Figure 4) show positive, hump-shaped responses of all imbalance measures to a one-unit output-gap impulse, and Granger-causality tests reject non-causality in nearly all cells (Table 2). In pseudo-out-of-sample forecasting (Tables 3–4), however, only the *nonfinancial leverage* subindex is predicted better by the bivariate VAR than by an AR benchmark (RMSFE ratios of 0.65–0.88, DM-significant), and slack measures outperform the term spread, TED spread, and Gilchrist–Zakrajšek excess bond premium, especially at the one-quarter horizon. Conditional forecasts around the late-1990s and mid-2000s expansions (Figure 5) track the actual path of nonfinancial leverage.

Third (Section 3.4), a five-variable SVAR identified with traditional plus narrative sign restrictions (Antolín-Díaz and Rubio-Ramírez, 2018), imposing a contractionary monetary policy shock in 1979Q4, finds that nonfinancial leverage falls after a cost-push shock, rises after a demand shock, and falls persistently after a contractionary monetary policy shock. A historical variance decomposition (Figure 9) attributes much of the leverage build-up in the late 1980s and the dot-com years to demand (and some to supply) shocks, and the pre-GFC build-up substantially to monetary policy shocks.

---

## 2. Overall Assessment

The question is policy-relevant and the "reverse-direction" framing — from macro performance to financial imbalances, rather than the now well-trodden direction from credit to output — is a genuine contribution. The paper is well organized, readable, and the layering of narrative, reduced-form predictive, and structural evidence is a sensible research design. The central empirical finding — that slack measures have robust *out-of-sample* predictive content for the NFCI nonfinancial leverage subindex, and more than standard credit spreads do — is the paper's most valuable and most credible result.

That said, in its present form the paper falls well short of establishing its headline claims. My main concerns are: (i) a serious tension, not acknowledged, between the reduced-form and structural results and between the narrative and quantitative sections; (ii) essentially no attempt to address the mechanical/definitional overlap between the "measures of financial imbalances" (NFCI subindexes) and macroeconomic activity; (iii) weak identification in the SVAR, coupled with over-interpretation of the historical decomposition; and (iv) the narrative section, as written, does not deliver evidence of the kind the abstract claims. I would view this as a paper requiring **major revision** before it could be considered for a good general-interest or field journal (e.g., *JMCB*, *Journal of Financial Stability*, *IJCB*). The out-of-sample nonfinancial-leverage result could stand on its own as a tighter, more modest paper.

I set out the specific issues below.

---

## 3. Major Comments

### 3.1 The narrative section does not establish what the paper claims

The abstract states that the narrative review finds "the onset of financial disturbances typically occurs when the economy is running hot." But the authors' own summary at the end of Section 2 (p. 8) concedes: "The role of economic expansions, *per se*, is less obvious from the narratives." These two statements are inconsistent, and the concluding sentence is the honest one.

The deeper problem is that Figure 1 and the shaded-area device provide almost no evidentiary content. Consider the base rate: over 1960–2019 the U.S. output gap was positive and/or the unemployment gap negative in a large fraction of quarters — by inspection of Figure 2, well over half. The claim "almost all disturbance onsets fall in shaded areas" is therefore close to uninformative without a formal comparison against the unconditional probability. The authors should:

- Report the share of quarters classified as "hot" and compute a simple test (e.g., a binomial test, or a probit/duration model of disturbance onset on the gap) of whether onsets are disproportionately concentrated in hot periods.
- Address the obvious endogeneity of the classification: NBER recessions begin at cycle peaks, when the output gap is by construction still positive. A crisis that *causes* a recession will mechanically be dated in a "hot" period. This is a near-tautology, and it undermines much of Figure 1. The 1974 banking crisis, the 2007 crisis, and the dot-com crash all illustrate the point.
- Reconcile the narrative dates with the claimed mechanism. Several episodes in Table 1 are hard to read as domestic overheating stories: the Latin American debt crisis (external, triggered by U.S. disinflation), the Tequila crisis, the Asian crisis/LTCM/Russia, and the euro-area sovereign debt crisis. Including them inflates the count of "hot-period" onsets without testing the hypothesis. The authors should either drop the foreign-origin episodes or analyze them separately.
- Note also that the text on individual episodes frequently reports *unremarkable* growth: 1972–74 growth "averaged around 2 percent annually" (p. 7); 1978–80 "about 2.5 percent" (p. 7); 2005–07 "about 2 percent" (p. 8). These are not obviously "buoyant." The narrative rests on the *gap* measures, not growth, yet the text repeatedly invokes growth rates that cut against the story. This needs tightening.

Relatedly, the concluding sentence of Section 2 observes that financial innovation, regulation, and policy regimes are what the narratives actually emphasize. If so, the paper should say so plainly up front rather than in the abstract's more assertive language.

### 3.2 Mechanical overlap between "imbalances" and macro conditions

The NFCI and its subindexes are constructed from 105 financial series, several of which are ratios with nominal or real activity in the denominator (the leverage subindexes include debt-to-GDP-type and debt-to-income-type measures; the credit subindex includes lending standards from the SLOOS, which are strongly cyclical). A finding that the output gap Granger-causes, or forecasts, a leverage subindex may therefore reflect (a) denominator/composition arithmetic, (b) the well-known slow-moving, near-unit-root character of debt-to-income ratios, or (c) the genuine economics the authors have in mind.

This is *the* first-order interpretive threat to the paper and it is not addressed. Concretely:

- Please list the constituent series of the nonfinancial leverage subindex (an appendix table) and state which are ratios to income/GDP and which are levels or prices.
- Re-run the key out-of-sample exercise using a small set of *transparent* nonfinancial leverage measures whose construction is fully known to the reader — e.g., the household debt-to-GDP and nonfinancial corporate debt-to-GDP ratios, the credit-to-GDP gap, household debt service ratio, and the Mian–Sufi/Jordà–Schularick-style credit growth measures. Footnote 3 alludes to robustness across "different measures of ... nonfinancial leverage," but no such results are reported. They are essential, not optional.
- The ANFCI is explicitly purged of macroeconomic conditions. It is therefore very informative that slack has essentially *no* out-of-sample predictive content for the ANFCI (Table 3, ratios 1.05–1.43) while it does for nonfinancial leverage. Is there an "adjusted" version of the nonfinancial leverage subindex available? If the predictability survives such adjustment, the result is much more compelling; if not, readers will suspect (a).
- Because the NFCI is extracted from principal components of a large panel and is revised/re-estimated over the full sample, the out-of-sample exercise is only pseudo-real-time on the *macro* side. The authors go to some trouble to use one-sided/real-time slack measures (Section 3.2) but appear to use the final-vintage NFCI throughout. This asymmetry should at minimum be discussed, and ideally addressed.

### 3.3 The structural results contradict, rather than support, the reduced-form story

This is my most substantive concern. In Section 3.1–3.3 the authors show that a *positive* output-gap innovation is followed by *rising* nonfinancial leverage. In Section 3.4, however, only demand shocks raise leverage; cost-push shocks *lower* output and *lower* leverage (Figure 6), and contractionary monetary policy shocks lower output and lower leverage (Figure 8). So two of the three identified shocks produce a *positive* output–leverage comovement and one (cost-push) produces the same sign pattern the reduced-form exercise attributes to "economic performance," but with output falling.

Read carefully, Figures 6–8 imply that leverage moves *procyclically with output* for all three shocks. That is a coherent and interesting finding, but it is not the paper's stated story ("macroeconomic overheating causes leverage"), because it implies that *anything* that raises output raises leverage — including contractionary-supply reversals and monetary easing. Moreover, the HVD (Figure 9) assigns the pre-GFC build-up largely to *monetary policy* shocks, i.e., to precisely the policy channel that the abstract and conclusion say is *less* important ("the strong predictive relationship ... appears to be rooted in factors beyond the conduct of monetary policy," p. 4). The text on p. 21–22 partially acknowledges this but the abstract and conclusion do not. Please reconcile.

Further issues with the SVAR:

- **Only one narrative restriction.** Antolín-Díaz and Rubio-Ramírez use several narrative restrictions, including restrictions on the *relative importance* of shocks in specific episodes (e.g., that the monetary shock is the most important driver in 1979Q4). Imposing a single sign restriction on one shock in one quarter is very weak. Sign restrictions alone are well known to be only set-identifying, and with three shocks and 68% HPD bands the credible sets are wide (Figure 6's fed funds band spans roughly −40 to +40 basis points). I would ask the authors to (i) impose the stronger AD–RR "most important contributor" restriction, (ii) report 90% as well as 68% sets, and (iii) show how much the identified set shrinks relative to the traditional-restrictions-only case.
- **Only three shocks are identified in a five-variable system.** Two residual directions are left unidentified and lumped into "Other" in Figure 9, where "Other" is large and, by inspection, tracks the data closely in several periods. That is a problem: if unmodeled shocks explain the bulk of leverage dynamics, the HVD conclusions are fragile. Please report the share of the forecast-error variance of leverage attributable to each shock at various horizons (a standard FEVD table), not just the HVD plot.
- **Fry–Pagan median target.** Using a single "median-target" draw to construct the HVD discards the model uncertainty that the IRF figures carefully display. Fry and Pagan (2011) themselves warn about interpreting this draw as a structural model. Please report HVDs over the full accepted set (e.g., pointwise medians and bands) alongside the median-target version, and be explicit that shock contributions summing to the data is a property of any single draw, not a virtue of the median-target draw specifically.
- **Specification.** The VAR is in log-levels of GDP, the deflator, and a commodity price index, with the level of the federal funds rate, over 1971Q3–2019Q3, with five lags and no deterministic trend mentioned. With the ZLB period, the Volcker disinflation, and trending levels included, stability/cointegration issues arise. Please state the prior, whether a constant or trend is included, and show robustness to (i) a pre-2008 sample (footnote 12 says results are "quantitatively similar" on a sample ending 2007Q4 — please show them), and (ii) a shadow rate or a term-premium-augmented policy indicator for the ZLB period.
- **The monetary policy IRF scaling and the "risk-taking channel."** The paper asserts (p. 20–21) that a negative response of leverage to tightening is "consistent with the literature on the risk channel of monetary policy." But a contractionary shock that lowers output and lowers leverage is equally consistent with a pure demand-side/collateral mechanism. Nothing in the exercise distinguishes a risk-taking channel from a standard financial-accelerator channel. This claim should be softened or supported.

### 3.4 Reduced-form specification and inference

- **GIRFs.** Pesaran–Shin generalized IRFs are, by construction, not responses to structurally interpretable shocks; they are conditional expectations given a composite movement in one variable. Given that Section 3.4 attempts structural identification, it is odd to present GIRFs as if they described "the response of imbalances to an increase in the output gap." At minimum, state explicitly that these are reduced-form correlational objects and report Cholesky IRFs under both orderings as a comparison.
- **Granger causality with persistent/possibly non-stationary series.** The output gap, unemployment gap, and the NFCI subindexes are all highly persistent; the nonfinancial leverage subindex in Figure 3 looks close to a random walk with long swings. Standard Granger tests are then unreliable. Please report unit-root/persistence diagnostics, and results in first differences and/or with lag-augmentation (Toda–Yamamoto) as a check. Also report reverse-direction Granger tests (imbalances → slack): the paper's entire framing depends on asymmetry, but only one direction is reported.
- **Multiple testing.** Table 2 reports 18 tests and Table 3 reports 54 DM tests, with "significance at 5%" bolded. No correction for multiple comparisons is applied. Given that the paper's conclusion rests on *one* of six imbalance measures being significant, a family-wise or FDR adjustment is warranted; otherwise the reader cannot tell whether nonfinancial leverage is a genuine signal or the most favorable of six draws.
- **Diebold–Mariano test with nested models and recursive estimation.** The AR is nested in the bivariate VAR, so the standard DM test is invalid in the sense of Clark and West (2007); nominal sizes are distorted toward under-rejection of the null but the limiting distribution is non-standard. Please use Clark–West or Clark–McCracken critical values, or at least acknowledge the issue. Also, with overlapping multi-step (h = 4, 8) forecasts, appropriate HAC variance estimation is needed; please state what is used.
- **Lag length inconsistency.** Section 3.1 says "18 bivariate VARs with four lags," but the note to Table 2 says "the lag order of the VAR is chosen with the AIC." Please reconcile and report sensitivity.
- **Sample and evaluation period.** The models are estimated from 1973Q1 with first forecasts for 1980Q1 and last for 2017Q4. The NFCI subindexes in Figure 3 start around 1977. Please clarify the effective start dates for each series and how the pre-sample is handled. The out-of-sample window (1980–2017) includes the GFC, which by itself could drive the leverage result; please report performance excluding 2007–2010 and, separately, by expansion vs. recession subsamples.
- **Figure 5 is not a forecast evaluation.** The "conditional forecasts" assume advance knowledge of the realized output gap path over the subsequent year. This is a scenario/counterfactual exercise, not evidence of predictive ability, and the text's claim on p. 16 that it "corroborates our earlier findings that economic slack is helpful in predicting" leverage overstates what the exercise can show. It shows the VAR's conditional mapping is well calibrated *given* the realized gap. Please relabel and reinterpret. Also, the figure appears to be badly mangled in the PDF — Table 4 and Figure 5 have collided (p. 15) — and the figure caption refers to two episodes but the figure shows only one window (1997–2017); the "two specific periods" in the text are not clearly delineated in the plot.

### 3.5 Economic content and interpretation

The paper's mechanism discussion is thin. Minsky, Gorton–Ordoñez, and Bordalo–Gennaioli–Shleifer are invoked in the introduction (pp. 3–4) but never used to generate a testable implication that distinguishes them from a purely mechanical procyclicality of debt ratios. As it stands, the finding "output gap forecasts a leverage index" is consistent with:

1. Extrapolative beliefs / declining risk aversion (the authors' preferred reading);
2. Standard collateral-constraint dynamics (leverage rises with asset values and income in any financial-accelerator model, with no "excess");
3. Mechanical debt-to-income arithmetic and slow adjustment of debt stocks;
4. Optimal, welfare-improving borrowing against higher permanent income.

The key distinction the paper needs but does not make is between *leverage* and *excessive* leverage. Nothing in the analysis shows that the predicted leverage build-up is associated with subsequent crises or with worse tail outcomes — i.e., the link back to *disturbances*, which is the whole normative point. A natural and feasible addition: show that the component of leverage predicted by slack has forecasting power for subsequent output tail risk or crisis incidence (e.g., in the spirit of Adrian–Boyarchenko–Giannone growth-at-risk or Schularick–Taylor crisis prediction). Without this, the policy recommendation on p. 16 — that this relationship "may be desirable to take into account in macroprudential policy decisions, such as the countercyclical capital buffer" — is not supported by anything in the paper.

Relatedly: the CCyB is *already* typically keyed to credit-to-GDP gaps, so the incremental policy content of "the output gap forecasts the credit gap" needs to be spelled out. Is the claim that slack provides information beyond credit-gap-based indicators at short horizons? That is testable and would be a real contribution.

Finally, the paper does not engage with the closely related literature on whether credit *booms* (as opposed to leverage levels) predict crises and whether "good booms" can be distinguished from "bad booms" — Gorton and Ordoñez are cited only as motivation. Nor does it engage with Greenwood–Hanson-type work on credit-quality deterioration in booms, or with the substantial literature on the (weak) forecastability of financial conditions. Some of this is presumably known to the authors; it should be discussed.

---

## 4. Minor Comments and Presentation

1. **Typos and proofreading.** "fianncial" appears in the Yellen epigraph (p. 1), in the Adrian–Shin reference, and in the Reinhart–Rogoff title; "Volcker" is spelled "Volcker Reform" but "Volcker" elsewhere and the section heading text reads "VolckerReform"; "Furthemore" (p. 16); "particpants" (acknowledgments); "Credit Ctunch" in the Burger reference; "Brooking Papers"; "Jounral of International Economics"; "Insolvenices" in the Field reference; "L'Hullier" (should presumably be L'Huillier); "Bordalo, Pedro, Nicola Gennaioli" (should be Nicola Gennaioli or Nicola Gennaioli/Andrei Shleifer — check first names). Bordo et al. is cited in text as (2000) and listed as (2001). Sveriges Riksbank is cited as (2014) in text and (2015) in references, with a title referring to "February 2014." Romer (2013) has no title/venue in the reference list ("Technical Report"). Please do a careful pass.
2. **Table 1** column headings are misaligned in the PDF and the "Overheating Episode" dates do not always bracket the "Date of Financial Disturbance" (e.g., 1978–1980 vs. 1982–1989; 1960–1974 vs. 1974). Clarify the dating convention.
3. **Figures 4, 6–8**: axis labels, units, and whether responses are in index points or standard deviations are not stated. In Figure 6 the fed funds panel appears to be in basis points with a range of ±40 while Figure 8's is ±60 with a 250bp scaling — please label consistently. The GDP panels are presumably in percent; state this.
4. **Figure 2** normalizes GDP growth but plots gaps in percentage points on the same axis; the normalization is not defined. Please define.
5. **Table 3/4** formatting: p-values in italics below the ratios is workable but the notes should state the DM test's null and alternative and whether it is one- or two-sided.
6. The introduction's claim (p. 2) that "the NFCI is a suitable measure because a range of empirical evidence has linked it to financial stability risks" needs a citation (Brave–Butters is cited later for construction, not for validation).
7. Footnote 3 promises robustness along four dimensions; none of it is reported. Either include an appendix or remove the claim.
8. Footnote 13 reports 3,032 accepted draws out of 3,750,000 (an acceptance rate of 0.08%). This is low enough to raise questions about whether the accepted set is adequately explored; please comment on convergence/effective sample size.
9. The paper never states the Bayesian prior/hyperparameter choices for the bivariate VARs beyond the reference to Giannone, Lenza, and Primiceri (2015), and does not state the prior for the SVAR. Please specify.
10. The title and abstract emphasize "financial imbalances" broadly, but the credible result concerns one subindex. Consider retitling to reflect the nonfinancial leverage finding.

---

## 5. Suggested Priorities for Revision

If I were advising the authors on where to concentrate effort, in order:

1. **Establish that the nonfinancial-leverage result is not mechanical.** Replicate the out-of-sample exercise with transparent, individually reported leverage measures (household and nonfinancial-business debt/GDP, debt service ratios, credit-to-GDP gap), and with a macro-adjusted leverage index if available.
2. **Fix the inference.** Clark–West/Clark–McCracken for nested comparisons; HAC for multi-step; multiple-testing adjustment across the six imbalance measures; persistence diagnostics and difference-specification Granger tests; reverse-causality tests.
3. **Reconcile the reduced-form and structural findings**, and rewrite the abstract/conclusion so they match Figures 6–9 (in particular, the prominent role of monetary policy shocks pre-GFC).
4. **Strengthen or substantially discount the SVAR.** Add the AD–RR relative-importance restrictions, report FEVDs, report HVDs over the full accepted set, show the pre-2008 sample results promised in footnote 12.
5. **Reframe the narrative section** as descriptive context, with a formal base-rate/probit test of the overheating–onset association and separate treatment of foreign-origin episodes; acknowledge the peak-dating tautology.
6. **Connect leverage to outcomes.** Show (or explicitly decline to claim) that slack-predicted leverage has implications for subsequent tail risk or crisis probability. Absent this, drop the CCyB recommendation.
7. **Relabel Figure 5** as a conditional scenario, not a forecast evaluation.

---

## 6. Summary Recommendation

The paper tackles a genuinely important and under-studied direction of causality, it is clearly written, and it contains one robust and useful empirical result: real-time slack measures forecast the NFCI nonfinancial leverage subindex out of sample, better than standard credit spreads do. But the paper currently claims considerably more than it delivers. The narrative evidence is close to vacuous against the relevant base rate; the possibility that the leverage result is mechanical is not addressed; the structural section is weakly identified and, read literally, points to conclusions at odds with the abstract; and the inference procedures are not appropriate for nested, persistent, multi-step, multiple-hypothesis settings.

**Recommendation: Major revision.** A revision organized around the nonfinancial-leverage finding — with transparent leverage measures, corrected inference, an honest reconciliation of the reduced-form and structural results, and a demonstrated link from predicted leverage to adverse outcomes — would be a solid and publishable contribution.