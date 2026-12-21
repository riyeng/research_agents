# Referee Report

**Manuscript:** "Rising Import Tariffs, Falling Export Growth: When Modern Supply Chains Meet Old-Style Protectionism" (Handley, Kamal, and Monarch; IFDP 1270, February 2020)

---

## 1. Summary

The paper asks whether the 2018–2019 U.S. import tariff increases reduced U.S. export growth through firms' supply chains.

**Part one: incidence (Section 2).** The authors link 2016 confidential firm-level trade transactions (LFTTD) and business data (LBD) to the HS8/HS6 tariff lines that were later hit by U.S. import tariffs and foreign retaliation. Key findings:
- Firms that would later face import tariffs account for about a third of importers and 32% of private non-farm employment.
- These firms are roughly twice the size of the average importer.
- Implied duties are about $900 per worker overall and about $1,600 in manufacturing (Table 3).
- Exporters facing at least one import tariff account for 84% of exports. The figure is 43% when restricted to imports in the same HS4 heading as the export (Table 4).

**Part two: export growth (Sections 3–4).** The authors build HS6-level "import tariff exposure" (ITE) measures from the 2016 microdata. The baseline measure is the share of a product's 2016 exporters that import a later-tariffed product in the same HS4 heading. These measures are combined with public monthly HS6×country export data for 2017–2019Q3 in a difference-in-differences design. The regressions control for retaliatory tariffs and for country×time, country×sector, sector×time, and HS6×calendar-quarter fixed effects. Key findings:
- Moving from zero exposure to mean exposure lowers 12-month export growth by about 1.8 log points in 2019Q3 (Table 10).
- Using the estimated retaliation elasticity, the authors express this as an ad valorem equivalent export tariff: about 1.7% at the mean and 3.7% at mean plus one standard deviation (Table 13).
- A decomposition of the nested measures (Table 14) is used to argue that the effect would have been about 60% smaller had the tariffed products not been part of tightly linked supply chains.

**Contribution.** The question is important and policy-relevant. Combining confidential microdata moments with timely public data is a practical and potentially useful approach. The incidence statistics in Section 2 are valuable descriptive facts in their own right. However, I have substantial concerns:
- Identification of the export-growth effect is thin, and the design does not use the staggered timing of the tariffs.
- The exposure measure conflates the supply-chain mechanism with alternative channels.
- Several quantitative claims are not robust across the paper's own measures, or are internally inconsistent.
- The relative (cross-product) nature of the estimates is sometimes conflated with aggregate effects.

My overall assessment is that the paper merits a major revision.

---

## 2. Importance, Originality, and Relation to the Literature

**Importance and novelty.** The question is first-order. Existing work on the 2018–2019 tariffs largely focuses on:
- direct price pass-through (Amiti, Redding and Weinstein; Fajgelbaum et al.; Cavallo et al.);
- product-specific episodes (Flaaen, Hortaçsu and Tintelnot);
- domestic manufacturing outcomes via input-output tables (Flaaen and Pierce).

The firm-level link between a firm's tariffed imports and its exports, measured in the LFTTD, is a genuine advantage over input-output-based approaches. The Section 2 incidence facts (firm size premia of affected traders, sectoral employment shares) are new and will be widely cited.

**Claims to temper.**
- The claim to be "the only paper to use linked firm-trade transactions data to assess the incidence" (p. 4) is plausible but should be stated more cautiously.
- The "novel methodological contribution" (p. 5) needs more support, as discussed in Section 4.6 below. Combining pre-period microdata moments with timely public data is useful. Its validity, however, rests on the stability of 2016 moments, which the paper asserts but does not test.

**Literature that should be engaged more directly.**
- **Lerner symmetry.** The general-equilibrium idea that import taxes act as export taxes deserves discussion. The country×time fixed effects absorb the aggregate (exchange-rate) channel, so the paper identifies only a product-specific channel. This should be stated explicitly.
- **Wholesalers and re-exporters.** The literature on carry-along trade and on wholesalers and intermediaries in trade is directly relevant to interpreting the narrow and baseline measures (see Section 4.2 below).
- **Duty drawback and Foreign Trade Zones.** These institutions are not mentioned anywhere. They are central to whether tariffs on imported inputs embodied in exports are actually borne. The authors should discuss which of the 2018–2019 duties were drawback-eligible in practice and how intensively drawback and FTZs were used in exposed sectors. This affects both the incidence calculations in Section 2 and the interpretation of the cost-share results in Section 4.3.

---

## 3. Conceptual Framework

The conceptual model in Appendix A is an accounting decomposition rather than an economic model. It shows that the aggregate export shortfall equals:
- the share of affected exporters, $N^D/N$; times
- a coefficient $B_t$, which combines the average firm-level friction $\bar\delta$ with a size-heterogeneity adjustment.

This is useful for motivating a count-based share. But it has three implications the paper does not fully confront.

1. **The coefficient on ITE is not a structural friction.** $B_t$ mixes $\bar\delta$ with the relative size of affected exporters. It also varies by product and country (eq. 13: $\Delta B_{pct}\phi_t$). A pooled OLS coefficient is therefore a particular weighted average of heterogeneous effects. If that heterogeneity is correlated with ITE, the coefficient is not interpretable as an average effect. The paper should state what weighted average is being estimated.

2. **The model says nothing about mechanism.** Input costs, switching costs, uncertainty, and product-market diversion all generate $\delta_i>0$. The paper acknowledges this (p. 19: "We identify only the reduced form"). Yet the title, abstract, and counterfactual (Section 4.2.1) attribute the effect specifically to supply chains.

3. **The approximation $N^D_{pct}=\phi_t N^D_p$ is strong.** It assumes the proportional change in affected firms is common across products. Tariff waves hit different HS4 headings at different times, so this is unlikely to hold. It also motivates a time-varying exposure measure (Section 4.1 below).

Minor points on the appendix:
- There are typographical errors, e.g. $\tilde R_{ict}$ in the last line of the first derivation; and $r_{ict}$ is used in place of $\tilde r_{ict}$ in the expression for $\tilde\delta$.
- Footnote 35 notes that $\delta_i\in[0,1]$ is testable, but no test is reported.

---

## 4. Empirical Strategy and Identification

### 4.1 Pre-trends, the 2017 comparison period, and cyclical confounding (major)

**Only one pre-period year.** The post-period is compared with 2017 alone. Table 6 shows that in 2017 the ITE measures were *positively* associated with export growth (0.077, s.e. 0.024). Table 7 shows a negative association in 2018–2019 (−0.035). The DiD coefficient in Table 8 (−0.085 to −0.117) is therefore roughly half "reversal of a positive 2017 relationship" and half "negative post-period relationship."

**The core concern is cyclical, not tariff-driven.** Products with high import-export integration (machinery, electronics, metals) are plausibly more cyclical. 2017 was a strong year for global trade and manufacturing, while 2019 saw a global manufacturing slowdown. A positive-then-negative pattern is exactly what such a cycle would produce, with or without tariffs. Country×time fixed effects absorb destination-level demand. Section/HS2×time fixed effects absorb only broad sectoral shocks. HS6×calendar-quarter fixed effects absorb only time-invariant product levels.

**Suggested remedies:**
- Public HS6×country monthly export data are available well before 2017. Estimate the event study with a much longer pre-period (e.g., 2012–2017), using the 2016-based ITE. This shows whether the ITE–growth relationship fluctuates with the global trade cycle in the absence of tariffs.
- Control for ITE interacted with global trade or industrial production growth, or with lagged product-level cyclicality.
- Most convincingly, construct a third difference using other advanced economies' exports (e.g., EU, Japan) of the same HS6 to the same destinations. This would absorb product×destination×time global demand shocks, which is the most worrying omitted variable. Where U.S. tariffs do not directly affect those countries' supply chains, their exports offer a natural counterfactual.

### 4.2 Effects before most tariffs took effect, and lack of timing variation (major)

The ITE measure pools all tariffs imposed through August 2019 and is time-invariant. Yet Table 10, column 3, shows significant negative coefficients in 2018Q1 (−0.090*) and 2018Q2 (−0.108**). In those quarters, most of the tariffs entering the measure — the Section 301 lists implemented from July 2018 onward and the May 2019 increase — had not yet been imposed.

These early effects are either:
- anticipation, which complicates the "largely unanticipated" claim on p. 14; or
- a pre-existing differential trend.

Either way, they deserve discussion rather than the brief remark that "we should expect a smaller initial effect" (p. 18).

**Suggestion: use the staggered timing.** The paper discards its most credible source of identifying variation. The authors have the HS8 tariff timeline (Section 2.1.1). They should construct wave-specific exposure measures, $ITE_{p,w}$, for:
- the safeguards and Section 232 measures;
- Section 301 Lists 1, 2, and 3;
- the May 2019 List 3 increase.

They could then estimate either:
- a time-varying $ITE_{pt}$ that switches on when the relevant inputs are actually tariffed; or
- separate event studies by wave.

If export declines line up with the specific wave that hit a product's HS4 inputs, the causal interpretation would be far more convincing. The appendix's $\phi_t$ assumption would also become unnecessary.

**Clarify the comparison group.** In Tables 10 (cols. 1–2), 14, 15 (cols. 1–2), 16, and 17, the post indicator is $>2018Q3$, while Table 8 uses $>2017Q4$. If only ITE×(>2018Q3) is included with HS6×calendar-quarter fixed effects, the comparison period includes 2018Q1–Q3. Column 3 of Table 10 suggests those quarters were already "treated." The authors should explain the choice and show results with the comparison period limited to 2017.

### 4.3 What the exposure measure captures: supply chains vs. product-market protection vs. re-exports (major)

The baseline and narrow measures count exporters of product $p$ who import tariffed goods in the same HS4 or HS6 as $p$. Two alternative mechanisms are hard to distinguish from the supply-chain channel.

**(a) Domestic diversion from protection.** If $p$ itself, or close substitutes in the same HS4, received a U.S. import tariff, the domestic price of $p$ rises. U.S. producers may then divert sales from foreign to domestic customers. This channel reduces exports of $p$ without any supply-chain cost; it is the product-level analogue of the "venting out" mechanism the authors cite (Almunia et al.). It mechanically loads on the narrow and HS4 measures. The authors should:
- control directly for the U.S. import tariff change on $p$ (and on its HS4 heading);
- separately, construct an exposure measure based on upstream inputs only, e.g. tariffed imports in HS headings that are inputs to $p$ according to an input-output or BEC classification, while excluding $p$'s own heading.

**(b) Wholesalers and re-exporters.** Table 3 shows that wholesale firms face the highest implied duties per worker ($5,049). Firms importing and exporting the same HS6 are disproportionately likely to be intermediaries re-exporting goods. For such firms the mechanism is a tax on re-exports rather than a production supply chain. Duty drawback should be particularly relevant here. The paper should:
- report the ITE measures and results separately by the sector of the exposed exporters (manufacturing vs. wholesale/retail); or
- construct the measures using only manufacturing exporters.

**Why the HS4 restriction does not settle this.** The authors use the HS4 definition from Hummels et al. (2014) to capture offshoring of inputs the firm "could have produced" (p. 10, p. 12). That reasoning supports the claim that the measure picks up *related* products. It does not establish that these are *inputs* rather than final goods or substitutes.

### 4.4 Count-based exposure, weighting, and the meaning of "average product" (moderate)

**Count-based measures.** The arguments against value-based exposure (pp. 12–13) are reasonable, but they should be demonstrated empirically. Please report results with:
- value-weighted exposure;
- exposure restricted to firms for which tariffed inputs exceed some share of imports.

A firm importing a trivial amount of a tariffed product is currently counted as fully exposed. This is especially relevant for the broad measure, which has a mean of 0.56.

**Unweighted regressions.** The regressions are unweighted. Each HS6×country×month 12-month log change receives equal weight, including tiny, lumpy flows; the standard deviation of the dependent variable is 1.27 (Table 5). Consequences:
- Results speak to the "typical" country-product flow, not to dollars of exports.
- The abstract and conclusion move freely between "typical product" and "U.S. export growth."

Please report:
- value-weighted (lagged export value) estimates;
- an implied aggregate dollar shortfall, with the caveat in Section 5.2 below;
- results with outliers trimmed or winsorized.

**Zero flows.** Log differences drop zero flows, so the extensive margin — including exit, which the paper emphasizes as a possible response on p. 2 and p. 19 — is excluded. A midpoint (DHS) growth rate would include entry and exit and would align better with the stated mechanism. Aggregating to quarterly flows would also reduce noise.

### 4.5 Inference (moderate)

Standard errors are clustered at HS6. The baseline exposure for all HS6 codes within an HS4 heading is constructed from overlapping import sets. Shocks are also plausibly correlated within HS4 and across destinations within a month.

Please report:
- clustering at HS4 (and at HS2 as a robustness check);
- two-way clustering by HS6 and country×month.

Given that many quarterly coefficients are marginally significant (Tables 10–12), this matters for the timing narrative.

The decomposition in Table 14 also requires formal tests of equality across coefficients; see Section 5.3 below.

### 4.6 Validity of 2016 moments (moderate)

The approach rests on the claim that 2016 exposure moments remain representative through 2019 (pp. 5, 7). This is plausible for large firms, but it is asserted rather than shown. The authors could:
- compute ITE from 2014, 2015, and (if available) 2017 LFTTD and report the cross-product correlation with 2016;
- show results using ITE from an earlier year, which would also mitigate any concern about late-2016 campaign-related anticipation.

Once 2018–2019 LFTTD data are available, a firm-level validation of the product-level results would be very valuable. The paper could at least discuss this as a next step.

### 4.7 Cost-based measure (moderate)

$ITE^{Cost}_{pc}$ (eq. 4) is indexed by import product $p$ and *source* country $c$. The regressions, however, are at the *export* product × *destination* level. It is unclear how this measure is mapped to export flows. A source-country-indexed measure entering an export-destination regression has no obvious interpretation, so please clarify.

The quarterly pattern in Table 15, column 3, is erratic: +0.283 in 2018Q2, then −0.330 and −0.357, then insignificant values in 2019Q2–Q3 when tariffs were highest. This sits uneasily with any cost-based story. It deserves more than the explanation that other, non-cost channels matter (p. 21). The standard error for $\Delta\ln(1+\tau)$ is also missing in column 3.

---

## 5. Do the Results Support the Conclusions?

### 5.1 Quantification is not robust across measures (major)

The text states that the 2 pp magnitude "is robust to all three exposure measures" (p. 18). The coefficients are indeed similar across measures (e.g., Table 9: −0.117, −0.114, −0.132). But the measures have very different means (0.10, 0.56, 0.04; Table 5), so the implied effects differ by nearly an order of magnitude:
- Table 13 reports an AVE at the mean of 8.0% for the broad measure, versus 1.65% (baseline) and 0.81% (narrow).
- At mean plus one standard deviation the figures are 10.2%, 3.7%, and 2.6%.

The paper selects the baseline as its headline. The data do not by themselves favor it; the choice rests on the decomposition argument, which is statistically weak (Section 5.3 below).

The broad measure is described as capturing linkages "not necessarily related to supply chains" (p. 12). If it yields the largest effects, the alternative interpretations in Sections 4.1 and 4.3 above become more pressing, not less. The paper should present the full range transparently in the abstract and conclusion.

### 5.2 Relative vs. aggregate effects (major)

With country×time and sector×time fixed effects, the design identifies only *relative* effects: more-exposed vs. less-exposed products within sector and destination. It cannot identify the aggregate effect of import tariffs on U.S. exports — the "missing intercept." Yet:
- the introduction motivates the paper with aggregate export weakness (Figure 1);
- the conclusion states that "export growth was about 2% lower… for the average country-product trade flow affected" (p. 23);
- the paper argues that existing welfare estimates "may understate the total effect" (p. 23).

These statements need to be reframed as relative effects, with an explicit discussion of the assumptions needed to aggregate.

Figure 1 is purely descriptive and does not relate export weakness to ITE. It should be complemented, or replaced, by a figure showing export growth over time by ITE quantile within sector. An event-study plot of the quarterly coefficients with a longer pre-period (Section 4.1) would be far more informative.

### 5.3 The decomposition and the 60% counterfactual (moderate)

The counterfactual (pp. 19–20) rests on the coefficient on $[ITE^{Broad}-ITE]$ in Table 14, column 6 (−0.052, s.e. 0.039). This coefficient is statistically insignificant.

- The 60% reduction is therefore the ratio of a precisely estimated coefficient to an imprecise one. Its confidence interval almost certainly spans a very wide range, plausibly including zero reduction.
- In columns 5–6, the narrow (−0.142) and baseline-net-of-narrow (−0.123) coefficients are nearly identical. This suggests HS6 vs. HS4 does not matter. Whether either differs from the broad residual (−0.052) has not been formally tested.

Please report:
- Wald tests of coefficient equality;
- a confidence interval for the 60% figure (e.g., via the delta method or bootstrap).

Note also that the counterfactual assumes the reduced-form coefficients would be unchanged if products were "shifted" between categories, which is a strong assumption.

There are also arithmetic and wording issues on p. 20:
- the sign of "−0.142×0.04 −0.123×0.06 = 0.013";
- "per quarter," whereas the dependent variable is a 12-month change;
- "2018Q3–2019Q4," whereas the sample ends in 2019Q3 and the indicator is >2018Q3.

### 5.4 AVE calculation (minor)

The AVE (eq. 9) uses the retaliation elasticity as a scaling device, which is a sensible normalization. However:
- The text says coefficients come from "column (3)" (p. 18; Table 13 note). The fixed effects described (country×time, country×section, section×time, HS6×calendar quarter) correspond to column 3 in Table 10 but column 2 in Tables 11–12, since the column ordering differs across tables.
- I could not exactly reproduce some Table 13 entries from the tabulated coefficients and Table 5 moments. For example, for the narrow measure at mean plus one standard deviation, Table 12, column 2, together with SD = 0.07 gives roughly 2.3% rather than 2.6%.
- Table 13 reports AVEs with negative signs, while the text reports them as positive tariff equivalents.

Please reconcile these points. Please also discuss whether the elasticity of export growth with respect to retaliatory tariffs, estimated mostly on China-bound flows, is the right scaling for supply-chain frictions on exports to all destinations.

---

## 6. Robustness and Alternative Explanations

The existing robustness checks — excluding China and individual regions (Table 16), excluding retaliated products, and using concorded codes (Table 17) — are helpful.

One result in Table 16 is worth examining. Excluding Europe *attenuates* the ITE coefficient (−0.073 vs. about −0.11 elsewhere) and raises the retaliation elasticity (−1.62). The text (p. 22) describes the Europe-excluded coefficient as "30% more negative," which is the opposite of the table. Taken at face value, the table implies that exports to Europe drive a disproportionate share of the effect, which is worth exploring. Note also that the Table 16 notes list the regions in an order inconsistent with the columns.

Additional checks I would like to see, beyond those already raised:
1. Controls for the U.S. import tariff on product $p$ itself and on its HS4 heading (Section 4.3).
2. Exclusion of HS chapters dominated by Section 232 products (steel, aluminum). For these products, domestic protection and input-cost effects coincide.
3. Placebo exposure measures: e.g., ITE computed using imports of products that were on proposed lists but ultimately excluded, or that received product exclusions.
4. Controls for China's retaliation-induced demand effects on third countries, and for exchange-rate movements interacted with ITE or with China import intensity.
5. Results by firm type (multinational/related-party vs. arm's-length importers). Relationship-specific supply chains, emphasized on p. 5 via Monarch (2016), should matter more for arm's-length relationships with high switching costs.

---

## 7. Data and Measurement in Section 2

The Section 2 statistics are valuable, but several definitions need tightening.

**Implied duties.**
- The duty calculation uses tariff rates "as of April 2019" (fn. 17). Elsewhere, tariffs are measured through August 2019, including the May 2019 increase. Please harmonize.
- The calculation assumes full pass-through, no sourcing adjustment, and no drawback. It should be labeled explicitly as an upper bound on the static cost.
- "The typical affected firm paid about $900 per worker" (p. 9) is inaccurate. Per fn. 17 and Table 3, the figure is total duties divided by all workers in the sector (employment-weighted), not a per-affected-firm statistic.

**Inconsistencies across text, tables, and abstract.**
- The share of tariffed imports is 11.2% (p. 8), 11.5% (Table 1), and "about 12%" (p. 1).
- The narrow measure covers "10% of U.S. exporters" (p. 10) vs. 11% (Table 4).
- The introduction (p. 3) pairs 43% of exports (baseline) with "24% of the total number of U.S. exporters." But 24% is the broad measure; the baseline figure is 13%.
- The standard deviation of ITE is 0.13 (Table 5) vs. 0.12 (p. 17).

**Table 2.**
- The notes refer to standard deviations in parentheses, but none are shown.
- "All firms" pay per worker differs across panels (29.5 vs. 29.6).
- The table titles refer to "2018" tariffs, while the sample covers 2018–2019.

---

## 8. Presentation

The paper is generally clear and well organized, but needs careful proofreading. Points beyond those already noted:

- **Section 4.1 magnitudes are confused.** "A one standard deviation increase… lowers U.S. export growth by about 0.04 percentage points" is not correct. With a coefficient of −0.035 and SD of 0.13, the effect is about 0.45 log points. Footnote 27, "(−0.04×0.10)=0.4 percent," conflates the coefficient with the effect.
- **Wrong tariff named.** On p. 18, "foreign export tariffs had a large and negative impact on U.S. export growth through supply chains" should refer to U.S. import tariffs.
- **Wrong direction.** On p. 22, "even after excluding exports from China" should read "exports to China."
- **Duplicated text.** On p. 1, "trade costs and demand… and demand."
- **Typos.** "narrrow," "exluding," "disproportionaely," "aﬀects" (for "effects," p. 7), and "Rising Imports Tariffs" in the suggested citation.
- **Fixed-effects notation.** Notation is inconsistent across tables (cI/It vs. ci/it). Adding a short legend in each table would help.
- **Number of exposure measures.** The phrase "our other import tariff exposure measure" (p. 21) understates the number of measures. Briefly motivating early why the cost measure is reported last would help readers.
- **Equation (8).** The notation $\Gamma_{Qt-0}$ and the simultaneous inclusion of $\alpha_p$ and HS6×calendar-quarter effects are confusing. Please state clearly which coefficients are and are not identified in each specification.

---

## 9. Overall Assessment

**Strengths:**
- A highly policy-relevant question.
- Unique access to linked firm-trade microdata.
- Informative incidence statistics.
- A pragmatic approach to timely policy evaluation.

**Weaknesses:**
- Identification rests on a single pre-period year in which the relationship had the opposite sign.
- The design does not exploit the staggered timing of the tariffs, and shows effects before most tariffs were imposed.
- The exposure measure is not cleanly separated from own-product protection and re-export channels.
- Inference is clustered more finely than the construction of the treatment variable warrants.
- The headline quantification depends heavily on which nested measure is chosen.
- The counterfactual rests on an insignificant coefficient.

**Priority revisions:**
1. A long pre-period event study.
2. Wave-specific, time-varying exposure.
3. Controls or alternative measures separating input-cost linkages from own-product protection and intermediary re-exports, including a discussion of duty drawback.
4. A third-difference design using other countries' exports.
5. Value-weighted and extensive-margin results.
6. Coarser clustering and formal tests for the decomposition.
7. Consistent reporting and reframing of all results as relative effects.

If these analyses support the current conclusions, the paper would make a solid contribution to the literature on the 2018–2019 trade war.

**Recommendation: Major revision.**