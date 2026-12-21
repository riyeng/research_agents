# Referee Report

**Manuscript:** "Information in Yield Spread Trades" (Yang-Ho Park, FEDS 2019-025)

---

## 1. Summary of the paper

The paper asks whether the relative positioning of speculators across bond futures of different maturities carries information about the macroeconomy and asset prices.

**Data and measures.** The paper uses CFTC legacy (futures-only) Commitments of Traders data for July 1986–July 2017. It defines the "excess net number of speculators" in Eurodollar (ED), 10-year (TY) and 30-year (US) Treasury futures as each contract's net number of non-commercial traders minus the cross-contract average (eq. 1). From this it builds two indicators, each a quarterly moving average of a binary variable (eqs. 2–3):

- **STEEP:** the ED excess is positive and the US excess is negative.
- **FLAT:** the reverse configuration.

**Main findings.**

1. **Recessions and payrolls.** STEEP (FLAT) predicts a higher (lower) probability of NBER recessions and lower (higher) first-release payroll growth. This holds in sample (Table 2) and out of sample beyond term spreads and the excess bond premium (Table 3).
2. **Outright positions.** The spreading indicator forecast-encompasses outright speculator positions in eight futures markets (Table 4).
3. **Payroll surprises and announcement returns.** STEEP predicts negative payroll surprises relative to consensus forecasts (Table 5). It also predicts returns on short-rate futures and on GBP and CHF futures in narrow windows around payroll releases three months ahead (Table 6).
4. **Pre-FOMC drift.** STEEP predicts the S&P 500 futures return from 9:30 a.m. to 15 minutes before scheduled FOMC announcements, but not the preceding overnight return (Table 7). With STEEP included, the regression constant becomes insignificant. Out of sample, STEEP yields an R² of 16.8% and a timing strategy with a Sharpe ratio 0.34 higher than always buying (Table 8).

**Interpretation and contribution claimed.**

- Speculators hold private or superior information about payrolls.
- This information explains announcement returns and the pre-FOMC drift via a "policy anticipation" channel.
- Pre-announcement drifts therefore need not reflect leakage (Section 3.3).

The contribution is positioned relative to three literatures: announcement premia and pre-announcement drift, biases in professional forecasts, and financial-market business-cycle indicators.

---

## 2. Overall assessment

The question is interesting. Positions data are an underused source of information about macroeconomic expectations. The stylized fact in Figure 1, that speculators are relatively long the front end and short the long end around recessions, is striking and worth documenting. The paper is concise and the empirical exercises are clearly motivated. Using first-release payroll vintages (Section 2.2) and reporting out-of-sample evidence are commendable.

However, the paper's central interpretive claims run well ahead of what the evidence can establish:

- that speculators possess *private* information;
- that this information is incorporated into stock prices through *informed trading on FOMC mornings*;
- that the pre-FOMC drift is thereby explained, and that this speaks against leakage.

I see four core problems:

1. **Measurement.** The indicator does not measure spread trades. It is built from trader *counts*, not positions, and is not linked to individual trader portfolios.
2. **Effective sample size.** The effective number of independent episodes is very small: three recessions, roughly four easing cycles, and a highly persistent indicator. Most results could plausibly reflect STEEP acting as a proxy for the easing/recession regime.
3. **Public data.** The indicator is constructed from a publicly released report. Predictability of consensus errors and announcement-window returns is therefore an anomaly with respect to public information, not evidence of private information.
4. **Untested mechanism.** The proposed pre-FOMC mechanism is not tested, and several natural alternatives (state-dependent risk premia, trend/carry positioning, regime-dependent forecast biases) are not ruled out.

I view the paper as containing a potentially publishable set of facts, but it requires substantial reframing and additional analysis. My recommendation is **major revision**.

---

## 3. Major comments

### 3.1 The indicator does not measure spread trading

The title, motivation (Section 1, including the margin-credit example on p. 7) and interpretation all rest on the idea that speculators execute *spread trades*. The constructed variable does not capture this, for four reasons.

**Counts versus positions.**
- The measure uses the *net number of traders* (long traders minus short traders), not net positions or open interest.
- A single large fund with a large position counts the same as a small account with one contract.
- Trader counts are not subject to the zero-net-supply logic the paper invokes later (p. 14, "small players appear to have met the net demand"). That discussion is not coherent for counts.

**No linkage across contracts.**
- Nothing links the long-ED traders to the short-US traders. The indicator equals one whenever ED speculators are relatively bullish and US speculators relatively bearish. This could arise entirely from two disjoint sets of traders with outright views.
- The legacy COT "spreading" category for non-commercials refers to offsetting positions *within* a contract (e.g., calendar spreads). It does not measure inter-contract spreads.
- At minimum, the paper should acknowledge this. Ideally it should describe the indicator as "relative positioning across the curve" rather than "spread trades."

**Scale effects in eq. (1).**
- Subtracting an equally weighted cross-contract average of trader counts mixes markets of very different size and participation. Participation in ED, TY and US has also trended differently over three decades.
- The sign of EXSP^3M is thus heavily influenced by the relative number of participants in each market, not just by their direction.
- Please report robustness to:
  - normalizing net positions by open interest (or by the number of reportable traders) in each contract;
  - using duration- or DV01-weighted net positions;
  - a continuous measure, e.g., the standardized difference EXSP^3M − EXSP^30Y, rather than the sign-based binary.

**Ambiguity about Figure 1.**
- The introduction (p. 3) says Figure 1 shows the excess net number "with the average net number of speculators removed." This could mean a time-series average, whereas eq. (1) uses a cross-sectional average.
- Please clarify, and plot the raw net numbers (and net positions) per contract so readers can see what drives the pattern.

**Other measurement points.**
- ED futures span many contract months out to ten years, and COT aggregates them. The ED leg is therefore not purely a short-rate bet.
- TY enters the average in eq. (1) but not the indicator. Please explain why, and show results with a TY-based alternative.
- The CFTC changed reporting frequency in the early part of the sample; the paper's reference to a varying N_t hints at this. Please document the observation frequency over time and the Tuesday-position / Friday-release lag, and confirm that all forecasts use only information released by t.

### 3.2 Specification choices and researcher degrees of freedom

The indicator involves several discrete choices:

- the binary sign condition;
- the quarterly moving-average window;
- the choice of ED and US (rather than TY);
- non-commercial traders only;
- the forecasting horizons reported;
- h = 3 in Table 6.

None is justified empirically or theoretically. Given the small effective sample (see 3.3), the paper should show results across a grid of reasonable alternatives (windows of 1, 2, 3 and 6 months; continuous versus binary; alternative contract pairs). This would reassure readers that the findings are not the product of specification search.

Table 6 in particular reports a single horizon (h = 3) across 10 contracts × 2 windows × 2 indicators. The paper also mentions unreported null results for GDP and industrial production announcements (p. 18). Please:

- report all horizons;
- report the other announcements;
- address multiple-testing concerns, e.g., with a joint test across contracts or Romano–Wolf-type adjustments.

### 3.3 Small number of independent episodes; persistence; inference

STEEP and FLAT have AR(1) coefficients of 0.92–0.93 (Table 1) at what appears to be monthly frequency. Both are built as overlapping quarterly averages.

**Recession forecasts.**
- The sample contains three recessions.
- The initial estimation window for the out-of-sample probit (July 1986–December 1999) contains only one, 1990–91.
- The evaluation window contains two, roughly 27 recession months.
- R²_Rec and R²_Exp in Table 3 are therefore driven by a handful of episodes.

**Pre-FOMC tests.**
- The full sample has roughly 160 scheduled meetings; the out-of-sample window, about 115.
- The recession sub-sample (R²_Rec = 25.9% in Table 8) contains roughly a dozen meetings.

**Requested changes.**
- Report the number of observations in every table.
- For the predictive regressions with persistent regressors and overlapping horizons, report:
  - Hodrick (1992)-type or reverse-regression standard errors;
  - small-sample bias-adjusted inference (e.g., Stambaugh bias corrections or a block bootstrap preserving persistence).
- Report a leave-one-episode-out analysis, dropping each recession or easing cycle in turn. This would be highly informative.

**Test choice.**
- The McCracken (2007) test is designed for MSE comparisons of nested *linear* models. Its validity for log-score comparisons of nested probit models (Panel A of Table 3) needs justification, or a more appropriate test should be used.
- The "Statistic" column in Table 3 should be defined.

### 3.4 STEEP as a proxy for the monetary-policy/business-cycle regime

Figure 3 and the accompanying text make clear that STEEP is "on" during easing cycles and FLAT during tightening cycles. Section 2.1 also notes that speculators maintain steepening positions well into recoveries. This raises a first-order alternative interpretation throughout the paper: **STEEP is a regime indicator (easing / downturn), not a measure of private information.** The paper needs to address this alternative head-on.

**(a) Trend-following and carry.** A large share of speculative futures positioning reflects trend-following (CTA/managed futures) and carry/roll-down strategies.

- When the Fed eases, front-end futures rally. Trend-followers go long ED and, if long yields rise or lag, possibly short the long end.
- Once the curve is steep, being long front-end futures earns roll-down.
- Either mechanism generates positioning that is (i) concentrated in easing periods, (ii) persistent into recoveries, consistent with negative R²_Exp in Table 3, and (iii) reactive to public price signals.

The paper should control for:
- recent changes in the 3-month rate, the 10-year yield and the slope (e.g., past 3- and 12-month changes);
- time-series momentum signals in ED and US futures;
- a measure of carry/roll-down.

It should then show whether STEEP retains predictive content.

**(b) Market-implied policy expectations.** The control set (TMSP, EBP, real FFR) omits the most obvious competitor: market-implied policy expectations. Please add expected changes in the policy rate over the next 3–12 months implied by fed funds/ED futures (or OIS), and recent realized policy changes. If STEEP merely tracks the easing cycle already priced in the yield curve, its incremental content should shrink substantially.

**(c) Regime-dependent forecast errors (Table 5).** Consensus forecast errors are known to be serially correlated and regime-dependent; the paper's own cited literature on information rigidities (Coibion and Gorodnichenko) implies this. Forecasters tend to over-predict during downturns. A regime indicator would then "predict" negative surprises even with no private information. In Table 5, please control for:

- lagged forecast errors;
- recent payroll revisions;
- a recession or easing dummy;
- recent changes in market-implied rate expectations.

### 3.5 "Private information" versus predictability from public data

The COT report is published weekly. STEEP is therefore public information at the time it is used as a predictor. This has two implications.

**What the paper can and cannot claim.**
- Showing that STEEP predicts consensus forecast errors (Table 5) or announcement-window returns three months ahead (Table 6) does not show that speculators possess *private* information.
- It shows that a publicly observable variable predicts forecast errors and returns. That is a forecast-efficiency and market-efficiency anomaly in its own right, and it is more puzzling than the paper acknowledges.

**The Kyle (1985/1989) discussion (pp. 17–18).** The paper invokes this framework to explain why information is not fully incorporated into prices. But in Kyle-type models the issue is inference from anonymous order flow. Here, the aggregate positions are published by the regulator. The argument based on imperfect competition and limited capital needs to explain why the public signal is not arbitraged. Persistent profitability from a public signal points at least as naturally toward a risk-premium interpretation.

**Inconsistent language.** The paper alternates between "private information" (Abstract; Section 2.4 title; Conclusion) and a "superior ability to process/form macroeconomic expectations" (Sections 2.4 and 3.3). These are distinct claims with different implications. Please choose and defend one.

**Endogeneity is not addressed.** The comparison with professional forecasters in Section 2.4 is offered as a way to reduce the concern that speculators simply react to financial-market data. It does not do so. Forecasters may simply underweight financial information, in which case speculators reacting to public market data would still "beat" consensus. A more convincing design would show either:

- that the *change* in speculators' positioning predicts payroll surprises after controlling for contemporaneous and lagged market data; or
- that positioning shifts *before* the corresponding price moves (lead-lag analysis at weekly frequency).

### 3.6 The pre-FOMC drift: interpretation and mechanism

This section produces the paper's most headline-worthy claims. It is also where the gap between evidence and interpretation is largest.

**(a) The insignificant intercept does not show the drift is "explained."** STEEP lies in [0, 1] with mean 0.40 (Table 1) and enters with a positive coefficient. Mechanically, the intercept then measures the expected same-day return when STEEP = 0. Regression (2) in Table 7 shows that the drift is concentrated in high-STEEP periods and near zero when STEEP = 0. That is a useful finding about *when* the drift occurs. It is not by itself evidence about *why*. Moreover:

- in Regression (4) the STEEP coefficient falls from 0.44 to 0.28 once EBP is included;
- EBP itself is a strong predictor of the same-day return;
- EBP is a credit-risk-premium measure, which points toward a time-varying risk-premium interpretation.

**(b) The informed-trading mechanism is not tested.**
- The predictor is a bond-futures positioning variable measured roughly 45 days earlier (p. 21).
- There is no evidence that speculators (or anyone informed) trade S&P 500 futures on FOMC mornings.
- If the information is known 45 days in advance and visible in a public report, it is unclear why it would be impounded only between 9:30 a.m. and 2:00 p.m. on the announcement day.
- The appeal to Foster and Viswanathan (1994) is not convincing as stated. That model concerns gradual incorporation of long-lived information into the traded asset by strategically interacting insiders. It does not deliver a prediction that bond-related information is impounded into equities during a specific few-hour window weeks later. A more careful argument, or a simple model, is needed.

**(c) Direct tests of the "policy anticipation" channel.** If speculators anticipate easing, then:

- STEEP should predict the *monetary policy surprise* at the subsequent FOMC (e.g., Kuttner-type surprises from fed funds futures) and the actual policy decision;
- the pre-FOMC same-day return should be related to the subsequent surprise when STEEP is high.

Conversely, if anticipated easing is already priced in fed funds futures, it is unclear why it would generate a stock drift on the morning of the meeting rather than when the expectation forms. Please run these tests.

**(d) Placebo tests.** The paper argues that same-day trading is attractive because intraday positions require little margin (pp. 20–21). That logic applies to every trading day. Please test whether STEEP predicts:

- 9:30 a.m.–2:00 p.m. returns on non-FOMC days;
- returns on the day before the FOMC;
- returns on days of other major announcements.

If STEEP predicts intraday equity returns generally during easing regimes, the FOMC-specific interpretation fails.

**(e) Risk-based alternative.** Lucca and Moench, and Cieslak, Morse and Vissing-Jorgensen, document state dependence in FOMC-related returns. The paper should discuss how its findings relate to these, and in particular whether STEEP simply identifies the high-uncertainty/easing states in which announcement-related premia are known to be larger. Controlling for pre-meeting implied volatility of rates (e.g., swaption or Treasury option implied volatility) and for the market-implied probability of a cut would help.

**(f) Sample details.**
- Please document the treatment of unscheduled meetings.
- Document changes in announcement timing over 1997–2017, including the 2011–2012 press-conference meetings with earlier release times. Show that the "15 minutes before" window is constructed meeting by meeting.
- Report results excluding 2008–2009, given the small number of recession meetings.

### 3.7 Out-of-sample design and economic significance (Table 8)

- **Estimation scheme.** Section 3.2 states the models are estimated "based on a rolling window," while Section 2 uses recursive estimation. Please clarify the window length and justify the choice. The initial window (September 1997–December 2002) contains only about 40 meetings.
- **Magnitude.** An out-of-sample R² of 16.8% for a roughly 4.5-hour equity return is extraordinarily large by the standards of the return-predictability literature, which the paper itself cites (Goyal and Welch 2008). Please show the time series of cumulative squared-error differences, so readers can see which meetings drive the result.
- **Sharpe ratios.**
  - Explain how annualized Sharpe ratios are computed with roughly eight observations per year.
  - Account for transaction costs.
  - Provide a formal test of the Sharpe ratio difference (e.g., Ledoit–Wolf). With about 115 out-of-sample observations, a difference of 0.34 may well be statistically indistinguishable from zero.
  - Note that the active strategy for the overnight return underperforms the naive one (ΔSR = −0.32). This deserves comment rather than the single sentence it currently receives.

### 3.8 Policy implication (Section 3.3)

The argument that predictability by a variable observed months earlier argues against leakage is not logically compelling. Leakage, or informal communication of the kind discussed by Cieslak, Morse and Vissing-Jorgensen, could itself be state-dependent, for instance more prevalent or more consequential during easing cycles. STEEP would then predict the drift even if leakage were the underlying cause.

To speak to this debate, the paper would need to show that STEEP's predictive power is unrelated to the measures used by the leakage literature (e.g., pre-announcement order imbalances aligned with the subsequent surprise). Given the current evidence, I recommend substantially softening this section.

---

## 4. Additional comments on specific results

1. **Table 2, Panel A.** "adj. R²" is reported for probit regressions. Please report a pseudo-R² (and define it). Note that FLAT is insignificant at 12 months; the text should acknowledge this.
2. **Table 3.**
   - The average coefficient β is reported without any measure of dispersion; please show the recursive coefficient path, which would also reveal stability.
   - R²_Exp for STEEP in recession forecasting is strongly negative (−25 to −32). The claim that "the benefit of correctly detecting recessions outweighs the cost" depends on the loss function. A ROC/AUC or Brier-score comparison would be informative.
3. **Table 4.**
   - The encompassing tests compare STEEP with *outright net trader counts* in other markets, so they inherit the measurement issues above.
   - λ > 1 in several cases; please explain how this is interpreted given the convex-combination framing in eq. (8).
   - The rejection of H_λ=1 for WTI is interesting and could be discussed.
4. **Table 5.**
   - Units should be stated (presumably thousands of jobs).
   - The consensus source switches from Action Economics to Bloomberg in 1996/97; please show robustness to a source dummy or to the Bloomberg-only period.
   - Clarify the timing: the consensus for month t+h is formed shortly before release, while STEEP is measured at t.
   - The h = 6 STEEP coefficient is insignificant; FLAT is significant only at h ≥ 4. Some discussion of why the horizon profiles differ would help.
5. **Table 6.**
   - Return units are not given (basis points? percent?), nor the sample period or number of payroll releases.
   - Adjusted R²s are 0.3–3%; please comment on economic magnitude.
   - The pattern across currencies (GBP and CHF significant, JPY not; EUR excluded) needs explanation or at least an acknowledgment that it may be fragile.
6. **"Who takes the other side" (p. 14).** The unreported results on small traders and hedgers should be reported, at least in an appendix. As noted, the zero-net-supply argument does not apply to trader counts.
7. **Unsupported assertion (p. 7).** "Other factors generally have less of an influence on the slope of the yield curve than expectations on economic activities" is asserted without support. Please provide evidence or remove it.
8. **Disaggregated/TFF data.** CFTC Traders in Financial Futures data, available from 2006, separate leveraged funds, asset managers and dealers. Showing that the results come from leveraged funds, the group most plausibly "informed," would considerably strengthen the paper, at least for the 2006–2017 subsample, which includes the Great Recession.
9. **Zero lower bound.** Please check robustness excluding the ZLB period, when front-end ED contracts were pinned and the information content of front-end positioning may differ.
10. **NBER dates.** These are announced with long lags. This is standard in recession-probit work, but the paper should state it, given its emphasis on real-time information.

---

## 5. Relationship to the literature

The paper's positioning relative to the announcement-premium and forecast-bias literatures is reasonable. Three connections are missing.

- **Futures positions and returns.** The literature using COT data to study risk premia and hedging pressure (e.g., Bessembinder 1992; de Roon, Nijman and Veld 2000) is directly relevant. It is relevant both as precedent and because it offers a risk-based interpretation of position–return relationships.
- **Trend-following.** Work on time-series momentum that uses COT positioning (e.g., Moskowitz, Ooi and Pedersen 2012) is relevant to the trend-following alternative in 3.4(a).
- **Predictable short-rate forecast errors.** Work showing that forecast errors about short rates are predictable and concentrated in easing cycles (e.g., Cieslak 2018, RFS) is directly relevant to Section 2.4 and to the "policy anticipation" story.

The contribution claimed to the forecast-bias literature (p. 5), "forecast biases can arise from forecasters' limited capacity … relative to some sophisticated investors," is not established. As noted, the evidence is equally consistent with forecasters underweighting public market information.

---

## 6. Presentation

- **Reframing.** Throughout, describe the measure as relative positioning across maturities rather than "spread trades," unless trader-level linkage can be established.
- **Missing reporting.** Report sample sizes, units and the frequency of the dependent variable in every table.
- **Table 7.** Columns appear misaligned in the extracted version; in Panel A, Regression (3), the STEEP cell is empty but the entries shift. Please check the layout.
- **Equation numbering.** Equations in Tables 5 and 6 are renumbered (13) and (14) but duplicate eqs. (9) and (10).
- **Terminology.** Use "excess bond premium" (Gilchrist–Zakrajšek terminology) rather than "bond excess premiums," and "personal consumption expenditures" rather than "personal consumer expenditures." Define how core PCE inflation enters the real FFR (year-over-year?).
- **Margin example (p. 7).** This is helpful but is not connected to any empirical test. Consider testing whether the predictive power varies with margin requirements or funding conditions, which would give the "leverage" motivation empirical content.
- **Figure 2.** Please state the sign convention of the slope factor.

---

## 7. Conclusion

The paper documents an intriguing association between speculators' relative positioning across the Treasury curve and the business cycle. Its finding that this positioning predicts consensus payroll errors, announcement-window returns, and the pre-FOMC same-day drift is potentially important. At present, however:

- the measure does not capture what the paper says it captures;
- inference rests on very few independent episodes;
- the key interpretations (private information, informed FOMC-morning trading, absence of leakage) are not distinguished from simpler alternatives, notably regime proxying, trend/carry positioning and state-dependent risk premia.

The most valuable revisions would be:

1. position-based, normalized and trader-type-specific measures;
2. controls for market-implied policy expectations and recent price trends;
3. a direct test of whether STEEP predicts FOMC policy surprises;
4. placebo tests on non-FOMC days;
5. inference robust to persistence and to episode exclusion.

If the results survive these checks, the paper would make a solid contribution. If they do not, a more modest framing as evidence that publicly observable positioning is a regime indicator with information beyond standard financial predictors would still be of interest.