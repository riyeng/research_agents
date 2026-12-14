# Referee Report

**Manuscript:** "The Power of Narratives in Economic Forecasts" (FEDS 2020-001)
**Authors:** Steven A. Sharpe, Nitish R. Sinha, Christopher A. Hollrah

---

## 1. Summary

The paper asks whether the *narrative* text accompanying a quantitative macroeconomic forecast contains information beyond the point forecast itself. The authors construct a dictionary-based sentiment index ("Tonality") from the Summary and Outlook section of Federal Reserve Board Greenbooks (1970–2009), using a Harvard-IV-derived word list pruned of economics-specific false signals and weighted by a rolling-window tf-idf scheme. Tonality is decomposed into a smoothed "Trend Tonality" (EWMA) and a residual "Tonality Shock."

Main findings:

1. Tonality correlates strongly with contemporaneous Greenbook point forecasts — positively with GDP growth, negatively with unemployment and (pre-1991) inflation (Tables 1–3). A Bai–Perron test locates a structural break in October 1991, after which the inflation coefficient flips sign.
2. In forecast-efficiency regressions (Tables 4–5), Trend Tonality predicts Greenbook forecast errors for GDP growth and unemployment at 2- and 4-quarter horizons; the signal for inflation is weak and sign-unstable (Table 6).
3. Controlling for forecast revisions and recent stock returns does not eliminate Tonality's power (Table 7), so "sticky point forecasts" (Nordhaus 1987; Coibion–Gorodnichenko 2015) is rejected as the main mechanism.
4. Quantile regressions (Tables 8a, 8b) show the predictive content concentrated in the "bad news" tail, consistent with point forecasts being modal rather than mean forecasts.
5. Tonality also predicts Blue Chip consensus forecast errors for GDP, unemployment (Table 9), and the federal funds rate (Table 11), and predicts positive excess S&P 500 returns at 3-, 6-, and 12-month horizons (Table 12), again with the strongest effects in the lower return quantiles (Table 13).
6. Greenbook Tonality is transmitted into FOMC minutes (correlation 0.50; 0.74 in trend) but not into FOMC statements (0.04).

---

## 2. Overall Assessment

This is a genuinely interesting and well-motivated paper on a question that has been almost entirely neglected: essentially the whole forecast-evaluation literature discards the prose in which point forecasts are embedded. The Greenbook is an unusually well-suited laboratory (long series, high stakes, matched quantitative forecasts, and — importantly — the text was *not* public in real time, which sharpens the interpretation of the asset-pricing results). The central empirical facts are interesting and the paper is, on the whole, carefully executed and honestly reported.

My concerns are not primarily about whether the correlations exist, but about (i) how much of the result is an artifact of Trend Tonality being a smoothed, slow-moving, procyclical business-cycle indicator that is largely redundant with a broad class of standard predictors, and (ii) the reliability of inference given a small effective sample, overlapping observations, extreme business-cycle dependence, and an ex-post-selected sample split. The stock-return section, in particular, is currently the weakest part of the paper relative to the standards of the literature it invokes. I believe these are addressable, and a revision could make this a strong publication in a good general-interest or macro-forecasting journal.

---

## 3. Importance and Originality

**Strengths.** The research question is original and important. The paper's most valuable conceptual contribution — more valuable, in my view, than any single regression — is the reframing in Section IV.B: if institutional point forecasts are *modal*, then the narrative may be where the second and higher moments of the predictive distribution live. This connects naturally to the growth-at-risk literature and to the recent interest in conditional density forecasting, and the quantile evidence in Tables 8a/8b and 13 is reasonably supportive. The finding that Tonality's power is concentrated in the bad tail is the paper's most novel result and deserves to be more central than it currently is.

The "Tonality predicts private forecast errors too" result (Table 9) is an important robustness step: it addresses the natural objection that Greenbook text and Greenbook numbers are jointly produced by the same staff with some internal division of labor.

**Concerns.** The paper is somewhat under-theorized relative to its ambition. There is no model, even informal, of *why* a forecaster would place tail information in prose rather than in the number. Section IV.B asserts modality but does not rationalize it. Candidate stories worth articulating: institutional reputational costs of forecasting a recession in the central projection; a communication technology in which the FOMC audience is assumed to read both; loss functions that are not quadratic. Relatedly, the Greenbook *does* contain alternative simulations and, in later years, explicit risk discussion — the authors should address why the modal-forecast interpretation is the right one rather than, say, "the text summarizes the alternative scenarios."

---

## 4. Relationship to the Literature

The literature discussion (pp. 6–8) is broad and appropriate, and the positioning relative to Tetlock (2007), Loughran–McDonald (2011), Baker–Bloom–Davis (2016), Shapiro–Sudhof–Wilson (2017), Hansen–McMahon, Carvalho–Hsu–Nechio, and Jones–Sinclair–Stekler (2019) is fair. The distinction the authors draw — measuring *forecasters'* narratives rather than media narratives — is a real one.

Three gaps:

1. **The information-rigidity literature is used only as a null to be rejected.** Coibion–Gorodnichenko (2015) and Dovern et al. (2015) appear on pp. 4–5 and then only in the single "Staff Revision" control in Table 7. But the sticky-information hypothesis has much richer implications: e.g., if the text is a noisy signal of the forecaster's *full* information set, Tonality should predict *future revisions* to the point forecast, not just realizations. That test is cheap and would be highly informative. The current rejection of stickiness rests on a single, imprecisely estimated control.
2. **The "Fed information advantage" literature.** Footnote 15 acknowledges that Greenbook Tonality predicting Blue Chip errors does not establish an informational advantage. This caveat is right but too quickly dismissed; Romer–Romer (2000) and Nakamura–Steinsson (2018) are exactly the frame in which many readers will interpret Table 9, and the paper should say more clearly what can and cannot be concluded.
3. **Growth-at-risk / downside-risk literature.** Given that the paper's headline mechanism is asymmetric tail information, engagement with the (contemporaneous) literature on quantile forecasting of GDP and downside risk measurement is needed.

---

## 5. Measurement and Data

**Strengths.** The wordlist construction is sensible and transparent (Appendix A lists all 333 words). The robustness checks in footnotes 5, 6, and the tf-idf window discussion (p. 11) are appropriate and reassuring: a 98% correlation with a negation-adjusted measure and >95% with a full-sample tf-idf. Appendix B is unusually thorough on the construction of realized values, vintages, and Blue Chip/Greenbook date alignment; the use of Philadelphia Fed real-time vintages and the conservative rule of matching each Greenbook to the *following* Blue Chip release (p. 24) are both commendable.

**Serious measurement concerns.**

**(a) Non-stationarity of the text-generating process is not adequately handled.** Figure 1 shows the analyzed section growing from ~2,000 words (pre-1974) to ~3,000 (1974–1990) to ~9,000 (by 2009) — a factor of 4.5. Figure 2 shows that positive-word *shares* were far more volatile pre-1974. The rolling 40-document tf-idf window and the pre/post-August-1974 corpus split partially address this, but:

- The 1991 "structural break" (p. 16, Appendix C) coincides suspiciously with the period in which the document began "gradually ramping up to about 9000 words" (p. 10). The authors attribute the break to the Great Moderation, but a document-length/composition explanation is at least as plausible and is not tested. Does the break survive if Tonality is constructed from a *fixed-length* window (e.g., the first 2,000 words), or if document length is included as a control? This matters because the 1991 break is used to split the sample in Tables 3 and 6.
- Because Tonality is standardized to mean zero and unit variance *over the full sample* (p. 12), any trend in document composition mechanically loads onto the level of Tonality and hence onto the low-frequency (Trend) component that does all the predictive work.

**(b) Loughran–McDonald disagreement.** Footnote 5 reports that a Loughran–McDonald-based Tonality has only a 24% correlation with the authors' measure. This is a large discrepancy and cannot be relegated to a footnote. The authors should report the main predictive regressions using the LM wordlist (and ideally a third, e.g., a simple unweighted count). If the results survive, this is a major strength; if they do not, readers need to know that the findings are specific to a hand-tuned dictionary. Given that the dictionary was pruned by the authors with the help of a Board colleague who is himself a forecaster (acknowledgments, p. 1), there is at least a possibility of unintentional selection in which words were culled. Reporting results for the *unpruned* Harvard-IV list would be a useful placebo.

**(c) The Trend/Shock decomposition.** The decay parameter (0.75 post-1980, 0.825 pre-1981) is chosen to minimize one-step-ahead MSE of Tonality on itself (footnote 9). That is a defensible, outcome-independent criterion — good. But the resulting Trend Tonality has an effective memory of roughly a year of Greenbooks and is, by construction, a smoothed procyclical index. All of the paper's results are Trend Tonality results; Tonality Shock is never significant anywhere (Tables 4, 5, 7, 9, 11, and the note on p. 28). This has two implications the paper does not confront:

- The interpretive claim that the narrative is "nimble" relative to sticky point forecasts (p. 5) is *inconsistent* with the finding that only the *slow-moving* component has predictive power. This should be stated explicitly; as written, Section IV.A's rejection of stickiness is presented as a puzzle-solving success when in fact the Trend/Shock result already argues against nimbleness.
- Trend Tonality's persistence makes it observationally close to a large class of standard slow-moving business-cycle predictors. This is the central identification/interpretation issue, discussed next.

**(d) Real-time availability.** The paper is careful to note (p. 6, p. 28) that Tonality was not observable to the public. But it also was not observable to the *staff* in the form the authors construct it, which the authors acknowledge (p. 19, p. 28). The out-of-sample R² statistics are computed using a wordlist and a tf-idf/EWMA architecture chosen with full-sample knowledge. These are therefore not true real-time statistics, and the language around "material real-time benefit" (p. 18) and the Campbell–Thompson utility calculation (p. 28, footnote 20) overstates what has been demonstrated. Please label these as pseudo-out-of-sample and discuss the look-ahead in specification choice.

---

## 6. Empirical Strategy, Identification, and Inference

**Strengths.** The baseline forecast-efficiency framework (p. 17) is the right one, and the authors correctly note that it nests a forecast-error regression. Newey–West with automatic bandwidth (Newey–West 1994) is applied for overlapping horizons, and out-of-sample R² is reported alongside in-sample. The quantile-regression inference uses a smooth block bootstrap (Gregory, Lahiri, and Nordman), which is an appropriate and non-trivial choice for time-series quantile inference. The Bai–Perron break test with BIC/RSS plots (Appendix C) is properly executed and reported.

**Major issues.**

**(1) Effective sample size and business-cycle dependence.** There are 358 Greenbook observations but only about 5–6 NBER recessions in 1970–2009. Since Trend Tonality is a smoothed procyclical index whose predictive power is concentrated in the bad tail (Tables 8a/8b, 13), the identifying variation is effectively a handful of episodes: 1974–75, 1980–82, 1990–91, 2001, and 2007–09. With overlapping 2- and 4-quarter horizons at 8 observations per year, the effective number of independent observations may be on the order of 20–40. Newey–West standard errors are known to under-cover badly in exactly this setting. I would ask for:

- Block bootstrap standard errors for *all* main regressions (the authors already implement a block bootstrap for the quantile results, so the machinery exists).
- A demonstration that the results are not driven by any single recession: leave-one-recession-out estimates for Tables 4, 5, 9, 11, and 12.
- Reporting of how many observations lie in the tails that drive the quantile results.

**(2) The omitted-variable / redundancy problem (most important).** The paper controls for exactly two alternative information variables: the staff's own forecast revision and recent stock returns (Table 7). It cites Stock–Watson (2003), Welch–Goyal (2008), Gilchrist–Zakrajšek (2012), Rudebusch–Williams (2009), Campbell (1987), and Lettau–Ludvigson (2001) in the reference list, but does not use them. Trend Tonality is a slow-moving, procyclical, recession-loaded index. The natural question — which I suspect will be the first question from any seminar audience — is whether it adds anything to:

- the term spread / yield curve slope (Rudebusch–Williams 2009 is in the bibliography);
- credit spreads, especially the excess bond premium (Gilchrist–Zakrajšek 2012, also in the bibliography);
- the Chicago Fed National Activity Index or initial claims (Schmidt 2016 is cited on p. 29 precisely for claims);
- lagged realized GDP growth and lagged unemployment changes;
- Baker–Bloom–Davis EPU (plotted in Figure 5 but not used as a control in the macro regressions except via the in-text Uncertainty count).

Table 7's Uncertainty control is the *Greenbook-text* uncertainty count, which p. 13 shows is nearly zero for much of the sample — a weak control. The paper cannot claim that narratives contain information "not already reflected in point forecasts" in an economically interesting sense unless it shows the information is not simply a repackaging of publicly available cyclical indicators. This is essential for the paper's headline claim and for the asset-pricing section in particular.

**(3) The sample split at October 1991 is data-determined and then reused.** The break is estimated from the Tonality-on-forecasts regression (Table 3, Appendix C) and then imposed on the inflation predictive regressions (Table 6). Estimated break dates are noisy; conditioning subsequent inference on an estimated break without accounting for the estimation is a well-known source of over-rejection. Also, footnote 11 mentions that Bai–Perron indicates a *second* break (around December 2000) which is then set aside. This is not ideal. At minimum, report Table 6 for the full sample and with an alternative a-priori break (e.g., 1984 Great Moderation dating, or 1994 when the FOMC began issuing statements), and be explicit that the inflation results are exploratory.

**(4) Stock-return predictability (Table 12) does not meet the standards of the literature it cites.** Specific problems:

- **Overlapping returns at 6 and 12 months with 358 8-per-year observations.** The 12-month regressions have roughly 8-fold overlap; Newey–West with 9 lags is far too aggressive a claim of correction. Hodrick (1992) standard errors, Valkanov-type inference, or a block bootstrap under the null should be reported. As it stands the 12-month result (t ≈ 1.95 in the baseline, column 3) is fragile even on its own terms.
- **Out-of-sample R² is tiny and not robust.** The baseline pseudo-OOS R² values are 0.018, 0.020, 0.048 (columns 1–3) — these are small but not implausible. However, once Current Unemployment is added the 3-month OOS R² turns *negative* (−0.021), and in the specification with D/P all three OOS R² are negative or near zero (−0.035, −0.007, −0.002). This is a serious internal tension: the specifications with the *highest* in-sample R² (0.06, 0.10, 0.14) have the *worst* out-of-sample performance. The text (p. 29) describes the OOS effects as "mixed," which understates the problem. No Clark–West or Campbell–Thompson test statistics or p-values are reported for any OOS R². Please add them.
- **The Campbell–Thompson utility calculation (footnote 20) reports a "gain in expected 6-month return of 6.1 percent."** This is an implausibly large number to attach to an adjusted R² of 4%, and the derivation as presented is not reproducible — the formula as typeset appears garbled, γ is not stated, and it is unclear whether the number is a percentage-point gain or a percentage gain. Either present the calculation fully or drop it. As written it risks being the most quoted and least defensible number in the paper.
- **The "Tonality cannot be a risk proxy" argument (pp. 28–29) is asserted rather than tested.** The claim is that a risk-premium interpretation "would have the odd implication that investors demand a lower risk premium when Greenbook sentiment is more negative." But the sign is positive: higher Tonality → higher subsequent returns. That is *exactly* the sign a countercyclical-risk-premium story would produce if Tonality were negatively correlated with risk aversion... no — it is the sign a *pro*cyclical risk premium would produce. The authors should work this through carefully, because their own Table 12 shows that Current Unemployment — a canonical countercyclical risk proxy — predicts returns *positively*, and that adding it makes Trend Tonality *larger*. That pattern (two procyclical/countercyclical variables with same-signed coefficients that reinforce each other) needs a coherent explanation. A partial-correlation argument is not enough; consider decomposing predicted returns into cash-flow and discount-rate news (Campbell–Shiller/Campbell–Vuolteenaho style), or at least showing whether Tonality predicts realized earnings/dividend growth.
- **The unemployment-as-risk-premium-proxy argument (p. 29) is weak.** The authors justify using current-quarter *forecast* unemployment on the grounds that it correlates 99% with the Blue Chip forecast and is thus publicly observable. Fine. But the claim that it is a good proxy for the equity risk premium is supported only by citation to Schmidt (2016) on initial claims. Since the relevant literature has well-established risk-premium proxies (D/P, term spread, cay, credit spreads), the natural exercise is a horse race against those, not a single unconventional proxy. The last three columns take a step in this direction with D/P, but D/P alone is the weakest of the standard set.

**(5) Multiple hypothesis testing.** The paper runs macro forecasting regressions at two horizons for three variables, two forecast providers, funds rates, and stock returns at three horizons, plus five quantiles for each of several specifications — many dozens of coefficients. There is no discussion of multiplicity. Some acknowledgment, and ideally some family-wise adjustment for the headline claims, would strengthen credibility. Relatedly, the quantile results contain sign reversals that are reported but not explained: in Table 8a the 2-quarter Q90 Trend Tonality coefficient is −0.43*** (wrong sign, Pseudo R² = 0.05); in Table 10, the *GDP* 4-quarter Q90 coefficient is +0.41** whereas Table 8a's was −0.20. The text on p. 22 dismisses this as "one apparent oddity." These reversals are statistically significant and should be explained or shown to be fragile, not set aside.

**(6) Minor but real inference issues.**
- Table 9's title says "Bluechip 4-Qtr Forecast Errors" but the table reports both 2- and 4-quarter horizons; the note says the sample is "January 1980 to 2009" while the text (p. 24) says Blue Chip forecasts are used 1980–2009 and Appendix B says the Blue Chip *Economic Indicators* consensus data begin in **1992**. This is a material inconsistency — with 239 observations, 1992–2009 is impossible at 8/year. Please clarify the Blue Chip sample precisely.
- Table 10's title says "1978*-2009" while its note says "January 1980 to December 2009."
- Table 11 is labeled 1986–2009 with 192 observations; Appendix B says Blue Chip Financial Forecasts are used from 1992. Again inconsistent.
- Table 8a/8b notes say the sample is "July 1972 to December 2009" but the GDP regressions in Table 4 begin January 1972.
- Tables 8a, 8b, 10, 13 cite "Koenker and Machado 1999" and "Gregory, Lahiri and Nordman 2018" in notes; Koenker–Machado is absent from the reference list and the Gregory et al. date differs from the "forthcoming" in the bibliography.
- The pseudo-R² for quantile regressions is not comparable across quantiles in the way the text sometimes implies ("explanatory power ... much higher at the 75th and 90th quantiles," p. 22–23). Koenker–Machado R¹ is a within-quantile goodness-of-fit measure; cross-quantile comparisons should be made cautiously.

---

## 7. Do the Results Support the Conclusions?

Partially.

**Well supported:** (i) Tonality co-moves strongly and sensibly with contemporaneous point forecasts; (ii) Trend Tonality has statistically detectable predictive power for Greenbook and Blue Chip errors in GDP growth and unemployment at the 4-quarter horizon; (iii) the predictive content is asymmetric, concentrated in the bad tail; (iv) Greenbook sentiment shows up in FOMC minutes but not statements.

**Overstated:**
- The abstract's claim that "stronger sentiment predicts ... higher future stock returns" is stronger than Table 12 supports once the negative out-of-sample R² in the preferred specifications is taken into account.
- The conclusion (p. 31) that "very little, if any, of the predictive ability of Tonality reflects either stickiness in the forecast or information signaled by recent stock price movements" is not warranted. Recent Stock Return is significant in *every* column of Table 7 and reduces the 2-quarter Tonality coefficient from 0.26 to 0.15 (insignificant). And the fact that only the *trend* component predicts is itself evidence against the nimbleness story that the stickiness test was designed to evaluate.
- The section heading "The Relevance of Tonality to the Public" and the framing that Tonality "would have conveyed valuable information for stock market investors" (p. 6) sit uneasily with the fact that Tonality was unobservable in real time and that its construction embeds full-sample choices.
- Section V.D concludes there is "fairly strong evidence" that the FOMC "internalizes and communicates ... a good deal of the sentiment" in the Greenbook, based on a correlation and a figure, with the supporting predictive analysis "not shown here" (p. 30–31). Either show it or soften the claim substantially. A 0.74 correlation between two EWMA-smoothed procyclical series is not strong evidence of transmission; both could simply track the business cycle. A test with cycle controls is needed.

---

## 8. Robustness, Alternative Explanations, External Validity

**Alternative explanations the paper should confront explicitly:**

1. **Tonality as a coincident/leading cyclical indicator.** The single most important alternative: Trend Tonality is a smoothed description of current conditions, and it predicts forecast errors because forecasts are systematically too optimistic near cyclical peaks and too pessimistic near troughs — a pattern that many public indicators would also capture. The horse race described in §6(2) is the decisive test.
2. **Non-linearity, not narrative.** Related: if realized outcomes are a non-linear function of the current state and point forecasts are approximately linear, any monotone measure of the current state will predict forecast errors asymmetrically. Testing whether Tonality survives the inclusion of flexible (e.g., quadratic or spline) functions of the current-quarter forecasts and lagged realizations would help distinguish "narrative information" from "non-linear state dependence." This is especially pertinent to the quantile results.
3. **Reverse writing conventions.** When staff are worried, they may write longer, more hedged prose; length and tone are mechanically linked via tf-idf normalization. A length control and a fixed-length-window robustness check address this.

**External validity.** The paper's own closing paragraph raises the right question — "is the narrative of other economic forecasters similarly informative or is the Federal Reserve's staff forecast special?" The Blue Chip exercise partly addresses whether the *information* is more broadly relevant but not whether *other forecasters' own narratives* work. Jones–Sinclair–Stekler (2019) on Bank of England Inflation Reports is the natural comparison and could be discussed more substantively. Also worth noting: the Greenbook is written for a known audience of eleven-to-nineteen policymakers who will read both the numbers and the text; the complementarity between text and number may be institution-specific.

---

## 9. Clarity, Organization, Presentation

The paper is well written and the argument is easy to follow. Section II is a model of transparent measurement description, and Appendices A–C are genuinely useful. That said, there is a substantial amount of cleanup required:

**Structural suggestions**
- The introduction is long (pp. 3–8) and front-loads the literature. Consider moving much of pp. 6–8 to a separate short section and tightening the roadmap.
- Sections numbered VII and VIII follow Section V (there is no Section VI); the text on p. 8 refers to "Section VI concludes."
- Tables 4–7 carry a repeated 7-line footnote. Consolidate.
- Given that Tonality Shock is never significant, consider relegating it to a robustness appendix and presenting Trend Tonality as the object of interest throughout, with an explicit discussion of what that implies (§6(3) above).

**Specific errors and infelicities**
- Figure 3 note: "Tonality is shown in green when it is positive and in **green** when negative." Same error in the Figure 4 note.
- Figure 4 note: "Trend **Toanlity**."
- p. 4: "Survey of **Profession** Forecasters."
- p. 20 / footnote 12: "Stock and **Waston**" (also in references).
- p. 22: "**Psuedo** R2" throughout Tables 8a, 8b, 10, 13.
- p. 27: "The evidence from the previous two sections indicating that ..." — sentence has no main verb.
- p. 26, footnote 18: "The optimal revision inferred from the regression estimate is (1+)*revision" — the coefficient symbol has been dropped, rendering the sentence uninterpretable.
- p. 25, footnote 17: "the effects of such positive economic surprises ... are not counterbalanced by downward surprises to inflation, presumably a safe assumption so long as the 'Phillips curve' is not positively sloped." The sign logic here needs re-checking and clearer statement.
- Table 10's column header reads "RGDP" while the note says "RGDP and unemployment"; Table 9's header reads "GDP."
- Equation on p. 17: the subscripting in the displayed equation is corrupted and the following two sentences ("Note that the specification nests ... t,t+h / less forecast") appear to have lost text. Please retypeset.
- The footnote numbering for the Campbell–Thompson formula (footnote 20) contains unrendered symbols; the formula must be fully legible.
- Several references are listed but never cited in the text (Campbell 1987; Gilchrist–Zakrajšek 2012; Gürkaynak–Sack–Swanson 2005, 2007; Lettau–Ludvigson 2001; Rudebusch–Williams 2009). Either use them (see §6(2) — I hope you will) or remove them.
- Koenker and Machado (1999) is cited in four table notes but missing from the reference list.
- The manuscript metadata lists the author as "Steve Sharpe; Christopher Hollrah" while the paper has three authors.

**Tables/figures**
- Tables 1 and 2 report correlations without sample sizes or sample periods.
- Table 2 reports correlations with "Uncertainty" in a row placed below a triangular matrix in a way that is easy to misread.
- Figures 1–6 are described but the y-axis units and scales are not stated in the notes; please add.
- It would help greatly to add a figure overlaying Trend Tonality with one or two standard cyclical indicators (term spread, EBP, claims) to let readers see immediately how much independent variation there is.

---

## 10. Summary of Requests

**Essential (I would not recommend publication without these):**
1. Horse-race Trend Tonality against standard public cyclical/financial predictors (term spread, credit spreads/EBP, initial claims or CFNAI, lagged realizations, EPU) in Tables 4, 5, 9, 11, and 12.
2. Report the main results using the Loughran–McDonald wordlist and the unpruned Harvard-IV list; move footnote 5 into the text.
3. Robust inference for overlapping horizons: block bootstrap or Hodrick standard errors for all predictive regressions; Clark–West / Campbell–Thompson tests with p-values for every out-of-sample R².
4. Leave-one-recession-out and subsample stability for the headline results; report effective sample size and tail observation counts for the quantile regressions.
5. Test whether the results survive controls for document length and a fixed-length text window; test whether the October 1991 break survives such controls.
6. Repair or remove the Campbell–Thompson gain calculation; soften the stock-return claims in the abstract and conclusion to reflect the out-of-sample evidence.
7. Reconcile the sample-period inconsistencies for the Blue Chip data (text p. 24, Appendix B, and notes to Tables 9, 10, 11).
8. Explicitly reconcile the "narrative is more nimble" motivation with the finding that only Trend Tonality predicts.

**Valuable:**
9. Test whether Tonality predicts *future point-forecast revisions* (a direct and more powerful sticky-information test).
10. Show whether Tonality survives flexible non-linear functions of the current state, to separate "narrative information" from "non-linear state dependence."
11. Show, rather than assert, the Minutes-Tonality predictive results in Section V.D, with cyclical controls.
12. Explain (or show to be fragile) the sign reversals at Q90/Q10 in Tables 8a and 10.
13. Provide an informal conceptual account of why modal reporting plus narrative tail communication would be an equilibrium institutional practice.
14. Thorough copy-edit; fix the corrupted equations and footnotes; prune unused references.

---

## 11. Recommendation

**Major revision.** The core idea is novel and important, the measurement work is transparent, and several of the findings — especially the tail-asymmetry result and the Blue Chip cross-validation — are worth publishing. But the paper currently overstates what the evidence delivers, particularly in the asset-pricing section, and it has not yet ruled out the most obvious alternative interpretation, namely that Trend Tonality is a smoothed cyclical indicator largely spanned by publicly available predictors. If the authors can show that Tonality survives a serious horse race and that the results hold up under robust inference and alternative dictionaries, this will be a valuable and much-cited contribution. If it does not survive, the paper would still have a useful (if more modest) message about how forecast narratives encode the current state and about the modal nature of institutional point forecasts — but the framing would need to change accordingly.