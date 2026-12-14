# exp-12 review: COMPLETE

Run: 20261107_022603_8b6cc98e3b
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

The paper's strongest contribution is a new, broad-coverage county measure of second-home buying by property location. Using it, the paper documents that vacation-exposed counties had stronger 2000-06 housing booms and sharper 2006-10 reversals, concentrated in housing-related outcomes. Reviewers agree this is a useful empirical advance: empirical novelty MEDIUM, methodological LOW, theoretical NONE, policy LOW. They disagree on insight (one MEDIUM, two LOW).

The causal attribution to second-home mortgage credit is not yet secured, for three reasons:
- the exclusion restriction is supported only by bivariate checks and checks on locals;
- the time-invariant instrument is not shown to predict the boom-era surge rather than the level;
- the 30/15 percent aggregation mismatches estimand and counterfactual, and its key inputs are unreported.
Measurement (back-cast classification, unprofiled coverage), unexplained sample attrition and an untested bust mechanism add further uncertainty. All three reviewers judge that the needed work is substantial but feasible within the existing data and design (repair level 2). The recommendation is RESUBMIT.

## Rationale

SCOPE OF THE RECORD. Three reviewers (Econometrician, Data_Scientist, Theorist) completed PRE assessments, two debate rounds and POST assessments. Every call returned OK, so no assessment is missing. No issue was retracted.

Several current issue versions were raised late, or revised in round 2 or in POST, and have zero engagement on their current version: I000001 v2, I000003 v2, I000007 v2, I000013 v2, I000016 v2 and I000022. The round-1 challenges A000009, A000014 and A000015 address earlier versions, and the originators narrowed their issues in response. The current propositions therefore already include those challenges rather than being contradicted by them. I treat the lack of later engagement as untested, not as either confirmation or rebuttal.

STRENGTHS AND BEST-CASE CONTRIBUTION. All three reviewers agree on the core strength. The paper builds a new county-level, property-located measure of second-home purchase originations by merging Equifax first-lien counts with McDash servicing records. Its coverage is far broader than the 21-city or HMDA-based work it cites. The design is a transparent single-instrument 2SLS with a strong first stage (KP F about 100). The paper reports OLS alongside 2SLS, plus state-FE, unweighted and MSA/elasticity variants, and a long pre-2000 house-price placebo (Figures 9-10).

The boom-then-reversal sign pattern is stable across specifications. House prices are 1.608 in 2000-06 and -0.738 in 2006-10; construction employment is 0.742 and -0.870. Effects are concentrated in housing-related outcomes. The strongest credible contribution is a new data series plus well-documented reduced-form boom-bust facts for amenity-exposed counties, with a bounded local causal estimate for vacation-type second-home demand. It is not a national accounting of what caused the boom.

SOUNDNESS: CENTRAL CONCERNS. The reviewers converge on four linked clusters.

(1) Exclusion restriction (I000001, I000007, I000013; refinements in I000014, I000022, I000002). Validity rests on three things:
- bivariate R-squared values below 0.015 against a few boom drivers;
- debt-balance and borrower-location proxies for locals, which footnote 5 concedes do not capture out-of-town buyers' beliefs;
- flat pre-2000 house-price trends.
The post-2000 divergence in Figure 10 is the reduced form itself and cannot separate a second-home mortgage channel from direct amenity-driven outside demand (cash buyers, retirees, tourism). Debate narrowed the consequence. If the restriction fails, the reduced-form facts survive, but attribution to mortgage-financed second-home buying, the default-based reading of the bust and the 30/15 aggregation do not.

The nontradable null (0.016, SE 0.14) does not support validity. Its 95% interval (about -0.26 to 0.29) is wide and reaches nearly to the OLS value of 0.319. The wealth and credit-spillover channels the paper itself cites predict a positive response whether or not the instrument is valid. I000022's benchmarking point is logically sound, but its originator lowered confidence to 4.5 because subprime share is already a control. It is a refinement, not a separate decisive concern.

(2) Level versus change (I000020, I000021). The instrument is time-invariant (2000-2010 correlation 0.97). It is used in a level first stage on the 2000-06 average share, while the paper's mechanism and counterfactual concern the boom-era surge. No first stage on the change in share, and no first stage by period, is reported. A000019 formalizes the problem. The IV estimate equals the true effect only under a proportionality condition between the instrument's covariance with the change and its covariance with the level. It also absorbs a common-shock term, so the design behaves like differential exposure to any post-2000 aggregate shock. This is unrebutted, and it can be tested with existing data.

(3) Aggregation (I000003, I000010, I000016; scope in I000018). The 30/15 percent headline applies a cross-sectional level coefficient to within-county share changes. Those changes are never reported. The aggregation extrapolates a vacation-county local effect to large counties that the text itself says the instrument does not explain (Miami, Phoenix, Los Angeles). It uses the largest full-sample (weighted) estimate. Its 6-57 and 6-23 percent ranges reflect only sampling error. The abstract and introduction say about 30 percent where Section 3.3 says 32, and the introduction drops the words 'house prices' from the 30/15 sentence.

After A000015, the reviewers agreed that the implied housing-unit-weighted share change of about 5-6 pp (4/0.742 and 10/1.608, which I verified) is not shown to be inconsistent with the 21-to-36 percent rise in Figure 1. The two series are weighted differently. The residual issue is an unreported, uncheckable input, not a demonstrated error.

(4) Measurement and sample (I000004, I000008, I000015, I000009).
- Pre-2005 second-home status is back-cast from 2005 first-lien counts (footnote 3). This creates survivorship and misclassification that plausibly correlate with local appreciation, which is the outcome.
- The 2+ first-lien rule mixes investors with second homes and omits cash purchases.
- CRISM coverage of about 60 percent is not profiled by county or year.
- The share and the instrument are absent from Table 2.
- Table 2 has N=1,220. Reviewers report regression Ns of about 1,108-1,119, but 1 percent two-tail trimming should leave about 1,196. The roughly 80-110 missing counties are unexplained and may be selected on CRISM coverage. I could not inspect Tables 3-5 directly in the supplied text, so this relies on the reviewers' consistent reading.

SECONDARY CONCERNS. The bust and overhang interpretations (I000011, I000017, I000006) do not condition on boom intensity. The bust-to-boom coefficient ratios (about -0.46 for prices, -1.17 for construction) could arise from generic mean reversion or overbuilding. The 'empirical support' for the overhang hypothesis relies on 2000-14 results that are not shown.

Specification sensitivity (I000005) is real but partly a documentation issue. HPI estimates are 0.966 unweighted, 1.608 weighted, 1.790 with state FE and 2.503 in the MSA sample. Reviewers disagree on whether the Table 10 'state FE' note is a typo. The Theorist infers a typo from R-squared values. The Data_Scientist notes that weighted and unweighted R-squared values are not comparable. This remains unresolved and only the author can clarify it. Reporting inconsistencies (I000012, I000019) are minor: household versus housing-unit weights, the duplicated Table 2 row label, the Eq. (3) sign convention, a pre-2000 construction-trend claim that is not plotted, results 'available upon request', and unreported cluster counts.

STATED NOVELTY. The three POST assessments agree on every domain: empirical MEDIUM, methodological LOW, theoretical NONE, policy LOW. Empirical novelty rests on the new measurement and descriptive facts. Methodologically, the CRISM merge is a data-construction step and the 2SLS is conventional. There is no model or mechanism test. The policy-relevant magnitude is the contested partial-equilibrium aggregation.

INSIGHT. The reviewers disagree. The Econometrician rates it MEDIUM: a clear, easily understood boom-reversal pattern and instrument. The Data_Scientist and Theorist rate it LOW: the paper does not separate mortgage credit from amenity demand or generic reversal, and the overhang label is asserted rather than tested. I record this as a split, leaning LOW-to-MEDIUM, without resolving it by counting votes.

REPAIR SCOPE. All three reviewers assess level 2. Substantial new analysis is needed within the existing data and design, and no different paper is required. The results of that work could shrink the headline magnitudes.

VERDICT. The data contribution and reduced-form facts are credible. The causal attribution to second-home mortgage credit and the quantitative headline are not yet established. The required checks are feasible with existing data. This calls for RESUBMIT, not acceptance (the central attribution is unsecured) and not rejection (the core contribution survives and repair does not require a different paper).

## Author letter

Dear Author,

Thank you for a clearly written paper on an important question. The reviewers were unanimous that the main asset is the new county-level, property-located measure of second-home purchase originations built from CRISM. They also valued the transparent 2SLS design with a strong first stage and the coherent boom-then-reversal pattern in house prices and construction employment, concentrated in housing-related outcomes. These are useful contributions. The reviewers also concluded that the paper's causal attribution to second-home mortgage credit, and the 30/15 percent headline, are not yet supported by the evidence shown. We invite a substantial revision.

The main concerns are as follows.

1. Exclusion restriction. The vacation share plausibly predicts amenity-driven demand from non-residents, including cash buyers, retirees and tourism. That demand could raise and then reverse prices and construction without operating through mortgage-financed second-home originations. Your current checks do not rule this out:
- bivariate R-squared values, which are not conditional balance tests;
- debt behaviour of locals, which footnote 5 acknowledges does not capture out-of-town buyers;
- flat pre-2000 trends, which cannot rule out a shock that switches on after 2000.
The post-2000 divergence in Figure 10 is the reduced form. If you cannot separate these channels, please state the estimand as the effect of amenity-driven outside demand, of which mortgage-financed second homes are one measured component. Please also drop or qualify the argument that the nontradable and other-employment nulls support validity. They are imprecise, and the wealth and credit channels you cite predict positive effects whether or not the instrument is valid.

2. Level versus change. The instrument is time-invariant and enters a level first stage on the 2000-06 average share. Your mechanism and counterfactual, however, concern the boom-era increase. Please show whether the vacation share predicts the 2000-01 to 2005-06 change in share. A county-year specification with the instrument interacted with year, or with the national share, would separate level exposure from the surge.

3. Aggregation. The 30/15 percent figures apply a level coefficient to within-county changes that are never reported. They extrapolate a vacation-county local effect to large counties the instrument does not explain, and they report only sampling uncertainty. Please:
- report the county share-change distribution, weighted and unweighted;
- reconcile it with the Figure 1 series;
- align the coefficient with the counterfactual;
- scope the result to the identified complier group;
- resolve the 30 versus 32 percent inconsistency.

4. Measurement and sample. Please document:
- the pre-2005 back-casting and whether loans must survive to 2005;
- CRISM coverage and match rates by county and year;
- the investor versus second-home distinction and the omission of cash purchases.
Please also add the share and the instrument to Table 2. Explain the attrition from 1,220 counties to the regression samples, which appears larger than 1 percent two-tail trimming implies. Report untrimmed, winsorized and common-sample estimates.

5. Bust mechanism. The bust coefficients regress on the same 2000-06 share and do not condition on boom intensity. Their pattern is consistent with generic mean reversion or overbuilding. Please either test the leverage, default or overhang channel directly or soften the language. Please also include the 2000-2014 results you currently cite but do not show.

6. Specifications and reporting. Please:
- clarify the weighting and fixed effects in each table (the Table 10 note mentions state FE);
- reconcile household versus housing-unit weights;
- fix the duplicated Table 2 row label and the Eq. (3) sign convention;
- plot the pre-2000 construction-employment trends you describe;
- report the number of state clusters;
- include the results marked 'available upon request'.

The reviewers believe these analyses are feasible with your existing data. They may reduce the headline magnitudes, but they would put the paper's empirical contribution on much firmer ground.

## Revision path

1. Identification of the surge. Report the reduced form of outcomes on the vacation share. Report first stages on the 2000-01 to 2005-06 change in the second-home share and by period. Add a county-year event-study or panel with county and year effects, with the instrument interacted with year or with the national second-home share.

2. Exclusion restriction.
- Replace bivariate R-squared checks with conditional balance coefficients and standard errors.
- Add omitted-variable or plausibly-exogenous sensitivity bounds benchmarked to first-stage strength.
- Add controls or proxies for retiree, tourism, vacation-construction and cash or out-of-town purchase demand.
- Re-estimate leaving out the top vacation counties.
- Use pre-specified placebo outcomes.
- If the second-home mortgage channel cannot be separated from amenity demand, reframe the estimand accordingly.

3. Falsification claim. Remove the claim that the nontradable and other-employment nulls validate the instrument, or support it with confidence intervals and power analysis.

4. Measure audit.
- Add the second-home share and vacation share, with 2000-01 and 2005-06 levels and changes, to Table 2.
- Report CRISM coverage and match rates by county and year.
- Test the sensitivity of the 2005 back-casting, including survivorship and a restriction to 2005 and later originations.
- Show robustness to alternative definitions (investor versus second home) and, if possible, validate against HMDA or deed data.

5. Sample. Provide a sample-flow table from 1,220 counties to each estimation sample. Report untrimmed, winsorized and common-sample estimates.

6. Aggregation. Rebuild Section 3.3 so the coefficient matches the counterfactual share change. Report the county share-change distribution and bridge it to Figure 1. Include specification uncertainty: weighted, unweighted, FE and MSA estimates. Scope the result to the vacation-county local effect, state a single consistent headline number, and reduce its prominence in the abstract.

7. Bust mechanism. Condition the bust equations on boom intensity, or test the leverage and default channel with loan-level performance. Show the 2000-2014 results, and temper the overhang and reverse-causality language unless it is tested.

8. Reporting. Clarify which specification each table reports and correct the Table 10 and Table 11 notes. Reconcile household versus housing-unit weights, fix the Table 2 label and the Eq. (3) sign, plot the pre-2000 construction trends, report cluster counts, include results 'available upon request', and describe replication access.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The paper contributes a valuable new county-level measure of second home buying and a clear pattern of boom and bust. The main econometric weakness is that causal identification relies on a time-invariant cross-sectional instrument. Beyond the bivariate balance plots and the debt-balance proxy, the paper offers no evidence on the exclusion restriction. A second weakness is that the key supporting evidence (the null effects on other employment) is uninformative. Third, the aggregate attribution mixes cross-sectional level effects with a time-series counterfactual, and its numbers are not reconciled. Estimates also vary materially across weighting and sample choices. The reduced-form and first-stage patterns are credible as facts. Stronger identification checks and a narrower interpretation would make the work publishable as essentially the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard county-level 2SLS with a predetermined cross-sectional instrument. The data merge is useful but is a data contribution, not a methodological advance. The validity checks are standard balance and pretrend plots. |
| empirical | MEDIUM | The paper builds county-level second home origination shares by property location. It merges credit-bureau counts of borrower first liens with servicing-record addresses. It then documents boom-bust patterns in house prices, construction employment and delinquency. Both the measurement and the broad coverage are new relative to the 21-city and HMDA-based studies the paper cites. The causal interpretation is less secure, so the empirical value rests mostly on the new measurement and the descriptive facts. |
| theoretical | NONE | There is no model or theoretical development. The paper cites others' theories (Rognlie et al.; Piazzesi and Schneider) but does not extend or test mechanisms. |
| policy | LOW | The paper offers evidence on how nonprimary-residence lending contributed to the boom and bust, which is relevant to mortgage-risk monitoring. It makes no policy analysis or counterfactual policy evaluation. The aggregate shares are partial-equilibrium and fragile. |

Insight: MEDIUM — The paper gives a clear boom-then-reversal pattern, with gains in 2000-2006 largely offset in 2006-2010 and persistent construction losses. It also shows the effects are concentrated in the housing sector. The intuition for why a predetermined amenity instrument isolates second home demand is accessible. Mechanisms are asserted rather than tested, so the illumination is bounded.
Repair scope: 2 — The data and design can stay. Substantial new analysis is needed within the existing data: a reduced-form event-study with time-varying controls, tests of alternative channels for the instrument, an audit of the second-home measure, redone aggregation, and a reconciled robustness section. These checks could weaken the headline estimates but do not require a different paper.
Revision path: (1) Present the reduced form (vacation share on outcomes by year) and first stage together as an event-study. Add controls for plausible vacation-specific shocks: retiree and baby-boomer demand, cash and out-of-town purchases, tourism and amenity-driven wealth. Add placebo tests using non-mortgage outcomes. (2) Report conditional rather than bivariate balance tests of the instrument against the boom drivers, with coefficients and standard errors. (3) Drop the claim that null nontradable and other employment effects support validity, or support it with confidence intervals and power. (4) Audit the second-home measure: match rates, the effect of the 2005 back-casting, the investor-versus-second-home distinction, and cash purchases. Show robustness to alternative definitions and to levels rather than shares. (5) Redo the aggregation so that the estimand matches the counterfactual (level versus change). Reconcile the arithmetic, and reduce its prominence. (6) Reconcile the weighted, unweighted, MSA and state-FE results. Justify or remove the trimming of dependent-variable tails. Correct the table notes. Include the results currently marked 'available upon request', especially the 2000-2014 results that support the overhang claim.

### Data_Scientist: OK

Verdict: RESUBMIT
The paper builds a county-level measure of second home origination shares from CRISM, which links credit bureau and servicing data, and instruments it with the 2000 Census vacation share. The main findings are a boom-then-bust pattern: faster 2000-2006 growth in house prices and construction employment, then sharper 2006-2010 declines. The first stage is strong (Kleibergen-Paap F around 100) and the results are stable across several specifications. The central causal claim depends on an exclusion restriction that is only partly tested, and the shown tests are mostly bivariate and aimed at local residents rather than the out-of-town buyers who drive the share. The treatment variable is built from imperfect credit-bureau timing (pre-2005 originations classified using 2005 data) and from a partial-coverage mortgage sample. Outcome-based trimming and unexplained sample attrition add further doubt. The 30%/15% aggregation applies a vacation-county local estimate to a national counterfactual. These problems call for substantial work within the existing data and design, not a new paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The instrument (2000 vacation housing share) is a sensible, new use of a predetermined variable, and the data merge is useful. Otherwise the estimation is standard 2SLS with conventional validity checks. |
| empirical | MEDIUM | The paper offers a new county-level measure of second home buying that combines credit-bureau counts with servicing-record property locations, and it traces effects on construction employment, prices, and delinquency over boom and bust. This goes beyond a 21-city panel and HMDA-based studies, although the measurement is unvalidated. |
| theoretical | NONE | The paper has no model or theoretical development. It links results to the overhang hypothesis only by interpretation. |
| policy | LOW | The paper offers a bounded descriptive implication that second-home and investor lending amplified volatility. No policy analysis or counterfactual policy is evaluated. |

Insight: LOW — The framing is clear. The boom gains reversing in the bust, and the 2000-2010 net effects (negative for construction employment, zero for prices), make a coherent narrative that is tied to the overhang hypothesis. But the paper does not separate mechanisms such as leverage and default, out-of-town demand, or overbuilding. Much of the interpretation is asserted rather than shown. The conceptual contribution is limited because there is no model and the exclusion argument rests on indirect proxies.
Repair scope: 2 — Needed work is substantial but within the existing data and design: validating the second-home measure, conditional balance and falsification tests for the instrument, untrimmed and common-sample robustness, a bust specification controlling for boom size, and a recast aggregation exercise with clear caveats. None of this requires a different paper.
Revision path: (1) Validate the CRISM second-home measure against HMDA or deed-based data, report coverage and loan counts by county, and show sensitivity to the pre-2005 classification. (2) Strengthen the exclusion argument with conditional balance tests, reduced-form regressions, placebo outcomes, and an assessment of out-of-town cash or non-mortgage demand. (3) Report results without outcome-based trimming (untrimmed and winsorized, common sample) and explain the attrition from 1,220 to about 1,110 counties. (4) Re-estimate bust-period effects controlling for boom growth and, if possible, use second-home loan performance to support the default channel. (5) Reframe the 30%/15% aggregation as an illustrative partial-equilibrium bound with an explicit LATE caveat. (6) Show all results currently available only on request, correct table notes and labels, and document replicability.

### Theorist: OK

Verdict: RESUBMIT
The data contribution is real and the empirical design is thoughtful. The main causal claim relies on a single geographic instrument whose exclusion restriction is supported only by bivariate R² comparisons and a placebo on pre-2000 house-price changes. The instrument plausibly affects outcomes through other amenity-demand channels. The 'second home buying' treatment is a share-based, imperfectly measured object. The headline aggregation (30 percent and 15 percent) extrapolates a vacation-county LATE to the whole country and mixes a level coefficient with a change counterfactual. The bust and overhang interpretations also overreach. These problems call for meaningful but feasible repair, not a new paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The CRISM merge (credit-bureau property counts plus servicing-record location) and the use of the 2000 Census vacation share as an instrument are useful, bounded ingredients. The instrument's validity is argued rather than established, and the econometrics are standard 2SLS. |
| empirical | MEDIUM | The paper provides new county-level facts on second-home origination shares with broad coverage and links them to boom and bust outcomes, including employment and delinquency. The scope goes beyond prior work that used 21 cities or HMDA, which underreports second homes. The causal reading rests on a contestable instrument. |
| theoretical | NONE | There is no formal model. The overhang and leverage interpretations are borrowed from other work and are not derived or tested against alternative mechanisms. |
| policy | LOW | The paper implies second-home credit contributed to volatility, but it offers no policy analysis and the aggregate implications are heavily caveated. |

Insight: LOW — The paper makes the useful observation that the effects on housing are concentrated and reversed in the bust. It offers little economic explanation of why second-home credit rather than general amenity-driven demand generates the results. The mechanism, whether leverage, speculation or demand, is asserted rather than tested, and the reversal is interpreted loosely as an 'overhang'.
Repair scope: 2 — Substantial additional work is needed within the existing data. This includes reduced-form and instrument-validity diagnostics, treatment-measurement checks (volume versus share, classification), re-derivation of the aggregation, and reframing of the bust interpretation. It would not require a different paper.
Revision path: (1) Report the reduced form (outcomes on vacation share) and test the exclusion restriction more convincingly: control for or interact with retiree inflows, income growth, tourism and vacation-housing construction, and show results excluding the top vacation counties or within-region. (2) Separate second-home volume from the share ratio, and show robustness to the denominator (primary-purchase originations) and to the pre-2005 classification rule. (3) Rebuild the aggregation so the regressor (a level over 2000-06) matches the counterfactual (a change), reconcile the national share rise in Fig 1 with the county-level implied change, and discuss that the LATE is identified from amenity counties only. (4) Qualify the bust results as conditional on boom intensity, and test the leverage or default channel directly. (5) Provide Table 2 statistics for the share and the instrument, fix the inconsistencies in the numbers, and discuss inference with state clustering and spatially correlated coastal counties.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The paper offers a useful new county-level measure of second-home buying and a credible reduced-form boom-bust pattern in vacation-exposed counties. The debate left the central causal attribution under-identified in three ways. First, the instrument is a time-invariant exposure shifter used in a level first stage, and no evidence shows it predicts the boom-era increase. It may therefore capture exposure to any post-2000 national shock or to amenity-driven outside demand, which pre-2000 trends cannot rule out. The null effects on nontradable and other employment cannot discriminate between these readings either, because the housing-wealth channels predict a positive response under both. Second, the 30/15 percent aggregation applies a level coefficient to within-county changes, whose distribution is never reported. It also extrapolates a vacation-county local effect to large counties that the instrument explains poorly. This matters more now that the debate has narrowed the claim that the implied 5-6 pp share change is inconsistent with the Figure 1 series. What remains is that the omitted input blocks any check of the headline numbers. Third, measurement and sample issues are unresolved. These include the back-cast classification, unvalidated CRISM coverage, unexplained attrition of roughly 80-110 counties, and outcome-based trimming. Estimates are also sensitive to weighting and sample. None of this defeats the descriptive facts or the new data. The attribution to second-home mortgage credit, the quantitative headline and the bust mechanism are not yet established. This is meaningful repair within the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard county-level 2SLS with a predetermined, persistent cross-sectional instrument (the 2000 vacation share, correlation 0.97 with the 2010 share). Merging credit-bureau lien counts with servicing-record locations is a data-construction contribution, not an inferential advance. The validity checks are bivariate balance plots and pre-2000 trend plots. |
| empirical | MEDIUM | The county-level second-home origination share by property location, built from CRISM, has much broader coverage than the 21-city panel or HMDA-based work the paper cites. The paper documents a boom-then-reversal pattern in house prices, construction employment and delinquency, concentrated in housing-related outcomes. The measure is not validated, and the causal reading is contested. The value lies mainly in the new measurement and the descriptive facts. |
| theoretical | NONE | There is no model or mechanism test. The overhang and leverage interpretations are borrowed from other work and are not derived or tested against alternatives. |
| policy | LOW | The paper suggests that second-home lending amplified boom-bust volatility. The only policy-relevant magnitude is a partial-equilibrium aggregation (30%/15%) whose inputs are unreported and whose estimand does not match the counterfactual. No policy analysis is offered. |

Insight: MEDIUM — The boom-then-reversal pattern is clear: housing-sector gains in 2000-06 are largely or more than offset in 2006-10, with persistent construction losses and no significant effect on non-housing employment. The amenity-based instrument is easy to understand. The debate shows that the paper does not separate mortgage-financed second-home credit from general amenity-driven outside demand. It also never shows that the instrument predicts the surge in buying rather than the level. This limits how much the identification explains.
Repair scope: 2 — The data and design can stay. Substantial new analysis is needed within the existing data: a first stage and reduced form on the change in share, a period or event-study specification, conditional balance and sensitivity bounds, a measure audit, a sample-flow reconciliation, untrimmed and common-sample estimates, and a rebuilt aggregation. These checks could weaken the headline magnitudes but do not require a different paper.
Revision path: (1) Report the reduced form and first stage by period (event-study or county-year panel with the instrument interacted with year or the national share). Add a first stage on the 2000-01 to 2005-06 change in share. This tests whether the instrument predicts the surge or only the level. (2) Address the exclusion restriction with conditional balance coefficients and standard errors, sensitivity or plausibly-exogenous bounds scaled to first-stage strength, controls for retiree, tourism and vacation-construction demand, a proxy for cash or out-of-town purchases, and leave-out of the top vacation counties. State the estimand honestly as amenity-driven outside demand if these cannot be separated. (3) Drop the claim that the nontradable and other-employment nulls validate the instrument, or support it with confidence intervals. (4) Audit the second-home measure: report match rates and county coverage by year, the effect of the 2005 back-casting and survivorship, the investor versus second-home distinction, and robustness to alternative definitions. Add the share and instrument to Table 2. (5) Reconcile the sample counts, from 1,220 counties to the regression Ns of about 1,110, and show untrimmed, winsorized and common-sample estimates. (6) Rebuild the aggregation so the coefficient and the counterfactual share change match. Report the county Δshare distribution, weighted and unweighted, and bridge it to Figure 1. Scope the result to the vacation-county LATE, explain the 30 versus 32 percent inconsistency, and reduce its prominence. (7) Clarify the weighted, unweighted, state-FE and MSA comparisons and correct the table notes (Table 10 FE note, Table 2 label, weights). Include the results marked 'available upon request', especially 2000-2014. Control for boom size in the bust equations or temper the overhang and default language.

### Data_Scientist: OK

Verdict: RESUBMIT
The new county-level measure of second-home buying and the strong first stage give a useful empirical contribution, and the boom-bust sign pattern is stable across the weighted, unweighted, state-FE and MSA variants. The causal attribution to second-home mortgage credit and the 30%/15% aggregation are not secured. The instrument is time-invariant and is validated by bivariate checks, while the claim and counterfactual concern the within-county surge. Debate narrowed some points. The surviving damage is to attribution and magnitudes. The reduced-form boom-bust facts for vacation-exposed counties largely survive, and the Table 10 note issue is partly a reporting ambiguity. From a data-construction standpoint, the main unresolved items are the unvalidated back-cast and coverage-limited share, unreported share distribution and reconciliation to Figure 1, unexplained roughly 100-county attrition, and outcome-based trimming. All of these are checkable with existing data, so the paper remains substantially the same after repair, which supports RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard county-level 2SLS. The instrument, the 2000 Census vacation share, is a sensible predetermined variable but is conventional. The CRISM merge of credit-bureau lien counts with servicing-record property location is a data-construction step. It is not a new estimator or identification technique. Validity checks are bivariate balance plots and pre-2000 HPI trends. |
| empirical | MEDIUM | The paper builds a county-level measure of second-home purchase originations located by property. It covers far more of the US than the 21-city or HMDA-based work the paper cites. It documents boom-bust patterns in prices, construction employment and delinquency. The measure is unvalidated (back-cast, 60% coverage, 2+ lien rule) and the causal reading is contestable. The novelty therefore rests mainly on the new measurement and the descriptive facts. |
| theoretical | NONE | There is no model. The overhang and leverage interpretations are borrowed from other work and are not derived or tested against alternative mechanisms. |
| policy | LOW | The 30%/15% aggregation is the only policy-relevant magnitude. It is partial equilibrium, rests on a level-versus-change mismatch, and carries a wide 6-57% range. No policy counterfactual is analyzed. |

Insight: LOW — The boom-then-reversal pattern, with the net 2000-10 construction loss and effects concentrated in housing, is a clean narrative. The paper does not separate second-home mortgage credit from amenity-driven outside demand, from generic boom-bust mean reversion, or from overbuilding. The overhang reading is asserted, not tested. Reconciling the national share series with the county-level implied share change is never attempted, so the data do not illuminate the mechanism much.
Repair scope: 2 — The repair needs substantial new analysis on existing data. This includes validating the CRISM share and reporting its county distribution and coverage. It also includes reconciling the county series with Figure 1 and the sample flow from 1,220 to about 1,110. Further work is a common-sample, untrimmed and winsorized robustness set, reduced-form and period-specific first stages with placebo outcomes, bust specifications conditioned on boom size, and a recast aggregation. None of this requires a different design or paper, but results may move.
Revision path: (1) Report the county-level second-home share and its 2000-01 to 2005-06 change, weighted and unweighted, in Table 2. Reconcile it with the Figure 1 aggregate series, including CRISM coverage by year and county. (2) Document the pre-2005 back-casting: whether loans must survive to 2005, sensitivity to restricting to 2005+ originations, and validation against HMDA or deed data. (3) Provide a sample-flow table from 1,220 to the estimation samples, and show estimates on a common untrimmed sample and a winsorized sample. (4) Add reduced-form, by-period and change-in-share first stages, conditional balance coefficients with standard errors, placebo outcomes, and leave-out of top vacation counties. Address cash and out-of-town amenity demand. (5) Re-estimate the bust equations conditional on boom intensity, or test the leverage and default channel directly. (6) Recast the 30%/15% aggregation so the estimand matches the counterfactual. Present it as a bounded, local illustration, fix the 30 versus 32 inconsistency, and include specification uncertainty. (7) Fix table notes (Table 10 FE note, Table 2 label, weights described as households versus housing units, the 10,000 households versus housing units threshold), show results currently 'available upon request', and describe replication access.

### Theorist: OK

Verdict: RESUBMIT
The new county-level second-home measure and the boom-bust facts for vacation-exposed counties are a useful empirical contribution, and the first stage is strong. The causal and quantitative claims are not secured. The instrument is a time-invariant level characteristic, and its exclusion restriction is supported only by bivariate balance plots, locals' proxies and imprecise nulls. The reduced-form divergence after 2000 is equally consistent with direct amenity demand or with exposure to other post-2000 shocks. The debate narrowed this concern. The boom-bust facts survive as descriptive, but attribution to second-home mortgage credit does not follow. The 30/15 percent aggregation applies a level coefficient to a change and extrapolates a local effect. Its key input, the county share-change distribution, is never reported. I accept the point that the 5-6 pp implied change versus the Figure 1 rise could reflect different weighting, so I treat it as an unreported input rather than a demonstrated inconsistency. The bust and overhang readings are not distinguished from generic mean reversion. These weaknesses call for substantial repair within the same data and design, not a different paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard county-level 2SLS with a predetermined amenity instrument. The CRISM merge is a data-construction contribution. The debate showed the identifying variation is a time-invariant level instrument. It is not shown to predict the boom-era change in shares. It also behaves like differential exposure to post-2000 aggregate shocks, which limits the methodological advance. |
| empirical | MEDIUM | The paper builds a county-level measure of second-home origination shares by property location. It merges credit-bureau first-lien counts with servicing-record addresses. It then documents boom-then-bust patterns in prices, construction employment and delinquency across roughly 1,100 counties. That coverage goes beyond the 21-city and HMDA-based studies the paper cites. The measure is not externally validated, and its causal reading is contested in the debate, so the novelty rests mainly on the new measurement and descriptive facts. |
| theoretical | NONE | There is no model or derivation. The overhang and leverage interpretations are cited from other work and are not developed or tested against alternative mechanisms. |
| policy | LOW | The paper implies that nonprimary-residence lending amplified volatility. The only policy-relevant magnitude is a partial-equilibrium 30/15 percent attribution, which rests on a level-versus-change mismatch and a local effect extrapolated nationally. No policy evaluation is attempted. |

Insight: LOW — The boom gains reversing in the bust, with a net negative decade effect for construction employment, make a clear descriptive pattern. The paper does not explain why mortgage-financed second-home demand, rather than general amenity-driven outside demand or mechanical boom-bust reversal, generates it. The debate showed that the bust-to-boom coefficient ratios (about -0.46 for prices and -1.17 for construction) are what a generic boom-bust process would produce. The 'overhang' label is asserted, not tested.
Repair scope: 2 — The data and design can stay. Substantial new analysis is needed within the existing data: reduced-form and period-specific or change first stages, tests for amenity and cash-buyer channels, boom-conditioned bust estimates, a validated and documented share measure with Table 2 statistics, a reconciled aggregation, and untrimmed or common-sample estimates. None of this requires a different paper, but it could shrink the headline claims.
Revision path: (1) Report the reduced form of outcomes on the vacation share, ideally as a county-year event study. Show a first stage on the 2000-01 to 2005-06 change in the second-home share, and by period, to separate level exposure from the surge. (2) Test the exclusion restriction against amenity-driven outside demand. Use proxies for retiree, cash and tourism demand, leave out the top vacation counties, and run placebo outcomes. Replace unconditional R-squared balance checks with conditional coefficients and plausibly-exogenous or omitted-variable sensitivity bounds benchmarked to first-stage strength. (3) Drop the claim that null nontradable and other-employment effects validate the instrument, or support it with confidence intervals and power. (4) Report summary statistics for the share and the instrument. Document CRISM coverage and match rates by county and year. Validate the 2+ first-lien measure and the pre-2005 back-casting against an external source, with alternative definitions. (5) Re-estimate the bust equations conditional on boom intensity. Test the leverage or default channel directly with loan-level performance. (6) Recast the 30/15 percent aggregation so the estimand matches the counterfactual. Report the county share-change distribution (weighted and unweighted) and bridge it to Figure 1. Scope it explicitly to the vacation-county complier group and state a single headline number (30 versus 32). (7) Explain the attrition from 1,220 to about 1,110 counties. Show untrimmed, winsorized and common-sample estimates. Clarify the weighting and fixed-effect specification in each table and fix the labels. Include the results currently 'available upon request'.

## Current issue record

### I000001 / version 2

Originator: Econometrician; stance: MAINTAIN
The exclusion restriction for the vacation-share instrument is not credibly established against the main threat. The instrument is a time-invariant county characteristic that predicts amenity-driven demand from non-residents (retirees, cash buyers, high-income second-home users, tourism) and exposure to post-2000 aggregate shocks (credit expansion, low rates, top-income and boomer wealth gains). These can raise prices and construction in vacation counties and reverse them afterwards without operating through the mortgage-financed second-home origination share. If this holds, beta identifies the effect of amenity-driven outside demand, of which mortgage-financed second-home buying is one measured component. The reduced-form boom-bust pattern for vacation-exposed counties would survive, but the attribution to second-home mortgage credit, the default-based reading of the bust, and the 30/15 percent aggregation would not. The supporting evidence is weak. Balance checks are bivariate R-squared values (about 0.001-0.014), not conditional correlations. Debt-balance and borrower-location checks proxy for locals' expectations, and footnote 5 concedes that out-of-town buyers' beliefs are not captured. Pre-2000 flat trends cannot rule out a common shock that switches on after 2000, and the post-2000 divergence in Figure 10 is the reduced form. The paper reports no reduced-form regressions, no proxy for cash or non-mortgage out-of-town purchases, and no leave-out of top vacation counties.
Vacation counties may have boomed and busted because outside buyers of every kind wanted to be there, not specifically because of second-home mortgages. The paper's checks do not separate these. The boom-bust facts survive, but the claim that second-home mortgage buying caused them is not secured.
Severity: 6.5; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000002 / version 1

Originator: Econometrician; stance: MAINTAIN
The paper treats insignificant 2SLS effects on nontradable and other employment as evidence supporting instrument validity. A null is not a test of the exclusion restriction here. Standard errors are large (for example 0.14 on nontradable employment against a point estimate of 0.016 and an OLS estimate of 0.319), so sizable effects cannot be excluded. The authors also say second home buying could affect broader employment via GE channels. A zero effect on other employment therefore says little about whether the instrument affects construction and prices through other channels. The inference is a non sequitur and is not backed by power or confidence-interval analysis.
Finding no effect on other jobs does not show the instrument is valid. The estimates are too imprecise to rule out meaningful effects.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000003 / version 2

Originator: Econometrician; stance: MAINTAIN
The aggregation exercise does not match the estimand. Equation (1) is a cross-sectional regression of 2000-2006 changes on the 2000-2006 average share. Beta therefore reflects cross-county level differences in shares instrumented by a time-invariant characteristic, and it is a local effect for vacation-driven variation. The counterfactual applies beta to the within-county rise in shares from 2000-01 to 2005-06 and extrapolates to all counties. This ignores that the instrument already predicts high shares in 2000-01, and that the paper never shows the instrument predicts the increase. It also ignores spillovers and national price or credit effects that cross-county differencing removes, so the 30% and 15% attributions are neither identified nor bounded. The county-level share changes that enter the calculation, weighted and unweighted, are not reported. The reported effects (10 vs 14 percent; 56 vs 66 percent) imply a housing-unit-weighted average change of only about 5-6 pp. That cannot be checked against the 21% to 36% national series in Figure 1 without a bridge between the two weighting schemes. The 6-57% and 6-23% ranges reflect only coefficient sampling error, not specification choices. The abstract states 30 and 15 percent without qualification, while Section 3.3 gives 32 percent.
The 30% and 15% figures use estimates from comparing counties as though they described the national rise over time. The county-level share changes behind them are never shown, so readers cannot check the arithmetic.
Severity: 6.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
The second-home measure has several features that could generate error correlated with the instrument. The share is the ratio of purchase loans to borrowers with 2+ first liens one year after origination, so it counts investors and rental buyers as second home buyers, and it excludes cash purchases, which are probably common in vacation areas. The ratio is also sensitive to changes in the denominator. For pre-2005 originations, status is back-cast from 2005 account counts, which makes the measure depend on the survival of mortgages and on later events. The merged CRISM data cover about 60% of the market, and the match rate and coverage by county are not reported. The measure is also used both as the first-stage endogenous variable and as the dependent variable in the F-statistic-based strength argument, so a first stage partly mechanical in vacation counties would not reveal a problem. No sensitivity of results to alternative definitions is shown.
The measure of second home buying may count the wrong buyers and miss cash buyers, and the errors could be larger in exactly the counties the instrument selects.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000005 / version 2

Originator: Econometrician; stance: MAINTAIN
Headline magnitudes are materially sensitive to weighting, sample and specification, and the text dismisses this as 'not statistically different'. HPI coefficients are 1.608 (weighted baseline, Table 3), 1.790 (weighted with state FE, Table 8), 0.966 (unweighted, Table 10) and 2.503 (MSA sample, Table 11). Construction coefficients are 0.742, 0.717, 0.500 and 1.387. The Table 10 and Table 11 notes say state fixed effects are included, whereas the text presents the baseline as having no state FE and describes Table 10 only as an unweighted variant. The reader cannot tell whether the contrasts with Table 3 isolate weighting or sample. If Table 10 includes FE, the right comparison is Table 8, and the weighting effect is larger (1.790 versus 0.966). Likewise Table 11 versus Table 8 is 2.503 versus 1.790 for HPI and 1.387 versus 0.717 for construction. With wide standard errors, failure to reject equality is weak evidence of robustness. The aggregation uses the weighted baseline, the largest of the full-sample estimates. Several results are 'available upon request'. Outcome-based trimming (see I000009) adds further sample dependence.
The estimated effect changes a lot with weighting, fixed effects and sample, and the table notes do not make clear which specification is being compared. The paper's reassurance rests on tests too imprecise to show the estimates are similar.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
Several interpretive claims go beyond the evidence. (i) The 2SLS below OLS comparison is read as showing OLS bias from 'reverse causality', but it is also consistent with heterogeneous effects across counties (a local effect for vacation counties) and with measurement-error or exclusion issues. (ii) The negative 2000-2010 construction coefficient is described as 'empirical support' for the Rognlie et al. overhang hypothesis, but no overbuilding or vacancy measure is analyzed and the 2000-2014 results are 'not shown'. (iii) The 2006-2010 'bust' coefficients regress on the same 2000-2006 share and could partly reflect mechanical mean reversion of boom-period gains and not default behavior of second home borrowers. These should be framed as consistent with, not as evidence for, the stated mechanisms.
Some explanations in the paper are stated more strongly than the data allow.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000007 / version 2

Originator: Data_Scientist; stance: NARROW
The exclusion restriction for the vacation-share instrument is supported only by indirect, mostly bivariate evidence. The vacation share proxies amenity-driven demand from non-residents (cash buyers, retirees, feeder-metro wealth), which could raise 2000-06 prices and construction and reverse them afterwards without operating through mortgage-financed second-home origination. The tests offered are low unconditional R-squared against subprime, PLS, alternative-mortgage and elasticity measures (not benchmarked against the first-stage R-squared of about 0.19), locals' debt balances and borrower-location shares (which footnote 5 concedes do not capture out-of-town buyers' beliefs), and flat pre-2000 HPI trends. The post-2000 divergence in Figure 10 is the reduced form and cannot separate the second-home channel from direct amenity demand. The null on nontradable and other employment is imprecise. If the restriction fails, the 2SLS coefficient identifies an effect of amenity-driven outside demand with mortgage second-home buying as one measured component. The reduced-form facts survive, but the causal attribution to second-home credit, the default-based reading of the bust, and the 30%/15% aggregation do not. No conditional balance coefficients, reduced-form regressions, cash-purchase proxies or leave-out of top vacation counties are reported.
Vacation areas may have boomed and busted because outside buyers of every kind wanted to be there, not because of second-home mortgages. The checks mostly look at locals. The boom-bust facts survive, but the claim that second-home mortgages caused them is not secured.
Severity: 6.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000008 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The treatment variable is built from an imperfect classification that is not validated. Second homes are identified as originations where the borrower has 2+ first-lien mortgages a year later. For originations before 2005, status is inferred from the number of first liens in 2005, when the Equifax portion of CRISM begins. This mixes survivorship (loans refinanced or paid off before 2005 drop out), mistimed ownership, and misclassification. The 2+ first-lien rule also conflates investor and vacation homes, and it misses cash purchases and the borrower's non-first-lien properties. CRISM covers only about 60% of the market (large servicers), so coverage may differ systematically across counties. The denominator is purchase loans in that sample. No county-level loan counts, coverage rates, or external validation (e.g., against HMDA or county deed records) are reported. The 2000-2001 base share used in the counterfactual comes from the same 2005-based classification. Measurement error related to local housing conditions, or varying coverage, would bias both first stage and 2SLS in unclear directions.
The paper's key variable, how many purchases were second homes, is guessed from credit records, and for early years from records taken later. It is not checked against another source.
Severity: 6.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The sample is trimmed on the dependent variables: 1% from each tail of each outcome is dropped, so the sample differs by column (N from 1,109 to 1,119). Trimming also loses roughly 100 of the 1,220 counties in Table 2 beyond what 2% trimming implies, and this attrition is not explained. In a boom-bust study the extreme counties (e.g., fast-booming or fast-collapsing sand-state areas) are the relevant variation. Truncating on the outcome is endogenous selection and can bias IV coefficients. No results are shown with untrimmed, winsorized, or common-sample data. Weighting by housing units concentrates influence on large counties, and the unweighted estimates are materially smaller (HPI 0.97 versus 1.61, construction employment 0.50 versus 0.74), although they are described as 'not statistically different'.
Dropping the most extreme counties on each outcome could remove exactly the places where the boom and bust were largest, and this could change the answers.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The headline claim that second home buying 'could explain about 30 and 15 percent' of the 2000-2006 run-ups rests on a partial-equilibrium aggregation that extrapolates beyond what the identification supports. The IV estimate is a local effect for counties whose second-home shares are moved by the vacation share, and these are not the high-share large metros (Las Vegas, Phoenix, Miami). The coefficient is estimated on cross-county differences in the average 2000-2006 share level but is applied to within-county changes from the 2000-2001 to the 2005-2006 share. The sum of county-level effects ignores cross-county reallocation of demand and financial-system spillovers, which the text acknowledges. The counterfactual levels for 2000-2001 use the 2005-based classification. The 6-57% range reflects only coefficient sampling uncertainty (90% intervals). Headline numbers in the abstract, introduction, and conclusion overstate precision, and the text is inconsistent (32 versus 'about 30' percent).
The 'second homes explain 30% and 15% of the boom' figure stretches local estimates from vacation counties into a nationwide claim. It should be presented as a rough, bounded illustration.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The 2006-2010 'bust' effects are estimated by regressing post-2006 changes on the 2000-2006 second-home share, without controlling for the size of the preceding boom. Since the instrument raises 2000-2006 growth, the bust estimates capture the combined effect of a larger boom (mean reversion, overbuilding, price-level overhang) and any second-home-specific channels such as higher default. The delinquency outcome covers all properties in the county, not second-home loans. The manuscript attributes the bust to second home loans' high defaults (citing other papers) but provides no channel tests. The finding that the bust 'dominates' for construction employment over 2000-2010 and 2000-2014 (the latter 'not shown') is used to support the overhang hypothesis, yet the same pattern would arise from any boom-inducing shock. The reading of OLS > 2SLS as reverse causality is also asserted without testing, with no Hausman test reported and no consideration of heterogeneous local effects.
The bust results may simply reflect that a bigger boom is followed by a bigger bust, not that second-home loans specifically caused it.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000012 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Several claims or reporting details are not backed by shown evidence or are internally inconsistent. (1) The introduction says trends in both house prices and construction employment are essentially identical before 2000, but only HPI is plotted (Figures 9-10). (2) Results for 2000-2014 and the 2006-2010 unweighted comparison are 'available upon request' (footnotes 8-9). (3) The Table 10 note says state fixed effects are included, although the table is described as the unweighted baseline without state FE. Table 11 notes also mention state FE. (4) Table 2 labels the 2006-2010 construction row as 2000-2006. (5) Section 3 says observations are weighted by households in the 2000 Census, whereas table notes and Figure 2 say housing units. (6) In Eq. (3) the counterfactual is defined as fitted minus beta times the share change, so the numerator (counterfactual minus fitted employment) is negative as written. The sign and the fitted-versus-actual denominator should be stated explicitly. (7) The data are proprietary (CRISM), and no code or replication access is described.
A few statements are not backed by the tables shown. Some table notes, weights and formulas do not match the text, which makes the evidence harder to check.
Severity: 3.0; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000013 / version 2

Originator: Theorist; stance: NARROW
The exclusion restriction is not credibly established against amenity-driven outside demand. The vacation share of housing predicts non-resident demand (retirees, high-income second-home users, tourism, cash buyers, vacation-unit construction). It also loads on post-2000 aggregate shocks (credit expansion, falling rates, top-income and boomer wealth growth). These can raise prices and construction in vacation counties directly, and reverse afterwards, without operating through the mortgage-financed second-home origination share. If so, beta identifies the effect of amenity-driven outside demand, of which mortgage-financed second-home buying is one measured component. The reduced-form boom-bust pattern for vacation-exposed counties would survive. The attribution to second-home mortgage credit, the default-based reading of the bust, and the 30/15 aggregation would not. The evidence offered is bivariate R-squared values (about 0.001-0.014), locals' debt and borrower-location proxies (footnote 5 concedes these do not capture out-of-town buyers' beliefs), and flat pre-2000 HPI trends. Pre-2000 flatness cannot rule out a shock that switches on after 2000, and the post-2000 divergence in Figures 9-10 is the reduced form. The paper reports no reduced-form regressions, no controls or proxies for retiree, tourism or cash demand, and no leave-out of top vacation counties.
Vacation counties may have boomed and busted because outside buyers of every kind wanted to be there, not specifically because of second-home mortgages. The paper's checks do not separate these. The boom-bust facts survive, but the claim that second-home mortgage buying caused them is not secured.
Severity: 6.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000014 / version 1

Originator: Theorist; stance: MAINTAIN
The tests of expectations and other confounders measure the wrong population and rely on weak diagnostics. Locals' debt balances and borrower-location second-home shares say little about the beliefs of out-of-town buyers, who supply the second-home demand identified by the instrument. The author concedes this in footnote 5. Unconditional R² near zero is not evidence of conditional independence, and the paper does not report instrument coefficients conditional on the full covariate set. The nontradable and other-employment 'falsification' relies on insignificance. The nontradable standard error is 0.14, so the 95% CI (about −0.26 to 0.29) is close to the OLS estimate of 0.319 and cannot rule out meaningful effects.
The checks look at what locals did, but second-home demand comes from outsiders, and non-significant results on other employment are too imprecise to count as proof.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Theorist; stance: MAINTAIN
The treatment variable is a ratio (second-home purchase originations / all purchase originations) within CRISM, which covers about 60% of the market. The ratio mixes numerator and denominator movements, so local primary-purchase activity enters mechanically. Second-home status is inferred from 2+ first liens a year later, so it conflates second homes with rental investors, and for pre-2005 originations it is derived from 2005 counts. This creates survivorship and misclassification that may correlate with vacation share and local conditions, which violates classical measurement-error logic for IV. The effect of a 'share' on the level of activity is also not interpretable in terms of volume, and the paper does not report the share's summary statistics (the second-home share and the vacation share are absent from Table 2).
The key explanatory variable is a noisy ratio and may mean different things in different places, so the size of the estimated effects is hard to interpret.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000016 / version 2

Originator: Theorist; stance: NARROW
The Section 3.3 aggregation does not match the estimand and cannot be verified. (i) Beta is estimated on the cross-sectional level of the 2000-06 average share, instrumented by a time-invariant characteristic. The counterfactual applies it to the within-county change SHOS(2005-06) - SHOS(2000-01). The paper never shows the instrument predicts that change. (ii) The 2SLS coefficient is a local effect identified from vacation-driven share variation. It is applied to all counties, including Las Vegas, Phoenix and Miami, whose share increases reflect other mechanisms. (iii) The county-level distribution of 2000-01 and 2005-06 shares and their change, weighted and unweighted, is not reported, and no bridge is given to the Figure 1 national series. The reported effects (10 vs 14 percent; 56 vs 66 percent) imply a housing-unit-weighted change of about 5-6 pp. That may reflect differences in weighting or windows, but it cannot be checked. (iv) The 6-57% and 6-23% ranges reflect only coefficient sampling error. (v) The abstract states 30 percent while Section 3.3 states 32 percent.
The 30% and 15% figures apply estimates from comparing counties to a change over time, and extend results from vacation counties to the whole country. The county-level share changes behind the numbers are never shown, so readers cannot check them.
Severity: 5.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000017 / version 1

Originator: Theorist; stance: MAINTAIN
The bust results and the 'overhang' interpretation do not isolate a second-home-specific channel. The 2006–10 regressions use the 2000–06 share, and the same instrument drives both periods. A mechanical reversal of the boom (mean reversion in prices and construction) therefore delivers negative 2006–10 coefficients without any second-home leverage or default mechanism. Likewise, the negative 2000–10 construction coefficient is consistent with a structural downturn in vacation-home building. The claim that this 'provides empirical support' for Rognlie et al. is not a test of the hangover mechanism. The paper does not test the leverage or default channel by estimating on buyer leverage or default, nor does it separate boom intensity from second-home composition. The delinquency effect is the only default-related outcome and is also county-level.
Places that boomed more naturally fell more, so the bust result does not show that second-home buying itself caused the damage or that overbuilding explains the long-run construction decline.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000018 / version 1

Originator: Theorist; stance: MAINTAIN
The estimates identify a local average effect for amenity-driven second-home demand in counties where the vacation share shifts the second-home share. Because the first stage explains only about 19% of the share variation, and non-vacation high-share counties such as Los Angeles, Phoenix and Miami are not instrumented by this variation, the results do not cover investor-type second-home buying in sand-state urban markets. The paper nevertheless presents the results as the effect of 'second home buying' on the boom and bust and as an aggregate share of the national run-up. Estimates also vary materially across specifications: the unweighted HPI coefficient is 0.966 versus 1.608 weighted, and the MSA subsample gives about 2.4–2.5. These are called 'not statistically different', but the differences are large relative to the headline.
The findings speak most directly to vacation-style second-home demand, not to all second-home buying, and the size of the effect changes noticeably across reasonable specifications.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: Theorist; stance: MAINTAIN
Presentation and reporting inconsistencies reduce reliability. The Table 2 row 'ΔConstruction Emp 2000-2006' is duplicated for 2006–10. The Table 10 note says state fixed effects are included while the text describes an unweighted baseline-style specification. Table 11 includes state fixed effects, unlike the baseline. The 1% dependent-variable trimming is outcome-based and so selects the sample on the dependent variable. Standard errors are clustered at the state level with spatially correlated coastal counties, and the number of clusters is not reported. The 2SLS/OLS gap is attributed to 'reverse causality' without a test.
Several tables and notes do not match the text and some sample choices need justification.
Severity: 2.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000020 / version 1

Originator: Econometrician; stance: MAINTAIN
The estimating equation and the paper's claim concern different objects. Equation (2) regresses the 2000-2006 average county second-home share, a level, on the vacation share, a time-invariant stock characteristic (2000 and 2010 correlation 0.97). The vacation share very likely predicts a structurally high share in 2000-01, before the national surge (21% to 36%, Figure 1). The headline claims, and the Section 3.3 counterfactual, concern the effect of the increase in second-home buying. The paper never shows that the instrument predicts the 2000-01 to 2005-06 increase in county shares. Figure 3 is a bivariate level regression, and no first stage on the change or on the 2000-01 level is reported. Without that, the 2SLS is a differential-exposure design: counties structurally exposed to second-home demand compared across an economy-wide boom. Any national shock that loads on exposure (credit expansion, low rates, top-income or retiree wealth gains) is then absorbed into beta, and the instrument's pre-2000 flatness cannot rule this out. Beta is not an effect of the within-county surge. A county-year panel with county and year fixed effects, with the instrument interacted with the national share or with year dummies, would separate level exposure from the surge. A first stage on the change in share would also help.
Vacation counties already had high second-home shares before the boom. The paper compares high-share and low-share places, but its story is about what happened when second-home buying surged. It never shows that the vacation share predicts the surge itself, so the results may reflect how exposed vacation areas were to any national boom.
Severity: 6.0; confidence: 5.8
Late: False; later valid response opportunities: 2

### I000021 / version 1

Originator: Theorist; stance: MAINTAIN
The identifying variation does not match the paper's mechanism. The instrument is time-invariant (correlation 0.97 across Census years). It predicts a high second-home share in every period, including 2000-01, before the surge, and later years. The paper's mechanism, and its counterfactual (shares held at 2000-01 levels), concern the boom-period rise in second-home buying. The paper argues validity from the fact that vacation and other counties have parallel house price paths before 2000 and diverge afterwards. That implies the identifying variation is amenity exposure interacted with some post-2000 aggregate shock (a shift-share-like structure). The exclusion restriction then requires amenity exposure to be uncorrelated with the effect of every post-2000 aggregate shock (credit expansion, falling rates, top-income growth, boomer wealth and ageing), not only the second-home surge. The pre-2000 comparison cannot test that, since these shocks switch on after 2000. Equation (2) also fits one cross-sectional first stage on the 2000-06 average share. The paper does not report a first stage by period or on the change in share (2000-01 to 2005-06). Without that, it is unclear whether the instrument predicts the boom-era increase on which the aggregation relies, or only the level. The aggregation applies a level-based coefficient to a change.
The instrument is a fixed feature of each county, but the paper's story is about second-home buying rising sharply after 2000. The checks do not show that the instrument predicts that rise, and any other post-2000 national shock that hit vacation areas more would look the same.
Severity: 5.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000022 / version 1

Originator: Theorist; stance: MAINTAIN
The paper's assurance that the instrument is 'uncorrelated' with other boom-bust drivers rests on low bivariate R-squared values (about 0.001-0.014). It does not benchmark them against the strength of the first stage. The relevant quantity for 2SLS bias from an omitted driver c is the ratio cov(z,c)/cov(z,s), scaled by c's effect on the outcome. With a first-stage bivariate R-squared of about 0.19 (correlation about 0.43), a balance R-squared of 0.01 (correlation 0.1) is roughly a quarter of the first-stage correlation, in standardized units. That is not negligible if the driver (subprime or PLS share, supply elasticity, expectations) has a large effect on boom-period outcomes. A strong first stage (KP F around 100) helps with weak-instrument concerns but not with this. The abstract's 'uncorrelated' is stronger than low unconditional R-squared supports. The paper should report conditional correlations and implied omitted-variable bias bounds, for example through sensitivity analysis with plausible effect sizes of the drivers on outcomes, or Conley-style plausibly-exogenous bounds.
A small correlation between the instrument and other boom drivers is not reassuring unless it is compared with how strongly the instrument predicts second-home buying. The instrument predicts second-home buying only moderately well, so even small correlations with other drivers could matter.
Severity: 4.5; confidence: 4.5
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 17

Total tokens: 1326084

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
