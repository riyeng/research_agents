# Referee Report

**Manuscript:** "What is Certain about Uncertainty?" (Federal Reserve Board IFDP No. 1294)
**Authors:** Cascaldi-Garcia, Sarisoy, Londono, Rogers, Datta, Ferreira, Grishchenko, Jahan-Parvar, Loria, Ma, Rodriguez, and Zer

---

## 1. Summary of the Paper

This paper is a survey/taxonomy of measures of risk, uncertainty, and volatility used in macroeconomics and finance. It is not an empirical or theoretical contribution in the conventional sense: there are no new estimates, no new identification strategy, and no new theoretical results. Rather, the paper catalogs a large number of existing indicators, explains in brief how each is constructed, plots each series against a timeline of notable events (with special attention to the COVID-19 episode of early 2020), and summarizes what the source literature has found about each measure's relationship to macroeconomic and financial outcomes.

The organizing structure has three parts:
- **Section 2** — news-, survey-, and econometric-based measures: EPU (Baker, Bloom, and Davis, 2016), MPU (Husted, Rogers, and Sun, 2020), TPU (Caldara et al., 2019a), the World Uncertainty Index (Ahir, Bloom, and Furceri, 2018), Geopolitical Risk (Caldara and Iacoviello, 2018), survey-based macro and inflation uncertainty (Scotti, 2016; Grishchenko, Mouabbi, and Renne, 2019), econometric macro/financial uncertainty (Jurado, Ludvigson, and Ng, 2015; Carriero, Clark, and Marcellino, 2018; Cascaldi-Garcia, 2019; Londono, Ma, and Wilson, 2019), and quantile-regression-based growth-at-risk and inflation-at-risk (Adrian, Boyarchenko, and Giannone, 2019; Caldara et al., 2020; Lopez-Salido and Loria, 2019).
- **Section 3** — asset-market measures: realized volatility, "low volatility" as a crisis predictor (Danielsson, Valenzuela, and Zer, 2018), cross-sectional return moments (Bloom, 2009; Ferreira, 2018), and a long set of derivative-implied measures (equity implied vols, variance and skewness risk premia, option-implied densities for indexes, single names, swaptions, FX, and WTI crude).
- **Section 4** — Knightian uncertainty and ambiguity aversion, culminating in the Brenner and Izhakian (2018) realized-ambiguity index.

The paper's stated "broad lessons" (pp. 2–3) are: (i) the source/nature of uncertainty matters and should be defined carefully; (ii) each measure is intrinsically limited to a particular object and horizon (the VIX is a 30-day equity-market object, not a general uncertainty gauge); (iii) uncertainty has first-order real effects whose magnitude depends on type; and (iv) uncertainty spills over across sectors and countries, suggesting a sizeable global component.

---

## 2. Overall Assessment

This is a useful, well-executed *reference document*. As a Fed IFDP — i.e., as a resource for staff, policymakers, and researchers entering the area — it has genuine value and I would expect it to be widely consulted and cited. The breadth is impressive, the construction descriptions are generally accurate and at the right level of detail, Table A.1 is an excellent one-page map of the field, and the decision to plot every series against a common event timeline is a real service to readers.

However, judged as a *scholarly survey* for a refereed economics journal — the standard I take to be relevant if the authors intend to place this in, say, the *Journal of Economic Literature*, *Annual Review of Economics*, or a similar outlet — the paper falls short in one central respect: **it catalogs but does not synthesize or adjudicate.** The title promises an answer to "what is certain about uncertainty," and the introduction promises "lessons," but the body of the paper delivers a sequence of largely self-contained descriptions in which the authors report what each source paper claims without confronting those claims against one another or against known criticisms. The reader emerges knowing that many measures exist and that each source paper found its own measure to matter; the reader does not emerge knowing which measures are most reliable, where they conflict, or what the field's genuine points of consensus and disagreement are.

My recommendation is **major revision**, with the specific goal of converting the paper from a catalog into an assessment. I detail below.

---

## 3. Importance and Originality of the Question

The topic is important and timely, and the demand for such a guide is real. The proliferation of uncertainty indices over the last decade has outrun the field's ability to keep them straight, and a document that systematically compares construction, coverage, frequency, and real-time availability fills a genuine gap.

Originality is, appropriately, limited — this is a survey. But two features could have been made more original and are not:

1. **The paper's own comparative content is thin.** Figure 1 (p. 2) is the only figure in the paper that plots multiple measures from different families on a common normalized scale, and it does so for only four series. Figure 9 compares JLN and EPU; Figures 6 and 7 plot GPR and Scotti against the VIX. That is essentially the extent of cross-measure comparison. The paper could easily have added (i) a full correlation matrix across all measures at common frequency (and subsample correlation matrices — pre-2008, post-2008, 2020); (ii) a principal-components decomposition to substantiate the claim of a "sizeable global component to uncertainty" (p. 3) and to address the stated open question about "a more structured understanding of the interconnection among uncertainty measures" (p. 56); (iii) a common-sample horse race in a fixed VAR or predictive regression. These are low-cost additions given that the authors already assembled the data to draw the figures, and they would transform the contribution.

2. **The "lessons" are asserted rather than derived.** Take lesson (iii), that "uncertainty has first-order effects, and these effects differ depending on the type of uncertainty" (p. 3). This is supported only by citation to a list of papers, each using different samples, identification schemes, and outcome variables. Different point estimates across papers with different designs are not evidence that effects differ by type. The paper's own framework is well suited to testing this properly, and does not.

---

## 4. Relationship to the Existing Literature

Coverage is broad and the citations are current as of mid-2020. Notable strengths include: the real-time versus ex-post JLN discussion (Section 2.7, Figure 10), the growth-at-risk and inflation-at-risk material (Sections 2.8), and the derivative-implied section (3.4), which is more thorough and technically careful than most treatments available to non-specialists.

**Gaps and imbalances:**

- **Critical literature is almost entirely absent.** The paper reports source-paper findings without reporting the substantial body of work questioning them. Most conspicuously, the identification debate around uncertainty shocks — whether uncertainty is an exogenous impulse or an endogenous response to first-moment news — is central to the entire field and is mentioned only in passing. Ludvigson, Ma, and Ng (2019) is cited (p. 3, p. 18) but its title ("Exogenous Impulse or Endogenous Response?") and its conclusion that *financial* uncertainty is plausibly a shock while *macro* uncertainty is largely an endogenous response are never actually discussed. Similarly, Cascaldi-Garcia (2019) is cited (p. 21) for the finding that "macro and financial uncertainties endogenously react to expected future changes in the technological level of the economy," which directly undercuts the causal language used elsewhere in the paper — but the tension is not flagged. This is the single most important omission.

- **Measurement-validity critiques of EPU are not engaged.** EPU is given the most prominent placement (Section 2.1, Figure 2 with six panels). The reader is told nothing about the well-known concerns: sensitivity to keyword choice; the confound between "uncertainty about policy" and "news about policy" or simply "volume of policy discussion"; the role of newspaper composition and declining print volumes over the sample; the fact that the U.S. index mixes three conceptually distinct components (news counts, tax-provision expirations, forecaster disagreement) with ad hoc weights while the ~20 foreign indexes use only the first (p. 4). The last point deserves explicit discussion since it means U.S. and foreign EPU are not comparable objects, yet they are plotted side by side in Figure 2 and aggregated into a "global EPU."

- **Forecaster disagreement ≠ uncertainty.** Section 2.6 (p. 15) states the distinction correctly and clearly — this is a strength. But the paper does not then apply the distinction back to EPU, whose third U.S. component *is* forecaster dispersion (p. 4). Nor does it note that the evidence on whether disagreement and subjective uncertainty even co-move is mixed.

- **Structural/theoretical literature is underweighted relative to the measurement literature.** Fernández-Villaverde and Guerrón-Quintana (2020) and Bloom (2014) are cited once each, in a single sentence (p. 3). The reader learns almost nothing about *why* we should expect uncertainty to matter — real options/wait-and-see, financial frictions and risk premia, precautionary saving, Oi-Hartman-Abel growth-options effects — and therefore has no framework for judging which measure is the right one for which question. A survey that is silent on mechanism cannot help the reader choose a measure, because the choice of measure should be dictated by the mechanism under study.

- **Some missing strands.** Firm-level and micro-data uncertainty (beyond the brief Altig et al. (2020) and Bachmann-Bayer mentions), uncertainty in emerging markets and its interaction with capital flows, and the macro-finance literature on higher-order beliefs receive little or no attention. Given that the paper claims the list "is exhaustive" (p. 56), these omissions should either be filled or the claim softened.

---

## 5. Conceptual Framework

**Strengths.** The most valuable conceptual contributions are:
- The taxonomy itself and its realization in Table A.1, which classifies by outcome, type, methodology, and source. This is genuinely helpful.
- The clear statement that measures are horizon- and object-specific (lesson (ii), p. 2), with the VIX–EPU divergence after the 2016 election used as an illustration.
- The risk-neutral versus physical distinction in Section 3.4 (pp. 31–32), which is stated with unusual clarity and correctly warns that derivative-implied moments commingle beliefs and preferences.
- Section 4's treatment of Knightian uncertainty and the Bayesian-versus-ambiguity contrast in Figure 30.

**Weaknesses.**

- **No organizing conceptual scheme.** The taxonomy is by *method of construction*, which is the least interesting dimension for a user. A more useful classification would cross-cut: (a) *object* — what is uncertain (output, inflation, policy, asset payoffs)? (b) *concept* — conditional second moment, tail/downside risk, disagreement, ambiguity, risk premium? (c) *agent* — whose uncertainty is it (households, firms, forecasters, marginal investor, econometrician)? (d) *horizon*; (e) *real-time availability*. The current organization means that objects as conceptually different as the conditional variance of a forecast error (JLN), the price of insurance (variance risk premium), and the volume of newspaper discussion (EPU) sit on the same footing.

- **The key conceptual distinction between "uncertainty" and "the price of risk" is stated and then abandoned.** The paper correctly notes that the VIX embeds a risk premium and that the variance risk premium is a preference object often used as a risk-aversion proxy (pp. 32, 37–38). But the VIX and RV are then routinely used throughout as comparison benchmarks for "uncertainty" (Figures 1, 6, 7, 29, 31) without re-flagging the caveat. A reader who skims will take away the opposite of what Section 3.4 teaches. Bekaert, Hoerova, and Lo Duca (2013), which the paper cites, is precisely about separating uncertainty from risk aversion within the VIX; this deserves more than a parenthetical.

- **Risk versus uncertainty is deferred to the last section, which weakens the whole paper.** Section 4 opens with "So far, we have treated risk and uncertainty interchangeably" (p. 50). This is honest but it means the reader has waded through 49 pages without a definition of the paper's central objects. The Knightian distinction — and more generally the distinction between known-distribution risk, parameter/model uncertainty, and ambiguity — should appear in Section 1 as part of a conceptual roadmap, with each subsequent measure explicitly located within it.

- **Section 4's placement of ambiguity is confused in places.** The claim on p. 50 that rational-expectations models "have difficulty explaining several salient features of financial asset prices jointly," with the examples given as "the low volatility of interest rates, long episodes of low realized and option-implied volatility ..., and equity total, upside, and downside variance risk premiums," conflates puzzles of very different character. Low interest-rate volatility is not obviously a puzzle in the same sense as the sign and magnitude of the variance risk premium. And the assertion that Bekaert-Engstrom and Feunou et al. "assume distinct dynamics for positive- and negative-valued movements in consumption growth" and that this is "hard to justify based on statistical evidence" is asserted without support; asymmetric consumption dynamics have at least some empirical backing. This paragraph reads as advocacy for the ambiguity approach rather than assessment.

---

## 6. Data and Measurement

Because the paper is a survey, the "data" are the assembled indices themselves. Handling is generally competent, but several issues should be addressed.

- **Normalization in Figure 1.** All four series are "normalized for the period Jan/85 to Dec/19," and the TPU and EPU series are shown as 12-month moving averages while JLN and the VIX apparently are not. Comparing smoothed to unsmoothed series will mechanically make the smoothed ones look less spiky, which then feeds directly into the paper's characterization (p. 19) that "the JLN index is more persistent and exhibits fewer spikes than the EPU index" (Figure 9 — is EPU smoothed there or not?). Please state the transformations explicitly in every figure note, apply them uniformly, and show unsmoothed versions.

- **Sample-dependence of normalization.** Standardizing over 1985–2019 means that the 2020 COVID readings are expressed in units defined by a sample that excludes them. For EPU the base period is 1985–2009 with mean 100 (p. 4); for WUI it is a GDP-weighted word share; for JLN it is a conditional standard deviation in natural units. These are not comparable, and the paper's repeated cross-measure statements ("uncertainty spiked ... concurrently with COVID-19," p. 1) cannot be quantitatively assessed. A table of standardized 2020Q1–Q2 peak values in common units would help.

- **Real-time versus ex-post availability is the paper's best measurement insight and should be systematized.** Section 2.7 and Figure 10 show that the real-time JLN index behaves very differently from the vintage-final series — falling between 2000 and 2008 while the ex-post series rose, and peaking ~40% rather than ~80% above the 2000 base. This is an important and underappreciated point. But it is made for exactly one measure. Table A.1 should contain a column indicating, for every measure: publication lag, whether it is revised, and whether a real-time vintage exists. Measures such as Scotti (2016) (built from Bloomberg consensus at data-release time) and the derivative-implied measures are genuinely real-time; the JLN family, the quantile-regression measures (which depend on vintage GDP and NFCI), and the cross-sectional moment measures are not, or only partly so.

- **The "Access World News database of over 2,000 U.S. newspapers"** is invoked for EPU subindexes (p. 5) while the headline index uses 10 newspapers (p. 4). The implications of switching the corpus for the comparability of headline and category indexes are not discussed.

- **Individual-stock risk-neutral densities (Section 3.4.5).** The paper correctly notes that single-name options are thin, largely American-style, and clustered near the money (p. 42), and describes the Aramonte et al. (2019) CDS-blending approach. It would be worth stating explicitly that the American-exercise feature requires an early-exercise adjustment before Breeden-Litzenberger applies, which the current text elides.

- **Option-implied density estimation (Sections 3.4.4, 3.4.8).** The description is good and the caveats are appropriately flagged: interpolation in implied-vol space, smoothing splines, constant-vol tail extrapolation, horizon interpolation across expiries, and the footnote-13 acknowledgment that interpolated prices may violate no-arbitrage. Two additions would help: (i) how much do reported tail probabilities (e.g., the "cost of insurance" series in Figure 25) move under alternative tail assumptions — this is a first-order sensitivity, since the constant-vol assumption is doing all the work in the region of interest; (ii) the "quantile moments" defined in footnote 15 are nonstandard and should be defined in the text with a brief justification.

- **Danielsson, Valenzuela, and Zer (2018) "low volatility."** Using a one-sided HP filter with λ = 5000 on annual data (Figure 18 note) is a strong choice; the HP filter's end-point behavior is a known problem for real-time crisis prediction, and the results are likely sensitive to λ. Since the whole point is out-of-sample crisis prediction, sensitivity to the trend extraction deserves a sentence. Also, the reported effect — "a 1 percent decrease in volatility below its trend translates to a 1.01 percent increase in the probability of a crisis" (p. 28) — is stated ambiguously. Percentage points of probability? Proportional increase in a base rate? And conditional on the 5-year window, which is selected as the horizon at which the effect is largest, raising a multiple-testing concern that should be noted.

---

## 7. Empirical Strategy, Identification, and Inference

The paper conducts no original estimation, so this section concerns how the surveyed evidence is characterized.

- **Causal language is used too freely.** Examples: "higher policy uncertainty can lead to lower investment, output, and employment" (p. 5); "increases in both measures of TPU reduce business investment, which declines between 1 to 2 percent for about a year" (p. 12, from bivariate VARs); "a one-standard deviation increase in the WUI index generates a statistically significant decrease in output, which peaks at around 1.4 percent 10 quarters after the shock" (p. 14); "increased geopolitical risk leads to declines in real activity" (p. 14); "increases in the JLN index are associated with large declines in U.S. real economic activity" (p. 19); "shocks to financial skewness have sizable effects on economic activity" (p. 31). The last two are appropriately hedged or qualified; the others are not. In every case the underlying identification rests on timing/recursiveness assumptions in small VARs, and in several cases the source paper's own authors are more careful than this survey is. Given that the paper *itself* cites evidence (Ludvigson-Ma-Ng; Cascaldi-Garcia) that uncertainty measures respond endogenously to first-moment news, the causal phrasing is not defensible. Please systematically distinguish "is associated with" from "causes," and add a subsection on identification in the uncertainty literature.

- **No discussion of inference problems.** The surveyed literature is rife with (a) generated-regressor problems — JLN, Scotti, the quantile-regression conditional moments, and the variance risk premium are all *estimated* objects entered as regressors, with estimation uncertainty typically ignored; (b) persistent regressors in predictive regressions (variance risk premium predicting returns — Stambaugh bias, Hodrick standard errors); (c) overlapping observations (12-month-ahead average growth/inflation in Sections 2.8); (d) specification search across many candidate measures and horizons. None of these is mentioned. For a survey whose purpose is to guide users, a short subsection on "inference pitfalls when using constructed uncertainty measures as regressors" would be among the most valuable additions the authors could make.

- **The variance risk premium construction in Figure 23 is problematic as described.** The note states that expected realized variance is "calculated as an in-sample forecast of realized variance using the one-month-lagged realized variance, the square of the VIX, the square of each country's option-implied volatility, and two measures of RV that rely heavily on recent stock returns." Two concerns: (i) including the *squared option-implied volatility* on the right-hand side of the forecast for expected physical variance, and then subtracting the fitted value from the squared implied vol to obtain the premium, mechanically ties the constructed premium to the implied-vol series; (ii) an *in-sample* fit over a period including 2008 and 2020 makes the resulting series not usable in real time and subject to look-ahead. Please clarify and, if possible, show an out-of-sample/expanding-window version.

- **Descriptive claims about figures are sometimes not visibly supported.** Several passages assert patterns the reader must take on faith at the plotted resolution — e.g., that the term structure of U.S. inflation uncertainty "became downward-sloping lately relative to the periods of upward-sloping or flat term structure ... a decade earlier" (p. 17), attributed to the FOMC's January 2012 longer-run inflation statement. This attribution is a causal claim based on two snapshot dates (January 2008 and April 2020) in the bottom-left panel of Figure 8. Either provide the full time-varying slope series with a break test, or drop the attribution to "likely driven by" the 2012 statement.

- **Figure 29's bimodality interpretation** (p. 49) is a good illustration of what densities add beyond moments, but the two-scenario narrative ("either the Saudi facilities would recover quickly ... or the higher risk premium ... would remain") is imposed rather than tested, and bimodality in Breeden-Litzenberger densities is a known artifact risk of interpolation. A sensitivity check under an alternative interpolation would strengthen the claim considerably.

---

## 8. Do the Results Support the Conclusions?

Partially.

- **Lesson (i)** — the nature of risk matters and should be carefully defined — is well supported by the paper's own event-by-event narrative and by Figure 1 (financial uncertainty but not macro uncertainty spiking around the dot-com episode; TPU spiking only in 2018–19). Good.

- **Lesson (ii)** — measures are limited by construction to particular objects and horizons — is the paper's strongest and best-supported claim. The VIX/EPU divergence after 2016 and the 30-day-horizon caveat (pp. 36–37) are convincing. The variance-swap discussion and the swaption term-structure material (Figures 26, 27) reinforce it well.

- **Lesson (iii)** — uncertainty has first-order effects that differ by type — is *not* established by the material presented. The evidence is a list of studies with incommensurable designs. Given the endogeneity literature that the paper itself cites, "first-order effects" is too strong. This needs either a common-sample demonstration or substantial softening.

- **Lesson (iv)** — substantial spillovers and a "sizeable global component" (p. 3) — is asserted on the basis of three cited papers and Figure 11 (U.S. versus foreign REU). The paper has the data to test this directly via a factor decomposition across its own assembled measures. As written, this conclusion is under-supported.

- **The title's promise is not met.** "What is Certain about Uncertainty?" sets up an adjudication that the paper does not deliver. Either deliver it, or retitle.

---

## 9. Robustness, Alternative Explanations, External Validity

- **Robustness is essentially absent** because there is no original estimation. But a survey can still report robustness *of the surveyed findings*: which results replicate across measures, samples, and specifications? Rogers and Xu (2019) is the one place where a horse-race across measures is invoked (pp. 3, 8, 19–20), and the finding that the real-time JLN index forecasts "notably worse than the original measure" (p. 20) is exactly the kind of critical synthesis the rest of the paper needs. Please expand this into a dedicated section reporting, in one table, relative forecasting/explanatory performance across measures for a common set of outcomes.

- **Alternative explanations for the news-based indices** are not considered. If EPU rises, is that because uncertainty rose, because policy became more salient, because the *level* of expected policy changed, or because newspapers changed? The paper should discuss what is known about discriminating among these.

- **COVID-19 as a stress test.** The paper repeatedly uses the March–April 2020 episode as validation. But COVID is arguably the hardest case for several of these measures: a known, common, exogenous shock with enormous first-moment content, which mechanically inflates any measure built on news volume, forecast dispersion, or realized volatility. The paper could use the episode much more sharply — for example, by asking which measures moved *first*, which moved *most* relative to their own history, and which were informative *conditional on* the first-moment news. As written, COVID is used as decoration rather than as a diagnostic. Note also that the sample ends in mid-2020, so any conclusions about the episode are provisional; this should be stated.

- **External validity across countries.** The paper notes Ahir et al.'s stylized facts that uncertainty is higher in developing economies and more synchronized among advanced economies (p. 13). But it does not discuss whether the *measures* are comparable across countries — newspaper markets, press freedom, financial market depth (which determines whether derivative-implied measures are even available: note the very short list of countries in Section 3.4.2, p. 35), and data availability for econometric measures all differ enormously. Since a major use case for this document will be cross-country work, a subsection on cross-country comparability is warranted.

---

## 10. Clarity, Organization, and Presentation

**Strengths.** The writing is clear at the sentence level and largely free of jargon. The construction descriptions are pitched well for a non-specialist reader. Table A.1 is excellent. The consistent figure-note format (measure, construction, source) is good practice. The derivative-implied section (3.4) is a notably clear exposition of material that is usually presented opaquely.

**Problems.**

1. **Structure is additive, not argumentative.** Sections 2.1–2.8 and 3.1–3.4.8 read as independent entries. There are almost no forward or backward links except occasional cross-references. The paper would be much stronger with (a) a conceptual framework section following the introduction, (b) short synthesis paragraphs closing each of Sections 2, 3, and 4, and (c) a genuine comparative section before the conclusion.

2. **Section-length imbalance.** Section 3.4 (derivative-implied) occupies roughly a third of the paper and has eight subsections, while the entire structural/mechanism literature gets two sentences. The allocation reflects the authors' comparative advantage rather than the field's center of gravity. At minimum, add a mechanism subsection.

3. **Figures.**
 - Many figures are reproductions from source papers at inconsistent scales, units, and sample periods, defeating comparison. Where possible, redraw on common axes and samples.
 - Axis labels and units are frequently missing or wrong. Figure 21's y-axis is labeled "basis points" with values 0–4 — these must be percentage points, not basis points. Figure 8's y-axis is labeled "percent" for a *conditional variance* — percent of what? Please state units precisely.
 - Figure 2 has six panels spanning two pages with no common scale, and the U.S. and foreign indexes are not constructed the same way (three components versus one); this should be flagged in the note.
 - Figure 30's note says "the blue lines show the Bayesian probability ... (top)" and "(bottom)," while the text (p. 53) says "On the left, we report ..." and then "On the left, we plot ..." — the second should presumably be "on the right," and the left/right versus top/bottom descriptions conflict. Please fix.
 - Figure 31's ambiguity index is "rescaled (multiplied by 10) so that its magnitude is comparable to VIX values." An arbitrary rescaling chosen for visual comparability invites over-reading; state that the levels are not comparable in any economic sense.
 - Figure 15's note refers to "average four-quarter ahead **euro area** core CPI inflation" while the figure and surrounding text concern the **United States**. This is an error.
 - Figure 17's note says "plots the realized **variance** values" while the axis and text concern realized **volatility** (square root). Fix.

4. **Errors and inconsistencies to correct.**
 - p. 35: "France (CAC 100)" — the index is the CAC 40.
 - p. 1: "the dot.com bubble of the late 90's" — write "dot-com."
 - p. 35, footnote 10: the VXX ETN tracks a rolling one-month VIX futures position; describing it as "similar to the VIX ... but with a 9-day horizon" is not accurate as stated. Please correct or drop.
 - p. 21: "as in the the Great Moderation, mid-1980s" — duplicated "the"; also, characterizing the mid-1980s Great Moderation as a period of high *macro* uncertainty needs explanation, since the Great Moderation is defined by *low* volatility. Presumably the reference is to the onset period; clarify.
 - Section 2.8: "The value-at-risk (VaR) is defined ... as a threshold such that the probability of a specific outcome not exceeding this threshold is equal to a desired level." Conventionally VaR is a loss threshold with a *tail* probability; as written this is the quantile function, which is fine, but the convention should be stated explicitly to avoid sign confusion.
 - p. 23 and Figure 13 note: "average GDP growth between April 2020 and March 2021" for the 2020-Mar vintage — but the vintage information set as of March 2020 would not include March data. Clarify the timing convention.
 - Reference list: Husted, Rogers, and Sun appears as both (2016) and (2020); Figure 3's source is given as the 2016 note while the text describes the 2020 paper. Please make sources consistent. De Pooter et al. is alphabetized under "De Pooter, M. and Favara, G. and ..." — fix the entry formatting. "Hodrick, J., R., and Prescott, C., E." has garbled initials. Several entries are listed as "(forthcoming)"; update where possible.
 - p. 56: "we believe the list of measures presented in this paper is exhaustive" — no survey of this field can be exhaustive; soften.

5. **Table A.1** should add columns for: sample start date, frequency, geographic coverage, publication lag/real-time availability, whether revised, and a one-line statement of the *concept* measured (conditional second moment / tail risk / disagreement / risk premium / ambiguity). This would make the table the single most useful page in the paper.

---

## 11. Specific Suggestions, in Priority Order

**Essential for revision:**

1. Add a conceptual framework section (new Section 2) that (a) defines risk, uncertainty (in the conditional-second-moment sense), tail risk, disagreement, risk premia, and Knightian uncertainty/ambiguity at the outset; (b) lays out the main theoretical mechanisms by which each could affect real and financial outcomes; and (c) provides a mapping from mechanism to appropriate measure. Move the Knightian material from Section 4 into this framework, retaining Section 4 for the ambiguity *measurement* discussion.

2. Add a genuine comparative section with the authors' own analysis: full and subsample correlation matrices across measures; a principal-components/factor decomposition; and a common-sample predictive horse race for a small set of outcomes (IP growth, investment, employment, equity returns, credit spreads) at several horizons. This is the single highest-return addition and the data are already in hand.

3. Add an identification-and-inference subsection covering: endogeneity of uncertainty to first-moment news; generated-regressor problems; persistent and overlapping regressors; and specification search. Systematically revise causal language throughout to match what the underlying designs can support.

4. Systematize real-time availability. Add columns to Table A.1 and, where feasible, extend the Rogers-Xu real-time exercise to at least the quantile-regression measures and Scotti's index.

5. Engage the critical literature on the major measures, especially EPU (keyword sensitivity, uncertainty versus salience versus level, corpus changes, incommensurability of U.S. and foreign versions) and the VIX (uncertainty versus risk aversion).

**Desirable:**

6. Add a subsection on cross-country comparability of measures.
7. Use COVID-19 as a diagnostic rather than an illustration: rank measures by relative-to-own-history peak, by timing, and by information content conditional on first-moment news.
8. Add sensitivity discussion for the option-implied densities (tail assumptions) and for the low-volatility measure (HP λ, horizon selection).
9. Expand treatment of firm-level and survey-based micro uncertainty (Altig et al.; Bachmann et al.), which is where much of the recent action is.
10. Reconsider the title, or deliver on it.

**Editorial:** correct all items listed in §10.4; standardize figure axes, units, and transformations; harmonize notes; expand Table A.1.

---

## 12. Conclusion

This paper performs a real service. The breadth of coverage, the clarity of the construction descriptions, the uniform figure treatment, and Table A.1 make it an excellent reference for anyone needing to know what uncertainty measures exist and roughly how they are built. Sections 2.7 (real-time versus ex-post JLN), 2.8 (growth-at-risk and inflation-at-risk), and 3.4 (derivative-implied measures) are particularly strong, and the second stated lesson — that measures are intrinsically object- and horizon-specific — is both important and convincingly demonstrated.

The paper's limitation is that it is a catalog where the title, introduction, and the field's needs all call for an assessment. It reports each source paper's claims on that paper's own terms, without confronting them against one another, without engaging the substantial critical literature, and without exploiting the authors' own assembled dataset to establish the comparative and synthetic claims made in the introduction. The causal language used to describe the surveyed evidence is stronger than the underlying identification supports, and this is in tension with evidence the paper itself cites.

The good news is that the fixes are largely additive rather than reconstructive, and the authors are unusually well placed to make them: the data are assembled, the literature is mastered, and the writing is clear. A revision that adds a conceptual framework, a comparative empirical section, and an honest treatment of identification and inference would turn a useful reference document into a genuinely important survey.

**Recommendation: Major revision.**