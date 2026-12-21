# Referee Report

**Manuscript:** "Health Insurance and Hospital Supply: Evidence from 1950s Coal Country" (Figinski and Troland, FEDS 2020-033)

---

## 1. Summary

The paper asks whether hospital supply complements health insurance in an underserved area. It studies two interventions by the United Mine Workers of America (UMWA) in Appalachia:

1. **The insurance program (June 1950).** Comprehensive, zero-cost-sharing hospital insurance for union miners, retirees, and dependents. Notably, it covered obstetric care.
2. **The hospital program (December 1955–May 1956).** Ten Miners Memorial Hospitals, staffed by salaried physicians and built in counties with high concentrations of insured miners.

The empirical strategy is two separate difference-in-differences regressions on 399 Appalachian counties:

- **Insurance (Eq. 1, 1946–1955).** Uses continuous exposure: the 1950 mining employment share of the population 14+.
- **Hospitals (Eq. 2, 1951–1965).** Uses a binary indicator for a UMWA hospital county.

The main findings are as follows.

- **Insurance effects.** The insurance raised the hospital birth share (coefficient 0.66; about 2 pp, or 3%, at the mean exposure) and reduced infant mortality (−21.45; about 0.66 per 1,000 at the mean). There is weak evidence on admissions and no detectable effect on beds.
- **Hospital effects on capacity.** The hospitals raised beds per 1,000 by about 1.6 (≈83%) and FTEs per 1,000 by about 3.1.
- **Crowd-out.** The implied crowd-out rate is about 0.30, which the authors contrast with roughly 0.70 for Hill-Burton (Chung, Gaynor, and Richards-Shubik 2017).
- **Hospital effects on use and health.** There are no robust additional effects on utilization or mortality.

The authors conclude that hospitals complement insurance in underserved areas.

## 2. Overall Assessment

**Strengths**

- The setting is genuinely interesting and underexplored by economists. As far as I know, this is the first quantitative causal analysis of the UMWA Welfare and Retirement Fund's medical program.
- The sequencing of a demand-side shock followed by a supply-side shock in the same region is potentially valuable.
- The data assembly is substantial: Vital Statistics, the AHA annual surveys 1948–1965, the Hill-Burton project register, and the County and City Data Book.
- The historical narrative (Section I) is well documented and informative.

**Main concern**

In its current form, the paper's headline conclusion—that hospitals *complement* insurance—is not identified by the research design. Several pieces of evidence either do not support that interpretation or are in tension with it:

- the absence of utilization effects after the hospitals open;
- the possibility of cross-county spillovers;
- the reliance on a cross-study comparison with Hill-Burton.

**Other concerns**

- Inference with only ten treated counties is not addressed.
- The insurance design has thin pre-periods and plausible confounding from coal-county-specific trends and convergence.
- The manuscript contains numerous numerical inconsistencies between text, footnotes, tables, and conclusions. Some affect substantive claims, including the direction of the crowd-out comparison.

I believe the paper can make a useful contribution as a credible historical evaluation of the UMWA insurance and hospital programs. Reaching that point requires reframing the complementarity claim, substantially strengthening identification and inference, and carefully auditing all numbers.

## 3. Major Comments

### 3.1 The complementarity claim is not identified

The authors acknowledge (pp. 4 fn. 8, 14) that they cannot separate the "pure" hospital effect from the hospital × insurance interaction, because all ten hospitals are in high-insurance counties. They then interpret β₂ as "the complementary effect of building hospitals in areas where people have health insurance" (p. 14) and conclude that "hospitals can complement health insurance" (abstract, conclusion).

β₂ is the effect of *a hospital in a high-insurance county*. Complementarity is a statement about how that effect differs from the effect of a hospital in a low-insurance county. That contrast is never estimated.

The only evidence offered is the cross-study comparison with Chung, Gaynor, and Richards-Shubik (2017) (pp. 23–24). This comparison has several problems.

- **The programs differ along many dimensions besides the insured share.** The authors themselves note salaried top physicians, state-of-the-art facilities, and insurer ownership (p. 23). Others include hospital size and regional orientation, the decade, the market, the definition of treatment timing (opening date versus approval date plus an assumed two-year lag), and the sample (Appalachia versus the U.S.).
- **The UMWA hospitals were vertically integrated with the insurer.** Low crowd-out may reflect the insurer steering its beneficiaries to its own facilities. That is a different mechanism from insurance–supply complementarity in a market sense.
- **No formal statistical comparison is presented.** Footnote 12 says "statistically higher rate for Hill-Burton," but no test is shown. The confidence interval from Figure 7 for 1959 should be reported and compared explicitly.

**Suggestion.** The authors have the Hill-Burton project register for all Appalachian counties. They could estimate Chung et al.-style crowd-out regressions for Hill-Burton beds *within their own sample* and interact these with 1950 mining share or a post-1950 indicator. This would provide a within-region, within-period test of whether new beds displace fewer existing beds where more of the population is insured. It speaks directly to complementarity and avoids most cross-study confounds.

Absent such evidence, I recommend reframing the contribution around the effects of the two programs themselves, rather than complementarity in general.

### 3.2 Capacity effects without utilization effects are in tension with the "unmet demand" interpretation

The paper interprets the net bed increase as evidence that "existing private hospitals were not enough to meet demand" (p. 5; conclusion). This inference does not follow.

- A new 100+ bed hospital mechanically raises beds unless other hospitals close. Net bed growth measures supply, not unmet demand.
- If demand were unmet, admissions and births should rise. Yet the admissions effect is insignificant (Table 4, col. 2), and the hospital-birth effect vanishes with state-year trends (−0.0015 in Table A.2).
- An 83% increase in beds without corresponding admission increases implies a sharp fall in occupancy. This is more consistent with excess capacity, or with a shift of patients from other (possibly out-of-county) hospitals, than with complementarity.

The authors should report occupancy rates and patient days if the AHA data allow. They should also discuss the welfare interpretation: low crowd-out with no utilization or health gains is not obviously a favorable outcome.

### 3.3 Spillovers across county lines (SUTVA) and the unit of analysis

The Miners Memorial Hospitals were regional facilities serving coal camps across county lines. This matters for interpretation in several ways.

- **Admissions are attributed to the wrong population.** AHA admissions per 1,000 county residents in hospital counties will be inflated by out-of-county patients, so the denominator does not match the population served.
- **Control counties are partly treated.** Neighboring high-mining counties without hospitals—arguably the most natural controls—are partly treated. This biases β₂ toward zero for utilization and health outcomes.
- **Crowd-out may be missed.** Crowd-out may occur in *neighboring* counties, with patients and staff leaving private hospitals there. That would not appear in a within-county bed count, so the 0.30 figure is likely a lower bound on true crowd-out.

The authors should:

- show results excluding contiguous neighbors of hospital counties;
- estimate effects on neighbors separately (rings, or hospital-service-area aggregation);
- re-estimate crowd-out at a broader geographic level.

Footnote 11 dismisses distance measures because of poor roads. However, contiguity-based or road-network-based measures are still more informative than ignoring spillovers.

Relatedly, the paper should clarify whether Vital Statistics births and infant deaths are by place of *residence* or *occurrence*. This matters for both interventions, since hospital births may occur in a different county from the mother's residence.

### 3.4 Inference with ten treated clusters, and a skewed continuous treatment

Standard errors clustered at the county level are unreliable when only ten clusters are treated (Conley–Taber-type concerns). The authors should report one or more of the following:

- randomization or permutation inference (reassigning "hospital" status to ten counties drawn from comparable high-mining counties);
- wild cluster bootstrap p-values;
- Conley–Taber intervals.

A similar issue affects Eq. (1). Mining share has a mean of 0.031 and an SD of 0.053, and much of the mass is at or near zero (Figure 1). Identification therefore comes from a modest number of Central Appalachian counties. The paper should:

- show the distribution of the treatment;
- show binned or nonparametric dose–response estimates (e.g., terciles or quintiles of mining share interacted with post);
- report robustness to dropping the highest-exposure counties.

The paper should also address that two-way fixed-effects estimates with continuous treatments impose linearity and can weight heterogeneous effects in non-transparent ways. A binned specification would help.

### 3.5 Choice of control group for the hospital program

All 389 non-hospital counties serve as controls, including many with no mining, a different economic structure, and different health-care trajectories. Hospital counties were selected because they were high-insurance population centers (p. 9).

The authors note on p. 10 that some high-mining counties lacked hospitals. These counties are the natural comparison group. I recommend:

- restricting the control sample to high-mining counties (e.g., above the 75th or 90th percentile);
- matching on pre-period levels and trends;
- a synthetic control or synthetic DiD for each hospital county.

These approaches would also partially address the concern that hospital counties are on differential trajectories inherited from the insurance shock (pp. 15–16).

### 3.6 Identification of the insurance effect: thin pre-period and coal-specific confounders

**Pre-period length**

- The pre-period is 1946–1949, with 1948 as the reference year and 1949 described as a contaminated "false start."
- For admissions and beds (AHA data from 1948), there is effectively *no* testable pre-period. 1948 is the omitted year and 1949 is partially treated.
- The claim that there is "no evidence of pre-trends" for admissions (p. 20) therefore cannot be supported. The authors partly acknowledge this but should temper the language.

**Treatment of 1949**

- In Eq. (1), post₁ = 1 for 1950 onward, so 1949 enters the pre-period despite being partially treated.
- The authors should drop 1949, or code it separately, in the pooled DiD.
- 1950 is also only partially treated, since the program began in June.

**Pre-trends in infant mortality**

- The 1947 coefficient for infant mortality shows a pre-trend (p. 20).
- Infant mortality effects that grow steadily over time (Figure 5a) are also consistent with a differential secular trend rather than a level shift.

**Coal-specific confounders**

The 1950s were a period of severe contraction in Appalachian coal employment, with mechanization and out-migration (see the authors' own citations, e.g., Black, McKinnish and Sanders 2005). High-mining counties therefore likely experienced:

- large selective out-migration, with changing composition of mothers;
- declining actual insurance coverage relative to the 1950 baseline;
- local income shocks.

Figure 8 compares *national* coal and non-farm wages. It does not address county-level employment and income dynamics, which are the relevant confounders.

**Convergence**

Hospital birth rates were rising rapidly everywhere (0.61 in 1948 to about 0.80 by the early 1950s). Counties starting from low levels, which are disproportionately rural and mining, would mechanically gain more.

**Suggested robustness checks**

- Interact pre-period (1940 or 1948) baseline characteristics with year fixed effects. Candidates include the baseline hospital birth share, beds, rurality, median income, and percent nonwhite.
- Control for county-level population change or coal employment trends, recognizing these may be partly endogenous.
- Use a placebo exposure: mining share in non-coal mining, or a non-Appalachian comparison.
- Extend the sample to non-Appalachian coal fields (e.g., Illinois, Indiana, the West). These were also UMWA-covered and would add variation and a test of external validity.

**Measurement of exposure**

The paper should clarify whether the County and City Data Book "mining" category includes oil and gas extraction, metal mining, and quarrying. Workers in those industries were not UMWA coal members, so their inclusion introduces measurement error that may be correlated with outcomes. In addition, retirees and miners commuting across county lines are misallocated by a residence-based employment share.

### 3.7 Bad controls

Several controls are plausibly outcomes of the treatment:

- **Fertility rate and post × total births (Eq. 1).** The authors' own companion paper (Troland and Figinski 2019) finds the insurance reduced fertility, so these are post-treatment variables. Conditioning on them can bias β₁. In particular, the post × births interaction changes the estimand in non-obvious ways.
- **Population.** Population responds to migration, which may itself respond to coal shocks or the programs.
- **Hill-Burton beds and approvals.** These may respond to the UMWA programs. The paper notes on p. 7, fn. 17, that the UMWA actively blocked a Hill-Burton partnership in West Virginia.

Please report baseline specifications with only county and year fixed effects, then add controls sequentially. Also explain why the time-invariant "fraction of mining employment" appears as a control in the event-study notes (Figures 4–7), since it is absorbed by county fixed effects.

On weighting, Solon, Haider, and Wooldridge (2015) caution that WLS changes the estimand under heterogeneous effects. Weighting by births when births respond to treatment is a further concern. Unweighted results should be reported alongside.

### 3.8 Changes in treatment intensity during the hospital post-period

The hospital post-period (1956–1965) overlaps with the Fund's financial distress and the 1960 and 1962 eligibility cuts. According to p. 11, fn. 22, these removed about 20% of beneficiaries, mostly in Central Appalachia.

The reference list also includes a 1964 New York Times article on the hospitals' financial difficulties. My understanding is that the hospitals' ownership and operations changed in the early 1960s; the authors should document this from their sources.

These changes are relevant for two reasons:

1. The estimand of β₂ mixes "hospitals plus full insurance" with "hospitals plus reduced insurance."
2. The cuts offer potentially useful additional variation—a reverse insurance shock with hospitals in place—that could speak more directly to complementarity.

At minimum, results for 1956–1959 separately would be informative. The paper says results excluding years after 1959 are "available upon request" and should report them.

### 3.9 The household-level reinterpretation (Table 3, col. 6; Appendix A) appears internally inconsistent

The household-level calculation does not reconcile with the county-level estimates.

- Column (6) reports a coefficient of 0.0308 on a "household mining share" with mean 0.092. The text interprets this as a 3 pp increase in the probability of a hospital birth for an *insured household*.
- The average-county effect from column (1) is about 0.02 (0.66 × 0.031). If the household-level effect were 0.03 and about 9% of births were to insured households, the average-county effect should be roughly 0.003, an order of magnitude smaller.
- Conversely, rescaling column (1) by the ratio of exposure means (0.031/0.092) implies a household-level effect of about 0.22, not 0.03.

Additional discrepancies:

- The table notes define the column (6) regressor as "mining employment … divided by the total number of households." This differs from the Appendix A construction, which scales by birth rates plus 2.7 pp.
- Significance drops from *** to *, which is surprising for what should be a rescaling of the same variation.

The assumptions of one birth per household per year and one miner per household are strong. The 2.7 pp adjustment is also derived from white males 16–59 across all Appalachian *states*, not counties.

The authors should recheck this construction. Unless the calculation can be reconciled, I would drop it or relegate it to an appendix with caveats.

### 3.10 Mechanisms for infant mortality

The infant mortality result is one of the paper's most policy-relevant findings. More could be done to substantiate it.

- **Split by timing.** Separate neonatal and post-neonatal mortality. Hospital delivery should mainly affect neonatal deaths, while the antibiotics channel cited on p. 17 mainly affects post-neonatal deaths.
- **Maternal mortality.** Examine maternal mortality, if available.
- **Fertility composition.** Given the fertility effect in the companion paper, discuss compositional changes in who gives birth.
- **Scaling.** Report effects scaled to plausible ranges of exposure, not only at the mean and the 0-to-1 extrapolation.

## 4. Numerical Inconsistencies Requiring Correction

These must be fixed. Several affect stated conclusions.

| Item | Location | Problem |
|---|---|---|
| Crowd-out comparison | p. 24 vs. fn. 12 | Text says the UMWA crowd-out rate "is significantly **higher**" than Hill-Burton; fn. 12 and the conclusion say it is lower. |
| Infant mortality effect | Conclusion vs. p. 20 | Conclusion says "0.02 per 1,000 births"; p. 20 says 0.66 per 1,000 (≈2%). |
| Share of IMR gap closed | Intro vs. conclusion | Intro: "25 percent of the gap"; conclusion: "30 percent." With a 36 vs. 34 gap of about 2, 0.66 is about 33%. Please state the calculation. |
| High-exposure hospital birth effect | Intro vs. pp. 18–19 | Intro: "23 percent"; results: "15 percent or more (10 percentage points)." Please define the calculation. |
| Admissions coefficient | Table 3 vs. fn. 39 | Table 3: 65.56; fn. 39 uses 61.09. |
| Hospital admissions effect | p. 24 vs. Table 4 | Text: "18 additional admissions per 1,000"; Table 4: 10.52 (which is ≈15% of 71.75). |
| Table references | pp. 24 | Text cites "Table 4, row (3)"; Table 4 has one coefficient row. |
| Bed effect | Intro vs. p. 22 | Intro: "83 percent"; p. 22: "around 80 percent." |
| Table A.2 | Title vs. notes | Title says sample 1956–1965, notes say 1951–1965; column order (FTEs/Beds) differs from the notes; pre-means differ from Table 4 (1.686 vs. 2.07 for FTEs). |
| Table A.4 | Columns vs. notes | Same column-ordering inconsistency as A.2. |
| Table 3 notes | Column definitions | Describe hospital births as "per 1,000"; the variable is a fraction. |
| Table 1 | Variable label | "Adult Mortality" vs. "overall mortality" in the text. |
| Weighting description | p. 15 | Lists "hospital admissions per 1,000" twice and omits beds. |
| Figure notes | Figures 4–7 | Omitted years for left and right panels appear reversed (1948 vs. 1955). |
| Figure 6 notes | Weighting | Panel (a) is said to be weighted by births, inconsistent with the text. |

## 5. Minor Comments

1. **Misuse of "LATE" (p. 22).** There is no instrument. "Effect for treated counties" or ATT is more accurate.
2. **Footnote 29.** Says results are robust to "Goodman-Bacon's (2019) staggered difference-in-differences." The Goodman-Bacon decomposition is a diagnostic, not an alternative estimator; please clarify what was done. With essentially a single adoption date, staggered-timing concerns are minor anyway.
3. **War on Poverty timing (p. 10).** 1965 is described as "the first year of the War on Poverty programs." The Economic Opportunity Act dates to 1964, and Community Health Centers and other programs began shortly after. The Area Redevelopment Act (1961) and the Food Stamp pilots fall within the sample.
4. **Hill-Burton timing.** Hill-Burton beds are assigned to the approval year. Allowing a lag would be more consistent with the two-year construction assumption used in fn. 44.
5. **TVA analysis (p. 26).** The paper argues TVA counties serve as controls. Excluding them removes about 28% of observations. The paper should report how many high-mining counties are dropped and whether any hospital county is TVA.
6. **Comparison with Medicare (p. 20).** The scale argument (7.5% newly insured nationally) compares a national aggregate with a county-average effect. A more comparable metric is the effect per newly insured person.
7. **Citations.** "Bacon-Goodman (2018)" should be "Goodman-Bacon (2018)." A duplicate sentence about Medicare appears on p. 26. There are numerous typos in the references (e.g., "Oregan," "Itacha," "Morbility"), and Meyer (1961) is also cited as "Meyers."
8. **Development literature digression (pp. 21–22).** This passage breaks the flow and asserts "high take-up" without measuring take-up. Consider moving it to the conclusion or removing it.
9. **County real median household income.** Its mean roughly doubles between 1948 (Table 2) and the full sample (Table 1). Clarify how income is measured annually when it comes from the decennial census.
10. **Event-study reference period.** Normalizing to 1948 rather than 1949 is justified, but readers should be shown results with 1949 dropped.
11. **Data reporting.** Please provide a table listing the ten hospital counties, opening dates, bed counts, and baseline characteristics relative to high-mining non-hospital counties.
12. **Figure 7.** The crowd-out event study is not weighted, unlike the main specifications. Please state whether this is intentional.

## 6. Presentation

The paper is generally readable and the historical sections are a strength. However:

- The introduction overstates conclusions relative to the evidence. For example, it says the hospitals' effects suggest "existing private hospitals were not enough to meet demand" and that "hospitals can complement health insurance."
- Section II.2(c), the theoretical framework, is a verbal supply–demand discussion. It would benefit from clear testable predictions that distinguish complementarity from substitution, or from vertical integration and steering.
- The conclusion should align precisely with the estimates once the inconsistencies above are corrected.

## 7. Recommendation

The setting is valuable and the insurance results on hospital births and infant mortality are potentially an important historical contribution. However, the central complementarity claim is not identified, and inference for the hospital program is not credible with ten treated clusters as currently implemented. Spillovers, control-group choice, and post-treatment controls are unaddressed, and numerous numerical inconsistencies, including the direction of the key crowd-out comparison, undermine confidence in the results.

I would recommend **major revision**. Priorities, in order:

1. Credible inference: randomization inference or wild bootstrap.
2. A refined control group and a spillover analysis for the hospital program.
3. Within-sample evidence on complementarity, such as Hill-Burton crowd-out by insurance exposure, or reframing the paper's contribution.
4. Strengthened insurance identification: baseline-characteristic × year controls, dose–response, and the coal-decline confounder.
5. A complete audit of numerical results.