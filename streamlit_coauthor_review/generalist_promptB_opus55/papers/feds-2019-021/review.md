# Referee Report

**Manuscript:** "Do Greasy Wheels Curb Inequality?" by Cynthia L. Doniger (FEDS 2019-021)

---

## 1. Summary of the Paper

The paper asks whether the cyclicality of the *allocative* wage, and its response to monetary policy, differs across educational attainment, and what such differences imply for inequality and welfare.

**Measurement.** Following Kudlyak (2014) and Basu and House (2016), the author:
- estimates the user cost of labor (UCL) from NLSY79 male wage histories, separately for three education groups (<HS, HS/some college, ≥BA);
- uses Mincer regressions with individual fixed effects and a full set of hiring-date × current-date dummies (eq. 4.1).

**Main empirical findings.**
1. The UCL is strongly procyclical for college graduates and statistically indistinguishable from acyclical for high school dropouts (Table 3). This pattern survives Hagedorn–Manovskii match-quality controls (Table 4).
2. The cross-group difference reflects mainly differences in the cyclical sensitivity of wage–tenure profiles, not separation rates (Table 6).
3. In Jordà local projections on Romer–Romer/Coibion shocks:
   - contractionary shocks lower the college UCL substantially but leave dropouts' wages roughly unchanged (Figure 1);
   - CPS employment falls for dropouts but not for college graduates (Figure 2).

**Model and welfare.** These facts are embedded in an NK-style setting with Cobb-Douglas production over two labor varieties. Because factor shares are constant, the model implies that:
- earnings and consumption elasticities are identical across varieties;
- the aggregate is equivalent to a representative agent with a share-weighted wage elasticity.

A Galí–Gertler–López-Salido (GGL, 2007) style calculation then finds:
- aggregate welfare costs of fluctuations about 16% above the "output-gap-equivalent" representative agent;
- dropouts bearing roughly 16 times the welfare cost of college graduates (Table 7).

**Policy conclusions.** The paper concludes that monetary easing reduces employment inequality but raises wage inequality, and that a Taylor rule should weight the unemployment gap of the less educated.

---

## 2. Overall Assessment

**Strengths.** The question is important and timely. Taking the allocative-wage debate (Kudlyak; Basu–House) to the heterogeneous-agent dimension is a natural and potentially valuable step. The core empirical idea is clean and policy-relevant:
- the representative-agent UCL may mask a group with rigid allocative wages;
- that masking would reopen the door to wage rigidity as an amplification mechanism.

The paper is also commendably transparent about some fragilities, for instance the sensitivity of employment results to the Volcker period.

**Weaknesses.** In its current form, the paper does not yet support its headline conclusions:
- there are apparent sign and units inconsistencies in key tables and figures;
- statistical evidence for *differences* across groups is weak and untested;
- the time-series dimension available from a single NLSY cohort is very thin (29 annual observations, biennial wage data after 1994);
- the monetary-policy employment result is not robust, by the author's own account;
- the welfare exercise is largely a mechanical restatement of differential employment volatility and does not engage with the wage-rigidity mechanism it is meant to quantify;
- the model's central implication (equal earnings elasticities across groups) is never confronted with the data;
- the policy conclusion about Taylor-rule weights is asserted rather than derived.

I recommend a **major revision**. Detailed comments follow.

---

## 3. Major Comments

### 3.1 Sign inconsistency in the cyclicality regressions (Tables 3, 4, 6, A3)

The dependent variable is log(wage measure). The cyclical indicators are detrended log real GDP and the detrended unemployment rate.
- **Expected signs.** Procyclicality requires a *positive* coefficient on the GDP gap and a *negative* coefficient on the unemployment gap.
- **Reported signs.** In every table, coefficients on log real GDP are *negative* (e.g., −3.02 for college UCL in Table 3; −7.13 in Table A3).
- **Implication.** Taken at face value, the GDP panels say the college UCL is *countercyclical*, which contradicts both the unemployment panels and the text ("increasingly procyclical as educational attainment increases," p. 12).

This could be a sign convention, e.g., the GDP gap entered as trend minus actual, or a coding error. Either way, it must be resolved and documented before the central fact can be accepted. If it is an error, re-check whether the same error has propagated elsewhere, such as the detrending used in the LP controls.

### 3.2 Inference: absence of evidence is not evidence of acyclicality, and cross-group differences are not tested

The headline claim is that dropouts' allocative wages exhibit "no statistically discernible cyclical pattern" while college graduates' are "highly procyclical." Several problems arise.

- **Imprecise dropout estimates.** The dropout UCL coefficient on unemployment is −0.06 with s.e. 1.86 (Table 3). The 95% interval is roughly [−3.7, 3.6], which overlaps substantially with the HS/SC estimate and arguably with the college estimate (−9.31, s.e. 4.68).
- **Marginal college significance.** The college UCL coefficients are significant only at the 10% level in most specifications (Tables 3, 4, 6).
- **No formal test of the core claim.** The paper's claim is about *heterogeneity*. The author should report formal tests of equality of coefficients across groups, e.g., stacking the three series with interactions, or bootstrapping the difference.
- **Generated regressors.** The UCL series are themselves estimated from first-stage regressions with hundreds of τ × t dummies. Second-stage standard errors with 29 observations ignore this first-stage error, which is likely large for the smallest group (<HS, ~10,500 person-year observations spread over many τ × t cells). A bootstrap over individuals that re-estimates eq. (4.1) and the UCL in each replication would address this.
- **Serial correlation.** It is unclear whether the 29-observation regressions account for serial correlation in residuals. UCL series built from overlapping seven-year strips will be mechanically autocorrelated.

### 3.3 Time dimension and construction of the UCL series from a single NLSY cohort

Several aspects of measurement need much more documentation and probably sensitivity analysis.

- **Biennial survey after 1994.** The NLSY is biennial after 1994. Hourly pay is reported for jobs at interview dates, yet Table 3 has 29 *annual* observations (1978–2006). How are χ_{τ,t} identified for off-survey years? Is there interpolation? How are hiring cohorts after ~2000 handled, given that seven-year strips extend beyond the wage data used?
- **Cohort aging confounds education with business cycles.** Respondents were 14–21 in 1979, so most college graduates enter the labor market after the 1980–82 recessions. Early hiring cohorts in the college sample are therefore thin and atypical. The groups thus identify their cyclical sensitivity off *different* cycles and life-cycle stages. This is a serious confound for the cross-group comparison. At a minimum:
  - report the number of new hires by year × group;
  - re-estimate on a common window in which all groups are well represented, e.g., hires from 1985 onward.
- **Separation rates.** These are taken from Table 2 (0.38, 0.29, 0.24), but Section 4.1 reports 0.38, 0.31, and 0.25. Please reconcile.
- **Experience inputs.** Initial experience values are given as "11.29, 13.28, and 12.33 years for less than high school, high school, some college, and college or more", which is three numbers for four categories.
- **Truncation.** Footnote 11 notes that truncation at seven years attenuates differences. Robustness to a longer truncation, where data allow, would be informative.
- **Educational upgrading.** Appendix A.2 shows that 5.2% of workers attained a college degree on the job in 1979–88. This is not negligible precisely in the period where the college sample is thinnest. The alternative-split robustness checks are "available upon request" (p. 31); they should be reported.
- **Sample restriction.** Restricting to males follows the literature but limits the inequality interpretation, and is inconsistent with the CPS employment series. Are the CPS series for both sexes aged 25+? See 3.5.

### 3.4 What drives heterogeneity? The paper's own decomposition contradicts its motivating narrative

The introduction (pp. 2–3) and the durable-goods analogy (p. 5) build the story around *durability*: lower separation rates expose more educated workers to the expected wage wedge (EWW).

- **Table 6 shows separation rates matter little.** Holding separation rates constant barely changes the coefficients (college: −2.88 vs. −2.36; −7.84 vs. −6.58). The action is in the differential cyclical sensitivity of wage–tenure profiles. Section 4.4 acknowledges this, but the introduction ("this result stems from differential exposure to the EWW and is amplified by differential sensitivity…") and the conclusion still lean on durability. The narrative should be realigned with the evidence.
- **Unexplained Table 6 result.** In the unemployment panel, holding wage–tenure effects constant makes the dropout UCL significantly procyclical (−3.48, s.e. 1.18). This deserves discussion. It suggests that dropouts' wage–tenure profiles are *countercyclically* sensitive, which would be a substantive finding in its own right.
- **Counterfactual underspecified.** The counterfactual "constant cyclical sensitivity of wage–tenure profiles across education" should be defined precisely: which group's χ strips are imposed, and how.
- **Overstated claims about prior work.** The claim that Kudlyak (2014) and Basu–House (2016) "obtain spurious results" (p. 14) is too strong. A pooled UCL is a well-defined aggregate object; heterogeneity beneath it does not make it spurious. The second argument, that pooled χ coefficients are "biased toward the χ experienced by the educated," should be demonstrated quantitatively. For example, construct the pooled UCL from group-specific UCLs with employment weights and compare it with the directly estimated pooled UCL.
- **Table 5.** It does not clearly support the statement that the tenure return is absorbed "for the most educated." The proportional decline is larger for HS/SC (0.029 → 0.014) than for college (0.018 → 0.010). The note refers to an "unemployment rate" not shown in the table. It is also unclear whether "Spell FE" refers to the start-date dummies.

### 3.5 Monetary policy evidence (Section 5)

**Units and magnitudes.**
- Figure 1 has a vertical axis from −0.3 to 0.2. If the outcome is log UCL, a response of −0.1 is roughly a 10% decline, not "10 basis points" (p. 17).
- Similarly, an employment response of −0.0075 on a rate expressed as a fraction is 0.75 percentage points, not "three-fourths of a basis point" (p. 19).
- Please clarify the units. A 10% fall in the college allocative wage after a 100 bp shock is very large relative to aggregate wage responses in the literature, and its plausibility should be discussed.

**Degrees of freedom.** With roughly 28 annual UCL observations, biennial after 1994, an LP with horizons up to four years plus three years of lagged outcomes, lagged shocks, and contemporaneous and lagged unemployment leaves very few degrees of freedom. Several further points need attention:
- report the effective sample size at each horizon;
- explain how the meeting-frequency RR shocks are aggregated to annual frequency;
- address the reliability of Newey–West standard errors in such small samples; small-sample-robust alternatives or wild bootstrap bands would be more convincing;
- test whether the IRFs differ *across* groups. The figures show only group-specific 95% bands.

**Robustness of the employment result.** The employment result, half of the "important takeaway" in the abstract, is not robust:
- per footnotes 3 and 14 and Appendix A.5, employment responses vanish when 1979–82 is excluded or when shocks are estimated without pre-1979 data;
- under high-frequency identification (Gertler–Karadi) the employment response is wrong-signed, and the UCL response is insignificant.

The arguments for discounting the HFI results (citing Ramey, 2016) are reasonable. Even so, the abstract and introduction should not present "monetary policy easing reduces employment inequality" as a robust finding. The honest summary is that the UCL result appears more robust than the employment result, and the latter is identified largely from the Volcker disinflation. Excluding the Volcker period is also described inconsistently: the A.5 text says "(179-1982)", while the Figure A2 title says "1983-2007".

**Population mismatch.** UCL responses come from a single aging male cohort (NLSY79), while employment responses come from all CPS respondents aged 25+. The two halves of the "employment vs. wage margin" claim therefore refer to different populations. Ideally, show employment responses for the NLSY sample, or CPS employment for a matched birth cohort and sex.

**Inequality is not measured directly.** Statements about wage and employment inequality are inferred from group-level IRFs combined with steady-state gaps. The paper should construct explicit inequality measures and show their IRFs, e.g., log college/dropout UCL ratio, employment-rate ratio, and group earnings ratios.

**Missing direct test of the model.** The model's sharpest prediction (Section 6.2) is that *earnings* elasticities are identical across groups. The empirical results imply:
- for college graduates: a large UCL fall with no employment change;
- for dropouts: an employment fall with flat wages.

Whether these net out to equal earnings responses is an empirically testable implication, and it should be tested. If they do not, the Cobb-Douglas/constant-share structure on which the entire welfare analysis rests is rejected.

**Missing robustness results.** Appendix A.6 (time-varying separation and discount rates) presents Figure A5 without any discussion of results. The figure numbering is also confused: the text refers to "Figure A5" for HFI, while HFI is Figure A4.

### 3.6 The model (Section 6)

**Novelty of the analytical results.** The analytical results are largely direct consequences of Cobb-Douglas technology (constant factor shares), within-variety income pooling, proportional dividend distribution, and identical preferences. Given these assumptions:
- equal earnings and consumption elasticities follow immediately;
- equivalence to a share-weighted representative agent follows immediately.

This is fine as a benchmark, but the paper should be explicit that these are assumption-driven, not findings.

**The assumptions shut down channels central to the monetary policy–inequality debate.** These include heterogeneous MPCs, hand-to-mouth households, and unequal dividend and asset income. The paper should engage with the heterogeneous-agent New Keynesian literature on this point, in which differences in exposure and MPCs drive distributional effects of monetary policy. The conclusion acknowledges the tension with Coibion et al. (2017) but defers it entirely.

**Elasticity of substitution.** Cobb-Douglas imposes a unit elasticity of substitution between education groups. This is below the values usually used in the skill-premium literature. Under CES with σ > 1, factor shares would move with relative wages and the equal-earnings result would fail. The paper should show how results change under CES.

**Allocative vs. remitted wages.** This is a fundamental internal tension. In the model, W_{v,t} is the period wage that enters the household budget constraint, so it governs earnings and consumption. In the data, W_{v,t} is the UCL, which by construction differs from period-t remittances. The paper's own premise is that remitted wages are smoothed via implicit contracts.
- Section 6 states that the UCL is the allocative wage under accurate expectations and access to financial markets.
- The conclusion then states that equating allocative and remitted wages "runs contrary to" the paper's empirics.
- The welfare and consumption analysis therefore rests on an interpretation the paper itself rejects.

This needs a coherent treatment. For example, model the implicit contract explicitly (Rudanko, 2009, is cited), or show that results are invariant to the timing of remittances under the stated assumptions.

**Unproven welfare claims.** The claims that period utility is "lower and more volatile" for the rigid-wage variety and in aggregate "stem from straightforward applications of Jensen's inequality" (p. 24). These should be stated as propositions with proofs.

**Algebra and notation.** The factor-demand expressions (p. 21) should be checked, and footnote 21 contains an undefined "K_t u_t". It is also unclear how wage rigidity is modeled: Calvo wage setting by variety, or simply an exogenous elasticity? Without a structural wage-setting block, statements about Galí (2013)-style stabilization are heuristic.

**Alternative explanations of heterogeneity.** The alternative of heterogeneous labor supply elasticities (Section 6.5) is dismissed quickly. Other natural explanations for dropouts' rigid wages are not discussed:
- the minimum wage, which binds disproportionately for this group;
- differences in unionization;
- differences in occupational and industry composition, i.e., labor-demand heterogeneity rather than wage rigidity.

Each has different welfare and policy implications and should at least be discussed. Where possible, examine them empirically, e.g., by state minimum-wage exposure or industry.

### 3.7 Welfare quantification (Table 7, Appendices A.7–A.8)

**Mechanics of the calculation.** Because consumption is identical across varieties by assumption, all cross-group welfare differences in eq. (A.4) come from V[l̃_v], the variance of group employment. The ranking in Table 7 is therefore essentially a restatement of Table 1: dropouts' employment is more volatile. The "output-gap-equivalent representative agent" comparison is likewise a Jensen-type gap between the share-weighted variance and the variance of the share-weighted series.

Consequently:
- the welfare result does not depend on wage rigidity, on the UCL estimates, or on monetary policy;
- it uses unconditional employment volatility from all shocks;
- it is not evidence that "heterogeneity in wage rigidity" causes the excess welfare loss, as the abstract and conclusion suggest.

The paper should either reframe the result or connect it to the wage-rigidity mechanism, e.g., via a calibrated model in which rigidity differences generate the volatility differences.

**Specific issues.**
- **Sample period.** Table 7 covers 1976–2018, while footnote 8 says the analysis is restricted to pre-GFC data because the UCL is appropriate only absent financial frictions. Please reconcile.
- **Eq. (A.2)/(A.4) inconsistencies.**
  - The labor term in (A.2) uses (1−σ)/2, but (A.4) uses (1+φ)/2.
  - The sign conventions for welfare *cost* should be checked.
  - The calibration (1 − Φ) = exp(−0.5) should be justified for each variety, since steady-state wedges likely differ by group.
- **Units.** Footnote 22 compares baseline costs to a "0.07 benchmark of Lucas (1987)". The units (percent of consumption?) need to be stated, and the comparison checked.
- **Share calculation (Appendix A.8).** Shares (0.15, 0.64, 0.21) are computed from a single aging cohort using employment × UCL from 1986 onward. Several concerns follow:
  - this is not representative of the economy whose CPS employment volatilities are used;
  - multiplying head-counts by a present-value user cost is not a factor share in the usual sense;
  - CPS- or ACS-based wage-bill shares would be more standard;
  - the results' sensitivity to the shares should be shown, given that the 16% figure depends on them.
- **Table 7 layout.** Repeated "EIS = 5" labels in the representative-agent header row make the columns hard to read.

### 3.8 Policy conclusions

The claims that the welfare-maximizing Taylor rule "should place greater weight on the unemployment gap of the less-educated," and that "the skew in the weights should increase as heterogeneity increases" (pp. 5, 26), are not derived. No optimal-policy problem is solved.

With a single instrument, the paper's own evidence implies a trade-off: easing compresses employment gaps but widens wage gaps. The net welfare effect of reweighting the rule is therefore unclear. Either derive the optimal rule, or a simple welfare comparison across rules in a calibrated version of the model, or soften these statements considerably.

---

## 4. Minor Comments

**Numbers and tables.**
- **Table 1.** Columns are labeled "Employment Rate" but report unemployment rates (mean 6.61, etc.). The "volatility"/"Standard Deviation"/"Volatility" headers are confusing. Clarify which column is raw versus Hamilton-detrended. The same applies to Table A1.
- **Table 2 comparisons (p. 8).** "College educated workers enjoy tenures more than twice as long and job cycles more than three times as long as high school-educated workers." Relative to HS/SC, the ratios are 1.5 and 1.7; the stated ratios hold only relative to dropouts.
- **Table A3 significance stars.**
  - −7.13 (1.66) has t ≈ 4.3 but carries only "**".
  - −0.76 (0.41) has t ≈ 1.85 but no star.
  - Please re-check stars throughout.
- **Table 6 note.** Cites "Hamilton (2017)" while elsewhere it is Hamilton (2018).

**Data and definitions.**
- **Hamilton filter.** Specify the horizon and lag choices used for annual versus quarterly data.
- **Section 4.3 definition of M_c.** "Between the end of the most recent employment spell and the start date of the current job" does not appear to match Hagedorn–Manovskii's definition (cumulative tightness since the start of the employment cycle). Please clarify. Using completed-tenure tightness (M_j) also raises look-ahead concerns that deserve a sentence.
- **Mean M_c and M_j (p. 14).** The large differences across groups (28.7 vs. 99.1) presumably reflect different spell lengths. Discuss whether linear controls are adequate.
- **Notation.**
  - Equations (4.3)–(4.4) switch the roles of t and τ relative to (1.2) and (4.1).
  - Eq. (4.5) sums over d0 but indexes ω_d.
- **Romer–Romer regression (p. 16).** It is written with typographical errors ("ffb_m", "p̃i"). Reconcile the stated baseline sample (1979–2006) with the shock sample (1969–2008).
- **Table A4.** Lists "Project completed or job ended" in both columns. Clarify the eight-week rule interaction with voluntary quits.

**Framing and references.**
- **Title.** The "greasy wheels" metaphor is never defined. If it refers to the "grease the wheels" argument for inflation under downward nominal rigidity, make the link explicit. Otherwise reconsider the title.
- **Fixed-effects details.** Clarify whether wages are weighted, and how individual fixed effects interact with education-group splitting when a worker changes groups.
- **Garbled reference.** The Lucas (1987) reference is garbled.

**Typos and wording.**
- "a New Keynesian that framework includes" (abstract)
- "Too see this," "selection affects," "imbedded"
- "cyclically" for "cyclicality" (multiple)
- "Mach quality," "intimal survey," "Tinburgen," "Volker," "wrong singed," "agreation," "procycical," "one-forth," "three-forths," "survey survey"
- "Coibion et al. (2012)" in figure notes vs. "Coibion (2012)" in text

---

## 5. Recommendation

The paper addresses an important question with a creative extension of the UCL methodology. If it holds up, the finding that the least-educated workers have rigid allocative wages would be valuable. Before the paper can support its conclusions, the author needs to:

1. resolve the sign and units inconsistencies;
2. provide formal tests of cross-group differences with inference that accounts for first-stage estimation and the very short time series;
3. document UCL construction from the NLSY in detail and address cohort/cycle confounding across education groups;
4. align the narrative with Table 6, which shows wage–tenure sensitivity rather than durability as the driver;
5. qualify the monetary-policy employment result and test the model's equal-earnings implication directly;
6. reconcile the model's use of W_{v,t} with the allocative/remitted distinction;
7. reframe or substantially deepen the welfare and policy analysis so that it connects to the wage-rigidity mechanism rather than restating differential employment volatility.

**Recommendation: Major revision.**