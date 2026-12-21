# Referee Report

**Manuscript:** "Common Transport Infrastructure: A Quantitative Model and Estimates from the Belt and Road Initiative" (de Soyres, Mulabdic, and Ruta; IFDP 1273, February 2020)

---

## 1. Summary

The paper asks how much countries gain from jointly built, cross-border transport infrastructure, and how those gains compare with the costs each country bears. The authors extend the multi-sector, input–output Ricardian model of Caliendo and Parro (2015) in two ways:

1. **Time-based trade costs.** Bilateral trade costs include a component that depends on shipping time, and that time can be affected by infrastructure built anywhere in the network (eq. 7).
2. **Tax-financed investment.** The cost of infrastructure is financed by a lump-sum tax on households. The tax equals an annuitized share of the total project cost (Section 2.b; Section 3.c, p. 20).

The model is calibrated to GTAP 10 with 107 countries/regions and 31 sectors. The trade-cost shocks come from the authors' companion work (de Soyres et al., 2019). That work computes shortest-path shipping times over rail and maritime networks before and after BRI projects, then converts time into ad valorem costs using Hummels and Schaur (2013) value-of-time estimates. Project costs are built bottom-up from per-km assumptions (Tables 3–4, total ≈ $368bn) and annuitized at 2.5% (≈ $9.2bn per year).

The headline results are:
- Average real GDP gains of 3.35% for BRI economies and 2.87% for the world (upper bound).
- Welfare losses for Azerbaijan and Mongolia, plus Tajikistan in the lower bound.
- Gains that are amplified, in places several-fold, when infrastructure is combined with halving border delays and tariffs.
- A "tariff-equivalent" of the BRI of roughly a 29–32% cut in intra-BRI preferential tariffs.
- A counterfactual cost allocation that equalizes proportional welfare gains and requires transfers to some members.

## 2. Overall Assessment

The question is important and policy-relevant. The BRI is among the largest infrastructure programs in history, and the general problem of cross-border infrastructure with spillovers and misaligned cost-bearing is understudied in quantitative trade. The paper's main strengths are:
- It combines a network-based measure of time savings with a standard, tractable quantitative trade model.
- It accounts for financing costs.
- It explicitly highlights the gap between who pays and who gains.

The paper is clearly motivated and its policy messages are accessible.

However, in its current form I do not think the quantitative conclusions are adequately supported. My main concerns fall into four groups:

- **Internal consistency of the welfare results.** The reported gaps between GDP and welfare cannot be explained by the infrastructure costs the paper reports. This undermines the central claim that some countries lose *because* costs exceed trade gains.
- **Closure of the model.** It is unclear how the lump-sum tax is spent, so I cannot tell whether the counterfactual equilibrium is well defined.
- **Plausibility of magnitudes.** The aggregate gains, especially for distant non-BRI economies, are very large relative to the size of the trade-cost shock. The paper gives no decomposition that would let readers assess them.
- **Measurement of the shocks.** Both the trade-cost and cost inputs rest on strong and largely untested assumptions.

There are also numerous presentation inconsistencies. I elaborate below and offer suggestions.

---

## 3. Major Comments

### 3.1 The welfare–GDP gaps are not explained by the infrastructure costs

The paper's key distributional message (abstract; p. 5; pp. 29–32) is that "because trade gains are not commensurate with projected investments, some countries may experience a negative welfare effect due to the high cost of the infrastructure." The paper's own numbers do not support this attribution.

- **Azerbaijan.** Upper-bound GDP rises 6.01% but welfare falls 4.06% (Tables C1–C2), a gap of roughly 10 percentage points. Yet on p. 37 the authors state Azerbaijan's baseline annualized payment is "less than 0.1 percent" of GDP. This matches Table 4: $2.26bn × 2.5% ≈ $57m per year. A payment below 0.1% of GDP cannot generate a 10 pp welfare gap.
- **Tajikistan.** The annual payment is reported as 1.01% of GDP (p. 37), yet GDP rises 4.97% while welfare rises only 0.84% (upper bound). The gap is about 4 pp.
- **China.** The annual cost is ≈ $1.6bn (p. 20), a negligible share of GDP, yet the gap between GDP (3.44%) and welfare (2.70%) is 0.74 pp.
- **Rest of Former Soviet Union.** This region is classified as BRI non-core in Table B1 and pays nothing according to the welfare discussion (p. 29). Yet GDP rises 7.96% and welfare only 0.49%.
- **Lao PDR and Kyrgyzstan.**
  - Lao PDR: GDP 13.19% vs. welfare 4.73%. Its Table 4 cost of $6.5bn implies only ≈ $163m per year.
  - Kyrgyzstan: GDP 9.04% vs. welfare 2.94%, with an annual cost of ≈ $135m.

  Both gaps appear much larger than these annual costs plausibly imply relative to the countries' GDP. The authors should report the cost-to-GDP ratios used in the model.
- **Non-paying countries.** For many countries that pay nothing, welfare *exceeds* GDP: UAE 3.37 vs. 1.59, and every non-BRI regional aggregate in Tables C1–C2.

Footnote 22 notes that welfare and GDP also differ because of trade imbalances and the global portfolio. The numbers suggest this channel, not the infrastructure tax, is first-order for several of the headline "losers." This matters for three reasons:
- **Attribution of losses.** If Azerbaijan's welfare loss arises mainly because of changes in global portfolio income, or in its terms of trade as an energy exporter, the policy interpretation is entirely different.
- **The equalizing-transfer exercise.** The authors acknowledge (p. 37) that setting Azerbaijan's and Tajikistan's payments to zero is "far from enough." This is consistent with costs not being the driver.
- **Questionable assumptions.** Imbalance-driven welfare effects in a static model with fixed portfolio shares are well known to be sensitive and arguably counterfactual.

**Requests:**
- **Decomposition.** Provide, for each country, an exact decomposition of the welfare change into:
  - (i) the change in real factor income;
  - (ii) the change in real net portfolio income (ι_n χ′ relative to r_n H_n);
  - (iii) the change in real tariff revenue;
  - (iv) the real infrastructure cost τ^L_n / P_n′.
- **Cost ratios.** Report τ^L_n / I_n for each core country.
- **Balanced-trade robustness.** Following Dekle, Eaton and Kortum (2008) and the common practice in Caliendo and Parro (2015), first purge the baseline of imbalances, then re-run all counterfactuals. Report whether any country still experiences welfare losses.
- **Revised claims.** Revise the abstract and introduction according to what the decomposition shows.

### 3.2 Model closure: where does the tax revenue go?

In Section 2.b and eq. (A5), the lump-sum tax τ^L_n is subtracted from household income I_n. In the goods-market clearing condition (A4), final demand is α^j_n I′_n. However:
- the tax revenue does not appear as demand for any good (e.g., construction, or imports of construction services/equipment); and
- it does not appear in the trade balance (A6) as a transfer to a foreign creditor.

If the revenue simply disappears, world expenditure falls short of world factor income by Σ_n τ^L_n. It is then unclear whether Walras's law holds and which equation is dropped.

This is not merely a technicality:
- **Who receives the spending matters.** In practice a large share of BRI construction is performed and financed by Chinese firms and lenders. Whether the spending is domestic construction demand, imports from China, or debt service to China materially affects both the distribution of gains and China's welfare.
- **Treatment of the 30% equity scenario.** Its treatment (p. 20) is unclear. Does China's annual cost of $3.9bn under that scenario replace the baseline in any reported results?

**Requests:**
- Specify explicitly how the government uses τ^L_n, and verify that the system satisfies Walras's law.
- Consider at least two alternatives:
  - (a) revenue spent on the domestic construction sector;
  - (b) revenue paid to China as debt service, i.e., a cross-border transfer in (A6).
- Report how welfare results change under each.

### 3.3 Plausibility of magnitudes and lack of a decomposition

The shocks are modest on average. Table 2 reports an unweighted mean decline in trade costs of 1.05–2.19% across country-pair-sectors. The resulting gains are nonetheless large:

| Region / country | Upper-bound GDP gain |
|---|---|
| World | 2.87% |
| Non-BRI North America | 2.29% |
| Non-BRI East Asia & Pacific | 6.88% |
| Lao PDR | 13.19% |

The world gain implies annual benefits in the trillions of dollars against annual costs of $9.2bn, a benefit–cost ratio in the hundreds. The paper itself notes these numbers exceed typical NAFTA estimates from the same framework (p. 5). Under the upper bound, the implied U.S./North America gain from a project largely located in Eurasia would exceed the gains Caliendo and Parro find for Mexico from NAFTA.

Footnote 7 attributes the difference from Maliszewska and van der Mensbrugghe (2019) to Cobb–Douglas complementarities and finer country disaggregation, but offers no quantitative evidence. In addition, footnote 14 reports that *raising* the energy elasticity from 4 to 51.08 *increases* world gains. This deserves explanation, since in this class of models the first-order welfare effect of a cost shock is roughly independent of θ.

**Requests:**
- **Sufficient-statistic check.** For each country, compute the ACR/Caliendo–Parro welfare formula, i.e., the product over sectors of π̂_nn^(−1/θ_j), adjusted for input–output linkages. Show how much of the gain comes from:
  - changes in domestic shares;
  - intermediate-input amplification (the 1/γ term);
  - terms-of-trade and portfolio effects.
- **No-IO benchmark.** Report results from a version without input–output linkages, and one with a single θ.
- **Dollar scale.** Report the world benefit in dollars alongside the annual cost.
- **Japan, Korea, North America.** Explain explicitly why these economies gain 2–7% of GDP. Show the import-weighted κ̂ these economies actually face (Figure 2 suggests these are not small, but the reader needs the numbers).
- **Elasticity sensitivity.** Explain the elasticity mapping in Table 1, then verify the robustness of results to θ:
  - Several service sectors are assigned 4.55, apparently a Caliendo–Parro aggregate.
  - Petroleum/chemicals is 19.16, while footnote 14 cites 51.08 for petroleum.
  - Are time-cost reductions applied to service sectors (Communication, Trade, Other Services, Dwellings)? If so, this needs justification, since rail and port improvements should not reduce service trade costs.

### 3.4 Measurement of trade-cost changes

The trade-cost shock is imported from de Soyres et al. (2019). Since it drives everything, the paper should present enough detail and sensitivity analysis to make the results evaluable on their own.

**(a) Mode coverage.** Only rail and maritime links are considered (p. 16). Road transport is excluded, yet it carries a large share of trade within Europe, Central Asia, and South Asia, and along many land borders. If the pre-BRI network omits existing road alternatives, baseline times are overstated for overland pairs, and so are time savings from new rail.

**(b) Converting time into costs.**
- Hummels and Schaur's (2013) estimates are identified from U.S. imports on the air-versus-ocean margin. Applying them to rail-versus-sea switching for non-U.S. country pairs is a substantial extrapolation. The authors acknowledge this partly in footnote 18.
- Footnote 4 notes that pooled estimates (0.6–2.3% per day) are much smaller than the average of HS2-level estimates (~5%). The paper uses the latter. Results using the pooled estimates should be shown as a robustness bound.

**(c) Monetary cost of mode switching.** In the upper bound, shipments switch modes (e.g., sea to rail) but the "transport" component of κ is held constant (p. 16). Rail freight is typically more expensive per ton-km than ocean freight. Shippers switching modes trade higher freight costs for lower time costs, so holding transport costs fixed overstates the net cost reduction. This likely biases the upper bound upward, perhaps substantially.

**(d) Extreme values.** The maximum reduction in trade costs is 61–65% (Table 2). Which pairs and sectors drive these values, and how much do they contribute to aggregate gains?

**(e) Exogenous routing.** Network routing is computed exogenously, before the equilibrium. Trade expansions of 7–38% (Table 5) may cause congestion at ports and borders. The paper notes this as a caveat (p. 22), but some sensitivity analysis would be valuable, e.g., capping time savings at congested nodes.

**(f) Domestic trade costs.** Section 3.d (p. 21) states that the BRI reduces trade costs "in some cases, within countries." Is κ̂_nn ≠ 1 in the simulations? If so, this should be documented, as it is a non-standard and potentially important source of gains.

**(g) Uncertainty.** All results are point estimates. Given uncertainty in θ_j, value-of-time estimates, and network inputs, a Monte Carlo exercise or at least bounding exercises would substantially strengthen credibility.

### 3.5 Measurement and annualization of infrastructure costs

**(a) Bottom-up costs.** These rest on a handful of per-km assumptions (Table 3) drawn largely from one Pakistani railway and Chinese high-speed rail. Construction costs differ enormously across terrain (Central Asian mountains vs. plains) and institutions.

**(b) Implausibly low or missing entries.**
- Indonesia's total of $583m and Turkey's of $1.9bn look very low.
- Greece and DPRK are listed with no cost.
- Ports are assessed "case-by-case" with no documentation.

**(c) Countries outside the model's country list.** Table 4 includes Afghanistan, Myanmar, Turkmenistan, Uzbekistan, Ethiopia, Sudan, and Djibouti. Their costs are large: Myanmar $26.4bn, Turkmenistan $15.2bn, Ethiopia $9.1bn. None appears separately in Table B1. How are their costs and benefits handled? Are they assigned to "Rest of Former Soviet Union" or "Rest of the World"? This may explain the anomalous XSU result in §3.1, but it also conflicts with Table B1 classifying XSU as non-core.

**(d) Annualization.** Annuitizing at r = 2.5% with no depreciation, maintenance, or construction lag likely understates the annual burden. The user cost of capital is r + δ, and BRI lending to many participants has reportedly been at higher rates than this. Since the welfare losses scale linearly with τ, sensitivity to:
- r (e.g., 2.5%, 5%, 7%);
- depreciation/maintenance; and
- cost overruns (a point the authors themselves raise on p. 32)

is essential to the paper's main distributional message.

**(e) Timing.** Gains are realized "in the long run" (p. 21) while costs are incurred over a multi-year construction period. A simple present-value comparison with a construction lag would make the welfare comparison more meaningful.

### 3.6 Complementarity claims are not tested

The paper emphasizes the "strong complementarity" between infrastructure and trade-facilitation/tariff reforms (abstract-level framing; pp. 5, 12–13, 26–28, 38). The simulations reported, however, are:
- infrastructure alone;
- infrastructure + border-delay reduction;
- infrastructure + border + tariffs.

The paper does not report border-delay reduction alone or tariff reduction alone. Without these, the scenarios cannot distinguish complementarity (supermodularity) from additivity. Halving border delays for all countries is itself a large shock. "Gains increase by a factor of 4" largely reflects the size of that shock, not an interaction with the BRI.

**Requests:**
- Report each reform in isolation.
- Compute the interaction term: Δ(joint) − Δ(infra) − Δ(reform).

Note also several rows in Table C2 where adding reforms *reduces* welfare relative to infrastructure alone:
- Lao PDR: 4.73 → 0.50 / 0.81;
- Greece: 2.35 → 2.30;
- Jordan: 5.29 vs. 4.09.

These are presumably tariff-revenue losses and terms-of-trade effects. They should be discussed. They also qualify the claim (p. 5) that "all countries gain when the infrastructure projects are coupled with policy reforms."

The argument in Section 2.e (pp. 12–13), that infrastructure effects are larger in more open economies, is a reasonable intuition from eq. (13). It could be tested directly by regressing country gains on baseline openness, conditional on κ̂.

### 3.7 Counterfactual payment allocation (Section 3.e)

This exercise is interesting, but needs more justification and description.

- **Normative criterion.** Equalizing *proportional* welfare gains is one of many possible criteria. Alternatives include:
  - contributions proportional to gains;
  - Shapley-value allocations based on each country's marginal contribution to the network;
  - a participation constraint that no country loses.

  At least discuss these. A minimal "no-loser" allocation would be particularly policy-relevant.
- **Scope of payers.** The allocation is over "all BRI countries," which apparently includes the ~30 non-core economies that currently pay nothing. This should be stated explicitly, as it changes the political-economy interpretation.
- **Possible artifact.** As noted in §3.1, the need for large transfers to Azerbaijan and Tajikistan suggests the exercise compensates for portfolio and imbalance effects rather than infrastructure costs.
- **Results presentation.** Figure 13 is not legible in the manuscript as provided. Present results in a table: baseline share, counterfactual share, and percentage of GDP.

### 3.8 Interpretation of "GDP"

Footnote 19 defines GDP as factor payments deflated by the CPI, which equals the real wage. This is real income, not GDP in the national-accounts sense. For instance, it excludes the investment expenditure itself. The terminology should be clarified, perhaps as "real factor income."

The paper also repeatedly describes averages as maxima, which misrepresents the results (see §4).

---

## 4. Internal Inconsistencies and Reporting Issues

### Number of BRI countries
- 55 participating countries (p. 3).
- 53 (p. 6).
- "The 71 economies highlighted in Figure 1" (p. 13).
- About 53 BRI economies, 22 of them core, in Table B1.
- Table 4 includes economies not in the model.

Please harmonize.

### "Up to" vs. averages
The abstract and p. 5 state GDP increases "by up to 3.4 percent" for participants and "up to 2.9 percent" for the world. Figure 4, Panel A shows 3.35 and 2.87 as GDP-weighted *averages*, while country-level gains reach 13.19% (Lao PDR). The same applies to "welfare by up to 2.81 percent."

### Median vs. mean
- On p. 22 the "median impact" is 1.59 for BRI and 2.99 for core countries, but Figure 3 displays 1.46 and 2.14.
- The text then says "the average increase is around 1.46 percent."
- On p. 24 the median for non-BRI rises "from 0.98 to 2.27," figures not shown in Figures 3–4.

Please reconcile and state which statistic each figure reports.

### Number of countries with losses
"Three countries" have welfare losses on p. 5 and in the abstract framing. The text and Table C2 show two in the upper bound. Tajikistan's lower-bound "loss" is −0.04%, which is effectively zero and should be described as such.

### Interpretation of Figure 10, Panel C
On p. 31 a near-zero correlation (R² = 0.006) is described as "slightly negative ... countries that invest more are expected to have lower welfare gains." With 22 observations and R² ≈ 0, no relationship should be inferred. More generally, the bivariate regressions in Figures 6 and 10:
- mix countries and regional aggregates;
- do not state whether they are weighted;
- use "95% C.I." without explaining the inference.

They are descriptive and should be presented as such.

### Equation references
The text refers to "equations (16) to (21)" (p. 20) and "equations (18) and (19)" (p. 32), which do not exist. The appendix equations are numbered A1–A6.

### Unclear equation elements
- Eq. (A4) introduces τ^C_n, which is never defined.
- Eq. (A5) appears garbled ("w_n L_n ^ w_n L_n").
- Â^j_i appears in (13)–(14) and (A2)–(A3). Please state that Â = 1 in all counterfactuals.

### Notation
- **Index ordering.** κ^j_ni is defined as costs "for imports from country n into country i" (p. 9), while π^j_ni is n's expenditure share on goods from i (eq. 9). The index ordering should be consistent.
- **Dual use of G_n.** G_n denotes both infrastructure spending (eq. 7, p. 14) and the welfare gain (p. 20).
- **Sign of the welfare gain.** It is defined as I/P − I′/P′, which is the wrong sign.
- **Other inconsistencies:**
  - Footnote 10 writes θ^j_n although θ is assumed common across countries.
  - Eq. (5) uses A_i inside an (n, j) expression.
  - Eq. (6) has a stray subscript.
  - C vs. c and "country i" in the utility function (p. 6).
  - "Sector j and country k" (p. 8).
  - A sentence fragment on p. 11: "Financed through domestic taxation."

### Additive specification of trade costs
Eq. (7) combines (1 + t) additively with transport and time costs, multiplied by d̃. Clarify how κ̂ is computed under this specification. In particular, holding the other components fixed, a given time saving yields a smaller proportional reduction for high-tariff pairs. This has implications for the complementarity discussion.

### Figure legibility
Figures 3, 4, 6, 7, 9–13 contain axis labels and category labels that are garbled or overlapping in the version provided. In Figure 3, Panel A, the four reported numbers (1.08, 1.46, 2.14, 2.23) do not map clearly to the three listed groups. Several figures (7, 9, 11, 13) cannot be evaluated from the manuscript as provided. Tabulating key numbers would help.

### Table 5
Clarify:
- whether entries are percentage changes in real flows;
- how regional aggregates are formed;
- why intra-SSA and some flows decline.

---

## 5. Relationship to the Literature

The paper positions itself relative to three literatures: Caliendo–Parro-type trade policy analysis, transport-infrastructure economics, and BRI studies. The positioning is broadly appropriate. To sharpen the contribution:

- **Spatial infrastructure models.** Engage more directly with Allen and Arkolakis (2017) and Fajgelbaum and Schaal (2017), which endogenize routing and, in the latter case, congestion. Explain what is lost by computing routes outside the equilibrium.
- **Novelty of the financing extension.** Adding lump-sum tax financing is a modest modeling extension. The paper's contribution is primarily quantitative and should be framed that way. The claim that the model "highlights the trade impact ... through cross-border input-output linkages" is inherited from Caliendo and Parro (2015).
- **Comparison with the BRI CGE work.** The comparison with Maliszewska and van der Mensbrugghe (2019) in footnote 7 is useful. Making it quantitative, e.g., by running the model at their level of regional aggregation, would directly test the claim that disaggregation drives the larger gains.

---

## 6. Strengths Worth Preserving

- **Policy relevance.** The paper tackles an important and timely question.
- **Realistic spillovers.** It uses network-based shipping-time changes, so that third countries benefit from transit improvements. This is a natural fit for the BRI's systemic nature.
- **Cost accounting.** It makes an explicit attempt to bring project costs into a general equilibrium welfare calculation, which most BRI quantification exercises lack.
- **Distributional message.** The core insight, that costs and benefits of network infrastructure are misaligned across countries, is valuable and potentially robust, even if the specific country rankings change after addressing §3.1.
- **Transparency.** Country-level results are reported in full (Tables C1–C2).

---

## 7. Recommendation

The paper addresses an important question with a reasonable framework. Its central quantitative and distributional conclusions, however, are not yet supported. Before the results can be relied upon, the authors need to:

1. Reconcile the welfare–GDP gaps with the reported cost figures and provide a full welfare decomposition (§3.1).
2. Clarify model closure for the tax revenue (§3.2).
3. Provide decompositions and benchmarks establishing the plausibility of the large aggregate gains (§3.3).
4. Conduct sensitivity analysis on the trade-cost and cost inputs, including the interest rate and depreciation (§3.4–3.5).
5. Test, rather than assert, complementarity between infrastructure and reforms (§3.6).

I would be glad to see a revised version that addresses these points.