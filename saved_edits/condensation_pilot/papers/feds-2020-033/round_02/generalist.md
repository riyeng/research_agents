**Overall assessment**

The paper asks whether hospital supply complements health insurance in an underserved area. As far as I know, this is the first quantitative causal analysis of the United Mine Workers of America Welfare and Retirement Fund's medical program. The sequencing of insurance (1950) and ten hospitals (1955–56) in Appalachia is potentially valuable. The 399-county data assembly is substantial and the historical narrative well documented.

The insurance results on hospital births and infant mortality are potentially an important historical contribution. However, the headline complementarity claim is not identified, and current inference for the hospital program is not credible.

**Principal requests**

I list these in order of priority.

1. **Inference.** County-clustered standard errors are unreliable with only ten treated counties. Report randomization inference (reassign hospital status to ten counties drawn from comparable high-mining counties) or wild cluster bootstrap p-values.

2. **Controls and spillovers.** Many of the 389 controls have no mining. Hospital counties were high-insurance population centers and may be on differential trajectories inherited from the insurance shock. I recommend restricting controls to high-mining counties and matching on pre-period levels and trends.

   The Miners Memorial Hospitals were regional facilities serving coal camps across county lines. Neighboring high-mining counties without hospitals—arguably the most natural controls—are partly treated. This biases β₂ toward zero for utilization and health outcomes. Out-of-county patients inflate admissions per resident. Crowd-out in neighboring counties would not appear in a within-county bed count, so 0.30 is likely a lower bound on true crowd-out. Exclude contiguous neighbors, estimate effects on neighbors separately and re-estimate crowd-out over a wider area.

3. **Complementarity.** β₂ estimates the effect of a hospital in a high-insurance county. How that effect differs in a low-insurance county is never estimated. The crowd-out comparison with Hill-Burton (0.30 versus roughly 0.70) is cross-study. The insurer may steer beneficiaries to its own facilities. Footnote 12 says “statistically higher” but shows no test. Report and compare Figure 7’s 1959 confidence interval.

   The authors could estimate Hill-Burton crowd-out regressions within their Appalachian sample, interacting Hill-Burton beds with 1950 mining share or a post-1950 indicator. Do new beds displace fewer existing beds where more people are insured? Absent such evidence, I recommend reframing the contribution around the two programs themselves.

   If demand were unmet, admissions and births should rise. Yet the admissions effect is statistically insignificant (Table 4, col. 2), and the hospital-birth effect vanishes with state-year trends. An 83% increase in beds without corresponding admission increases implies a sharp fall in occupancy. This is more consistent with excess capacity or a shift of patients from other hospitals than with complementarity. Report occupancy and patient days if AHA data allow. Low crowd-out without utilization or health gains is not obviously a favorable outcome.

4. **Insurance identification.** With AHA data starting in 1948 and 1949 partially treated, admissions and beds have effectively no testable pre-period. Drop 1949 or code it separately. The 1947 pre-trend and growing infant mortality effects could reflect a differential secular trend. National wages miss local coal decline and possible changes in maternal composition through selective migration. Control for county-level population change or coal employment trends, recognizing these may be partly endogenous. Interact baseline characteristics including hospital birth share with year effects to address convergence. Mining share is concentrated near zero. Show binned dose responses and drop the highest-exposure counties as a check.

   The companion paper finds insurance reduced fertility. Conditioning on fertility and post × births or weighting by births is problematic. Start with county and year fixed effects alone, add controls sequentially and report unweighted results.

5. **Audit all numbers.** Page 24 reverses footnote 12’s crowd-out comparison. Reconcile infant mortality reductions of 0.02 versus 0.66 per 1,000 births and hospital admissions gains of 18 versus 10.52 per 1,000.

   Recheck Table 3, column (6). If insurance raised the probability of a hospital birth for an insured household by 0.03 and about 9% of births were to insured households, the average-county effect should be roughly 0.003. Column (1) implies about 0.02 (0.66 × 0.031). Unless reconciled, I would drop the calculation or relegate it to an appendix with caveats.

I would recommend **major revision**.
