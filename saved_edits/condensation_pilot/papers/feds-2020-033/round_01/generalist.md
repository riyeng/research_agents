**Overall assessment**

The paper asks whether hospital supply complements health insurance in an underserved area. As far as I know, this is the first quantitative causal analysis of the United Mine Workers of America (UMWA) Welfare and Retirement Fund's medical program. The sequencing of insurance (1950) and ten hospitals (1955–56) in Appalachia is potentially valuable. The 399-county data assembly is substantial and the historical narrative well documented.

The insurance results on hospital births and infant mortality are potentially an important historical contribution. However, the headline complementarity claim is not identified, and inference for the hospital program is not credible as currently implemented.

**Principal requests**

In order of priority, I recommend the following.

1. **Inference.** County-clustered standard errors are unreliable with only ten treated counties. Report randomization inference (reassign hospital status to ten counties drawn from comparable high-mining counties) or wild cluster bootstrap p-values.

2. **Controls and spillovers.** The 389 controls include many counties with no mining. Hospital counties were high-insurance population centers and may be on differential trajectories inherited from the insurance shock. I recommend restricting controls to high-mining counties, matching on pre-period levels and trends, and using synthetic DiD for each hospital county.

   These regional hospitals served coal camps across county lines. Out-of-county patients inflate admissions per resident. Partly treated neighbors bias utilization and health effects toward zero. Displacement may go undetected in neighboring counties, so 0.30 is likely a lower bound on crowd-out. Exclude contiguous neighbors, estimate effects on neighbors separately and re-estimate crowd-out over a wider area. Clarify whether births and infant deaths are by residence or occurrence.

3. **Complementarity.** β₂ estimates the effect of a hospital in a high-insurance county. How that effect differs in a low-insurance county is never estimated. The crowd-out comparison with Hill-Burton (0.30 versus roughly 0.70) is cross-study. The insurer may steer beneficiaries to its own facilities. Footnote 12 says “statistically higher” but shows no test. Report and compare the 1959 confidence interval from Figure 7.

   The authors could estimate Hill-Burton crowd-out regressions within their Appalachian sample, interacting Hill-Burton beds with 1950 mining share or a post-1950 indicator. Do new beds displace fewer existing beds where more people are insured? Absent such evidence, I recommend reframing the contribution around the two programs themselves.

   Net bed growth alone cannot establish unmet demand. An 83% bed increase without corresponding admission increases implies a sharp fall in occupancy. The hospital-birth effect vanishes with state-year trends. Excess capacity or patient shifts could explain the pattern. Report occupancy and patient days if AHA data allow. Low crowd-out without utilization or health gains is not obviously a favorable outcome.

   Report 1956–59 separately. The 1960 and 1962 eligibility cuts removed about 20% of beneficiaries, mixing full and reduced insurance in β₂.

4. **Insurance identification.** With AHA data starting in 1948 and 1949 partially treated, admissions and beds have effectively no testable pre-period. Drop 1949 or code it separately. The 1947 pre-trend and growing infant mortality effects could reflect a differential secular trend. National wages miss local coal decline and possible changes in maternal composition through selective migration. Examine population or coal employment trends, recognizing possible endogeneity. Interact baseline characteristics including hospital birth share with year effects to address convergence. Mining share is concentrated near zero. Show binned dose responses and drop the highest-exposure counties as a check.

   The companion paper finds insurance reduced fertility. Conditioning on fertility and post × births or weighting by births is problematic. Population and Hill-Burton approvals may also respond to the programs. Start with county and year fixed effects alone, add controls sequentially and report unweighted results.

5. **Audit all numbers.** Page 24 reverses the direction of the crowd-out comparison relative to footnote 12. Reconcile infant mortality reductions of 0.02 versus 0.66 per 1,000 births and hospital admissions gains of 18 versus 10.52 per 1,000.

   Recheck Table 3, column (6). If the insured-household effect were 0.03 and about 9% of births were to insured households, the average-county effect should be roughly 0.003. Column (1) implies about 0.02 (0.66 × 0.031). Unless reconciled, I would drop the calculation or relegate it to an appendix with caveats.

I would recommend **major revision**.
