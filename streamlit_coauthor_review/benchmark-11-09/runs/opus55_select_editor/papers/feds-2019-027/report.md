# exp-12 review: COMPLETE

Run: 20261107_015611_deb0684edc
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

This is a well-designed border-pair DiD study with valuable property-level data. It credibly shows that CLL changes moved imputed government-guaranteed volume substantially, by about $57K per sale in 2008, and that net owner-occupancy conversions in $500K–$1M border markets did not detectably respond. The broader conclusion that guarantees can be cut with modest homeownership effects is not yet established. The null is never scaled or benchmarked, and the promised combined estimate is missing. Inference is clustered below the county level of treatment. The outcome is a partial, netted measure on a stock that excludes foreclosures, and both the occupancy and guarantee measures are unvalidated. Reported units and counts do not reconcile. The policy extrapolations, including administrative authority, the 2017–2019 increases and 'more direct measures', go beyond the evidence. Stated novelty is MEDIUM empirically and for policy, LOW methodologically and NONE theoretically, and insight is LOW. Repairs fit within the existing data and design (repair level 2), so revision rather than rejection is appropriate.

## Rationale

Scope of the record. The supplied manuscript text ends partway through Section 3.3. I could check the following directly: the motivation and policy claims in Sections 1–2, the data construction in Section 3.1, the treatment-intensity definition in Section 3.2, and footnotes 17, 18 and 21. Claims about Tables 1–7 and Figures 5–13 rest on the reviewer record. Several reviewers quoted those numbers independently and consistently, and I treat them as reported, not as verified by me. All three debate personas responded in both rounds. All three POST assessments succeeded and all three recommend RESUBMIT at repair level 2. The disagreement left is mostly about framing and severity, not direction.

Strengths and best-case contribution. All reviewers credit a transparent border-pair difference-in-differences design. Treatment intensity T_i is predetermined, defined at the house level and tied to the statutory CLL schedule (Eq. 1). Estimation uses zip, value-bin×quarter and border×quarter fixed effects. The paper shows pre-period balance, a placebo below $500K, FHA-based and 90%-LTV robustness, and studies two episodes (the 2008 increase and the 2011 partial reduction). The CoreLogic deeds-plus-tax data see seller occupancy and cash purchases, which mortgage-only data cannot. The authors say candidly that they identify a marginal effect and cannot speak to abolishing guarantees. The strongest credible contribution has two parts. The first is a quantified first stage: CLL increases raised imputed guaranteed volume by roughly $57K per sale, about 35% of the pre-period mean. The second is a reduced-form finding that net investor-to-owner-occupant conversions of $500K–$1M houses in high-cost border markets showed no detectable response. That is a useful, bounded input to debates about marginal CLL changes.

Soundness: current concerns that bear on the central claim. The headline is that guarantees 'could be considerably reduced with modest effects on homeownership'. It rests on an insignificant estimate, and the record identifies several linked gaps in how that null is supported.

(a) Informativeness and scaling (I000018, I000002, I000013 as narrowed). The introduction promises that the guarantee effect on homeownership 'can then be obtained by combining both estimates', and I confirmed this sentence in the text. No ratio, confidence interval, minimum detectable effect or benchmark for 'modest' is reported. The 2011 reduction is the reform-relevant episode. Its first stage is about one-fifth the size, and per the record its ownership sign flips from −0.022*** to +0.008* when border×quarter effects are added. Reviewers note, with mutual agreement, that the zip-clustered 90% interval for the increase, about [−0.044, +0.002], is not obviously wide on the outcome's own scale. The defect is therefore that the claim is unbenchmarked. It has not been shown to be wrong.

(b) Inference level (I000003). Policy varies by county and by border pair, but errors are clustered by zip, and no count of counties, borders or clusters is given. This most affects the nulls and the marginal 'significant' results.

(c) What the outcome measures (I000001 v2, I000019, I000026). After the Data_Scientist's challenge (A000008), the Econometrician conceded (A000017) and narrowed I000001. The house-level net flow is a legitimate measure of owner-occupancy within the sampled stock. It is not a measure of household homeownership, because chain endpoints outside the $500K–$1M border-zip stock and new construction go unobserved. I treat the narrowed version as current. The earlier 'invisible by construction' wording is historical and is not an objection. Separately, the outcome nets opposing +1 and −1 flows and codes non-sales as zero. It therefore mixes sale volume with composition, and a null net is compatible with offsetting responses (I000026). No originator retracted this, though it drew no direct engagement.

(d) Post-treatment sample selection (I000011). The text states: 'We also drop houses that went through foreclosure during the sample period.' Two peers supported this with a mechanism and no one challenged it. CLL changes plausibly affect foreclosure incidence, and REO sales are a main owner-to-investor channel in 2008–2011. The direction of bias cannot be signed, and there is no estimate retaining these houses and no bound.

(e) Measurement validity (I000010 v2; I000009 v2 / I000004). The occupancy flag is built from a mailing-address match (footnote 17), with a tax-file baseline updated only at sale. It is not validated against HMDA or McDash. After challenges (A000004, A000021) the claim was correctly narrowed from 'certain attenuation' to possible differential error, by cash versus mortgage buyers, of unknown sign. Guarantee status is imputed: the text says 'we assume that a loan carries a government guarantee if it is eligible'. The CLL that defines eligibility also defines treatment. The 91.4% McDash figure covers loans that were already eligible, not the newly eligible band, and McDash-based estimates are described as similar but not shown. The pre-period T_i coefficient was dropped as evidence for this concern (A000015, A000018), and the remaining concern stands. Reviewers agree some real first stage exists, so this limits magnitude and scaling, not existence.

(f) Reporting integrity (I000012, I000008). Reviewer arithmetic consistently finds that Table 1's sale probability (0.022/0.021) conflicts with the text (0.8%/0.7%) and with the Table 2/4 counts (about 0.65% per quarter). It also finds that house counts × 16 quarters do not match 9.93M observations, and that Table 4's 'pp' scale is inconsistent with the Figure 5c/7 axes. These are probably presentation errors. They nonetheless block verification of every magnitude claim, including the Section 4.5 sales comparison.

Supporting concerns of lower damage. These include: short pre-periods and the unspecified period for the county purchase-to-assessed ratio (I000006, I000015; I confirmed the ratio's period is not stated in Section 3.2); under-documented border construction and untested cross-border spillovers (I000017, I000023); and LTI heterogeneity read as evidence of absence (I000007). I000027 was raised late as a POST late observation. It argues the 2011 reduction uses 2010 assessed values for T_i (confirmed in footnote 21), while the sample window is stated on 2006 values. It was not debated and has no originator stance. I record it as plausible and untested, not established.

Policy calibration (I000020, I000016 v2, I000005, I000021, I000022, I000024). These are well supported by text I could read. The paper states that CLLs 'can be changed without Congress solely as an administrative act', citing only a trade-press link. Yet its own timeline attributes every change to ESA, HERA or ARRA, and the pre-2008 scenario sits below the HERA formula. It asserts that 'more direct measures ... would likely be more effective' and that the 2017–2019 increases 'will have, at most, a moderate impact', without analysis. It frames a trade-off whose cost side, taxpayer exposure, is never measured. The authors themselves concede that loan volume is not equivalent to exposure. The estimand is a net reduced form that includes price capitalization, which the paper invokes in footnote 10 but does not test.

Stated novelty. All three POST assessments agree. Empirical novelty is MEDIUM: property-level tenure-transition evidence, including cash sales and seller status, on a question with few recent causal estimates, plus a quantified guarantee first stage. Methodological novelty is LOW: a standard border-pair DiD with sensible but unvalidated constructions. Theoretical novelty is NONE: there is no model, and mechanisms are borrowed verbally. Policy novelty is MEDIUM: directly relevant to CLL-reduction proposals, but the stated reach outruns the evidence. I see no basis in the record to depart from this.

Insight. All three rate insight LOW. The paper separates financing effects from tenure effects clearly. The explanations for the null (price offsets, substitution from private jumbo credit, behaviour of buyers who would have bought anyway) are asserted, not decomposed or tested, and the promised combined estimate is never computed. Low insight does not by itself decide the verdict here.

Repair scope. All three agree on level 2: substantial new analysis within the existing CoreLogic/McDash/HMDA data and the existing design. This includes reconciliation, higher-level clustering, scaled ratios with CIs, gross-flow and sale-conditional decompositions, a foreclosure-inclusive sample, validation of the guarantee and occupancy measures, and narrower policy language. A buyer-side household homeownership outcome could require new data, which would push toward level 3. The authors can instead narrow the claim to net owner-occupancy conversions of the sampled stock.

Verdict reasoning. No current issue shows the central reduced-form findings to be false. Several reviewers expect the point estimates to stay near zero after repair. As written, however, the 'very modest effects on homeownership' conclusion and its policy extensions are not established. The null is unscaled, inference sits below the level of treatment assignment, the outcome is partial and selected, both key measures are unvalidated, and reported units do not reconcile. These defects are material, and they are repairable within essentially the same paper. That calls for RESUBMIT, not ACCEPT or REJECT.

## Author letter

Dear authors,

Thank you for a clearly motivated paper on a policy-relevant question. The reviewers agree on its strengths. The border-pair difference-in-differences design with zip, value-bin×quarter and border×quarter effects is transparent. Treatment intensity is predetermined at the house level. You study both the 2008 increase and the 2011 partial reduction. CoreLogic data that observe seller occupancy and cash purchases are a real advantage. You are candid that you estimate a marginal effect rather than the effect of abolishing guarantees. The quantified first stage on guaranteed volume is useful in itself.

The central claim is that guarantees could be considerably reduced with modest effects on homeownership. In its current form it is not yet supported. We ask for a revision addressing the following.

1. Make the null informative. You state that the effect of guarantees on homeownership can be obtained by combining the two sets of estimates, but this is never done. Please report a ratio or IV-style estimate of ownership change per $10K or $100K of guarantee change, with confidence intervals and minimum detectable effects. Do this separately for the 2008 and 2011 episodes, and state what 'modest' is benchmarked against. Please also explain why the 2011 ownership estimate changes sign when border×quarter effects are added while the guarantee estimates do not move.

2. Inference. Treatment is set at the county level. Please cluster at the county or border-pair level, using wild-cluster bootstrap or randomization inference if clusters are few. Report the number of counties, border pairs and clusters, and explain how zips on multiple borders or straddling county lines are handled.

3. Reconcile the numbers. Table 1's sale probabilities (0.022/0.021) appear inconsistent with the text (0.8%/0.7%) and with the sale counts in Tables 2 and 4. House counts times quarters do not match the observation count. Table 4's 'pp' units do not match the Figure 5c and 7 axes. Please state the mean of y and the share of nonzero transitions, and correct the reversed owner-occupancy shares and the Table 4 fixed-effects note.

4. What the outcome measures. Please report the +1 and −1 flows separately and decompose the net effect into sale probability and transition probabilities conditional on sale. Re-estimate retaining foreclosed and REO houses, or provide bounds, because foreclosure is a post-treatment event on a central tenure channel. Either add a buyer-side or first-time-buyer outcome, or bound out-of-sample chain endpoints. Otherwise frame the result as net owner-occupancy conversion of the sampled $500K–$1M stock rather than household homeownership.

5. Validate the measures. Compare the mailing-address occupancy flag with HMDA or McDash occupancy for the mortgaged subset, by cash versus mortgage buyers. Show the McDash first stage for the newly eligible loan band in your border zips. The 91.4% figure covers loans that were already eligible. State whether GSE or FHA limits define eligibility when they differ, which matters for 2011–2014.

6. Construction details. Please specify the period and sample used for the county purchase-to-assessed ratio, and show results with unadjusted values. Clarify whether the 2011 sample and treatment intensity use 2006 or 2010 values, and whether the two episodes share houses and border pairs. Extend the pre-trend evidence for the ownership outcome and check for cross-border spillovers.

7. Calibrate the policy discussion. Restrict conclusions to marginal changes in high-cost border markets during 2008–2014. Describe the estimand as a net reduced form that includes price capitalization, and either test the price-offset mechanism with your own price data or present it as conjecture. Remove or substantiate the claims about administrative authority to lower CLLs below the statutory formula, which your own timeline attributes to legislation. Do the same for purchase-only guarantees, 'more direct measures' and the 2017–2019 increases. Note that guaranteed volume is not taxpayer exposure, and separate substitution from private jumbo credit from new credit. Present the LTI heterogeneity results with conditional effects and CIs rather than as evidence of absence.

We believe the paper can make a credible, bounded contribution once these steps are taken, and we look forward to a revised version.

## Revision path

(1) Reconcile Table 1, the text, Tables 2/4/6/7 and Figures 5c/7 on units and observation counts. Report the mean of y and the share of nonzero transitions. (2) Re-do inference at the county or border-pair level (wild-cluster or randomization inference if clusters are few). Report the counts of counties, borders and clusters, and document how border zips are assigned. (3) Compute the promised guarantee-to-ownership ratio with CIs and minimum detectable effects for both the 2008 and 2011 episodes, benchmarked in policy units, and explain the 2011 sign flip. (4) Decompose y into +1 and −1 flows and into sale probability and P(±1 | sale). (5) Re-estimate retaining foreclosed and REO houses, or bound the effect, and show foreclosure incidence by T_i. (6) Validate the occupancy flag against HMDA or McDash by financing type. Show the McDash first stage for the newly eligible band and state the GSE-versus-FHA eligibility rule. (7) Document the purchase-to-assessed ratio period, test unadjusted values, and clarify the 2006-versus-2010 value basis and sample overlap for the reduction. (8) Add pre-trend tests and spillover checks, and optionally a price outcome. (9) Either add a buyer-side outcome or bound out-of-sample chain endpoints, or narrow the headline to net owner-occupancy conversions of the sampled high-value stock. (10) Narrow the abstract, introduction and Section 5 to marginal, high-cost, crisis-era effects. Remove or substantiate the claims on administrative feasibility, purchase-only guarantees, 'more direct measures' and the 2017–2019 increases, and acknowledge that guaranteed volume is not taxpayer exposure.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The research design is a credible starting point and the guarantee first stage is plausible. The headline claim, that guarantees can be cut with little effect on homeownership, rests on a null for a house-level occupancy-transition outcome. That outcome assigns zero to owner-occupant-to-owner-occupant sales, which include many first-time-buyer purchases, so it may not measure household homeownership. The null is also inferred from insignificant coefficients without power analysis, bounds or a scaled estimate, and the sign of the reduction estimate flips across specifications. Standard errors are clustered below the level at which policy varies. The estimand is a net reduced form that includes price capitalization and local spillovers, yet it is extrapolated to modern CLL increases and to reform proposals. These problems materially weaken the central interpretation but are repairable with additional analysis and narrower claims, so the project remains substantially the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard border-pair DiD with continuous exposure. The treatment intensity measure (share of assessed value newly financeable under the CLL) is a sensible but incremental construction. The occupancy-transition outcome is a modest new measurement idea. |
| empirical | MEDIUM | The paper offers property-level quasi-experimental evidence on the homeownership effect of CLL changes, a question the authors say has few recent causal estimates. It uses a new combination of tax-file occupancy, deed transitions and cash sales. The usefulness is bounded by the outcome construction and the imprecisely characterized null. |
| theoretical | NONE | There is no model or formal framework. The price-offset explanation is asserted by reference to other papers and is not developed or tested. |
| policy | MEDIUM | The question matters for housing-finance reform because CLLs can be changed administratively. A credible bound on local homeownership effects would be useful. The bound is weakened by outcome validity, power and external-validity issues. |

Insight: LOW — The central message is that financing choices changed but homeownership did not. It is stated clearly. The explanatory work is thin: price capitalization, the identity of marginal buyers and chains of moves are not examined. The 'combined' guarantee→homeownership effect promised in the introduction is never computed, so the reduced forms are not tied to an economic quantity.
Repair scope: 2 — Substantial work is needed within the existing design and data. Required steps include re-clustering at the county or border-pair level, reporting confidence intervals and minimum detectable effects, and building a scaled estimate of homeownership per dollar of guarantee. Outcomes that capture buyer type or occupancy chains should be added, the eligibility-based guarantee measure re-examined, and the policy claims narrowed. A better homeownership outcome may require linking additional data, which could push the work toward level 3.
Revision path: (1) Re-estimate inference with clustering at the county, border-pair or two-way level, and clarify how zips adjacent to several counties are handled. (2) Report confidence intervals for all homeownership estimates and convert them into cumulative effects on owner-occupied stock and per-dollar-of-guarantee effects (a reduced-form ratio or IV). Compare these to benchmarks such as the first-time-buyer shares among newly eligible loans, and state the minimum detectable effect. (3) Address the construct validity of the occupancy-transition outcome: add outcomes that capture first-time or new owner-occupants (for example buyer-side measures from HMDA, mortgage or credit data), discuss or bound chain/vacancy effects, and report estimates for the level of owner-occupancy. (4) Validate the guarantee measure on newly eligible loans in McDash, define GSE versus FHA eligibility explicitly, and handle the 2011–2014 FHA wedge. (5) Strengthen identification evidence with longer pre-periods or pre-trend tests, spillover checks across the border, and robustness to excluding state borders and the Dec 2008–Feb 2009 episode. (6) Narrow policy claims about 2017–2019 CLL increases, 'pre-2008 levels' and 'more direct measures', and describe the estimand as a net reduced-form effect that includes price capitalization. (7) Fix the numeric inconsistencies in text and tables.

### Data_Scientist: OK

Verdict: RESUBMIT
The research design is credible and the question matters. The headline conclusion is a null on ownership, though, and nulls are fragile to measurement and inference choices. The ownership outcome is built from an unvalidated mailing-address flag and a stale tax-file baseline, and it excludes foreclosed houses, a post-treatment selection on a key tenure-changing channel. Misclassification would attenuate the estimates toward zero. The guarantee outcome is partly mechanically defined by the same CLL threshold that defines treatment. Inference clusters below the level of treatment assignment and reports no bounds or power. Several tables, figures and text statements are inconsistent in units, so the size of the null cannot be assessed. The policy language also reaches beyond the affluent, coastal, crisis-era sample. These problems can be addressed with the existing design and data, so the project remains substantially the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | Border-pair difference-in-differences with a continuous treatment intensity is standard. The new element is the investor-to-owner-occupant transition outcome built from deeds and tax files, plus the assessed-value-based treatment intensity. Neither is validated enough to count as a methodological advance. |
| empirical | MEDIUM | The paper brings property-level evidence on tenure transitions to a question where, per the manuscript, few recent causal estimates exist. It quantifies the first-stage effect of CLL changes on guarantees. The null on ownership is informative, but measurement and power questions limit how far it can be taken. |
| theoretical | NONE | There is no model or formal framework. Price-capitalization offsets are mentioned only verbally and are not tested. |
| policy | MEDIUM | The paper is directly relevant to proposals to lower CLLs administratively and to the automatic indexing of CLLs. Its policy reach is limited by the affluent, coastal, crisis-era sample and by the ownership measure. |

Insight: MEDIUM — The paper usefully separates 'financing choices' from 'tenure outcomes' and frames the estimate as a marginal effect. It links the null to price capitalization found in other work. The mechanism is asserted rather than tested, and the first stage and the outcome are never combined into one interpretable estimand.
Repair scope: 2 — The fixes use the existing design and data: validate the occupancy and guarantee measures with McDash and other sources, restore foreclosed properties, reconcile units and tables, re-cluster, report CIs and minimum detectable effects, and document border construction. They need substantial new analysis but not a new design.
Revision path: (1) Validate the owner-occupancy flag and its updating against an independent source such as HMDA or McDash, and report misclassification rates by cash versus mortgage buyers. (2) Re-estimate without dropping foreclosed properties, or show bounds. (3) Replace the eligibility-based guarantee proxy with actual guarantee status from McDash in the main table, with take-up in the newly eligible range. (4) Reconcile Table 1, the text, Table 4, Figures 5c and 7, and the observation counts, and fix the units. (5) Cluster at the county or border-pair level, report CIs and minimum detectable effects, and express the ownership effect relative to the first stage on a common denominator, ideally via an explicit IV or ratio with CI. (6) Document border and zip assignment, the timing of the price-to-assessed-value adjustment, and any spillover or sorting checks, and handle the HERA dip and the 2014 FHA change. (7) Narrow the policy language to high-value, high-cost, owner-occupied housing and to the net-of-price-effects reduced form.

### Policymaker: OK

Verdict: RESUBMIT
The design is sound enough to yield a credible first-stage result, and the homeownership null is informative if it is tight. The headline policy inference ('considerably reduced with very modest effects') goes beyond what is shown. The null is not scaled against guarantee changes or benchmarked with confidence intervals, and the outcome omits several margins and drops foreclosed properties. The sample is a narrow high-priced coastal segment. Fiscal exposure, substitution versus new credit, spillovers and administrative feasibility are asserted rather than analyzed. These problems can be fixed with the existing data and a narrower, better-calibrated policy section, so the project is a resubmission rather than a rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The border-pair DiD with a continuous exposure measure is a standard design. The modest additions are the assessed-value-based T_i, adjusted by county purchase-to-assessed ratios, and the net owner-occupancy transition outcome built from deeds and tax files. |
| empirical | MEDIUM | Property-level evidence on homeownership transitions, including cash purchases and seller occupancy status, is a new measurement of an important outcome. The first-stage quantification of guarantee volume is also useful. Its value is limited by the narrow market segment and by the indirect, net-transition outcome. |
| theoretical | NONE | The paper has no model or new conceptual framework. The only interpretive discussion is a verbal appeal to price offsets and credit constraints. |
| policy | MEDIUM | The question is directly relevant to proposals to lower CLLs, and it supplies an empirical estimate of the guarantee/homeownership trade-off at the margin. The policy prescriptions go beyond what the evidence covers, as the issues below explain. |

Insight: LOW — The paper clearly separates the effect on financing from the effect on ownership, and it gives a credible intuition that CLL changes shift the funding source and loan size for already-eligible buyers rather than creating new owners. This intuition, along with the price-offset and feedback-loop story, is asserted rather than tested. No decomposition of the guarantee effect into substitution versus new credit is provided.
Repair scope: 2 — Most repairs fit within the existing CoreLogic and McDash data and design. They include reporting confidence intervals and scaled (per-dollar) estimates, a price outcome, new-construction and foreclosure-inclusive checks, spillover tests, and a rewritten policy section with narrower scope. This is substantial analytical work but not a new design.
Revision path: (1) Report confidence intervals for the homeownership estimates in units the policy debate can use, such as the implied homeownership change per $10K or $100K of guarantee change (the ratio of the two reduced forms), with minimum detectable effects. Compare them with the first-time-buyer shares the paper cites. (2) Re-estimate including foreclosed properties, and discuss or bound the margins the outcome misses (new construction, occupancy changes without sale, owner-to-owner chains). (3) Estimate effects on house prices and test cross-border spillovers, since the offset and feedback-loop arguments rest on them. (4) Show how much of the guarantee increase is substitution from private jumbo loans versus larger loans or new credit, and what this implies for taxpayer risk exposure. (5) Restrict policy conclusions to the studied segment ($500K–$1M houses, high-cost-border markets, 2008–2014) and to marginal changes. Drop or substantiate the claims about administrative authority, purchase-only guarantees and 'more direct instruments'. (6) Reconcile the text/table inconsistencies and explain why border×quarter fixed effects leave the Table 2 estimates unchanged.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The border-pair design is a credible start. The first stage on guarantees is plausibly large, with the caveat that guarantee status is imputed from the same limit that defines treatment. The central claim is that guarantees can be cut with little effect on homeownership. It rests on an insignificant net house-level occupancy-transition outcome. That outcome is a legitimate measure of the sampled owner-occupied stock but not of household homeownership, because chain endpoints outside the $500K–$1M border-zip stock are unobserved. It drops foreclosed houses. It nets opposing gross flows and mixes sales volume with composition. The estimates are never scaled to a policy-relevant quantity, and the 2011 reduction sign flips with border×quarter effects. Inference is clustered below the level of policy variation with no cluster count. The tables, text and figure axes do not reconcile in units or counts. Each issue is repairable with existing data, and several would plausibly leave the point estimates near zero, but as written the 'very modest effects' conclusion is not established. Because the project remains the same paper after substantial analysis and narrower claims, the verdict is RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard border-pair difference-in-differences with continuous exposure and two-way fixed effects. The assessed-value-based T_i and the investor↔owner-occupant net-transition outcome are sensible but incremental constructions. Neither is validated, and the net outcome conflates sales volume with composition. |
| empirical | MEDIUM | Property-level evidence on tenure transitions around the 2008 increase and the 2011 partial reduction, including cash sales and seller occupancy, is a useful new fact set. The guarantee first stage (about $57K per sale) is a clear quantification. The ownership null is hard to interpret because the outcome is partial, the inference is unscaled, and the units and counts do not reconcile. |
| theoretical | NONE | There is no model or formal framework. The price-offset and feedback-loop explanations are verbal and rely on other papers. |
| policy | MEDIUM | The question of how much homeownership depends on marginal conforming loan limits is policy-relevant, and a credible bound would be useful. The policy statements outrun the evidence. The sample is affluent, coastal and crisis-era, and the outcome is partial. The administrative-authority claim is unanalyzed, and no scaled bound is given. |

Insight: LOW — The separation of financing effects from tenure effects is clearly stated, and the marginal-effect scope caveat is honest. The explanations for the null (price capitalization, substitution from private jumbo, chain effects) are asserted rather than tested. The promised combined guarantee→homeownership effect is never computed, so the reduced forms are not tied to an economic quantity.
Repair scope: 2 — Most repairs fit within the existing design and data. They include county- or border-level inference with a cluster count, scaled intervals and a ratio estimate, gross-flow and conditional-on-sale decompositions, a foreclosure-inclusive sample, a McDash first stage on the newly eligible band, and reconciliation of tables. These require substantial new analysis but not a new design. A convincing household-level homeownership outcome would need new data and would push toward level 3.
Revision path: (1) Reconcile Table 1, the text, Table 4, Figures 5c and 7, and the observation counts, and state the units and mean of y. (2) Cluster at the county or border-pair level, report the number of counties, borders and clusters, and use wild-cluster or randomization inference if clusters are few. (3) Report confidence intervals and minimum detectable effects for the ownership estimates. Convert them into cumulative owner-occupancy changes and per-dollar-of-guarantee ratios (an IV or ratio with CI) for both the 2008 and 2011 episodes. (4) Decompose y into sale probability, P(+1 | sale) and P(−1 | sale), or estimate the +1 and −1 flows separately. (5) Re-estimate retaining foreclosed and REO houses, or give bounds. (6) Validate the occupancy flag against HMDA or McDash and report error by cash versus mortgage buyers. (7) Show a McDash first stage on newly eligible loans in these border zips, state whether GSE or FHA limits define eligibility, and explain why border×quarter effects bind for ownership but not for guarantees. (8) Add a buyer-side or first-time-buyer outcome, or bound out-of-sample chain terms. Otherwise restrict the claim to net owner-occupancy conversions of the sampled high-value stock. (9) Extend the pre-trend evidence and add spillover checks. (10) Narrow the policy language on 2017–2019 increases, pre-2008 limits, administrative authority and 'more direct instruments', and describe the estimand as a net reduced form that includes price capitalization.

### Data_Scientist: OK

Verdict: RESUBMIT
The border-pair DiD is a credible starting point and the first stage looks large. The debate narrowed several concerns. The net house-level transition outcome is a legitimate measure of the sampled owner-occupied stock, so the problem is truncation and calibration, not invalidity. Non-differential occupancy misclassification need not attenuate toward zero. The pre-period T_i coefficient is weak evidence of mechanical coding. Zip-clustered intervals are not obviously wide on the outcome's own scale. What survives is data-centred. The main ownership null depends on an unvalidated occupancy flag, a foreclosure exclusion that conditions on a post-treatment outcome, and a guarantee measure imputed from the same threshold as treatment. Reported scales cannot be reconciled: Table 1 against Tables 2 and 4, Table 4 against Figure 7, and the house counts. No scaled or benchmarked bound is given, and the reduction sign depends on the fixed effects. Inference is below the level of treatment variation. These are repairable with the current data and design, and the central finding of a large first stage with no clear ownership response may well survive. The headline policy claims should be narrowed meanwhile, so this is a resubmission rather than a rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard border-pair difference-in-differences with a continuous exposure measure. The modest additions are an assessed-value-based exposure measure with a county purchase-to-assessed rescaling, and a +1/0/−1 net investor↔owner-occupant transition outcome built from deeds and tax files. Neither is validated: the occupancy flag is unchecked, and the guarantee measure is imputed from the same CLL that defines treatment. The debate also showed the outcome nets two gross flows and mixes sale volume with composition, which limits its value as a methodological contribution. |
| empirical | MEDIUM | Property-level evidence on tenure transitions, including cash sales and seller occupancy status, is new measurement for a question the paper says has few recent causal estimates. The quantified first stage (about +$57K per sale in 2008, −$10K in 2011) is useful. The value is bounded by reporting inconsistencies (Table 1 vs text, Table 4 vs Figure 7 units), the unvalidated occupancy flag, and foreclosure exclusion. It is further bounded by the unscaled null and the sign-unstable reduction estimate. |
| theoretical | NONE | There is no model or formal framework. The price-capitalization offset and the feedback loop are asserted through other papers and footnotes and are not developed or tested. |
| policy | MEDIUM | The question bears directly on proposals to lower CLLs and on the automatic indexing of CLLs. A properly bounded local estimate would be a useful input. Policy reach is limited by the affluent, coastal, crisis-era sample, the partial ownership measure, the missing benchmark for 'modest', and several unsupported recommendations (administrative authority, purchase-only guarantees, 'more direct instruments'). |

Insight: LOW — The distinction between financing choices and tenure outcomes is clear and the marginal-effect scope is stated honestly. The explanatory work stops there. The promised combination of the first stage and the ownership effect is never computed. The net outcome hides gross +1 and −1 flows and mixes sale volume with composition. The price-offset mechanism is untested, and the substitution-versus-new-credit question that would explain the null is not examined.
Repair scope: 2 — Most repairs use the existing design and data but need substantial new analysis. These include a McDash first stage for the newly eligible band, validation of the occupancy flag against HMDA or McDash, re-estimating with foreclosed and REO houses retained or bounded, and county or border-level inference. Further items are CIs and a scaled guarantee-to-ownership ratio, gross-flow and sale-conditional decompositions, a reconciled set of tables and units, and narrowed policy language. A buyer-side outcome would be a notable add-on that might need extra data.
Revision path: (1) Reconcile data and units: Table 1 against the text and against Tables 2 and 4 (the sale rate is about 0.65% per quarter, not 2.2%), houses times quarters against 9.93M observations, Table 4 'pp' against the Figure 5c and 7 axes, and the Ns across Tables 4, 6 and 7. Report the mean of y and the share of nonzero transitions. (2) Validate the owner-occupancy flag and its update lag against HMDA or McDash occupancy, by cash versus mortgage buyers, and discuss owner-to-landlord conversions between sales. (3) Re-estimate retaining foreclosed and REO houses, or show Lee-type bounds, and show balance in foreclosure incidence by T_i. (4) Show the McDash first stage on the same border zips for the newly eligible band, state whether GSE or FHA limits define eligibility, and separate relabelling from real take-up and from substitution out of private jumbo loans. (5) Cluster at the county or border-pair level (or use wild-cluster or randomization inference), report the numbers of counties, borders and clusters, and document the assignment of straddling zips and zips on multiple borders. (6) Report CIs and minimum detectable effects in policy units, and compute the combined guarantee-to-ownership ratio with a CI for each episode. Decompose the net outcome into +1 and −1 flows and into sale probability and P(±1 | sale). Explain the sign flip in the reduction between Table 4 columns 3 and 4. (7) Specify the period and sample used for the purchase-to-assessed ratio, and show results with unadjusted values. Clarify which assessed value (2006 or 2010) defines the reduction sample and T_i. (8) Add a buyer-side outcome or an explicit bound on out-of-sample chain endpoints, and narrow the policy statements about nationwide CLLs, 2017–2019 increases, administrative authority, purchase-only guarantees and 'more direct instruments'.

### Policymaker: OK

Verdict: RESUBMIT
The border design is a credible starting point. Pre-period balance, a placebo for houses under $500K and the large, quick first stage on guarantees are real strengths. The headline policy inference is that guarantees can be considerably reduced with modest effects on homeownership. It does not follow from the evidence as presented, for four reasons. First, the null is never scaled into policy units. No confidence interval, ratio to the guarantee change or benchmark is given, the units across Table 4 and the figures are unreconciled, and the reform-relevant 2011 reduction has a much smaller first stage and a specification-dependent sign. Second, the outcome is a net house-level owner-occupancy change in a truncated stock. It is a legitimate measure of that stock but not of household homeownership. It drops foreclosed houses, which is post-treatment selection on a key tenure channel, and it nets possibly offsetting flows. Third, the guarantee measure is eligibility-imputed from the same CLL that defines treatment, and zip-level clustering is below the county level of policy assignment. Fourth, the policy extrapolations go beyond the studied population: they cover the nationwide 2017-2019 increases, a return to pre-2008 limits, purchase-only guarantees, 'more direct instruments' and administrative feasibility. None is analyzed. No fiscal or credit-risk exposure is estimated, even though the stated trade-off is between guarantees and homeownership. The debate narrowed some points (the outcome is partial rather than invalid by construction, and the pre-period T_i coefficient is weak evidence for mechanical coding), but the central concern about calibration and scaling stands. The fixes are largely within the existing data and design, so the verdict is RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard border-pair difference-in-differences with continuous exposure and two-way fixed effects. The modest new ingredients are the assessed-value-based treatment intensity T_i and the +1/0/−1 owner-occupancy transition outcome built from deed and tax records. Neither is validated enough to count as a methodological advance. |
| empirical | MEDIUM | The paper gives property-level quasi-experimental evidence on a question where, by the authors' account, few recent causal estimates exist. It quantifies a large guarantee first stage and reports no detectable net owner-occupancy response. The deeds-and-tax-file data cover cash sales and seller status, which mortgage-only data cannot. The value is bounded by the narrow segment, the partial outcome, the imputed guarantee measure and the unscaled null. |
| theoretical | NONE | There is no model or formal framework. The price-offset and feedback-loop explanations are verbal and borrowed from other papers, and they are not developed or tested here. |
| policy | MEDIUM | The question bears directly on proposals to lower CLLs and on the formula-driven CLL increases. A credible local bound on the ownership cost of marginal CLL changes would be a useful policy input. The policy reach is limited by the unscaled null, the truncated outcome, the affluent coastal crisis-era sample, the untested administrative-feasibility premise, and the absence of any fiscal-exposure estimate. |

Insight: LOW — The paper clearly separates financing effects from tenure effects and frames the estimate as a marginal one. It offers a plausible intuition: larger limits mostly shift funding source and loan size for buyers who would have bought anyway, and prices absorb affordability gains. That intuition is not tested. There is no decomposition of the guarantee increase into substitution versus new credit. The promised combined guarantee-to-ownership estimate is never computed. The net outcome is not decomposed into its gross flows.
Repair scope: 2 — Most repairs fit within the current CoreLogic and McDash data and the existing design. They include scaled estimates with confidence intervals for both episodes, county or border-level inference, foreclosure-inclusive and gross-flow outcomes, validation of the guarantee and occupancy measures, reconciling table units, a price outcome, and a substantially narrowed policy section. This is real analytical work but not a new design. A buyer-side outcome might need extra data, which would push the work toward level 3.
Revision path: (1) Convert the ownership null into policy units: report a combined reduced-form ratio (ownership change per $10K or $100K of guarantee change) with confidence intervals and minimum detectable effects. Do this separately for the 2008 increase and the 2011 reduction, because the reduction is the reform-relevant margin and has a first stage about one-fifth the size. (2) Reconcile Table 1, the text, Tables 2 and 4 and Figures 5c and 7 on units and sample counts, and state the mean of y and the share of nonzero transitions. (3) Re-estimate with county- or border-pair-level inference (wild-cluster or randomization inference if clusters are few), and report the number of counties, borders and clusters. (4) Re-run including foreclosed and REO properties or provide bounds. Report the +1 and −1 flows and the sale-conditional transition probabilities separately. Add a buyer-side or chain-bounding outcome, or narrow the claim to net owner-occupancy conversions in the sampled stock. (5) Validate the guarantee proxy and the occupancy flag against McDash or HMDA for the newly eligible band, by cash versus mortgage buyers. State whether GSE or FHA limits define eligibility, and show the McDash first stage. (6) Examine the sign flip in the 2011 ownership estimate and the sensitivity to the 90% LTV and FHA-based definitions. (7) Add a house-price outcome and a cross-border spillover check to support or drop the price-offset and feedback-loop claims. Separate guarantee substitution from new credit, and say what is known about taxpayer exposure. (8) Narrow the policy language to $500K-$1M high-cost border markets, 2008-2014 and marginal changes. Remove or substantiate the claims about administrative authority, purchase-only guarantees, the 2017-2019 increases and 'more direct instruments'.

## Current issue record

### I000001 / version 2

Originator: Econometrician; stance: MAINTAIN
The outcome y_iq is the house-level change in owner-occupancy status of a fixed 2006 stock of $500K–$1M houses in border zips (+1 investor→owner, −1 owner→investor, 0 otherwise). Within that closed stock, the summed flows equal the net change in owner-occupied houses, so the outcome is a legitimate measure of the sampled owner-occupied stock. It is not a measure of household homeownership. Owner-occupant→owner-occupant sales score 0 even when the buyer is a first-time buyer, so the move chain registers only where it ends inside the sample. Chain endpoints in other price tiers, other areas, new construction, or units outside the border-zip sample are not observed. The paper reports that about 39% of newly eligible loans went to first-time buyers, but offers no buyer-side outcome, chain-closure bound, or level-of-ownership estimate (Figure 10 is descriptive). The inferences 'no effect on the homeownership rate' and 'negligible effect on marginal potential homeowners' therefore need to be narrowed to net owner-occupancy conversions of existing high-value houses in the sample, or supported by a buyer-side outcome or an explicit bound on out-of-sample chain terms.
The paper tracks whether sampled houses switch between investor and owner-occupied use. That is a fair measure of owner-occupancy inside the sample. It misses ownership gains that show up in houses outside the sample, so 'no effect on homeownership' should be stated more narrowly or backed by a buyer-side measure.
Severity: 5.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000002 / version 2

Originator: Econometrician; stance: MAINTAIN
The conclusion 'no robust effect / very modest effects on homeownership' is not translated into a scaled, benchmarked bound. Table 4 reports only coefficients and zip-clustered SEs (increase: −0.021, SE 0.014; −0.018, SE 0.013), which imply 90% intervals of roughly [−0.044, +0.002]. These may be reasonably tight on the outcome's own scale, but the units are unreconciled (Table 4 'pp' versus Figure 7 axes of about ±0.001) and no benchmark is given. Missing items include implied conversions per $ of added guarantee, a comparison with the 39% first-time-buyer share, and minimum detectable effects. The promised combination of the guarantee and homeownership reduced forms is never computed, and the two outcomes are defined on different samples (conditional on sale versus all house-quarters). The 2011 reduction estimate flips from −0.022*** (col. 3) to +0.008* (col. 4) with border×quarter effects. Zip-level clustering likely overstates precision (see the clustering issue). Readers therefore cannot tell which policy-relevant effects are excluded. The text moves between 'no effect', 'negligible', 'at most moderate' and 'very modest'.
The paper does not show, in units a policymaker can use, how big an effect on homeownership its data can rule out. It never combines its two sets of results into one effect of guarantees on homeownership. 'No significant effect' is therefore read as 'small', which has not been shown.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
Standard errors are clustered at the zip-code level, but the treatment (CLL change) is set at the county level, and each border pair shares the same county-level policy contrast and local shocks. Errors are likely correlated across zips within a county and across zips within a border region. The effective number of independent policy units is the number of counties or border pairs, which is likely much smaller than the number of zips. The treatment is also constructed for the higher-price tail within each county. It is also unclear how zips adjacent to multiple counties are handled in border×quarter fixed effects. Understated standard errors make nulls look more informative than they are and may overstate precision even for the guarantee estimates. Wider confidence intervals further weaken the claim to rule out effects on homeownership.
The policy applies to whole counties, but the statistics treat each zip code as an independent observation. That makes the results look more precise than they really are, which matters most for a paper whose conclusion is that there is no effect.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
Government guarantees in CoreLogic are imputed, not observed: a loan is treated as guaranteed if it is a fixed-rate mortgage below the CLL. The 91.4% McDash check validates only that eligible loans are guaranteed. It does not validate the margin that drives identification, namely newly eligible jumbo-conforming loans, nor the share of guaranteed loans that are classified as eligible. The 'first stage' is therefore partly mechanical, since a CLL increase reclassifies loans by construction. It is not shown how much of the $57k reflects genuine new GSE/FHA uptake versus the same borrowers switching from private jumbo funding. The manuscript does not state whether eligibility uses GSE or FHA limits. In 2011–2014 FHA limits stayed at ESA levels while GSE limits fell, so loans between the HERA and ESA limits remained FHA-eligible. If eligibility is defined by the GSE CLL, the 2011 'reduction' in guarantees is overstated. The authors' own robustness results using FHA-based and 90%-LTV intensity differ for 2011 (effects fade by 2014 or double).
The paper assumes loans under the limit are government-backed rather than observing it. That makes the 'big effect on guarantees' partly built in, and it may be wrong for the 2011 reduction because FHA limits did not fall.
Severity: 4.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The estimand is a net reduced-form effect of temporary, crisis-era CLL changes on local owner-occupancy transitions, and it includes capitalization into prices. The authors cite sizable house-price effects of CLL changes and say these offset credit gains. It is not an effect of guarantees at fixed prices. Treated and control zips are adjacent, so cross-border substitution by buyers and sellers could contaminate the control group. The ESA was explicitly temporary and the 2011 reduction was scheduled and anticipated, so responses may differ from those to a permanent change. The 2008 spread was 80–100 bp and had narrowed to 30–40 bp by 2011 and later turned negative. The sample is the $500k–$1M segment of high-cost, largely coastal markets. Despite this, the paper draws conclusions on the 2017–2019 nationwide increases, on lowering CLLs to pre-2008 levels, on feedback loops, and on 'more direct measures' being more effective. None of these is tested.
The results come from a particular crisis-era, high-priced, coastal setting and capture the combined effect including price changes. The broad policy conclusions about today's loan limits and better alternatives go well beyond what was tested.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
Support for parallel trends is limited. The pre-period for the 2008 increase is roughly four quarters (2007q2–2008q1). The balance table covers levels in March 2007 within a truncated sample selected on county-rescaled 2006 assessed values. The treated side of each border is by construction the higher-median-price county, and housing busts were highly heterogeneous by price tier and geography. State borders embed differences in foreclosure law and taxes. The homeownership event study is very noisy relative to the effect sizes in question. The rescaling factor (county median purchase-to-assessed ratio) uses an unspecified period. If it includes post-treatment sales it is mechanically related to outcomes. Linearity of the T_i response is assumed and not tested. Many of these checks can be done within the existing data.
The design assumes the two sides of a border would have moved in parallel without the policy. With only a few pre-period quarters and a crisis in which higher-priced areas were hit differently, this is only partly checked.
Severity: 4.5; confidence: 4.0
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
The heterogeneity analysis uses the zip-level loan-to-income ratio from HMDA purchase loans as a measure of credit constraints. This measure largely reflects price-to-income levels and borrower composition rather than constraints, and its cross-sectional spread is narrow (SD 0.31). In Table 6 the interaction coefficients are insignificant, and the text infers 'no effect ... not even in zip codes with relatively high loan-to-income ratios' without reporting the conditional effects at high LTI or their confidence intervals. The wrong-sign point estimates are called 'inconsistent with basic economic theory', although they are not statistically distinguishable from zero or from a theory-consistent sign.
The paper uses the average loan-to-income ratio to stand in for borrowing constraints and then reads insignificant results as proof that even constrained areas saw no effect. That is stronger than the evidence allows.
Severity: 3.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
There are numerical inconsistencies between the text and Table 1. The text states the quarterly sale probability is 0.8% (lower-CLL) and 0.7% (higher-CLL), but Table 1 reports 0.022 and 0.021. The text says owner-occupancy is 83% in small-change zips and 83.8% in large-change zips, while Table 1 reports 0.837 and 0.829, which reverses the order. Table 4 notes say the regression contains quarter fixed effects while columns (2) and (4) use border×quarter effects. The statement that composition 'cannot' drive the guarantee findings because of value-bin×quarter controls is overstated, since the composition of buyers and loan types can still change within value bins.
Some numbers in the text do not match the tables, and one claim about composition is stated too strongly. These are fixable but reduce confidence in the reporting.
Severity: 2.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Government-guaranteed status is not observed in CoreLogic. It is imputed as 'any fixed-rate mortgage under the CLL', and the CLL is also the variable that defines treatment. In the post-period, the measured first stage (about +$57K per sale in 2008 and −$10K in 2011) therefore includes a mechanical relabelling of loans between the old and new limits, in addition to any real change in take-up. The 91.4% McDash validation is a share of already-eligible loans that are guaranteed. It does not show that loans in the newly eligible jumbo-conforming band were guaranteed at the imputed rate. Private jumbo or portfolio lending is the closest alternative for those loans. McDash-based estimates are described as 'similar' but are not shown. The manuscript does not state whether eligibility uses the GSE or the FHA limit when they differ, which matters for the 2011 reduction. I withdraw the earlier reliance on the Table 2 pre-period Ti coefficient as evidence of mechanical coding, because a within-bin value gradient also explains it.
The measured jump in government guarantees is partly built in, because loans are labeled guaranteed whenever they fall under the new limit. The paper does not show that the newly eligible loans were really guaranteed.
Severity: 4.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000010 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The ownership outcome relies on CoreLogic's owner-occupant flag, built by comparing the buyer's mailing address with the property address. It is combined with a tax-file occupancy baseline that is updated only at sale. The flag is not validated against an independent source such as HMDA or McDash occupancy. Owner-to-landlord conversions between sales are never observed. Mailing-address conventions (prior-residence addresses, PO boxes, LLC purchasers) can produce errors. These errors are plausibly correlated with financing type (cash versus mortgage), which is the margin the CLL changes. Such differential error means the direction and size of the bias on the transition effect cannot be signed from the manuscript. It may inflate noise or bias in either direction. No error rates or breakdown by cash versus mortgage buyers are reported. This matters because the headline result is a null.
Whether a house counts as owner-occupied comes from address matching and old tax records that are not checked against better data. If the errors differ by how the buyer financed, the null could be biased, and we cannot tell in which direction.
Severity: 5.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000011 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The sample drops houses that went through foreclosure during the sample period. This is selection on a post-treatment event closely tied to tenure transitions, especially owner-to-investor flips and REO sales in 2008–2011. It is also plausibly affected by credit access and by the CLL changes. Removing these properties conditions the sample on an outcome-related path and can bias the transition estimates in either direction. No estimate with foreclosures retained or bounding analysis is shown.
Houses that went through foreclosure were removed, but foreclosures are a main way ownership changes during the crisis. This can distort the ownership result.
Severity: 5.0; confidence: 5.8
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Several numbers do not reconcile, so the scale of the ownership null cannot be checked. Table 1 reports house-sale probabilities of 0.022 and 0.021, while the text says 0.8 and 0.7 percent per quarter. Table 2's roughly 64.7K sale observations are closer to the text figure, given about 9.9M house-quarters. The text's owner-occupied shares (83% versus 83.8%) are reversed relative to Table 1 (0.837 versus 0.829). Table 4 reports effects of order 0.02 pp, but Figure 7's y-axis, labelled 'pp', spans only about ±0.001–0.0015, and Figure 5c has similar scale. House counts in Table 1 (about 571K) times 16 quarters do not match the 9.93M observations. Observation counts vary across tables without explanation (e.g., LTI samples drop about 450K observations in Table 6 relative to Table 4). The sales effect is judged relative to a base rate that appears inconsistent.
Key numbers in the tables, figures and text disagree on units and sample sizes. Readers cannot tell how small the estimated ownership effect really is.
Severity: 4.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000013 / version 2

Originator: Data_Scientist; stance: NARROW
The claim of 'no robust effect' on homeownership is not accompanied by an informativeness analysis. There are no scaled CI bounds, no minimum detectable effects, and no comparison with the effect implied by the first stage. The zip-clustered 90% interval for the 2008 increase (about [−0.044, +0.002] from −0.021, SE 0.014) cannot be mapped to a cumulative owner-occupancy change because the units are unreconciled with Figure 7 and the mean of y is not reported. Treatment is assigned at the county level and adjacent zips share border-quarter shocks, so zip clustering likely understates uncertainty, and the numbers of counties and borders are not given. The reduction estimate flips from −0.022*** (Table 4, col. 3) to +0.008* (col. 4) with border×quarter effects. The Table 6 interaction nulls are low-power tests given the narrow LTI spread (SD 0.31 in the increase sample), so insignificance does not show absence of a differential effect.
The paper says it found no effect but does not show how large an effect the data could have missed. Standard errors may be too small because the policy varies by county, and one result flips sign with a control.
Severity: 5.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000014 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The paper states it estimates 'the effect of government guarantees on homeownership' by combining the two reduced forms, but no such combination is carried out. The first stage is measured per sale (conditional on sale), while the ownership outcome is per house-quarter, so the denominators differ. No IV or ratio estimate with a confidence interval is provided. The CLL changes also operate through rates, jumbo availability, and house prices (the paper cites price effects as an offset), so the reduced form is the net effect of CLL changes inclusive of price capitalization, not a partial effect of guarantees. The headline dollar effects are scaled by the high-CLL group's average Ti, a linear extrapolation to Ti=0, although the low-CLL side is also treated and identifying variation is the difference in Ti.
The paper describes its result as the effect of guarantees on homeownership, but it only estimates what happened when loan limits changed, including price responses. The two pieces are never combined into one estimate.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Treatment intensity and the estimation sample rest on adjusted assessed values, V_i, rescaled by a county-specific median ratio of purchase price to assessed value. The paper does not say which period or sample is used to compute the ratio. If it uses sales from the post period, it incorporates treatment-induced price changes. Because the factor is county-specific, it differs systematically across the two sides of a border, which can generate differential selection into the $500K–$1M window and into the $100K value bins. Balance in Table 1 is assessed on these same adjusted values. The guarantee conclusion that 'findings cannot be driven by a changing composition of houses that are sold' is also overstated, since bins are by assessed value, not by sale price, loan size, LTV or cash status.
The key treatment variable and sample are built from adjusted tax values, with a county-specific correction whose timing is not explained. That can create differences between the two sides of a border.
Severity: 4.5; confidence: 4.5
Late: False; later valid response opportunities: 4

### I000016 / version 2

Originator: Data_Scientist; stance: NARROW
The abstract and conclusion state that guarantees 'could be considerably reduced with modest effects on homeownership' and that CLL reductions to pre-2008 levels would have 'at most' moderate effects. The estimates come from $500K–$1M houses in border zips of high-cost, largely coastal and Californian counties, from the crisis-era 2008 episode and a partial 2011 reduction. The outcome measures net owner-occupancy conversions of a fixed 2006 stock, so chain endpoints in other price tiers, other areas and new construction are outside the sample. The result is therefore informative about marginal changes in net owner-occupancy of high-value existing houses and not about household homeownership or lower-priced markets. The 2011 reduction window (to 2014:Q3) also includes the January 2014 FHA CLL decrease, and the Post indicator for the increase pools the December 2008 HERA dip.
The results come from expensive houses in a few high-cost areas during the crisis and measure ownership changes only within that housing stock. The strong statements about reducing guarantees nationally should be narrowed.
Severity: 5.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000017 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Construction of the border sample is under-documented, and validity checks are limited. The paper does not explain how zip codes straddling county lines are assigned, how zip codes belonging to several borders are handled in the border-by-quarter fixed effects, how many border pairs and clusters there are, or whether buyers shift across the border toward the high-limit side (spillover or sorting that would violate SUTVA and bias the DiD). Identification relies on visual parallel trends in Figures 5 and 7, and the event-study baseline period is not stated. The lower-CLL side is also treated (66% of houses have Ti>0), so the design identifies differences in intensity, not treated versus untreated.
The paper does not fully explain how the border pairs were built. It also does not check whether buyers moved across the border in response to the loan limits.
Severity: 4.0; confidence: 4.0
Late: False; later valid response opportunities: 4

### I000018 / version 1

Originator: Policymaker; stance: MAINTAIN
The central policy inference, that guarantees can be 'considerably reduced with very modest effects on homeownership', is drawn from statistically insignificant point estimates without bounds on a policy-relevant scale. The paper states that the guarantee effect on homeownership 'can then be obtained by combining both estimates', but never reports this ratio, its confidence interval, or a minimum detectable effect. The pooled Table 4 estimates (−0.021 pp, SE 0.014 pp for the increase) are not benchmarked against base rates or against the large first-time-buyer shares the authors cite as grounds for expecting sizeable effects. The reduction results are mixed: significantly negative in column (3) and positive in column (4). 'No robust effect' is therefore treated as 'effect small enough to ignore'.
The paper shows it could not find an effect on homeownership, but never shows how large an effect it could have missed, so 'modest' is not established.
Severity: 6.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: Policymaker; stance: MAINTAIN
The homeownership outcome is the net investor↔owner-occupant transition on a fixed 2006 stock of houses, and the sample drops houses that went through foreclosure. Foreclosure exclusion conditions on a post-treatment outcome that CLL-induced credit availability could plausibly affect. Foreclosed houses are also a major source of owner-occupied to investor transitions in 2008–2011. The outcome also excludes new construction, which credit availability can affect, and occupancy changes without a sale. Owner-to-owner chains are scored zero by construction. The conclusion about effects on 'homeownership' therefore rests on a partial margin.
The paper's homeownership measure leaves out foreclosed homes, new homes and moves that do not involve a sale, so a real effect could be missed.
Severity: 6.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000020 / version 1

Originator: Policymaker; stance: MAINTAIN
The estimates are identified from houses assessed at $500K–$1M in border zip codes that are heavily coastal and Californian (the authors note California 'account[s] for a sizable part of the sample'), over a crisis and recovery period, for affluent borrowers who were mostly eligible for private jumbo credit (spread of 80–100 bp, later narrowing). The conclusions are nonetheless stated for lowering CLLs 'at least to pre-2008 levels' nationwide and for the 2017–2019 nationwide increases, which affect lower-cost markets and more moderate-income borrowers. The limitations section concedes marginal rather than abolition effects, but the policy section and abstract still generalize beyond the identified population and period.
The evidence comes from expensive coastal neighborhoods during the crisis, but the conclusions are applied to loan limits everywhere and to the current period.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000021 / version 1

Originator: Policymaker; stance: MAINTAIN
The 'trade-off' is quantified only on the benefit side, as dollars of guarantee volume per sale, which is conditional on sale and based on eligibility rather than observed guarantees. A change in guaranteed volume is not a change in taxpayer exposure. Expected losses depend on borrower credit quality (these jumbo-conforming borrowers are described as affluent with high credit scores), on guarantee-fee pricing, and on credit risk transfer, which the authors admit makes loan volume 'not equivalent' to government guarantees. Much of the guarantee increase may also be substitution from private jumbo funding rather than new credit. The paper does not decompose the effect into substitution versus extensive-margin credit, so the null may simply reflect that eligible buyers had access to private credit anyway. No fiscal or risk cost is estimated.
More government-backed loan dollars is not the same as more risk to taxpayers or more credit for buyers, so the paper's cost-versus-benefit framing is incomplete.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000022 / version 2

Originator: Policymaker; stance: MAINTAIN
The introduction and Sec. 5.1 say CLLs 'can be changed without Congress solely as an administrative act', supported only by a trade-press link. The manuscript's own timeline (Sec. 2.1, Fig. 1) shows every CLL change came from legislation (ESA, HERA, ARRA). It also describes the limits since October 2011 as the HERA formula (115% of county median price, $417,000 floor, $625,500 cap). The reform scenario it evaluates, 'lowering the CLLs, at least to pre-2008 levels', means returning to a uniform $417,000 in high-cost counties, which is below that formula. The paper does not analyze whether FHFA (GSE limits) or HUD (FHA limits) has authority to go below the statutory formula, so the claim that its estimates inform an administratively implementable reform is not substantiated. Its practical policy relevance rests on this unexamined premise.
The paper says loan limits can be cut without Congress, but its own history shows Congress wrote the formulas. The 'pre-2008 levels' scenario is below the current formula, and no legal analysis shows an agency can do that alone.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000023 / version 1

Originator: Policymaker; stance: MAINTAIN
The price-offset explanation for the null and the 'positive feedback loop' warning are argued from other papers (Adelino et al.; Kung). This paper estimates no price outcome, although prices are in CoreLogic. The border design also compares adjacent zip codes between which buyers can substitute, so a CLL advantage on one side can pull demand across the border. This violates no-spillover assumptions and makes the relative estimates differ from the nationwide effect of a CLL change. The second limitation notes macro and balance-sheet effects, but not cross-border displacement or capitalization at the border.
The paper's story about prices absorbing the benefit, and about a damaging feedback loop, is not tested with its own data, and neighbouring areas may influence each other.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000024 / version 1

Originator: Policymaker; stance: MAINTAIN
Several policy statements are not supported by any analysis in the paper: that 'more direct measures than intervening in the mortgage market would likely be more effective', that restricting guarantees to purchase loans would lower guarantees 'without substantial impacts on the homeownership rate', and that the 2017–2019 increases will have 'at most a moderate effect'. The paper acknowledges that refinancing may help troubled homeowners keep their house, and its sample excludes refinances, so the purchase-only claim is outside the estimated effect.
The paper recommends other policies and a purchase-only rule without any evidence about them.
Severity: 4.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000025 / version 2

Originator: Policymaker; stance: MAINTAIN
Two sensitivities are dismissed rather than examined. (i) The 2011 reduction effect on ownership is -0.022*** without border-quarter fixed effects (Table 4, column 3) and +0.008* with them (column 4). The paper does not say how many border-quarter cells there are or why they matter for ownership but not for guarantees. The guarantee estimates in Table 2 are the same to the reported precision with and without them, with small differences in adjusted R-squared and standard errors, which suggests the effects are included and not binding there. (ii) The reduction's first stage roughly doubles, to about $20K from $10K, when treatment intensity uses 90% LTV, and fades by 2014 under the FHA-based measure. Because the reduction is the reform-relevant episode, these sensitivities bear on how far the 'no effect' reading can be taken for lowering the CLLs. The Table 1 text mismatches are tracked in I000008 and I000012.
For the loan-limit cut, the homeownership result changes sign depending on one control, and the size of the guarantee effect depends on how treatment is defined. The paper sets these aside instead of explaining them.
Severity: 3.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000026 / version 1

Originator: Econometrician; stance: MAINTAIN
The outcome in Eq. (4) pools two gross flows with opposite signs: investor→owner-occupant (+1) and owner-occupant→investor (−1). Only the net is analysed. A null on the net is compatible with offsetting responses of the two flows. Higher CLLs lower the cost of GSE/FHA-eligible financing for investors as well as owner-occupants. They may also raise sellers' reservation prices. Figure 5c shows the average net value is negative (about −0.003 to −0.001) for both groups, so the net is dominated by the −1 flow. Neither gross flow is estimated, and the cell frequencies of Table 3 (owner→owner, investor→investor, +1, −1) are not reported. Without them, readers cannot tell whether the net null reflects no response in either direction or offsetting responses, and cannot assess the +1 flow, which is the margin related to new owner-occupants. Estimating the +1 and −1 flows separately uses the existing data.
The paper adds up houses moving from investors to owner-occupants and houses moving the other way, and then looks only at the total. A positive and a negative effect could cancel, and the reader cannot see either one.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000027 / version 1

Originator: Data_Scientist; stance: not yet stated
Construction of the 2011 reduction analysis is inconsistent and potentially contaminated by the earlier increase. Footnote 21 says T_i for the reductions uses assessed values in 2010, while the sample restriction in Sec. 3.3 is stated on 2006 adjusted values only. If the 2010 values and the 2006-based window do not coincide, houses may be assigned treatment intensity on a different value basis than the one used to select them, and the value bins may shift. The 2010 values are also measured after the 2008–2010 CLL increase and crisis price movements, so they may already reflect the increase's capitalization into prices, and the T_i of the reduction is correlated with the T_i of the increase. The reduction's baseline (2010Q4) therefore follows a period in which the earlier increase was still working through ownership and sales, which the paper itself says takes years. The reduction results, which are the policy-relevant margin and the ones that flip sign across specifications, rest on this less clean construction. The manuscript does not state whether the reduction sample contains the same border pairs and houses as the increase sample.
The loan-limit cut is analysed with a differently built sample and treatment measure than the earlier increase, using property values measured after the earlier policy change. This makes the cut results, which matter most for reform, harder to trust.
Severity: 3.5; confidence: 4.5
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 15

Total tokens: 1561940

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
