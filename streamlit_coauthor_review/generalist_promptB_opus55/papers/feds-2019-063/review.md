# Referee Report

**Manuscript:** "Exporters of Services: A Look at U.S. Exporters outside of the Manufacturing Sector" (FEDS 2019-063)

---

## 1. Summary

The paper documents stylized facts on U.S. firms in service industries that sell to foreign customers. Its data source is the Compustat customer segment file, which records customers that account for at least 10 percent of a public firm's sales under SFAS 14/131.

**Data construction.** The author:
- matches customer names to Compustat firms;
- assigns a foreign or domestic status using the customer's headquarters, name-based imputations, and the reported market segment;
- defines "services exports" as foreign sales by firms whose primary NAICS code lies in wholesale, retail, transportation, business, or personal services.

**Facts documented.** The paper documents:
- export participation;
- the Bernard et al. (2009) extensive/intensive margin decomposition, extended to a customer margin;
- buyer–seller network features (match types, degree assortativity, size sorting);
- exporter premia;
- entry, exit and survival;
- a time-series growth decomposition.

**Three headline differences from manufacturing:**
1. Lower export participation.
2. Larger exporter "size premia," specifically in market valuation.
3. Lower post-entry survival.

**Calibration.** A one-line Melitz–Pareto calibration then infers that services firms face fixed export costs "two-to-three times" those of manufacturers.

**Assessment.** The question is important and the U.S. evidence base on services exporters is thin, so the motivation is sound. The customer dimension is a genuinely interesting angle. However, in its current form the paper has serious problems:
- The data measure something materially different from exports.
- Several headline facts are plausibly mechanical consequences of the 10-percent disclosure threshold or of Compustat consolidation.
- A number of internal numerical inconsistencies undermine confidence in the results.
- The calibration does not identify fixed costs separately from other objects, and its inputs do not match the reported facts.

I elaborate below.

---

## 2. Importance, originality, and relation to the literature

**Importance and originality.** The topic is clearly relevant. The firm-level services trade literature is dominated by European data (the paper cites Belgium, Germany, Austria, the U.K., France, Slovenia, Finland, Ireland and Italy), and U.S. evidence is scarce. Using the customer segment data for trade, and in particular for services, is novel to my knowledge. The customer-margin decomposition connects the paper to the two-sided heterogeneity literature (Bernard, Moxnes and Ulltveit-Moe 2018; Carballo et al. 2018).

**Positioning.** The positioning could be sharper.

- **Relation to U.S. data sources.** The paper does not discuss the BEA's firm-level surveys of international services transactions (e.g., the BE-125/BE-120 surveys). These are the natural U.S. benchmark, and the paper should explain what Compustat offers relative to them (public availability, customer identities, financial variables) and what it lacks.
- **Which findings are new.** Much of Section 3 replicates known regularities (rarity of exporting, exporter premia, dominance of the intensive margin, turnover). The paper should state clearly which findings are genuinely new rather than confirmations. The customer-network and assortative-matching results are the most novel, but they receive the least careful treatment (see Section 5).
- **Duplicated footnotes.** Footnotes 2 and 3 are verbatim duplicates and should be consolidated.

---

## 3. Data and measurement (central concern)

The validity of every result depends on whether "having a ≥10%-of-sales customer headquartered abroad" is a good proxy for "exporting services." I see several first-order problems.

### 3.1 The 10-percent threshold redefines both the extensive and intensive margins

A firm is classified as an exporter only if a *single* foreign customer accounts for at least 10% of its sales. Firms with many small foreign customers, which is plausibly typical of consulting, software, financial, travel and transport services, are classified as non-exporters. Several implications follow.

- **Participation selects on customer concentration, not just exporting.** Measured participation (Table 1, Table A3, Figure 5) is a joint outcome of exporting and having a concentrated customer base. If services firms have more diffuse customer bases than manufacturers, the first headline fact (lower participation) could arise purely from disclosure. This is a direct competing explanation for the paper's main mechanism, and it needs to be addressed, for example:
  - by controlling for, or conditioning on, customer concentration (e.g., the share of sales covered by any disclosed customer, domestic or foreign);
  - by comparing participation among firms with similar numbers of disclosed domestic customers.
- **The customer margin is censored by construction.** No firm can have more than ten customers at the threshold (voluntary disclosures aside). This mechanically compresses the extensive margins and inflates the intensive margin's share in Table 3 and Table A6.
  - The paper notes that its result differs from Bernard et al. (2009) and attributes this "in part" to the sample. I think the truncation is likely the main driver.
  - The paper should either show that results hold among firms not near the cap, or present this decomposition as uninformative about true margins.
- **Export shares are bounded below.** Column 3 of Tables 1/A3 ("average share of exports in total shipments") is computed only over disclosed foreign major customers, so it is bounded below at roughly 10% for exporters. It is not comparable to conventional export intensity.
- **Spurious dynamics.** Entry and exit (Section 3.2) will be heavily contaminated by customers crossing the 10% line. A foreign customer moving from 10.5% to 9.5% of sales is recorded as an "exit." Because services firms may have more volatile customer shares, the third headline fact (lower survival) is vulnerable to this.

A robustness exercise is needed, for example:
- defining exit only when a foreign customer disappears and does not reappear;
- defining exit only when the customer's share falls well below the threshold;
- requiring the firm to remain in Compustat with continued customer disclosure.

### 3.2 Consolidated reporting conflates exports with foreign-affiliate sales

Compustat financials are consolidated, and customer disclosures refer to consolidated revenue. A U.S. parent whose foreign subsidiary serves a foreign customer locally (GATS mode 3) would be classified as "exporting." Conversely, a U.S. firm selling to the U.S. subsidiary of a foreign multinational is classified as exporting, because the paper uses the customer's *headquarters*. Sales to a foreign affiliate of a U.S. multinational are classified as domestic.

This contradicts the statement in Section 3 that the data "likely" capture mode 1 (cross-border supply). It also means the exporter premia in Tables 5/A10 may partly be multinational premia. The paper should:
- discuss this explicitly;
- if possible, use Compustat geographic segment data (foreign assets or foreign operating segments) to flag multinationals and show that results are robust to excluding them or controlling for foreign presence.

### 3.3 Matching and imputation

- **Imputation share is not reported clearly.** The name-matching step yields 74,353 firm-customer-year observations, but foreign status is assigned to 449,015 observations. Thus the overwhelming majority of classifications come from name-based or segment-based imputation and manual searches, which receive one sentence of description. The paper should:
  - report the share of observations classified by each method;
  - give examples of the imputation rules;
  - provide a validation exercise (e.g., a random audit, or agreement between methods where both apply);
  - show that the main facts hold in the name-matched subsample.
- **Meaning of "transactions."** It is unclear how observations recorded as geographic regions (footnote 5) enter the firm–customer analysis, and how the 15,000 zero-value transactions are treated in participation counts.
- **Firm universe.** Compustat North America includes Canadian firms and foreign issuers. The paper should state whether the sample is restricted to U.S.-headquartered firms.
- **Customer sizes for foreign customers.** Customer employment and sales (Figures 3–4) are available only for customers matched to Compustat North America. For *foreign* customers this is a small, highly selected group (cross-listed or Canadian firms). Please report how many foreign matches underlie the sorting figures.

### 3.4 Defining services by the seller's industry

The paper acknowledges that service-industry firms also export goods. However, the argument in Section 3.1 that customer NAICS codes distinguish goods from services exports is not valid. A software firm selling to a manufacturer exports a service; a wholesaler selling to a retailer exports goods. Table A4 therefore says nothing about the product mix.

Including wholesale and retail trade in "services" is especially problematic, since these firms' foreign sales are presumably mostly goods. I would recommend:
- presenting core results separately for sectors where the product is unambiguously a service (information, finance, professional services, transportation);
- treating wholesale and retail as a separate category.

### 3.5 Sample period

- **Inconsistent windows.** Cross-sectional results use 2003–2007, while dynamics use 2000–2016. Please justify this choice and show that the cross-sectional facts hold for the full period.
- **Disclosure and coverage changes.** Figure 5 shows participation more than doubling in wholesale and business services. Before interpreting this as more exporting, the author should rule out changes in disclosure practice and in Compustat coverage, or benchmark the trend against BEA aggregate services exports.

### 3.6 Representativeness

Table A1 helpfully documents the skew toward large firms. The response, using manufacturing within Compustat as the benchmark, is sensible. However, it only works if the selection into Compustat and into disclosure is similar across sectors, which is doubtful given Table A1 (e.g., 54% of business-services firms have 500+ employees vs. 84% in personal services). The paper should acknowledge that differential selection undermines the within-Compustat comparison and, ideally, reweight by size class.

---

## 4. Empirical analysis: specific issues and internal inconsistencies

### 4.1 Exporter premia (Tables 5, 8, A10)

- **Log points misread as percentages.** Coefficients are in log points but are described as "percent differences." For example, 0.875 log points is about 140%, not 87%, and 0.795 is about 121%. Please convert using exp(β)−1 or describe the coefficients as log points.
- **Missing inference details.** Tables 5 and 8 report no standard errors, no number of observations, and no indication of clustering. With repeated firm-year observations, standard errors should be clustered by firm.
- **Interpretation of column 2.** The text says "unobserved heterogeneity across sectors dampens exporters' premia" and then that premia are "magnified after controlling for industry fixed effects." This is muddled. It also matters substantively: it implies exporters are concentrated in industries with *smaller* firms, which deserves comment.
- **The second headline fact is fragile and mislabeled.** The claim that "size premia at services exporters are significantly higher" rests on a single coefficient: the market-value interaction (0.310) in Table A10. The revenue, labor productivity, CapEx and K/L interactions are all insignificant, and the revenue interaction is negative.
  - Market capitalization is a forward-looking, financially determined variable, not a size measure in the usual sense. It is also odd that the manufacturing market-value premium is zero (0.019) conditional on employment.
  - Notably, Section 4 relies on the *absence* of a revenue-premium difference to impose a common κ. This sits uneasily with presenting "higher size premia" as a key fact.
  - I would recommend reframing this fact (e.g., "higher valuation premia") and removing it from the trade-cost narrative unless a mechanism linking valuation premia to trade costs is spelled out.
- **Productivity measurement.** "Real output per worker" requires a deflator, and Compustat employment is worldwide. Please describe the construction.
- **Missing legend.** The Table A10 legend lists ** but no coefficient carries it, and the 0.088 standard error on Y/L is not commented on.

### 4.2 Margins decomposition (Tables 2, 3, A5–A7)

- **Density appears inconsistent with its definition.** Density is defined as π/(n·c), with π the number of customer–country pairs with positive trade. If each customer is assigned one country (its headquarters), then π = c and density equals 1/n. Density would equal 1 only if n = 1.
  - Yet Table 2 reports density of 1.0 at the 75th–99th percentiles, where the number of countries is 2–11.
  - Moreover, the 99th percentile shows 11 countries but only 5 customers. This is impossible if each customer has a single location, unless geographic-region observations are counted as countries without being counted as customers.
  - Please clarify how n, c and π are constructed. As it stands, the decomposition is not interpretable.
- **Missing units.** Units of "Avg. Exports" are not reported (thousands or millions of dollars?).

### 4.3 Network facts (Table 4, Figures 1–4, Tables A8–A9)

- **One-to-many is misinterpreted.** By the paper's own definition, "one-to-many" denotes *exporters with a single connection* matched to customers with multiple connections. The share of 52% of value therefore reflects *customers* with many U.S. suppliers. It does not, as the text states, show "the dominant role of a small group of exporters … through their extensive connections."
- **Degree is truncated on both sides.** A customer's degree counts only U.S. public firms for which it is a ≥10% customer. Negative degree assortativity can arise mechanically under such truncation. A null comparison (e.g., randomly reshuffled links preserving degree distributions) would help.
- **Specification and comparisons.**
  - Table A9's note describes a regression of the "average number of exporters per customer on the number of customers per exporter," whereas the text discusses an elasticity. Please state whether the regression is in logs and report standard errors.
  - The text says services are "just a little below" manufacturing (−0.3 vs. −0.41), but Table A9's services coefficients range from −0.18 to −0.42. An aggregate services coefficient should be reported.
  - The interpretation that steeper declines indicate "higher concentration and lower transaction costs in the trade sectors" is not derived from any model and seems to run opposite to the numbers: the decline is *flatter* in wholesale and retail.
- **Sorting claim is unsupported.** "Our estimates point to stronger sorting for services" is not supported by any reported estimate. The manufacturing counterparts of Figures 3–4 and a formal statistic (e.g., rank correlation with a test of the difference) are needed.

### 4.4 Dynamics (Tables 6–8, Figure 6)

- **Table 6 shares do not add up.** By the note's definitions, entrants plus continuing firms should account for all current exporters. They do not: for example, 11.8 + 79.6 = 91.4% for manufacturing, and 23.0 + 61.9 = 84.9% for retail. Please reconcile.
- **Survival figures contradict each other.**
  - Table 6 reports that 13% of manufacturing entrants and about 15–21% of services entrants exit after one year.
  - Section 3.2 and Figure 6 report one-year survival of 71% vs. 62%, i.e., exit rates of 29% vs. 38%.
  - These cannot both be correct under the same definitions, and the third headline fact rests on them.
- **Twenty-year survival with a 17-year panel.** The text reports survival "20 years after entry," but the panel covers 2000–2016. Please explain (left-censoring, or use of earlier data?).
- **"Catch-up" claim.** The statement that services "catch up" is inconsistent with 1% vs. 0.5% at the tail, since the ratio worsens.
- **Exit from Compustat counted as export exit.** Delisting, M&A and dropping customer disclosure all appear as export exit. These events should be separated, for example by conditioning on firm survival in Compustat.
- **Broken citation.** "as in ?" is a broken citation in the discussion of Table 7.

### 4.5 Growth decomposition (Table 9, A11)

- **Averages do not match the table.**
  - Simple averages of Table 9 give total growth of about 4.9% (text: 4.5%), intensive about 4.5% (text: 4.2%), net entry about 0.16%, and net customer about 0.23%.
  - The intensive share of about 92% is close to the text's claim, but the reported averages should match the table, or the averaging method should be stated.
- **Sample entry conflated with export entry.** Firms entering Compustat (IPOs) would appear as export "entry," and exits from Compustat as export exit. The decomposition should distinguish sample entry and exit from export-market entry and exit.

---

## 5. The calibration (Section 4)

This section offers the paper's main quantitative takeaway (the abstract's "two-to-three-time higher fixed costs"), but it is the weakest part.

### 5.1 Identification

- **Equation (1) uses the wrong revenue concept.** It uses *total* revenue, r_i/σ ≥ f. In Melitz, the export condition involves *export* revenue, which depends on iceberg costs τ^{1−σ} and foreign demand. The object recovered as "f" is therefore a composite of fixed costs, variable trade costs and foreign market size. It cannot be interpreted as fixed costs specifically, and differences across sectors in τ (central to services; cf. Gervais and Jensen 2019) load directly into it.
- **Pareto scale normalization.** Equation (3) normalizes the Pareto lower bound to one. Taking ratios across sectors requires the scale parameters to be equal or explicitly accounted for, and they surely differ.
- **The second Pareto parameter is not addressed.** Under the standard Melitz–Pareto setup, the revenue tail index equals θ/(σ−1), so κ and σ are not independent. Using Gervais–Jensen σ's alongside separately calibrated κ's should be reconciled.

### 5.2 Inputs do not match the reported facts

- **The κ values imply a services participation rate of about 0.15.** Equation (5) with μx/μ = 1.68 and sx = 0.41 gives κ_m = 1.72, as stated. However, κ_s = 3.03 with μx/μ = 1.87 implies sx ≈ 1.87^(−3.03) ≈ 0.15.
  - That is the *retail* participation rate in Table 1, not the services average. The introduction states the services average is about 15 points below 41%, i.e., about 0.26.
  - With sx_s ≈ 0.26 and a common κ in [1.72, 3.03], the participation-only fixed-cost ratio is roughly 1.16–1.30, not 1.4–1.7.
  - Multiplying by σ_m/σ_s = 8.14/5.88 ≈ 1.38 gives about 1.6–1.8, i.e., well below "two-to-three."
- **The σ ratio is misstated.** The text says the elasticity discrepancy alone implies a 1.5× difference, but 8.14/5.88 ≈ 1.38.
- **Source of the premia is unclear.** Please state the source of the premia 1.68 and 1.87. Equation (5) requires a ratio of *arithmetic means of levels*, whereas the paper's regression premia are log-point differences of conditional means. These are not the same object. Coincidentally, exp(0.520) = 1.68, which is the *services* revenue premium in Table 5, column 1; please verify the assignment to sectors.
- **Inconsistent headline numbers.** Section 4 concludes "about twice as large," while the abstract and conclusion say "two-to-three times." These should be reconciled.

### 5.3 Sunk costs

The claim that survival differences imply services sunk costs are "less-than-twice as large" as in manufacturing is asserted without any derivation or reference to specific equations in Albornoz et al. (2016). Attributing the *entire* survival gap to sunk-to-fixed cost ratios is a strong assumption. Plausible alternatives include:
- greater demand uncertainty or project-based contracts in services;
- customer-share volatility around the disclosure threshold (Section 3.1 above).

Either the model should be presented and the mapping derived, or the claim should be dropped.

### 5.4 Interpretive tension with the paper's own story

Lower survival is read as a *lower* sunk-to-fixed cost ratio. This is not obviously evidence of "larger trade costs," as the abstract asserts for all three facts. The narrative that "all three facts point to higher trade costs" should be tempered and alternatives discussed.

My recommendation is to present the calibration as an illustrative back-of-envelope with explicit caveats, or to replace it with a structural exercise that separately identifies τ and f (e.g., using the export-intensity distribution, which Melitz–Pareto ties to τ).

---

## 6. Do the results support the conclusions?

Taking each headline fact in turn:

- **Fact 1 (lower participation).** This is descriptively supported within Compustat. However, its interpretation as trade costs is not distinguished from differential customer concentration and disclosure.
- **Fact 2 (higher size premia).** This is supported only for market valuation, a single coefficient, and is contradicted for revenue. It should be reframed.
- **Fact 3 (lower survival).** The supporting statistics are internally inconsistent (Table 6 vs. Figure 6) and potentially driven by threshold crossings and sample attrition.
- **The calibration's "two-to-three times" fixed costs.** This does not follow from the reported inputs and is not identified as a fixed cost.

The conclusion's claim that these estimates are "an important step" toward understanding policy responses is therefore premature.

---

## 7. Presentation

- **Figures.** Figures 1–6 are referenced, but their axes, units and fitted-line estimates should be described in notes. The manufacturing counterparts of Figures 1–4 should be shown.
- **Tables.**
  - Report N, standard errors and clustering throughout.
  - Table 1's note refers to the "third column" summing to 100, but it is column 1 that represents distributions.
  - In Table 1, NAICS 522 and 525 both show 21.3%; please check.
  - Cells such as Repair & Maintenance (70% exporters) and Hospitals (2% exporters with a 30% export share) suggest very small cell sizes. Report counts and suppress or flag thin cells.
- **Typos and references.**
  - Typos include "majoity," "generalizabity," "perfomance," "rephrases," "Statement No. 14 (1976)" formatting, and "the authors" for a single author.
  - The Bernard–Jensen–Schott "Importers, exporters, and multinationals" reference is incomplete.
  - Footnote 12 reports "0.14 percent" for German services firms, which is presumably 14 percent.
- **Equations and structure.** Equation (4) is typeset ambiguously in the circulated version. The discussion would also benefit from a short "measurement caveats" subsection collecting the limitations in one place.

---

## 8. Suggestions for a revised version

1. **Reframe the object of study.** Make clear that the data measure sales to *major foreign customers* by public firms. Discuss explicitly how the 10% threshold shapes each margin.
2. **Address disclosure selection directly.** Condition on, or control for, overall customer concentration. Show participation and premia among firms with comparable domestic-customer disclosure. Report results for transitions robust to threshold crossings.
3. **Separate exports from foreign-affiliate sales.** Use geographic segment data to flag multinationals, and reconsider the mode-1 claim.
4. **Validate the foreign-status imputation.** Report the share classified by each method and check robustness in the name-matched subsample.
5. **Report results for "core" services separately.** Treat information, finance, professional services and transportation separately from wholesale and retail.
6. **Reconcile all internal inconsistencies.** These include density versus country/customer counts, Table 6 sums, Table 6 versus Figure 6 survival, the 20-year horizon, Table 9 averages, the σ ratio, and the implied sx in the calibration.
7. **Benchmark against external data.** Compare manufacturing results to published Census/LFTTD statistics for large or public firms, and services aggregates to BEA, to establish external validity.
8. **Rework or downgrade the calibration.** Distinguish f from τ and foreign demand. Derive the survival/sunk-cost mapping or remove it. Align the abstract and conclusion with the actual numbers.
9. **Strengthen the network section.** Provide manufacturing comparisons, formal statistics for sorting, and a null model for degree assortativity under truncation.

---

## 9. Overall assessment

The paper addresses a worthwhile gap and uses a creative data source. The customer-level dimension could make a useful descriptive contribution. At present, however:
- the measurement concept diverges substantially from exporting;
- the key differences relative to manufacturing are not shown to be robust to the mechanical features of the data;
- several numbers are internally inconsistent;
- the quantitative conclusion on trade costs is neither identified nor consistent with the paper's own inputs.

For a general or top field journal, I would not recommend publication. For a field or policy-oriented outlet, I would recommend **major revision**. That revision would need to center on the measurement and robustness issues in Sections 3–4 of this report, a corrected and appropriately caveated calibration, and a narrower framing of the contribution as descriptive evidence on large U.S. public firms' major foreign customer relationships.