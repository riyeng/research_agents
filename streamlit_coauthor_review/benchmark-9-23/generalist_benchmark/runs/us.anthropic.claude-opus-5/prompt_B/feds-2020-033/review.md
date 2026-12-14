# Referee Report

**Manuscript:** "Health Insurance and Hospital Supply: Evidence from 1950s Coal Country" (FEDS 2020-033)
**Authors:** Theodore F. Figinski and Erin Troland

---

## 1. Summary of the Paper

The paper asks whether health insurance and health care *supply* (hospitals) are complements — i.e., whether subsidizing insurance in an area with thin provider capacity leaves gains on the table that a complementary supply-side intervention can realize. The setting is the United Mine Workers of America (UMWA) Welfare and Retirement Fund's two sequential interventions in Appalachia: (i) a free, first-dollar hospital insurance program for union miners and dependents beginning June 1950 (notably including full obstetric coverage, then rare), and (ii) the construction of ten "Miners' Memorial" hospitals that opened in late 1955–1956, sited in counties with high concentrations of insured miners.

The empirical design is two separate county-level difference-in-differences regressions on a panel of the 399 ARC-defined Appalachian counties, 1946–1965:

- Equation (1), 1946–1955: post-1950 indicator × 1950 county mining employment / population 14+ ("Mining EPop share"), as a continuous proxy for insurance exposure.
- Equation (2), 1951–1965: post-1956 indicator × indicator for a UMWA hospital county.

Outcomes come from county-level Vital Statistics (Bailey et al. 2016) and the AHA Annual Survey: hospital birth share, admissions/1,000, infant mortality/1,000 births, overall mortality/1,000, beds/1,000, and hospital FTEs/1,000.

Main findings: the insurance raised the hospital birth share (≈3% at the mean county; ≈15–23% in the top ventile of mining intensity) and lowered infant mortality (≈2% at the mean), with no detectable supply response in beds. After the union hospitals opened, beds in hospital counties rose ~83% and FTEs more than doubled, with an implied crowd-out rate of ~0.30 — well below the ~0.70 that Chung, Gaynor, and Richards-Shubik (2017) report for Hill-Burton. No statistically detectable incremental effects on utilization or mortality from the hospitals.

---

## 2. Overall Assessment

This is an interesting, well-motivated paper built on an unusually clean historical laboratory. The core idea — that the U.S. has essentially never run demand-side and supply-side health interventions jointly, so we know little about complementarity — is a genuinely useful framing, and the UMWA episode is close to ideal for addressing it because the insurance *preceded* the hospitals by five years in the same places. The historical narrative (Section I) is careful and well-sourced, and the authors are commendably transparent about what they cannot identify (footnote 8, Section II.2(a)).

That said, in its current form the paper does not deliver on the headline claim about complementarity, and I have substantial concerns about (a) the identification of the hospital effect, (b) the interpretation of the bed/FTE results, (c) the crowd-out comparison to Hill-Burton, and (d) internal consistency of reported numbers. My recommendation for a general-interest or good field journal would be **major revision**, with the caveat that the central inferential problem in Section III.2 may not be fully fixable and may require the authors to reframe the paper's contribution more modestly.

---

## 3. Importance and Originality of the Question

**Strengths.** The question is important and policy-relevant. The complementarity of insurance and provider capacity is exactly the issue at stake in rural Medicaid expansions, rural hospital closures, and provider-shortage designations. The framing in the introduction (pp. 2–3) is crisp and the appeal to the 36 Medicaid expansion states is apt.

**Concerns.**

1. The paper's *theoretical* framing of "complementarity" is loose. In Section II.2(c) the authors describe the insurance as a demand shift and the hospitals as a supply shift, and then infer complementarity from the fact that beds rose a lot when the hospitals opened. But an outward shift of supply raises equilibrium quantity in *any* market; it does not establish that insurance and hospitals are complements in any economically meaningful sense (e.g., that ∂²Q/∂(insurance)∂(hospital) > 0, or that the welfare gain from hospitals is larger where insurance coverage is higher). The paper's own footnote 8 concedes that the interaction term in a triple-difference is not identified. But the conclusion (p. 27) nonetheless asserts "Our findings suggest a role for complementary effects of hospitals in areas with a large insured population." That inference is not supported by the design. At minimum, the authors need to state precisely what object they claim to estimate and what parameter would be needed to establish complementarity.

2. Relatedly, the finding that "beds increased when ten new hospitals were built" is close to mechanical. The interesting object is the *crowd-out* rate (Figure 7), and the paper should be reorganized to make that the centerpiece of the hospital analysis rather than the level effect on beds.

---

## 4. Relation to the Literature

The paper positions itself against Bailey and Goodman-Bacon (2015), Finkelstein (2007), Goodman-Bacon (2018), Currie and Gruber (1996), and Chung, Gaynor and Richards-Shubik (2017). The three stated contributions (p. 3) are reasonable, though contribution (3) — finer geographic variation in the eligibility proxy — is oversold. Finkelstein (2007) and Goodman-Bacon (2018) use coarse geography because that is where the *insurance eligibility* data exist; the authors here substitute a proxy (mining employment share) that has its own, arguably larger, measurement problems (see §7 below). "Reduces measurement error" is an assertion, not a demonstration.

Missing or underused literature:

- The hospital-industry entry/exit and crowd-out literature beyond Chung et al. (e.g., work on certificate-of-need, hospital entry, and public-vs-private provision) would help frame the 0.30 crowd-out number.
- The literature on the transition to hospital childbirth (Thomasson and Treber 2007 is cited but not engaged quantitatively) is directly relevant to interpreting a rising hospital birth share in a period when that share was rising everywhere.
- The paper cites work on developing-country insurance expansions (Chemin 2017; Triyana 2016; Wagstaff et al. 2007) only in a brief paragraph on p. 21–22 that reads as an afterthought. Either integrate this properly or cut it.
- Boyd, Konrad, and Seipp (1982) appears in the reference list but I do not see it used in the text; the same may be true of several other references (Austin, Glaeser and Summers 2018; Bernal, Carpio and Klein 2017; Fossett et al. 1992; Leibowitz 1990; Sommers et al.; Taubman et al.; Zavodny and Bitler 2010; Ziliak 2019). Please prune.

---

## 5. Validity of the Conceptual Argument

Section II.2(c) is the weakest conceptual section. Some specific problems:

- The framework treats "hospital care" as a single homogeneous good with one price. But the insurance was first-dollar for the insured and unchanged for everyone else; the relevant object is a heterogeneous-price market. Predicting that the *equilibrium* quantity rises is fine, but the discussion of "shift to the right in the demand curve" and consequent supply response is too casual to generate testable predictions with sign restrictions.
- The claim that β₂ ≈ 0 corresponds to "full crowd-out" (p. 17) conflates two objects. β₂ ≈ 0 for *total beds* would mean full crowd-out of existing capacity by the new UMWA beds. But the paper never reports what fraction of new UMWA beds is implied by β₂ = 1.609 (Table 4, col. 5) — i.e., the reader cannot compute crowd-out from the main table. Figure 7 does this, but the two are not reconciled.
- The prediction that β₂ < 0 for mortality "if the new hospitals were better at preventing deaths" (p. 17) ignores the possibility that the union hospitals substituted for existing hospitals of comparable quality for infant care. Given that beds roughly doubled but infant mortality did not fall further, some discussion of the production function for infant survival (technology vs. capacity) would be more informative than the current appeal to unmeasured outcomes like "mobility."

---

## 6. Data and Measurement

**Strengths.** The data assembly is a real contribution: county-year Vital Statistics, the digitized AHA Annual Surveys 1948–1975 (via Finkelstein and Gaynor), and the Hill-Burton project registry (via Williams). Assembling these for all 399 Appalachian counties is valuable, and the Hill-Burton controls are a genuine strength.

**Concerns.**

1. **The insurance exposure measure.** Mining employment/population 14+ in 1950 is a proxy for the *share of the population* with UMWA insurance, but it omits dependents, which is the bulk of the insured population. The paper acknowledges non-union miners (footnote 28) but not the dependent-ratio issue. If the ratio of dependents to miners varies systematically across counties (plausibly with age structure and coal-camp vs. town settlement patterns), the proxy is misspecified in a way that is not classical measurement error, and the scaling of the coefficients (β₁ × 0.03) has no clear structural interpretation. Please either (i) construct a dependents-inclusive measure from the 1950 census, or (ii) be explicit that β₁ is a reduced-form dose-response on mining intensity, not on insurance coverage, and drop the "going from 0% to 100% insured" language.

2. **Endogeneity of the 1950 exposure measure.** 1950 mining employment is measured *after* the insurance began (June 1950) and after the 1949 "false start." More importantly, coal employment was collapsing over the sample period due to mechanization. A county's 1950 mining share is strongly predictive of its subsequent employment and income trajectory, which is a direct threat to parallel trends independent of insurance. Using 1940 mining share as an alternative (and as an instrument-like robustness check) would be informative.

3. **The AHA survey.** No 1954 survey; the authors interpolate (footnote 21). Fine, but please show results dropping 1954 rather than interpolating, since interpolation across the insurance-to-hospital transition could mechanically smooth the bed series. Also, AHA is a voluntary survey; non-response and coverage of small proprietary hospitals (which footnote 15 tells us were prevalent in coal counties) is a first-order concern for measuring crowd-out. If the AHA undercounts small for-profit hospitals, the "net" bed increase in Figure 7 is biased *up* (crowd-out biased down), precisely working in favor of the paper's headline comparison to Hill-Burton. This needs to be addressed directly.

4. **Internal inconsistencies in reported numbers.** These are numerous enough to be worrying:
 - Abstract/Introduction (p. 4) says hospital birth rates rose "23 percent" for counties at/above the 95th percentile; p. 19 says "15 percent or more (10 percentage points)." Which is it?
 - Introduction (p. 4) says the infant mortality reduction is "around 25 percent of the overall gap" between Appalachia and the rest of the U.S.; the Conclusion (p. 27) says "around 30 percent."
 - Conclusion (p. 27): "The program reduced infant mortality by 0.02 per 1,000 births." The text on p. 20 gives 0.66 per 1,000. 0.02 appears to be the *hospital birth share* effect, mistakenly inserted.
 - p. 19: "The coefficient of 65.56 from column (2) indicates that for the average Appalachian county, the insurance induces an increase of around 2 additional admissions per thousand," with footnote 39 stating the calculation multiplies 0.03 by "the estimated coefficient (61.09)." 61.09 does not appear in Table 3.
 - Also on p. 19, 65.56 × 0.03 ≈ 1.97, i.e., ~3.7% of 53.15, which the text rounds to "around 4 percent" — acceptable, but the footnote arithmetic must be fixed.
 - Table 3 reports the 1948 mean mining share as 0.031 while Table 2 reports 0.0276 for 1948 (and a maximum of 0.298 vs. 0.282 in Table 1). Please reconcile; the Table 2 note says the "Decade" measure is used.
 - Table 2 note says N = 399 for all variables except admissions; Table A.2 and A.4 are labeled "Sample Period 1956-1965" but report 5,985 and 4,320 observations, consistent with 1951–1965. Fix the titles.
 - Table 4 col. (5)/(6) ordering (Beds, FTEs) is reversed relative to Table A.2/A.4 (FTEs, Beds) and relative to the column descriptions in the A.2 note. This makes the appendix tables hard to read.

These are fixable, but in aggregate they undermine confidence. A careful pass is essential.

5. The "Doctors(MDs)/1000" row in Table 1 has only 1,197 observations and never appears in the analysis. Physician supply is arguably the most interesting margin here, given that the UMWA explicitly recruited salaried physicians. If the data support even a coarse decadal analysis, it belongs in the paper; if not, drop the row.

---

## 7. Empirical Strategy, Identification, and Inference

### 7.1 The insurance effect (β₁)

This is the more credible half of the paper. Event-study Figure 4(a) (left) looks reasonably flat pre-1950 with a level shift thereafter, which is the right evidence to show. Three issues:

- **Pre-period length.** The hospital-birth and mortality regressions have only 1946–1949 (four years, one of which is the contaminated 1949) as a pre-period; admissions and beds have only 1948–1949. With one or two clean pre-periods, the parallel-trends evidence for admissions and beds (Figure 4(b), Figure 6(a) left) is essentially uninformative. The authors acknowledge this for admissions (p. 20) but should be far more emphatic, and should not present the admissions result as "suggestive evidence" of an insurance effect without stronger support.

- **Secular convergence in hospital birth shares.** Between 1948 and 1965 the hospital birth share rose from 0.61 to 0.82 on average in these counties, and nationally the share was approaching 100%. Counties starting from a lower base (which are disproportionately the high-mining counties) would mechanically show larger increases under any common convergence process. A useful test: is the interaction of the post-1950 indicator with the *1948 level* of the hospital birth share (or with 1948 beds/1,000) absorbing the mining-share effect? Similarly, a nonlinear (e.g., logit-transformed) outcome, or controlling for post × baseline-outcome, would help. Absent this, I am not persuaded that β₁ on hospital births is not partly a mean-reversion/convergence artifact.

- **Inference.** Standard errors are clustered at the county level (p. 15) with 399 clusters — fine. But the identifying variation for the insurance effect is essentially the cross-county distribution of a single, persistent, spatially clustered variable interacted with time. Spatial correlation across adjacent coal counties is likely substantial. Please report state-clustered standard errors (13 states, so use a small-cluster correction or wild bootstrap) and/or a Conley-type spatial correction. This matters most for the hospital regressions (§7.2).

- The WLS/OLS choice is defended with a Breusch-Pagan test and the claim that WLS has smaller SEs (footnote 34). Following Solon–Haider–Wooldridge, smaller SEs under WLS are not by themselves a reason to prefer WLS if OLS and WLS point estimates differ materially (which would indicate misspecification). Please report OLS estimates in the paper, not "available upon request." Also note that weighting by population when the outcome is a population-denominated rate has a particular interpretation; the choice to weight infant mortality by births and admissions by population should be stated as a choice about the estimand (population-weighted ATT vs. county-average ATT), not just a precision matter.

### 7.2 The hospital effect (β₂) — the main problem

The identification of β₂ is, in my judgment, not established, for three reasons.

**(a) Ten treated counties.** The treated group is 10 of 399 counties, all in Central Appalachia, all with high mining shares, all treated in the same year. With 10 treated clusters, conventional cluster-robust inference is badly over-optimistic. The statistically significant results in Table 4 (beds, FTEs, infant mortality, hospital births) cannot be taken at face value. At minimum:
- Report randomization/permutation inference: re-assign "hospital county" status to random sets of 10 counties (ideally within the high-mining-share stratum) and compare the actual estimate to the placebo distribution.
- Report wild cluster bootstrap p-values.
- Report a synthetic-control or matched-difference-in-differences estimate where each treated county is matched on 1946–1955 outcome paths and mining intensity.

For beds and FTEs the effects are so large that inference is unlikely to overturn them — but that is precisely because those results are near-mechanical. For infant mortality (Table 4 col. 3, −5.63, s.e. 1.95) and hospital births (col. 1, 0.066, s.e. 0.020), which the authors variously describe as significant and as unreliable, proper inference is essential.

**(b) The pre-period for the hospital DD is the post-period for the insurance DD.** The authors deserve credit for confronting this squarely (pp. 15–16) and for proposing the right diagnostic: if the insurance effect is a level shift, the hospital DD's parallel-trends assumption may survive. But by the authors' own reading of Figure 5(a) (left), the infant mortality effect of the insurance was *growing* over 1950–1955, so parallel trends for the hospital effect on infant mortality is violated (stated explicitly on p. 20 and again on p. 24). Likewise Figure 6(a) (left) shows "a steady and growing increase in beds in high insurance counties before the hospitals opened" (p. 22). The paper's defense — that these pre-trends are "noisy and much smaller in magnitude" (p. 22) — is not a satisfying resolution; it is a claim about magnitudes that should be quantified (e.g., by extrapolating the fitted 1951–1955 trend into 1956–1965 and reporting the residual effect).

The natural fix, which the authors do not pursue, is to **compare treated counties to a control group of counties with similar mining intensity but no UMWA hospital**. Figure 2 explicitly notes that such counties exist ("there still exist some counties without UMWA hospitals where the amount of mining employment was similar"). This comparison would hold the insurance dose roughly fixed and isolate the hospital effect. Even if it is underpowered, showing it is far more convincing than the current all-399-county comparison. A nearest-neighbor matched sample, or restricting to counties above (say) the 80th percentile of mining share, should be the primary specification for equation (2).

**(c) Hospital siting endogeneity.** The union sited hospitals in "various population centers in Central Appalachia" (p. 9). Population centers differ from the average Appalachian county in growth trajectories, urbanization, and — crucially — the trajectory of pre-existing hospital capacity. County fixed effects do not address differential trends. The paper should show, at a minimum, balance/pre-trend tables for treated vs. control counties on population, income, urban share, physicians, and beds over 1946–1955.

### 7.3 The Hill-Burton crowd-out comparison

This comparison (p. 23–24, Figure 7) is the paper's most novel quantitative claim, and it is the one most in need of strengthening.

- The two estimates are produced from different samples (Appalachia vs. nation), different periods, different treatment definitions (union beds actually opened vs. Hill-Burton project approval dates, with a two-year construction assumption), and different specifications. The paper asserts the difference is "statistically higher" (footnote 12) but no test is reported. Comparing point estimates across papers without a common sample and a formal test is not adequate. Ideally, the authors would estimate the Hill-Burton crowd-out rate *in their own Appalachian sample with their own specification*, so that the comparison is apples-to-apples. They already have the Hill-Burton registry and the AHA data, so this seems feasible and would considerably strengthen the paper.
- Figure 7 reports event-time coefficients, and the 0.30 crowd-out figure is read off 1959. The choice of 1959 is defended as "conservative," but Figure 7 should be accompanied by a table of coefficients and standard errors so readers can see how sensitive 0.70 is to the year chosen.
- Substantively, the paper attributes the crowd-out difference to complementarity with insurance, but immediately lists two other differences (p. 23): the UMWA recruited high-quality salaried physicians, and Hill-Burton targeted *underserved* areas (which would tend to be places with *less* existing capacity to crowd out — arguably pushing Hill-Burton crowd-out *down*, not up). The union hospitals were also large, state-of-the-art, and free at point of use for a substantial insured population. Any of these could generate lower crowd-out without any insurance–hospital complementarity. The identification of complementarity from this comparison is weak; the authors should present it as suggestive and discuss alternatives symmetrically.

### 7.4 The household-level calculation (Appendix A, Table 3 col. 6)

The back-of-envelope household-level effect is an interesting addition but rests on a long chain of assumptions (one birth per household, one miner per household, county-average household birth rate, a 2.7 p.p. adjustment from a 1% census sample using white males 16–59, the assumption that the 1950 mining household indicator proxies persistent treatment). The resulting 3 p.p. estimate has a reported s.e. of 0.016 — significant only at 10% — and the assumption-driven uncertainty surely dominates the sampling uncertainty. I would either (i) demote this to a robustness discussion with explicit sensitivity to the 2.7 p.p. adjustment and the one-birth assumption, or (ii) strengthen it using microdata on births by mother's/father's occupation if any exist. The appendix's mathematical typesetting is also garbled in the current PDF and must be fixed.

---

## 8. Do the Results Support the Conclusions?

Partially.

**Supported:** (i) the insurance raised the hospital birth share in high-mining counties, subject to the convergence concern in §7.1; (ii) the union hospitals produced a large, persistent net increase in beds and hospital employment in the ten hospital counties, with net bed gains well short of one-for-one crowd-out.

**Not supported as stated:**

1. "Our results suggest that hospitals can complement health insurance in underserved areas" (abstract). As argued above, the design cannot identify a complementarity. The evidence is consistent with: a supply-side intervention adds capacity in places with thin capacity. Whether insurance was necessary for that is not tested.

2. "Once the union hospitals opened, however, the insurance and the hospitals together substantially increased the net amount of hospital beds and health care employees" (abstract). This is essentially a statement that building ten hospitals increased beds. The informative content is the *crowd-out* rate, which should be foregrounded.

3. The infant mortality results for the *hospital* intervention (Table 4 col. 3) are reported as significant in the table and then disclaimed in the text (p. 24) and in the conclusion. This inconsistency should be resolved: either present them with a clear statement that they are not identified, or move them out of the main table.

4. The claim that the insurance effect on infant mortality equals "25 percent" (p. 4) / "30 percent" (p. 27) of the Appalachia–U.S. gap is fragile. From Table 2, the 1948 Appalachian county-average infant mortality is 36.38 and the national rate is 34 (p. 8), a gap of ~2.4. A 0.66 reduction is ~27% of 2.4 — but this compares a county-*unweighted* Appalachian mean to a *population-weighted* national rate, which is not a valid comparison. Please compute both on a consistent basis. As currently constructed, the "25–30% of the gap" statistic is not meaningful, and it is prominent in the abstract-level narrative.

5. The statement (p. 21) that "our results do suggest that the programs in Appalachia generally had high take up" does not follow from anything estimated. Take-up is not measured.

---

## 9. Robustness, Alternative Explanations, External Validity

**What is done well.** State-by-year trends (Tables A.1, A.2), excluding TVA counties (A.3, A.4), Hill-Burton controls, the coal-wage series (Figure 8), the Great Migration discussion, and ending the sample in 1965. The wage-trend check is a nice touch. The discussion of TVA's likely attenuating direction is sensible.

**Gaps and concerns.**

1. **Table A.2 is a red flag, not a footnote.** With state-year trends, the hospital-birth effect of the union hospitals goes from 0.066*** to −0.0015 (a sign flip) and the infant mortality effect shrinks from −5.63*** to −3.75*. The authors dismiss this with "these results do not hold up to state-year trends" (p. 24) and, in §III.3, claim state-year trends have "little effect on the qualitative discussion." That is not accurate for Table A.2 columns (1) and (3). Please discuss frankly. Conversely, note that in Table A.1 the *admissions* coefficient for the insurance rises from 65.56* to 100.3*** and in Table A.3 to 91.78*** — a 50% swing — which also deserves comment.

2. **Coal employment decline.** The single most important omitted alternative explanation is the secular collapse of coal employment (mechanization) after 1950, which hit exactly the high-mining counties. This drove out-migration, changed population denominators, and changed the composition of remaining residents. Since population appears both as a control and in the denominators of most outcomes, this is potentially serious. Please (i) show effects on county population and births directly, (ii) show results with count outcomes and population offsets rather than ratios, and (iii) discuss whether selective out-migration of young families could generate the observed hospital-birth and infant-mortality patterns.

3. **The 1960–1962 benefit cuts** are described (footnote 22) as affecting ~20% of beneficiaries, concentrated in Central Appalachia — i.e., in the treated counties. This is an unusually informative natural experiment that would help validate the insurance effect (does the hospital birth share dip where benefits were cut?). At present it is used only to justify the sample end date. The authors say results are robust to ending in 1959 ("available upon request"); please show this, and consider exploiting the cuts as a falsification/dose test.

4. **Overall mortality.** The paper argues on p. 21 that infant deaths are ~9% of total deaths so some effect should appear; but the estimate (−0.369, s.e. 0.651) is far too imprecise to say anything. Please report the implied confidence interval in the units of the predicted mechanical effect (0.09 × 0.66 ≈ 0.06 per 1,000), which would make clear that the test has essentially no power. The current phrasing ("we cannot rule out large negative or positive effects") is right but the accompanying reasoning is not.

5. **External validity.** The setting is a 1950s union program with first-dollar coverage, centralized purchasing, salaried physicians, and vertically integrated hospitals. Extrapolation to modern Medicaid expansion is a stretch and should be qualified. The relevant modern analogue is arguably something like an integrated public provider (VA, IHS) rather than Medicaid plus private hospitals.

6. **Quality vs. quantity.** The UMWA's own stated motivation was *quality*, not just capacity (pp. 8–9). The paper measures beds and FTEs — pure quantity. Given that pre-existing coal-county hospitals are described as low-quality proprietary facilities, a plausible story is that the union hospitals replaced low-quality with high-quality capacity, which would predict exactly what the paper finds (big net bed increases, limited crowd-out of *measured* beds) *without* insurance complementarity. If AHA data contain any quality proxies (accreditation, presence of an X-ray unit or laboratory, ownership type, occupancy rates, average length of stay), analyzing them would considerably sharpen the interpretation.

---

## 10. Clarity, Organization, and Presentation

The paper is readable and the historical sections are a pleasure. But the presentation needs significant work.

1. **Mathematical typesetting.** Equations (1), (2), (3), (3′), and the entirety of Appendix A are severely garbled in the submitted PDF — variable subscripts are interleaved with text, and the β̂₂ / γ̂₂ discussion in Section II.2(a) is nearly unreadable. This must be fixed before the paper can be properly evaluated by readers.

2. **Tables.** Tables 3 and 4 report only the coefficient of interest. Please report: the number of treated clusters, R², control coefficients (at least in an appendix), and — critically — the p-values from alternative inference procedures. Table 4's column ordering should match the appendix tables. Table titles in A.2 and A.4 misstate the sample period.

3. **Figures.** The event-study figures (4–7) are central but are described only in notes; the authors should report the underlying coefficient tables. In Figure 4–6 notes, the omitted-year statement is confusing and internally inconsistent ("omitting 1948 in the right graph and 1955 in the left graph") — this appears to have left/right reversed relative to the text (p. 18 says 1948 is normalized for the insurance event study, which is the *left* panel). Figure 6's note is garbled ("omitting 1948 in the right graph and 1955 in the left graph for the hospital beds per 1,000, and omitting 1955"). Figure 8's axes/units should be labeled in the caption.

4. **Consistency of reported magnitudes.** See §6.4. Every effect-size statement in the abstract, introduction, results, and conclusion should be recomputed from the tables and made consistent.

5. **Redundancy.** Sections II.2(b) and II.2(c) restate the identification and prediction discussion at length; the conclusion repeats the results section nearly verbatim. The paper could be tightened by several pages.

6. **Section III.1(c)** claims "in section III.1.a, we find that the insurance program increased hospital births and overall hospital admissions, even though many eligible people lived far from a quality hospital." The "even though" clause is speculation; distance is never measured (footnote 11 explains why). Please soften.

7. Typos: "Finkelstien" and "Bacon-Goodman" / "Goodman-Bacon" used interchangeably (footnote 4, p. 13, p. 21); "Do Health Crae Providers" in references; "Tennesee"; "Poplicy"; "Understandign"; "Oregan"; "Itacha"; "Instituite"; "morality" for "mortality" in several table notes; two consecutive periods on p. 20; "which positive but statistically insignificant" (p. 24).

8. The manuscript metadata lists the title as "Unknown" and the author order differs between the cover page and the paper. Cosmetic, but please fix.

---

## 11. Summary of Principal Recommendations

**Essential:**

1. Re-estimate equation (2) using a comparison group of high-mining-share, non-hospital counties (matched or stratified), and present this as the primary specification.
2. Provide valid inference for the 10-treated-cluster design: permutation/randomization inference, wild cluster bootstrap, and ideally synthetic control.
3. Quantify, rather than assert, the magnitude of the pre-trend contamination in equation (2) — e.g., by de-trending using fitted 1951–1955 slopes.
4. Address secular convergence in the hospital birth share (post × baseline-outcome interactions; transformed outcomes).
5. Estimate the Hill-Burton crowd-out rate in the authors' own sample and specification, and provide a formal test of the difference with the UMWA estimate.
6. Reconcile all reported effect sizes across the abstract, introduction, results, and conclusion; correct the infant-mortality figure in the conclusion; fix footnote 39.
7. Fix all mathematical typesetting and the appendix derivation.
8. Reframe the "complementarity" claims to match what is identified, and be explicit about the parameter that would be required.

**Strongly recommended:**

9. Address the coal-employment decline and out-migration as a confound; show effects on population and births; report count-with-offset specifications.
10. Discuss Table A.2 columns (1) and (3) honestly in the text.
11. Exploit the 1960–1962 benefit cuts as a validation exercise.
12. Add a dependents-inclusive insurance exposure measure, or reframe β₁ as a mining-intensity dose-response.
13. Investigate hospital quality/ownership margins in the AHA data.
14. Report OLS alongside WLS; report state-clustered and spatially robust standard errors.
15. Tighten the manuscript, prune uncited references, and correct typos.

---

## 12. Closing

The underlying research question is genuinely important, the historical setting is exceptionally well suited to it, and the data assembly is a real asset. My concerns are about the credibility of the second half of the design and the mapping from estimates to the paper's central claim about complementarity. I would be glad to see a revision. If the matched high-mining-share comparison and the within-sample Hill-Burton crowd-out estimate can be delivered, and the "complementarity" framing disciplined, this could become a valuable paper. If they cannot, the paper is still publishable as a careful study of a demand-side insurance expansion in an underserved 1950s rural market — but the framing and title would need to change accordingly.