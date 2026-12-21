# Referee Report

**Manuscript:** "How Much Will the Belt and Road Initiative Reduce Trade Costs?"
**Authors:** de Soyres, Mulabdic, Murray, Rocha, and Ruta
**IFDP No. 1274 / published in *International Economics***

---

## 1. Summary of the Paper

The paper asks how much the transport infrastructure component of China's Belt and Road Initiative (BRI) will reduce shipment times and, through the "value of time," ad valorem trade costs. The exercise is a calibrated simulation rather than an econometric study.

The method proceeds in three steps. First, the authors assemble a georeferenced list of BRI-linked rail and port projects (building on Reed and Trubetskoy, 2019), validated with World Bank country teams. Second, they build a multimodal (rail + maritime, plus eight road exceptions) network in ArcGIS Network Analyst and compute shortest-time paths between all city pairs, both with the existing network ("pre-BRI") and with the network augmented by BRI projects ("post-BRI"). Speeds are assumed (Table 1: 25 km/h maritime, 50 km/h existing rail, 75 km/h upgraded/new rail), port dwell times come from Slack et al. (2018) regional averages, border times from *Doing Business* "border compliance." Two variants are produced: a lower bound that suppresses modal switching and an upper bound that permits maritime-to-rail switching where BRI projects plausibly cause it. Third, changes in shipment days are converted to ad valorem equivalents using Hummels and Schaur (2013) HS2/HS4 "value of a day" estimates, re-aggregated to 47 GTAP goods sectors with bilateral-pair-specific trade weights, and then expressed as a share of total trade costs defined as tariff + freight + time cost (GTAP v10).

Main findings: world average shipment times fall 1.2–2.5 percent and trade costs 1.1–2.2 percent; for BRI economies, 1.7–3.2 percent and 1.5–2.8 percent. Gains are highly heterogeneous, concentrated in East Asia & Pacific and South Asia, and—because of network effects—extend to non-BRI countries (e.g. Australia–Rwanda, −0.5 percent). Corridor-level declines reach 11.9 percent in shipment time (stated in the abstract, though the supporting material is in a supplemental appendix not provided).

---

## 2. Overall Assessment

This is a careful, well-executed **data-construction and measurement** paper. Its principal contribution is not a new theoretical insight or a causal estimate, but a publicly available, disaggregated database of BRI-induced changes in bilateral sectoral trade costs, which has in fact become an input to a substantial body of subsequent work (de Soyres, Mulabdic and Ruta 2019; Baniya, Rocha and Ruta 2019; Maliszewska and van der Mensbrugghe 2019; Bird, Lebrand and Venables 2019). Judged as such — an infrastructure-and-measurement paper for a good field/general-interest journal — it clears the bar. The network approach is the right one, the authors are generally candid about their assumptions, and the emphasis on network spillovers to non-participating countries is a genuinely useful and non-obvious point.

My concerns are of three kinds: (i) the paper does not do enough to show that the *changes* it computes are robust to its many free parameters; (ii) the "lower bound"/"upper bound" language considerably overstates what the two scenarios bound; and (iii) several important pieces of the argument — external validation, the HS-to-GTAP aggregation, corridor results headlined in the abstract — are relegated to a supplemental appendix that is not part of the reviewed material, which makes parts of the paper impossible to evaluate as submitted.

---

## 3. Importance and Originality

**Strengths.** The question is policy-relevant and of first-order interest: the BRI is arguably the largest infrastructure program in modern history, and before this literature there was no systematic, geographically explicit quantification of its trade-cost implications. The paper's explicit framing around *network* interdependence — that the return to a new rail segment depends on whether the port at its terminus is upgraded (Section 2, p. 4) — is correct and important, and the Kenya example (p. 12: Lamu/LAPSSET gains magnified by rail in Myanmar, Thailand, Pakistan and ports at Kyaukpyu and Gwadar) illustrates it well.

**Limitations.** Originality is more in implementation than in concept: the combination of GIS least-cost routing with Hummels–Schaur time valuations is a recognized approach (the authors themselves cite Minor and Hummels 2013, who built a GTAP database of ad valorem time costs). The novelty is the BRI project list and the global/regional coverage. That is a real but circumscribed contribution, and the paper would be strengthened by being more explicit about how its methodology differs from Minor and Hummels (2013) beyond the counterfactual network.

---

## 4. Relation to the Literature

The literature review (Section 1, p. 3) is accurate but thin. Three gaps:

1. **The quantitative spatial economics literature is absent.** Allen–Arkolakis-, Redding–Rossi-Hansberg-, or Donaldson–Hornbeck-style market-access frameworks are the natural benchmarks for translating infrastructure into economic outcomes, and Fajgelbaum–Schaal-type optimal-network work is directly relevant to the authors' own closing remark that they "do not investigate what network of infrastructure would maximize efficiency" (p. 20). A paragraph situating the paper relative to that literature would clarify what the database can and cannot be used for.

2. **The "value of time" literature is used, but not interrogated.** Hummels and Schaur (2013) identify time valuations from *U.S.* air-versus-ocean import choices. The paper applies those elasticities to, e.g., Kyrgyzstan–Tanzania trade in 2020. This external-validity step deserves explicit discussion (see §7 below), not a one-line endorsement ("to our knowledge, these results constitute the most comprehensive and detailed estimates," p. 14).

3. **Contemporaneous BRI work** is cited only as downstream users of the database. Some discussion of whether other independent estimates of BRI trade-cost reductions exist, and how they compare, would help readers judge magnitudes.

---

## 5. Conceptual Framework

The conceptual chain is: BRI projects → denser/faster network → shorter least-cost shipment times → lower ad valorem time cost → lower total trade cost, where

Trade Cost = tariff + transport + time cost  (p. 15)

Several issues.

**(a) The additive trade-cost decomposition is imposed, not derived.** No model is written down. In particular, the assumption that "both tariff and transportation costs are unchanged" (p. 15) is strong and almost certainly biases results in an ambiguous direction. Building rail and ports changes freight rates: new capacity should reduce per-unit money costs, which would make the reported figures *understate* cost declines; but the upper-bound modal switch from sea to rail *raises* money freight costs, which would make reported declines *overstate* the fall in total trade costs. The authors acknowledge the latter in passing ("might be more expensive but also significantly faster," p. 9) but never carry the implication through. As written, the upper bound is not an upper bound on trade-cost reduction at all: a route that switches from ship to rail saves time but pays more freight, and the paper counts only the saving. **This is the single most important logical problem in the paper** and should be addressed either by bounding the freight-cost increase or by relabelling the scenarios.

**(b) There is no behavioural margin.** Shipment times are computed on engineering least-cost paths for a *representative* shipment, independent of sector, value density, shipment size, or the relative price of modes. Yet the conversion step uses sector-specific time valuations, which are precisely estimates of the heterogeneous willingness to pay for speed. There is a tension: sectors with high time value would optimally route differently (and often fly), so applying a common routing to all 47 sectors is internally inconsistent. The authors flag modal choice as future work (p. 20); a minimal fix would be to show how results change if high-time-value sectors are assumed to be unaffected (because they already fly), which would presumably attenuate the aggregate trade-cost effect.

**(c) Air transport is excluded entirely** (p. 4), justified by the 80/70 percent maritime shares and ~90 percent water+land share for BRI countries. But air's share *in value* of trade for precisely the time-sensitive sectors that drive the ad valorem conversion is large. Excluding air is defensible for routing but consequential for the value-of-time mapping, and should be discussed.

**(d) Aggregation of city-pair results to country pairs uses the *sum* of origin and destination city populations as weights** (p. 11). This is an unusual and unmotivated choice; it is neither a trade-weighted nor a gravity-consistent aggregator, and the sum (rather than, say, the product, which is the standard gravity proxy for bilateral interaction) gives large weight to pairs involving one megacity and one small city. Please justify, and report sensitivity to product-of-population or trade-flow weights.

---

## 6. Data and Measurement

**Strengths.** The underlying geographic data (DeLorme Atlas of the Earth 2015; ESRI/CIA shipping routes) are reasonable; the treatment of trans-oceanic routing via great-circle arcs between EEZ-boundary ports with manual digitization in the Caribbean and Indonesia (p. 5) is sensible; port dwell times from Slack et al. (2018, n = 17,024 vessels) and border times from *Doing Business* are defensible off-the-shelf inputs. Footnote 5's fuzzy tolerance and footnote 9's snapping-consistency check are good practice, and the authors are transparent that cities more than 10 km from the network are dropped.

**Concerns.**

1. **Internal inconsistency in city counts.** The abstract says the regional database covers **1,818** cities; Section 2 (p. 5) and Section 3 (p. 11) both say **1,964**. Please reconcile. Also, Section 2 says the regional sample is "all cities above 100,000 inhabitants within the BRI countries," which for 71 economies including China and India should yield far more than ~2,000 cities; presumably the count reflects post-snapping attrition, but that should be stated and the attrition rate reported.

2. **The 1,000-city global sample "includes 34 cities with reported population less than 50,000"** (p. 5). Given the stated selection rule (population > 500,000, plus two most populous cities per country), a threshold of 50,000 looks like a typo for 500,000; as printed the sentence is confusing.

3. **Speed assumptions (Table 1) are the workhorse of the entire exercise and are asserted without source.** A uniform 25 km/h (≈13.5 knots) for all maritime segments, 50 km/h for all pre-BRI rail worldwide, and 75 km/h for all new/upgraded rail are strong homogeneity assumptions. Average freight rail speeds vary enormously across countries and even more between corridors; 50 km/h average is high for many low-income networks and low for others. Crucially, the *ratio* 75/50 = 1.5 mechanically determines the time saving on upgraded segments, and the ratio of rail to maritime speed (3:1) mechanically determines which modal switches occur in the upper bound. **A sensitivity table over (maritime speed, baseline rail speed, upgraded rail speed) is essential** and currently absent from the main text.

4. **The port-upgrade rule** — Improved delay = max(0.5 × baseline, 17.2 hours) (p. 7) — halves dwell time for any project labelled a port upgrade. This is a large and arbitrary improvement, applied uniformly regardless of project scope or cost. Sensitivity to, say, a 25 percent reduction should be reported.

5. **Regional averages for port times (Table 2) and border times (Table 3) mask enormous within-region variation.** Using country-level *Doing Business* figures for borders (as the text says) but regional averages for ports is asymmetric; country- or port-level dwell times would be preferable where available. Relatedly, *Doing Business* "border compliance" times are themselves survey-based expert assessments with known measurement problems; the paper should acknowledge this.

6. **Border penalties are applied to origin-export plus destination-import time only** (footnote 8). But land routes through Central Asia cross multiple *transit* borders. Does the algorithm levy a penalty at each transit crossing? The text says "whenever a border is crossed along the optimal route, the 'border penalty' is incurred" (p. 8), but the bilateral construction described (sum of origin export + destination import time) suggests otherwise. If transit borders are not penalized, overland rail routes are systematically advantaged and the upper bound is inflated. **Please clarify explicitly — this materially affects the headline results.**

7. **Project list.** Reliance on Reed and Trubetskoy's three criteria (p. 6) is reasonable, but criterion 2 ("at least in the planning phase") is very permissive, and the paper treats *all* planned projects as completed and completed to specification. There is no probability-of-completion weighting and no discussion of the well-documented incidence of BRI project cancellation, renegotiation, and delay. At minimum, report results for the subset of projects under construction or completed. Likewise, "there is no official list of countries in the BRI" (footnote 3) and no official project list; a sensitivity analysis to alternative project lists would strengthen credibility.

8. **The tariff + freight denominator.** Because the reported decline in *trade costs* (1.05 percent) is a scaled-down version of the decline in *time cost*, its magnitude depends entirely on the level of GTAP tariffs and freight margins in the denominator. Table 6 should report the mean level of each component so readers can see what fraction of trade costs time represents (the mean baseline total of 1.56 in the Section 5 table is uninterpretable without units and without the decomposition).

---

## 7. Empirical Strategy and Inference

Because this is a simulation, there is no identification problem in the usual sense, but there is also **no statistical inference of any kind**. All reported numbers are point estimates from a single deterministic parameterization. The standard deviations in Tables 5 and 6 are cross-sectional dispersion across country-pair-sector observations, not sampling or parameter uncertainty — this should be stated, because readers will misread them.

Given the number of free parameters (speeds, the factor-of-four maritime preference, the 5 percent modal-share threshold, the 50 percent port-time reduction, HS2 vs HS4 value-of-time estimates and their standard errors in Hummels–Schaur, project completion), the paper needs some form of **uncertainty quantification**. A Monte Carlo over plausible parameter ranges, or at minimum a one-at-a-time sensitivity table showing how the headline 1.2/2.5 and 1.1/2.2 percent figures move, would transform the credibility of the exercise. As it stands, a reader cannot tell whether "1.2 to 2.5 percent" is a tight range or an artifact of two particular scenario definitions.

Two specific modelling choices need better justification:

- **The "factor of four" maritime preference** (p. 7): maritime is chosen whenever sea time < 4 × rail time. The authors justify it by noting it reproduces observed modal shares (82.3 percent maritime pre-BRI) and matches external shipping-time sources. That is a legitimate calibration argument, but it is a single-moment calibration of a parameter that directly governs the upper-bound results. Show results for factors of 3 and 5.

- **The 5 percent modal-share threshold** defining "no significant mode switch" (p. 9) is arbitrary. Report sensitivity.

Finally, the **external validation** of pre-BRI shipment times is promised three times (pp. 8, 9, 10) but lives entirely in a supplemental appendix not provided. This is the most important credibility check in the paper and it should be summarized in the main text with at least one figure or table (e.g. scatter of model shipment times against observed liner transit times or Hummels–Schaur ocean days, with an R²).

---

## 8. Do the Results Support the Conclusions?

Broadly yes, with two important qualifications.

**(a) The bounds are not bounds.** As noted in §5(a), the "upper bound" ignores the freight-cost increase from sea-to-rail switching, so it does not bound the reduction in *total* trade costs from above. Conversely, the "lower bound" ignores freight-cost *reductions* from new capacity and ignores all non-transport BRI components, so it may not bound from below either. I would recommend relabelling these as "no-mode-switching" and "mode-switching" scenarios and stating plainly what each does and does not include. The abstract's framing ("will range between 1.2 and 2.5 percent") reads as a confidence interval and should be softened.

**(b) Some headline numbers in the abstract cannot be verified from the manuscript.** The corridor results ("Shipment times along these corridors decline by up to 11.9 percent and trade costs by up to 10.2 percent") are attributed to the supplemental appendix (footnote 15), and the abstract's BRI-economy figures (1.7–3.2 percent shipment time) do not appear in the main text tables, which instead report 2.37/3.96 percent (global database, BRI subsample, Table 5) and 2.86/4.45 percent (regional database). Table 6 reports 1.50/2.81 percent for BRI trade costs, which is consistent with the abstract's 1.5–2.8. The 1.7–3.2 shipment-time figure needs a table. **Please make the abstract's numbers traceable to specific tables.**

Minor but worth noting: an "Error! Reference source not found." appears on p. 17 where Figure 4 should be referenced.

---

## 9. Robustness, Alternative Explanations, External Validity, Interpretation

Beyond the sensitivity analyses requested above:

1. **Non-linearities and congestion.** Speeds are treated as exogenous and capacity-unconstrained. Large increases in rail volumes on Eurasian corridors would raise dwell and transit times; the "corridor management" scenario (p. 18) moves in the opposite direction. Some discussion of capacity is warranted, especially because the upper bound relies on substantial sea-to-rail reallocation.

2. **Subsidies.** A well-known feature of China–Europe rail freight is heavy provincial subsidization. Since the upper bound's modal switches depend on shippers being willing to pay rail rates, the policy sustainability of those switches matters for interpretation.

3. **Static trade weights.** The authors themselves flag (p. 18) that import-weighted aggregation gives a static view. This is the right caveat and is well stated. But it also applies to the HS-to-GTAP value-of-time aggregation (p. 15), which uses current bilateral HS composition. Worth noting there too.

4. **Interpretation of "up to" figures.** Maxima of 61–79 percent reductions for particular pairs are eye-catching but likely reflect a handful of poorly connected origin cities where a single new link transforms routing. Reporting the distribution (e.g. percentiles) rather than maxima, and identifying which pairs generate the extremes, would help readers judge whether these are informative or artifacts.

5. **The Mongolia vs Kenya comparison** (p. 17) is presented as showing that gains are not proportional to investment. The point is well taken, but the comparison would be far more compelling as a systematic scatter of country-level gains against kilometres of new/upgraded rail, with a discussion of what network features drive the outliers. This is an opportunity to extract a genuine substantive insight from the database rather than an anecdote.

6. **Cost side.** The paper is silent on project costs. It is a legitimate scoping decision not to do cost-benefit analysis, but the concluding section should state this explicitly, since a reader could easily mistake "2.2 percent lower global trade costs" for a welfare verdict.

---

## 10. Clarity, Organization, Presentation

The paper is generally clearly written and logically organized. Section 2's step-by-step exposition of assumptions is commendably transparent. Specific issues:

- **Too much of the substance is in an unprovided supplemental appendix**: the project list, external validation, HS→GTAP aggregation details, country-level tables, corridor results, lower-bound map, and the trade-facilitation/corridor-management scenarios. For a self-contained journal article, the external validation, the aggregation procedure, and the project list (at least in summary form, by country: km of new rail, km of upgraded rail, number of ports) belong in the main text or a regular appendix.
- **Section 5 ("Summary Statistics of all Variables")** is a codebook and reads oddly as a numbered section of a paper. Consider moving to an appendix. Units are missing for `baseline_total_pre_BRI` and `Value_of_time_HS2`.
- **Tables 4 and 7**: Table 4 is reported as an upper-triangular matrix while Table 7 is full. Since Table 4's underlying object (shipment time) is symmetric, this is defensible, but note it clearly in the header. Table 7's note says "Lower Bound," yet Section 4(b) discusses both bounds — confirm which is shown.
- **Figures 1–4** lack scale bars, legends embedded in the figure, and (for Figures 3–4) a colour-scale key described in the caption. Figure 3 is upper bound, Figure 4 is upper bound import-weighted — make sure captions state the scenario and the weighting.
- Several typos: "Kirghizstan" (pp. 12, 16) should be Kyrgyzstan; "Thimpu" → Thimphu; "we proceed in two steps" appears twice in adjacent paragraphs (p. 9); "the fact that trade costs encompassing these other elements" (p. 15); "1,000 in the global database and 1,964" vs. abstract's 1,818.
- The abstract should state that these are simulated engineering estimates conditional on all planned projects being completed as specified — a reader skimming the abstract could take them as forecasts.

---

## 11. Recommendation

**Major revision** (for a good field journal / policy-oriented outlet). The paper's contribution — a transparent, replicable, publicly posted database of BRI-induced bilateral sectoral trade-cost changes built on an explicit network model — is real and clearly valuable to the profession, as the downstream citations attest. But in its current form the paper asks readers to accept a set of precise-sounding headline numbers generated by a long chain of unexamined parameter choices.

**Essential revisions:**

1. Add a sensitivity/uncertainty section in the main text covering, at minimum: maritime and rail speeds, the port-time-reduction rule, the maritime preference factor, the 5 percent modal threshold, and the project set (completed/under construction vs. all planned).
2. Resolve the freight-cost asymmetry in the "upper bound," or relabel the scenarios and explicitly state that neither bounds total trade costs.
3. Clarify the treatment of transit-border crossings.
4. Bring external validation of pre-BRI shipment times into the main text.
5. Reconcile the 1,818/1,964 city discrepancy and make every number in the abstract traceable to a table.
6. Add a short discussion of air freight, capacity/congestion, and the relationship to the quantitative spatial economics literature.

**Desirable:** a systematic analysis relating country-level gains to project inputs (§9.5), reporting of distributional percentiles rather than maxima, and justification of the population-sum aggregation weights.

I would be glad to look at a revision.