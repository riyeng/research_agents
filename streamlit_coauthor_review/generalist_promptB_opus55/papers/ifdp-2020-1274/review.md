# Referee Report

**Manuscript:** "How Much Will the Belt and Road Initiative Reduce Trade Costs?" (de Soyres, Mulabdic, Murray, Rocha, Ruta; IFDP 1274, February 2020)

---

## 1. Summary

The paper quantifies, ex ante, how transport infrastructure associated with the Belt and Road Initiative (BRI) would change shipment times and ad valorem trade costs. The authors proceed in four steps:

1. **Network construction.** They build a multimodal rail–maritime network in ArcGIS Network Analyst from the 2015 Delorme Atlas. Port processing times come from Slack et al. (2018) and border compliance times from Doing Business.
2. **Routing.** They compute shortest-time routes between city pairs before and after adding BRI rail and port projects drawn from Reed and Trubetskoy. The global database covers 1,000 cities in 191 countries; the regional database covers 71 BRI economies.
3. **Bounding mode choice.** They bracket mode switching with two scenarios:
   - a "lower bound" in which city-pair modal shares are held (approximately) fixed;
   - an "upper bound" in which a shift from sea to rail is allowed.
4. **Conversion to trade costs.** They aggregate to country pairs with population weights. They then convert time savings into ad valorem trade costs using Hummels and Schaur (2013) value-of-time estimates, aggregated to 47 GTAP goods sectors with pair-specific trade weights.

The headline findings are:

| Scope | Shipment time reduction | Trade cost reduction |
|---|---|---|
| World | 1.2–2.5% | 1.1–2.2% |
| BRI economies | 1.7–3.2% | 1.5–2.8% |

Gains are large along corridors and spill over to non-BRI pairs, for example Australia–Kyrgyzstan and Australia–Ethiopia.

The main contribution is a publicly available database of bilateral, sector-level trade cost shocks. These are designed as inputs to quantitative trade and CGE models; several companion papers already use them.

---

## 2. Overall assessment

**Strengths**

- The question is policy-relevant and the BRI is a first-order event in global infrastructure.
- A consistent, worldwide set of bilateral, sector-specific trade cost shocks is a genuinely useful public good. Its adoption in follow-on work attests to its value.
- The network approach, which takes interdependence among projects seriously, is the right conceptual frame. The examples of systemic spillovers (Kenya's gains depending on Myanmar/Pakistan projects; the Djibouti port affecting Australia–Ethiopia) are instructive.
- The authors are candid about several limitations: gauge, frequency, non-infrastructure components of the BRI, and static trade weights.

**Weaknesses**

As currently presented, the quantitative results rest on a chain of assumptions that are neither well justified nor subjected to sensitivity analysis. Several internal inconsistencies raise concerns about the trade-cost computation in particular. Much of the material needed to evaluate the work (project list, validation, value-of-time aggregation, country results, corridor results) is relegated to a supplemental appendix that is not provided. I therefore could not assess these components.

The paper is best viewed as a data/measurement paper. To meet that standard, it needs:

- more transparency;
- a systematic treatment of uncertainty;
- correction of some apparent inconsistencies.

My recommendation is **major revision**.

---

## 3. Major comments

### 3.1 The magnitude and units of the time-cost component (Section 4; Table 6; Section 5 summary table)

This is my most serious concern.

**What the numbers imply.** With total trade cost = tariff + transport + time cost, and only the time cost changing, the percentage reduction in total trade costs equals (share of time cost in total) × (percentage reduction in time), under linear valuation.

- The ratio of mean trade-cost reduction to mean time reduction is about 0.88 in both scenarios (1.05/1.19 lower bound; 2.19/2.49 upper bound).
- This implies that time costs make up, on average, close to 90% of total trade costs. That is far above what tariffs and freight margins in GTAP would suggest unless time costs are very large in levels.

**Value of time.** The summary table reports a mean `Value_of_time_HS2` of 0.066 and a maximum of 1.99.

- If these are fractions per day, the mean is 6.6% of value per day and the maximum is 199% per day.
- By comparison, Hummels and Schaur's estimates are commonly summarized as roughly 0.6–2.3% per day.
- Combined with a mean baseline of 22.9 days, a 6.6% daily value implies an ad valorem time cost of roughly 150%.
- This matches the reported mean `baseline_total_pre_BRI` of 1.56 (if this is 156% ad valorem).

**Maxima.** The maximum trade-cost reductions in Table 6 (61.52% and 65.16%) are *identical* to the maximum time reductions in Table 5. The same holds for every scenario in the Section 5 table (67.7, 71.3, 65.8). Under the stated formula this is only possible if tariff and transport costs are exactly zero for the relevant observations. That is implausible and suggests either a computational issue or an undocumented treatment of zeros.

**Requests to the authors:**

- (a) State units explicitly for every variable.
- (b) Report the distribution of the time-cost share in total trade costs.
- (c) Reconcile the value-of-time magnitudes with Hummels and Schaur (2013).
- (d) Explain the identical maxima.
- (e) Report results in absolute percentage-point changes in ad valorem costs (VoT × Δdays). These are much less sensitive to the baseline level of time costs.

Because downstream CGE and gravity papers ingest these numbers, getting this right is essential.

### 3.2 Applying Hummels–Schaur estimates

Hummels and Schaur identify the value of time from the air-versus-ocean margin for U.S. imports. Several extrapolations are made here without discussion:

- **Applying a marginal per-day value linearly** to the full 23-day transit time to construct baseline levels. As noted, only the marginal value matters for changes; the level drives the percentage figures.
- **Applying the same estimates to all origin–destination pairs**, regardless of importer income, distance, or market structure.
- **Applying estimates identified from air-shipped goods** to sea-versus-rail choices and to goods rarely air-shipped. Selection into air shipping means average valuations among non-air goods are likely lower.
- **Missing pairs.** The value of time is created only for "origin-destination pairs that contain at least one HS category that is traded." The treatment of pairs with zero trade, and whether they enter the world averages in Table 6, should be clarified.

At minimum, the authors should discuss these issues and show sensitivity to alternative value-of-time assumptions, for example the Hummels–Schaur confidence intervals or a uniform value per day.

### 3.3 Inconsistency between time-based gains and unchanged freight costs (upper bound)

The upper bound credits time savings from switching sea routes to rail, while assuming "transport costs are unchanged."

- Rail freight across Eurasia is typically considerably more expensive per unit than ocean freight. That is why the authors impose a strong maritime preference in the first place.
- Counting the time benefit of switching while ignoring the cost penalty overstates trade-cost reductions in the upper bound. It is internally inconsistent with the rationale for the maritime preference.

The upper bound should either net out a freight-cost differential or be explicitly reframed as a time-only bound with a discussion of the direction of bias.

### 3.4 What the "bounds" do and do not bound (Section 3a–b)

The lower and upper bounds bracket only the mode-switching dimension. Both are conditional on:

- all listed projects being completed, including those only "in the planning phase";
- the assumed post-BRI speeds being achieved;
- the port-delay rule;
- no congestion, capacity, or frequency constraints.

Calling the lower bound "conservative" or "minimum gains" is therefore misleading. On other dimensions the estimates may well be optimistic.

I suggest:

- relabeling, e.g., "no-mode-switch" and "mode-switch" scenarios;
- adding scenarios that weight projects by implementation status or drop planned-only projects.

The abstract refers to "completed and planned" projects. Results distinguishing these would be very informative.

### 3.5 Arbitrary parameters and absence of sensitivity analysis (Section 2c; Tables 1–3)

Each of the following is a choice with no reported source or sensitivity:

- **Rail speeds.** A uniform 50 km/h pre-BRI and 75 km/h post-BRI for all rail worldwide, with no source.
- **Maritime speed.** A uniform 25 km/h.
- **Maritime preference.** The "4×" rule.
- **Mode-switch threshold.** The 5% threshold.
- **Port improvement.** The 50% reduction in port delay, floored at 17.2 hours.
- **Road speed.** 25 km/h for the eight road links.
- **Snapping tolerance.** 10 km.

These parameters directly drive the results. The paper should provide a systematic sensitivity analysis, ideally Monte Carlo draws over plausible ranges, and report how headline and corridor-level numbers vary. Given the database's role as an input to other models, distributions or at least ranges for each pair-sector observation would substantially increase its value.

### 3.6 Calibration and validation of the baseline network

The paper states that the 4× maritime preference yields a representation "very much in line with other data sources," citing a maritime share of 82.3% of *trade routes*.

- This is compared with OECD figures of 80% of *volume* and 70% of *value*. A share of city-pair routes is not comparable to a volume or value share.
- External validation of baseline shipping times is relegated to the supplemental appendix, which is not provided.

Given that the baseline drives everything, key validation statistics belong in the main text, for example:

- correlations with observed transit times or carrier schedules;
- modal shares weighted by trade value or volume on a comparable basis.

### 3.7 Border and port delays (Section 2c, Tables 2–3, footnote 8)

The border delay treatment is ambiguous and possibly problematic.

**Transit borders.** The bilateral penalty is the origin's export time plus the destination's import time, incurred "whenever a border is crossed."

- If it is incurred once, transit through several Central Asian countries is free at intermediate borders. This biases rail routes favorably.
- If it is incurred at every crossing using origin/destination values, transit-country conditions are ignored.

Please clarify, and consider using transit-country border times.

**Scope of the Doing Business indicator.** The Doing Business "border compliance" measure refers to a standardized shipment through the economy's main port or border crossing. It is not a land-border transit time.

**Port time.** Slack et al. measure *vessel* time in port, not cargo dwell time. Combining it with Doing Business border compliance, which itself includes port or border handling, risks double counting.

### 3.8 Network scope and sample selection

**Excluded modes.** Excluding roads (except eight cases) and air is defensible for global maritime trade. It is much less so for the landlocked BRI economies, where roads carry a large share of regional trade. This likely biases both the baseline and the relative gains for Central Asia and parts of Africa.

**Excluded cities.** Any city more than 10 km from a network element is dropped (footnote 5). Cities with inconsistent snapping across scenarios are also dropped manually (footnote 9). The authors should report:

- which cities and countries are dropped;
- how many countries are represented by few or no interior cities.

**Gauge breaks.** The authors acknowledge omitting gauge breaks. This is quantitatively important on Eurasian land routes (1435 mm vs. 1520 mm). It again favors rail in the upper bound.

### 3.9 Baseline network and project timing

The baseline network is the 2015 Delorme Atlas, while the BRI was announced in 2013. Projects completed before 2015 may already be embedded in the baseline, in which case their gains are omitted. Conversely, other non-BRI projects are not modeled, so the counterfactual is not clean. Please describe how this was checked.

**Project list transparency.** The list is "validated with the help of World Bank country teams." The validation procedure and the resulting additions and deletions should be documented. The paper should also report the list's composition: kilometers of new versus upgraded rail and number of ports, by country and status.

### 3.10 Aggregation choices (Section 3c; Section 4b)

**City-pair weights.** City pairs are weighted by the *sum* of origin and destination populations. A large origin city therefore receives a high weight even when paired with a tiny partner. A product of populations (or of GDPs), as in standard gravity-based aggregation of bilateral distances, is more natural. Results should be shown to be robust.

**GTAP aggregation.** The mapping from 191 countries to 140 GTAP regions plus a residual is not described. How are composite regions handled?

**Unweighted averages.** The world and BRI averages in Tables 4–7 appear to be simple averages over country pairs (and sectors). The abstract nonetheless refers to "aggregate trade costs." Simple averages give equal weight to negligible flows. Trade-weighted (or GDP-weighted) averages should be reported alongside, with the static-weight caveat the authors already note.

**Inconsistent figures for BRI economies.** The headline BRI figures (1.7–3.2% time; 1.5–2.8% cost) differ from Table 5 (2.37–3.96% within the BRI region, global database). The difference in definitions, presumably BRI economies with all partners versus within-BRI pairs, should be stated explicitly.

**Symmetry claim.** Section 4b claims that time results are "inherently symmetric across country-pairs." This conflicts with the directional border penalty, since the export time of A plus the import time of B differs from the export time of B plus the import time of A. Please reconcile.

### 3.11 Interpretation of country examples

The Mongolia–Kenya comparison is meant to show that the largest decreases are not captured by countries with the most investment. However, Kenya also builds 1,800 km of new rail and a port, so the "even though" phrasing is confusing. The example does not establish the claimed pattern. A systematic scatter of country gains against project kilometers or investment would make the point convincingly.

---

## 4. Minor comments

1. **City count.** The abstract reports 1,818 cities in the regional database; the text and footnote 9 report 1,964. Please reconcile.
2. **Broken cross-reference.** Section 4b contains "Error! Reference source not found."
3. **Corridor figures not shown.** The abstract's corridor-level figures (up to 11.9% time and 10.2% cost) do not appear in the main text. Please include at least a summary table.
4. **Zero shipping time.** `baseline_days_pre_BRI` has a minimum of 0, which implies zero shipping time for some international pairs. Please explain, e.g., whether domestic pairs or contiguous cities are included.
5. **Extreme outliers.** Maximum reductions of 61–79% are extreme. Please identify these pairs and explain them. They may reflect previously unconnected or poorly snapped cities rather than plausible BRI effects.
6. **Table 4.**
   - The text refers to "the first column" showing that East Asia and Pacific has the largest gains. The lower-triangular presentation makes this hard to read; please present the full matrix.
   - State whether it is weighted.
7. **Table 7.** The note says "Lower Bound." Confirm this, and provide the upper-bound counterpart.
8. **Bases of the means.** The Section 5 table mixes means over country pairs (time) and over country-pair-sectors (cost). Please make the base of each statistic explicit.
9. **Figures 3–4.** Legends, units, and color scales should be described; lower-bound versions should also be in the main text or clearly referenced.
10. **Citation years.** Several references in the introduction carry different years from the reference list (e.g., de Soyres, Mulabdic and Ruta 2018 vs. 2019; Baniya, Rocha and Ruta 2018 vs. 2019; Reed and Trubetskoy 2018 vs. 2019). Minor and Hummels (2013) is listed but not cited in the text. Its GTAP time-cost database seems a natural benchmark for comparison with the value-of-time aggregation.
11. **Typos.** "Kirghizstan" should be "Kyrgyzstan"; "Thimpu" should be "Thimphu"; "1,000km or upgraded rail" should be "of"; "allows to include" and similar constructions need fixing.
12. **Inconsistent supplemental references.** The online appendix is referred to inconsistently as "supplemental appendix," "online appendix," and "annex." Since key content (project list, validation, value-of-time aggregation, mode-switch procedure) lives there, the paper should make clear what is where. Ideally the essential elements should be brought into the main text.

---

## 5. Suggestions to strengthen the contribution

- **Uncertainty.** Provide a systematic uncertainty analysis: parameter ranges for speeds, the maritime preference, port and border rules, and value-of-time draws. Report percentile bands for the headline and corridor results, and ideally distribute them with the database.
- **Project status.** Separate effects by project status (completed, under construction, planned). This substantially improves policy relevance.
- **Full cost accounting for mode switching.** Incorporate even a stylized rail–sea freight-rate differential so that the upper bound is not time-only.
- **Weighted aggregates.** Report trade-weighted aggregates and absolute ad valorem changes alongside percentage changes.
- **Validation against observed data.** Show validation in the main text against observed transit times on key corridors, e.g., China–Europe rail and Asia–Europe sea routes.
- **Positioning.** Clarify the paper's position as an ex ante measurement exercise rather than causal evidence. Discuss explicitly how the database should and should not be used downstream: as exogenous trade cost shocks, subject to the caveats above.

With these revisions, the paper could make a solid and lasting contribution as a reference dataset for quantitative analysis of the BRI.