# Referee Report

**Manuscript:** "Second Home Buying and the Housing Boom and Bust" (FEDS 2019-029)

---

## 1. Summary

The paper asks how much mortgage-financed purchases of non-primary residences contributed to the 2000s housing boom and bust across U.S. localities.

**Data construction.** The author builds a county-level "second home origination share" for 2000–2006 from the Equifax–McDash CRISM merge:

- A purchase origination is classified as a second home if the borrower holds two or more first-lien mortgages four quarters after origination.
- The property's county is taken from McDash.

**Identification.** The share is instrumented with the 2000 Census vacation share of housing (units vacant for seasonal, recreational, or occasional use). The author argues the instrument is valid on several grounds:

- It is essentially uncorrelated with other boom drivers: Saiz elasticity, subprime share, PLS share, and alternative-mortgage share (Figure 5).
- It is uncorrelated with proxies for local price expectations, namely locals' mortgage and HELOC balance growth (Figure 6) and second-home buying at borrower location (Figure 7).
- Vacation and other counties had similar house-price dynamics from 1975 to 2000 (Figures 9–10).

**Main results** (Tables 3–5). A 10 pp higher second-home share implies:

- 2000–06: about 16 pp faster house-price growth and about 7 pp faster construction-employment growth.
- 2006–10: about 7 pp larger house-price declines, about 9 pp larger construction-employment declines, and about 1.6 pp larger increases in 90+ day delinquency.
- No detectable effects on nontradable or other private employment.
- Over 2000–10: a net negative effect on construction employment and an insignificant positive net effect on prices.

**Other findings.**

- OLS estimates are roughly twice the 2SLS estimates (Tables 6–7).
- Results are similar with state fixed effects, without weights, and in the MSA subsample with a supply-elasticity control (Tables 8–11).
- A partial-equilibrium counterfactual, holding shares at 2000–01 levels, attributes about 30% of the 2000–06 construction-employment run-up and about 15% of the house-price run-up to second home buying (Section 3.3).

**Overall assessment.** The question is important. The data contribution — property-location measurement of second-home buying that does not rely on self-reported occupancy — is genuinely useful, and the paper is concise and readable. My main concerns are:

- the exclusion restriction, and what the instrument actually identifies;
- several measurement and sample-construction issues in the endogenous variable, especially for 2000–2004 originations;
- the interpretation of null and OLS-vs-2SLS results;
- the aggregation exercise, which extrapolates a cross-sectional LATE to an aggregate time-series counterfactual.

These are addressable, but they require substantial additional work.

---

## 2. Importance, originality, and relation to the literature

**Strengths.**

- The role of investors and second-home buyers in the boom is a first-order question. It is supported by Haughwout et al. (2011), Bhutta (2015), and Albanesi (2018), whom the paper cites.
- The geographic dimension has been hampered by HMDA/McDash misreporting of occupancy (Elul and Tilson 2015).
- Using credit-bureau mortgage counts combined with servicer property location is a sensible way to circumvent self-reported occupancy flags.
- Extending outcomes to employment and delinquency adds value relative to Chinco and Mayer (2016).

**Positioning needs sharpening.**

- *Gao, Sockin and Xiong (2018).* This is the closest paper. It is dismissed in one sentence on the grounds that it uses HMDA. The author should:
  - explain how the identification strategies differ;
  - say whether the estimates are comparable in magnitude;
  - quantify how much the HMDA-vs-CRISM measurement difference matters in the author's own data. For instance, regress the CRISM share on the McDash/HMDA non-owner-occupied share and report the correlation.
- *Amenity-driven housing demand.* The paper should engage with work on amenities and long-run housing demand. One example is the "superstar cities" argument of Gyourko, Mayer and Sinai, as well as retiree-migration and climate-amenity literatures. This literature is directly relevant to whether vacation areas would have boomed in the 2000s absent mortgage-financed second-home buying (see Section 3).
- *Vacation-home buyers versus investors.* The introduction (footnote 1) rightly notes that "second home buyers" mix consumption-motivated vacation-home buyers and investors. However, the identification strategy loads specifically on the former. This distinction is central to interpreting the results relative to the speculation literature (Chinco and Mayer; Mian and Sufi 2018; DeFusco et al.). It deserves explicit discussion rather than a footnote.

---

## 3. Identification and the exclusion restriction

This is the core issue.

### 3.1 The instrument plausibly affects outcomes through channels other than mortgage-financed second-home originations

The endogenous variable is a specific object: the share of *mortgage-financed* purchase originations that go to borrowers holding two or more first liens. The vacation share proxies for amenity value. Amenity-rich places are likely to have experienced other 2000s demand shifts that raise prices and construction directly:

1. **All-cash second-home purchases.** These are absent from both numerator and denominator.
2. **Retirees and near-retirees relocating their *primary* residence.** These buyers are counted as primary-residence buyers, or not at all if they pay cash. The baby-boom cohort was entering pre-retirement years in the 2000s.
3. **Foreign buyers.**
4. **Rising valuation of amenities with income and wealth**, including the stock-market wealth of high-income households.

All of these violate the exclusion restriction as the model is written. They push the 2SLS coefficient upward, attributing to mortgage-financed second-home buying effects that operate through broader amenity demand. Some of these may be thought of as "second home demand" in a broad sense. If so, the paper should redefine the treatment accordingly and acknowledge that the coefficient scales a broader amenity-demand shock by one observable component of it.

Requested analyses:

- **Migration control.** Use IRS SOI county-to-county migration, or ACS/Census population inflows by age, to control for or test whether vacation share predicts in-migration of older households in 2000–06.
- **Cash purchases.** If deed-records data are accessible, check whether vacation share predicts the cash-purchase share.
- **Alternative-instrument comparison.** Compare the vacation share with physical-geography instruments (coastal distance, January temperature, water area, terrain) and report overidentification tests. These share some of the same concerns, but discrepancies would be informative.
- **Seasonal-vacancy growth.** Since the treatment is a flow (2000–06 originations) and the instrument is a stock (2000), show whether the *change* in seasonal vacancy 2000–2010 tracks the CRISM measure. The correlation of 0.97 between the 2000 and 2010 vacation shares is reported, but levels correlation is uninformative about changes.

### 3.2 Pre-trend and falsification evidence is weaker than stated

**Claims not supported by what is shown.** The introduction states that "trends in house prices *and construction employment* are essentially identical prior to 2000." Only house prices are shown (Figures 9–10). Please add the analogous figures for construction employment, building permits, and population, going back as far as QCEW/CBP allow.

**Limited number of prior cycles.** Figure 10 covers few prior national housing cycles; the late-1980s/early-1990s episode is the main comparable one. That a single prior boom did not differentially affect vacation counties is reassuring, but it is limited evidence that vacation counties are not systematically more sensitive to aggregate credit or wealth booms. The 2000s boom was larger and more credit-driven than its predecessors. The paper should test whether the reduced-form relationship scales with national credit-cycle indicators, rather than just whether it was significant in earlier years.

**Second-home activity before 2000.** Does the vacation share predict second-home buying in the 1990s? If vacation areas always had higher second-home shares, then:

- the 2000s divergence requires the *aggregate rise* in second-home buying, which is fine;
- the design is then effectively a shift-share (aggregate rise × local exposure);
- the paper should present it as such, and be explicit that identification comes from the exposure being orthogonal to other 2000s shocks.

**Reduced-form timing.** A year-by-year reduced form (as in Figure 10) is helpful. It would be more convincing to show that the timing of the reduced-form price and construction effects tracks the national time path of second-home buying in Figure 1, including its 2007–2009 collapse, beyond simply "after 2000."

### 3.3 Balance on observables: R² is the wrong metric

Figure 5 reports univariate R² values below 0.015 between the instrument and other boom drivers. Low R² does not imply negligible bias. What matters for 2SLS is:

- the ratio of the instrument's covariance with a confounder to its covariance with the endogenous variable;
- the confounder's effect on the outcome.

The first stage itself has R² of only 0.187 (Figure 3), so the relevant comparison is not trivial. Specific requests:

- **Coefficients, not R².** Report conditional balance regressions of each confounder on the instrument *with the full control set*, as coefficients and standard errors.
- **Implied bias.** Compute the implied bias, i.e., the coefficient on the instrument scaled by the first-stage coefficient and multiplied by each confounder's estimated effect on house prices.
- **Robustness with additional controls.** Show results controlling for PLS share and alternative-mortgage share. These may be partly "bad controls," but robustness to them is informative, especially as Figure 8 shows they explain 40–44% of house-price variation.
- **Elasticity sign.** Table 11 shows the coefficient falls when supply elasticity is added. The text attributes this to "the negative correlation between supply elasticities and the vacation share." Please state that correlation's sign and magnitude clearly; Figure 5 does not make it obvious.
- **Population weighting.** Figure 5 is weighted by population (footnote 4), while the rest of the paper weights by housing units (or households; see Section 6). Please be consistent.

### 3.4 Interpretation of the expectations proxies

Figures 6–7 use locals' debt balances and borrower-location second-home buying. Two observations:

- **Figure 7 is a nice falsification.** Vacation share does not predict locals buying second homes.
- **Figure 6 is harder to interpret.** Vacation counties are older (Section 3). Their residents are more likely to own outright or to have low balances, so median first-mortgage and HELOC balance growth may be uninformative about expectations there.

Please clarify:

- whether medians are taken over all individuals or only those with positive balances;
- whether results hold conditional on age structure.

More fundamentally, the relevant expectations for identification are those of the *marginal buyers* in vacation counties, many of whom are out-of-towners. Footnote 5 concedes this, which undercuts the inference. A cleaner proxy would be borrower-level behavior of out-of-town buyers into vacation counties versus out-of-town buyers into non-vacation counties, for example leverage, product choice, and subsequent default.

### 3.5 Using the employment nulls as validity evidence

Sections 1 and 3.1 argue that insignificant effects on nontradable and other employment "ameliorate concerns about instrument validity." This is weak evidence:

- **Wrong shocks ruled out.** The worry is a *housing-specific* or *amenity-specific* demand shock, not a general local labor-demand shock. A null on non-construction employment does not rule this out.
- **Low power.** The nontradable 2SLS estimate in Table 3 is 0.016 with SE 0.14. The 95% CI runs from roughly −0.26 to +0.29, nearly reaching the OLS estimate of 0.319. These are imprecise estimates, not well-estimated zeros.
- **Possibly in tension with the price results.** If second-home buying raised house prices by 16 pp per 10 pp share, the housing-wealth literature the paper cites (Mian and Sufi; Aladangady) would predict some local consumption and nontradable response. Part of the answer is that the buyers are non-local and their wealth effects are spent elsewhere, which is interesting. But it deserves analysis rather than being treated as a validity check.

---

## 4. Data and measurement

### 4.1 Classification of pre-2005 originations (footnote 3)

This is a serious concern. For originations before 2005, second-home status is inferred from the borrower's first-lien count *in 2005*, when the Equifax portion of CRISM begins. This raises three problems.

**(a) Survivor selection.** Presumably only 2000–2004 loans still active in 2005 can be matched. The 2001–2003 refinancing wave paid off a large share of these loans before 2005. Prepayment rates differ across counties, and likely with price appreciation, so the 2000–2004 sample is selected on an outcome-related variable. Second-home loans may also prepay at different rates than owner-occupied loans.

**(b) Misclassification in both directions.** Between origination and 2005, a borrower may have:

- bought or sold another property;
- refinanced;
- paid off the other mortgage.

The "four quarters ahead" rule that guards against false positives for post-2005 loans is not available here.

**(c) Implications for the variable.** Two of the six or seven years in the treatment window, plus the 2000–01 baseline used in the counterfactual (Section 3.3), are measured differently and with more error.

Requested analyses:

- Re-estimate using only 2005–2006 originations as the endogenous variable.
- Report how many pre-2005 loans are lost.
- Benchmark the CRISM county shares against the CCP-based measure, which is available from 1999, at the most granular level possible.

### 4.2 Which property is the "second home"?

An origination is flagged if the borrower holds two or more first liens a year later. The new property is then assumed to be the non-primary one. A common counterexample: a household buys a new primary residence and retains its old home as a rental. In that case the newly purchased property is the primary residence, yet it is assigned as a "second home" in the new county.

This misallocation is likely correlated with local in-migration, which again ties back to amenity areas. Can the author use:

- the Equifax address history to see whether the borrower's mailing address moves to the new property's ZIP/county;
- or the McDash occupancy flag as a cross-check?

### 4.3 Coverage

CRISM inherits McDash's roughly 60% market coverage. McDash coverage is known to vary with servicer composition; small portfolio lenders and credit unions are under-represented, possibly more so in rural and vacation areas. Please:

- show county-level McDash coverage (for example, relative to HMDA purchase originations);
- show that coverage is uncorrelated with the vacation share;
- or control for coverage.

### 4.4 Consistency between data sources

- Figure 1 plots the aggregate share from the CCP, while the regressions use CRISM. Please plot the CRISM aggregate alongside it.
- This matters for the aggregation exercise; see Section 5.3.

### 4.5 Denominator

The share's denominator is mortgage-financed purchases only. Areas with many cash purchases, plausibly vacation and retiree areas, will have a share that differs from the share of *all* purchases going to second homes. Please discuss and, if possible, bound this.

---

## 5. Estimation, inference, and interpretation of results

### 5.1 Sample construction

There is an unexplained sample-size discrepancy:

- Table 2 reports N = 1,220.
- The regressions in Tables 3–10 have roughly 1,108–1,119 observations.
- Trimming 1% from each tail of the dependent variable should remove about 24 observations, not about 105.

Please explain the remaining sample loss, for example missing covariates or missing CRISM originations.

Trimming on the dependent variable is itself not innocuous: it conditions on the outcome. Please show results:

- without trimming;
- with winsorizing;
- with trimming on the endogenous variable.

### 5.2 OLS versus 2SLS

The paper interprets the fact that OLS is roughly twice 2SLS as evidence of upward OLS bias from reverse causality. It also states that the difference is "statistically significant" (Section 3.2) without reporting a test. Please:

- report a Durbin–Wu–Hausman (or similar) test;
- note that classical measurement error in the CRISM share (see Section 4) biases OLS *toward zero*, so the implied confounding bias is larger than the raw gap;
- recognize that under heterogeneous effects the gap may reflect a LATE for vacation-type counties rather than bias.

The MSA results support the heterogeneity concern. In Table 11 the house-price coefficient is 2.50, compared with 1.61 in the full sample, and the construction coefficient is 1.39 versus 0.74. These differences are large in economic terms even if not statistically significant.

### 5.3 The aggregation exercise (Section 3.3)

The 30%/15% numbers feature in the abstract, so they need much more care.

**(a) Level versus change.** The regressor is the county's *average level* of the share over 2000–2006. The counterfactual instead applies β to the *within-county change* from 2000–01 to 2005–06. A cross-sectional effect of the level of the share on the change in outcomes need not equal the effect of a time-series increase in the share. Please justify the mapping or re-specify. For example, use the 2000–01 to 2005–06 change in share as the endogenous variable, with the vacation share interacting with the aggregate rise.

**(b) The missing-intercept problem.** Cross-sectional IV identifies relative effects; aggregate effects are differenced out. The paper acknowledges general-equilibrium effects only loosely. It should explicitly state that the exercise assumes a zero aggregate (common) effect, and discuss the likely direction of bias, for instance through financial-system or credit-supply channels, and through spatial reallocation of demand from non-vacation to vacation counties.

**(c) Internal consistency.** The reported magnitudes appear to imply a small average change in shares:

- House prices: 1.608 × Δ ≈ 10 pp implies Δ ≈ 6 pp.
- Construction: 0.742 × Δ ≈ 4 pp implies Δ ≈ 5–6 pp.

Figure 1 suggests the aggregate share rose by roughly 13–15 pp from 2000 to 2005–06. Please:

- report the weighted mean and distribution of the county-level change used;
- reconcile it with Figure 1 (CRISM vs. CCP, timing, and the pre-2005 measurement issue in Section 4.1).

**(d) Mismatched scenario.** The headline is for 2000–06, yet the paper's own results imply that the 2006–10 reversal is larger for construction. A symmetric counterfactual for the bust, and the full cycle, would better match the paper's message about volatility.

**(e) Presentation.**

- Equation (3) compares fitted with counterfactual values in the numerator but uses actual changes in the denominator. Please justify this choice and clarify sign conventions.
- The text gives "32" in Section 3.3 but "about 30" elsewhere. Also, 10 vs. 14% implies about 29%. Please reconcile the rounding.
- The 90% CI bounds (6–57%) should also be reported at 95%. At 95% the construction coefficient's lower bound is close to zero (0.742 ± 1.96 × 0.37).

### 5.4 Delinquency result

Second-home loans default at higher rates (as the paper cites), so a higher second-home share raises county delinquency partly through *composition*, independent of any effect on local conditions. Please separate the two:

- Estimate the effect on delinquency of *owner-occupied* loans, or of loans to borrowers with a single mortgage.
- Alternatively, net out the compositional component using loan-level default rates by type.

### 5.5 The "overhang" interpretation

The persistent negative effect on construction employment through 2014 is presented as support for Rognlie et al. (2018). The 2000–2014 results are "available upon request." Since they underpin a headline interpretation, they should be shown.

Alternative explanations for persistent construction weakness in vacation counties also need to be ruled out, for example:

- a structural decline in second-home demand after the crisis;
- tightened lending standards for investor and second-home loans.

To tie the result to overbuilding, show effects on permits, completions, and vacancy rates (including non-seasonal vacancy). Over-building should show up in elevated vacancy.

### 5.6 Inference

- State-level clustering with roughly 50 clusters is reasonable. Given the strong spatial clustering of vacation counties (Figure 4: coasts, Great Lakes, Ozarks), Conley spatial standard errors would be a useful check.
- Please report the first-stage coefficient and its standard error, not just the Kleibergen–Paap F, and the reduced-form estimates.
- The Kleibergen–Paap F varies across columns of the same table (for example, 95.8 vs. 110.6 in Table 3), presumably because of the trimming-induced sample differences. A common sample across columns would be cleaner.

---

## 6. Presentation and internal consistency

**Weighting.** Section 3 says observations are weighted by the number of *households*; the table notes say *housing units*; Figure 5 uses *population*. Please harmonize.

**Table notes.**

- Table 10 is described as the unweighted baseline but its note says "State fixed effects are included."
- Table 11's note says the same; it is unclear whether Table 11 includes state FE.
- Please correct the notes or the text.

**Table 2 and Table 1.**

- The fourth dependent-variable row of the 2006–2010 block is labeled "∆Construction Emp 2000-2006."
- Table 1 defines the age variable as "55 years or older," while Table 2 reports "% Age ≥50."

**Introduction.** It says "about 30 and 15 percent of the run-up in construction employment, respectively" and omits house prices.

**Titles.** The cover title ("Second Home Buyers…") and the internal title ("Second Home Buying…") differ.

**Coefficient tables.** Show the coefficients on key controls, or at least the pre-trend controls, in an appendix.

**Typos.** "Seabord," "elasiticities," "local elsewhere," "On the other had," "asssociated," "proyclical," "elsehwere," "activiy," "excercise," "watefront," "higer," "areas that high."

**Figure 10.** Clarify that the regression is univariate and indicate the 2000–2006 and 2006–2010 windows on the plot.

**Methods appendix.** A short appendix documenting the CRISM construction would be helpful. It should give:

- the match rates;
- the number of originations per county (and the minimum cell size);
- how multiple borrowers per loan are handled;
- how loans with a missing 2005 status are treated.

---

## 7. Assessment and recommendation

The paper makes a useful measurement contribution and documents a striking and robust reduced-form pattern: counties with more seasonal housing in 2000 experienced a larger 2000s housing boom and bust, with no clear prior divergence in house prices. The central question, however, is whether this pattern can be attributed to mortgage-financed second-home buying. The current evidence does not yet establish this convincingly, for three reasons:

- the exclusion restriction is threatened by other amenity-driven demand channels;
- the endogenous variable has measurement and selection problems for 2000–2004;
- the aggregation exercise maps cross-sectional estimates to an aggregate counterfactual without adequate justification.

**Priority revisions:**

1. Address the exclusion restriction directly: migration/retiree inflows, cash purchases, alternative amenity instruments, and conditional balance tests reported as coefficients.
2. Re-estimate using 2005–06 originations only, and document CRISM coverage and match quality by county.
3. Validate the property-location assignment of the "second home," for example using address histories.
4. Report first stages, reduced forms, a formal OLS–IV comparison, and results without dependent-variable trimming on a common sample.
5. Re-specify or more fully justify the aggregation exercise, and reconcile its implied share changes with Figure 1.
6. Show the 2000–2014 results and supply-side outcomes (permits, vacancies) supporting the overhang interpretation.
7. Separate compositional from local-conditions effects in the delinquency result.
8. Frame the estimand clearly as an effect identified from amenity-driven, likely consumption-motivated second-home demand, and discuss external validity to investor-heavy boom markets such as Las Vegas and Phoenix.

**Recommendation: Major revision.** The question and data are valuable. With a more careful treatment of identification and measurement, the paper could make a solid contribution to the literature on the geography of the housing cycle.