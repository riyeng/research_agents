# Referee Report

**Manuscript:** "Global Spillovers of a China Hard Landing," Ahmed, Correa, Dias, Gornemann, Hoek, Jain, Liu, and Wong (FRB IFDP No. 1260, October 2019)

---

## 1. Summary

The paper asks how acute financial stress in China, accompanied by a sharp growth slowdown, would spill over to the rest of the world, with particular attention to the United States. It proceeds in several steps:

1. **Descriptive overview.** It reviews China's financial vulnerabilities (Section 2) and its trade and financial linkages (Section 3). The latter includes:
   - an ordinal "systemic importance" ranking across 176 countries (Figure 4);
   - a tabulation of direct and indirect exposures of U.S. banks, nonbank investors and money market funds (MMFs) to China (Tables 1–5).
2. **Equity-market evidence (Section 4).**
   - A Diebold–Yilmaz (DY) spillover analysis of weekly equity returns finds China explains only 2–5% of foreign equity forecast-error variance (Figure 7).
   - An event study of four or five Chinese market episodes in 2013–2016 finds overnight global reactions comparable to the 1% tail of historical moves (Table 6).
3. **Two-stage SVAR (Section 5).**
   - In the first stage, Chinese GDP growth is ordered last in a nine-variable recursive VAR, which identifies "domestically originated" China GDP shocks.
   - In the second stage, bivariate VARs trace these shocks to GDP in other regions.
   - The impulse responses are then scaled to two scenarios, a 4% and an 8½% output loss, calibrated to the distribution of historical post-crisis slowdowns.
4. **DSGE simulations (Section 6).**
   - The Board's SIGMA model is fed EME shocks that reproduce the SVAR EME GDP paths.
   - Additional corporate and currency risk-premium shocks in the U.S. and AFE blocks are then added, "motivated by" the 2015–16 episode.

**Headline conclusions.**
- EMEs, especially commodity exporters, are hit hardest.
- On the SVAR alone, the U.S. effect is modest: about 1¼% in the severe scenario.
- Once amplified financial spillovers are added in SIGMA, U.S. output losses roughly triple to about one-third of China's loss. The authors therefore conclude that the main channel to the U.S. is likely financial, through risk sentiment.
- The effective lower bound (ELB) matters substantially for AFEs.

**Overall assessment.** The question is policy-relevant, and the paper usefully assembles a broad range of evidence in one place. As a policy-oriented discussion paper it is informative. As a research contribution for a refereed journal, however, it has important weaknesses:

- The paper's central and most novel claim is that financial spillovers dominate for the U.S. This claim rests almost entirely on an under-documented calibration of risk-premium shocks in SIGMA. That calibration is in turn based on a small, selected set of events with a notable confound.
- The SVAR identifies a generic "domestic GDP shock" rather than a financial-stress shock, and it omits the very variables (RMB, Chinese capital flows, Chinese financial conditions) that the event study identifies as central.
- Key details needed to evaluate the empirical work are missing, including the sample period, lag length, data definitions and the inference procedures.

I recommend a **major revision**. I elaborate below.

---

## 2. Importance, originality, and relation to the literature

**Strengths.** The question of how China-originated stress transmits globally is clearly important, and the 2015–16 episode gives it empirical salience. Combining descriptive exposure data, high-frequency market evidence, a reduced-form VAR and a structural model is a sensible triangulation strategy for a policy institution.

**Concerns about the claimed contribution.**

- **The stated distinguishing contribution is modest.** The paper (p. 3) says its distinguishing contribution is "evidence of the growing importance of China's economic and financial linkages with the global economy." This is well documented, and the ordinal ranking index in Section 3.1 adds little beyond existing indicators.
  - The more original content is the attempt to combine VAR-based real spillovers with event-study-based financial amplification.
  - I would encourage the authors to reframe the contribution around that, and then to substantiate it much more rigorously (see Section 3.4 below).
- **The literature engagement is thin.** The paper cites four China-spillover studies and says its results are "quite consistent" with Dieppe et al. (2018) and Gilhooly et al. (2018), but provides no quantitative comparison. A side-by-side table of the implied U.S., AFE and EME elasticities across studies would be valuable. Several literatures are directly relevant and largely unaddressed:
  - **GVAR-based work on China's spillovers**, e.g., Cesa-Bianchi, Pesaran, Rebucci and Xu (2012). Footnote 14 dismisses the GVAR without engaging this work beyond an unpublished Fed manuscript.
  - **The contagion-versus-interdependence literature**, e.g., Forbes and Rigobon (2002), and identification through heteroskedasticity (Rigobon, 2003). Both bear directly on whether the 2015–16 co-movements reflect China-originated shocks.
  - **The commodity-demand literature**, e.g., Kilian (2009). It is relevant to the interpretation of oil and metals responses as reflecting Chinese demand.
  - **The global financial cycle literature**, e.g., Rey (2013). It is relevant to the risk-sentiment channel the paper emphasizes.
  - **Work on the reliability of Chinese official statistics**, e.g., Nakamura, Steinsson and Liu (2016). This is essential given that the SVAR is built on official quarterly GDP growth.
- **The "financial vulnerabilities" literature is listed but not used.** Hsieh–Klenow (2009) and Song–Storesletten–Zilibotti (2011) are about misallocation and growth, not financial-system vulnerabilities. Section 2 does not connect to the quantitative analysis, for example by informing the scenario calibration.

---

## 3. Major comments

### 3.1 The SVAR identifies a generic GDP shock, not a financial-stress "hard landing"

The scenarios are motivated as financial-stress events: corporate or LGFV defaults, a property bust, and shadow-bank runs (Section 2, p. 5). The first-stage VAR, however, identifies any China GDP innovation orthogonal to contemporaneous global variables. The authors themselves list productivity and credit shocks as examples (p. 12).

- **Average shocks may not transmit like a crisis.** The shocks the VAR recovers are a mixture of average-sized supply, demand and policy shocks, typically followed by Chinese policy stimulus. There is no reason they should transmit like a financial crisis. A crisis would plausibly involve capital outflows, RMB depreciation, reserve sales and possibly constrained policy responses.
- **The event study points to omitted channels.** It explicitly identifies RMB depreciation and capital outflows as the drivers of the 2015–16 reverberations (p. 2, p. 19). Yet neither the RMB, Chinese capital flows, nor any Chinese financial indicator enters the VAR.
- **Linearity limits what the scenarios can show.**
  - The scenarios are produced by feeding a sequence of identified shocks into a linear VAR, so the "severely adverse" responses are essentially the "adverse" responses scaled by about 2.1.
  - This cannot capture the non-linearities that distinguish a hard landing from a normal slowdown. Appendix B hints at such non-linearities when it discusses the sensitivity to the GFC dummy.

**Requests:**
- (a) Discuss explicitly what class of shocks is identified and why it is informative about financial-stress episodes.
- (b) Consider augmenting the VAR with the RMB/USD (or CFETS basket) rate and a Chinese financial-conditions indicator, such as the interbank rate, credit spreads, total social financing growth, or capital outflows. Alternatively, separately identify a Chinese financial shock.
- (c) Retitle or reframe the SVAR results as spillovers of a Chinese growth slowdown, reserving the "hard landing" language for the SIGMA scenarios.

### 3.2 First-stage identification: timing restriction and data issues

**The recursive ordering is a strong restriction.** Ordering Chinese GDP last forces all within-quarter co-movement between China and global financial variables to be attributed to global shocks. This is implausible for fast-moving variables (VIX, EMBI, U.S. yields, the dollar, commodity prices), which respond to Chinese news within hours, as the event study itself shows.

- The restriction likely biases the estimated China effects downward. The authors acknowledge the direction of the bias only implicitly ("greater confidence," p. 12). It is in tension with the paper's later argument that the VAR understates financial spillovers.
- **Requested robustness:**
  - alternative orderings, for example China placed before the financial block but after the slow-moving real variables;
  - block-recursive schemes;
  - sign restrictions, e.g., a China demand shock that lowers China GDP and commodity prices and raises EMBI spreads;
  - identification via heteroskedasticity, using the high-frequency events as instruments in a proxy-SVAR. The latter would also unify the event study and the VAR.

**Missing specification details.** The sample period, lag length (and how it was selected), frequency-conversion choices, data sources for each series, and whether variables enter in levels, log-levels or growth rates are not reported.

- This matters particularly for Chinese q/q GDP growth. Official seasonally adjusted q/q series have a relatively short history, and earlier data would need to be constructed by the authors.
- With nine variables, a constant, a trend and a dummy, the degrees of freedom may be quite limited. The reader cannot judge this.

**Data quality of Chinese GDP.** Official Chinese GDP growth is widely regarded as excessively smooth. This affects both the magnitude and the interpretation of a "unit shock" (1 pp q/q, roughly 4 pp annualized, which is very large relative to the observed variability of the series). It also affects the mapping from historical-crisis output losses to official-GDP shocks.

- Please show robustness using alternative activity measures, such as industrial production, electricity production, freight volumes, Chinese import volumes, or a composite activity index.
- Please report the standard deviation of the identified China shock.

**Trend and dummy specification.**
- A linear trend in growth rates over a period of structural transformation, and a 2008–09 dummy that appears to enter only as an intercept shift, are crude ways to handle non-stationarity and the GFC.
- Appendix B shows the U.S. response is more than three times larger without the dummy, so this choice is first-order for the paper's headline U.S. result.
- I would like to see:
  - sub-sample estimates, e.g., post-2010;
  - time-varying-parameter or rolling estimates, which would also directly test the "growing importance" claim;
  - a fuller discussion of whether the dummy removes legitimate China-transmitted variation. China's 2009 stimulus was itself a major China-specific shock.

**Choice of variables.** World trade growth "excluding Asian EMEs" removes precisely the regional supply-chain channel through which Chinese shocks most directly affect trade, so the rationale should be given. Similarly, G7 GDP includes U.S. and AFE GDP, which matters for the second stage (next point).

### 3.3 Second-stage estimation and inference

**Impact responses are near zero by construction.**
- The first-stage China shock is orthogonal to contemporaneous G7 GDP.
- Second-stage impact responses of U.S. and AFE GDP are therefore close to zero by construction (Table 8, horizon 1: 0.7% and 0.0%).
- The authors should acknowledge this and discuss how much of the cross-country ranking (U.S. < AFE < EME) reflects the identification scheme rather than economic exposure.

**Omitted controls.** The bivariate second-stage VARs omit global controls. If the identified China shock is correlated with omitted global shocks that affect the outcome country, for example through measurement or lag-structure misspecification in the first stage, the second-stage responses are contaminated. Including the first-stage global variables as exogenous controls, or using local projections of the outcome on the identified shock with controls, would be more robust.

**Generated-regressor problem.**
- Footnote 18 concedes the confidence bands ignore first-stage estimation uncertainty, describing them as a "lower bound." This should be fixed, for example with a bootstrap that resamples the full two-stage procedure.
- Figures 11 and 12, which report the scenario results that the abstract and conclusions rely upon, show no uncertainty bands at all. Given the authors' own statement that the effects are "quite uncertain," uncertainty should be reported for every quantitative claim.

### 3.4 The key result, financial amplification in SIGMA, is insufficiently documented and weakly grounded

The paper's most policy-relevant conclusion is that "the main effect on the U.S. economy could well be through asset price movements and changes in global risk sentiment" (pp. 2, 19). In the model, however, this conclusion follows from imposing additional risk-premium shocks whose size and persistence are not reported.

- **Calibration of the risk-premium shocks.** Section 6 states only that the corporate and currency risk-premium shocks are "calibrated to capture both flight-to-safety flows and other spillovers… motivated by the China 2015–16 episode." Please document:
  - (i) which targets are matched (spreads? equity prices? yields? the dollar?);
  - (ii) the magnitudes;
  - (iii) the persistence;
  - (iv) how overnight market reactions from Table 6 are translated into quarterly shocks of a given duration.

  Persistence is crucial. U.S. equities and spreads largely recovered by mid-2016, and Chinese official GDP growth barely moved (roughly 6.9% to 6.7%). If the imposed shocks are persistent, the 2015–16 evidence does not support them.
- **Double counting.** The SVAR already embeds the historical average response of the VIX, EMBI spreads, U.S. yields and the dollar.
  - SIGMA's "trade-only" U.S. responses (about ¾% medium, about 1% severe) are already of similar magnitude to the SVAR's (about 0.6% and 1¼%).
  - It is therefore unclear whether the added risk-premium shocks represent amplification beyond the historical relationship, or partly replicate financial effects the VAR already captures.
  - A cleaner exercise would calibrate SIGMA's financial shocks to match the SVAR's financial responses (Figure 12) as a baseline, and then add incremental shocks representing the "excess" relative to the VAR.
- **Scaling with crisis severity.** The 2015–16 reactions occurred in the absence of any hard landing. Applying them in proportion to the scenario implicitly assumes a specific mapping between Chinese GDP losses and global risk-premium shocks. That mapping could be much larger (a genuine crisis) or smaller (markets already pricing risk). The paper should discuss and sensitivity-test it, for example by reporting U.S. GDP effects per unit of risk-premium shock.
- **Shocks driving the EME block.** The EME block is aggregate and includes China, so China's commodity intensity and the commodity-price channel are not represented distinctly. Which EME shocks are used to replicate the SVAR GDP paths (demand, productivity, risk premium)? Shock composition determines import demand, terms of trade and exchange-rate responses, and hence trade spillovers.
- **ELB experiments are hard to follow.**
  - The description of Panels E–F (p. 18) needs clarification. It is unclear what "rescale the shocks to match the same targets" means, which targets are used, and how the "additional percentage point" and "¾ percentage points more" statements map to the figure.
  - Calling the ELB-without-QE case an "upper bound" and the rescaled no-ELB case a "best case" is a reasonable heuristic. However, it is not an analysis of unconventional policy and should be framed as such.

### 3.5 Event study: selection, confounding, and comparability

- **Selection on the outcome.** The events are chosen because they "precipitated dramatic reactions in global financial markets" (p. 10). Finding that reactions fall in the historical tail is then largely mechanical. A more convincing design would:
  - define events ex ante from Chinese news alone, such as large Chinese equity declines, PBoC/CFETS fixing surprises or interbank-rate spikes;
  - then measure global reactions, including events that did not move global markets.
- **Confounding of Event 1 (June 20, 2013).**
  - The window (June 19, 4pm EST, to June 20, 9am EST) immediately follows the June 19 FOMC statement and press conference at the height of the "taper tantrum."
  - Consistent with this, U.S., German and U.K. 10-year yields *rise* in Event 1 (+6.2, +10.7 and +16.1 bp), opposite to the flight-to-safety pattern the paper describes.
  - This event should be dropped or the confound explicitly addressed.
  - More broadly, 2015–16 coincided with the oil-price collapse and Fed liftoff expectations, so attributing global moves solely to China requires more care.
- **Comparability of the historical percentiles.**
  - Event 4 is a cumulative four-day change, yet it is compared with percentiles of what appear to be overnight changes.
  - The text says the percentiles are "computed from the overall historical experience discussed in the previous subsection," but the previous subsection is the DY variance decomposition, not a distribution of overnight price changes.
  - Please define the reference distribution precisely (sample, window, asset-specific timing) and compare like with like.
- **Inference.** No standard errors or tests are reported. With four events, formal inference is limited. Even so, a placebo comparison would help, for example with comparably sized Chinese moves that did not coincide with global turmoil, or with non-China EME stress events.
- **Inconsistencies with Table 6.**
  - The text states five events but the table shows four columns.
  - The text says "world equity markets fell between 3 percent and 4½ percent," but Event 2 shows S&P futures −0.6% and EuroSTOXX −1.4%.
  - The text says the VIX "decreased," but it increased in all events; presumably "risk appetite decreased" was intended.
- **Linking to the VAR.** The claim that events "roil U.S. markets… much more than the historical linkages embedded in the VAR suggest" (p. 2) is not demonstrated.
  - The VAR is quarterly, includes no equity prices, and is driven by GDP surprises. The 2015–16 episode generated essentially no measured Chinese GDP surprise.
  - To support the claim, the authors could compute what the VAR would predict for the VIX, spreads and yields given the realized 2015Q3–2016Q1 China shocks, and compare that with actual outcomes.

### 3.6 Diebold–Yilmaz analysis

- **System dimension.** It is unclear whether the VAR is bivariate (U.S.–China, as in equation 1) or a 22-variable system. A 22-variable VAR estimated on 52 weekly observations would be severely over-parameterized. Please clarify the dimension, lag length, any shrinkage, and whether the generalized FEVD shares are normalized as in DY (2012).
- **Footnote 10 misdescribes the method.** Generalized impulse responses do not orthogonalize the shocks, and the shares do not sum to one without normalization. Please correct the description.
- **Choice of Chinese index.** The choice matters. A-share indices were largely closed to foreign investors over much of the sample, so foreign-investor sentiment may be better captured by H-shares or the Hang Seng. Please report results for alternative indices, for volatility as well as returns (DY's original application), and for common-currency returns.
- **Tension with the event study.** A 2–5% share at a one-week horizon is informative about average co-movement but not about tail dependence. The authors partly recognize this. A tail-dependence or quantile-based spillover measure would bridge the two pieces of evidence more convincingly than juxtaposition.

### 3.7 Scenario calibration

- **Unclear mapping.** Footnote 19 computes slowdowns as the difference between average growth two years before and two years after a crisis. How does this translate into a "4% decline in output relative to baseline" and an "8½% decline"? Cumulative level losses and growth differentials are different objects.
- **Relevance of the crisis distribution.** The distribution of historical crises (Reinhart–Rogoff; Laeven–Valencia) spans very different economies. China has a closed capital account, a state-controlled banking system, large reserves and fiscal space, as the authors stress in Section 2. A discussion of why the unconditional distribution is relevant, or a conditioning on comparable cases, would be welcome.
- **Shape of the path.** The time profile of the shocks needed to generate the Figure 10 path should be reported. If very large or serially correlated structural shocks are needed, that is informative about how far outside the estimation sample the scenarios lie.

### 3.8 Interpretation of U.S. results

- **The VAR cannot reflect current policy space.** The introduction (p. 2) and the conclusions attribute the smaller U.S. effect partly to "greater capacity at the moment… to ease monetary policy." The VAR is estimated on historical data and cannot reflect current policy space. Only the SIGMA simulations speak to this, so the attribution should be confined to Section 6.
- **Policy space was not abundant.** With the federal funds rate around 2–2½% in 2018–19, "sufficiently away from the ELB" deserves qualification. Please report the simulated U.S. policy-rate path in the severe scenario with financial spillovers.

### 3.9 Descriptive sections

- **Ranking index (Section 3.1).**
  - It is ordinal and equal-weighted, so it cannot measure magnitudes. A move from 15th to 6th says little about economic significance.
  - The inference that "indirect linkages… maybe quite important" does not follow from the ranking. It is in fact contradicted by Section 3.2, which finds indirect bank exposures small.
  - Sensitivity to the missing-data rules (footnote 5) and to weighting should be shown, along with the component rankings.
  - Figure 4's sources (BIS, IMF, World Bank) differ from the text (BIS, Bloomberg, Haver, IMF).
- **Exposure analysis (Section 3.2).**
  - It relies on gross exposures without loss-given-default or stress assumptions.
  - Classifying Mexico as an EME commodity exporter (Table 4) is questionable.
  - The acknowledged omission of U.S. commodity-sector borrowers, which the authors suggest "may have a larger impact on U.S. banks," is potentially important and could be at least roughly quantified.

---

## 4. Do the results support the conclusions?

**Supported, with caveats:**
- The qualitative ranking of real spillovers (EME commodity exporters > other EMEs > AFEs > U.S.), conditional on the identification scheme.
- The direction of the financial responses.
- The small size of direct U.S. financial exposures to China.

**Not adequately supported:**
- The claim that the U.S. hit "triples" and that financial channels are the primary transmission mechanism. This is an assumption-driven model output whose key inputs are undocumented.
- The claim that the 2015–16 episode shows spillovers "much more than" the VAR implies. No like-for-like comparison is made.
- The claim that financial channels "have increased in importance in recent years" (p. 19). There is no time-varying evidence apart from the visual trend in Figure 7, which remains at 2–5%.

---

## 5. Clarity and presentation

**Terminology and consistency.**
- Scenario names vary across sections: "adverse," "medium adverse," "medium," "mild," "severely adverse," "hard landing," "severe." Please standardize.
- The introduction's summary is inconsistent with Section 5.2.3:
  - The introduction says other EMEs are hit by "about half" of China's loss; Section 5.2.3 reports "close to 6 percent," i.e., over two-thirds.
  - The introduction says commodity exporters are hit by "¾"; please reconcile.

**Tables.**
- Table 7 appears garbled. The horizon-1 row reports only 79.9, and the columns of subsequent rows appear shifted.
- Tables 7 and 8 share identical titles. Please give them distinct, informative titles and notes.
- Table 6 header: "in % of bps" should be "in % or bps."
- Table 5 is dense and only lightly used; consider moving it to an appendix.

**Text and figures.**
- Footnote 11: "July 7" should presumably be January 7.
- Footnote numbering jumps from 23 to 26.
- Several typos need correcting: "socks," "addx," "commoved," "the this," "Tables 8," "structurally identically," "maybe quite important."
- Figures lack units in several cases (e.g., Figure 7's vertical axis), and figure notes should state the sample period and specification.

**Equations and structure.**
- In Section 4.1, the notation Q_t (time-varying) is unexplained, and equations (1)–(2) describe a bivariate system while the application has 22 countries.
- In Appendix A, the shock symbol ω_t is rendered inconsistently in the text.
- Section 2 reads as a policy briefing; it could be shortened, with its role in motivating the scenario design made explicit.

**Other.**
- The JEL code G28 seems ill-suited to the paper; consider F44 and F42.

---

## 6. Suggestions to strengthen the paper (summary)

1. Report the full SVAR specification (sample, lags, data definitions) and provide two-stage bootstrap inference, including bands for the scenario responses.
2. Add Chinese financial and exchange-rate variables to the VAR, or separately identify a Chinese financial shock. Explore alternative identification (sign restrictions; proxy-SVAR using high-frequency Chinese events).
3. Test for time variation in spillovers (sub-samples, rolling or TVP estimation) to support the "growing importance" claim directly.
4. Redesign the event study: define events ex ante, drop or address the taper-tantrum-confounded Event 1, compare like-for-like windows, and include placebo events.
5. Fully document the SIGMA risk-premium shocks (targets, size, persistence). Benchmark them against the VAR's financial responses to avoid double counting, and show sensitivity of the U.S. result to their size and persistence.
6. Provide a quantitative comparison with Dieppe et al. (2018), Gilhooly et al. (2018) and GVAR-based estimates.
7. Address Chinese GDP measurement concerns with alternative activity indicators.

---

## 7. Recommendation

**Major revision.** The topic is important, and the multi-method approach is a reasonable framework for a policy-relevant analysis. In its current form, however, the paper's distinctive conclusion is that financial channels dominate transmission to the U.S. That conclusion is not established by the evidence presented, and several empirical components lack the documentation and robustness analysis expected of a refereed contribution. With a clearer link between the event-study evidence and the model calibration, more careful identification, and complete reporting, the paper could make a useful contribution to the literature on China spillovers.