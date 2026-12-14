# exp-12 review: COMPLETE

Run: 20261107_022604_bbb6b64b92
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A valuable, reusable data contribution with a credible and well-illustrated network-spillover message, but its headline magnitudes cannot yet be audited.

What holds up:
- Three reviewers agree the databases are a useful new empirical resource (empirical novelty MEDIUM).
- The network-spillover insight is useful but bounded (insight MEDIUM).
- The qualitative result that BRI links weakly reduce shipment times is robust by construction.

What needs repair:
- Headline figures are inconsistent across the abstract, text and tables, and sample definitions are missing.
- The time-to-cost conversion shows signs of a near-100% time share, with unstated units.
- The 'lower' and 'upper' bounds are untested heuristic scenarios, with no parameter sensitivity analysis.
- The upper-bound cost figures omit rail freight-rate changes.
- Several framings overstate what the evidence supports: unweighted means, BRI attribution, forecast language and the richness of the sector dimension.

Novelty and insight:
- Methodological novelty is LOW and theoretical novelty NONE.
- Policy novelty is split between MEDIUM and LOW among reviewers.

All of this is repairable within the existing pipeline (repair scope 2). Resubmission is recommended.

## Rationale

Scope of evidence. The manuscript excerpt available to me runs from the abstract through part of Section 3c. Several facts can be checked directly in it:
- The abstract gives 1,818 regional cities, while Section 2a and footnote 9 give 1,964.
- The introduction states BRI-economy time reductions of 1.7–3.2%.
- The maritime-preference rule ('maritime option whenever the shipping time is lower than four times' rail) and the 82.3% route-share calibration are stated.
- The lower-bound retuning procedure and the upper-bound filtering rule are described.
- The text concedes that rail 'might be more expensive but also significantly faster'.
- The border penalty is defined as origin export time plus destination import time but is 'incurred' 'whenever a border is crossed'.
- City-pair results are aggregated to country pairs with sum-of-population weights.

The headline time figures pass a simple check against the excerpt. Going from 22.9 to 22.6 and 22.3 days implies about 1.3–2.6%, or roughly 7–14 hours, which matches the stated 1.2–2.5% and 7–15 hours within rounding.

The arithmetic on Tables 5–6 and the Section 5 variable summaries lies outside the excerpt. I rely on the review record for it, where three reviewers report the same values independently and consistently. These include the ~0.88 cost-to-time ratio of means, identical time and cost maxima, Value_of_time_HS2 mean 0.066, baseline_total mean 1.56, zero minima, and regional maxima of 79.29 vs 75.64.

Strengths and strongest contribution. All three reviewers agree on the strongest credible contribution. It is a transparent, modular, publicly released pair of databases: 1,000 cities, 191 countries and 47 sectors globally, plus a granular BRI regional set. They give ex-ante changes in shipment time and ad valorem trade cost from an explicit, criteria-based BRI rail and port inventory. They are paired with a well-illustrated network-spillover message. Gains arise from interactions across projects, as in Kenya's dependence on Myanmar, Thailand and Pakistan links and on the Kyaukpyu and Gwadar ports. Gains reach non-BRI pairs (Australia–Rwanda and Australia–Ethiopia) and are not proportional to local investment (the Mongolia vs Kenya comparison). The design rightly avoids crediting the BRI with mode switches that would occur without it, and the authors acknowledge major simplifications. The qualitative conclusion is robust by construction: adding links to a fixed-parameter shortest-path network cannot lengthen optimal times.

Soundness. No current issue was rated above 6.5 severity. No reviewer argued that the central contribution fails. The damage is concentrated on the auditability and calibration of the headline magnitudes. Four clusters carry the decision.

(1) Internal inconsistency of headline figures (I000001, with I000014 and I000022 overlapping). There are conflicting city counts and four different sets of BRI-economy averages, and no sample definitions are given. The key debate contribution (A000006) was that differing aggregation levels can explain differing means but cannot explain a country-pair maximum above the city-pair maximum for the same database. This moves the problem beyond cosmetics. The near-coincidence of Section 5b regional time means with Table 6 BRI cost means suggests possible mislabelling, but this is unconfirmed. The originator's confidence is high (7.5) and no one challenged it.

(2) The time-to-cost conversion cannot be audited (I000002, I000012 and I000018, three independent near-duplicates). Three facts point to a near-100% time share of 'total' trade cost, at least in some rows: a stable ~0.88 ratio of mean cost decline to mean time decline, identical maxima across all scenario pairs, and a rough product-of-means check (22.9 × 0.066 ≈ 1.51 vs 1.56). This is hard to square with a tariff + transport + time decomposition. The Econometrician's dilemma (A000014) is that, under either unit convention, one cost component looks implausible. The Data_Scientist's mechanism, zero or missing GTAP margins for thin-trade rows, is plausible but untested. Reviewers rightly keep confidence moderate (5.5–6.5) because units are unstated and a product of means is only indicative. The cause may be documentation, not computation. Either way the trade-cost headlines cannot currently be verified.

(3) The bounds are scenarios, and parameters are untested (I000010, I000017, I000011, I000004, I000023, I000026). Speeds, the 4× preference, the 5% tolerance, the port rule and the snapping tolerance are hand-set, and no sensitivity analysis appears. The lower bound relies on per-pair retuning with no stated convergence or monotonicity. The upper-bound filter conditions on a rise in rail share. The 4× rule is a path-level comparison that cannot be a plain additive edge cost, and the manuscript does not say whether reported times are actual or preference-weighted (I000026). Debate narrowed one sub-point. The zero minima are expected for fixed-parameter comparisons and do not by themselves indicate a floor (A000011, A000013, accepted by the originator). The informative diagnostic is the count of retuned pairs whose actual post-BRI time would exceed pre-BRI time.

(4) The upper-bound cost holds freight fixed while modelling sea-to-rail switching (I000003, I000019). The paper itself says rail may be more expensive, so the 'upper bound' trade-cost figures omit an offsetting freight-rate change and are not an upper bound on net cost savings. This was undisputed.

Claim-calibration concerns (lower severity, broadly undisputed):
- Headline means are unweighted over country-pair or pair-sector rows, including many zero-effect and thin-trade rows (I000005, I000021). The excerpt confirms the main text caveats this ('some of which are not or very little affected'), but the abstract does not.
- The US air-versus-ocean value of time is applied linearly to rail and to all countries, with no propagated uncertainty (I000008, I000013, I000020). This is standard but limits interpretation of the cost scale.
- The 47-sector dimension reflects a single pair-level route scaled by sector weights (I000028).
- 'Will reduce' and 'the BRI' language describes a full-completion inventory effect on a frozen 2015 network, with acknowledged fuzziness about what counts as BRI (I000024, I000016, I000029).
- Exclusions and reproducibility are undocumented (I000006, I000015).
- Zero-baseline rows have undefined percent changes (I000025, I000027). These were raised in debate with low-to-moderate confidence and were never peer-tested.
- Corridor figures in the abstract cannot be traced (I000009). The originator correctly withdrew the 11.1% vs 10.2% example as a contradiction, after A000012.

The border-delay concern (I000007) was properly narrowed after A000004, A000008, A000009 and A000010. It is now an under-specified rule with indeterminate sign, needing documentation and a sensitivity run. It does not show pro-rail bias.

Procedure. Both debate rounds completed for all three personas, and all POST assessments are available. The issues raised in debate (I000025–I000029, plus the narrowed I000007) had limited cross-examination. Their lack of challenge should not be read as confirmation. No issues were retracted.

Stated novelty. Empirical: MEDIUM (unanimous). The released, reusable, network-based databases with third-country spillovers are a real new input, though they are simulation output, not observed outcomes. Methodological: LOW (unanimous). The pipeline combines standard GIS routing and Hummels–Schaur conversion with heuristic new ingredients: mode bracketing and pair-specific HS-to-GTAP aggregation of value of time. The conclusion's 'new methodology' claim exceeds what is documented. Theoretical: NONE (unanimous); the decomposition is an accounting identity. Policy: split. CS_Expert and the Econometrician rate it MEDIUM for its policy-relevant disaggregated spillover quantification. The Data_Scientist rates it LOW because of full-completion conditioning and the absence of counterfactual attribution. I record the disagreement and do not resolve it.

Insight: MEDIUM (unanimous). The network and spillover framing and the asymmetry-through-composition explanation are illuminating. They are bounded because there is no decomposition of which assumptions or projects drive the results.

Repair scope: level 2 (unanimous). The work is substantial reconciliation, auditing, sensitivity analysis and reframing within existing data and code. No new design is needed.

Verdict. The central data contribution and the qualitative spillover finding are credible. The headline magnitudes, especially the trade-cost figures and the BRI-economy numbers, are not currently verifiable, and the 'bounds' are mislabelled. This calls for meaningful revision of the same paper, not rejection.

## Author letter

Dear authors,

Thank you for a clearly structured and useful piece of work. The reviewers agree that the released global and regional databases are a valuable empirical resource. The network framing is the paper's main intellectual payoff: gains to Kenya depending on links in Myanmar, Thailand and Pakistan; spillovers to non-BRI pairs such as Australia–Rwanda; and gains that are not proportional to local investment. The decision is to invite a resubmission. The concerns are about whether the reported magnitudes can be audited and correctly labelled, not about the value of the project.

The most important requests are these.

First, reconcile the headline figures and define the sample behind each:
- The regional city count: 1,818 in the abstract vs 1,964 in Section 2a and footnote 9.
- The BRI-economy time reductions: 1.7–3.2% in the abstract and introduction, against the Table 5 and Section 5b values.
- The regional maxima in Table 5 vs Section 5b. A population-weighted country-pair maximum cannot exceed the city-pair maximum for the same database.
- Whether any summary table was mislabelled, given the near-match between the Section 5b regional time means and the Table 6 BRI cost means.

Second, document and audit the time-to-trade-cost conversion:
- State the units of the value-of-time and baseline total-cost variables.
- Show the tariff, transport and time decomposition.
- Report the distribution of the time share of total cost and the share of rows with zero or missing GTAP tariff or transport margins.
- Explain why cost reductions are about 0.88 of time reductions on average and why the maxima are identical.

Third, either model freight-rate changes under sea-to-rail switching or relabel the upper-bound trade-cost result as time-only. Describe the lower and upper bounds as scenarios unless you can show they bracket the outcome.

Fourth, add sensitivity analysis over:
- rail and maritime speeds;
- the 4× maritime preference;
- the 5% tolerance;
- the port-delay rule;
- the border-charging rule for transit countries;
- the snapping tolerance;
- the project set.

Fifth, specify the routing objective precisely. State how the 4× rule is implemented, whether reported times are actual or preference-weighted, and the modal-share measure. Report how many pairs were retuned or reset.

We also ask you to:
- report trade-weighted aggregates next to the simple means;
- state how zero-baseline rows are treated;
- document the city exclusions and bring the pre-BRI validation and the corridor figures into the main text;
- fix the broken cross-reference;
- recast 'the BRI will significantly reduce' as the scenario effect of completing this project inventory on the 2015 network.

The reviewers also note several interpretive limits that should be discussed openly: the transferability of US-based value-of-time estimates, the fact that sector variation comes only from value-of-time weights on one pair-level route, and the additionality of listed projects. These do not require a new design.

## Revision path

1. Reconciliation.
- Produce one table that maps every headline number (abstract, introduction, Tables 4–6, Section 5, corridor figures) to its database, sample, aggregation level (city pair, country pair, pair-sector), weighting and scenario.
- Correct the 1,818 vs 1,964 discrepancy.
- Resolve the regional-maximum conflict and the possible Section 5b / Table 6 mislabelling.

2. Cost-conversion audit.
- State the units of Value_of_time_HS2 and baseline_total_pre_BRI.
- Report the tariff, transport and time decomposition and the distribution of the row-level time share.
- Report the count of rows with zero or missing GTAP margins and how they were filled.
- Explain the equal maxima.
- Give two or three worked pair-sector examples.

3. Row universe.
- Define the treatment of same-country, unconnected, unsolved and zero-baseline rows.
- Recompute means on the defined sample and report both the mean of percentages and the percentage of means.

4. Routing and bounds.
- Formally specify the impedance implementation of the maritime preference and the modal-share measure.
- State whether reported times are actual travel times.
- Report counts of retuned, reverted and filtered pairs, and of pairs whose actual post-BRI time would exceed pre-BRI time.
- Relabel the bounds as scenarios unless they are shown to bracket the outcome.

5. Upper-bound costs.
- Add a freight-rate bracket for switching pairs, or present the upper-bound cost as time-only.

6. Sensitivity and validation.
- Vary speeds, the 4× preference, the 5% tolerance, the port rule, the border-charging rule, the snapping tolerance and the project subset (for example, completed-only).
- Move pre-BRI validation into the main text with like-for-like fit statistics (value or volume modal shares, transit-time comparisons).

7. Aggregation and framing.
- Report trade-weighted headline aggregates alongside simple means.
- State that sector variation comes from value-of-time weights on a single pair-level route.
- Discuss the transferability of US-based value of time and, if feasible, propagate its uncertainty.

8. Documentation and wording.
- Document city exclusions with counts and characteristics.
- Release code, parameters and the project list.
- Define corridor aggregation in the main text and fix the broken cross-reference.
- Replace forecast language with scenario-conditional wording describing the effect of completing this inventory on a 2015 network.

## PRE assessments

### Data_Scientist: OK

Verdict: RESUBMIT
This is a useful data-construction exercise with a clear pipeline. The central results are order-of-magnitude shipping-time and trade-cost changes, presented as bounded estimates. Several data-integrity and measurement problems prevent them from being relied on as stated. Headline BRI figures and database sizes disagree across the abstract, text and tables. The conversion to trade costs shows implausible signatures: cost reductions about 88% of time reductions on average, and identical maxima for time and cost. The upper bound counts the speed gains of rail while holding transport cost fixed. The 'bounds' rest on arbitrary heuristics with no sensitivity analysis or visible validation. Headline averages are unweighted over pairs and sectors. None of this makes the project a different paper, but it needs substantial re-analysis and documentation.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper combines standard components: ArcGIS shortest-path routing, ad hoc speed and processing-time parameters, and a Hummels-Schaur time-to-ad-valorem conversion. The new ingredients are the maritime-preference rule and the procedure for bracketing mode switching. These are heuristic and not shown to be robust. The claim of a 'new methodology' is stronger than the evidence. |
| empirical | MEDIUM | Two released databases of city-pair and country-pair-sector changes in shipping time and trade cost, built on a curated list of BRI projects, are a useful new empirical resource. Reliability is reduced by the inconsistencies and unvalidated inputs noted in the issues. |
| theoretical | NONE | No theoretical model or proposition is developed. The 'Trade Cost = tariff + transport + time cost' decomposition is an accounting assumption. |
| policy | LOW | The paper offers an order-of-magnitude indication of BRI transport gains and their spillovers. It states no policy conclusions. The results are conditional on full completion of the projects and on unvalidated parameters. |

Insight: MEDIUM — The paper shows why a network view matters. Kenya's gains depend on rail and ports in Myanmar, Pakistan and elsewhere, and Australia-Rwanda and Australia-Ethiopia times fall. Project intensity does not map to gains (Mongolia versus Kenya). The explanations remain illustrative, because no decomposition or sensitivity analysis shows which parameters drive the cases.
Repair scope: 2 — Repair is substantial but stays within the existing design. It requires reconciling the numbers, auditing the value-of-time and trade-cost conversion, adding sensitivity analysis on the key parameters, and moving the validation and project-list evidence into view. It also requires re-aggregating with trade weights and reframing the bound claims. Most of this is re-computation and reporting with existing data and code.
Revision path: (1) Reconcile all headline figures: the city counts (1,818 vs 1,964), the BRI-economy averages (1.7/3.2 in the abstract, 2.37/3.96 and 2.86/4.45 in Table 5, 1.50/2.88 in Section 5), and the regional min/max/mean. State exactly which sample each figure refers to. (2) Audit the cost conversion. Document the units of Value_of_time_HS2 and baseline_total_pre_BRI, and explain why the implied time share of trade cost is about 88% and why maximum cost and time changes are identical. Show the decomposition for example pairs. (3) For the upper bound, either model the higher freight cost of rail or relabel the scenario as time-only. (4) Provide sensitivity analysis over speeds, the maritime preference multiplier, the 5% threshold, the port-delay rule, the border-penalty treatment for transit countries, and the project completion set. (5) Move the pre-BRI validation into the main text, compare like with like (value or volume, not route counts), and report fit statistics. (6) Report trade-weighted aggregates alongside simple means, and document the sample selection from snapping and manual exclusions. (7) Reframe 'lower/upper bound' as scenarios, and temper forecast language. (8) Fix the broken cross-reference and bring the corridor figures cited in the abstract into the text.

### CS_Expert: OK

Verdict: RESUBMIT
The exercise is feasible and produces a useful dataset with an interesting systemic message. However, the headline numbers rest on a hand-tuned routing heuristic (4x maritime preference, 5% modal-share rule, fixed speeds, ad hoc port rule), and the labelled 'lower' and 'upper' bounds are not demonstrably bounds. No sensitivity analysis, uncertainty quantification or in-text validation is presented. There are internal inconsistencies in counts and means, unclear units in the cost conversion, and non-reproducible manual steps. These weaken the precision and interpretation of the headline percentages but do not invalidate the project. A careful revision within the same design could make the contribution credible.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper combines standard tools: GIS shortest-path routing, a maritime-preference rule, and a Hummels–Schaur value-of-time conversion. The only new ingredients are the bounding procedure for mode switching and the HS-to-GTAP aggregation of value of time. The bounding procedure is ad hoc and not validated. |
| empirical | MEDIUM | New databases covering 1,000 cities in 191 countries and 47 sectors, plus a regional database. They are built from a hand-compiled BRI project list and give the first systematic quantification of BRI trade-cost changes with spillovers. Their credibility depends on unvalidated assumptions. |
| theoretical | NONE | There is no model or formal result. Trade cost is an additive identity (tariff + transport + time). |
| policy | MEDIUM | It provides quantified, regionally and sectorally disaggregated estimates of BRI transport effects, including third-country spillovers. These are useful inputs for evaluation. Policy usefulness is limited by the lack of uncertainty bands and the assumption that all planned projects are completed. |

Insight: MEDIUM — The paper clearly shows that gains depend on interconnected network elements, so benefits are not proportional to local investment (Mongolia versus Kenya) and spill over to non-BRI pairs. The explanation of trade-cost asymmetry through the composition of traded goods is also useful. The treatment of mode switching and value of time stays at the level of assumptions rather than understanding.
Repair scope: 2 — The fixes are mostly within the existing pipeline. They are: recomputing with varied parameters, formalizing and validating the bounding algorithm, reconciling units and aggregation, and documenting the manual steps. They need substantial recomputation and new documentation, but not a new design.
Revision path: (1) Specify the lower/upper bound algorithms formally, including the modal-share measure, convergence and existence guarantees, and a check that the post-BRI time does not exceed the pre-BRI time. Use a true unconstrained-rail bound or relabel the current scenarios. (2) Add sensitivity analysis over the 4x maritime rule, the 5% threshold, rail and maritime speeds, the port-delay rule, border-penalty handling and the 10 km snapping tolerance. Report ranges and move the pre-BRI validation into the main text. (3) Reconcile units and the implied time share of trade costs, and explain why the maximum trade-cost decrease equals the maximum time decrease. (4) Reconcile Table 5 with the headline BRI figures, and the city counts (1,818 vs 1,964), and clarify the weighting scheme. (5) Replace manual city exclusions with a documented rule and release code, parameters and the project list. (6) Temper 'will significantly reduce' to scenario language and discuss the external validity of US-based value-of-time estimates for rail and non-US flows.

### Econometrician: OK

Verdict: RESUBMIT
The paper makes no causal identification claim. It is an ex-ante engineering-style simulation whose reliability rests on assumptions, calibration and the days-to-cost conversion, not on statistical identification. The data contribution is credible and the network construction is reasonably transparent. However, the headline percentage reductions are presented as 'lower bound' and 'upper bound' with no sensitivity analysis or uncertainty, even though the results are driven by hand-set parameters. The conversion to total trade costs is opaque and appears internally odd: cost declines are nearly proportional to time declines, with identical maxima, despite tariffs and transport being included in the denominator. Transport costs are held fixed even when modes switch. The aggregation is unweighted across all pairs, and there are numeric inconsistencies. These are fixable within the same paper, but they limit confidence in the headline magnitudes.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The ingredients are standard: shortest-path routing in GIS, scenario comparison, and conversion of days to ad valorem equivalents with existing value-of-time estimates. The new elements are the mode-switching bound procedure and the country-pair-by-sector aggregation of value of time. They are bounded, practical refinements, not new methods. |
| empirical | MEDIUM | The paper builds new global (1,000 cities, 191 countries, 47 sectors) and regional databases of pre/post-BRI shipment times and ad valorem trade costs from a hand-validated project list. These are new facts and inputs that other studies use. The empirical content is a simulation under assumptions, not observed outcomes. |
| theoretical | NONE | There is no model or theoretical derivation. Trade cost is defined additively as tariff + transport + time cost. |
| policy | MEDIUM | A global quantification of BRI transport-project effects on time and trade costs, including non-BRI countries and spillovers, is policy-relevant for assessing the initiative. Its usefulness is limited by the unquantified assumption-dependence of the point estimates. |

Insight: MEDIUM — The paper makes a useful point that the gains come from interactions across the network and spill over to non-BRI countries and to countries with few projects of their own. It also notes that the unit of aggregation matters for interpretation. The illumination is bounded because results are largely mechanical consequences of assumed speeds and rules, with little decomposition of which assumptions drive them.
Repair scope: 2 — The repair is substantial but stays within the current data and design. It needs sensitivity analysis over key parameters, a clarified and re-verified trade-cost denominator and its consistency with the reported maxima, trade-weighted headline aggregation, and consistent reporting of numbers. The main text should also include the validation evidence now in the appendix, and the claims should be reframed as conditional ex-ante scenario results.
Revision path: (1) Add a systematic sensitivity analysis: rail speeds, the maritime-preference factor of 4, the 5% modal-shift filter, the port-delay rule, border penalties, snapping tolerance, and the project list. Report ranges, or at least show which parameters drive the results, and call the scenarios 'scenario-conditional' unless the ranges are shown to be actual bounds. (2) Document the trade-cost computation: units and definition of baseline_total_pre_BRI and Value_of_time_HS2, the time-cost share of total trade costs by sector and pair, and why the maximum percent decrease in total cost equals the maximum decrease in time. Reconcile the near-proportionality of the cost and time declines. (3) Address the fixed transport-cost assumption, especially in the mode-switch scenario, with a freight-rate adjustment or a bracketing exercise. Discuss or test the portability of US air/ocean-based value-of-time estimates to rail transit and to other countries. (4) Report headline numbers on trade-weighted and BRI-relevant bases alongside simple averages, and fix the numeric inconsistencies (1,818 vs 1,964 cities; BRI-economy averages across abstract, Table 5, Table 6 and the conclusion). (5) Move the quantitative pre-BRI validation into the main text, with fit statistics for modal shares and city-pair times. (6) Rephrase 'will significantly reduce' as conditional on full completion of the projects, with no uncertainty, congestion or timing modelled.

## POST assessments

### Data_Scientist: OK

Verdict: RESUBMIT
I keep my PRE position that this is the same paper needing substantial repair. The contribution is a reusable, clearly structured data product and a network-spillover message that is credible qualitatively. Several data-integrity problems stop the headline numbers from being relied on as stated. The first is the unreconciled BRI-economy and regional figures, including a regional maximum in Table 5 that exceeds the city-level maximum in Section 5b. The second is the trade-cost conversion, where the reported means imply a time share near 90-100% of baseline cost and the maxima are identical. The third is the undefined row universe, given the zero minima. The upper-bound trade-cost figures also hold rail freight rates fixed. Other issues are weaker or narrower than I first argued. The border-penalty direction is indeterminate, as I conceded in the debate. The corridor aggregation is a traceability defect, not a demonstrated numerical contradiction. The unweighted-mean and US value-of-time points are claim-calibration matters. None of this changes the core design, but the numbers cannot yet be audited. The paper needs revision before its magnitudes can be trusted.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The pipeline combines standard components: ArcGIS shortest-path routing, hand-set speed and port/border delays, a maritime-preference heuristic, and a Hummels-Schaur days-to-ad-valorem conversion. The new ingredients are the mode-switch bracketing procedure and the HS-to-GTAP, pair-specific aggregation of value of time. These are heuristic, are not shown to be robust or to bound the effect, and are only partly documented in the main text. The conclusion's claim of 'new methodology' is stronger than the evidence. |
| empirical | MEDIUM | The two released databases are a useful new empirical resource. They cover city pairs and country-pair-sector rows for 191 countries and 47 sectors, plus a regional BRI database, built from a curated project list. They give a global, network-wide quantification of BRI time and trade-cost changes with spillovers. They are simulated scenarios, not observed outcomes. Their reliability is currently reduced by unreconciled headline figures, an unauditable cost conversion and undefined row universes. |
| theoretical | NONE | No model or proposition is developed. 'Trade Cost = tariff + transport + time cost' is an accounting identity with tariff and transport held fixed. |
| policy | LOW | The paper gives an order-of-magnitude indication of BRI transport gains and of spillovers to non-BRI pairs, and other studies use the databases as inputs. It draws no policy conclusions. The results are conditional on full project completion, on a static 2015 base network, and on unvalidated parameters. They are not attributable to the BRI as a counterfactual. |

Insight: MEDIUM — The paper shows why a network view matters. Kenya's gains depend on rail and ports in Myanmar, Thailand and Pakistan. Time falls between Australia and Rwanda or Ethiopia. Mongolia's heavy investment yields smaller import-cost declines than Kenya's. It also explains the asymmetry of trade-cost changes through the composition of traded goods. The illumination is bounded because no decomposition shows which assumed parameters drive these cases, and sector-level variation comes only from value-of-time weights, not from sector-specific routes.
Repair scope: 2 — The repair is substantial but stays within the existing pipeline. The authors need to reconcile and document all headline figures and sample definitions. They need to audit the cost conversion, including units, the time share, equal maxima, and the treatment of zero baselines and missing GTAP margins. They also need sensitivity runs on the key parameters, a freight-cost treatment or relabelling for the upper bound, trade-weighted aggregates, and the validation and corridor material moved into the main text. Most of this is recomputation and documentation with data the authors already hold.
Revision path: (1) Reconcile every headline number: the 1,818 vs 1,964 city counts, the BRI-economy time averages (1.7/3.2 in the abstract, 2.37/3.96 and 2.86/4.45 in Table 5, 1.50/2.88 in Section 5b), and the regional maxima (79.29 vs 75.64 and 78.88). Define the sample and aggregation level behind each, and check the possible mislabelling of the Section 5b regional means against the Table 6 cost means. (2) Audit the cost conversion. State the units of Value_of_time_HS2 and baseline_total_pre_BRI. Report the distribution of the row-level time share of total cost and the share of rows with zero GTAP tariff or transport. Explain why the maximum cost and time declines are identical. Give worked examples. (3) Define the row universe. State how same-country, zero-baseline and unsolved pairs are treated, and recompute the means on a defined sample. (4) For the upper bound, either model rail freight rates or relabel the scenario as time-only, and call the lower and upper bounds scenarios unless the bounds are formally justified. (5) Add sensitivity analysis over speeds, the maritime-preference factor, the 5% tolerance, port rules, the border-charging rule for transit countries, and the project set. Report the count of pairs where post-BRI actual time would exceed pre-BRI time. (6) Move the pre-BRI validation into the main text with fit statistics. Compare like with like, by value or volume rather than route counts. (7) Report trade-weighted aggregates alongside simple means, and document the snapping exclusions. (8) Bring the corridor definitions and aggregation into the main text, and fix the broken cross-reference. (9) Replace 'will reduce' with scenario-conditional wording that makes clear the estimand is a 2015 network plus a project inventory, not a causal BRI effect.

### CS_Expert: OK

Verdict: RESUBMIT
This is a useful data-construction project with a clear pipeline and a valid qualitative network-spillover message. The released databases are a real empirical contribution. Several issues limit confidence in the headline magnitudes. First, key numbers disagree across the abstract, Table 5, Section 5b and Table 6, and sample definitions are missing. Second, the cost conversion has unexplained signatures: a stable cost/time ratio near 0.88, a rough product-of-means check implying a near-100% time share, identical maxima for time and cost, and unstated units. Third, the 'lower' and 'upper' bounds are procedural heuristics with no formal bounding, convergence or sensitivity analysis. Fourth, key steps are not reproducible from the manuscript (manual exclusions, proprietary software, appendix-only validation and project list). Debate sharpened some points and weakened others. The direction of bias from the border-delay rule is indeterminate, not demonstrably pro-rail. The zero minima do not by themselves imply a floor. What remains are specification and documentation gaps, plus possible unit or missing-margin artifacts in the cost data. These are repairable with the existing data and design, so I recommend resubmission and not rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The pipeline combines standard components: ArcGIS shortest-path routing, fixed mode speeds, port and border delays, and a Hummels–Schaur days-to-ad-valorem conversion. The incremental pieces are the maritime-preference rule, the pre/post bracketing of mode switching, and the HS-to-GTAP value-of-time aggregation by pair. These are heuristic, not shown to be bounds, and have no reported sensitivity or convergence analysis. The conclusion's claim of a 'new methodology' is stronger than the evidence. |
| empirical | MEDIUM | Two released city-pair and country-pair-sector databases are a useful new empirical resource. They cover 1,000 cities, 191 countries and 47 sectors, plus a regional set. They rest on a curated BRI project inventory and a sector-by-pair value of time, and other BRI studies use them as inputs. Their reliability is reduced by unexplained internal inconsistencies, undocumented units, and unvalidated parameters. |
| theoretical | NONE | There is no model or formal result. Trade cost is an additive accounting identity (tariff + transport + time) with tariffs and transport held fixed. |
| policy | MEDIUM | A global, sector- and pair-disaggregated quantification of BRI transport-project effects, including spillovers to non-BRI pairs, is policy-relevant. The Kenya, Mongolia, Australia–Rwanda and Australia–Ethiopia examples illustrate this. Usefulness is limited by the full-completion assumption, the absence of uncertainty ranges, and the unresolved cost conversion. |

Insight: MEDIUM — The paper makes a clear, useful point. Gains arise from network interactions (rails and ports in Myanmar, Pakistan and Thailand help Kenya), spill over to non-BRI pairs, and are not proportional to local investment. It also explains trade-cost asymmetry by the composition of the traded basket. The illumination is bounded because results are largely mechanical consequences of assumed speeds and rules. No decomposition shows which assumptions or projects drive the gains.
Repair scope: 2 — The work stays within the existing design and data but is substantial. It requires reconciling headline numbers, auditing the time-to-cost conversion (units, time share, equal maxima, zero baselines), specifying the routing and bounding procedure formally, running sensitivity analysis, moving validation evidence into the main text, and releasing code. The core approach remains the same.
Revision path: (1) Reconcile all headline figures: the 1,818 vs 1,964 city counts, the BRI averages (1.7/3.2 in the abstract, 2.37/3.96 and 2.86/4.45 in Table 5, 1.50/2.88 in Section 5b, 1.50/2.81 in Table 6), and the regional maxima. State the sample and aggregation level behind each, and check whether any summary was mislabelled. (2) Audit the cost conversion. Give units for Value_of_time_HS2 and baseline_total_pre_BRI, report the distribution of the time share of total trade cost and the share of rows with zero GTAP tariff or transport, and explain why maximum cost and time changes are identical. State how zero-baseline rows are handled. (3) Specify the routing objective formally: the impedance formulation behind the maritime preference, whether reported times are actual or preference-weighted, and the modal-share measure. Describe the lower-bound retuning and the upper-bound filtering, and report counts of retuned pairs and of pairs whose post-BRI actual time would exceed pre-BRI time. Relabel the scenarios as scenarios unless they are shown to bracket the outcomes. (4) Add sensitivity analysis over speeds, the 4x preference, the 5% tolerance, the port rule, the border-charging rule for transit countries, and the project set. Bring the pre-BRI validation into the main text with like-for-like benchmarks. (5) Address fixed freight costs under sea-to-rail switching in the upper bound, and the portability of US-based value of time. (6) Report trade-weighted aggregates next to unweighted means. Document or replace the manual city exclusions and release code, parameters and the project list. Define the corridor aggregation behind the abstract's 11.9% and 10.2%. (7) Use scenario-conditional language instead of 'will significantly reduce'.

### Econometrician: OK

Verdict: RESUBMIT
This is a deterministic ex-ante scenario simulation. It cannot be judged on statistical identification, so the key questions are whether the measurement is auditable and the claims are calibrated to it. The data product is useful and the network illustration is instructive. The headline magnitudes are weakly supported for four reasons. First, the numbers are inconsistent across the abstract, text and tables, and the maxima cannot all be right even under different aggregation levels. Second, the time-to-cost conversion has an implausible signature. The units are unstated, rough arithmetic gives a time share near 100%, and the maxima of time and cost changes are identical. This is consistent with missing or zero tariff and transport margins, but the cause is unconfirmed. Third, the 'bounds' are heuristic and untested for parameter sensitivity, and the upper-bound cost holds freight fixed while rail is acknowledged to be dearer. Fourth, the unweighted averages, the lack of sector-specific routing and the absence of a no-BRI counterfactual affect interpretation. Debate narrowed the border-penalty concern to an indeterminate-sign ambiguity, which I no longer treat as a source of bias in my own issues. None of this changes the project's character, and each item can be addressed with the authors' existing data and code, so RESUBMIT is appropriate rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The pipeline combines standard components: GIS shortest-path routing, fixed speeds and processing-time rules, and a Hummels-Schaur days-to-ad-valorem conversion. The new ingredients are the heuristic maritime-preference rule, the procedure for bracketing mode switching, and the pair-by-sector aggregation of value of time. They are practical, and none is shown to be robust or to bound the true effect. The conclusion's 'new methodology' claim is stronger than what is documented. |
| empirical | MEDIUM | The paper delivers two released databases of city-pair and country-pair-sector changes in shipment time and ad valorem trade cost. They are built from a curated BRI project inventory and cover 191 countries and 47 sectors, and they include third-country spillovers. This is a new, reusable empirical input. It is simulation output under assumptions, not observed outcomes, and its reliability is reduced by the unreconciled numbers and the opaque cost conversion. |
| theoretical | NONE | No model, proposition or derivation is developed. 'Trade cost = tariff + transport + time cost' is an accounting identity used to scale the time savings. |
| policy | MEDIUM | The paper gives order-of-magnitude, regionally and sectorally disaggregated estimates of how a defined project inventory changes transport time and costs, including for non-BRI countries. That is useful for policy and downstream evaluation. The conclusions are conditional on full completion of the projects, hand-set parameters and an un-propagated value of time, and the authors call the work a 'first look'. |

Insight: MEDIUM — The paper makes a clear point: gains arise from interactions across the network, spill over to non-BRI pairs, and are not proportional to local investment (Mongolia versus Kenya). Trade-cost asymmetry is also explained by the composition of traded goods. The illumination is bounded because the results are largely mechanical consequences of assumed speeds and routing rules, and there is no decomposition of which assumptions drive them.
Repair scope: 2 — The paper makes no causal-identification claim, so the repair is mainly about measurement and documentation. The work stays within the current design but is substantial. It needs a parameter sensitivity analysis, an audit and documentation of the cost conversion (units, time share, the zero- or missing-margin issue, equal maxima), reconciliation of the headline numbers across the abstract, text and tables, trade-weighted aggregates, and reframing of the bounds and the 'will reduce' language. It also needs a statement of the estimand relative to a no-BRI counterfactual. Most of this is recomputation and reporting with existing data and code.
Revision path: (1) Reconcile every headline figure and define the sample behind each: 1,818 vs 1,964 cities; BRI-economy averages of 1.7/3.2 (abstract), 2.37/3.96 and 2.86/4.45 (Table 5), 1.50/2.88 (Section 5b) and 1.50/2.81 (Table 6); and the regional maxima 79.29 vs 75.64 and 79.29 vs 78.88. State the aggregation level of each table. (2) Audit the trade-cost conversion. Give the units of Value_of_time_HS2 and baseline_total_pre_BRI. Show the tariff, transport and time decomposition, and the distribution of the row-level time share, including the share of rows with zero tariff or transport margins. Explain the ~0.88 cost-to-time ratio and the identical maxima, and say how zero-baseline rows are handled. (3) Add sensitivity analysis over rail and maritime speeds, the 4x preference, the 5% tolerance, the port-delay rule, the border-penalty charging rule, the snapping tolerance and the project set. Report ranges, and relabel 'lower' and 'upper' bound as scenarios unless they are shown to bracket the results. (4) Treat transport cost under mode switching explicitly, with a freight-rate bracket, or relabel the upper-bound cost result as time-only. Discuss the transferability of the US-based value of time to rail and non-US flows. (5) Report trade-weighted headline aggregates beside the simple means, and carry the caveat on unweighted averages into the abstract. (6) Say plainly that sector variation comes from value-of-time weights on a single pair-level route. (7) Reframe the estimand as the effect of completing this project inventory on a 2015 network, not 'the BRI', and replace 'will significantly reduce' with scenario-conditional language. (8) Move the pre-BRI validation into the main text with like-for-like fit statistics, bring the corridor figures cited in the abstract into the text, and fix the broken cross-reference.

## Current issue record

### I000001 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Headline quantities are internally inconsistent across the abstract, text, tables and variable summaries, and sample definitions are not given. (a) The regional database has 1,818 cities in the abstract and 1,964 in the text. (b) BRI-economy shipping-time reductions are 1.7-3.2% in the abstract and intro, 2.37/3.96 (global, BRI subsample) and 2.86/4.45 (regional) in Table 5, and the Section 5b regional means are 1.50/2.88. (c) Table 5 and Section 5b give different regional maxima (79.29 vs 75.64 for the lower bound; 79.29 vs 78.88 for the upper bound). Even if Table 5 is aggregated to country pairs and Section 5b is at city-pair level, a population-weighted average cannot exceed the maximum of its city-pair inputs, so the maxima cannot both be correct for the same BRI-only database. (d) The Section 5b regional means (1.50/2.88) nearly coincide with the Table 6 BRI-country trade-cost means (1.50/2.81), which suggests a possible mislabel or copy error. (e) The intro says the regional database contains 'the same variables' as the global one, but Section 5b lists only two Change_Time variables. The sample behind each figure ('within the BRI region' or 'at least one BRI economy') is not defined.
The same BRI results appear with different values, the number of cities differs between sections, and the regional summary table looks inconsistent with the main table and may be mislabelled. Readers cannot tell which numbers are correct.
Severity: 5.0; confidence: 7.5
Late: False; later valid response opportunities: 2

### I000002 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The time-to-trade-cost conversion shows signatures that are hard to reconcile with the stated decomposition (tariff + transport + time, with the first two unchanged). Mean cost reduction is about 88% of mean time reduction (1.05 vs 1.19; 2.19 vs 2.49). This implies time costs are nearly all of baseline trade cost. Maximum cost reduction equals maximum time reduction exactly (61.5, 65.2, 67.7, 71.3), which requires time to be 100% of total cost for some pair-sector. Units are unclear: baseline_total_pre_BRI has mean 1.56 and max 126.1 and is described as including tariffs and transport, and Value_of_time_HS2 has mean 0.066 and max 1.99 with no stated unit. Hummels-Schaur values are applied to full shipment time without stating whether the 'days' are consistent with their air-versus-ocean margin. The paper does not reconcile these numbers or show a worked decomposition.
The cost savings are almost as large as the time savings, even though tariffs and freight charges are supposed to be much of the total cost. The units of the key variables are unclear, so the cost conversion may not be computed as described.
Severity: 6.0; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000003 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The upper bound lets city pairs switch from sea to rail because rail is faster in the model. The trade-cost conversion then credits the time saving but holds transport cost fixed. Rail freight is acknowledged to be 'more expensive' and the mode choice depends on cost, subsidies and other factors. Upper-bound trade-cost reductions (2.2%, 2.8%, up to 10.2% along corridors) therefore omit a freight-cost increase of unknown sign and size and are not a valid upper bound on net trade-cost reductions. The 'lower bound' is likewise not a bound in a formal sense. It is a constrained scenario defined by a 5% modal-share tolerance and iterative tuning of the maritime preference parameter.
Shifting cargo to faster rail probably costs more in freight, but the cost estimate only counts the time saved, so the 'upper bound' can overstate net savings. The 'lower bound' is also not a true bound.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Results rest on ad hoc parameters with no sensitivity analysis and no validation shown in the main text. These include the 25 km/h maritime speed; the 50 and 75 km/h rail speeds; the uniform 'upgrade' effect; the 4x maritime-vs-rail preference; the 5% mode-switch tolerance; the port rule Max(0.5*delay, 17.2h); and 25 km/h roads for 8 cities. The only validation offered is the claim that 82.3% of 'trade routes' are maritime. This is a city-pair count, compared to OECD shares of volume and value, which is not a like-for-like benchmark. The appendix validation cannot be assessed, and no uncertainty or robustness around the point estimates is provided.
The results depend on many assumed speeds and rules, and the paper does not show how the answers would change if these assumptions were different or that the baseline matches real shipping data.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The headline 'average' reductions (1.1-2.2% world, 1.5-2.8% BRI) are unweighted means over country-pairs or pair-sector rows. City-pair gains are aggregated to country pairs with weights equal to the sum of the two cities' populations, not trade. Sector rows exist only for pairs that trade at least one HS category. Pairs with zero change and little or no trade carry equal weight, so the means describe the database, not the average cost reduction faced by traders. The authors note that trade-weighted views (Figure 4) are static, but the abstract and conclusion present the unweighted means as 'the' effect for 'the world'.
The headline percentages treat every pair of countries and sector equally, including pairs that barely trade, so they do not describe the typical trade cost change in the world.
Severity: 4.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The sample and scenario construction involve selection steps that are not documented or tested. Cities more than 10km from the network are dropped. Cities are manually excluded whenever snapping differs across scenarios. Only projects meeting the Reed-Trubetskoy criteria (an explicit BRI mention, at least in the planning phase, linking two cities of at least 300,000 people) are included. All projects are assumed fully built, and the pre-BRI network is the 2015 DAE. The final 1,000 and 1,964 city counts are the output of this filtering, but the number and characteristics of excluded cities are not reported. Because exclusion may correlate with remoteness or with project proximity, country-level results for small or landlocked countries could be distorted. The 'will reduce' language is a forecast conditional on full completion of an uncertain project set.
Some cities were dropped by hand or because of map-matching, and all listed projects are assumed to be completed. The paper does not say who was dropped or how this affects results.
Severity: 4.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000007 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The border-delay rule is under-specified, so the sign and size of its effect on route choice and on percent changes cannot be determined. Border delay is defined as origin export time plus destination import time (Table 3, footnote 8), but the text also says it is 'incurred' 'whenever a border is crossed along the optimal route'. If the full origin-destination sum is charged once per crossing, multi-country rail routes are over-penalised relative to sea, which would understate rail gains. If it is charged once per route, they are under-penalised, which would overstate them. Either reading uses the origin and destination countries' compliance times for transit borders. Transhipment and gauge breaks are not addressed. The penalty enters the pre- and post-BRI time of an unchanged route alike, so it acts through the percent-change denominator and the rail-versus-sea choice. A sensitivity check on the charging rule is needed.
The paper does not clearly say how border delays are charged on routes crossing several countries. This could push the rail gains in either direction, and the paper does not show how much it matters.
Severity: 3.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000008 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The Hummels-Schaur value of time is estimated from US imports, using the air-versus-ocean premium. It is applied to all 191 countries, to land and rail transport, and to the entire shipment duration, with HS2 aggregation weighted by trade composition. The paper presents these estimates as 'overcoming several endogeneity issues' and then treats them as universal per-day valuations. This extrapolation is not tested. The value of one day need not be the same on a 20-day or a 60-day journey, on a rail route, or for non-US importers. No uncertainty from the elasticity estimates is carried into the cost results.
The cost value of a saved day comes from US import data and is assumed to apply everywhere, for any mode and trip length, which may not hold.
Severity: 4.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Several claims or materials needed to evaluate the results are not in the supplied text. The corridor-level maxima (11.9% time, 10.2% cost) cited in the abstract, the list of projects, the country-level results, the value-of-time aggregation procedure and the trade-facilitation and corridor scenarios are all deferred to a supplemental appendix. A cross-reference is broken ('Error! Reference source not found.') where Figure 4 should be cited. Claims such as 'among the top 2 percent' for Australia-Kyrgyzstan are not accompanied by distribution evidence.
Some of the paper's key evidence is only in an appendix that is not provided, and at least one cross-reference is broken.
Severity: 2.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: CS_Expert; stance: MAINTAIN
The 'lower bound' and 'upper bound' scenarios are procedurally defined rather than provably bounding. The lower bound iteratively changes the maritime-preference parameter per city pair until modal share changes by less than 5%. Existence and convergence are not shown, and nothing ensures the resulting route is time-minimal or no slower than the pre-BRI route. The modal share measure (distance or time) is unspecified. The upper bound removes the maritime preference only for pairs that did not switch pre-BRI without preference, and for those it keeps the unconstrained result only if the rail share rose. Pairs that already switch pre-BRI revert to the constrained lower-bound result, even though an unconstrained post-BRI route could be faster. Keeping results only when rail share rises is conditioning on the outcome. The reported ranges therefore need not bracket the plausible effect, and headline statements such as 'minimum gains' and 'upper bound' are not justified.
The 'low' and 'high' estimates come from rules of thumb that are not shown to actually bound the true effect, so the stated ranges may be too narrow or tilted.
Severity: 6.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: CS_Expert; stance: MAINTAIN
Results depend on many hand-set parameters with no reported sensitivity or uncertainty analysis in the main text. These are the 4x maritime-preference threshold, the 5% modal-switch tolerance, 25/50/75 km/h speeds, the improved port-delay rule max(0.5×baseline, 17.2h), regional port averages, border-penalty handling, the 10 km snapping tolerance and the 25 km/h road segments. The speeds and rules are applied uniformly across heterogeneous projects, ignoring gauge breaks, frequency, congestion and canals. Validation of the pre-BRI network is deferred to an online appendix and reduced to a 82.3% maritime-share match. Despite this, the abstract and text state that the BRI 'will significantly reduce' times and costs, with precise percentages.
The headline percentages come from many assumed numbers, and we are not shown how much the answers change if those numbers are different.
Severity: 6.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000012 / version 2

Originator: CS_Expert; stance: MAINTAIN
The time-to-trade-cost conversion cannot be audited because units and denominators are not stated. Value_of_time_HS2 (mean 0.066, max 1.99) and baseline_total_pre_BRI (mean 1.56, max 126.1) have no units (fraction vs percent, per day vs total). With the mean baseline of 22.9 days, 22.9 x 0.066 is about 1.5, which equals the mean total cost of 1.56 if the units match. That would put time at roughly 97% of total cost, which contradicts the stated tariff + transport + time decomposition as a substantive split. The cost-to-time ratio is stable at about 0.88 across all six scenarios, so there is a constant average time share. The share's size and plausibility are not documented. The maximum cost decrease equals the maximum time decrease exactly in every scenario (61.5, 65.2, 67.7, 71.3). That requires at least one pair-sector whose tariff and transport components are zero or missing, which suggests missing GTAP data may be treated as zero. The manuscript gives no worked example, no time-share distribution and no weighting of the pair-sector means.
The paper does not say what units its cost numbers use. Simple arithmetic on the reported averages suggests travel time is nearly all of the trade cost, and the largest cost saving equals the largest time saving exactly. This could mean missing tariff or freight data were treated as zero.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000013 / version 1

Originator: CS_Expert; stance: MAINTAIN
The value of time is taken from Hummels–Schaur estimates identified from the choice between air and ocean for US imports. It is applied linearly and uniformly to all country pairs and to the whole door-to-door time, including rail legs, port processing and border delays. It is assumed to be unaffected by route reliability or mode. Time savings from rail upgrades in Central Asia are thus treated as equivalent to ocean-transit days in US import data. No uncertainty is propagated. The headline trade-cost percentages should be framed as scenario-conditional applications of US-based valuations, not as estimates of BRI trade-cost effects.
Time is priced using American air-versus-sea data and applied worldwide, including to rail trips, so the trade-cost figures are more tentative than they sound.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: CS_Expert; stance: MAINTAIN
Aggregation and reporting are inconsistent or unclear. City-pair reductions are averaged to country pairs with weights equal to the sum of origin and destination populations (not a product or trade-based weight), and summary statistics then average unweighted over all country-pair-sector observations, including many zero-trade and zero-effect pairs. Table 5 reports BRI-subsample mean reductions of 2.37/3.96% (global database) and 2.86/4.45% (regional), while the abstract and text report 1.7–3.2% for BRI economies. The text does not reconcile these. The city count is 1,818 in the abstract and 1,964 in the text. Mapping 191 countries into 140 GTAP regions is not explained. Together with the country-level measure being a mean of percentage changes, this makes headline averages hard to interpret and replicate.
The way results are averaged is unusual and some reported averages and counts do not match, so readers cannot be sure what the headline numbers mean.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: CS_Expert; stance: MAINTAIN
Reproducibility is limited. The pipeline relies on proprietary ArcGIS Network Analyst, manually digitized maritime links, manual exclusion of cities whose snapping differs between scenarios, a 10 km fuzzy snapping tolerance (cities beyond it are dropped), manually added road segments for 8 cities, and a project list validated informally with World Bank country teams and deferred to a supplemental appendix. Pre-/post-BRI treatment of projects already completed in the 2015 base network is not stated. The manual exclusions introduce a selection step that may correlate with proximity to new infrastructure. The text does not provide the code, the parameter settings, the project list or the exclusion list, so the analysis cannot be re-executed from the manuscript.
Key steps involve manual choices and proprietary software without published rules, so others cannot easily reproduce or audit the results.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: CS_Expert; stance: MAINTAIN
Forward-looking claims ('will reduce', 'will result') treat all planned rail and port projects as completed with idealized speeds, ignoring timing, financing and realization risk. They also ignore road and air links and the pre-/post-BRI mode-choice behavior of firms. The border-delay rule is ambiguous for transit countries (the summed export-plus-import delays are tied to origin and destination, but a penalty is incurred 'whenever a border is crossed'), which affects overland routes. The wording should be scenario-conditional, and the border handling specified.
The paper speaks as if every planned project will be finished and work as designed, and it is unclear how border delays are charged on transit routes.
Severity: 3.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000017 / version 1

Originator: Econometrician; stance: MAINTAIN
The headline reductions (1.2-2.5% in time, 1.1-2.2% in trade costs) are conditional on hand-set parameters, yet no sensitivity analysis or uncertainty assessment is reported in the main text. The parameters include maritime speed (25 km/h), upgraded rail (50→75 km/h), new rail (75 km/h), the 50% port-delay cut with a 17.2-hour floor, the maritime-preference threshold (maritime chosen if time < 4× rail), the 5% modal-shift tolerance, the 10 km snapping tolerance, and border-delay accumulation. The 'lower bound' and 'upper bound' labels are not bounds in any formal sense. Both scenarios rest on the same parameter choices, and the upper-bound filter is an ad hoc rule. The 'conservative' interpretation therefore does not follow, because a different parameter set could move results outside the reported interval. Many results are close to mechanical consequences of the assumed 75 vs 50 km/h rail speeds.
The headline percentages depend on many assumed numbers (speeds, delays, mode-choice rules), but the paper never shows how much the answers change if those are different. The 'lower' and 'upper' bounds are scenarios, not guaranteed limits.
Severity: 6.3; confidence: 7.3
Late: False; later valid response opportunities: 4

### I000018 / version 1

Originator: Econometrician; stance: MAINTAIN
The conversion from time to total trade-cost reductions is opaque and appears internally inconsistent with the stated definition (tariff + transport + time cost). The mean cost decline (1.05%) is about 88% of the mean time decline (1.19%) in the lower-bound case, and in the upper bound 2.19 vs 2.49 (also about 88%). In Table 6 the maximum cost decrease equals the maximum time decrease exactly (61.52% and 65.16%). This implies that time costs make up nearly 100% of total trade costs for some observations and a very large share on average, which is hard to reconcile with the inclusion of GTAP tariffs and transport costs. The variable summary shows baseline_total_pre_BRI with mean 1.56 and Value_of_time_HS2 with mean 0.066, with units unspecified (percent vs fraction, per day vs total). If the value of time is in percent per day, 22.9 days × 0.066 ≈ 1.5, nearly the entire 'total' trade cost. The denominator, the time share of trade costs by sector, and the weighting behind the means are not documented in the main text. The headline trade-cost magnitudes therefore cannot be checked or interpreted.
The paper says trade costs include tariffs, shipping and time. But the reported cost reductions are almost identical to the time reductions, even at the maximum. That suggests the cost measure may be dominated by, or wrongly built from, the time component. Without the units and shares, readers cannot tell whether the headline cost numbers are right.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: Econometrician; stance: MAINTAIN
Transport (freight) costs are held fixed at baseline in the total-cost computation, even though the scenarios involve upgraded rail and, in the upper bound, explicit modal switches from sea to rail. Rail and sea differ materially in freight rates. Upper-bound gains are therefore credited with time savings at an unchanged transport cost, although the text itself notes rail may be 'more expensive'. The sign and size of the resulting bias are undetermined. The time-to-cost reduction is also not net of any rate changes that accompany mode choice. Tariffs may be fixed legitimately, but transport costs are endogenous to the modal change the paper models.
When the paper lets goods switch from ships to faster but pricier trains, it still assumes the shipping bill stays the same. That makes the cost savings in the upper-bound case hard to interpret.
Severity: 5.0; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000020 / version 1

Originator: Econometrician; stance: MAINTAIN
The ad valorem value of a shipment day is taken from Hummels and Schaur (2013). That estimate is identified from US import data on the air-versus-ocean premium. It is applied to all 191 countries and to rail-based time savings between arbitrary pairs, and it is multiplied linearly by time reductions of up to 60%+. External validity is not discussed: the US-importer valuation of time, ocean-versus-air substitution, and rail transit-time uncertainty may differ from other importers and from the modal mix in the scenarios. The aggregation is weighted by trade composition, which for many country pairs may be zero or very thin, so the pair-sector value of time can be driven by a few HS lines or by composition that would itself change with the BRI. No uncertainty from the underlying estimates is carried through.
The 'cost of a day' comes from a US study of choices between air and sea shipping. The paper applies it worldwide and to trains without showing that it transfers, and does not propagate its uncertainty.
Severity: 4.8; confidence: 5.8
Late: False; later valid response opportunities: 4

### I000021 / version 1

Originator: Econometrician; stance: MAINTAIN
The headline figures are simple averages over all country pairs (and, for trade costs, pair-sector observations), including many pairs with exactly zero change and pairs with negligible trade, with city-level reductions weighted by the sum of origin and destination populations. They are not weighted by trade value. These averages are labelled 'significant' reductions and used to characterize economic effects. The maximum values (60%+) and the standard deviations (2.4-4.2 pp, larger than the means) show a highly skewed distribution. The authors themselves caution that the aggregation has limited economic interpretation, and the trade-weighted import-cost view appears only graphically in Figure 4. 'Significantly' is used without any statistical meaning. The abstract-level claim that the BRI 'will significantly reduce' costs by 1.1-2.2% should be narrowed to a pair-averaged scenario statistic.
The 1–2% headline is an average that counts every possible pair of countries equally, many of which barely trade or are unaffected. It does not say how much cost fall for the trade that actually happens.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: Econometrician; stance: MAINTAIN
Reported figures are inconsistent across the document. The abstract states a regional database of 1,818 cities, while the text and Section 3 state 1,964 (with 1,964 for 71 economies). The BRI-economy average shipping-time decrease is 1.7-3.2% in the abstract and introduction. Table 5 reports 2.37/3.96 (global) and 2.86/4.45 (regional) for the BRI sub-sample, and the trade-cost results for BRI countries are 1.50/2.81 in Table 6. The reference sample (pairs within the BRI region vs pairs involving at least one BRI economy) is not defined. The conclusion's 'up to 3.2 and 2.8 percent' and 'up to 2.5 and 2.2' describe scenario averages, not maxima. One cross-reference is broken ('Error! Reference source not found').
Some numbers (city counts, BRI averages) do not match across the abstract, tables and conclusion, and it is not clear which sample each refers to.
Severity: 3.0; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000023 / version 2

Originator: Econometrician; stance: MAINTAIN
The mode-choice rule and the pre-BRI baseline are weakly validated in the main text. The maritime preference factor (maritime if time < 4× rail time) is tuned to reproduce the 82.3% maritime share of routes. That is a city-pair route-count share, not a trade-value or volume share, and the factor is applied uniformly across sectors and pairs. Pre-BRI validation of times and modal shares is deferred to a supplemental appendix, with no fit statistics shown. The upper-bound procedure compares runs with and without the maritime preference to isolate 'BRI-caused' switches, which assumes the preference is the only reason switching occurs. The lower bound is generated by iteratively changing the maritime preference until modal shares match, an algorithmic choice that depends on the 5% threshold. Cities that fail snapping consistency are manually excluded, which changes the sample non-randomly. The border-delay rule is also ambiguous, with the OD sum charged 'whenever a border is crossed'. How it applies to transit countries is not stated, and its effect on route choice is therefore unknown (see I000007). The pre/post comparison depends on these modelling choices.
How goods choose between ships and trains is set by a rule tuned to match one overall statistic, and the supporting checks are not shown in the main paper. Because the results depend on which routes win, this weakens confidence in who gains.
Severity: 5.0; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000024 / version 1

Originator: Econometrician; stance: MAINTAIN
The forward-looking statements ('will reduce') presume that all planned projects are completed, at stated speeds, with no timing, capacity, congestion, gauge-break, or political risk, and with static trade weights. The project set is built from a source-based definition (any mention as BRI by listed sources, at least planned, connecting cities of 300,000+), so the set of 'BRI projects' is partly definitional. The scenarios are not framed as such, and no check is made on how results change if only a subset is built. The text attributes effects to the 'BRI' when they are effects of this particular inventory under full completion. The extension scenarios on customs and corridor management are only proxied by assumed shocks (border-time cuts, corridor speed increases) and are reported in the appendix.
The results describe what would happen if every listed project were built and worked as assumed. The wording ('will reduce') makes it sound like a forecast.
Severity: 3.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000025 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The row universe and the denominators behind the headline means are undefined. The Section 5a summary table reports a minimum of 0 for baseline_days_pre_BRI and for baseline_total_pre_BRI, and a minimum of 0 for every Change_* variable. Zero baseline days or trade cost implies that the database includes rows that are same-country or diagonal pairs, or pairs with no usable route or no recorded cost. For those rows the percent change is 0/0 or undefined. The paper does not state whether such rows are included, dropped or coded as zero change. Time changes are averaged over city pairs with population weights (Section 3c), while the cost conversion multiplies country-pair shipment days by a pair-sector value of time. The paper does not state whether the percent reductions in the cost database come from the averaged days or from an average of city-level percent changes. Zero-filled rows would mechanically lower the headline means (1.2, 1.1, 1.05) and raise the standard deviations. The 'world' and 'BRI' sample membership in Table 6 is also undefined.
The data contain rows with zero baseline time or cost, but the paper never says how these rows are treated. If they are counted as 'no change', they pull the headline averages down in a way readers cannot see.
Severity: 3.5; confidence: 4.0
Late: False; later valid response opportunities: 2

### I000026 / version 1

Originator: CS_Expert; stance: MAINTAIN
The maritime-preference rule is described as a path-level comparison ('maritime option whenever the shipping time is lower than four times the shipping time incurred using the rail link'), but the routing is a single shortest-path solve 'adjusting for preference parameters'. A comparison between two complete routes does not decompose into additive edge costs, so it cannot be a standard shortest-path objective. The usual implementation is an impedance multiplier on maritime or rail edges, which equals the stated rule only for pure-sea versus pure-rail alternatives. Mixed rail-port-sea routes get a different, unstated trade-off. The manuscript does not say whether the reported shipment times are real travel times of the chosen path or the preference-weighted impedance. It also does not say whether the post-BRI tuning of the preference in the lower bound is applied to the objective only or to the reported time. If weighted impedance is used, pre/post percent changes are not comparable across pairs with different tuned preferences. The same applies to the modal-share measure used for the 5% test, which could be length or time. Because both bounds and the 82.3% calibration rely on this rule, its definition is central to reproducibility and interpretation.
The rule that sends goods by sea unless rail is four times faster is not a normal route-finding rule. The paper does not say how it is coded or whether the reported times are real travel times, so the before/after comparison cannot be checked.
Severity: 5.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000027 / version 1

Originator: CS_Expert; stance: MAINTAIN
The variable summaries show baseline_days_pre_BRI with minimum 0 and baseline_total_pre_BRI with minimum 0. Every reported percent-change minimum is 0.00. Table 4 shows exact zeros even for pairs of large regions. A percent change relative to a zero baseline is undefined, and a zero baseline time can arise from same-country pairs, unconnected cities, or failed solves coded as 0. The manuscript does not say whether such cases are dropped, set to zero change, or counted as zero-effect observations. If they are set to zero and kept in the means, the headline averages are diluted by artefacts, not just by genuinely unaffected pairs. This differs from the unweighted-mean concern in I000005, which concerns real pairs with no trade. Whether zeros are real or sentinel values matters for the interpretation of all means and for replication.
Some pairs have a baseline travel time or cost of zero, so a percentage change cannot be computed for them. The paper does not say how they were handled, and they may be pulling the averages down.
Severity: 3.5; confidence: 3.8
Late: False; later valid response opportunities: 2

### I000028 / version 1

Originator: Econometrician; stance: MAINTAIN
The 47-sector dimension of the trade-cost database carries no sector-specific routing or mode information. Shipping time is computed once per city pair, with a single maritime preference and a single mode outcome. It is then multiplied by a sector-by-pair value of time (Section 4a). Sectoral variation in the reported cost reductions therefore comes only from the value-of-time weights and the baseline cost shares, not from sector-specific routes. The paper itself says mode choice depends on 'the bulkiness of the good, subsidies, oil price, market structure'. In the upper bound, every sector in a pair is assumed to take the faster rail route that only some time-sensitive sectors would plausibly choose. Bulk goods are credited with the same route-time savings as perishables. The sector-by-pair figures (including the maxima and the 'time-sensitive sector' interpretation of asymmetry in Section 4b) are therefore not measures of sector-specific shipment-time or trade-cost changes. They are one pair-level time change scaled by sector weights. The database description should say so, and the sector-level upper-bound results should be qualified.
The paper reports results for 47 sectors, but every sector in a country pair is given the same route and shipping-time change. Only the price of a day differs by sector. Real mode choices differ by product, so the sector detail is thinner than it looks.
Severity: 4.0; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000029 / version 1

Originator: Econometrician; stance: MAINTAIN
The estimand is the difference between a static 2015 network and the 2015 network plus an inventory of projects labelled BRI. It is not the causal effect of the BRI relative to a no-BRI counterfactual. The authors acknowledge that the inventory mixes projects with non-Chinese funding that some sources call BRI, and that projects financed by Chinese loans may not be BRI. No additionality adjustment is made. Projects that would have been built anyway are credited to the BRI, and the base is frozen at 2015. This can overstate attributable effects, for example for the Kenya LAPSSET and Lamu port results. It can also be partly offset by omitting non-BRI improvements that interact with the BRI links. The headline wording ('the BRI will reduce') therefore overstates the identification of an initiative effect. A more accurate label is 'the effect of completing this project inventory on a 2015 network'.
The paper compares a 2015 map with the same map plus a list of projects called BRI. Some of those projects might have been built anyway, so the gains are not clearly the effect of the BRI itself.
Severity: 4.0; confidence: 5.2
Late: False; later valid response opportunities: 2

## Availability and diagnostics


## Usage

Calls: 14; attempts: 14

Total tokens: 1236681

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
