# Referee Report on "The Power of Narratives in Economic Forecasts" (Sharpe, Sinha, and Hollrah, FEDS 2020-001)

## Summary

The paper builds a dictionary-based sentiment index ("Tonality") from the narrative text of the Federal Reserve Board staff Greenbook, January 1970 to December 2009. The dictionary is a version of the Harvard IV psychosocial list with domain-inappropriate words removed, leaving 231 positive and 102 negative words. Word counts are weighted by tf-idf using a rolling 40-document corpus. The authors also build a smoothed version ("Trend Tonality," an exponentially weighted moving average) and its residual ("Tonality Shock").

The main findings are:

- **Correlation with point forecasts.** Tonality correlates with contemporaneous Greenbook point forecasts in intuitive directions (Table 1). The inflation relationship has a break around October 1991 (Table 3, Appendix C).
- **Predictive power for forecast errors.** Tonality, and especially Trend Tonality, predicts realized GDP growth and unemployment changes 2 and 4 quarters ahead conditional on the staff point forecast (Tables 4–5). Evidence for inflation is weak and unstable (Table 6).
- **Mechanism.** Controlling for forecast revisions and recent stock returns does not eliminate this predictability (Table 7), which the authors read as evidence against a "sticky forecast" explanation. Quantile regressions show larger Tonality effects in the adverse tails (Tables 8a–8b), which they read as support for a "modal forecast / unbalanced risks" explanation.
- **Relevance outside the Fed.** Trend Tonality predicts Blue Chip consensus errors for GDP, unemployment, and the federal funds rate (Tables 9–11). It also predicts S&P 500 excess returns at 3–12 month horizons, again with stronger effects in the lower tail (Tables 12–13).
- **Transmission.** Greenbook Tonality is strongly correlated with the Tonality of FOMC minutes but not of FOMC statements (Figure 6).

The question is interesting. The data are unique and valuable, and the paper is a natural bridge between the forecast-efficiency literature and the text-as-data literature. Several findings, notably predictability of Blue Chip errors and of stock returns, would be of broad interest if they hold up.

My main concerns fall into four groups:

1. The sentiment measure is constructed with considerable researcher discretion and is not shown to be robust to reasonable alternatives.
2. Inference in heavily overlapping, persistent-regressor predictive regressions is not convincingly handled.
3. The tests of the two proposed mechanisms do not cleanly discriminate between them or against alternatives, in particular heteroskedasticity and recession episodes.
4. The "private information" interpretation of the Blue Chip and stock-return results requires controls for public predictors and a careful treatment of timing.

There are also numerous internal inconsistencies in dates, samples, and table descriptions that need to be resolved. I view the paper as promising but requiring a major revision.

---

## Major Comments

### 1. Construction and robustness of the Tonality measure

**(a) Dictionary discretion and potential look-ahead.** The dictionary is the Harvard IV list "fine-tuned" by excluding words with special meaning in forecasting (pp. 3–4, 9). The exclusion criteria are not documented beyond two examples ("demean," "hedge"). Because the word list was refined using knowledge of the Greenbook corpus over the full sample, its out-of-sample status is unclear. Please:

- document the exclusion rule;
- report how many words were removed and why;
- ideally, show that results survive using (i) the unmodified Harvard IV list and (ii) the Loughran–McDonald list.

Footnote 5 is worrying here. The LM-based net measure has only a 24% correlation with the authors' measure, even though the positive and negative components correlate at 78% and 81%. This suggests the net index is fragile and depends heavily on which side dominates the variance. The paper's main tables should be re-estimated with the LM measure and with the positive and negative components entered separately. Given the downside-risk emphasis, it would be natural to expect the negative component to carry most of the information.

**(b) Questionable dictionary entries.** Several entries in Appendix A seem ill-suited to a macro forecasting document:

- **Non-sentiment or ambiguous words:** "particular" (as in "in particular"), "filial," "synthesis," "subscribe," "concession," "liberal," "imperative."
- **Words associated with downturns or policy responses but coded positive:** "ease," "stimulate," "stimulation," "rescue," "relief," "repair," "support."
- **Mechanically recession-related negative words:** "recession," "depression," "loss."
- **Duplicates:** "Stable" appears twice, so the count of 231 may be off.

Most importantly, "upward" is reported as the single most important positive word (Appendix A). Yet "upward" plausibly modifies inflation, unemployment, and import prices as often as output, e.g., "upward pressure on prices" or "unemployment rate moved upward." This directly bears on the inflation sign flip in Table 3. A positive post-1991 coefficient on the inflation forecast could arise mechanically if words like "upward," "boost," or "surge" increasingly describe price pressures.

The authors should show results dropping the top 5–10 contributing words and dropping words that predominantly co-occur with inflation or policy terms. They should also report whether and how stemming or lemmatization is applied (e.g., is "eased"/"easing" matched to "ease"?).

**(c) Normalization and document length.** Total word counts roughly triple over the sample (Figure 1). The paper says Tonality is "the difference between the weighted sum of positive and negative words" (p. 9), but it is not clear whether term frequencies are normalized by document length. Scikit-learn's TfidfVectorizer applies smoothing and, by default, L2 row normalization; which settings were used? Please give the exact formula. Please also confirm that the pre/post-August 1974 split corpora (footnote 8) and the full-sample standardization do not induce level shifts. A plot of Tonality residualized on document length would help.

**(d) Context and the "Recent Developments" content.** The analyzed text describes both recent data and the outlook. Tonality may therefore partly encode backward-looking information, i.e., the tone of recent data releases. That information is then plausibly underweighted in point forecasts during turning points, which is a different story from narratives conveying risk assessments. I would encourage the authors to:

- separate forward-looking from backward-looking sentences (e.g., via tense or modal verbs such as "expect," "project," "likely");
- where available, isolate any explicit risk-assessment passages.

This would sharpen the interpretation considerably. The negation check (footnote 6) is welcome, but a 98% correlation is uninformative if negations are rare.

**(e) Trend Tonality parameters.** The EWMA decay is chosen to "maximize fit" over the full sample (footnote 9; Appendix B). The structural-break date is also full-sample. Neither is a large problem in itself, but the "real-time benefit" claims (p. 18, p. 28) should use parameters chosen recursively, or the authors should show that results are insensitive to a grid of decay rates. Please also confirm that the EWMA is strictly one-sided.

### 2. Statistical inference in overlapping predictive regressions

The dependent variables cumulate over 2–4 quarters (and 3–12 months for returns), while observations occur 8 times per year after 1981 and monthly before. Overlap is therefore severe: a 4-quarter horizon spans roughly 8 post-1981 observations and roughly 12 pre-1981 observations. The table notes say standard errors use "(2k+1) lags" with k in quarters, yet also invoke "automatic bandwidth selection" (Newey–West 1994). These are different procedures; please clarify which was used. If lags are counted in observations, 9 lags may be too few for the monthly pre-1981 portion.

Trend Tonality is by construction highly persistent (EWMA with decay 0.75). This raises standard small-sample issues in predictive regressions with persistent regressors (Stambaugh-type bias, size distortions), especially for the stock-return regressions in Table 12. I recommend:

- Hodrick (1992)-type or reverse-regression standard errors, or a block/moving bootstrap that accounts for both overlap and regressor persistence;
- results on non-overlapping samples (e.g., one Greenbook per quarter) as a robustness check;
- for the stock-return regressions, a check on the 12-month horizon, where the notes report 9 lags against roughly 8–12 overlapping observations.

The smooth block bootstrap for quantile regressions (footnote 14) uses a block length of 5. This seems short for a 4-quarter horizon with 8–12 overlapping observations; please justify or vary it.

Finally, the paper reports many specifications: two horizons, three Tonality variants, two forecasters, multiple quantiles, and several "not shown" results. Some acknowledgement of multiple testing, or a pre-specified headline specification, would improve credibility.

### 3. Out-of-sample evaluation

The out-of-sample R² statistics are not defined precisely: benchmark, estimation window, recursive vs. rolling. Some entries are hard to reconcile with in-sample results. In Table 6, Panel B, the adjusted R² is about 0.02 to −0.005 and the staff forecast has no predictive power, yet the out-of-sample R² is 0.69–0.80. This suggests the out-of-sample R² is computed against a different benchmark, or over a window that includes Panel A data.

The relevant test of Tonality's incremental value is a nested comparison: forecast-only model vs. forecast-plus-Tonality, using Clark–West or similar tests. In Tables 4–5 the out-of-sample gains are small (e.g., 0.34 to 0.39–0.41 at 4 quarters for GDP; 0.51 to 0.53–0.54 for unemployment), and for 2-quarter GDP essentially nil. Please report formal nested tests.

Since Tealbooks through roughly 2013 would have been publicly released by the current draft date, extending the sample offers a genuine out-of-sample test. It would also allow reporting results excluding the 2008–09 episode.

### 4. Are the results driven by a few recessions?

Figures 3–4 show the most negative Tonality readings around 1974–75 and 2007–09, precisely when Greenbook (and Blue Chip) forecasts famously missed downturns. The quantile results, with the largest effects at the adverse tails, are consistent with predictability concentrated in a handful of recession episodes. The authors should report results:

- excluding NBER recession windows, or the 2008–09 and 1973–75 episodes specifically;
- with recession-forecasting predictors as controls: the term spread (Rudebusch and Williams, 2009, is in the reference list but not used in the text), credit spreads such as the Gilchrist–Zakrajšek excess bond premium (also in the references but unused), and survey-based recession probabilities.

If Tonality adds little beyond the term spread and credit spreads, the contribution shifts from "narratives contain unique information" to "forecasters underweight publicly available recession signals that also color their prose." That would still be interesting, but different.

### 5. Discriminating between the sticky-forecast and modal-forecast hypotheses

**(a) Sticky forecasts.** Adding the most recent revision (Table 7) is a weak test. Rigidity may operate over longer windows, and 4-quarter revisions are measured only 3 quarters out (footnote 10). A more direct test would ask whether Tonality predicts the *next* Greenbook revisions. If the narrative leads the numbers, Tonality at t should predict forecast revisions at t+1, t+2, and so on. A Coibion–Gorodnichenko-style specification with Tonality interacted with revisions would also help.

**(b) Modal forecasts and quantile regressions.** The quantile pattern does not uniquely support the modal-forecast story. Larger slopes at both tails with opposite signs (Table 8a at Q90 for 2-quarter GDP; Table 8b at Q10 for unemployment) is the signature of a location-scale model: low Tonality is associated with a *wider* conditional error distribution, i.e., heteroskedasticity or uncertainty, rather than primarily with skewness. Moreover, if point forecasts were modal and Tonality signaled the asymmetry of risks, one would expect Tonality to predict the conditional mean error more than the conditional median. Yet the median coefficients (e.g., 0.21 and 0.38 for GDP Tonality) are close to the OLS estimates (0.26 and 0.61).

I suggest the authors:

- estimate an explicit location-scale model, regressing absolute or squared errors on Tonality;
- test conditional skewness directly, e.g., via (Q90 − Q50) − (Q50 − Q10) as a function of Tonality;
- reconcile the median results with the modal-forecast interpretation.

The text-based uncertainty measure is nearly uninformative (Table 7), which makes it all the more important to establish what Tonality's tail association actually reflects.

There is also an inconsistency in what the quantile regressions condition on. The text says "all regressions also control for Recent Stock Return" (p. 22), while the table notes say shock components are included and omitted from display. Which is correct?

### 6. Blue Chip comparisons: timing and the right conditioning set

**(a) Timing.** The text says Greenbooks are matched to Blue Chip surveys "published (less than a month) after" the Greenbook, guaranteeing that Blue Chip forecasters had all public information (p. 24). Appendix B instead describes a 15th-of-the-month rule, under which a Greenbook dated, say, the 12th is paired with the same month's Blue Chip. Blue Chip surveys are typically fielded in the first days of the month. Under this rule, many Blue Chip forecasts would therefore *predate* the Greenbook, undermining the "conservative" claim. Please document survey dates, not publication dates, and re-do the matching so that the Blue Chip survey date strictly follows the Greenbook text cutoff.

**(b) Conditioning set.** Footnote 15 rightly notes that predictability of Blue Chip errors does not establish a Fed information advantage. Still, the natural test is whether Tonality predicts Blue Chip errors *conditional on the Greenbook point forecast*, or on the Greenbook-minus-Blue-Chip forecast difference, as in Romer–Romer. Otherwise Tonality may simply proxy for the well-documented superior information in Greenbook numbers.

Table 9 also imposes a unit coefficient on the Blue Chip forecast, whereas Tables 4–5 do not. Please report both.

**(c) Samples.** The Blue Chip sample is variously stated as:

- 1980–2009 (p. 24; Table 9);
- 1978*–2009 (Table 10 title, against "January 1980" in its notes);
- 1986–2009 (Table 11);
- 1992–2009 (Appendix B, for both Blue Chip Economic Indicators and Blue Chip Financial Forecasts).

Section V.A also refers to Blue Chip *Financial* Forecasts for GDP and unemployment, which presumably should be *Economic Indicators*. These need to be reconciled, since sample choice affects how many recessions are included.

### 7. Monetary policy surprises

The logic is reasonable, but several points need attention:

- **Sign in the Introduction.** The Taylor-rule reasoning on p. 6 states that upside unemployment surprises "ought to be accompanied by upside surprises to the fed funds forecast." This has the sign reversed.
- **Columns.** The text describes "Columns 5 to 8" adding controls one at a time (p. 26), but Table 11 has only four columns.
- **Variable label.** The text discusses "the coefficient on Tonality," but the table reports Trend Tonality and Tonality Shock.
- **Footnote 18.** A symbol is missing, presumably (1+β).
- **Intercepts.** The intercepts are large and significant (−0.32, −0.75), consistent with the well-known tendency of Blue Chip to over-predict the funds rate. With the sample ending in 2009, the zero lower bound period mechanically produces one-sided errors. Please show robustness excluding 2008:Q4 onward.
- **Not-shown results.** The not-shown quantile results for the funds rate should be reported.

### 8. Stock return predictability and its interpretation

This is potentially the most striking result, so it needs the most scrutiny.

**(a) Controls.** Controls are limited to current unemployment and D/P. The literature cited (Welch and Goyal, 2008) offers standard alternatives: term spread, default spread, cay (Lettau–Ludvigson, in the references), T-bill rate, and past returns. The paper should show that Trend Tonality survives these, and also public text-based sentiment measures (e.g., news sentiment of the Shapiro–Sudhof–Wilson type, which the authors cite) and consumer sentiment. Notably, out-of-sample R² turns negative once D/P and unemployment are included (Table 12, columns 7–9). This deserves discussion rather than emphasis on in-sample gains.

**(b) "Not publicly observable."** The claim needs qualification. The paper itself shows that Minutes Tonality, available since 1993, tracks Greenbook Trend Tonality with a correlation of 0.74 (Section V.D). Minutes releases fall inside the 3–12 month return windows. Post-1993 return predictability may therefore reflect delayed public disclosure rather than purely private information; this is a channel worth highlighting rather than ignoring.

On the timing of minutes releases, my understanding is that before December 2004 minutes were released after the subsequent meeting, not "prior to" it as stated on p. 30; please verify. The minutes' staff-outlook discussion is also drawn directly from the Greenbook, so the 0.74 correlation is partly mechanical.

**(c) Lower-tail results and the risk interpretation.** Table 13 shows the predictive effect concentrated at the lower return quantiles, with opposite-signed point estimates at Q90 for 3 and 6 months. As with the macro errors, this looks like low Tonality coinciding with higher return volatility. The conclusion asserts that this "would not seem to reflect compensation for risk" (p. 31). That is a strong claim given that low-Tonality periods are recessionary, high-volatility periods where conventional risk-based models predict *higher*, not lower, expected returns. The sign is therefore indeed puzzling for risk-based explanations. Still, the authors should examine whether the result is driven by 2008–09 and 1973–74, when returns were extremely negative and Tonality extremely low, possibly with timing coinciding with crashes.

**(d) Economic magnitude.** The Campbell–Thompson calculation (footnote 20) is unclear:

- γ is not reported;
- it is not stated which R² is used (in-sample 0.04 or out-of-sample 0.02);
- "boost expected 6-month returns by 6.1 percent" is ambiguous between a proportional increase and percentage points.

Please give the full calculation. The formula is also garbled in the extracted text.

**(e) Horizon definitions.** Appendix B defines returns to 2, 4, and 6 meetings ahead, while the text says the 8th meeting for 12 months.

### 9. The inflation results and the structural break

The post-1991 positive association between Tonality and inflation forecasts (Table 3) is explained by appeal to the Great Moderation, which is speculative. As noted in comment 1(b), a dictionary-driven explanation should be ruled out.

In Table 6, Panel B, the staff forecast is uninformative and p-values for a unit coefficient are 0.00. Given this, it is unclear what "conditional on the staff forecast" means economically. A forecast-error specification may be more informative.

The notes for Table 6 state Panel A runs from 1970 and Panel B from December 1992, inconsistent with the October 1991 split.

---

## Minor Comments and Presentation

1. **Section numbering.** The Introduction promises Section VI as the conclusion, but the paper goes from V to "VII. Summary…" and "VIII. References."
2. **Appendix references.** Word clouds are said to be in Appendix B (p. 12) but appear in Appendix A. Appendix C refers to the relationship "shown in Table 2," which should be Table 3.
3. **Figure notes.** The notes to Figures 3 and 4 say Tonality is shown "in green when positive and in green when negative." Also "Trend Toanlity."
4. **Typos.** "tdf-if" for tf-idf (p. 30); "Stock and Waston"; "Psuedo R2" throughout; "predicate" used for "predict" (pp. 25, 28).
5. **Table 9 title.** It says "4-Qtr Forecast Errors," but the table includes 2-quarter errors. Observation counts differ (239 vs. 237) without explanation. The GDP revision coefficients have very large standard errors (1.42, 2.70), suggesting a scaling issue.
6. **Table 4 text.** The text says neither staff-forecast coefficient differs from 1 at 5%. For the 4-quarter specification with Tonality, p = 0.01, so the claim applies only to the baseline. Please state this clearly.
7. **Reference list.**
   - *Missing:* Koenker and Machado (1999), which is cited in the table notes.
   - *Inconsistent citations:* "Nakamura 2018" in the text vs. Nakamura and Steinsson (2018) in the references; "Hansen and McMahon (2017)" in the text vs. Hansen, McMahon and Prat (2017) in the references.
   - *Listed but not cited in the text:* Gürkaynak et al., Campbell (1987), Gilchrist–Zakrajšek, Lettau–Ludvigson, and Rudebusch–Williams. This suggests earlier analyses were dropped. Some, such as spreads and cay, should arguably be restored as controls.
   - *Bibliographic details:* Please check journal and volume details throughout (e.g., the Hansen–McMahon 2016 entry).
8. **"Not shown" results.** Several results are described but not shown: subsample results referenced to an earlier draft, funds-rate quantile regressions, Tonality Shock in return regressions, and minutes-based predictability. Please include them in an online appendix.
9. **Inflation measure.** The switch from the GNP deflator to the CPI (1980) and from GNP to GDP (1990) should be accounted for, e.g., with dummies or by checking robustness around these dates.
10. **Coefficient magnitudes.** Report Trend Tonality's standard deviation explicitly, rather than "about 1.5 standard deviations," so readers can interpret magnitudes.
11. **Figure 5.** Comparing Greenbook uncertainty with BBD EPU would be more informative with a reported correlation. Explain why the near-absence of "uncertain" before the mid-1990s does not simply reflect stylistic change.
12. **Positioning.** Positioning relative to the Jones–Sinclair–Stekler work on Bank of England reports is helpful. A more explicit discussion of what is gained by dictionary methods relative to supervised or topic-based approaches (Thorsrud; Ke, Kelly and Xiu) would strengthen the contribution.

---

## Assessment

The paper asks a good question with a uniquely valuable corpus, and the headline patterns are intriguing: Tonality predicts forecast errors, Blue Chip errors, policy surprises, and returns, with an apparent downside asymmetry. In its current form, however, the evidence is not yet sufficient to support the paper's main interpretive claims:

- that the narrative conveys private information about downside risks;
- that predictability does not reflect stickiness;
- that stock-return predictability is not risk compensation.

The most important revisions are:

- demonstrating robustness of the measure to dictionary choices and influential words;
- credible inference for overlapping, persistent regressors, with nested out-of-sample tests;
- robustness to excluding major recessions and to controlling for public recession and return predictors;
- tests that distinguish skewness from scale effects in the quantile results;
- correct timing in the Blue Chip matching;
- resolution of the many inconsistencies in samples and table descriptions.

I would be glad to see a revised version.

**Recommendation:** Major revision.