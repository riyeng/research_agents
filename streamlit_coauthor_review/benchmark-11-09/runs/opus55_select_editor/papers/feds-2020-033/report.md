# exp-12 review: COMPLETE

Run: 20261107_022604_ec9f3ed2ad
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

This is a distinctive historical study with a new linked county panel and credible core facts. The UMWA insurance raised hospital births, and the ten union hospitals produced large, robust net increases in beds and staff. The headline claim that hospitals 'complement' insurance and filled unmet demand is not identified. The authors concede the design lacks a hospitals-without-insurance counterfactual, and the utilization and mortality outcomes that would test the claim are null or fragile. The hospital-phase design also does not net out insurance-driven trends in the same high-mining counties. The Hill-Burton crowd-out comparison is untested and confounded, and there are several post-treatment control choices and numerical inconsistencies. All three reviewers judge the repair as substantial but feasible within the existing data, mainly through reframing and added robustness and inference work. Empirical novelty is medium; methodological and policy novelty are low as framed; theoretical novelty is low to none; insight is medium. Recommendation: resubmit.

## Rationale

Scope of the evidence. The supplied manuscript text ends partway through Section II. The abstract, introduction, historical context, data description, equations (1)-(2) and footnotes 1-29 can be checked directly. Table-level figures (Tables 3, 4, A.1-A.4), the conclusion's numbers and Figure 7 are known only from reviewer citations. Those citations are mutually consistent across three independent reviewers, but they are reported here as ledger evidence, not verified text.

Strongest credible contribution. All three reviewers agree on the core contribution. The paper supplies what it presents as the first causal evaluation of the UMWA insurance (1950) and hospital (1955-56) programs, using a 399-county Appalachian panel for 1946-65 that links Vital Statistics, AHA and Hill-Burton records. Two findings stand out:
- Insurance-phase increases in hospital births. Infant-mortality reductions are also plausible but less secure.
- Large net increases in beds (about +1.6 per 1,000) and FTEs (about +3 per 1,000) in the ten union-hospital counties. These have t-statistics near 6 and are reported as stable under state-year trends and TVA exclusion.

The sequencing of the two programs and the authors' explicit level-shift reasoning (footnote 7) are genuine strengths. The authors are candid about limits: footnote 8 says a triple difference is infeasible, and footnote 13 says the hospitals may have had little additional health impact.

Soundness: the central interpretive claim.
- Non-identification of complementarity (I000001, I000010, I000019). The abstract concludes that 'hospitals can complement health insurance', and the introduction says new capacity shows 'existing private hospitals were not enough to meet demand'. Footnote 8 concedes that the pure hospital effect cannot be separated from the combined effect in already-insured counties. beta2 is therefore the effect of hospitals where insurance is high, not a complementarity parameter. Building a hospital adds beds and staff almost mechanically.
- The outcomes that could reveal complementarity or unmet demand are null, imprecise or specification-sensitive: births, admissions and mortality (I000005, I000029).
- These issues were never rebutted in debate. The originators maintained them at confidence 7-7.8. All three POST assessments treat them as the main reason the headline must be narrowed.

Soundness: the crowd-out comparison (I000007, I000020, narrowed I000011). The contrast between 0.30 UMWA crowd-out and 0.70 Hill-Burton crowd-out is the main supporting evidence for the complementarity reading. It is weak for several reasons:
- It is cross-study, uses a single post-opening year, and is not tabulated.
- The Hill-Burton timing is assumed, and no formal test of the difference is reported. Footnote 12's 'statistically higher' is asserted without a reported test.
- The two programs differ in baseline scarcity, ownership and physician payment.
- The Data_Scientist narrowed I000011 at POST after noting that Figure 7 plots confidence bands, so 'no uncertainty shown' overstated the omission. That narrowed version was not debated.

Soundness: hospital-phase identification (I000002, I000009, I000021).
- The hospital pre-period (1951-55) is the insurance post-period, in the highest-mining counties.
- The reviewers cite the paper's own text: insurance effects on infant mortality grow over time, and beds show a pre-1956 rise in high-mining counties.
- No mining-share-by-year control and no high-mining non-hospital comparison is used. The paper notes that such comparison counties exist.
- The Econometrician's back-of-envelope calculation (A000002) suggests the contamination could be as large as the hospital mortality coefficients. That reviewer labelled the calculation illustrative.
- Debate moderated the concern for beds and FTEs because their event-study pre-trends are flat and the estimates are stable. I000021 was narrowed accordingly. The concern remains material for births, admissions and mortality, which are the outcomes the policy reading rests on.

Soundness: inference and robustness interpretation (I000003, I000012, I000030). Debate argument A000003 successfully narrowed the inference concerns. Ten treated clusters threaten the marginal results (mortality t about 2.9, births t about 3.3), not beds and FTEs. A000004 and A000009 established an implicit but unstated rule for which hospital-phase results the paper trusts. I000030 adds that movement under state-year trends is neither proof of bias nor proof of a null.

Soundness: secondary threats. These are moderate, and their direction is often unknown:
- Mining share proxies coal-sector decline and bundles other Fund benefits. The wage check uses national series only (I000004, I000014, I000023).
- Post-treatment controls and weights: fertility, population and post-by-births (I000006, I000013).
- Hill-Burton controls dated by approval that may absorb part of the supply response (I000026, I000027).
- An imprecise short-window supply-response null is used to motivate public construction (I000024).
- Facility-location numerators are divided by resident denominators, alongside undocumented AHA construction and post-1956-only bed missingness (I000028, I000018 narrowed at POST).
- The household-level estimate does not reconcile with the county estimate (I000016). The Econometrician's question about whether the samples and weights match (A000010) is unanswered.
- Policy extrapolation to Medicaid omits cost, financing and sustainability, even though the paper notes benefit cuts from 1960 in footnote 22 (I000022).

Soundness: internal inconsistencies (I000008, I000017, I000025). Three reviewers independently flagged discrepancies in headline numbers: 0.02 versus 0.66 per 1,000; 23% versus 15%; 25% versus 30%; 18 versus 10.52; 61.09 versus 65.56; and transposed column labels. The introduction's 23% and 25% figures are visible in the supplied text. These are local fixes but matter for credibility.

Late and untested concerns. I000031 was raised at POST by the Data_Scientist and was never debated. It notes that Tables 1 and 2 report different moments for a supposedly fixed 1950 mining share. This may be a labelling issue, but it is easily checked and should be clarified. The POST-narrowed versions of I000011, I000018 and I000021 likewise had no debate exposure.

Debate availability. Both debate rounds returned OK for all three personas. The absence of Policymaker arguments in round 2 reflects a successful empty response, not a missing call. Silence on any issue is not treated as confirmation.

Novelty.
- Empirical: MEDIUM. All reviewers agree, citing a new linked panel and new causal facts on an unevaluated program.
- Methodological: LOW. The design is standard TWFE DiD. The level-shift observation is useful but unresolved.
- Policy: LOW as currently framed, because the operative message is not identified. A narrowed net-capacity and crowd-out message would have bounded value.
- Theoretical: the reviewers split between NONE and LOW. Section II.2(c) is a verbal sketch that only signs coefficients. That disagreement is preserved here.

Insight: MEDIUM, consistent across reviewers. The demand-then-supply sequencing and the union's own surprise at the missing private response are illuminating. The step from beds to complementarity and unmet demand is under-argued, and the paper does not confront its own utilization numbers.

Repair scope. All three reviewers assessed level 2: substantial work within the current data and design. A genuine complementarity test would require new variation, but the reviewers judge that reframing, not rebuilding, is the appropriate response. That keeps this the same paper.

Verdict. The central empirical facts appear credible. The headline interpretation does not hold as stated, and several identification and robustness analyses are missing. Repair is feasible without becoming a different paper. RESUBMIT is consistent with all three independent POST judgments.

## Author letter

Dear authors,

Thank you for a careful and historically rich study. The reviewers valued three things in particular:
- The 399-county Appalachian panel linking Vital Statistics, AHA and Hill-Burton data.
- The natural sequencing of the 1950 insurance and the 1955-56 hospitals.
- Your candour about limits, including footnote 8 on the infeasibility of a triple difference and footnote 13 on possibly limited health effects of the hospitals.

Two findings appear credible and are new as far as the manuscript documents: the insurance-phase increase in hospital births, and the large, stable net increases in beds and FTEs in the union-hospital counties. We invite a resubmission that builds the paper around these findings.

The main concern is the headline interpretation. The abstract states that 'hospitals can complement health insurance'. The introduction infers from the bed gains that 'existing private hospitals were not enough to meet demand'. As footnote 8 acknowledges, your design estimates the effect of hospitals in already highly insured counties. It cannot compare that with hospitals in uninsured places, so complementarity is not identified. New hospitals add beds and staff almost by construction. The outcomes that would reveal complementarity or unmet demand (admissions, hospital births, infant mortality) are imprecise, null, or sensitive to state-year trends. Reviewers also note that the implied admissions per added bed appear low relative to baseline throughput. That pattern is at least as consistent with underused or substituted capacity as with unmet demand. Please reframe the abstract, introduction and conclusion around net capacity and limited within-county crowd-out. Alternatively, supply evidence that directly tests utilization of the new capacity, with confidence bounds.

The second concern is the hospital-phase identification. The hospital pre-period is the insurance post-period, and the hospital counties are in the high-mining tail. Your own discussion indicates that the insurance effects on infant mortality grow over time. Please do the following:
- Add mining-share-by-year (or trend) controls and/or a comparison group of high-mining counties without union hospitals.
- Report formal pre-trend tests or parallel-trend sensitivity bounds.
- Test whether the Table 4 and Table A.2 estimates differ, rather than relying on movement in point estimates.
- Given only ten treated counties, add few-cluster-appropriate inference (wild cluster bootstrap or randomization inference) and unweighted estimates. These matter most for the borderline birth and mortality results.

The third concern is the UMWA versus Hill-Burton crowd-out comparison (0.30 versus 0.70). Please tabulate the Figure 7 estimates with units, standard errors and gross UMWA beds per 1,000, and reconcile them with Table 4. Then either test the difference on a like-for-like basis or present it as descriptive. Discuss the alternative explanations: baseline scarcity, ownership, salaried physicians and recruitment. Please also clarify the 'statistically higher' and 'significantly higher' language.

Additional requests:
- Show results without the fertility, population and post-by-births controls, and without the Hill-Burton controls. Use pre-determined weights.
- Strengthen the insurance-phase identification with county-level evidence on coal-sector decline and migration. Discuss the bundling of pensions and disability benefits.
- Qualify the inference from the imprecise insurance-phase bed estimate to private supply inelasticity.
- Reconcile the county-level and household-level insurance estimates, and report the column 6 sample and weights.
- Document how AHA hospital records were aggregated to counties, the intercensal denominators, zero versus missing handling, the 1954 interpolation, and the missingness pattern by treatment.
- Address cross-county patient flows, given that per-resident outcomes are measured where the hospitals are located.
- Clarify which mining-share variable is the treatment and which enters as a control. Tables 1 and 2 appear to report different moments for it.
- Discuss cost, financing, the post-1960 benefit cuts, and external validity before drawing lessons for Medicaid.

Finally, please correct the internal numerical inconsistencies reviewers identified: 0.02 versus 0.66 per 1,000; 23% versus 15%; 25% versus 30%; 18 versus 10.52; 61.09 versus 65.56; and transposed column labels in Tables A.2 and A.4.

We believe a narrower, well-calibrated version of this paper would be a valuable contribution to the history of health insurance and hospital supply.

## Revision path

1. Reframe the title, abstract and conclusion around the supported finding. Union hospitals placed in ten high-coverage, bed-poor counties produced large net increases in beds and FTEs with limited within-county crowd-out, and no robust utilization or mortality gain. Remove or explicitly qualify the 'complementarity' and 'unmet demand' claims unless a hospitals-without-insurance counterfactual or direct utilization evidence is provided.
2. Re-estimate equation (2) with mining-share-by-year or trend controls and with a high-mining non-hospital comparison group (restricted sample, matching or synthetic control). Report formal pre-trend tests, parallel-trend sensitivity bounds, and tests of coefficient stability between Table 4 and Table A.2.
3. Add few-treated-cluster inference (wild cluster bootstrap and/or randomization inference, state or spatial clustering) and unweighted estimates. Report confidence intervals for every hospital-phase null.
4. Report admissions per added bed with delta-method or bootstrap bounds, benchmarked against the treated counties' own pre-period throughput.
5. Tabulate Figure 7 with units, standard errors and gross UMWA beds per 1,000, and reconcile it with Table 4. Test the 0.30 versus 0.70 comparison on a like-for-like basis or recast it as descriptive. Discuss non-insurance explanations and neighbouring-county displacement.
6. Show robustness to dropping the post-treatment controls (fertility, population, post-by-births) and the Hill-Burton controls, and to fixed pre-period weights.
7. Strengthen the insurance-phase design with county-level coal-decline and migration evidence. Discuss the other Fund benefits. Qualify the inference from the imprecise insurance-phase bed estimate to supply inelasticity.
8. Reconcile the county-level (0.66) and household-level (0.0308) estimates on a common sample and weights. Clarify the mining-share treatment and control variables (Table 1 versus Table 2).
9. Document the AHA-to-county aggregation, denominators, zero versus missing handling, the 1954 interpolation, missingness by treatment, and location- versus residence-based assignment. Report trimmed and outlier-robust results.
10. Add a short section on costs, financing, the post-1960 retrenchment and external validity to public programs.
11. Correct all numerical and labelling inconsistencies across the abstract, introduction, results, conclusion and tables.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The insurance DiD uses event-study evidence and robustness checks in a credible, interesting historical setting. The headline infant mortality and hospital birth effects are plausible, but they rest on a dosage design with possible confounding from coal-sector decline and other Fund benefits. The hospital analysis is weaker. It has 10 treated counties, non-random siting, a pre-period contaminated by growing insurance effects, and inference not designed for few treated clusters. The central 'complementarity' interpretation is not identified, because there is no hospital-without-insurance counterfactual and new hospitals mechanically add beds. The Hill-Burton crowd-out comparison is not like-for-like. The paper also contains numerical inconsistencies. The project is salvageable with narrower claims and more careful analysis.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The method is a standard two-way fixed effects DiD with a continuous exposure proxy and a binary treatment indicator. The county-level mining-share proxy is a modest refinement over state or region proxies. The ad hoc household-level scaling is not a methodological advance. |
| empirical | MEDIUM | The paper assembles county-year data on a previously unevaluated union insurance program and a union hospital network. It exploits the fact that insurance (1950) preceded hospitals (1956). It reports first causal estimates of insurance effects on hospital births and infant mortality, and net bed and FTE responses. |
| theoretical | NONE | The supply-demand framework is a textbook sketch used only to sign expected coefficients. It offers no new model or testable implications beyond signs. |
| policy | LOW | The question of whether supply-side subsidies complement demand-side insurance is relevant to underserved areas. The identification and the null health results limit the policy lessons that can be drawn. Extrapolation from 1950s union coal counties to modern Medicaid expansion is asserted rather than supported. |

Insight: MEDIUM — The sequencing of the two interventions is a useful way to ask about insurance-supply complementarity. The authors reason about the shape of the insurance effect and its implications for the hospital pre-period. The central complementarity interpretation is not underpinned by a counterfactual, which limits how much it illuminates.
Repair scope: 2 — The paper needs substantially more work within the current data. This includes alternative control groups (high-mining non-hospital counties), inference suitable for 10 treated clusters, unweighted and spillover-robust estimates, better controls for coal-sector decline, and a reframed complementarity claim. A genuine test of complementarity would need new variation, so the claim should be narrowed rather than rebuilt.
Revision path: (1) Reframe the hospital result as a descriptive net-capacity effect of union hospitals sited in high-insurance places, not as proof of complementarity, unless a hospital-without-insurance counterfactual is found. (2) Compare hospital counties to high-mining non-hospital counties and use matched or synthetic-control methods. (3) Use inference suited to 10 treated clusters, such as wild cluster bootstrap or randomization inference, and report unweighted estimates. (4) Address spillovers across county lines. (5) Drop or justify post-treatment controls. (6) Add county-level controls and trends for coal decline and for other UMWA Fund benefits, and use formal pre-trend sensitivity analysis. (7) Report standard errors for the crowd-out rate and its comparison with Hill-Burton. (8) Treat the Table 4 mortality and birth estimates symmetrically with the beds and FTEs. (9) Fix numerical and table inconsistencies.

### Data_Scientist: OK

Verdict: RESUBMIT
The insurance-phase findings on hospital births, and the hospital-phase capacity findings, are plausible and robust to state-year trends. They offer a useful empirical contribution on a neglected episode. Several design and data issues weaken the stronger claims. The hospital difference-in-differences relies on a parallel-trends argument that the paper's own event studies partly contradict, because no control for insurance-intensity trends is included. The 'complementarity' interpretation lacks a hospitals-without-insurance counterfactual and rests on null or confounded utilization and mortality results. The crowd-out comparison with Hill-Burton is a cross-study contrast without reported uncertainty. Inference rests on ten treated counties with county-level clustering. Post-treatment controls and weights are used. Headline numbers are inconsistent across the text, tables, and conclusion, and the household-level estimate does not scale to the county-level result. These problems are repairable within the existing data, so the project can survive as a narrower and more carefully calibrated paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard continuous-exposure and binary-treatment difference-in-differences with county and year fixed effects. The one notable design observation is that the post-period of one program is the pre-period of the other, and the authors tie parallel trends to the shape of the first effect. This is a small, useful point rather than a new method. |
| empirical | MEDIUM | The paper offers the first causal county-level analysis of the UMWA insurance and hospital programs, using a hand-assembled panel with Hill-Burton and AHA supply data. Estimates of net bed and FTE additions, and of crowd-out, in an underserved region are new facts. Identification weaknesses limit how far the novelty extends beyond the supply-side facts. |
| theoretical | LOW | The framework is a verbal supply-and-demand sketch (demand shift from insurance, supply shift from hospitals). It generates sign predictions but no model of complementarity, crowd-out, or entry, and offers no new theoretical insight. |
| policy | MEDIUM | Whether supply-side investment complements coverage expansions is a relevant question, and the crowd-out comparison with Hill-Burton is informative. The policy lessons are bounded by a very particular institutional setting and by identification gaps on the complementarity claim. |

Insight: MEDIUM — The paper clearly frames why sequencing makes the episode informative, and it explains how the insurance's temporal shape governs identification of the hospital effect. It links the supply-side results to the UMWA's own reported surprise at the lack of private supply response. The central interpretive step, from net beds to 'complementarity', is under-argued, because a new hospital mechanically adds beds and the outcomes where complementarity would matter are null or confounded.
Repair scope: 2 — Most fixes can be done with existing data. These include a hospital specification that nets out insurance-intensity trends, for example mining share by year interactions or a high-mining-only sample. Inference robust to few treated clusters is needed, as are controls and weights that avoid post-treatment variables, and documentation and reconciliation of the construction and headline numbers. The complementarity framing would also need to be narrowed. This is substantial analytic and writing work within the current design rather than a new design.
Revision path: (1) Re-estimate the hospital equation with mining share by year (or linear trend) controls and with a high-mining-only comparison group, reporting beds and FTEs. (2) Use inference suited to ten treated counties and spatial correlation, such as state-level clustering, wild cluster bootstrap, randomization inference or Conley errors, and show unweighted and weighted results. (3) Drop or justify post-treatment controls and weights (fertility, post-by-births, population), and show results without them. (4) Address neighboring-county spillovers and market definition for the crowd-out estimate, and report standard errors and a formal test for the 0.30 vs 0.70 comparison across several post-opening years. (5) Provide county-level evidence that mining share proxies bituminous union coal eligibility, and rule out coal-sector decline and migration confounds with local rather than national wage data. (6) Reconcile the household-level estimate with the county-level estimate. (7) Correct the numerical inconsistencies (0.02 vs 0.66 per 1,000; 23% vs 15%; 18 vs 10.5 admissions; 'significantly higher'; table column labels), and document AHA aggregation, population denominators, missingness and interpolation. (8) Reframe the headline from 'hospitals complement insurance' to the supported claim that union hospitals built in high-coverage counties added substantial net capacity with no detectable utilization or mortality gains.

### Policymaker: OK

Verdict: RESUBMIT
The beds and FTE result and the insurance effects on hospital births and infant mortality are credible and interesting, and the setting is distinctive. However, the paper's headline policy message, that hospitals complement insurance and so supply and demand subsidies should be paired, is not supported by its own evidence. There is no hospitals-without-insurance counterfactual and no utilization or health benefit from the hospitals. The crowd-out comparison with Hill-Burton is confounded by baseline scarcity, ownership and physician payment differences. The hospital DiD faces endogenous site selection, insurance-induced pre-period trends, only ten treated counties, and sensitivity to state-year trends for several outcomes. The policy extrapolation also ignores costs, financing and the program's documented financial retrenchment. These problems can be addressed by narrowing claims and adding analysis within the existing data, so the project survives as substantially the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is standard two-way fixed effects difference-in-differences with a continuous exposure and a binary exposure. The only new element is using the insurance post-period as the hospital pre-period, and the paper acknowledges this creates a parallel-trends problem rather than solving it. |
| empirical | MEDIUM | It provides new causal facts on a historically important but quantitatively unstudied union insurance and hospital program, using county-level Vital Statistics and AHA data. The sequencing of the insurance and the hospitals is distinctive. Power is limited and identification is partial, so it is not high. |
| theoretical | LOW | The framework is a verbal supply-and-demand sketch with sign predictions. It does not formalize complementarity, crowd-out or the supply elasticity that would drive the policy conclusions. |
| policy | MEDIUM | The question of whether to co-locate supply expansion with coverage expansion is policy-relevant, and the crowd-out comparison is a useful hook. Fiscal, institutional and external-validity support for the policy message is thin, which keeps this at medium. |

Insight: MEDIUM — The paper frames the supply-demand interaction clearly and uses the union's own reported surprise about the supply response as a bridge between history and economics. The deeper mechanism is not developed: the paper does not explain why supply was inelastic, why crowd-out differs, or what the null health results imply.
Repair scope: 2 — The core data and design can stay. The paper needs a substantially narrower complementarity claim, a re-examined hospital identification strategy (pre-trends, spillovers, inference with ten treated counties, a better-justified control set), a defensible crowd-out comparison, and an explicit discussion of costs, sustainability and external validity. This is analysis within the existing data, not a new design.
Revision path: (1) Reframe the headline from 'hospitals complement insurance' to 'a union-financed hospital build-out in high-coverage, bed-poor counties raised net beds and staff, with no detectable utilization or mortality gain'. (2) Show the Hill-Burton crowd-out comparison on a like-for-like basis (baseline bed scarcity, timing, ownership, specification), report a formal test of the 0.30 vs 0.70 difference, and tabulate Figure 7. (3) Address the ten-treated-cluster inference problem with randomization or wild-bootstrap inference, test spillovers to neighboring counties, and use matched or synthetic comparison counties with comparable mining shares to deal with selection of hospital sites. (4) Reconsider the post-treatment controls (post x births, fertility rate) and add county-level checks on coal-sector shocks and outmigration. (5) Fix the numerical and labeling inconsistencies. (6) Add a section on costs, financing, sustainability and the 1960s retrenchment, and on how the 1950s UMWA setting maps onto present-day public policy.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The insurance-phase results on hospital births are credible. The infant mortality results are plausible but less certain, and the hospital-phase bed and FTE increases are large and stable. Together they form a useful historical contribution. The headline interpretation, that hospitals complement insurance, is not identified. There is no hospitals-without-insurance counterfactual. Utilization and health outcomes are null or specification-sensitive. The paper's own numbers imply low admissions per added bed. The Hill-Burton crowd-out contrast is confounded and untested. The hospital DiD rests on parallel trends, but the pre-period is contaminated by the insurance trajectory, there are ten treated counties with unreliable cluster inference, and post-treatment and potentially endogenous controls are used. The bed and FTE t-statistics near 6 mean inference is unlikely to overturn them. Identification, not precision, is the main limit there. Numerical inconsistencies in the abstract and conclusion hurt credibility but are fixable. The paper remains substantially the same project if claims are narrowed and the checks are added, so resubmit.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is standard two-way fixed effects DiD with a continuous exposure proxy (1950 mining share) for the insurance and a binary hospital-county indicator. The only design observation of interest is that the insurance post-period is the hospital pre-period, so parallel trends for the hospital effect depend on the insurance effect being a level shift. The paper does not resolve this problem. The household-level rescaling is ad hoc and does not reconcile with the county-level estimate. |
| empirical | MEDIUM | The paper builds a county-year panel of 399 Appalachian counties and gives the first quasi-experimental estimates for a historically important union insurance and hospital program. The net bed and FTE responses are large, precisely estimated and stable across state-year trends and TVA exclusion. The insurance effects on hospital births are plausible. The identification weaknesses outlined below limit the novelty of the hospital-phase health and utilization results. |
| theoretical | NONE | The framework is a verbal supply-and-demand sketch that supplies coefficient signs only. There is no model of complementarity, crowd-out or entry. |
| policy | LOW | Pairing insurance with supply-side investment is a relevant question. The evidence supports only that union hospitals in high-coverage counties added net capacity. Utilization and health gains are null or fragile, the crowd-out comparison is confounded, and cost, sustainability and external validity are not addressed. The extrapolation to Medicaid expansion is asserted rather than shown. |

Insight: MEDIUM — Using the sequence of insurance (1950) followed by hospitals (1956), and tying parallel trends to the shape of the first effect, is a useful way to think about the question. The union's own surprise at the lack of a private supply response motivates the supply side. The central interpretive step, from net beds to complementarity and to unmet demand, is under-argued. A new hospital mechanically adds beds. The paper's own estimates imply low throughput per added bed, but the paper does not examine this.
Repair scope: 2 — The repairs can be done mostly within existing data. They include re-estimating the hospital equation with mining-share-by-year controls or a high-mining comparison group, few-cluster inference, unweighted results, dropping or justifying post-treatment controls and Hill-Burton controls, bounds on the nulls, a formal test of the crowd-out comparison, and correcting the numerical inconsistencies. The complementarity claim must be narrowed to a net-capacity finding. A genuine test of complementarity would need new variation, so the claim should be reframed rather than the paper rebuilt.
Revision path: (1) Reframe the headline from 'hospitals complement insurance' to the supported claim: union hospitals sited in high-coverage counties raised net beds and FTEs, with no robust utilization or mortality gain. (2) Re-estimate equation (2) with mining-share-by-year interactions and a high-mining non-hospital comparison group, using matching or synthetic control. Report pre-trend tests or sensitivity bounds and test whether Table 4 and Table A.2 estimates differ. (3) Add few-treated-cluster inference (wild cluster bootstrap or randomization inference, state-level clustering) and unweighted estimates. Report confidence intervals for the nulls and for admissions per added bed. (4) Show results without the post-treatment controls (population, fertility, post-by-births) and without the Hill-Burton controls. Use fixed pre-period weights. (5) Tabulate Figure 7, give units and standard errors, and test the 0.30 versus 0.70 comparison on a like-for-like basis. (6) Reconcile the household-level and county-level insurance estimates, and report the column 6 sample and weights. (7) Use county-level evidence on coal-sector decline and migration, and separate the health insurance effect from other Fund benefits where possible. (8) Correct the numerical and label inconsistencies, document the AHA aggregation, population denominators and missingness, and clarify which mining-share variable enters the regressions.

### Data_Scientist: OK

Verdict: RESUBMIT
The insurance-phase result on hospital births, and the hospital-phase bed and FTE result, are plausible and survive state-year trends and TVA exclusion. The setting is distinctive. The weaker parts are the interpretive and policy claims. First, complementarity is not identified: there is no hospitals-without-insurance counterfactual, new hospitals mechanically add beds, and the outcomes that would show complementarity are null. Second, the hospital DiD does not net out the insurance trajectory in the same high-mining counties. The paper's own event studies show growing insurance effects on mortality and a pre-1956 rise in beds. Third, the 0.30 versus 0.70 crowd-out comparison is cross-study and untested, and the bed-to-admission ratio does not show unmet demand. Fourth, data and measurement issues add further uncertainty: county-of-facility outcomes divided by resident population, post-1956-only bed missingness, undocumented construction, ambiguity over which mining-share variable enters the regressions, and a household-level estimate roughly seven times too small to reconcile with the county estimate. I partly revise two of my own issues: the Figure 7 notes say confidence bands are plotted, and the figure notes suggest births are by residence. Neither revision changes the overall picture. Repairs are feasible within the current data, so a narrower and better-calibrated version of the same paper is credible.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is standard two-way fixed-effects DiD, with a continuous exposure (1950 mining share) for insurance and a binary county indicator for hospitals. The noteworthy design point is that the insurance post-period is the hospital pre-period, and the authors link the parallel-trends condition to the slope of the insurance event study. This is a useful observation, but the paper flags it as a risk and does not resolve it. The household-level rescaling is ad hoc. |
| empirical | MEDIUM | The paper builds a 399-county, 1946-65 panel linking Vital Statistics, AHA and Hill-Burton data for a union insurance and hospital episode. It reports what it presents as the first county-level causal estimates of the insurance effect on hospital births and infant mortality. It also reports net bed and FTE responses to the ten union hospitals. These are new facts. Their strength varies: the bed and FTE results are stable across specifications, and the mortality and utilization results are fragile or imprecise. |
| theoretical | LOW | The framework is a verbal supply-and-demand sketch used only to sign coefficients. There is no formal model of complementarity, crowd-out or entry. |
| policy | LOW | Whether supply-side investment should accompany coverage expansion is a relevant question. The headline policy message, that hospitals complement insurance, is not identified. There is no hospitals-without-insurance counterfactual, and utilization and mortality show no robust gains. The Hill-Burton comparison is a cross-study contrast with no formal test. The extrapolation to Medicaid is asserted, not supported by cost, sustainability or institutional analysis. The descriptive net-capacity and crowd-out facts have bounded policy value. |

Insight: MEDIUM — The paper makes good use of the timing, with insurance preceding hospitals. It reasons explicitly about how the shape of the insurance effect determines whether it contaminates the hospital pre-period. It also draws on the union's own surprise at the lack of a private supply response. The central interpretive step from net beds to 'complementarity' is under-argued. A new hospital mechanically adds beds, and the outcomes where complementarity would show (utilization, births, mortality) are null or fragile. The paper's own numbers suggest added beds were not matched by added admissions, which the text does not engage with.
Repair scope: 2 — Most of the repair uses existing data. This includes a hospital specification that nets out insurance-intensity trends (mining share by year, or a high-mining-only comparison). It also includes few-cluster inference, unweighted estimates, re-estimates without post-treatment controls and Hill-Burton controls, documentation of the data construction and missingness, reconciliation of the household and county estimates, and correction of the numerical inconsistencies. The complementarity claim must be narrowed to a net-capacity finding. A genuine test of complementarity would need new variation, so the right response is to narrow the claim, not to rebuild the design.
Revision path: (1) Reframe the headline from 'hospitals complement insurance' to the supported finding that union hospitals in ten high-coverage counties added large net bed and FTE capacity, with no robust utilization or mortality gain. (2) Re-estimate equation (2) with mining-share-by-year or trend controls and a high-mining non-hospital comparison group. (3) Use few-treated-cluster inference (randomization inference, wild bootstrap, state-level or spatial clustering) and report unweighted estimates. (4) Report confidence intervals for the nulls and a test of coefficient stability across specifications. (5) Show results without the fertility, population, post-by-births and Hill-Burton controls. (6) Document the AHA aggregation, intercensal population denominators, residence versus location assignment, zero versus missing handling, the 1954 interpolation, and the missingness pattern by treatment. (7) Reconcile the county-level (0.66) and household-level (0.0308) estimates, and clarify which mining-share variable enters the regressions (Table 1 versus Table 2). (8) Tabulate Figure 7 with units, gross UMWA beds and standard errors, and test 0.30 against the Hill-Burton rate on a like-for-like basis. (9) Add an admissions-per-bed analysis with bounds. (10) Fix the numerical and labeling inconsistencies (0.02 versus 0.66, 23% versus 15%, 18 versus 10.52, 'significantly higher', Table A.2/A.4 column order).

### Policymaker: OK

Verdict: RESUBMIT
The insurance-phase results (hospital births, infant mortality) and the net bed and FTE increases are credible, new facts from a distinctive historical setting. The beds and FTEs have t-statistics near 6 and are stable under state-year trends and TVA exclusion. The weakness is the policy-facing interpretation. Complementarity is not identified, because there is no hospitals-without-insurance counterfactual, so the hospital coefficient is the effect of hospitals in already-insured places. The paper's own utilization, birth and mortality estimates are null, imprecise or specification-sensitive, and the implied marginal admissions per added bed are far below baseline throughput, which does not support an unmet-demand reading. The 0.30 versus 0.70 crowd-out contrast with Hill-Burton is a cross-study comparison with no uncertainty and many uncontrolled differences. The policy extrapolation to Medicaid-type expansions ignores cost, financing, sustainability (the union cut benefits within a decade) and the union-run institutional model. Debate narrowed the inference concerns: the bed and FTE significance is probably safe, and the 'asymmetric treatment' of results follows a roughly consistent, though unstated, rule. The core identification and framing problems remain, and the numerical inconsistencies undermine confidence in headline magnitudes. All of this is repairable by narrowing claims and adding analysis within the current data, so the project remains substantially the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is standard two-way fixed-effects DiD, with a continuous exposure (1950 mining share) for the insurance and a binary hospital-county dummy. The one distinctive element is using the insurance post-period as the hospital pre-period and linking parallel trends to the shape (level shift versus growth) of the insurance effect. That is a useful diagnostic, but the paper's own event studies show it is only partly satisfied. The household-level scaling in the Appendix is ad hoc. |
| empirical | MEDIUM | The paper builds a 399-county panel linking Vital Statistics and AHA data for a union insurance program and a ten-hospital network that, as far as the manuscript says, had no prior causal evaluation. The facts on net beds and FTEs (+1.6 beds and +3 FTEs per 1,000 in hospital counties) and on insurance-induced hospital births are new and survive the state-year trend and TVA-exclusion checks. Identification gaps, ten treated counties and null utilization and mortality results keep this at medium. |
| theoretical | LOW | Section II.2(c) is a verbal supply-and-demand sketch used only to sign coefficients. It has no model of complementarity, crowd-out or supply elasticity, so it does not discipline the policy interpretation. |
| policy | LOW | Whether supply-side construction should be paired with coverage expansion is a relevant question, and the net-capacity finding is a useful fact. The paper's operative policy message, that hospitals complement insurance, is not identified. The new hospitals show no utilization or mortality gains, and the Hill-Burton contrast is confounded. The paper also gives no cost, financing, sustainability or external-validity analysis, even though the union itself cut benefits within a decade. |

Insight: MEDIUM — The sequencing of insurance (1950) and hospitals (1956) is a clean way to pose the demand-supply interaction. The authors reason about how the shape of the first effect governs identification of the second, and they use the union's own surprise at the missing private supply response. The inferential step from net beds to complementarity is under-argued. A new hospital mechanically adds beds, and the outcomes that could reveal unmet demand (admissions per added bed, births, mortality) are null or imprecise, which the paper does not confront.
Repair scope: 2 — The data and design can stay. The paper needs a narrowed headline (net-capacity effect, not complementarity), a high-mining non-hospital comparison or mining-by-year controls, inference suited to ten treated counties, a like-for-like Hill-Burton comparison with uncertainty, confidence bounds on the nulls, reconciliation of the numerical inconsistencies, and an explicit discussion of cost, sustainability and external validity. This is substantial work within the existing evidence. A genuine complementarity test would need new variation and is outside scope.
Revision path: (1) Retitle and reframe the abstract and conclusion: union hospitals in high-coverage, bed-poor counties raised net beds and FTEs with no detectable utilization or mortality gain. Drop 'hospitals can complement insurance' and 'existing private hospitals did not adequately meet demand' unless a hospitals-without-insurance counterfactual or utilization evidence is supplied. (2) Report confidence intervals for all hospital-phase nulls, and the implied admissions per added bed with delta-method or bootstrap bounds. (3) Add mining-share-by-year controls or a high-mining non-hospital comparison for the hospital equation. Use few-cluster inference (wild bootstrap or randomization inference) and unweighted estimates, with an explicit rule for treating specifications that move under state-year trends. (4) Tabulate Figure 7 with standard errors and the gross UMWA bed count. Test the 0.30 versus 0.70 difference, or recast it as descriptive, and discuss baseline scarcity, ownership and physician-payment differences with Hill-Burton. (5) Add a section on costs per added bed, financing, the post-1960 retrenchment and hospital survival, and on what generalizes to taxpayer-financed programs such as Medicaid. (6) Qualify the inference from the imprecise insurance-phase bed null to private supply inelasticity. (7) Reconcile the numerical and labeling inconsistencies (0.02 versus 0.66 per 1,000, 23% versus 15%, 25% versus 30%, 18 versus 10.52, 61.09 versus 65.56, Table A.2 and A.4 column order, 'significantly higher'). (8) Reconcile the household-level and county-level insurance estimates, and clarify which mining-share variable enters the regressions.

## Current issue record

### I000001 / version 1

Originator: Econometrician; stance: MAINTAIN
The paper's headline claim is that hospitals complement insurance. Equation (2) compares ten hospital counties with all other counties after 1956, and the authors acknowledge that the 'pure' hospital effect (beta2-tilde) and the interaction (gamma2-tilde) cannot be separated. Hence beta2 is the effect of hospitals in already-insured places. There is no counterfactual of hospitals in uninsured places, so complementarity is not identified. A large rise in beds and FTEs after ten new hospitals are built is mechanical. It does not show that insurance raised the hospitals' effect, nor that private supply was inadequate. The inference that 'existing private hospitals did not adequately meet demand' conflates adding a hospital with filling a demand shortfall. The Hill-Burton comparison does not supply the missing counterfactual.
Showing that new hospitals added beds in insured places does not show that insurance and hospitals work better together, because the paper never sees hospitals built where there is no insurance.
Severity: 7.0; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000002 / version 1

Originator: Econometrician; stance: MAINTAIN
Identification of beta2 rests on parallel trends between ten hospital counties and all other Appalachian counties. The hospital counties were chosen by the union in 'population centers' with the highest mining shares. They were also the counties most affected by the 1950 insurance and most exposed to subsequent coal-sector decline. The 1951-55 pre-period is contaminated by the insurance effect. The authors' own figures show growing differences in beds (Fig. 6a left) and rising infant-mortality effects (Fig. 5a). The level-shift argument is checked only informally, and it works against the authors in several outcomes. A natural comparison group of high-mining non-hospital counties is mentioned (Section I) but not used. The comparison to low-mining counties confounds hospital effects with trends specific to heavily mining counties. Siting on expected demand or growth is also a threat. State-year trends are the only extra check (Tables A.2, A.4).
The hospital counties differ from the comparison counties in ways that could create different trends anyway, and the paper does not compare them with similar mining counties that did not get a hospital.
Severity: 7.0; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000003 / version 2

Originator: Econometrician; stance: MAINTAIN
Inference for beta2 is based on county-clustered standard errors with only ten treated clusters (2.5% of counties) and WLS weights (population or births). Cluster-robust t-statistics over-reject with so few treated clusters, and weighting may let a few large counties dominate. Unweighted estimates are 'available upon request'. County-level treatment ignores that hospitals open to all draw patients from neighboring counties, which creates spatial correlation and possible contamination of controls. No wild cluster bootstrap, randomization inference, or spatial-correlation-robust inference is reported. The Table 4 beds and FTE t-statistics (about 6) are very likely to remain significant under any such correction, because the problem lies in identification and not inference. The stated significance is uncertain for the marginal results: infant mortality (t about 2.9), hospital births (t about 3.3), and the 10%-level estimates. Their reliability depends on few-cluster-appropriate inference that the paper does not provide.
With only ten hospital counties, the usual confidence levels may be too optimistic. This matters mainly for the borderline results on births and infant deaths. The very large bed and staff effects are unlikely to disappear.
Severity: 4.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
The insurance DiD uses 1950 mining employment share as a dose and assumes that high- and low-mining counties would have trended in parallel. High-mining counties were hit by coal mechanization and employment decline, outmigration, and the coal price decline in the 1950s. They also received other UMWA Fund benefits (pensions, disability) concurrently, so the estimate is a bundle and not a health-insurance effect. The robustness checks are weak. The wage check is a national series (Fig. 8) with no county-level variation. The Second Great Migration and TVA arguments are qualitative or focus on exclusion. The workers-based proxy ignores retirees and dependents, and the household-level scaling relies on ad hoc assumptions (2.7 pp birth differential from white males in a different geography). Magnitudes are scaled from a coefficient on a 0-1 dose to a 3% mining share, and the sample maximum is about 0.28-0.30. The infant-mortality estimate falls from -21.45 to -17.26 with state-year trends, and the admissions estimate moves from 65.6 to 100.3.
Counties with many miners were also changing for other reasons, such as pensions, mechanization and job loss, so the measured gains may not be due only to health insurance.
Severity: 6.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000005 / version 2

Originator: Econometrician; stance: MAINTAIN
The hospital-phase 'no further improvement in utilization or mortality' conclusions rest on estimates that are imprecise or specification-sensitive. They are read off informally from event-study figures, with no confidence intervals or formal sensitivity analysis. Table 4 admissions: 10.52 (SE 9.62) gives a 95% interval of roughly [-8, +29], or -12% to +41% of the 71.75 mean. Table A.2 infant mortality: -3.75 (SE 2.10) gives roughly [-7.9, +0.4], and the point estimate is about 12% of the 30.76 mean. That is large relative to the insurance effect, yet it is described as 'no further improvements'. Table 4 hospital births (+0.066***) and infant mortality (-5.6***) are set aside by qualitative reading of pre-trends and state-year trends, with no formal pre-trend test or bounds on how large a violation of parallel trends would be needed to overturn them. For admissions in the insurance phase, only one pre-period year exists. The introduction's 'cannot reject the null' language is presented as informative about absence of effects. These results are better described as inconclusive, and the paper's own caveats do not carry into the abstract and conclusion. Calling them 'no further improvement' also weakens the complementarity inference.
Where the paper says hospitals brought no extra health or usage gains, its numbers are too imprecise to say that. They are consistent with sizable gains or none, and the paper gives no way to see which.
Severity: 4.8; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The specifications include post-treatment covariates that are plausibly affected by the interventions: county population, births per female population, and a post-insurance interaction with total births, motivated by the authors' own finding that insurance reduced fertility. The births control and the fertility effect change the composition of births and the denominator of infant mortality and hospital-birth rates. Births are also used as WLS weights. Hospital-birth shifts could change registration completeness of births and infant deaths. These controls can bias the estimates in either direction, and results without them are not shown. The same controls appear in the hospital regressions, where population may respond to new hospitals.
Some control variables could themselves be changed by the programs, which can distort the estimated effects.
Severity: 4.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
The claim that UMWA hospitals had a lower crowd-out rate (0.30) than Hill-Burton (0.70) compares estimates from different designs, treatments and time frames. The UMWA estimate uses a single year (1959) of a per-new-bed event study. The text says the difference is 'significantly higher', but no standard errors or test are reported for either figure. The Hill-Burton rate is taken from another paper with a different timing assumption (approval date plus two years). Hill-Burton targeted underserved areas and used matching grants, so differences are attributed to complementarity with insurance without isolating that channel from siting, salaried doctors, quality recruitment, or the enormous per-bed cost. The 0.30 is also a crowd-out of beds, not utilization.
The comparison with another hospital-building program is not apples to apples, and no statistical test is shown, so it cannot be concluded that insurance caused the lower crowd-out.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
There are numerous internal inconsistencies in numbers and labels that reduce reliability. The Conclusion says infant mortality fell by '0.02 per 1,000 births... around 30 percent of the gap', whereas the text reports 0.66 per 1,000 (about 2%) and about 25% of the gap. The introduction says a 23% rise in hospital births for the 95th percentile, and Section III says '15 percent or more'. The admissions coefficient is quoted as 65.56 and as 61.09. Table 3 notes describe hospital births as 'per 1,000' though they are fractions. Table A.2 labels columns 5-6 as FTEs and Beds in the opposite order to the notes, and its mean is labeled 1951. The sample period in A.2 is described as 1956-1965 and also 1951-1965. The hospital intro text says beds rose 83% while the text says about 80%. The text of Section III.2(b) says admissions rose 18 per 1,000 while Table 4 shows 10.52.
Several numbers and labels in the text and tables do not match, which makes the results harder to trust.
Severity: 3.0; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Equation (2) identifies the hospital effect from hospital versus non-hospital counties with no control for differential insurance-intensity trends. All hospital counties sit in the high-mining tail, and the 1951–55 hospital pre-period is the post-period of the insurance. The paper's own diagnostics show the insurance effect is not a clean level shift: infant mortality effects grow over time (Fig. 5a), and the beds event study (Fig. 6a left) shows a 'steady and growing' pre-1956 rise in high-mining counties. The authors dismiss this by noting the left-panel coefficients are scaled to 100% mining. But hospital counties have mining shares far above the mean, so the scaled trend is not negligible. Non-hospital counties with similar mining shares exist (Fig. 2), yet the paper never adds mining share by year (or trend) controls, or restricts to high-mining counties, to net out the insurance trajectory. Beds and FTE estimates are therefore only partly protected, and the mortality and birth estimates are contaminated.
The counties that got hospitals were already the ones where insurance was pushing outcomes up over time. The comparison needs to hold insurance exposure fixed, but it does not.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The headline claim that hospitals 'complement' insurance is not identified. The design cannot separate hospital effects in insured areas from those in uninsured areas, as the authors concede in footnote 8. A new hospital mechanically adds beds and staff, so large net bed and FTE gains show limited crowd-out, not complementarity with insurance. Where complementarity would matter (utilization, births, admissions, mortality), results are null, insignificant or lose significance under state-year trends (hospital births go from 0.066*** to -0.0015). Attributing the lower crowd-out rate to insurance, rather than to non-profit status, salaried recruited physicians, central Appalachia's Hill-Burton 'hole', or other features, rests on a cross-study comparison with Hill-Burton. The 1956–65 post-period also averages over a time when benefits were cut for about 20% of beneficiaries, mostly in central Appalachia, which the model does not account for.
Building hospitals adds beds in any setting. The paper does not show that insurance made the hospitals more useful, and the outcomes that would show that are not significant.
Severity: 6.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000011 / version 2

Originator: Data_Scientist; stance: NARROW
The 0.30 versus 0.70 crowd-out comparison rests on one post-opening year (1959) from a ten-county event study. Figure 7 plots confidence bands, but the coefficients are not tabulated, the units of the outcome and regressor are not stated, and gross UMWA beds per 1,000 are not given. That makes it impossible to reconcile the 0.70 with the 1.609 per-1,000 net increase in Table 4. No formal test of the difference from the Hill-Burton rate is reported. The Hill-Burton rate comes from a different design with assumed timing (approval plus about two years). The text says the UMWA rate is 'significantly higher', where 'lower' is presumably meant. Crowd-out is measured only within the county of the hospital, although hospitals draw patients across county lines. Displacement of private beds in neighboring counties is not netted out, and those counties may contaminate the controls.
The key low-displacement number is a single-year estimate from a plot. It is compared with another study's figure without a formal test, and it ignores effects on nearby counties.
Severity: 4.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000012 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Hospital-phase inference rests on ten treated counties (2.5% of the sample) with county-clustered standard errors and WLS weights that give population-center treated counties large leverage. Cluster-robust inference is known to be unreliable when so few clusters are treated, and spatial concentration in Central Appalachia adds correlation across counties. No randomization or permutation inference, wild-cluster bootstrap, state-level clustering, spatial-correlation adjustment, or unweighted estimates are shown (the unweighted versus weighted comparison is 'available upon request'). The bed and FTE estimates have t-statistics near 6 (Table 4: 1.609/0.261 and 3.080/0.534) and are stable across state-year trends and TVA exclusion, so their significance is probably robust. The vulnerable results are those near the margin: infant mortality (-5.6, SE 1.9), hospital births (0.066, SE 0.020), and the 10%-level estimates in Table A.2. The statements about which hospital-phase effects are significant, and the nulls, are not reliably established without few-cluster-appropriate inference.
With only ten hospital counties, the usual standard errors may overstate precision. This matters most for the borderline results on infant deaths and hospital births. The very large bed and staffing effects are probably safe.
Severity: 3.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000013 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Controls and weights include post-treatment variables. The authors justify excluding median income because it may be endogenous to insurance, but they include county population, births per female population, and a post-insurance-by-total-births interaction. They state elsewhere that insurance reduces fertility, which makes fertility a mediator. Conditioning on it can alter the composition of births and bias the infant mortality and hospital birth estimates. Contemporaneous population and births are also used as time-varying WLS weights and as denominators for the per-1,000 outcomes. These variables respond to out-migration from coal counties and to the programs, so the weighting and denominators are partly outcome-dependent. No specification without these controls is reported.
The model controls for things the insurance itself changed, such as fertility and population. That can distort the estimated effects on births and infant deaths.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The treatment variable, 1950 county mining employment per population aged 14 and over, is a coarse proxy for union-insured eligibility. It counts all mining, while the cited union coverage facts refer to bituminous-coal miners, and it ignores retirees and dependents. Mining share also proxies coal dependence and so is correlated with the 1950s coal-sector decline, mechanization, and out-migration. The paper's checks are thin. The wage check compares national real coal and all-nonfarm hourly wages (Fig. 8) and cannot show local income or migration differences by mining share. The migration check relies on county racial composition, which says little about white out-migration from coal counties. The measurement-error discussion assumes the error is classical and uncorrelated with outcomes. Non-classical error correlated with coal-economy conditions could bias in either direction. The 0–1 scaling and extrapolation (for example, the '23 percent at the 95th percentile') go beyond a maximum share of 0.28, and linearity is not tested.
The share of people working in mining stands in for who had the insurance, but it also stands in for how dependent a county was on a coal industry that was changing fast. The checks do not separate these.
Severity: 5.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The insurance-phase pre-trend evidence is thin. AHA-based outcomes (admissions, beds) have a single clean pre-year, 1948, after normalisation, because 1949 is a 'false start' year that the authors themselves show contains a hospital-birth spike. Infant mortality shows a pre-trend in 1947 (Fig. 5a). The admissions estimate is marginally significant and sensitive to specification (65.6* in Table 3; 100.3*** with state-year trends; 91.8*** excluding TVA counties). Parallel trends for admissions and beds therefore cannot be meaningfully tested. Non-significant bed effects with a 'cannot rule out large effects' disclaimer are then used both to say no private supply response occurred and, implicitly, to say existing hospitals were inadequate. The insurance-phase bed estimate (0.287, SE 0.464) leaves a large private response statistically possible.
For several outcomes there is only one usable year before the insurance began, so the 'no pre-trend' claims cannot be checked, and 'no private supply response' is really 'we cannot tell'.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The household-level 'back-of-the-envelope' effect is not consistent with the county-level estimate. The county estimate (0.66 per unit mining share, mean 0.031) implies an average county gain of about 0.02 in the hospital birth share. Column 6 reports a coefficient of 0.0308 on a treatment variable whose mean is 0.092 (mining workers per household), implying an aggregate effect of about 0.003, roughly seven times smaller. The ratio of the two treatment measures is only about three. If the county effect arises from insured households, the household-level coefficient should be much larger than 0.03. If it is truly 0.03, the county-level effect must come largely from uninsured households or from county-level confounds. The construction also relies on a single-child-under-one proxy for births from a census sample covering 13 states (several mostly non-Appalachian). It assumes one miner per household and one birth per household-year, and the table notes label the column 6 outcome 'hospital births per 1,000' while describing it as a fraction.
The 3-percentage-point effect for insured households does not square with the county-level result. Either the households' effect is much bigger than reported or the county result partly reflects something other than insured households.
Severity: 4.0; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000017 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Reported quantities disagree across the abstract, text, tables and conclusion. (a) The effect on hospital births at the 95th percentile of mining share is 23% in the Introduction but '15 percent or more (10 pp)' in Section III. (b) The infant mortality reduction is about 0.66 per 1,000 (2%) in Section III but '0.02 per 1,000 births' in the Conclusion. The share of the Appalachia gap closed is about 25% in the Introduction and 30% in the Conclusion. (c) The gap itself compares an unweighted county-mean infant mortality (36.4, with county rates ranging from 0 to 100) with the national rate (34), mixing weighting schemes. (d) The hospital admissions effect is '18 additional admissions' in the text versus a coefficient of 10.52 in Table 4. (e) Footnote 39 uses 61.09 while the text and table give 65.56. (f) Percentage effects divide population-weighted coefficients by unweighted means. (g) Table A.2 and A.4 column headings and notes disagree on the order of beds and FTEs, and the 'hospital births per 1,000' labels describe fractions. (h) The text calls the Hill-Burton crowd-out 'significantly higher' than UMWA's (intended direction presumably 'lower').
Several key numbers differ between the introduction, the results, the conclusion and the tables, so readers cannot tell which headline figures are correct.
Severity: 3.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000018 / version 3

Originator: Data_Scientist; stance: NARROW
County-level AHA outcomes are built from hospital-level records, and the construction is not documented. The paper does not say how county population is obtained in intercensal years, how hospital records are aggregated to counties (zeros versus missing), or how the hospital-by-hospital linear interpolation for 1954 treats hospitals that enter or exit. Missingness is uneven across periods. Table 3 beds has 3,192 observations, which equals 399 x 8 for 1948-55, so beds are complete before 1956. Table 4 beds has 5,937 against 5,985 for 1951-65, so all 48 missing bed county-years fall in 1956-65. Admissions are missing in about 1.7% of county-years in 1948-55 (54 of 3,192) and about 3.5% in 1956-65 (139 of 3,990). If closed or non-reporting hospitals are coded missing instead of zero, this would bias post-1956 bed, admission and FTE estimates in a way correlated with treatment and market exit. Missingness is not checked against treatment. The Table 3 note places the extra loss in column (5), but the counts show it in column (2). Key robustness tables are 'available upon request', and no replication package is mentioned. Births appear to be assigned by residence per the figure notes, which reduces but does not remove the concern.
The paper does not fully explain how the county hospital numbers were built or how missing values were treated. Missing bed data appear only after the hospitals opened, which could change the comparison in a way tied to treatment.
Severity: 3.5; confidence: 4.8
Late: True; later valid response opportunities: 0

### I000019 / version 1

Originator: Policymaker; stance: MAINTAIN
The central claim of complementarity between insurance and hospitals is inferred from an increase in beds and FTEs in ten insured-heavy counties. Complementarity would require evidence that the hospitals' effect depends on insurance coverage, or that the combination improved utilization or health beyond the insurance alone. The design cannot estimate the effect of hospitals without insurance (the authors say a triple difference is infeasible), so beta_2 is the effect of hospitals in already-insured places, not a complementarity parameter. The paper also finds no further gains in utilization or mortality after the hospitals opened, and says it cannot conclude the hospitals made insurance more effective. A supply increase in a bed-poor area would be expected whether or not coverage existed, so the abstract and conclusion statement that hospitals can complement insurance is not identified by the evidence.
The study shows that the union hospitals added beds and staff where many people had insurance. It cannot show that the hospitals made insurance work better, because it never sees hospitals without insurance and finds no extra health or usage gains.
Severity: 7.2; confidence: 7.8
Late: False; later valid response opportunities: 4

### I000020 / version 1

Originator: Policymaker; stance: MAINTAIN
The claim that UMWA hospitals had much lower crowd-out (0.30) than Hill-Burton (0.70) is attributed to insurance complementarity, but the comparison is confounded. It compares a ten-county sample, a single year (1959) and a specification adapted from another paper with Chung et al.'s estimate. The two programs differ in baseline bed scarcity (Central Appalachia was a Hill-Burton 'hole'), ownership and financing, physician payment (salaried vs fee-for-service), and recruitment of staff. The paper mentions some of these differences but still states that differences are likely driven by complementarities. No formal test of the difference is reported (the text uses 'significantly higher' ambiguously), Figure 7 estimates are not tabulated, and the Hill-Burton timing is assumed from approval dates plus two years. Low crowd-out is also expected where baseline beds were 1.5 per 1,000 against a 4.5 benchmark, regardless of insurance.
The union hospitals displaced fewer existing beds than Hill-Burton hospitals did. But the two programs differ in many ways, including how short of beds each area was, so the lower displacement cannot be credited to insurance.
Severity: 6.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000021 / version 2

Originator: Policymaker; stance: NARROW
Hospital counties were chosen because they had high insured shares, and the insurance effect in the same counties is not a level shift: infant-mortality effects grow over time and the bed event study shows a noisy rise before 1956. The hospital pre-period (1951-55) is therefore contaminated by insurance-driven trends. This matters most for the outcomes where the paper draws conclusions about hospital effects on utilization and health: hospital births (0.066*** in Table 4, -0.0015 under state-year trends in Table A.2), infant mortality (-5.629*** to -3.748*) and admissions (10.52, SE 9.62). No high-mining non-hospital comparison, matched or synthetic control, or mining-share-by-year control is used, and no formal pre-trend test or sensitivity bound is reported. Inference for these marginal outcomes rests on county-clustered errors with ten treated clusters. The bed and FTE estimates (t about 6, stable in Tables A.2 and A.4) are comparatively protected, and the net-capacity facts survive. The null and fragile utilization and mortality findings, which carry the paper's policy interpretation, are not reliably separated from insurance trends and noise.
The union put hospitals in the same counties where the insurance was already changing things over time, and there are only ten such counties. The big jump in beds and staff is believable, but the paper cannot reliably say whether births, admissions or infant deaths changed because of the hospitals.
Severity: 5.5; confidence: 6.3
Late: True; later valid response opportunities: 0

### I000022 / version 1

Originator: Policymaker; stance: MAINTAIN
The policy implications are not tied to fiscal, institutional or external-validity considerations. The hospitals cost about $34 million (1955), were financed by a coal royalty fund that fell into financial trouble, and by 1960 and 1962 the union cut eligibility for benefits (footnote 22). No cost-per-bed, cost-effectiveness, or sustainability analysis is given, and the paper finds no health gains from the hospitals. The programs were run by a single union organization with salaried physicians, were accessible to a closed insured population, and involved only ten sites in a region with few Black residents. These features differ from public programs financed by taxpayers and subject to political siting (Hill-Burton) or from current Medicaid expansion. The conclusion that policymakers expanding insurance in underserved areas should note complementarities is not supported by cost or institutional analysis. The reference to 1964 reporting of financial strain is cited but not used.
The paper says governments could pair insurance with new hospitals, but it never examines what the hospitals cost, whether they could be sustained (the union itself later cut benefits), or whether a union-run program in coal country translates to government programs.
Severity: 5.8; confidence: 7.3
Late: False; later valid response opportunities: 4

### I000023 / version 1

Originator: Policymaker; stance: MAINTAIN
The insurance estimate (beta_1) relies on cross-county variation in 1950 mining employment share as a proxy for coverage. This share also proxies exposure to the coal economy's 1950s shocks (mechanization, falling coal demand, outmigration, changing county populations that enter the denominators). The wage check compares only national coal wages with national non-farm wages, not county-level income or employment trajectories. The infant mortality event study shows pre-trend evidence in 1947, and hospital births show a spike in 1949. The regressions also control for post x total births and for births per female population, which by the authors' own related work respond to the insurance and so are post-treatment variables. This can bias the hospital birth and infant mortality estimates in either direction.
Counties with many miners were also hit by coal-industry changes in the 1950s. The paper's check that miners' wages did not diverge nationally does not rule out county-level shocks, and some control variables are themselves affected by the insurance.
Severity: 5.5; confidence: 5.6
Late: False; later valid response opportunities: 4

### I000024 / version 1

Originator: Policymaker; stance: MAINTAIN
The narrative that the private market did not respond to insurance relies on a null for beds that the authors concede is imprecise (they cannot rule out large effects). The insurance window for supply response is only 1950-55, and hospital capacity takes years to build. The abstract and intro describe 'limited crowd-out' and 'no statistically significant evidence of a private supply-side response'. An imprecise null in a short window does not establish that private supply was inelastic, and the policy case for public construction depends on that inelasticity. Point estimates in Table 3 column 5 (0.287) and Table A.1 (0.552) are not zero.
The finding that private hospitals did not expand after the insurance began is based on an imprecise estimate over a short window, so it does not show that building public hospitals was necessary.
Severity: 4.5; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000025 / version 1

Originator: Policymaker; stance: MAINTAIN
Several quantitative statements are internally inconsistent. The conclusion states the insurance reduced infant mortality by 0.02 per 1,000 births (the body reports about 0.66 per 1,000, a 2 percent decline). It describes the effect as about 30 percent of the Appalachia-US gap while the introduction says 25 percent. The 95th percentile hospital-birth effect is 23 percent in the introduction but 15 percent or more in Section III. A footnote uses a coefficient of 61.09 while Table 3 reports 65.56. Table 3 notes describe columns 1 and 6 as 'hospital births per 1,000', although they are fractions. Table A.2 and A.4 column labels for FTEs and beds appear transposed relative to Table 4. The text says UMWA crowd-out is 'significantly higher' where it presumably means lower.
Some numbers and labels in the text and tables disagree with each other, which makes the results harder to rely on until they are cleaned up.
Severity: 3.0; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000026 / version 1

Originator: Econometrician; stance: MAINTAIN
All specifications control for an indicator for post-Hill-Burton funding and the number of Hill-Burton beds added in the county. These are treated as exogenous and are dated by project approval, not by opening. Hill-Burton allocation depended on state plans keyed to local bed need (the 4.5 per 1,000 benchmark). The paper also reports that the UMWA blocked Hill-Burton participation in parts of West Virginia (footnote 17). Hill-Burton approvals and beds in a county are therefore plausibly responses to the UMWA interventions: private entry after the insurance, and the 1956 union hospitals, which change measured need. Conditioning on them in the beds, FTEs and crowd-out regressions removes part of the very supply response (substitution or crowd-in of subsidised beds) that the paper aims to measure. It can bias the net-capacity and crowd-out estimates in either direction. The approval-date timing also mismatches the AHA bed counts. No results without these controls are shown, and the Hill-Burton 0.70 crowd-out benchmark is itself built on that program's own design.
The models control for beds paid for by another hospital program, but the union programs could have changed where and when that other program built. That control may then hide part of the effect the paper is trying to measure.
Severity: 3.5; confidence: 4.5
Late: False; later valid response opportunities: 2

### I000027 / version 1

Originator: Data_Scientist; stance: MAINTAIN
All regressions control for a Hill-Burton indicator (post first approval) and the Hill-Burton beds added in each county-year. Those beds are a component of the total beds outcome and are plausibly a channel of the supply response the paper tests. The Hill-Burton variables are dated by project approval, not opening (Fig. A.2 notes), so they are also a noisy measure of when the beds appeared. Hill-Burton allocation was need-based and state-administered. It could respond to the 1950 insurance (a private or nonprofit supply response funded by matching grants). It could also respond to the union hospitals through crowd-in or crowd-out of planned projects. Conditioning on these variables partials out part of the very supply response being estimated. This applies to the null insurance-phase bed estimate (0.287, SE 0.464) and to the hospital-phase net-bed and crowd-out estimates. No specification without the Hill-Burton controls is reported. The Hill-Burton comparison used to claim lower crowd-out also treats Hill-Burton as an external benchmark rather than a variable that is held constant in the same regressions.
The models subtract out beds built under another federal hospital program, but those beds are part of what the paper is measuring and may have responded to the union programs. That can hide or distort the supply response.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000028 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Supply and utilization outcomes are built from hospital-level AHA records and divided by county resident population. The manuscript does not say whether they are assigned by hospital location. The summary statistics suggest they are, and that cross-county patient flows are large. Table 1 reports admissions per 1,000 up to 1,053 (more admissions than residents), beds per 1,000 up to 23, infant mortality from 0 to 100, and hospital-birth shares from 0.038 to 1. The ten treated counties are 'population centers' with hospitals 'open to all' (Section I.1(b)). Per-resident beds, FTEs and admissions in these counties therefore include use by non-residents. The numerator and denominator populations differ, and the mismatch is correlated with treatment. The treated-county 'net' estimates measure a county-level facility change, not a change in resident access. Nor do they measure net regional supply, because displaced capacity in surrounding counties is not netted out. No outlier or trimming robustness is reported. The extreme values receive large weights in WLS and also affect the percentage effects computed against unweighted means.
Hospital numbers are tied to where the hospital is, but they are divided by the people who live in the county. Some counties show more admissions than residents, so patients clearly cross county lines. The per-person effects in the hospital counties are therefore hard to interpret, and extreme values may influence results.
Severity: 4.2; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000029 / version 1

Originator: Policymaker; stance: MAINTAIN
The paper infers from the net bed and FTE jump that 'existing private hospitals did not adequately meet demand', but its own utilization estimates do not show the new capacity being used. Table 4 gives +1.609 beds per 1,000 and +10.52 admissions per 1,000 (SE 9.6, insignificant). That is about 6.5 admissions per added bed. Baseline 1951-55 means (71.75 admissions and 1.94 beds per 1,000) imply roughly 37 admissions per bed. With state-year trends (Table A.2), the ratio is about 3.6/1.4, or roughly 2.5 admissions per added bed. Hospital births show no robust gain. Even the upper end of the Table 4 admissions confidence interval (about 29 per 1,000) implies well below the baseline throughput per bed. Imprecision and weighting differences warrant caution, but the pattern fits underused or substituted capacity at least as well as unmet demand. A rise in beds and staff is evidence of supply, not of a demand shortfall, and utilization is the outcome that would test the unmet-demand reading. The paper does not examine this ratio or state which magnitudes of utilization gain are ruled out. Its conclusion that the evidence indicates inadequate private supply, and its policy case for pairing hospitals with insurance, rest on this inference.
The union hospitals added a lot of beds and staff, but the paper's own numbers suggest that those beds were not much busier than before. That makes it hard to say the new hospitals filled a gap that existing hospitals could not.
Severity: 5.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000030 / version 1

Originator: Econometrician; stance: MAINTAIN
The paper treats movement in a point estimate under state-year trends (Table A.2) as evidence that the baseline hospital-birth and infant-mortality estimates are biased. It does not test whether the two estimates differ. Hospital births go from 0.0660 (SE 0.0199) in Table 4 to -0.00153 (SE 0.0261) in A.2. The gap is about 0.068, roughly 2.1 times the larger SE if the two estimates were independent, and they are highly correlated. This is not decisive evidence of bias. Infant mortality goes from -5.63 (SE 1.95) to -3.75 (SE 2.10), a change well inside sampling noise. State-year interactions with only ten treated counties remove much of the treated variation. They can therefore widen standard errors and shift point estimates through lost power or reduced effective variation, with no confounding involved. Dismissing the Table 4 estimates on this basis, and also reading the A.2 nulls as 'no effect', conflates a precision change with a bias diagnosis. The paper reports no formal test of coefficient stability, no pre-trend test and no bounds. The 'robust' and 'fragile' classifications of hospital outcomes are therefore not statistically grounded.
When a result changes after a stricter control is added, that does not show the first result was wrong. With only ten hospital counties the stricter model is simply noisier. The paper does not test whether the two results truly differ.
Severity: 3.8; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000031 / version 1

Originator: Data_Scientist; stance: not yet stated
The mining-share variable has inconsistent descriptive moments across tables. Table 1 reports 'Mining Employment-to-Population Share 1950' with mean 0.0311 and maximum 0.282 over 7,980 county-years (399 counties x 20 years). Table 2 reports 'Mining Employment-to-Population Share (Decade)' with mean 0.0276 and maximum 0.298 for the same 399 counties in 1948. A time-invariant 1950 county variable should have identical means and maxima in both tables. The differing moments, and the 'Decade' label, suggest a decennial or time-varying measure or a different source. The notes to Figures 4-6 also list 'the fraction of mining employment in the county' among the controls, which would be absorbed by county fixed effects if fixed. If a time-varying mining share enters as a control, it is partly post-treatment and mixes the exposure measure with the outcome period. The paper never says which variable is the treatment, which is the control, or whether the two come from the same source. This affects interpretation of beta_1 and the dose scaling used in the headline percentages.
The paper's two summary tables give different averages for what is described as the same 1950 mining-share measure. It is therefore unclear which mining variable is used as treatment and whether another version enters as a control.
Severity: 3.5; confidence: 5.0
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 17

Total tokens: 1840466

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
