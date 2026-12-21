# Referee Report

**Manuscript:** "Treasury safety, liquidity, and money premium dynamics: Evidence from recent debt limit impasses" (Cashin, Ferris, and Klee; FEDS 2020-008)

---

## 1. Summary

The paper uses the 2011 and 2013 U.S. debt limit impasses as episodes in which the perceived safety of Treasury bills fell temporarily. It uses these episodes to study how the T-bill "money premium" co-moves with proxies for safety and liquidity, and whether Treasury market behavior conforms to the information-sensitivity-of-debt framework of Dang, Gorton and Holmström and Holmström (2015).

The data are business-daily CRSP T-bill yields and bid-ask spreads (January 2011–December 2013; 185 CUSIPs; 24,494 observations), plus several market series:

- OIS rates interpolated to bill maturity;
- 5-year U.S. and Spanish sovereign CDS;
- the FRBNY overnight GC repo rate;
- Fannie Mae and Freddie Mac discount note yields.

The empirical work proceeds in four steps:

1. **Pooled first-difference regressions (Eq. 1, Table 2).** Daily changes in bill yields are regressed on changes in OIS, CDS, and bid-ask spreads. Each factor is interacted with an impasse-window dummy.
2. **Daily decomposition (Eqs. 2–4, Figures 5–6, Appendix B).** Daily date effects during the impasses, separately for all bills and for at-risk bills, are split into "safety" and "liquidity" components using a two-step residual approach.
3. **Liquidity and safety (Table 3).** Changes in the average bid-ask spread are regressed on CDS changes, inside and outside the impasses and in "large CDS change" windows.
4. **Pooling versus separating (Table 4; Figures 7–9).** The repo and agency DN markets are used to argue that 2011 resembled a pooling equilibrium and 2013 a separating one.

The headline claims are:

- (a) safety erodes the money premium "at all times," whereas liquidity matters only during impasses;
- (b) illiquidity "kicks in" only after safety deteriorates, consistent with information sensitivity;
- (c) in 2013, unlike 2011, market participants could distinguish at-risk bills, producing greater illiquidity.

## 2. Overall assessment

The question is interesting, and the setting is attractive. Debt limit impasses are rare episodes in which the safety of the benchmark safe asset varies at high frequency. The maturity structure also creates sharp cross-sectional variation in exposure: bills maturing just after the X-date are at risk, bills maturing before it are not. Linking this setting to the information-sensitivity literature is a natural and potentially valuable contribution. The descriptive evidence on yields of at-risk bills, the repo comparison, and the DN comparison is informative. The institutional discussion, including the GAO evidence on CUSIP avoidance in 2013, is useful.

In its current form, however, the paper does not support its main conclusions. My concerns fall into five areas:

- **Inference.** Standard errors are almost certainly severely understated. Key regressors vary only at the daily level, yet observations are treated as independent across about 30 CUSIPs per day.
- **Identification and interpretation.** The core "safety at all times / liquidity only in stress" result comes from a specification in which liquidity is plausibly a *mediator* of safety, by the paper's own theory. That makes the horse-race interpretation problematic.
- **Measurement and magnitudes.** Several economic magnitudes in the text appear to be computed incorrectly.
- **Decomposition.** The decomposition is, by the authors' own admission, non-additive. Several entries in Appendix B are difficult to reconcile with the narrative.
- **Mapping to theory.** The link between the evidence and information-sensitivity theory is loose. The information at issue (which bills mature after the X-date) is public and symmetric. Several alternative mechanisms are not addressed.

I elaborate below and offer suggestions.

## 3. Major comments

### 3.1 Statistical inference

**(a) Clustering.** Eq. (1) is estimated on a CUSIP-day panel (24,494 observations), with "robust" standard errors (p. 11; Table 2 notes). The main regressors (ΔCDS, Δ Spanish–U.S. CDS, Δ average bid-ask) and their window interactions vary only by date. There are 750 dates, and the window interactions are identified off just 44 dates (22 per episode). Residuals are surely highly correlated across bills on the same day.

Heteroskedasticity-robust standard errors therefore overstate precision substantially, possibly by a factor close to the square root of the number of bills per day. At a minimum the authors should:

- cluster by date;
- preferably use two-way clustering or Driscoll–Kraay standard errors to account for serial correlation as well;
- report how many effective time-series observations identify each interaction.

Footnote 16 mentions bootstrapped standard errors but does not say what is resampled. A CUSIP-level i.i.d. bootstrap would not solve the problem.

**(b) Table 3.** The dependent variable (the daily average bid-ask spread) and the regressor (ΔCDS) are both purely time series. Yet the regression reports 24,494 observations, which suggests each daily observation is replicated across CUSIPs. If so, the effective sample is 750, and the reported standard errors are wrong by roughly a factor of √(bills per day). Please re-estimate at the daily frequency.

**(c) Table 4.** The same concern applies to the repo regression. The key comparison (2011 vs. 2013 interaction) is reportedly significant only at the 10% level even with the likely-understated standard errors. It may not survive appropriate clustering.

**(d) Significance-star notes.** The notes to Tables 2–4 state that *, **, *** denote significance at the 1, 5, and 10 percent levels. This is the reverse of the convention, and of the Appendix B notes. Please correct it.

**(e) Table 2, Column 6, line 5.** The coefficient 0.147 with standard error 0.0133 carries no stars. This is presumably a typo in either the coefficient or the standard error.

### 3.2 Benchmark rate and the definition of the money premium

The identification rests on OIS as a riskless benchmark (Sections 2 and 5.1). Several issues need attention.

**(a) The OIS coefficient is estimated, not imposed.** If the money premium is y − OIS, the natural dependent variable is Δ(y − OIS). Instead, ΔOIS enters as a regressor with an estimated coefficient of about 0.52–0.58 (Table 2, line 1), and much larger values in Columns 5–6 (1.45 and 4.18). An estimated pass-through well below one means part of the movement attributed to the money premium is absorbed by, or leaks into, the benchmark. The authors should:

- report results with the spread as the dependent variable;
- explain why a coefficient far from one is consistent with the "track each other via the expectations hypothesis" argument.

**(b) OIS at the zero lower bound.** With the fed funds rate at the ZLB, short-tenor OIS moves very little day to day. Daily changes in quadratic-spline-interpolated OIS, built from weekly and monthly tenors (p. 9), may be dominated by interpolation and quote noise. Please:

- document OIS liquidity at the relevant tenors in 2011–2013;
- show robustness to alternative interpolation methods or to using only the nearest observed tenor.

**(c) Is OIS unaffected by the impasse?** The paper asserts this without testing it. The fed funds market during this period was dominated by GSE lending. Debt limit episodes also move the TGA balance and reserves, which could affect the effective fed funds rate and expectations of it. Expectations about Fed responses, such as the treatment of at-risk Treasuries as collateral, discussed in the FOMC call cited in footnote 6, could also enter. The paper criticizes the CP benchmark for contamination. It should hold OIS to the same standard, for example by showing that OIS–fed funds or OIS–term repo basis did not move abnormally in the windows.

**(d) Erosion versus a default premium.** Near the breach dates, at-risk bill yields rose 20–50 bp above OIS (Figure 3; Table B.4), several times larger than the roughly 5 bp average OIS–bill spread. The increase is therefore not only erosion of a convenience yield; it includes a credit/delay-risk premium that makes the "money premium" negative. Conceptually, the paper should separate:

- the loss of convenience yield;
- compensation for expected loss and payment-delay risk.

Some back-of-envelope calculations would help. What expected delay probability and loss rate would rationalize the observed spreads? How much of the at-risk premium is plausibly non-default?

### 3.3 Other confounding events and quantities in the windows

The introduction states that the design holds "other factors such as the quantity of Treasury debt outstanding roughly constant" (p. 2; p. 5). Debt limit episodes systematically violate this:

- During a DISP, Treasury cuts bill auction sizes and pays down bills, shrinking bill supply. Per Greenwood–Hanson–Stein and Krishnamurthy–Vissing-Jorgensen, this should *raise* the money premium.
- Immediately after resolution, bill supply surges.

The supply channel thus works against the safety effect before the breach date and could mimic a rapid "restoration" or overshoot afterward. Footnote 18 says bills outstanding was tried as a control, but daily changes in outstanding bills are lumpy (auction settlement days) and may not capture anticipated supply. Please:

- show bill supply around the windows;
- control for it explicitly, including anticipated supply from announced auction sizes.

The windows also contain other major events:

- **2011:** The window runs to August 12. It therefore includes the S&P downgrade (August 5), the severe equity sell-off and flight to quality in early August, and the peak of the euro-area crisis. The Spanish CDS control only partially captures these.
- **2013:** The window overlaps with the government shutdown (October 1–16).

Please show robustness to:

- ending the 2011 window on August 2–4;
- controlling for VIX, equity returns, or other flight-to-quality proxies within the windows.

Footnote 18 asserts invariance, but the results should be shown, at least in an appendix.

### 3.4 The "safety at all times, liquidity only in stress" result: interpretation

The key Column 4 result in Table 2 is that the impasse interaction on CDS becomes insignificant (−0.0348, se 0.0314) once bid-ask spreads are included, while the impasse interaction on liquidity remains large. I see three problems with treating this as evidence that safety and liquidity play distinct roles.

**(a) Liquidity as a mediator.** By the authors' own theory (Sections 1 and 6), deteriorating safety *causes* illiquidity. Bid-ask spreads are then a mediator, or "bad control," for the effect of safety. Including them will mechanically absorb part of the safety effect during the impasse. The Column 4 result is therefore exactly what one would expect if safety were the *sole* primitive driver operating through liquidity. It does not show that liquidity has an independent effect, or that safety's differential effect vanishes. The paper partially acknowledges this in Section 5.2.2 ("the two effects are not separable"), but the abstract and conclusions present the horse race as a finding.

**(b) Simultaneity.** Yields, bid-ask spreads, and CDS respond contemporaneously to the same news. The regressions are conditional correlations, not causal effects. Language such as "erodes" and "effect" should be tempered, or an identification strategy offered. One possibility is to use the timing of Treasury announcements (Tables A.1–A.2) or news-index shocks (Figure 1) as instruments for safety.

**(c) Thin identifying variation.** The window interactions are identified off 44 dates, during which CDS and bid-ask spreads both trend upward and then revert. Separating the two from such short, co-trending series is fragile. Please report:

- the correlation of ΔCDS and Δbid-ask within the windows;
- variance inflation factors;
- results separately by episode.

Pooling 2011 and 2013 is questionable given the authors' own argument that the episodes differed fundamentally.

**(d) Unexplained signs outside the impasse.** Outside the impasse, the liquidity coefficient is *negative* (Table 2, line 4): wider bid-ask spreads are associated with *lower* yields, i.e., a larger money premium. The text describes this only as a "very small" effect. Table 3, line 1 likewise shows CDS increases associated with *narrower* bid-ask spreads outside impasses. These signs may reflect flight-to-quality dynamics, but they deserve discussion. They complicate the claim that safety and liquidity move the money premium in the same direction.

### 3.5 Economic magnitudes appear miscalculated

**(a) Scaling of the bid-ask variable.** The text (p. 12) and abstract state that a one-standard-deviation increase in illiquidity raises yields by about 1.6 bp (line 8 coefficient ≈ 1.57). The regressor, however, is the daily *average* of CUSIP-normalized spreads. Table 1 gives its standard deviation as 0.31, not 1. A one-unit change is therefore roughly three standard deviations of the level.

**(b) Levels versus differences.** More importantly, the regressions are in first differences. Scaling a first-difference coefficient by the standard deviation of the *level* (9.1 bp for CDS; 106 bp for Spanish–U.S. CDS) is not meaningful. Daily CDS changes of 9 bp would be extreme. Magnitudes should be stated either:

- in terms of the standard deviation of daily changes; or
- as the cumulative implied effect over the impasse, given the observed cumulative change in each factor.

The latter is the more economically meaningful comparison.

**(c) Spanish CDS figure.** The 1.25 bp effect is attributed to Column 2 (p. 12). Column 2's coefficients (−0.0212 in the window plus −0.00279 baseline) imply roughly 2.5 bp per 106 bp. The 1.25 figure matches Column 4 instead. Please reconcile.

**(d) Line references.** On p. 12–13 the text refers to "line 7" for the liquidity effect in Column 4; the relevant row is line 8.

### 3.6 Bid-ask measure

CRSP daily Treasury bid and ask prices are, to my understanding, generally quote-based rather than transaction-based. The paper should document their source and nature. The "structural break" on March 7, 2012 (footnote 12; Table 1) is a level and variance shift that looks like a change in data source or quoting convention, not a change in market liquidity. This raises questions about what the series measures.

Several further points concern construction:

- Footnote 12 says the series is normalized by "dividing by the variance"; presumably this means the standard deviation. Please clarify.
- Normalization excludes the impasse windows, which is defensible, but should be stated in the main text.
- The CUSIP-level normalized spread reaches 25 standard deviations in 2013 (Table 1). Please check outliers and show robustness to winsorization.
- Where possible, validate against alternative liquidity measures: on-the-run/off-the-run spreads; TRACE-like or BrokerTec/eSpeed data if available for any part of the sample; price-impact measures; or bill-level trading volume and fails.

Relatedly, 5-year U.S. sovereign CDS is a problematic safety proxy for this question:

- it is thinly traded;
- it is euro-denominated, so it embeds currency/wrong-way risk (which the paper itself notes via Hui and Chung in footnote 20);
- it carries counterparty risk;
- it prices default over five years rather than the days-to-weeks payment-delay risk relevant to bills maturing just after the X-date.

The paper says 6-month CDS gives similar results (footnote 11); these should be shown. A short-horizon measure extracted from the at-risk/not-at-risk bill yield differential itself may be a cleaner safety proxy.

### 3.7 The decomposition (Section 5.2.2, Eqs. 2–4, Figures 5–6, Appendix B)

**(a) Notation.** Eq. (2) places a Δ in front of the date indicators. I infer this means the coefficients are *levels* of deviation, since differencing a single-date dummy gives +1 on t and −1 on t+1. If so, this is clever but should be explained explicitly, because readers will otherwise read ω_t as daily changes. Please write out the estimating equation and state precisely what ω_t and χ_{c,t} measure.

**(b) Overfitting in Eq. (3).** Eq. (3) lets every coefficient, including the window interactions, vary by CUSIP. Many CUSIPs are outstanding for only part of the 22-day windows. CUSIP-specific window interactions are then estimated from a handful of observations and can mechanically absorb the date effects that Eq. (4) seeks to decompose. Please report:

- how many window observations identify each CUSIP-specific coefficient;
- results from a constrained version.

The "Constrained" column in Appendix B may address this, but the columns are not defined anywhere in the text.

**(c) Puzzling Appendix B entries.** Several entries are hard to reconcile with a decomposition:

- In Table B.4 (2013 excess erosion), the "Combined" residual erosion exceeds the baseline erosion on several days (e.g., October 7: 21.23 vs. 15.03; October 9: 33.63 vs. 31.78). The factors thus explain *negative* amounts of erosion.
- In Table B.3 (2011), the "Combined" residuals are large and negative on many days.
- In Table B.1, the "All Safety" residual on July 18 (1.30) far exceeds the insignificant baseline (−0.22).
- The text acknowledges that the components "are not additive when estimated together" and that on the peak day "safety does not add any explanatory power."

Together these undermine the bar charts in Figures 5–6, which present additive shares. The figures should either present a decomposition that adds up by construction (e.g., a single regression with both factors and an orthogonalization order, with sensitivity to that order) or be reframed.

**(d) Standard errors in the second stage.** The decomposition is a generated-regressor exercise. Standard errors on ω̃_t and χ̃_{c,t} and on the safety/liquidity components do not account for first-stage estimation. The date-clustering issue in 3.1 applies as well.

**(e) Coverage.** Figure 5 for 2013 starts on September 25, but Table B.2 starts on October 7. Please align them.

### 3.8 Mapping to information-sensitivity theory

This is the paper's most ambitious claim and needs a much tighter link between theory and test.

**(a) Public versus private information.** In Dang–Gorton–Holmström, information sensitivity arises when default risk makes it worthwhile to produce *private* information about the backing collateral, creating adverse selection. In the debt limit setting, the payoff-relevant attribute of a bill (whether it matures after the projected X-date) is public and costless to observe. What changed in 2013, per GAO and the text, is the *contracting and operational technology* to exclude specific CUSIPs as collateral, along with investor willingness to do so. That is a change in collateral eligibility, not in the information structure in the DGH sense.

The authors should either:

- articulate precisely what is asymmetric and who is informed; or
- reframe the 2011/2013 contrast as a change in collateral segregation or "tradability."

The statement that in 2011 participants "were not able to make such distinctions" (p. 17) needs institutional documentation. For example: what did tri-party reform change between 2011 and 2013, and when could cash lenders exclude CUSIPs?

**(b) Alternative mechanisms for wider bid-ask spreads.** Possible channels include:

- dealer inventory risk and balance-sheet costs from holding a security that might not pay on time;
- operational uncertainty about Fedwire handling of delayed principal;
- money fund rule 2a-7 and eligibility constraints;
- investment mandates and ratings-watch triggers (Tables A.1–A.2 show Moody's/S&P/Fitch actions within the windows);
- uncertainty about Fed collateral treatment.

These would all generate nonlinear illiquidity without an adverse-selection mechanism. The paper should discuss how its evidence discriminates among them. Cross-sectional predictions would be most informative: for example, whether bid-ask widening is concentrated in at-risk CUSIPs, and whether not-at-risk bills became *more* liquid.

**(c) The threshold test in Table 3.** The finding that large CDS moves outside impasses do not affect liquidity (Column 3) is honestly reported. However, it cuts against the threshold interpretation: what matters is the impasse, not the size of the safety shock. The authors' explanation, that impasse shocks are "plausibly exogenous" (p. 17), is not a reason for illiquidity to respond to them and not to other shocks. A more direct threshold test would estimate the bid-ask response as a function of the *level* of CDS or of the at-risk bill spread, for example with a spline or threshold regression. It would also exploit cross-sectional variation in proximity to the X-date.

**(d) The DN evidence (Section 6.3) is internally inconsistent.**

- *Is DN default risk the same as bills'?* The text says DNs "share similar safety attributes" with bills, yet are "not at risk of a delayed principal payment," which is precisely the safety risk the impasse creates.
- *Is DN movement a safety proxy?* Footnote 27 says DN movements identify the safety component. Yet the main text says DNs share safety but not liquidity risk, which would make DN movements a measure of the liquidity-free component. Please clarify which it is.
- *Is GSE debt really insulated?* Given the Treasury's backstop of the GSEs under the conservatorship agreements, it is not obvious that GSE debt was insulated from a Treasury payment disruption.
- *Do DNs move less than bills?* Table B.5 shows DN average deviations *exceeding* bill deviations on several days (e.g., October 9–11, 2013; August 2–3, 2011). This contradicts the statement that DNs moved "to a lesser extent."
- *Is zero co-movement evidence of substitution?* Substitution into DNs would predict a *negative* excess DN yield (Figure 9). The absence of positive co-movement in 2013 is also consistent with no relationship at all.

DN issuance changes during the windows should also be controlled for.

**(e) Repo evidence (Section 6.2; Table 4; Figure 7).** GC repo rates in these windows were also driven by:

- TGA swings;
- bill paydowns that reduced collateral supply;
- month- and quarter-end effects (October 1, 2013, quarter-start; the 2011 window spans month-end);
- the shutdown.

A cleaner test would compare repo rates on collateral pools that do and do not include at-risk bills, if available. Failing that, the authors could use securities lending and specials data on at-risk CUSIPs, which footnote 23 alludes to but does not show. The footnote 23 evidence on specials volumes is potentially quite informative and should be presented in the paper.

### 3.9 External validity and additional episodes

The analysis rests on two episodes. Appendix A notes that operational features changed for the 2015 and 2017 episodes so that participants could better identify at-risk securities. That is a direct out-of-sample prediction of the pooling/separating hypothesis, and these episodes should be analyzed rather than set aside. Later episodes, which have since occurred and in which at-risk bill premia and CDS moved markedly, would substantially strengthen the paper if incorporated.

The ZLB setting also matters. Per Nagel (2016), the liquidity premium on near-money assets is small when rates are near zero. The magnitudes and the relative roles of safety and liquidity may differ when rates are positive. This should be discussed as a limit on generalizing the findings.

## 4. Minor comments

1. **Abstract and introduction.** The claim that "a one standard deviation decline in either the safety or liquidity … is associated with a roughly 1 basis point reduction" should be revisited in light of 3.5.
2. **Equation (5).** Ω_{c,t} enters in levels, whereas Eq. (1) uses ΔΩ. Footnote 26 says Ω also includes month- and quarter-end dummies. Please write the equation correctly.
3. **Terminology in Table 2.** The title "Constrained first stage regression" is confusing because there is no IV. Consider "pooled factor regressions."
4. **Appendix B columns.** "Baseline," "Constrained," "Liquidity," "US Safety," "All Safety," and "Combined" are not defined. The identical constants and R² across Tables B.1–B.4 suggest a single pooled regression; please state this.
5. **"Red indicates peak."** The notes to Tables B.5–B.6 refer to red highlighting, which does not survive in typical formats. Use bold or a footnote instead.
6. **Window asymmetry.** The windows run about three weeks before and one week after the breach date. Please justify this choice and show sensitivity to alternative windows.
7. **Cash management bills.** Footnote 10 excludes CMBs and notes that one CMB "cleared at a very low price." Excluding this bill on outcome-based grounds should be justified ex ante; reporting results with it included would be reassuring.
8. **Footnote 6.** The prioritization information was released years later. Whether markets *expected* prioritization at the time matters for interpreting the safety proxy, so some discussion of contemporaneous market beliefs would help. The cited URL is the 2011 conference call itself, so the footnote text should be clarified.
9. **Summary statistics.** Please add the standard deviations of the first-differenced variables, which are what enter the regressions.
10. **Section 2 contribution claim.** The claim to be "the first" to provide evidence on information sensitivity of T-bills should be softened or carefully qualified, especially given 3.8(a).
11. **Typos.** "foriegn" (fn. 18); "persue" (fn. 23); "soverign" (fn. 20); "Treasusy" (Table 1); "attribute to" should be "attributable to" (p. 14); "structure break" (fn. 12).
12. **Unused reference.** Johnson (1967) is cited only in the appendix; please confirm the reference list matches the in-text citations.

## 5. Recommendation

The setting is promising and the descriptive patterns are of genuine interest to researchers and policymakers. As currently executed, however, the inference is unreliable, several magnitudes are misstated, the decomposition does not deliver interpretable shares, and the link to information-sensitivity theory is asserted rather than tested.

I recommend **major revision**. A revised version would need to:

- (i) re-estimate all panel regressions with date-clustered or Driscoll–Kraay standard errors, and estimate time-series regressions at their native frequency;
- (ii) use the bill–OIS spread directly and validate the OIS benchmark;
- (iii) control for bill supply and other window events;
- (iv) recast the safety/liquidity horse race in light of the mediator problem;
- (v) exploit the cross-section of at-risk versus not-at-risk bills more directly;
- (vi) sharpen the theoretical mapping, ideally by testing the pooling/separating prediction on additional episodes.

With these changes, the paper could make a useful contribution to the literatures on safe assets and on the information sensitivity of debt.