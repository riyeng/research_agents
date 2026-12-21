# Referee Report

**Manuscript:** "Information in Yield Spread Trades" (FEDS 2019-025), Yang-Ho Park

**Recommendation:** Major revision required. In its current form the paper would not, in my judgment, be publishable in a top-tier finance or macro-finance journal. The central idea is interesting and the empirical patterns are suggestive, but the measurement strategy is fragile, the inference procedures are inadequate for the research design employed, and the interpretive claims (private information, informed trading, the resolution of the pre-FOMC puzzle) substantially outrun what the evidence can support.

---

## 1. Summary of the paper

**Research question.** Do sophisticated investors possess private information about future macroeconomic conditions, and if so, how does that information reach asset prices? The paper's specific hypothesis is that information about future real activity is revealed through *yield-curve spread trades* in bond futures — simultaneous long/short positions across maturities — rather than through outright directional positions, because spread trades are cheaper (lower margin, hence higher attainable leverage) and less exposed to level shocks in the term structure.

**Method and data.** The author uses the CFTC Commitments of Traders (COT) legacy futures-only reports, July 1986–July 2017, focusing on the *net number of traders* (long minus short) in the non-commercial ("speculator") category for Eurodollar, 10-year Treasury, and 30-year Treasury futures. He constructs an "excess net number of speculators" by demeaning each contract's net trader count by the cross-contract average (eq. 1), then defines binary steepening/flattening events from the *signs* of the excess counts in ED and US, and averages those binaries over a rolling quarter (eqs. 2–3) to form STEEP and FLAT.

The empirical work has three blocks: (i) probit forecasts of NBER recessions and OLS forecasts of first-release nonfarm payroll growth, in sample (Table 2) and out of sample (Table 3), plus forecast-encompassing tests against outright positions in eight futures markets (Table 4); (ii) tests of whether STEEP/FLAT predict payrolls *beyond* the Action Economics/Bloomberg consensus forecast (Table 5) and whether they predict high-frequency asset returns in windows around payroll releases (Table 6); (iii) tests of whether STEEP predicts the pre-FOMC same-day and overnight S&P 500 futures returns (Tables 7–8).

**Main findings.** Higher STEEP predicts higher recession probability, lower payroll growth, negative payroll *surprises* relative to consensus, positive returns on short-rate futures and GBP/CHF at payroll release times, and higher pre-FOMC same-day equity returns. Once STEEP is included, the pre-FOMC same-day intercept is no longer significant (Table 7, Panel A, Regs. 2 and 4); a conditional pre-FOMC timing strategy raises the Sharpe ratio from 0.748 to 1.085.

---

## 2. Importance and originality

The core question is important and the specific angle is genuinely novel. To my knowledge no prior paper uses the maturity *cross-section* of COT positions to build a slope-trading proxy, and the framing — that informed macro traders should express views in duration-neutral spreads rather than outright — is a sensible application of the informed-trading logic in Black (1975) and Easley, O'Hara, and Srinivas (1998). The observation in Figure 1 that the ED–US divergence in excess net speculators opens up ahead of all three NBER recessions in the sample is striking and worth pursuing.

The link to the pre-FOMC drift literature is also a real contribution in principle: most of that literature is either descriptive (Lucca–Moench 2015) or points toward leakage (Bernile, Hu, and Tang 2016; Cieslak, Morse, and Vissing-Jorgensen 2018), and an *alternative* explanation grounded in slow-moving informed positioning would be valuable. The policy point in Section 3.3 — that a predictable pre-announcement drift is not per se evidence of leakage — is a fair and useful observation.

So the paper is not lacking in ideas. The problems are in execution.

---

## 3. Measurement: the construction of STEEP and FLAT is the paper's central weakness

This is my most serious concern, and it affects every result in the paper.

**3.1 The COT "number of traders" is not a position measure.** The COT reports both the number of reportable traders on each side and the aggregate long and short *open interest* of each category. The paper uses the *trader count* (Section 1, "Data and stylized facts": "the net number of speculators (the difference between the numbers of long and short speculators)"). This is a headcount, not an exposure. A single large macro fund putting on a 100,000-contract steepener moves the net count by at most ±2; ten small traders each adding one contract move it by 10. If the hypothesis is that *informed capital* is being deployed, net long/short open interest (or its scaled version) is the natural measure and should at minimum be shown as the primary specification, with the trader count as a robustness check. As written, it is unclear whether the results reflect informed positioning or the changing composition of the reportable-trader population. Note also that reportability thresholds change over a 31-year sample, which mechanically shifts trader counts.

**3.2 Demeaning across three heterogeneous contracts is not a slope measure.** Equation (1) subtracts the equal-weighted average net count across ED, TY, US from each contract's count. Three issues:

- The levels of net trader counts are not comparable across these contracts. Eurodollar futures have a very different (and far larger, and time-varying) participant base than the 30-year bond contract. A common time-series drift in ED participation — unrelated to any slope view — will generate positive EXSP^3M and negative EXSP^30Y mechanically and persistently. Figure 1 in fact shows a pronounced secular rise in EXSP^3M. How much of the recession-period "divergence" is a trend plus recession timing rather than cyclical trading?
- Eurodollar futures span maturities out to ten years and the COT aggregates across all expiries. The "3M" label in the notation is therefore misleading: EXSP^3M is a view on the whole ED strip, not on the front contract. This matters for the slope interpretation.
- TY enters the average but not the indicators. Why include TY in the demeaning if it plays no role in the signal? The choice is unmotivated and the construction should be shown to be robust to using ED–US directly, ED–TY, TY–US, and duration-weighted combinations.

**3.3 Discarding magnitudes and then smoothing.** The indicators use only the *signs* of the excess counts (eqs. 2–3). Throwing away all information about intensity is a strong choice that is never justified or compared to a continuous alternative (e.g., standardized EXSP^3M − EXSP^30Y). Because the COT is weekly, STEEP and FLAT take values in roughly {0, 1/13, 2/13, ...} — effectively a 13-point ordinal scale. Their AR(1) coefficients are 0.92 and 0.93 (Table 1), so they are close to persistent state dummies. This has two consequences: (a) with three recessions and three or four cycles in the sample, STEEP is at risk of functioning as a coarse recession-regime dummy chosen ex post, and (b) the inference problems discussed in §5 below are severe.

**3.4 Researcher degrees of freedom.** The construction involves at least the following unreported choices: which three contracts to include; equal weighting in the demeaning; sign-only thresholds at zero; quarterly (not monthly, not semiannual) smoothing window; ED and US (not TY) as the two legs. Because the paper's headline results rest on a small number of business-cycle episodes, the reader cannot assess how much of the fit is specification search. A systematic robustness appendix varying each of these choices is essential.

**3.5 STEEP and FLAT are nearly the negative of each other** (correlation −0.74, Table 1) and their results are close to mirror images throughout. Presenting them as two separate indicators, with separate panels in every table, doubles the apparent evidence without adding much. Consider a single continuous signal.

---

## 4. Conceptual argument

The motivating logic is plausible but under-developed, and in places internally inconsistent.

**4.1 The "informed trading" story needs a model or at least a sharper argument.** The paper appeals to Black (1975), Easley–O'Hara–Srinivas (1998), Kyle (1985, 1989), and Foster–Viswanathan (1994) at various points, but no single framework organizes the predictions. In particular:

- The paper argues (Section 2.4, p. 17) that prices do *not* fully adjust until announcement time, and attributes this to imperfect competition (Kyle 1989) and capital constraints. But Section 3 argues that STEEP *does* forecast pre-FOMC equity returns three months later, implying slow-moving information that is not arbitraged for a quarter. And Section 3.1 argues that informed traders deliberately delay to the FOMC *same day* for stealth reasons. These are three different mechanisms invoked ad hoc as needed. A reader is left unsure what the model actually is.
- The stealth-trading argument (p. 20) is used to explain why STEEP predicts same-day but not overnight pre-FOMC returns. But STEEP is measured *months* earlier and is publicly released weekly in the COT. If the informed traders' positions are public, the stealth logic does not apply; if their equity trading is the stealthy part, then STEEP is not measuring it. This needs to be resolved.

**4.2 The margin/leverage argument is asserted rather than tested.** The March 2018 example (p. 7) is illustrative but does not establish that margin savings are quantitatively decisive for the traders in question, nor is there any evidence that the identified positions are duration-neutral. Indeed, since the signal uses only signs, there is no information about hedge ratios at all; "spread trade" is an interpretation imposed on a pattern of signs, not an observed strategy. The paper should be candid that it cannot distinguish a genuine duration-neutral spread from two independent outright positions held by different traders in different contracts.

**4.3 The economics of the positive STEEP–equity relation.** The "policy anticipation channel" (Section 3.1) is a reasonable conjecture, but it is offered without a test. Direct evidence is available: does STEEP predict the *policy surprise* itself (e.g., the change in the front Eurodollar or fed funds futures rate in the 30-minute FOMC window)? Does it predict the sign of the target change, or Gürkaynak–Sack–Swanson path/level factors? Does the STEEP–equity relation strengthen when conditioning on easing cycles? Without such tests, the channel is a narrative.

---

## 5. Empirical strategy and statistical inference

This is the second major problem area. The inference procedures are not adequate to the design.

**5.1 Overlapping observations plus a highly persistent regressor plus a persistent dependent variable.** Equation (6) is estimated monthly with h up to 12, on an AR(1)≈0.92 regressor, with payroll growth that is itself persistent. Newey–West with an "optimal lag" (footnote to Table 2) does not fix the small-sample size distortions that arise here; they are known to be severe. The recession probits in Panel A of Table 2 are worse: NBER recession indicators are extremely serially correlated, and the paper reports Newey–West t-statistics for a probit without explaining how they were computed or what the asymptotic justification is. There are also only three recessions in the sample, so the *effective* number of independent observations for the recession results is closer to 3 than to ~370. A t-statistic of 4.00 on STEEP (Table 2, Panel A) should not be read as strong evidence.

**Requests:** (i) report block bootstrap or wild-cluster-bootstrap p-values with blocks long enough to accommodate the persistence; (ii) report Hodrick (1992) or Ibragimov–Müller standard errors for the overlapping regressions; (iii) address the Stambaugh (1999) bias, since STEEP is persistent and predetermined; (iv) report the results at non-overlapping quarterly frequency as a benchmark.

**5.2 The out-of-sample design is not genuinely out of sample.** The evaluation period is January 2000–July 2017 (Table 3), but the *indicator construction* — choice of contracts, sign thresholds, quarterly window — was made by the author with knowledge of the full sample, including the 2001 and 2007–09 recessions. Only the regression coefficients are estimated recursively. This is a common problem but should be acknowledged prominently; as written the paper presents 28.6% out-of-sample R² as if it were a clean forecasting result.

**5.3 The out-of-sample R² decompositions are unflattering and under-discussed.** In Table 3, Panel A, STEEP has R²_Exp of −25.2% and −32.4% at 3 and 6 months, and R²_Rec of 41.2% and 37.0%. The paper's response (p. 12) — "the benefit of correctly detecting recessions outweighs the cost of falsely detecting recessions" — is an assertion, not an evaluation. With a log-score loss and a binary target, whether this is a useful signal depends entirely on the loss function; a formal decision-theoretic evaluation (e.g., ROC/AUC, or a policymaker loss function as in Estrella–Mishkin) would be far more informative than a single aggregate R². The overall positive R² is being driven by a handful of recession months, which again raises the effective-sample-size concern.

**5.4 The McCracken (2007) test statistics are not interpretable as reported.** Table 3 reports "Statistic" values of e.g. 1.79, 2.00, 1.21 with significance stars. McCracken's out-of-sample Granger-causality tests have non-standard limiting distributions with critical values that depend on the number of additional parameters and the ratio of out-of-sample to in-sample observations. The paper needs to state which statistic is being computed and where the critical values come from. Also, the McCracken tests are designed for nested models under quadratic loss; the recession results use a log-score. Please clarify the validity of the test in that setting.

**5.5 Forecast encompassing tests (Table 4).** Nearly every λ estimate exceeds 1 (up to 1.37), which is uninformative about encompassing in the intended sense and suggests the combination regression is poorly behaved. Failing to reject H_{λ=1} against eight alternatives is weak evidence of dominance, especially when the outright indicators are themselves weak predictors; the test has low power. The stronger and more relevant comparison is against a *spread in net positions* constructed from open interest, and against the slope of the yield curve itself measured contemporaneously at the same frequency.

**5.6 Table 6: multiple testing.** Twenty regressions (10 futures × 2 windows) in Panel A and twenty in Panel B, with five significant results in the shorter window in each panel. Significance is concentrated in short-rate futures and two currencies, and largely disappears in the (5,25) window — precisely the opposite of what one expects if the signal reflects information revealed at the release (announcement effects typically build over the first 20–30 minutes). The paper should (i) report multiple-testing adjustments (e.g., Romano–Wolf), (ii) explain the window-dependence, (iii) report results for h = 1, 2, 4, 5, 6 as well as h = 3 (why only h = 3?), and (iv) explain the choice of GBP and CHF but exclusion of EUR (footnote 9's sample-length rationale is thin; DM is available for the pre-1999 period).

**5.7 The consensus-forecast tests (Table 5) are the closest thing to an identification strategy and deserve more care.** The claim that "the information between t and t+h is visible to professional forecasters but not to speculators" (p. 16) is the key exclusion restriction. But it is wrong as stated in one direction: speculators can, and do, update positions between t and t+h; the paper simply chooses not to use that information. What the regression actually shows is that a *lagged* variable predicts the residual from a *contemporaneous* consensus forecast. That is an interesting fact about forecaster inefficiency, but it establishes superior *processing of publicly available information at t* just as easily as *private information*. Given that the paper's title and abstract claim "private information," this distinction is central and the paper does not resolve it. Indeed, Section 2.4's own framing ("It is possible that speculators' superior ability... is based on the financial market data") acknowledges the issue and then does not test it: the natural test is whether STEEP survives controlling for a rich set of *public* real-time predictors of payrolls (ADP where available, initial claims, ISM employment, Chicago Fed National Activity Index, a factor from a large real-time panel), not just TMSP, EBP, and FFR.

Also: the coefficient pattern in Table 5, Panel A is non-monotone (−24.8, −33.1, −43.3, −45.5, −36.4, −13.6, with significance appearing at h=2 and vanishing by h=6). A hump-shaped pattern peaking at h = 3–4 and dying at h = 6 is hard to rationalize under any information story and looks more like sampling noise. Please discuss.

**5.8 Pre-FOMC results (Tables 7–8).**
- Sample: September 1997–July 2017 is roughly 160 FOMC meetings. Regression (4) in Panel A has four regressors plus a constant, all persistent, and the reported t-statistics again rely on Newey–West. With ~160 observations and a regressor whose AR(1) is 0.92 across *monthly* observations (higher across FOMC dates), the effective degrees of freedom are far smaller than they appear.
- The central claim — "as long as the steepening indicator is accounted for in Regressions (2) and (4), β₀ is no longer statistically significant" — is fragile. Adding any persistent regressor that happens to be high when returns were high will absorb an intercept in a short sample. This is not the same as *explaining* the drift. A much more convincing demonstration would be: (i) split the sample and show the relation holds in both halves; (ii) show the STEEP–pre-FOMC relation holds after excluding 2008–09 (Lucca–Moench emphasize that the drift is not driven by the crisis, so this is a natural check); (iii) show that the drift conditional on low STEEP is economically small in *both* subsamples.
- Table 8's Sharpe ratios: SR_active = 1.085 vs SR_naive = 0.748, ΔSR = 0.34. No standard error or test of the Sharpe difference is reported (Ledoit–Wolf would be appropriate). With ~8 FOMC dates per year over 14.5 years (~118 observations), a Sharpe difference of 0.34 on an *annualized* basis is well within sampling noise. The strategy also involves no transaction costs and, more importantly, appears to require going short in the morning of some FOMC days — the paper should report the fraction of dates on which the strategy is short and what the R²_Rec = 25.9 vs R²_Exp = 12.6 split implies about whether the gains are concentrated in 2008–09.
- The overnight results (VIX and TMSP significant, STEEP not) receive a brief risk-compensation interpretation. But a negative VIX coefficient (−0.17, Panel B) means *lower* returns when uncertainty is high, which is the opposite of a risk-compensation reading. Please reconcile.

---

## 6. Do the results support the conclusions?

Partially. I would characterize the mapping as follows.

| Claim | Support |
|---|---|
| A slope-based COT indicator correlates with and leads the business cycle | Reasonably supported descriptively (Figs. 1, 3; Tables 2–3), subject to the small number of cycles |
| The indicator is not spanned by TMSP and EBP | Supported in-sample; the control set is narrow |
| Spread positions beat outright positions | Weakly supported; the encompassing tests have low power and the comparison object is not the right one |
| Speculators have **private** information | **Not established.** Superior use of public information is equally consistent with all results |
| Information reaches prices at payroll releases | Weak; five of twenty coefficients, window-sensitive, no multiple-testing correction |
| The pre-FOMC drift is **driven by** informed speculation | **Overstated.** A significant in-sample coefficient plus an absorbed intercept in ~160 observations is not a resolution of the puzzle |
| Pre-announcement drift does not imply leakage | Fair as a logical point; the empirical support is thin |

The abstract and conclusion should be rewritten to match what is actually shown. Phrases such as "the pre-FOMC stock drift is driven by informed speculation" (abstract) and "spread trades contain private information" should be softened substantially unless the additional evidence requested above is produced.

---

## 7. Alternative explanations the paper should address

1. **Risk premia, not information.** Non-commercial positions in futures are known to comove with risk appetite and with returns to carry/momentum strategies. If speculators simply load on curve steepeners as a *risk exposure* whose payoff is high in recessions, then STEEP will be high before recessions without anyone knowing anything — this is a compensated-risk story, and it also delivers positive pre-FOMC equity returns if FOMC days carry announcement premia (Savor–Wilson 2013; Ai–Bansal 2018, both cited). Distinguishing information from risk-taking is the central interpretive challenge and is not confronted.
2. **Mechanical relation to the yield curve itself.** STEEP is presumably correlated with recent *realized* slope changes (momentum/trend-following in the speculator category is well documented). If so, STEEP may be a noisy, sign-censored transformation of the lagged slope, in which case the paper is rediscovering Estrella–Hardouvelis. Table 1's low correlation with TMSP (−0.06) is reassuring for the *level* of the slope but says nothing about slope *changes*. Please report correlations of STEEP with trailing 1-, 3-, 6-month changes in the slope and in the 2s10s/ED–bond spread, and control for these.
3. **Market-microstructure/index composition drift in the COT.** See §3.1–3.2.
4. **Reverse causality / same-shock interpretation.** Speculators and forecasters may both respond to the same news with different lags. The Table 5 test is sensitive to the timing convention for when the consensus forecast is collected relative to the COT reporting date (Tuesday close, released Friday). The paper never states the alignment convention. Please specify precisely.
5. **Hedger/small-trader adding-up.** Section 2.2 reports (unreported!) that small traders' indicators predict with the opposite sign and hedgers' do not predict. This is important and should be in a table. If small traders are the counterparties, the paper's story requires that retail traders systematically lose money on curve trades over 31 years — a strong claim that deserves direct examination (e.g., realized P&L of the implied positions).

---

## 8. External validity

Three U.S. recessions, one structural monetary-policy regime break (ZLB/QE), and a single asset class. The paper acknowledges in Section 1 that unconventional policy "may have different implications for the slope" but never checks whether the results survive splitting at 2008. Given that the largest movements in Figure 1 and the largest out-of-sample gains are concentrated in 2008–09, a pre-2008 / post-2008 split is essential. Similarly, the taper-tantrum episode highlighted in Figure 3 is a case where FLAT was high — was it "right"? The paper should be explicit about hits and misses episode by episode; with three recessions, a careful narrative account of each episode is more persuasive than an aggregate R².

---

## 9. Clarity, organization, presentation

The paper is well written at the sentence level and the structure is logical. Specific issues:

- **Notation.** "3M" for the Eurodollar strip is misleading (§3.2). EXSP is used both in eq. (1) and inside the indicators; define Nt explicitly (number of weekly COT reports in the quarter?).
- **Data documentation is insufficient.** Please specify: COT report date vs. position date alignment; treatment of the reporting-threshold changes; whether ED counts aggregate across all expiries; whether the consensus-forecast survey close date precedes the COT position date in every month; exact Refinitiv series and tick-aggregation rules for the intraday returns; the release-time convention for payrolls (8:30 ET) and whether daylight-saving and pre-1997 changes are handled.
- **Units.** Table 6's β coefficients have no stated units (basis points per unit of STEEP?). Table 5's coefficients are presumably thousands of jobs — state this. Table 7's are presumably percent.
- **Table 2, Panel A reports "adj. R²" for a probit.** State whether this is McFadden pseudo-R² and whether it is adjusted.
- **Figures.** The figures are described only in captions; I cannot evaluate them from the text provided. Figure 1 should include TY, and should show both the trader-count and open-interest versions. Figure 3's shaded "easing/tightening episodes" are defined in the caption by FOMC dates — please state the source/definition.
- **Unreported results.** At least three sets of results are described but not shown: hedger and small-trader indicators (§2.2), the claim that revised-data results are "stronger" (footnote 7), and the claim of "no similar result for other key macroeconomic announcements such as GDPs and industrial productions" (p. 18). The last of these is material — if payrolls are the *only* announcement for which the result holds, out of a set of candidates that was searched, the multiple-testing problem is acute and the "king of announcements" justification is post hoc. Please report all announcements examined.
- **Typos/citations.** "Rigobon and Sack" should be Rigobón; "Bordalo, Gennaioli, Ma, and Shleifer (2018)" is listed as a working paper but was published in the *Journal of Finance* (2020) — update if revising. The Kurov et al. reference is listed as "Forthcoming"; update.

---

## 10. Summary of principal requests

**Essential:**
1. Rebuild the indicators from net *open interest* (scaled), not trader counts, and show robustness to the contract set, weighting, threshold, and smoothing-window choices.
2. Replace or supplement Newey–West inference with block-bootstrap / Hodrick / non-overlapping-frequency results; address Stambaugh bias; acknowledge the effective sample size of three recessions.
3. Distinguish "private information" from "superior processing of public information" — at minimum by controlling for a real-time public information set (claims, ISM employment, ADP, CFNAI/factor) in Tables 2, 3, and 5. Retitle/reframe if the distinction cannot be made.
4. Report pre-2008 / post-2008 splits for all main results, and report the pre-FOMC results excluding the crisis.
5. Report multiple-testing-adjusted inference in Table 6 and disclose all announcements and horizons examined.
6. Report the omitted hedger/small-trader results in a table; report the intraday-return results for all h.
7. Soften the causal language in the abstract, Section 3, and conclusion.

**Desirable:**
8. Test the policy-anticipation channel directly against FOMC policy surprises / GSS factors.
9. Provide a single coherent theoretical frame reconciling the delayed-price-adjustment, three-month-persistence, and same-day-stealth arguments.
10. Test the Sharpe-ratio difference in Table 8 formally; add transaction costs and report the short-position frequency.
11. Report an episode-by-episode narrative of indicator performance.
12. Consider a decision-theoretic (AUC or loss-function) evaluation of the recession forecasts in place of the single log-score R².

---

## 11. Closing assessment

The paper asks a good question and brings a creative new measure to bear on it. Figure 1's pattern is the kind of fact that deserves to be in the literature. But the measure as currently constructed is several steps removed from the economic object of interest ("informed spread positions"), the inference is not calibrated to a design with three recessions and a near-unit-root regressor, and the interpretive leap from predictability to *private information* to *explaining* the pre-FOMC drift is not earned. With a substantially more careful measurement section, honest inference, and a claim set scaled back to what the data support, this could become a solid contribution. I would be glad to look at a revision.