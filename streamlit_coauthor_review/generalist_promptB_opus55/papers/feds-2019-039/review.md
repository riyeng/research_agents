# Referee Report

**Manuscript:** "The Role of U.S. Monetary Policy in Global Banking Crises" (Durdu, Martin, and Zer; FEDS 2019-039)

---

## 1. Summary

The paper asks whether U.S. monetary policy affects the probability of systemic banking crises abroad, and whether the effect depends on how a country is linked to the United States versus the rest of the world.

**Data and setup.** The authors assemble an unbalanced annual panel of 69 countries over 1870–2010. The dependent variable is the Reinhart–Rogoff banking-crisis start indicator (239 crises). U.S. policy is proxied by the change in a U.S. short-term rate from the Jordà–Schularick–Taylor database. For 1990–2010, the authors also use the Gertler–Karadi, Rogers–Scotti–Wright, and Romer–Romer shocks.

**Exposure measures.** Exposure is split into two types:
- *Direct exposure:* trade with the U.S. as a share of total trade, a Frankel–Romer-style gravity "instrument" for this share, and (post-1990) net USD debt liabilities.
- *Indirect exposure:* trade openness, its gravity counterpart, and (post-1970) the Chinn–Ito index.

**Specifications.**
- Panel logit regressions with country and year fixed effects (Eq. 3) interact exposure with the U.S. policy measure.
- A linear capital-flow regression (Eq. 4) is offered as evidence on the transmission channel.

**Main findings.**
- The contemporaneous interaction is positive and significant for direct trade exposure (Table 2, cols. I–II).
- The interaction is negative or insignificant for openness (cols. III–IV).
- Results are broadly similar with high-frequency/narrative shocks (Table 4).
- Tightening reduces portfolio flows to directly exposed countries (Table 3).
- The effect is concentrated in emerging markets (Table 5).

The authors conclude that U.S. policy spillovers to financial stability are "not uniform" and depend on the nature of linkages with the U.S.

**Overall assessment.** The question is first-order and policy-relevant, and the long historical panel is a potentially valuable asset. In its current form, however, the paper does not deliver credible identification of the effect it claims. The key concerns are:
- the "gravity instrument" is used in a way that does not address endogeneity and largely reduces to geographic proximity to the U.S.;
- U.S. policy changes are not plausibly exogenous over most of the sample, and the interaction design does not purge correlated global shocks;
- the proposed sudden-stop mechanism is asserted rather than tested;
- there are several internal inconsistencies in the tables and variable definitions;
- the economic magnitudes are not correctly computed or communicated.

I view the paper as requiring a major revision before it could be considered for a good field journal.

---

## 2. Importance, originality, and relation to the literature

**Strengths**
- Linking the global-financial-cycle literature (Rey; Bruno–Shin; Jordà et al. 2018) to the early-warning/crisis-determinants literature (Demirgüç-Kunt–Detragiache; Kaminsky–Reinhart; Schularick–Taylor) is a sensible and useful bridge.
- The distinction between bilateral exposure to the center country and multilateral integration is a potentially original angle. It could reconcile the competing views on integration and crisis vulnerability discussed in the introduction (Stiglitz vs. Cavallo–Frankel).

**Weaknesses**
- **Missing closely related work.** Several strands should be engaged directly:
  - Work on the transmission of base-country interest rates to peripheries under alternative exchange-rate regimes (the trilemma literature of Obstfeld, Shambaugh, and Taylor; di Giovanni and Shambaugh on foreign interest rates and domestic output).
  - Jordà, Schularick, and Taylor's use of trilemma-based exogenous variation in interest rates to study credit and crises, which is methodologically very close.
  - Analyses of the foreign effects of U.S. rate increases (e.g., Iacoviello and Navarro, a Federal Reserve Board paper).
  - Miranda-Agrippino and Rey's VAR evidence on U.S. monetary policy and the global financial cycle.
  - The older crisis literature linking foreign (center-country) interest rates to currency and banking crises, e.g., the Frankel–Rose currency-crash work and Eichengreen–Rose-type banking-crisis studies.

  Positioning the contribution relative to these is necessary to establish originality.
- **Mischaracterized contribution.** The introduction says the paper "fills the gap" between local-policy/financial-stability work and the global-financial-cycle literature. But the paper's actual contribution is an interaction coefficient in a reduced-form crisis regression, and the claim should be calibrated accordingly.
- **Unanswered question.** The introduction poses a question: does U.S. tightening reduce crisis risk by reining in booms (a leaning-against-the-wind channel), or raise it via sudden stops? The authors state that "the latter effect dominates." The reduced form cannot separate these, however. A net positive coefficient is consistent with both channels operating, and nothing in the paper tests the boom channel (no credit variable appears anywhere).

---

## 3. Conceptual framework

The hypothesis (Section 3) is that "U.S. monetary policy affects a country's financial system only to the extent that the country has direct linkages with the United States." Several conceptual points need sharpening.

1. **Trade share is a questionable measure of "direct exposure."** `UStradeIntensity` is trade with the U.S. divided by *total* trade. A nearly closed economy whose small trade is mostly with the U.S. scores high; a very open economy with a modest U.S. share scores low even if its absolute U.S. exposure (U.S. trade/GDP) is larger.
   - Exposure to U.S. demand and to U.S. financial conditions scales with U.S. trade relative to GDP, not with the composition of trade.
   - The authors should justify the share measure or use U.S. trade/GDP. They should also show results with both direct and indirect measures entering jointly (see Section 5.6).

2. **The interpretation of the openness results is speculative.** The negative interaction with openness (Table 2, col. III; Table 4, cols. X–XV) is interpreted as diversification, or as open economies being "immediate beneficiaries of the funds flowing from those other countries" (p. 12), with an "orderly correction" lowering crisis risk.
   - None of these stories is tested.
   - If reallocation toward open-but-not-U.S.-linked economies is the mechanism, the capital-flow regression should show *inflows* to these countries upon U.S. tightening. Table 3 (cols. IV–VI) shows insignificant, mostly negative coefficients instead.

3. **USD-debt and trade linkages are lumped together.** Trade linkages (a real channel: U.S. demand) and USD-denominated liabilities (a balance-sheet/currency-mismatch channel) operate very differently. Both are treated as "direct exposure." The paper would gain from a clearer framework that generates distinct predictions for each channel and for the role of the exchange-rate regime.

4. **The hegemon assumption is anachronistic before WWII.** For most of 1870–1913 the U.S. had no central bank, and sterling, not the dollar, was the center currency. The premise that the U.S. is "the hegemon country" throughout 1870–2010 needs justification. Alternatively, the authors could use the UK (Bank Rate) as the center country before WWI or WWII and test whether "exposure to the center" generalizes.

---

## 4. Data and measurement

1. **U.S. policy measure: inconsistent definitions and historical availability.**
   - The variable is described variously as:
     - the change in "U.S. 3-month Treasury rates" (pp. 3, 11; Table 2 note);
     - the change in "3-month federal funds rates" (Table 1 note);
     - the change in "US short-term interest rates from the Jorda et al. (2017) database" (Appendix A).
   - Three-month Treasury bills did not exist before 1929 and the federal funds market is a post-war phenomenon. Please document exactly which series is used in each period.
   - Please discuss in what sense pre-1913 or interwar short rates reflect "monetary policy decisions" rather than market conditions (seasonal money-market pressures, gold flows, banking panics).

2. **Units and magnitudes.**
   - Table 1 reports the MP standard deviation as 0.013, implying the variable is in decimal units. The shock series are in percentage points (e.g., RR s.d. 1.102), and the text speaks of "a 1% tightening."
   - Please state units for every variable. This is essential for interpreting coefficients such as 162.88 (Table 2) versus 8.51 (Table 4).

3. **Annualization of high-frequency shocks.** The GK and RSW shocks are constructed at FOMC-meeting or monthly frequency, and RR at meeting frequency. How are they aggregated to annual frequency (sum, average)?
   - Table 1 Panel A reports means of −0.158 (GK) and −0.090 (RSW), and states correlations of 0.52–0.83 that are not shown.
   - The "Obs." row (8,400; 1,610; 2,170; 2,730) appears to count country-years for variables that do not vary by country, which is confusing. Please report the time-series sample of each shock.
   - The Table 1 note attributes the RR series to Romer and Romer (2015) rather than (2004).

4. **`Debt_in_USD` definition.** It is defined (Appendix A) as "Debt liabilities minus debt assets in USD (% of GDP) in log terms." Net positions can be negative, and the log of a negative number is undefined.
   - Please clarify the transformation and how negative net positions (net USD creditors) are treated.
   - This matters, since net creditors in USD might be expected to *benefit* from U.S. tightening.
   - The Lane–Shambaugh/Bénétrix et al. data are also not constructed from CPIS and BIS locational statistics in the way described. Please describe the actual source and years.

5. **Crisis indicator.**
   - It is unclear whether years *during* an ongoing crisis (after the start year) are retained with C = 0, dropped, or otherwise handled. Treating continuing-crisis years as non-crisis observations is known to bias crisis-prediction regressions. Please state the treatment, and preferably drop crisis-continuation years (or a window after each start).
   - Please report how many of the 239 crises survive into each estimation sample (see Section 5.3).

6. **Winsorization.** It is first mentioned in Table 6 (col. VI). Please specify which variables are winsorized, and at which percentiles, in Section 2.

7. **Capital flows.** The dependent variable in Table 3 is the change in *portfolio* flows only (BPM5).
   - For banking crises, cross-border banking flows (BIS locational data) and total gross inflows are arguably more relevant.
   - The paper also never constructs a sudden-stop indicator, even though "sudden stops" are central to the abstract and the narrative.

8. **Gravity equation (1).** As written, it is run cross-sectionally for each year *t* with the U.S. as the sole partner:
   - `popUS` is constant across *i* within a year and is therefore collinear with the intercept.
   - `areap_{i,US}` varies only through country *i*'s area.
   - `colony_{i,US}` is non-zero for very few countries.
   - Please present the gravity estimates (first-stage fit, coefficients, F-statistics) at least in an appendix. Omitting them "for the sake of brevity" is not acceptable given their central role.

---

## 5. Empirical strategy and identification

### 5.1 The gravity "instrument" is not an instrument as used

The fitted gravity values are plugged directly into the logit in place of the exposure variable (Table 2, cols. II and IV). This is a proxy-variable substitution, not instrumental-variables estimation, and it raises several problems.

- **Exclusion restriction.** The paper claims geography is "plausibly uncorrelated with other determinants of economic and financial stability." This is a strong assumption for distance to the U.S., common language, and colonial ties. Geographic proximity to the U.S. is close to a Western-Hemisphere indicator. Latin American countries share many crisis-relevant characteristics: dollarization, commodity dependence, fiscal and institutional histories, and the 1980s debt crisis. All of these could interact with U.S. rate cycles independently of trade.
- **What the fixed effects leave.** With country fixed effects, the main effect of a time-invariant geographic proxy is absorbed. Time variation comes only from year-by-year re-estimated gravity coefficients and population. The identifying variation in the interaction is therefore essentially "U.S. rate changes × distance/language/colony with the U.S." Calling this a correction for endogeneity overstates what it does.
- **Generated regressor.** Standard errors are not adjusted for first-step estimation. Bootstrapping the two-step procedure would address this.
- **Mislabeling in the text.** The text (p. 12) says the gravity variable corrects endogeneity "that occurs when using trade intensity as the *dependent* variable." This should read independent variable.
- **Unexplained jump in magnitude.** The coefficient rises roughly sevenfold when moving from actual to gravity-predicted intensity (23.68 → 162.88). This invites scrutiny of the scale of the fitted values and of whether a handful of geographically close countries drive the result.

**Requested.**
- Implement a proper control-function or IV-probit approach, or at minimum a linear IV (2SLS LPM) with first-stage diagnostics.
- Show results excluding Mexico, Central America, and the Caribbean, and excluding Latin America altogether.
- Show results controlling for region × MP interactions.

### 5.2 Exogeneity of U.S. policy and correlated global shocks

The interaction design relies on cross-country variation in exposure. Any global shock that is correlated with U.S. rate changes and affects high-exposure countries differently will load onto β₂. Leading candidates:

- **The U.S. business cycle and U.S. banking crises.** High U.S.-trade-intensity countries are more exposed to U.S. demand. The Fed reacts to the cycle, and U.S. crises (1873, 1893, 1907, 1930–33, 1980s S&L, 2007–08) both move U.S. rates and propagate abroad.
- **Commodity prices and the dollar.**
- **Global risk appetite (the VIX in the modern period).**
- **Reverse causality at annual frequency.** The Fed responds to foreign crises within the year, e.g., 1998 and 2008. This likely biases toward a *negative* contemporaneous coefficient, but it underscores that the contemporaneous correlation is not causal.

**Requested.**
- Add interactions of exposure with U.S. GDP growth, U.S. inflation, a U.S. banking-crisis dummy, commodity-price changes, and the dollar index (or the VIX post-1990).
- Show whether β₂ survives these controls.
- Over the long sample, consider a narratively or model-based exogenous component of U.S. policy, e.g., residuals from a Taylor-type rule, or the trilemma-based approach of Jordà, Schularick, and Taylor.

### 5.3 Logit with two-way fixed effects and rare events

- **Specification of Eq. (3).** It is written as "logit(C_{i,t}) = … + ε_{i,t}," with logit applied to a binary outcome. This should be specified as Pr(C_{i,t} = 1) = Λ(·).
- **Perfect prediction and sample loss.** With year fixed effects in a logit, every year with no crisis in the sample is perfectly predicted and dropped. With country fixed effects, every country with no crisis in the estimation sample (e.g., Mauritius) is dropped. This likely explains why only about 1,500–2,000 of roughly 6,000–8,000 potential country-years are used.
- **Incidental parameters.** The resulting ~140 year dummies in a short cross-section per year raise incidental-parameter concerns.
- **Requested.**
  - Report the number of countries, years, and crisis events in each estimation sample.
  - Show conditional (fixed-effects) logit results and a linear probability model with the same sample.
  - Consider replacing year fixed effects with decade or regime fixed effects plus global controls.
  - The OLS column in Table 6 (4,251 obs.) is reassuring in sign, but it is not run on the same sample as the logit columns, so it cannot isolate the role of the estimator versus the sample.
- **Missing main effect.** Exposure_{t−1} × MP_{t−1} is included without Exposure_{t−1} as a main effect. This should be justified or corrected.

### 5.4 Internal inconsistencies in reported results

- **Observation counts for the baseline.** Table 2, column II (Gravity–UStradeIntensity, full 1870–2010 sample) reports 1,541 observations and a coefficient of 162.88 (55.724). Table 5, column I ("Whole Sample," stated to be "the same as presented in Table 2") and Table 6, column I ("Baseline") report the *same* coefficients but 2,068 observations. Table 5, column II (1946–2010) reports 1,541 observations with a different coefficient (38.88). The authors must clarify which sample underlies the headline result.
- **Table 3 mislabeled as logit.** The Table 3 note calls the specification a "panel-logit" regression, but the dependent variable is continuous and R² is reported.
- **Capital-flow sample start date.** The text says the Table 3 sample starts in the 1970s, while the note says 1951–2010. With only 229–464 observations, the effective coverage should be stated.
- **Table 4 column numbering.** Columns jump from XV to XIX.
- **Table 4 sample description.** The note says "Sample includes 69 countries," but observations are 146–235.
- **Table 5 note.** It describes columns IV and V as "developing and emerging economies, respectively"; they are emerging and developed.
- **Table 5 fit statistic.** "R²" is reported for logit models; it should be pseudo-R².

### 5.5 Inference and magnitudes

- **Marginal effects of interactions are mis-computed.** The reported "MFX" for the interaction term (e.g., 6.825 in Table 2) appear to be derivatives with respect to the product term treated as a standalone regressor. In nonlinear models this is not the marginal effect of MP conditional on exposure (the Ai–Norton issue).
  - Please report ∂Pr(C = 1)/∂MP evaluated at meaningful exposure levels (e.g., 25th, 50th, and 90th percentiles of exposure), with delta-method standard errors.
  - Please also report the implied change in crisis probability, in percentage points, for a one-standard-deviation U.S. rate change, relative to the unconditional crisis probability (roughly 2–3 percent per year).
- **The abstract mislabels the effect.** It refers to "the *default* probability increases by about 1% to 7%." This is a crisis probability, and the range simply spans the two MFX in Table 2 (0.998 and 6.825), which come from different exposure measures. The statement should be corrected.
- **Contemporaneous and lagged effects nearly offset.** In several columns the lagged interaction is large and opposite in sign:
  - Table 4, col. I: 8.51 and −6.11;
  - Table 4, col. XIII: −21.57 and 19.55;
  - Table 6, col. IV: 192.39 and −95.98.

  This pattern suggests timing shifts rather than changes in crisis incidence. Please report and test the sum β₂ + β₃ (the cumulative effect).
- **Multiple testing.** The paper estimates many exposure × shock × sample combinations, and the results are mixed: several Table 4 columns are insignificant (e.g., cols. IV, VIII, IX, XV, XIX–XXI). A summary of how many specifications support the headline claim, and how robust it is to a common sample, would help.

### 5.6 Testing the central hypothesis

The paper's central claim is a *contrast*: direct exposure matters, indirect exposure does not (or matters negatively). Yet direct and indirect measures are always entered in separate regressions.

- To support the contrast, both interactions should enter jointly, along with a test of their difference.
- The developed-vs-emerging conclusion ("mainly an emerging market phenomena") rests on an insignificant developed-country coefficient (105.02, s.e. 90.82; Table 5, col. V). That point estimate is not statistically different from the emerging-market estimate (243.78, s.e. 85.80). A pooled regression with a triple interaction is needed to support the claim.

---

## 6. Transmission mechanism (Section 4.2, Table 3)

The mechanism claim is the paper's weakest link.

1. **The crisis link is never tested.** Table 3 shows that U.S. tightening is associated with lower portfolio flows to directly exposed countries. The second step—"if the outflows are disorderly (e.g., sudden stops), the probability of a banking crisis increases"—is never estimated. No sudden-stop variable is constructed, and there is no mediation analysis. For example, the authors could show that the crisis interaction attenuates once sudden stops are controlled for, or that it operates only through sudden-stop episodes.
2. **Sample overlap is unclear.** The capital-flow sample (post-1970s, 229–464 obs.) barely overlaps with the historical crisis sample that generates the main result. How many of the crises in Table 2 occur in the capital-flow sample?
3. **Estimation concerns.**
   - With a lagged dependent variable and country fixed effects in a short panel, Nickell bias may be non-trivial.
   - Using the *change* in flows as the dependent variable, alongside lagged changes, complicates interpretation. Why not the level of gross inflows (% of GDP)?
4. **Credit-boom channel.** The leaning-against-the-wind/credit-boom channel, which the introduction emphasizes, is untested.
   - Credit growth is unavailable for most countries historically, but it is available for the 17 Jordà–Schularick–Taylor countries and for many countries post-1960 (e.g., BIS or World Bank).
   - Controlling for credit booms in the crisis regression, and interacting U.S. policy with pre-existing booms, would speak directly to which channel dominates.
5. **Untested sudden-stop claim in Section 4.1.** The statement that "countries that have direct exposure to the U.S. appear to be more prone sudden stops" (p. 12) is not supported by any reported result.

---

## 7. Robustness, alternative explanations, external validity

- **Robustness for indirect-exposure results.** Robustness is shown only for one specification (gravity trade intensity), with the rest relegated to an online appendix that was not available for review. Given the paper's emphasis on the contrast with indirect exposure, the key robustness checks for openness should also be in the paper.
- **Exchange-rate regime.** The regime is central to transmission theory, but here it enters only as an additive anchor-to-USD dummy with an interaction (Table 5, col. VI).
  - The claim that the effect is "economically more meaningful" for anchor countries rests on a coefficient of 40.20 significant at 10 percent, with no marginal effect reported.
  - A fuller treatment would interact exposure × MP × peg, distinguish pegs to other anchors (e.g., sterling, gold), and use regime classifications for the pre-1946 period.
- **Heterogeneity across eras.** The post-1946 coefficient (38.88) is about a quarter of the full-sample coefficient (162.88). This suggests the result is driven disproportionately by pre-WWII observations, when the U.S. monetary-policy interpretation is weakest.
  - Please show estimates by era: gold standard, interwar, Bretton Woods, and post-1973.
  - Please also show leave-one-out estimates dropping influential crisis waves (1890s, 1930–31, early 1980s Latin America, 1994–95, 2008).
- **Local monetary policy and exchange-rate controls.** These cut the sample to 559 observations (Table 6, col. IV). They are also potentially "bad controls," since local rates respond to U.S. policy. This deserves discussion.
- **Alternative crisis database.** The merged-database robustness check (Table 6, col. V) is useful.
  - Please describe the merging rules, since the reference to Danielsson et al. (2018) alone is insufficient.
  - Please show results using each alternative database separately, especially Laeven–Valencia for the modern sample.
- **External validity of the modern evidence.** The 1990–2010 evidence (Table 4) rests on 146–235 observations and probably fewer than 20–25 crisis events, many of them clustered in 2007–2009. This is a very thin basis for statements about the modern period. The introduction motivates the paper with the 2013 taper tantrum and the Argentina/Turkey 2018 episodes, but these fall outside the sample.

---

## 8. Presentation

- **Length of key sections.** The conclusion is a single paragraph and should discuss limitations, policy implications, and magnitudes. The paper would benefit from a short section stating testable predictions before the results.
- **Motivating examples.** The introduction refers to "the current U.S. monetary policy easing cycle" when the examples (2015–2018) occurred during a tightening cycle. The introductory examples should also be tied to the sample period.
- **Notation.** Appendix A lists `areap` twice; capitalization of subscripts (*I,t* vs *i,t*) is inconsistent across tables; and variable names differ across text and tables (`KAOPEN`/`KAOpen`, `∆XR`/`∆ExchRates`).
- **Reference list errors.**
  - Bénétrix et al. (2015) is given the same journal, volume, and pages as Lane–Shambaugh (2010).
  - The Kose–Prasad–Terrones paper is listed as "Ayhan, K. M., P. E. S." and cited in the text as "Ayhan et al. (2006)."
  - The page range of Cavallo–Frankel (2008) is reversed.
  - Several NBER working papers lack series identifiers.
- **Typos.** For example: "We are also thank," "county," "prone sudden stops," "phenomena" (singular).

---

## 9. Summary of requested revisions (priority order)

1. **Identification.** Replace the proxy substitution with a proper IV or control-function approach, with first-stage diagnostics. Show robustness to excluding the Western Hemisphere and to region × MP interactions. Control for exposure interacted with U.S. output, U.S. crises, commodity prices, the dollar, and global risk.
2. **Exogenous U.S. policy over the long sample.** Use a policy-rule residual or trilemma-type variation. Justify the U.S.-as-center assumption pre-WWII, or use the UK as the pre-WWI center country.
3. **Sample transparency.** Reconcile the observation counts across Tables 2, 5, and 6. Report the number of crises, countries, and years in each estimation sample. Clarify the treatment of crisis-continuation years.
4. **Magnitudes.** Compute correct conditional marginal effects of MP at representative exposure levels, report cumulative (contemporaneous plus lagged) effects, and correct the abstract.
5. **The central contrast.** Estimate direct and indirect exposure jointly and formally test the difference. Formally test EM vs. AE heterogeneity.
6. **The mechanism.** Construct sudden-stop indicators, test whether they mediate the crisis effect, use banking and total gross flows, and bring credit growth into the analysis.
7. **Exchange-rate regimes and era-specific heterogeneity.** Estimate the effect by regime and by era.
8. **Data definitions.** Clarify the MP series and its units, the annualization of the shocks, the `Debt_in_USD` transformation, and winsorization. Present the gravity estimates.

---

## 10. Recommendation

The research question is important, and the historical dataset is a real asset. The documented correlation—U.S. rate increases coinciding with banking-crisis onsets in countries economically and geographically close to the U.S.—is interesting. However, the current analysis does not establish that this reflects a causal effect of U.S. monetary policy operating through direct exposure, and the proposed mechanism is not tested. Combined with the internal inconsistencies in the reported results, I recommend **major revision** (reject-and-resubmit at a top field journal), with the revisions outlined in Section 9 as the minimum required.