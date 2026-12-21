# Referee Report

**Manuscript:** "What is Certain about Uncertainty?" (Cascaldi-Garcia, Sarisoy, Londono, Rogers, et al.), IFDP 1294, July 2020

---

## 1. Summary

The paper surveys measures of risk, uncertainty, and volatility used in macroeconomics and finance. It sorts them into three groups:

1. **News-, survey-, and econometric-based measures** (Section 2): EPU, MPU, TPU, WUI, GPR, Scotti's surprise-based index, survey- and model-based inflation uncertainty, JLN and its real-time and foreign variants, stochastic-volatility factors, and growth-/inflation-at-risk.
2. **Asset-market measures** (Section 3): realized volatility, "low volatility," cross-sectional return skewness, market-based MPU, VIX and international analogues, variance and skewness risk premia, option-implied densities for equity indexes, single stocks, swaptions, FX and WTI oil.
3. **Knightian uncertainty/ambiguity** (Section 4): preference-based models and the Brenner–Izhakian realized ambiguity index.

For each measure the paper describes construction, plots the time series (often extended to spring 2020), and briefly reviews evidence on its links to macro-financial outcomes. Table A.1 summarizes the measures. The introduction and abstract draw four lessons:

- (i) carefully defining the type of risk matters;
- (ii) measures are limited to particular types and horizons;
- (iii) uncertainty has first-order effects that differ by source;
- (iv) uncertainty spills over across sectors and countries.

**Contribution.** The paper is a useful, practitioner-oriented catalogue. Many of the measures are maintained by Board staff, and the inclusion of COVID-19 readings across a wide range of indicators gives the paper real reference value. Its distinctive features are breadth (especially the derivatives-based measures in Section 3.4, which macro surveys usually omit) and its emphasis on construction details.

**Main concern.** In its current form, the paper is more a well-illustrated inventory than a survey that delivers on its title. The analytical synthesis implied by "What is certain about uncertainty?" and by the abstract's conclusions is largely asserted rather than demonstrated. The manuscript also contains a number of technical inaccuracies and internal inconsistencies that should be corrected before publication.

---

## 2. Overall Assessment

**Importance.** The topic is important and timely. The proliferation of uncertainty indices since roughly 2015 has created a real need for a guide that clarifies:
- what each measure captures;
- how measures relate to one another; and
- which are appropriate for which purpose (real-time monitoring, structural identification, forecasting, pricing).

**Originality relative to existing surveys.** The paper cites Bloom (2014) and Fernández-Villaverde and Guerrón-Quintana (2020). Both focus on mechanisms and transmission. The present paper's comparative advantage is measurement, particularly asset-market and derivatives-based measurement. That niche is valuable. To occupy it convincingly, the paper needs to go beyond describing each index in isolation.

**Recommendation:** Major revision. The core value is there, but the paper needs:
- (a) a conceptual framework placed up front;
- (b) at least some systematic comparative evidence to support its "lessons";
- (c) a more balanced treatment of measurement critiques; and
- (d) careful correction of the errors listed below.

---

## 3. Major Comments

### 3.1 The conceptual framework arrives too late and does not organize the paper

The title, abstract, and introduction emphasize distinctions among "risk," "uncertainty," and "volatility." The first lesson in the introduction (p. 2) is that "carefully defining the nature of risk is quite important." Yet:

- the paper never defines these terms at the outset;
- Section 4 opens by stating "So far, we have treated risk and uncertainty interchangeably" (p. 50).

The paper therefore commits the conflation that its first lesson warns against.

The three-way taxonomy is organized by **data source or method** (news, surveys, models, prices). It is not organized by **economic object**. The objects worth distinguishing include:

- physical (objective) conditional second moments versus subjective uncertainty;
- dispersion of beliefs (disagreement) versus individual uncertainty;
- risk-neutral moments versus risk premia, i.e., quantity of risk versus price of risk;
- ex-ante versus ex-post/realized measures;
- symmetric versus directional (tail, skewness) risk;
- risk versus ambiguity.

The paper touches on several of these locally: disagreement versus uncertainty in Section 2.6; risk-neutral versus physical in Section 3.4; upside versus downside VRP in Section 3.4.3. It never pulls them together.

I recommend a short conceptual section after the introduction that defines these dimensions. Each measure could then be classified along them, for example by adding columns to Table A.1. This would give the "taxonomy" referred to in the conclusion real analytical content. It would also make clear that, say, the VIX, the VRP, and the JLN index measure conceptually different objects, not merely the same object from different data.

### 3.2 The paper's headline conclusions are asserted rather than demonstrated

The abstract concludes that "the size and persistence of these effects depend crucially on the source of uncertainty." The introduction states that "uncertainty has first-order effects." The support offered is a list of citations (p. 3). The effect sizes reported later are drawn from different studies with different:
- samples;
- identification schemes;
- normalizations; and
- outcome variables.

Examples include the TPU effect on investment of 1–2% (p. 12), the WUI peak effect of 1.4% after 10 quarters (p. 14), and the low-volatility crisis-probability effect (p. 28). These numbers cannot be compared with one another.

For a survey whose selling point is comparing measures under a "unified structure" (Conclusion, p. 56), I would expect at least a modest common empirical exercise. Possibilities:

- **Correlations:** a correlation matrix (levels and innovations) of the main U.S. series over a common sample, at monthly frequency where possible.
- **Common factors:** a principal-components decomposition showing how much variation is common versus measure-specific. This would directly support or qualify the claim in Figure 1 and p. 1 that "only certain types of uncertainty increase around most other crises."
- **Lead–lag patterns:** lead–lag or Granger-type relations among measures.
- **Common VAR:** a standardized VAR (same sample, same controls, same ordering or identification), reporting industrial production or employment responses to a one-standard-deviation innovation in each measure. This would let readers see whether "effects differ by source" survives a like-for-like comparison.
- **Episode table:** a table of COVID-19 peaks relative to each series' historical distribution (e.g., percentile of the March–April 2020 reading). This would make the COVID discussion systematic rather than anecdotal.

Even if the authors prefer to avoid new estimation, a systematic summary table of published effect sizes would help. It should record outcome, horizon, identification, and sample, and should flag which estimates are comparable.

### 3.3 Causality and endogeneity: the framing is internally inconsistent

The introduction states that uncertainty has "first-order effects" (p. 3). Yet:
- Ludvigson, Ma, and Ng (2019), cited on p. 3, is framed around whether uncertainty is an "exogenous impulse or endogenous response";
- the conclusion (p. 57) lists "the endogeneity and causality between macroeconomic and financial uncertainty" as a thinly explored question.

The paper should take a clearer position. It should discuss explicitly the identification problems common to almost all the measures reviewed:

- **First- versus second-moment shocks.** Uncertainty indices rise when the conditional mean deteriorates, so recessions mechanically raise most of these series.
- **Reverse causality.** This applies to news-based counts (bad times generate uncertainty-related reporting) and to realized volatility (leverage effects).
- **Prices versus quantities.** In option-implied measures, risk aversion contaminates the volatility signal (acknowledged on p. 37 but not carried through to the interpretation of VIX-based results).

Several statements in the paper read causally without support:

- inflation uncertainty's downward-sloping term structure is "likely driven by the Federal Reserve explicit statement of its longer-term inflation target in January 2012" (p. 17), offered with no evidence;
- the GPR's elevated level since 2017 is "a sign of mounting tensions between the new U.S. administration and their global partners" (p. 14).

These should be softened or substantiated. It would also strengthen the paper to engage with work questioning whether second-moment shocks per se drive activity, for example studies separating realized from implied volatility shocks, or distinguishing first- and second-moment news. The same applies to the robustness of the growth-at-risk findings beyond the conditional mean. Section 2.8 currently presents the Adrian–Boyarchenko–Giannone asymmetry result without any discussion of subsequent debate over its robustness.

### 3.4 Real-time availability, horizon, and frequency deserve systematic treatment

The introduction rightly says measures differ by method, outcome, horizon, and real-time observability (p. 1). Rogers and Xu (2019, pp. 19–20) show that the real-time JLN index behaves quite differently from the ex-post series and forecasts worse. This is one of the most policy-relevant points in the paper, but it is presented as a single paragraph.

I recommend that Table A.1 be expanded to report for each measure:

- frequency;
- sample start;
- publication lag and whether it is subject to revision;
- whether it uses full-sample information (e.g., the two-sided estimation in JLN, the full-sample normalization in EPU, and the "in-sample forecast" of realized variance used for the VRP in Figure 23);
- forecast horizon;
- country coverage;
- a precise data source or URL ("Website" is uninformative).

The VRP point warrants emphasis. The note to Figure 23 indicates expected realized variance is an *in-sample* forecast. The resulting VRP series is therefore not available in real time, which matters for its stated use as a monitoring tool and return predictor.

Relatedly, the authors should discuss how normalizations affect the cross-measure comparisons in Figure 1. Normalizing over Jan/85–Dec/19 and applying 12-month moving averages to EPU and TPU but not to the VIX or JLN changes the visual comparison of spike sizes and timing.

### 3.5 Balanced discussion of measurement limitations

Each subsection mostly reports what a measure "captures" and the supportive findings from its originators. A survey should also discuss known limitations.

- **News-based indices (2.1–2.5):**
  - sensitivity to keyword choice and to changes in media coverage and newspaper composition over time;
  - conflation of uncertainty with negative sentiment and media attention;
  - lack of a direct probabilistic interpretation;
  - validation evidence (Baker et al. audit articles by hand; this should be mentioned);
  - for the WUI, that a raw count of "uncertain*" in EIU reports may reflect editorial style.
- **Survey dispersion (2.6):** the distinction between disagreement and uncertainty is noted, but the evidence on how well they co-move is not reviewed, although several of the cited papers address it.
- **JLN (2.7):** describing it as "objective" (p. 18) is too strong. It depends on the forecasting model, the predictor set, and the stochastic-volatility specification.
- **Option-implied measures (3.4):**
  - liquidity and microstructure issues;
  - extrapolation beyond traded strikes (acknowledged in footnote 13 and on p. 41);
  - the strong assumption that the physical distribution can be recovered from history under stationarity (p. 32). In practice one uses conditional models, and the VRP is sensitive to that model choice.
- **Low volatility (3.2):** using a one-sided HP filter with λ = 5000 to define the "usual" level of volatility is a consequential choice. Its sensitivity should be noted.

### 3.6 Coverage and the claim of exhaustiveness

The conclusion states "we believe the list of measures presented in this paper is exhaustive" (p. 56). This is not accurate and should be removed. Notable categories that are absent or only mentioned in passing include:

- firm-level uncertainty and political risk measured from earnings-call text (beyond the aggregated TPU in Section 2.3);
- firm-level subjective uncertainty surveys (e.g., the Atlanta Fed survey, mentioned only in the introduction) and household probabilistic expectations surveys;
- forecast-disagreement indices more broadly;
- Treasury implied volatility indices commonly used by market participants (e.g., MOVE);
- risk-aversion versus uncertainty decompositions of the VIX (Bekaert, Hoerova, and Lo Duca 2013 is cited but not described);
- cross-sectional dispersion of firm-level outcomes as an uncertainty proxy (footnote 9 only).

Coverage is also uneven. For example:
- the JLN-type and asset-pricing measures receive detailed treatment;
- the stochastic-volatility literature (p. 21) is a single paragraph.

The literature cited is heavily weighted toward Board-staff work and internal notes (FEDS/IFDP Notes). This is understandable given the origin of the paper, but readers would benefit from a more even balance with the external literature.

### 3.7 Section 4 (Knightian uncertainty) needs tightening

- **Relevance.** The section is largely a review of ambiguity-aversion asset pricing models. Its connection to *measurement*, the paper's theme, is limited to Brenner–Izhakian. The authors should state clearly what empirical object an "ambiguity measure" is meant to identify and how it can be separated from risk using data alone. Absent a structural model, a realized-return-based index separates the two only under strong assumptions.
- **Brenner–Izhakian description (pp. 54–55).** The description is hard to follow and appears imprecise. The measure is, as I understand it, based on the *variance of the probabilities* of return bins across days, weighted by their expected probabilities. It is not "the expected product of the conditional expected value of the distribution of returns and the conditional variance of the distribution of returns." The text mentions "60 intervals between −6 and +6 percent" and then "62 bins." It should be clarified that the two extra bins are the tails, and that the mean and variance referred to are those of bin *probabilities*.
- **Inconsistent RV definition.** The contrast with RV ("we average the squared intraday returns") is inconsistent with Section 3.1 and Figure 17, where RV is computed from daily returns.
- **Interpretation of the post-2016 rise.** The claim that ambiguity rose after late 2016 while the VIX was low (p. 55) is interesting. It should be interpreted cautiously, and it would benefit from a comparison with the policy uncertainty indices discussed earlier.
- **Wording.** On p. 52, ambiguity aversion is described as "a powerful contender for rational expectations explanations." The intended meaning is presumably "an alternative to."

---

## 4. Specific and Technical Comments

These are errors or inconsistencies that should be corrected. Several appear substantive.

**Section 2 (news, survey, econometric measures)**

1. **SPF coverage (p. 15).** The SPF is described as asking for probabilistic assessments of "U.S. inflation and 10-year interest rates." To my knowledge, the SPF probability-range questions cover output growth, inflation, and unemployment, not the 10-year yield. Please verify.
2. **EPU country count (p. 4).** The text says "almost 20 other countries," but footnote 1 lists 22 entries, including aggregates.
3. **Units in Figure 8.** The y-axis for conditional *variance* is labeled "percent"; it should be percent squared. The text calls this "inflation uncertainty"; please state whether it is a variance or a standard deviation consistently.
4. **Great Moderation (p. 21).** Characterizing the mid-1980s Great Moderation as a period "mostly [of] macro uncertainty" is puzzling, since that period is usually associated with *declining* macro volatility. Please clarify what Figure 12 shows.
5. **Figure 15 notes.** The notes refer to "euro area core CPI inflation" and "four-quarter ahead." The text and Figure 16 refer to U.S. core CPI over the next 12 months from a monthly specification. One of these is wrong.

**Section 3.1–3.2 (realized and low volatility)**

6. **RV definition (Section 3.1 and Figure 17).**
   - The text defines RV as the "scaled sum of squared daily returns," attributing this to Andersen et al., whose RV uses intraday returns.
   - The Figure 17 note says it "plots the realized variance," while the title and formula refer to volatility.
   - The note's formula ("square root of the sum of daily squared returns over the last 22 trading days") is not annualized, yet the text reports values "over 92 percent."
   
   Please give a precise, consistent definition.
7. **Crisis-probability units (p. 28).** "A 1 percent decrease in volatility below its trend translates to a 1.01 percent increase in the probability of a crisis": clarify percent versus percentage points.

**Section 3.4 (derivatives-based measures)**

8. **Figure 21 units.** The y-axis is labeled "basis points" with a range of 0–4. A 90% interval width for the federal funds rate one year ahead is presumably in *percentage points*. The adjustment "for the level difference in volatility between the federal funds rate and eurodollar rates" should be explained.
9. **Footnote 10 (p. 35).** This states that VXX is "similar to the VIX ... but with a 9-day horizon." VXX is an exchange-traded note tracking short-term VIX futures. The 9-day implied volatility index is a separate CBOE index. Please correct.
10. **French index (p. 35).** The French headline index is the CAC 40, not "CAC 100."
11. **VIX peak (p. 36).** "The VIX reached almost 90 percent" in March 2020 overstates the peak. Please report the exact figure and specify close or intraday.
12. **Option-implied volatility methodology (p. 35).** The paper describes implied volatility as "a weighted average of the price of put and call options," whereas the Figure 22 note describes it as "the weighted average of the implied volatility of options at different degrees of moneyness." These are different statements. The model-free construction weights out-of-the-money option *prices* by 1/K²; please describe it accurately.
13. **Cross-references.**
    - Section 4 (p. 50) refers to "long episodes of low realized and option-implied volatility (See sections 3.2 and 3.4.4)"; 3.4.2 seems intended.
    - Section 3.4.7 (p. 47) refers to the VRP "as with equities (see section 3.4.2)"; the VRP is Section 3.4.3.
14. **Risk reversals (pp. 46–47).**
    - A long risk reversal (long call, short put) does *not* protect against a drop in the exchange rate; it gains from an increase and loses from a decrease.
    - The text on Figure 28 says risk reversals "rose sharply ... indicating increased demand for protection against euro appreciation," while the figure note says the series measures the cost of insurance against euro *depreciation*.
    - Please fix the sign convention and the description.
    - Table A.1 lists the source as Reuters; the figure lists Bloomberg.
15. **Skewness risk premium in Table A.1.** It is described as the "difference between option-implied and expected realized skewness." The text (p. 39) and Figure 24 define it as the difference between upside and downside VRPs. Please reconcile.
16. **Breeden–Litzenberger (p. 40).** The *second derivative* of the call price with respect to strike yields the discounted risk-neutral density. Also, describing Breeden–Litzenberger as a "semiparametric method" (Table A.1) conflates the theoretical result with the authors' interpolation and extrapolation choices.
17. **COVID-era insurance costs (p. 42).** The finding that insuring against a 10% price *increase* became slightly more expensive than insuring against a decrease during COVID-19 is striking. It deserves an explanation (e.g., the level of implied volatility after a large drawdown) rather than a passing remark.
18. **Repetition.** The Datta, Londono, and Ross methodology is described twice almost verbatim (Sections 3.4.4 and 3.4.8); consolidate.

**Section 4 (ambiguity)**

19. **Figure 30.** The text says "On the left ... On the left," while the notes refer to "top" and "bottom." Please align.

**Figures and Table A.1 (general)**

20. **Event annotations.** Many figures annotate events chosen ex post. A brief caveat about narrative selection of events would be appropriate.
21. **Table A.1 figure references.** The low-volatility entry lists only Figure 19, though Figure 18 is also relevant. In general, Table A.1 would benefit from the additional columns suggested in Comment 3.4.

**Editorial**

22. Typos include "uncertianty" (p. 50), "pplicy" and "aned" in the references, "Morever" (p. 47), and "This a useful tool" (p. 23). The De Pooter et al. citation is formatted inconsistently ("De Pooter, M. and Favara, G. and ..."). Several "forthcoming" and "mimeo" references should be updated.

---

## 5. Presentation

The paper is generally clearly written and the figures are informative. The per-measure structure makes the paper easy to use as a reference. However:

- Section titles and the abstract promise synthesis ("What is certain"), but most subsections end without stating what the reader should conclude about the measure's appropriate use. A short "when to use / caveats" paragraph per measure, or a summary column in Table A.1, would add considerable value.
- The intended audience shifts between policymakers (descriptions of event-driven spikes) and researchers (methodological detail). Clarifying the audience would help calibrate the level of detail.
- The COVID-19 material is a selling point but is scattered. A short concluding section comparing how each family of measures behaved in spring 2020 would be a natural capstone.

---

## 6. Conclusion

This is a useful and broad catalogue of uncertainty measures. Its coverage of derivatives-based indicators is a genuine contribution relative to existing surveys. To merit publication as a survey article, the paper should:

1. introduce a conceptual framework at the outset that distinguishes the economic objects being measured;
2. provide at least some systematic comparative evidence for its headline lessons, or temper them;
3. treat identification and measurement limitations more even-handedly;
4. report real-time availability, horizon, and frequency systematically; and
5. correct the technical inaccuracies listed above, particularly those concerning risk reversals, the VXX, Figure 21 units, the RV definition, the Figure 15 notes, the SPF description, and the Brenner–Izhakian measure.

I would be glad to see a revised version.