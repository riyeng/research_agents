# exp-12 review: COMPLETE

Run: 20261107_022603_c226efe4b5
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

The paper offers a new hand-built dataset on FSC governance and CCyB authority across about 55 countries. Using it, the paper documents that early CCyB activation is associated with tool-bearing, smaller FSCs and with FSC or ministry-of-finance authority. It frames this through a useful contrast between a discretionary tool that requires a new analytical process and rule-bound buffers. That descriptive contribution is credible and of interest.

The reviewers agree that the causal, sensitivity and motive claims outrun the evidence, for five reasons:
- governance is time-invariant and plausibly endogenous, and almost all activators are European, with no regional control;
- the outcome is an absorbing state with about 14 events, and the reported Wald significance appears inconsistent with the paper's own log-likelihoods;
- the Table 5 probabilities cannot be reproduced from the coefficients and lack intervals;
- the claim of greater sensitivity to credit growth has no interaction test;
- the strongest-FSC measure partly encodes CCyB roles, and the SIB contrast is neither tested nor consistently described.

These problems can be addressed with the existing data. The required work includes a hazard specification, small-sample inference, disclosure of the random-effect variance, region controls and leave-one-out checks, a strength index free of CCyB roles, interaction and cross-outcome tests, and narrower framing. Some headline results may not survive this re-analysis.

## Rationale

Soundness. All three reviewers completed both debate rounds and POST assessments, and all three recommend RESUBMIT with repair scope 2. No issues were retracted. The current objections fall into six clusters, each raised independently by at least two reviewers.

(1) Identification of governance effects is weak (I000001, I000014, I000023). Governance is coded as time-invariant and its measurement date is not stated. Several activations (Norway 2013, Sweden 2014, Czechia and Hong Kong 2015) come before or near the peak of FSC creation. The recursive probit is identified only by functional form, and the manuscript itself says none of its first-stage variables is significant. By the reviewers' reading of Table 2, 13 of the 14 activators are European, and footnote (a) flags ECB/SSM top-up powers for several of them. No EU, euro-area, SSM or Basel-membership control is included, and there is no leave-region-out check. The Data_Scientist noted that non-activating European countries vary in governance, so identification within Europe is not impossible. The concern is therefore that governance is not separated from region, not that identification is wholly absent. This undermines the causal wording ('affects', 'demonstrate meaningful effects', 'accountability matters'). It leaves the descriptive association intact.

(2) Inference is fragile (I000002, I000013, I000021, I000034). There are about 14 events, an absorbing outcome repeated over 270 country-years, very large coefficients, and no stated variance estimator, random-effect variance or small-sample correction. Using the reported log-likelihoods, reviewers computed joint likelihood-ratio tests of the governance block against the baseline at p≈0.12 to 0.23. They also showed that single-variable Wald statistics exceed what the nested log-likelihoods allow. For example, col. 4 appears to be col. 5 without FSC strongest, giving LR≈1.04 against an implied Wald χ²≈5.7. Table 7 shows a similar gap. The reviewers state the caveat themselves: this assumes ML estimates on a common sample. Low power means non-rejection is not evidence of no effect. Even so, the significance stars cannot be taken at face value. The FSC-exists, weakest-cluster and agency-count contrasts rest on 1 to 3 countries per cell.

(3) The quantitative headline figures cannot be reproduced (I000030, I000031, I000035). The Table 5 probabilities cannot be recovered from the Table 4A coefficients as described. The ratio of probability-scale log-odds gaps to latent gaps is a stable ~0.14, which reviewers interpret as averaging over an unreported, very large random-effect variance. This is their inference and the paper does not state it. In any case, the 'three times more likely', '50% vs 18%' and agency-threshold figures cannot be checked and carry no intervals.

(4) The claim of greater sensitivity to credit growth is untested (I000004, I000010, I000020). No governance × credit-growth interaction is estimated. The larger probability responses for some groups follow mechanically from their baseline probabilities. The Theorist conceded that Table 6 is uninformative either way, which removed one supporting argument but left the core point intact. Missing year effects with an absorbing outcome (I000033) are a related, more conjectural concern for the credit-growth coefficient.

(5) FSC strongest is partly built from CCyB-specific roles (I000005, I000012, I000022). 'Good tools' includes a formal CCyB recommendation, and six of the seven strongest-cluster activators have an FSC CCyB role. The exact overlap could not be verified because of a possible double-count in Section 3. A late, undebated observation (I000036) adds that the UK/France check recodes those two countries to zero rather than dropping them. If so, the drop to t=1.63 is uninformative in both directions. Because it was raised late, this point has not been tested by other reviewers.

(6) Interpretive overreach.
- The abstract's claim that 'most FSCs are created for symbolic political reasons' conflicts with Section 5's own statement that the results cannot characterize FSCs as a group (I000006, I000019, I000024). This is a substantial rephrasal, not a data flaw.
- The CCyB-versus-SIB mechanism contrast is undermined (I000008, I000016, I000026). Table 7 shows significant FSC-exists and agency-count effects, which the text itself calls 'similar', while the conclusion says 'little to no effect'. No cross-outcome test is reported, and the CCoB results are not shown.
- The authority-to-set result rests on about six countries (I000017, I000027).
- The agency-count 'three or fewer' threshold holds only in col. 4 (I000015, I000028). The late observation I000037 notes that the FSC-exists sign alone is not diagnostic.

Lower-severity reporting problems include unit inconsistencies, the 'bivariate logit' versus recursive probit label, the 2015 user count, and a Table 7 col. 5/6 log-likelihood ordering (I000009, I000018, I000029, I000032). The Econometrician first withdrew the Table 7 ordering point and then restored it with revised reasoning. Its status depends on column composition, which the editor cannot see in the supplied text.

The editor could not inspect the tables directly because the supplied manuscript text is truncated. Numerical arguments are therefore taken from the reviewers' cited table values, and several are marked as inferences.

Novelty. Empirical novelty is MEDIUM: there is a new hand-collected governance and CCyB-authority dataset on a little-studied question, bounded by about 14 events. Methodological and theoretical novelty are LOW: the methods are standard, and the delegation hypotheses are imported from prior work and mapped onto coefficient signs disjunctively. Policy novelty is split, with two reviewers at LOW and one at MEDIUM. The split turns on whether design-relevant correlations count without a causal reading.

Insight. Insight is MEDIUM. The discretionary/new-process versus rule-bound/established-process framing and the coordination-cost reading of FSC size are useful organizing ideas, but the mechanism is asserted rather than tested.

Repair scope. Repair is level 2. The data and basic design can be retained, but the econometric core must be redone and the claims narrowed. Some headline results may weaken or disappear. No reviewer argued that a different paper is required.

Verdict. RESUBMIT. Serious, convergent problems affect each of the three headline claims and the mechanism interpretation, so ACCEPT is not warranted. A credible descriptive contribution survives on the same data, so the repair does not require effectively a different paper and REJECT is not warranted.

## Author letter

Dear Authors,

Thank you for this paper. The question of whether macroprudential governance shapes the use of Basel III buffers is important and little studied. The hand-collected dataset on FSC features and on which agency sets or advises on the CCyB is a real contribution. The reviewers also found the contrast between the discretionary, recurring CCyB and the rule-bound SIB surcharge and CCoB a useful organizing idea. However, the current evidence does not support the paper's causal, sensitivity and motive claims as stated. We ask for a substantial revision within the existing data.

The main concerns are as follows.

1. Identification. Governance is treated as time-invariant and is not dated relative to activation, and some activations precede FSC creation dates. The recursive probit is identified only by functional form. Nearly all activators are European, several of them subject to ECB/SSM powers, and the paper includes no regional or framework control. Please either reframe the results as conditional associations or add credible sources of variation. In either case, include EU, euro-area, SSM and Basel-membership controls and leave-Europe-out estimates.

2. Outcome construction. The dependent variable is an absorbing state, and some countries activated before the sample begins. A first-activation or discrete-time hazard specification with calendar-year effects and governance dated before each decision would match your 'decision' framing. Please also state whether a 'first raise' is the announcement date or the in-force date.

3. Inference. With about 14 events, the reported t-statistics appear inconsistent with the reported log-likelihoods. Joint likelihood-ratio tests of the governance block computed from your tables do not clearly reject 'no effect', and nested comparisons give much smaller LR statistics than the Wald statistics imply, in Table 4A and in Table 7. Please state the estimator and variance estimator and report the random-effect variance. Provide joint LR tests and penalized, exact or profile-likelihood inference, and reconcile or correct the tables.

4. Table 5. Please explain how the predicted probabilities are computed, conditional on a zero random effect or population-averaged, and give confidence intervals. This applies to the strongest-versus-weakest contrast, the net FSC-exists plus agency-count effects, and the agency threshold, which appears to depend on specification.

5. Sensitivity to credit growth. Without a governance × credit-growth interaction, larger probability responses in high-baseline groups are mechanical. Please estimate the interaction or remove the claim.

6. FSC strength measure. 'Good tools' includes CCyB-specific roles. Please construct a strength index that excludes these roles, or exclude or separately control for all countries whose FSC has a CCyB role. Note also that recoding the UK and France to zero, rather than dropping them, does not cleanly test the point.

7. Motives and mechanism. The abstract's statement that most FSCs are created for symbolic reasons is inconsistent with your own Section 5 caveat and cannot be tested with these regressions. Please remove or heavily qualify it. The SIB contrast needs a formal test that the governance effects differ across outcomes. The 'little to no effect' wording should be reconciled with Table 7, which shows significant FSC-exists and agency-count coefficients. Please also show the CCoB results.

8. Small-cell fragility and reporting. Please report event counts by governance cell and leave-one-country-out results, especially for the roughly six countries where the FSC or ministry of finance sets the CCyB and for the single weakest-cluster activator. Move the 'not shown' results to an appendix. Fix the unit inconsistencies in Table 3, the 'bivariate logit' label, the 2015 user count and any Table 7 log-likelihood errors. Document the coding rules and release the data if possible.

We hope these suggestions help you turn a valuable dataset into a well-calibrated contribution.

## Revision path

1) Reframe the title, abstract and conclusion as associational unless exogenous variation in governance is added. Drop or heavily qualify the inference about why FSCs were created and the claim that 'accountability matters', and align the abstract with the Section 5 caveat.
2) Re-specify the CCyB outcome as first activation in a discrete-time hazard with year effects. Handle pre-2015 activators explicitly, date governance before each decision, and document the convention for activation dates and when each country's framework became operational.
3) State the estimator and variance estimator and report σ_u or ρ. Provide joint LR tests of the governance block and LR tests for dropping each governance variable, and use Firth, exact, profile-likelihood or bootstrap inference. Reconcile the Wald-versus-LR gaps in Table 4A and Table 7 and correct any table errors.
4) Document how Table 5 is computed and add intervals for all headline probabilities and contrasts, including strongest versus weakest, net FSC-exists plus agency-count effects by specification, and the agency threshold.
5) Add EU, euro-area, SSM and Basel-membership controls, leave-Europe-out estimates, leave-one-country-out estimates and cell-level event counts. Show sensitivity to the coding of Ireland, the UK and France and to the roughly six countries where the FSC or MF sets the CCyB.
6) Build an FSC strength index from formality, chair and voting only, or exclude or control for all countries whose FSC has a CCyB role. Replace the recode-to-zero UK/France check with sample exclusion or a separate indicator.
7) Estimate governance × credit-growth interactions, or remove the differential-sensitivity claim.
8) Formally test whether governance effects differ between the CCyB and SIB outcomes. Reconsider the SIB outcome threshold at the Basel 1% floor. Show the CCoB analysis and reconcile the 'little to no effect' wording with Table 7.
9) Move all 'not shown' results to an appendix. Fix the unit and label inconsistencies, explain changes in the sample, and document the governance coding protocol, with data release if possible.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The topic and dataset are valuable, and the descriptive pattern may be real. The causal and interpretive claims go well beyond what the design supports. Governance is time-invariant, plausibly endogenous and measured at an unclear date. The sample has about 14 events, with an absorbing outcome pooled over five years. A likelihood-ratio test computed from the reported log-likelihoods shows the FSC variables are not jointly significant, which casts doubt on the large Wald t-statistics. The headline 'strongest FSC' variable is partly built from CCyB-related tools, and its significance falls to t=1.63 when the two direct-setting countries are removed. The 'more sensitive to credit growth' result is largely an artifact of a no-interaction logit. The claim that most FSCs were created for symbolic reasons is not tested. These problems are repairable with the existing data through better modeling, inference and reframing, so the verdict is RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The methods are standard: random-effects logit, cluster analysis, recursive probit. The only methodological ingredient is a newly constructed FSC governance-strength clustering that extends the authors' earlier work. |
| empirical | MEDIUM | The hand-collected dataset on FSC governance and on which agency sets or advises on the CCyB, matched to CCyB activation through May 2019, is a new measurement effort. The authors report it as the first study of governance and Basel III buffer implementation. The sample is small (14 activators), which limits what the facts can establish. |
| theoretical | LOW | The paper borrows the functional vs. symbolic delegation hypotheses from existing political-economy work and maps them to coefficient signs. No new model or theory is developed. |
| policy | MEDIUM | The evidence is relevant to the design of macroprudential institutions (committee size, tools, allocation of authority for a countercyclical tool). The causal reading needed for prescriptive use is not established, which bounds the policy contribution. |

Insight: MEDIUM — The contrast between a discretionary, recurring tool that needs a new analytical process (CCyB) and a rule-bound, one-off tool embedded in existing rule-writing (SIB surcharge, CCoB) is an informative organizing idea. The coordination-cost reading of the number of FSC agencies is plausible. These mechanisms are conjectured rather than tested. The delegation-motive framework is not sharply connected to what the regressions can reveal.
Repair scope: 2 — The work fits within the existing dataset, but the econometric core needs redoing. That means duration or hazard-style modeling of first activation with correct governance timing, small-sample or exact inference with clustered or bootstrapped standard errors, explicit interaction tests, region and EU controls, and cluster definitions that are not outcome-contaminated. The causal and political-economy claims also need to be rewritten as associations.
Revision path: (1) Reframe as a descriptive/associational study throughout (title, abstract, conclusion) unless a credible source of exogenous variation in governance is added. (2) Model first activation as a time-to-event or discrete-time hazard, with governance measured as of before each decision, and drop or treat separately countries that activated before the governance structure existed. (3) Report cluster-robust, bootstrap or penalized-likelihood inference appropriate for about 14 events, plus LR tests for the joint significance of governance variables, and confidence intervals for the Table 5 probabilities and the 'three-agency' tipping point. (4) Add region/EU/euro-area/Basel-membership controls, or fixed-effects or matched comparisons. (5) Construct the strength index without CCyB-specific tools, or show results with such tools removed. (6) Estimate credit growth x governance interactions in the model before claiming differential sensitivity. (7) Report all 'not shown' robustness results in an appendix, with a pre-stated sample and specification path. (8) Reconcile table inconsistencies. (9) Drop or heavily qualify the claim that most FSCs were created for symbolic reasons, and test the SIB/CCoB-vs-CCyB contrast formally.

### Data_Scientist: OK

Verdict: RESUBMIT
The paper asks a policy-relevant question and builds a hand-collected cross-country dataset on financial stability committee (FSC) governance and CCyB activation. It reports a pattern linking stronger FSCs, fewer member agencies and FSC/MF authority to CCyB activation. The evidence, however, rests on about 14 activating countries, governance variables that are time-invariant and partly defined by CCyB-related roles, and an outcome that is a persistent state rather than a decision event. Several headline claims are not supported by the reported estimates:
- The 'greater sensitivity to credit growth' claim comes from a logit nonlinearity, not an interaction.
- The 'three times more likely' strongest-versus-weakest contrast is untested, and the weakest-cluster coefficient is insignificant when both clusters are included.
- Table 6 is described as supportive when it is mostly weaker.
- The 'symbolic creation' interpretation is not tested.

The project is repairable within the existing data through event-history or penalized models, interaction tests, proper timing of governance variables, and disclosure of coding. Because the central causal and mechanism claims need to be narrowed substantially, I recommend resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The methods are standard: hierarchical clustering of four binary features, random-effects logit, and a recursive bivariate probit. The only methodological ingredient is using clusters to proxy governance strength. |
| empirical | MEDIUM | The hand-collected multi-country dataset on FSC governance features and CCyB authorities, linked to CCyB activations through 2019, is new relative to the cited earlier work. The earlier work is described as covering 2011 institutions and a sample weighted to emerging markets. The size and construction of the evidence base limit what it can establish. |
| theoretical | LOW | The paper borrows functional versus symbolic delegation from the literature. It adds a conjecture that new analytical processes give FSCs influence, but this is not formalized or sharply tested. |
| policy | MEDIUM | The findings on committee size, authority allocation and the CCyB bear on institutional design debates. The causal and policy interpretation is currently over-reached, which bounds the contribution. |

Insight: MEDIUM — The distinction between a discretionary, recurring tool (CCyB) and a rule-bound, one-time tool (SIB surcharge) as a channel for new institutions to exert influence is a useful framing. The delegation-motive inferences and the mechanism are asserted more than they are demonstrated.
Repair scope: 2 — The paper needs substantial re-analysis within the existing data. This includes time-varying governance coding, event-history or penalized small-sample models, explicit interaction and contrast tests, regional/EU controls, leave-one-out checks, full reporting of 'not shown' results, and a narrowed interpretation. It does not require a new design.
Revision path: 1) Code governance (FSC existence, formation date, tools, authority) as time-varying and lagged. Remove CCyB-specific roles from the cluster definition, or show results with a cluster built without them.
2) Model first activation as a hazard or discrete-time event history with left-truncation handled. Use clustered or penalized (Firth/exact) small-sample inference, and report the random-effects rho and the number of events per variable.
3) Test the credit-growth sensitivity claim with explicit interaction terms, and test strongest-versus-weakest and net FSC-exists/agency-count contrasts with standard errors.
4) Add EU/ESRB/Basel-membership and region controls, and run leave-one-out checks on the few FSC/MF-authority countries and on the UK, France, Norway and Denmark.
5) Report all 'not shown' results (CCoB, asset prices, financial development, credit gap) in an appendix, with a specification-search disclosure.
6) Document the coding rules and inter-coder checks, release the data, and fix the count and table inconsistencies.
7) Narrow the causal and mechanism claims: no inference on creation motives, and an explicit power caveat on the SIB null.

### Theorist: OK

Verdict: RESUBMIT
The question and the hand-built data are valuable and the descriptive pattern may be real. However, several headline claims go beyond what the design supports. First, the 'more sensitive to credit growth' result is produced by the curvature of a logit with no interaction term. Second, identification is weak: there are 14 adopters, activation is an absorbing state, governance is time-invariant, and the strongest-FSC measure is partly defined by CCyB-specific roles. Third, the evidence on delegation motives is inferential and asymmetric. Fourth, key results are fragile (excluding UK/France, 2019-only regression, the weakest dummy in the joint model). Fifth, the 'no effect on SIB surcharge' contrast is contradicted by Table 7 and not formally tested. These are repairable within the same paper by re-specification, additional tests and substantial narrowing of claims, so I recommend resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The tools are standard: hierarchical clustering on four binary traits, a random-effects logit, probit checks, and a recursive bivariate probit. The recursive probit is not credibly identified. The only extension is a modest broadening of the 'good tools' definition. |
| empirical | MEDIUM | The hand-collected cross-country dataset on FSC features and on CCyB/SIB authorities, combined with CCyB activation histories to 2019, is new, and the question is relevant. The paper is described as the first to examine FSC governance and Basel III buffer implementation. However, outcome variation is small (14 adopters), so the facts established are bounded. |
| theoretical | LOW | There is no formal model. The paper maps empirical sign patterns to the functional vs symbolic delegation hypotheses taken from prior literature. It also offers an informal 'new analytical process' conjecture for why FSCs matter for the CCyB but not SIB surcharges. The mapping is not discriminating and the conjecture is untested. |
| policy | LOW | The paper suggests clear accountability and fewer agencies may help the CCyB get used, and it takes no stand on whether activation is appropriate. Because the evidence is correlational and activation is not evaluated against outcomes, policy implications are limited. |

Insight: MEDIUM — The distinction between a discretionary, recurring, new-process tool (CCyB) and a rule-bound, one-time tool embedded in established rule-writing (SIB surcharge, CCoB) is a useful lens on when institutional design can matter. The coordination-cost story for FSC size is intuitive. The illumination is bounded because the mechanism is asserted rather than tested, the delegation-motive inference is loose, and some headline interpretations (sensitivity to credit growth) are artifacts of functional form.
Repair scope: 2 — The data and basic design can be kept. The work needed is substantial but within the existing dataset: re-specify the outcome as first-activation timing or hazard, use time-varying governance measures, estimate an explicit governance-by-credit-growth interaction, drop or purge CCyB-specific roles from the cluster definition, use small-sample or rare-event inference, and narrow the inference on delegation motives. Some conclusions may not survive.
Revision path: (1) Redefine the outcome as time to first activation (discrete-time hazard), so post-activation years and pre-2015 activators (e.g. Norway 2013, Sweden 2014) are not treated as repeated independent decisions. Use country-clustered or exact/rare-event inference given 14 events. (2) Code governance variables as of each year, since FSCs were created over the sample period, and show that the FSC (or its CCyB role) preceded activation. (3) Construct the cluster/FSC-strength measure without CCyB-specific roles, since those roles partly define 'good tools'. Provide a credible instrument or drop the recursive-probit selection claim. (4) Estimate and report an explicit interaction between credit growth and governance, with correct marginal effects, or drop the sensitivity claim. (5) Report confidence intervals or tests for the 'net' FSC exists + agencies effects and for the strongest-vs-no-FSC comparison. (6) Test formally whether CCyB and SIB governance effects differ, and reconcile the 'little to no effect' language with Table 7. (7) Narrow the abstract and conclusion: the evidence supports conditional correlation between tool-bearing FSCs and CCyB use, not a determination of why FSCs were created. Add region/EU controls and a disclosure of the specification search.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The question is new and the hand-built data are valuable. The descriptive association between tool-bearing, smaller FSCs and early CCyB activation may be real, and the discretionary-versus-rule-bound framing is a useful organizing idea. The causal and mechanism claims go well beyond the design. Governance is time-invariant, undated and plausibly endogenous. Thirteen of the 14 activators are European, with no region or SSM control. The outcome is an absorbing state with about 14 events and no year effects. Inference looks unreliable on the paper's own likelihoods. Joint LR tests of the governance block give p of about 0.12-0.23. Single-variable Wald statistics are several times larger than nested log-likelihood differences allow. Dropping FSC strongest from col. 5 gives col. 4 exactly, with an LR of 1.04 against a Wald chi-square of about 5.7. Table 5 probabilities cannot be reproduced from Table 4A and imply a very large undisclosed random-effect variance. The 'more sensitive to credit growth' claim has no interaction test, and the 'symbolic creation' inference is untested. 'FSC strongest' is partly built from CCyB-specific roles. These problems can be addressed within the same dataset by re-estimation, disclosure and narrowing of claims, so RESUBMIT is appropriate. Some headline results may not survive.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The methods are standard: a random-effects logit on a pooled country-year panel, hierarchical clustering of four binary FSC features, probit checks and a recursive bivariate probit. The only new ingredient is a modest extension of the authors' earlier FSC cluster definition. The recursive probit is not credibly identified, and no estimator or inference method is adapted to the rare-event, absorbing-outcome structure. |
| empirical | MEDIUM | The hand-collected data on FSC governance features and on which agency sets or advises on the CCyB, matched to CCyB activation histories through May 2019, are a new measurement effort on an open question. The contrast with SIB surcharge outcomes adds a useful comparison. With only about 14 activators and fragile inference, the facts the data can establish are bounded. |
| theoretical | LOW | No model is developed. The functional-versus-symbolic delegation hypotheses are taken from prior political-economy work and mapped to coefficient signs. The mapping is disjunctive and weakly discriminating. The 'new analytical process' conjecture is informal and untested. |
| policy | LOW | The findings on committee size, tools and which agency sets the CCyB bear on institutional design debates. The policy reading ('establishing accountability matters') needs a causal interpretation that the design does not support. The record's joint likelihood-ratio tests do not clearly reject 'no governance effect'. The paper also explicitly declines to evaluate whether activation was appropriate. |

Insight: MEDIUM — The distinction between a discretionary, recurring tool that needs a new analytical process (CCyB) and a rule-bound, one-time tool embedded in an existing rule-writing process (SIB surcharge, CCoB) is a useful organizing idea. The coordination-cost reading of FSC size is intuitive. The illumination is bounded. The mechanism is asserted and not measured. The SIB contrast is thinner than presented, because FSC exists and the agency count are significant in Table 7. The 'sensitivity to credit growth' and 'symbolic creation' inferences do not follow from the estimates.
Repair scope: 2 — The repair fits within the existing dataset, but the econometric core has to be redone. Needed are a first-activation or hazard specification with correct governance timing, small-sample or penalized inference with LR tests of the governance block, and year effects. The estimator and random-effect variance must be disclosed, and the Table 5 quantities recomputed with intervals. Explicit interaction tests, region/EU/SSM controls, a strength index free of CCyB roles and leave-one-out checks are also needed. The causal and motive claims should be rewritten as associations. Some headline results may not survive.
Revision path: (1) Reframe as associational unless a credible source of exogenous variation in governance is added. This applies to the title, abstract and conclusion, and the claim about why FSCs were created should be dropped. (2) Model first activation as a discrete-time hazard with calendar-time effects and with governance dated before each decision, and handle pre-2015 activators explicitly. (3) State the estimator, report sigma_u/rho, and give profile-likelihood, Firth/exact or bootstrap inference. Report joint LR tests for the governance block and reconcile the Wald t-statistics with the reported log-likelihoods, including the nested Table 4A cols. 4 and 5 and Table 7 cols. 4-6. (4) Say how Table 5 is computed (conditional or population-averaged) and give intervals for the probabilities, the 'three times' ratio and the agency-count threshold. (5) Add EU/euro-area/SSM/Basel controls and leave-region-out and leave-one-country-out estimates. Report cell-level event counts. (6) Rebuild FSC strength without CCyB-specific roles, or drop all FSC-with-CCyB-role countries from the strongest group. (7) Estimate governance x credit-growth interactions before claiming differential sensitivity. (8) Test formally whether governance effects differ between the CCyB and SIB/CCoB outcomes, and reconcile the 'little to no effect' wording with Table 7. (9) Report the 'not shown' results, fix the Table 3/7 and text inconsistencies, and document the date convention for 'activation'.

### Data_Scientist: OK

Verdict: RESUBMIT
The data effort and question are valuable, and the descriptive association may be real. However, the central causal and mechanism claims are not supported by the design and inference as reported. I verified several points from the manuscript. The LR joint tests from the reported log-likelihoods give p≈0.12 to 0.23. Single-variable Wald statistics in Table 4A and Table 7 exceed what the nested log-likelihoods permit. Table 5 cannot be reproduced from Table 4A, with a stable ratio of about 0.14 consistent with an unreported very large random-effect variance. The sensitivity claim has no interaction test. FSC strongest is partly constructed from CCyB-related roles. Thirteen of 14 activators are European. The outcome is an absorbing state with about 14 events. The motive inference in the abstract contradicts Section 5's own caveat. These problems are serious but repairable with the existing data and a narrower framing, so I recommend resubmission and not rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The methods are standard: hierarchical clustering on four binary features, a random-effects logit on a pooled panel, and a recursive probit. The only new ingredient is the cluster-based governance-strength proxy. The 'good tools' redefinition makes it partly outcome-related. |
| empirical | MEDIUM | The hand-built dataset covers FSC governance features, which agency sets or advises on the CCyB, and CCyB activation through May 2019. It is a new measurement effort, and the question is little studied. The extent of the evidence is bounded by only 14 activators. Several data-level checks I ran pass, which supports the underlying data construction: the pseudo-R2 values in Tables 6 and 7 reconcile with implied null likelihoods for 14/52 and 30/52 events. The documentation and unit problems limit how far the facts can be relied upon. |
| theoretical | LOW | The functional versus symbolic delegation hypotheses are imported from prior work and mapped onto coefficient signs. The 'new analytical process' conjecture is informal and untested. No model is developed. |
| policy | MEDIUM | The findings on committee size, tools and the allocation of CCyB authority bear on institutional design questions. The correlational evidence, tiny event count and untested mechanism limit how far prescriptive use is warranted. |

Insight: MEDIUM — The contrast between a discretionary, recurring, new-process tool (the CCyB) and rule-bound, one-off tools (the SIB surcharge and CCoB timing) is a useful organizing idea. The coordination-cost reading of the number of agencies is intuitive. Illumination is bounded because the mechanism is asserted, not tested. Several headline interpretations (sensitivity to credit growth, motives for FSC creation) are artifacts of functional form or go beyond what the design can show.
Repair scope: 2 — The work can stay within the existing dataset but the econometric core must be redone. That means a first-activation or hazard specification with year effects, penalized or exact inference with reported random-effect variance, LR joint tests, a properly built tool-independent strength index, region and EU/SSM controls, leave-one-out checks, and explicit interaction tests. It also means reproducible Table 5 calculations, documented units and date conventions, and substantially narrowed causal and motive claims. Some results may not survive.
Revision path: (1) Report the random-effect variance and the variance estimator. Add LR tests for the governance block and for dropping each governance variable, and use profile-likelihood or Firth/exact intervals. Reconcile the Wald statistics with the log-likelihoods in Table 4A and Table 7. (2) Model first activation as a discrete-time hazard with year effects, treat pre-2015 activators explicitly, and document whether 'activation' means announcement or in-force date and when each country's framework became operational. (3) Rebuild FSC strength without CCyB-related roles (formal, chair, votes only). Re-estimate with all countries holding any FSC CCyB role removed or controlled, and drop the recode-to-zero design of the UK/France check. (4) Add EU, euro-area, SSM and Basel-membership controls and leave-Europe-out and leave-one-country-out estimates. Report cell-level event counts. (5) Make Table 5 reproducible: state whether it is conditional or population-averaged, give confidence intervals, and test strongest versus weakest and the net FSC-exists plus agencies effects. State the agency threshold by specification. (6) Estimate governance × credit-growth interactions before claiming differential sensitivity. (7) Test formally whether governance effects differ between the CCyB and the SIB surcharge, and show the CCoB results. (8) Fix the unit and label inconsistencies in Table 3 (credit growth, credit-to-GDP and fiscal cost units, 'bivariate logit' versus recursive probit, the 2015 user count), release the coding rules and data, and remove or heavily qualify the claims about why FSCs were created.

### Theorist: OK

Verdict: RESUBMIT
The question is policy-relevant and the hand-built governance dataset is a real contribution, so the descriptive pattern may be worth documenting. The headline claims go well beyond what the reported evidence supports. (1) Inference is fragile. The sample has about 14 events and an absorbing outcome. Joint likelihood-ratio tests implied by the reported log-likelihoods give p≈0.12–0.23 for the governance block. The individual Wald statistics (e.g. t=−4.05) exceed what the nested log-likelihoods allow. (2) The headline probabilities (Table 5) do not follow from the Table 4A coefficients. The ratio of latent to probability-scale effects is a stable ~7, which points to an unreported, very large random-effect variance. (3) The 'more sensitive to credit growth' claim has no interaction test and rests on logit curvature or averaging. (4) The 'strongest FSC' regressor is partly built from CCyB-specific roles. The only purge test removes two of the 14 events, and the other CCyB-linked strongest FSCs remain. (5) Regional and EU confounding is nearly complete: 13 of 14 activators are European and no region control is included. The FSC-exists, weakest and agency-count coefficients rest on 1–3 countries. (6) The inference to why FSCs were created is untested, and the abstract contradicts Section 5's own caveat. (7) The SIB 'no effect' contrast is contradicted by Table 7 and never formally tested. These problems are repairable with the existing data through re-specification, appropriate small-sample inference, added tests and substantially narrowed claims. The project therefore remains the same paper, but some headline results may not survive. I recommend resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The methods are standard. The only new ingredient is a modest extension of the 'good tools' definition in the clustering. The recursive probit is not credibly identified. |
| empirical | MEDIUM | The data on FSC features and CCyB authority, linked to activation histories, are new and relevant. This is a genuine measurement effort. The 14-event outcome, the regional concentration and the fragile inference bound how much the facts can establish. |
| theoretical | LOW | There is no formal model. The paper maps coefficient signs to hypotheses taken from the literature, and the mapping is disjunctive and non-discriminating. The new-process conjecture is not formalized or tested. |
| policy | LOW | The institutional-design implications (committee size, authority allocation) are relevant. They depend on a causal reading that the evidence does not support, and activation is not evaluated against outcomes. This limits policy novelty. |

Insight: MEDIUM — The discretionary-versus-rule-bound distinction, and the coordination-cost reading of FSC size, are useful organizing ideas about when institutional design can matter. The illumination is bounded. The mechanism is asserted rather than tested. The delegation-motive mapping is disjunctive and cannot discriminate between motives. Some headline interpretations, such as sensitivity to credit growth, turn out to be functional-form artifacts. The scale of the Table 4 coefficients and the Table 5 probabilities cannot be interpreted without the random-effect variance.
Repair scope: 2 — The data and the basic design can be kept. The econometric core must be redone within the existing data: a first-activation or discrete-time hazard model with correct governance timing, small-sample or penalized inference with joint tests, disclosure of the random-effect variance and of how Table 5 is computed, explicit governance×credit-growth interactions, region/EU/SSM controls with leave-one-out checks, a CCyB-free strength index, and full reporting of the 'not shown' results. The causal, motive and mechanism claims must also be rewritten as associations. Some headline results may weaken or disappear, but no new core design is required.
Revision path: 1) Reframe as a descriptive/associational study in the title, abstract and conclusion. Drop the claims about why FSCs were created, and reconcile the abstract with Section 5's caveat. 2) Model first activation as a time-to-event or discrete-time hazard with calendar-year effects, and handle pre-2015 activators and the announcement-versus-in-force date convention explicitly. Date governance before each decision. 3) Report the random-effect variance (σ_u or ρ), the estimator used for the t-values, and how Table 5 treats the country effect. Use penalized-likelihood, exact or bootstrap inference with ~14 events. Report joint likelihood-ratio tests of the governance block, and resolve the Wald-versus-likelihood-ratio gaps in Tables 4A and 7. Give confidence intervals for the Table 5 probabilities and the 'three-agency' threshold. 4) Add EU/euro-area/SSM/Basel-membership controls and leave-Europe-out and leave-one-country-out estimates. Report cell-level event counts and sensitivity to the placement of Ireland, the UK and France. 5) Build an FSC strength index from formality, chair and votes only, or drop all countries with FSC CCyB roles from the strongest group. 6) Estimate governance×credit-growth interactions, or drop the sensitivity claim. 7) Test formally whether governance effects differ between the CCyB and the SIB surcharge, and reconcile the 'little to no effect' wording with Table 7. Show the CCoB results. 8) Move all 'not shown' results to an appendix, document the coding rules and sample-count changes, fix the unit and label inconsistencies, and release the data.

## Current issue record

### I000001 / version 2

Originator: Econometrician; stance: MAINTAIN
The paper reads cross-country associations between governance (FSC strength, FSC size, which agency sets the CCyB) and CCyB activation as causal effects ('governance matters', 'we demonstrate that these differences have meaningful effects', 'establishing accountability matters'). Identification is absent. Governance G_i is time-invariant and not randomly assigned, and its measurement date relative to activation is not stated. Figure 1 shows FSC formation spread over 2008-2017, while Table 2 shows activations as early as 2013-2015 (Norway 2013, Sweden 2014, Czechia and Hong Kong 2015), so governance may postdate or respond to CCyB decisions. The only controls for common causes are a single crisis-cost or NPL proxy, a coarse stand-in for the many common causes of both governance and activation. The recursive probit has no credible exclusion restriction, and none of the first-stage variables is significant, so identification rests on functional form. Thirteen of the 14 activators in Table 2 are European (EU or EFTA), and Hong Kong is the only non-European activator. Outcome variation outside Europe is therefore essentially one country. Table 2 footnote (a) notes that SSM participants can have a higher CCyB mandated by the ECB, so the national authority coded in G_i is not the sole decision-maker for several activators. No EU, euro-area, SSM or Basel-membership indicator is included, and there is no leave-Europe-out check. Any governance variable correlated with European membership can absorb the regional pattern.
The study compares countries that differ in many ways and cannot show that better governance caused more CCyB use. Nearly all countries using the buffer are European and share common rules. Governance may therefore be picking up regional policy culture, or countries that wanted to use the tool may simply have built certain committees.
Severity: 7.5; confidence: 7.9
Late: True; later valid response opportunities: 0

### I000002 / version 2

Originator: Econometrician; stance: MAINTAIN
Statistical inference is fragile and probably overstated. There are 270 country-year observations on 54 countries with about 14 positive outcomes. The outcome is an absorbing state, so the same events repeat across years. The random-effects logit has up to about nine regressors and very large coefficients (credit growth 39-56, CPI 61-133), consistent with near-separation. The tables report t-values without a stated variance estimator, random-effect variance, small-sample correction or joint tests. The reported log-likelihoods show Wald and likelihood-ratio evidence diverge. (i) Joint LR tests of the governance block against col. 1 (LL −60.05) give about p≈0.12 (col. 3, −57.17), 0.19 (col. 4, −57.68), 0.22 (col. 5, −57.16) and 0.23 (col. 6, −57.92). (ii) Any submodel that drops one governance variable from col. 3 nests col. 1, so its LR is at most 5.76. The reported t=−4.05 on No. of FSC agencies implies a Wald chi-square of about 16, and FSC strongest (t=2.78) implies about 7.7. (iii) Col. 4 is exactly col. 5 without FSC strongest. The LR is 2×(57.68−57.16)=1.04 (p≈0.31) against a Wald chi-square of about 5.7 from t=2.38. (iv) In Table 7, cols. 4 and 5 differ by FSC exists and No. of agencies. The joint LR is 0.96 on 2 d.f., but each coefficient has |t|≈2, i.e. Wald chi-square of about 4. The gaps are unexplained and point to separation, a non-ML or unstated variance estimator, or table error. The 2019 cross-section (Table 6), offered as confirmation, has only 52 observations and about 14 events, and FSC strongest is marginal (t=1.66). The 'FSC or MF sets CCyB' result rests on about six countries. The reported significance levels should not be taken at face value.
With so few countries that raised the buffer, and the same countries counted five times, the reported significance is unreliable. The authors' own likelihood numbers do not clearly reject 'governance does not matter'. For several variables the likelihoods show far weaker evidence than the t-statistics claim.
Severity: 7.0; confidence: 8.0
Late: True; later valid response opportunities: 0

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
The dependent variable (CCyB>0 in any year 2015-2019) is a persistent state rather than a decision event, and its timing does not match the regressors. Countries that activated before or at the start of the panel (Norway 2013, Sweden 2014, Czechia 2015, Hong Kong 2015) contribute 1s in every year. The covariates are lagged values of credit growth, GDP growth and inflation in 2014-2018 and governance G_i that is time-invariant. Predictors therefore postdate the actual activation decision for early adopters, and the later years of a country's 1s are mechanically correlated with the early decision. The 'decision to activate' model is thus not a conditional probability of a new decision given information available at the time. A hazard or first-activation specification, with at-risk sets limited to non-activators and with lagged covariates measured before the decision, is what the stated claim ('information authorities would have in hand') requires. The paper also states that three economies used the CCyB in 2015 (Hong Kong, Norway, Sweden), whereas Table 2 lists four countries activating by 2015. How the pre-2015 activations are handled is not explained.
Once a country raises the buffer it stays raised, so the data count the same early decision again and again. The model then says nothing clean about what leads a country to act for the first time.
Severity: 6.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000004 / version 2

Originator: Econometrician; stance: NARROW
The claim that CCyB probabilities are 'more sensitive to credit growth' under stronger FSC governance (abstract, introduction, conclusion) is not supported by any estimated governance-by-credit-growth interaction. Table 4A has one credit-growth coefficient pair for all governance groups. The larger probability responses in Table 5 (21%→50% for FSC strongest vs 7%→18% for FSC weakest; 50%→73% for FSC/MF sets) follow from baseline probabilities on a nonlinear link. Under a common slope, an index shift moves probability more when the baseline is nearer 50%. The same holds when Table 5 integrates over a random effect, because the attenuation depends on the baseline. The implied log-odds shifts across Table 5 rows are not uniform (about 0.4 to 1.4), so the table is not a clean single-slope computation and the estimand is undefined. Nothing in the paper tests whether governance changes responsiveness, and with about 14 events such a test would have low power. The sensitivity claim therefore has no evidential content beyond the positive credit-growth coefficient and cannot be offered as support for risk-mitigating use of the CCyB.
The paper says strong committees respond more to credit growth, but the model never allows the response to differ by committee type. The bigger probability jumps for some groups come from where they start on the logit curve, not from a tested difference in responsiveness.
Severity: 6.0; confidence: 7.8
Late: True; later valid response opportunities: 0

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The key regressor FSC strongest is partly constructed from CCyB-specific information, so its association with the CCyB outcome is partly mechanical. The 'good tools' clustering input is expanded in this paper to include a formal FSC recommendation on the CCyB, and the cluster includes France and the U.K., where the FSC sets the CCyB directly. Excluding those two countries cuts the coefficient from 6.54 (col. 5) to a statistically weak 4.65 (t=1.63). FSC weakest loses significance when both clusters are included. The authors acknowledge the non-monotone relationship between country traits and the cluster ordering. The strongest cluster is also correlated with rule of law, income and past crisis cost (Figure 3 table). The definition was revised within this study (adding the CCyB recommendation to 'good tools') after the earlier paper, which creates a forking path. A tool-independent strength measure (formal, chair, votes) is not shown. The headline 'three times more likely' also compares predicted probabilities (21% vs 7%) with other covariates, including the number of agencies, held at sample means, which does not correspond to any actual country type.
A committee counts as 'strong' partly because it has powers over this very buffer, so finding that strong committees use this buffer more is partly built in. Once the two countries where the committee sets the buffer directly are removed, the result is barely significant.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The abstract's claim that 'most FSCs are created for symbolic political reasons', and the functional-vs-symbolic inferences, go beyond what the regressions can test. The regressions condition on FSC existence and measure effects on CCyB use, not the reasons for creation. The mapping of coefficients to hypotheses is disjunctive and weakly falsifiable: functional delegation is supported if 'one or more' of several conditions hold, while symbolic delegation is supported by ≤0 or ≥0 on any one coefficient, so a null is read as symbolic and a positive as functional. Under this scheme the same coefficient pattern can be read as consistent with either hypothesis, and the authors themselves say symbolic delegation 'would not have a clear prediction' for powers. The 'most FSCs are symbolic' statement appears to follow from only 13 of 47 FSCs being strong, which is a descriptive fact about governance, not evidence on motives. A positive effect of strong FSCs may equally reflect selection of strong designs where governments already intended to act.
The regressions show which committees are associated with using the buffer. They do not show why governments created those committees, so the claim about political motives is not supported.
Severity: 5.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
Reporting and specification choices create a risk of selective results, and key quantities lack uncertainty measures. The authors state that the tables include 'only specifications and results ... that we found to be robust across other slightly modified specifications'. Many checks are 'not shown' (credit-gap measure, house prices, probit, financial-development controls, CCoB analysis, equation 9 and 11 probabilities). The 'three agencies or fewer' threshold, and the statement that FSCs with more than three agencies have a lower probability of using the CCyB than a single authority, comes from a linear combination of FSC exists and No. of FSC agencies. These are collinear by construction, since FSC exists=0 only when the number of agencies is 1. The reference group is just 11 sole-authority countries. No standard error or confidence interval is given for the net effect or the cutoff. Table 5 gives point probabilities without intervals, and the 50% vs 18% comparison in the text is described as 'significantly higher' without a stated test. With some comparisons resting on 2-6 countries, interval estimates are required.
Many checks are described but not shown, and the tables keep only specifications that held up. The reader therefore cannot judge how fragile the results are, and the numerical 'cutoff' effects come without margins of error.
Severity: 4.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
The contrast between CCyB results and SIB surcharge / CCoB results is used as 'supporting evidence' for the 'new analytical process' mechanism. It is not a valid test. The SIB regressions use 52 countries, a binary outcome built around a 1% threshold (25 of 30 'high' countries sit at exactly 1%), and a smaller set of governance measures. Hong Kong, Cyprus, Iceland and Malta are dropped, partly as 'outliers'. FSC is coded as 'formed early' (by 2016), which reclassifies later FSCs as no-FSC. A null on FSC strongest (t=−0.84) at this sample size is not evidence of no effect, and the difference between a significant CCyB coefficient and an insignificant SIB coefficient is not itself tested. FSC exists and No. of FSC agencies are significant in the SIB regressions. The authors treat that as 'similar', so governance does matter for the SIB outcome by the paper's own criterion. The CCoB analysis that carries part of the mechanism argument is entirely 'not shown'. The mechanism (new vs. established processes) is never measured directly.
The paper argues that committees matter for the buffer needing a new process but not for fixed-rule buffers. But a non-significant result in a small sample is not proof of no effect, and the CCoB evidence is not shown.
Severity: 5.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000009 / version 3

Originator: Econometrician; stance: MAINTAIN
Several table and text inconsistencies reduce reliability and call for a careful audit. (1) Table 7 col. 6 reports the same regressors as col. 5 (private credit-to-GDP, bank competition, financial-markets index, GDP, NPL, CB as PR, FSC exists, No. of agencies) plus FSC strongest, yet its log-likelihood (−28.89) is lower than col. 5's (−28.43). That is impossible for nested ML logits on the same 52 observations. The pseudo-R2 values (0.197, 0.184) agree with the reported LLs, so the anomaly is in the LL or the sample, not in the pseudo-R2. (2) Table 3 reports credit growth with mean 1.27 and s.d. 7.5, while Table 4 coefficients of 40-56 imply a different scaling. The private credit-to-GDP mean of 3.01 is in different units from the percent units used elsewhere. (3) The conclusion calls the robustness model a 'bivariate logit', while Section 5 describes a recursive probit. (4) The text names three 2015 users while Table 2 gives Czechia a 2015 first raise. This may reflect an announcement-versus-effective-date convention (see I000032). (5) The Table 4B column layout is hard to align with the text.
Some table entries do not line up with each other or with the text. One Table 7 column reports a worse fit even though it adds a variable to another column. This should be checked so readers can trust the numbers.
Severity: 3.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000010 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The abstract and conclusion state that the higher activation probabilities of strong-FSC countries are 'more sensitive to credit growth, consistent with the CCyB being used to mitigate systemic risk.' No specification includes an interaction between credit growth and governance. The evidence is Table 5, where a +1 s.d. shock to credit growth raises the predicted probability from 21 to 50 percent for strongest FSCs and from 7 to 18 percent for weakest FSCs. In a logit model with additive linear indices, the marginal probability response is mechanically larger at higher baseline probabilities. This is also why the response is larger with two agencies than with five. The result is therefore compatible with identical credit-growth slopes across governance types. No test shows that the slope differs by governance.
The claim that strong committees respond more to credit growth comes from how the logit curve works, not from a tested difference in responsiveness.
Severity: 6.5; confidence: 7.8
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The outcome is the level of the CCyB being above zero in each country-year, not a decision event. Because activation is almost absorbing (only the UK lowered it), post-activation years are serially dependent and mechanically coded 1, so the pooled panel overweights early activators. Norway (2013) and Sweden (2014) activated before the 2015 sample start. Yet the Methods section says the controls are 'for the year preceding the decision,' and Table 4A has only 14 activating countries. The 2019 observations use a partial year (through May 2019, with year-end data used when a decision was made in December). Governance variables Gi carry no time subscript, and the paper's FSC counts run through 2017. FSC existence, strength and CCyB authorities may therefore be measured after the activation they are meant to explain, and governance may have been shaped by the intent to use the CCyB. The mixed-timing rule for controls adds measurement error and look-ahead.
The data treat 'CCyB is on' as a repeated decision. Governance is dated later than some activations, so the results may reflect reverse timing and repeated counting of the same event.
Severity: 7.0; confidence: 6.8
Late: False; later valid response opportunities: 4

### I000012 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The 'FSC strongest' cluster is defined using 'good tools', which this paper expands to include a formal FSC recommendation on the CCyB. That makes part of the regressor CCyB-specific and overlapping with the CCyB-authority variables (FSC advises on CCyB). The paper's only purge test removes the UK and France, the two FSCs that set the CCyB directly. The coefficient then falls from 6.54 to 4.65 (t=1.63), marginal at best. The paper says FSCs make formal CCyB recommendations in eight countries and that overlap with general comply-or-explain is 'considerable but not complete'. The test therefore leaves the CCyB-recommendation channel in place, so the amount of contamination is not bounded by the evidence shown. The four-feature clustering (13/13/8/13, two clusters with WSS=0) is not validated for stability. No cluster or index built only from tool-independent features (formal, chair, votes) is shown. Readers cannot separate general governance strength from CCyB-specific powers.
Part of what makes a committee count as 'strongest' is having formal powers over the CCyB. The one check that removes two countries does not remove the other committees with CCyB roles, so how much of the result is built into the definition is unknown.
Severity: 6.0; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000013 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Inference is fragile given about 14 activating countries, 270 country-year observations and 5-9 covariates in a random-effects logit. Reported coefficients are very large (credit growth 39.54-56.26), which is consistent with near-separation. The tables report t-values with no stated clustering, no random-effects rho, and no small-sample correction such as Firth or exact methods. The reported log-likelihoods give joint LR tests of the governance block against the no-governance baseline (col. 1, LL −60.05) of about p≈0.12 (col. 3), 0.19 (col. 4), 0.22 (col. 5) and 0.23 (col. 6). Single-variable Wald statistics exceed what the nested log-likelihoods allow. For example, t=−4.05 on No. of FSC agencies implies a Wald chi-square of about 16, but dropping one variable from col. 3 gives a LR of at most 2×(60.05−57.17)=5.76. The paper does not say whether the t-values are ML-based, clustered or otherwise. The Table 6 robustness check is described as supportive, yet FSC strongest has t=1.66, CB sets CCyB is significant only at 10%, and PR sets CCyB is insignificant (t=−1.60) although the text says the authority variables 'remain significant'. The robustness description is therefore overstated and the primary significance levels are probably too optimistic.
With so few countries that switched the buffer on, the reported significance is shaky. A direct check on the authors' own likelihoods does not clearly reject 'governance does not matter', and the robustness check is weaker than the text says.
Severity: 6.5; confidence: 7.4
Late: True; later valid response opportunities: 0

### I000014 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Causal interpretation lacks credible identification. The activators are heavily European, such as Bulgaria, Czechia, Denmark, France, Germany, Iceland, Ireland, Lithuania, Luxembourg, Norway, Slovakia, Sweden and the UK. They share common regional regulatory frameworks, and the ESRB site is one of the data sources, but no EU, euro-area or SSM indicator, Basel-membership indicator or phase-in date is included. FSC formation, FSC size and authority allocation may all be correlated with this common framework. The only confounding controls reported are crisis severity indicators. The recursive probit used to address selection has no exclusion restriction beyond functional form, none of the selection-equation variables is significant, and the correlation parameter is not reported. This provides little evidence about endogeneity. The conclusion mentions a 'bivariate logit' while the text describes a probit.
Most countries using the buffer are in Europe, which has common rules and pressure to use it. The paper does not control for that, so governance may be picking up regional policy culture.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000015 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The 'three times more likely' claim (21% vs 7%, Table 5, from col. 5) has no test of the strongest-versus-weakest difference. FSC weakest is insignificant in col. 5 (−2.45, t=−0.63). The strongest cluster at mean agencies (21%) is close to the no-FSC probability (18%), so the contrast is against the lowest-activation group.
The committee-size threshold depends on the specification. Net effect relative to a sole authority (FSC exists=0, N=1) is: col. 3, 10.92−6.65(N−1); col. 5, 9.18−4.90(N−1); col. 6, 8.86−4.64(N−1). All three are positive only for N≤2. Only col. 4 (11.22−4.35(N−1)) gives N≤3. The text's 'three agencies or fewer' threshold, and the statement that more than three agencies is worse than a sole authority, therefore holds only in the FSC-weakest-only specification. In the preferred specifications 43 of 47 FSCs (those with three or more agencies) fall below the sole-authority baseline before cluster effects.
The 50%-vs-18% (two agencies) and 12%-vs-3% (five agencies) comparisons rest on few or no observations (only four FSCs have two agencies and two have six). They are extrapolations of an additive logit and carry no intervals.
The 'three times more likely' headline and the 'three agencies or fewer' cutoff are not backed by statistical tests. The cutoff changes with the specification, and the small- versus large-committee comparisons rest on a handful of cases.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000016 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The 'new analytical process' explanation relies on the contrast with the SIB surcharge, but that contrast is not established. (a) The conclusion says FSCs have 'little to no effect' on SIB surcharges, yet Table 7 reports FSC exists (2.20*, 2.53**) and No. of FSC agencies (−0.72**, −0.74**) as significant, which the text itself calls 'similar to results for using the CCyB'. Only FSC strongest is insignificant (−0.74, t=−0.84), and with n=52 and 30 positives this null is low-powered. (b) No formal test of equality of governance effects across the CCyB and SIB outcomes is reported. (c) The SIB outcome (minimum surcharge ≥1%) coincides with the Basel 1% floor, and 25 of the 30 positives sit exactly at 1%, so it may measure whether a country applies the Basel floor, not discretion. (d) The Wald statistics in Table 7 col. 5 are not consistent with the reported log-likelihoods: adding FSC exists and No. of FSC agencies to col. 4 raises the LL from −28.91 to −28.43, an LR of 0.96 on 2 d.f., while the reported t-values (1.95, −2.04) imply Wald chi-squares near 4 each. By nesting, dropping either variable alone cannot give an LR above 0.96. The significance on which the 'four or fewer agencies' threshold and the 'similar to CCyB' reading rest is therefore unreliable. (e) The CCoB analysis that carries part of the argument is entirely 'not shown'.
The comparison with the bank-surcharge tool cannot show that committees matter only for the buffer. The paper's own surcharge table is read two inconsistent ways, its significance stars do not match its own likelihood numbers, no test shows the two sets of effects differ, and the supporting buffer results are not shown.
Severity: 5.5; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000017 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The direct-authority results (Table 4B; 45–50% probabilities when the FSC or MF sets the CCyB) rest on six countries (FSC: France and the UK; MF/government: Denmark, Norway, Poland, Switzerland). Four of the six are activators (Denmark, France, Norway, UK), and Norway activated in 2013, before the sample. Together with the coding of 'FSC advises' (8 countries) and 'CB advises' (5), the identifying variation is a handful of countries, and the UK observations were edited (initial raise and decrease dropped as Brexit-related). The paper does not report leave-one-out estimates or any treatment of the UK editing. Interpreting this as showing that new entities 'establish a new macro-financial analytical process' is untested. The same pattern could arise from a government/MF decision-maker with a different political economy, or from small-sample coincidence.
The finding that finance ministries or committees using the buffer's setting power are more likely to turn it on is driven by about six countries, and it is not tested whether any single one drives it.
Severity: 5.5; confidence: 6.2
Late: False; later valid response opportunities: 4

### I000018 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Data construction and reporting are insufficiently documented for a hand-built dataset, and several inconsistencies appear:
- Governance coding (formal versus de facto FSC, 'good tools', 'single chair') is by the authors from websites and a self-reported IMF database, with no inter-coder checks or coding rules shown. The 'de facto' classification is subjective, and the description relies on earlier work.
- The reported results are selected: the paper says that only specifications 'we found to be robust across other slightly modified specifications' are included. Many results are 'not shown' (credit-gap, house prices, equity, financial development, probit, CCoB, equations 9 and 11), which makes forking paths impossible to evaluate.
- Table 3 lists credit growth as nominal private-sector credit growth with mean 1.27 and sd 7.5, while the text elsewhere refers to real credit growth. Private credit-to-GDP has mean 3.01 in Table 3 and about 100 elsewhere. This indicates inconsistent scaling or definition.
- The country counts vary (58, 55, 54, 52, 51; 270 versus 255 observations), and the text says three countries activated in 2015 (Hong Kong, Norway, Sweden), but Table 2 lists Czechia as first raising in 2015.
Without data or code release, none of this can be verified.
The data are assembled by hand with few checks shown, some results are left out, and numbers in the text, tables and figures do not always match.
Severity: 5.0; confidence: 6.2
Late: False; later valid response opportunities: 4

### I000019 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The paper's closing inference is that the results are 'consistent with elected officials creating the FSCs with the strongest governance and fewer agencies for functional delegation reasons, but most FSCs are created for symbolic political reasons.' The design does not test why FSCs were created. It tests correlations between current governance and CCyB use.
The stated predictions are weak: functional delegation is supported by any one of several coefficient signs, while symbolic delegation is described as having 'no clear prediction' for powers.
The abstract's claim about 'most FSCs' is at odds with Section 5, which says 'our results will not allow us to characterize FSCs as a collective group as being created for one reason than the other.' The claim appears to rest on only 13 of 47 FSCs being in the strongest cluster, which is a descriptive fact about governance.
Cluster membership is non-monotonic in country traits. The 'weakest' cluster has high rule of law and income, like the strongest, so cluster membership may proxy country type. The conclusion's wording that 'establishing accountability matters' presents an association as a causal mechanism.
The paper can show that some committee types go with more CCyB use. It cannot show why committees were created, and its own body text says as much. The abstract's claim about political motives should be dropped or heavily qualified.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000020 / version 2

Originator: Theorist; stance: MAINTAIN
The claim that governance 'increases the sensitivity of [the CCyB] probability to credit growth' (abstract, introduction, conclusion) is not supported by any estimated governance-by-credit-growth interaction. The Table 4A logit has one credit-growth coefficient pair for all governance groups, so differences in the Table 5 probability responses (e.g. 21%->50% for strongest vs 7%->18% for weakest) are produced by baseline probabilities and not by a governance-specific slope. Under a common conditional slope, a given index shift moves the probability more when the baseline is closer to 50%. The same holds if Table 5 integrates over a random effect, since the attenuation depends on the baseline. Table 5's implied log-odds shifts for the same credit-growth change range from about 0.4 to 1.4 across rows. So it is not a conditional single-slope calculation, and the estimand is undefined (see I000031). Either way, nothing in the paper tests whether governance changes responsiveness to credit growth. With about 14 events, such a test would have low power, so the data may be unable to settle the claim in either direction. The sensitivity claim therefore has no evidential content beyond the positive credit-growth coefficient and cannot be offered as support for risk-mitigating use of the CCyB.
The paper says strong committees respond more to credit growth, but the model never lets the response differ by committee type. Bigger probability jumps for some groups come from where they start on the logit curve, not from a tested difference in responsiveness.
Severity: 6.0; confidence: 7.5
Late: True; later valid response opportunities: 0

### I000021 / version 1

Originator: Theorist; stance: MAINTAIN
The dependent variable is an absorbing state (CCyB>0), coded 1 in every year after activation. With only 14 adopting countries and 270 country-year observations, repeated positive years from the same country are strongly serially dependent, and effective information is about 14 events. Four adopters (Norway 2013, Sweden 2014, Czechia 2015, Hong Kong 2015) activated before or at the sample start, so their t-1 covariates do not describe a decision. Time-invariant governance regressors with a random-effects logit, large coefficients (e.g. 40-130 on rate variables), and about 6-8 covariates relative to 14 events invite small-sample bias, separation, and understated standard errors. The 2019-only robustness regression (Table 6) does not fix this: 52 observations are used and most key variables lose significance. The 'decision' framing and the interpretation of coefficients as governance effects on the decision are therefore not warranted by this setup.
Once a country turns on the buffer it stays 'on' in the data, so the same adopter is counted as a success year after year. The true information is closer to 14 events than 270 observations, and a few countries activated before the sample started.
Severity: 6.5; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: Theorist; stance: MAINTAIN
The 'FSC strongest' measure is partly constructed from CCyB-specific governance. The 'good tools' variable that defines the strongest cluster (100% in the blue cluster) includes formal recommendation on the CCyB, in addition to hard/semi-hard tools; two of the 13 strongest FSCs directly set the CCyB and the rest rely on comply-or-explain. The regressor is thus mechanically correlated with the outcome's institutional channel, and the 'FSC advises/sets CCyB' variables are also in the model. The authors' own check that excludes UK and France drops the coefficient to 4.65 (t=1.63), below conventional significance, so the cluster effect is not clearly separable from direct CCyB authority. Clustering four binary traits also imposes an a priori strength ordering (e.g. labelling the olive cluster 'weakest' versus red), and 'FSC weakest' loses significance (t=-0.63) when entered with 'FSC strongest'. The reading of the cluster dummies as a graded measure of governance strength is therefore judgmental.
The 'strongest FSC' label is built in part from whether the FSC has a formal role on the CCyB itself. Finding that such FSCs are linked to CCyB use is therefore partly built into the variable. Once the two countries where the FSC directly sets the buffer are dropped, the result is no longer clearly significant.
Severity: 6.0; confidence: 6.8
Late: False; later valid response opportunities: 4

### I000023 / version 1

Originator: Theorist; stance: MAINTAIN
Governance is entered as time-invariant G_i, while FSCs were created across the sample and before it (12 before the crisis, 47 by 2017), and many CCyB-related roles were assigned alongside implementation. If G_i is measured at the end of the sample, early-year observations (2015-2016) are assigned governance features that did not yet exist, and activation may precede or cause the assignment of tools or advisory roles (reverse causality). Confounding is addressed only by crisis cost or NPL controls. The strongest-FSC countries differ systematically in rule of law, income, and financial development, and cross-country EU/ESRB-driven policy diffusion is not controlled. The recursive probit is unidentified except through functional form: the authors state none of the FSC-equation covariates is significant, and the results are not shown. The conclusion also calls it a 'bivariate logit' while the text calls it a recursive probit. The paper thus cannot claim that governance 'affects' or 'has meaningful effects on' activation.
The governance measures are fixed snapshots, not tied to when each FSC or role was created, and countries that want to use the buffer may be the ones that build strong institutions. The checks for this don't solve the problem, so the results show association rather than effect.
Severity: 6.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000024 / version 1

Originator: Theorist; stance: MAINTAIN
The inference from regression coefficients to motives for creating FSCs (functional vs symbolic delegation) is not identified. An outcome effect of an FSC, once it exists, does not reveal why elected officials created it, and symbolic creation can coexist with tool-bearing committees. The predictions are asymmetric and allow any single supporting coefficient to count: functional delegation requires FSC exists >0 plus one or more of several conditions, symbolic requires any one of several conditions, and the manuscript itself says symbolic delegation has no clear prediction on powers. The statements that 'most FSCs are created for symbolic political reasons' (abstract) and that the results 'suggest a functional delegation motive' are therefore overreaching. In addition, the strongest FSC at mean agencies has a 21% activation probability, versus 18% with no FSC (Table 5), so the central comparison is stronger-vs-weakest FSC, not FSC-vs-sole-authority. The 'three times more likely' statement is a ratio against the lowest-activation cluster and is obtained with the number of agencies held at its mean; no standard errors are reported for these probabilities or their differences.
Showing that strong FSCs go with more CCyB use does not show why politicians created them. And a strong FSC is hardly more likely to use the buffer than having no FSC at all, so the '3x' headline mostly reflects weak FSCs doing very little.
Severity: 5.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000025 / version 1

Originator: Theorist; stance: MAINTAIN
Robustness of the key FSC-strength result is overstated and the reported specification set is selected. The authors state the tables include only specifications 'we found to be robust across other slightly modified specifications', implying specification search. The FSC strongest coefficient is significant at 5% only in the joint specification (col. 5) and 1% in col. 3; it falls to t=1.63 when UK and France are removed and to t=1.66 (10%) in the 2019 cross-section. The 'FSC weakest' coefficient is significant only at 10% alone and insignificant jointly. FSC exists is insignificant in col. 5 and in Table 4B col. 7-9. Additional alternatives are mentioned only as 'not shown' (house prices, credit gap, financial development indexes, probit, recursive probit, CCoB results). Unreported negative results and selection of reported ones make p-values hard to interpret in a sample with 14 events.
Many checks are described but not shown, and the paper says it reports only specifications that held up. With so few adopters, the main FSC result gets weaker or loses conventional significance in several of the checks that are shown.
Severity: 5.0; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000026 / version 1

Originator: Theorist; stance: MAINTAIN
The CCyB-vs-SIB contrast, used as supporting evidence for the 'new analytical process' mechanism, is not established. (i) The conclusion says FSCs have 'little to no effect' on SIB surcharges, but Table 7 shows FSC exists positive (2.20*, 2.53**) and No. of FSC agencies negative (-0.72**, -0.74**), the same pattern as for the CCyB; only FSC strongest is insignificant. (ii) The difference between significant and insignificant results is not itself tested; a formal test of equality of governance effects across the two tools is missing. (iii) Both the SIB sample (52 cross-section, 30 vs 22 split) and the outcome (minimum surcharge ≥1%, which coincides with the Basel GSIB floor) are weak measures of discretionary stringency, so null estimates have low power. (iv) The distinct 'tipping' agency numbers (3 vs 4) are derived from point estimates without confidence intervals. (v) The mechanism ('new process', rule-writing embedded in regulator) is an assertion; there are no tests using process variables. The CCoB evidence is entirely 'not shown'.
The paper uses the SIB surcharge as a contrast case where FSCs supposedly do nothing, but its own SIB table shows FSC presence and size matter in the same way. Nothing formally shows the CCyB and SIB effects differ, so the 'new process' explanation is a story, not a result.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000027 / version 1

Originator: Theorist; stance: MAINTAIN
The authority-to-set results rest on a very small treated group. Only six countries have an FSC or MF setting the CCyB (2 FSC + 4 MF/government), four of which activated (Denmark, France, Norway, UK per Table 2). The omitted category in several specifications is a heterogeneous mix. The 45-50% probability quoted for 'FSC/MF sets or FSC advises' lumps together a setting role with an advisory role even though the advisory coefficient is insignificant. The probabilities are computed at the means of covariates and presented without confidence intervals. Explanations (new process, accountability) are offered for differences that could reflect country-specific features of the few adopters (Nordic and larger European economies with other accountability arrangements, ECB/SSM powers). The inference that 'FSC or ministry of finance authority triples the probability' is not robust to a small-sample treatment.
The finding that FSCs or finance ministries setting the buffer matters comes from six countries, four of which turned it on. That is too thin to attribute the difference to 'new processes'.
Severity: 5.0; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000028 / version 1

Originator: Theorist; stance: MAINTAIN
The agencies-count result is interpreted via a linear specification in No. of FSC agencies with an FSC-exists dummy. The conclusions that FSCs with more than three agencies are less likely to activate than a sole authority, and that the strongest FSCs have a 50% probability with two agencies, require extrapolating the linear count effect. There are only four two-agency FSCs (Table 1) and strongest-cluster FSCs average 4.08 agencies, and no confidence intervals for these net effects are given. The coordination-cost reading is also confounded with financial-system complexity, which the authors dismiss using an unshown, insignificant financial-market-development control.
The claim that small FSCs work best leans on a straight-line effect of committee size and on a handful of two-agency committees; its uncertainty isn't shown.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000029 / version 2

Originator: Theorist; stance: MAINTAIN
Several reporting inconsistencies impede interpretation and replication. Table 3 reports credit growth with mean 1.27 and s.d. 7.5, and private credit-to-GDP with mean 3.01. These units do not match the stated definitions or the regression coefficient magnitudes. The text says three economies had the CCyB above zero in 2015 (Hong Kong, Norway, Sweden), while Table 2 also lists Czechia with a 2015 first raise. The conclusion refers to 'bivariate logit' estimations, while Section 5 describes a recursive probit. The SIB regressions date governance as of the year before adoption (and 'formed early'), while the CCyB regressions use a time-invariant G_i, so the two outcomes are measured differently.
Some units and descriptions in the tables and text do not match each other and should be cleaned up.
Severity: 2.0; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000030 / version 1

Originator: Econometrician; stance: MAINTAIN
The Table 5 probabilities, which carry the headline quantitative claims ('three times more likely', 50% vs 18%, 21%→50%), cannot be reproduced from the Table 4A coefficients, and the estimand is not defined. In col. 5, FSC strongest (6.54) minus FSC weakest (−2.45) is about 9 log-odds points, yet Table 5 reports 21% vs 7%, a gap of about 1.3 log-odds. The agency coefficient of −4.90 implies about −14.7 over three additional agencies, yet Table 5 moves from 50% (2 agencies) to 12% (5 agencies), about 2.0 log-odds. Latent coefficients are therefore 5–7 times larger than the probability-scale effects. This is only consistent with population-averaging over a very large random-effect variance (sigma_u of order 10 or more on the logit scale), or with some undisclosed calculation. Neither sigma_u/rho nor the averaging method is reported, and the note says only that 'all regression variables are set at their means'. If the variance is that large, country heterogeneity dominates the likelihood. The governance coefficients, which are identified from time-invariant regressors and about 14 positive countries, are then weakly identified, and the very large coefficients (credit growth 40-56, CPI 61-133) partly reflect this scaling rather than substantive effects. The reader cannot tell whether the probabilities are conditional on a zero random effect (which would be near 0 or 1 at these coefficients) or marginal, nor how credit growth is scaled (Table 3 gives mean 1.27 and s.d. 7.5, which would make a coefficient of 47 per unit implausible). Without sigma_u, the averaging method and interval estimates, none of the headline probability comparisons can be checked or given uncertainty.
The percentages quoted in the headline results do not follow in any obvious way from the regression coefficients in the tables. The authors do not say how they were calculated, so readers cannot check them or know how uncertain they are.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000031 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The Table 5 probabilities and 'sensitivity' figures cannot be reproduced from the Table 4A coefficients as described, and the random-effects variance needed to interpret them is not reported.
(a) Table 5 is said to set all regression variables at their means. In Table 4A col. 5 the coefficient on No. of FSC agencies is −4.90 per agency. Table 5 (Eqn 5) shows the strongest-cluster probability falling from 0.50 at two agencies to 0.12 at five, a log-odds change of about −1.99, or −0.66 per agency. That is roughly one seventh of the estimated coefficient. A conventional logit evaluation would put the five-agency probability far below 1%. The weakest cluster behaves the same way (0.18 to 0.03).
(b) The credit-growth shift shows a related mismatch. Table 3 gives an s.d. of 7.5 on the percent scale. The coefficients of 47.40 (t-1) and 31.90 (t-2) must therefore be per unit decimal. A 1 s.d. rise in both lags then implies about 0.075×79≈5.9 log-odds. Table 5 implies about +1.3 for the strongest cluster.
(c) For the strongest cluster, the implied log-odds shift for the same credit-growth change differs by agency count: about 1.3 at the mean count, 1.1 at two agencies and 0.5 at five agencies. A conditional logit with one slope would give the same shift in every case.
The likeliest explanation is that Table 5 integrates over a random-effect distribution with a very large variance. The coefficients of 40-130 and constants of −11 to −21 are consistent with this. The paper does not state it, and sigma_u or rho is never reported. The scale of the Table 4 coefficients cannot be interpreted without it. The headline magnitudes (21% vs 7%, 50% vs 18%, 'three times more likely', the 'significantly higher' comparison) and the sensitivity comparisons all rest on Table 5. They cannot be verified or given intervals as presented.
The probability table does not follow from the coefficient table in the way the paper says. For example, the coefficient on committee size implies a far steeper fall in probability than the table shows. The paper also never reports how much unexplained country-to-country variation the model assumes. The headline percentages therefore cannot be checked.
Severity: 5.0; confidence: 6.7
Late: False; later valid response opportunities: 2

### I000032 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The CCyB outcome's date convention and at-risk set are not documented, which matters because the dependent variable is hand-built. (1) The paper notes that banks are generally given a year to meet a higher CCyB. Table 2 reports a 'year of first raise', but the paper does not say whether that is the announcement or the in-force date. The covariates are lagged one year as 'information authorities would have in hand'. If the outcome is the in-force rate, the relevant information set is plausibly two or more years earlier. If it is the announcement date, the 2019 observations (data through May) are a partial year. The December-decision rule that shifts the covariate year adds a further mixed convention. The mismatch between the text's three 2015 users (Hong Kong, Norway, Sweden) and Table 2's Czechia with a 2015 first raise is consistent with exactly this ambiguity. (2) The specification restricts zeros to countries that 'have a framework to implement'. The balanced 270 = 54×5 is compatible with that restriction holding for all countries throughout, but the paper gives no framework-operational dates by country. Readers cannot verify that no pre-operational country-years enter as zeros, a risk given that Basel III adoption timing varied (the SIB sample drops Chile and Colombia on adoption grounds). The Table 6 cross-section also falls from 54 to 52 countries without explanation.
The paper does not say whether 'activated' means announced or in force, even though banks get a year to comply. It also does not document when each country's buffer framework became operational. Either gap could distort what the regressions measure, but the record does not show that it does.
Severity: 4.0; confidence: 4.0
Late: True; later valid response opportunities: 0

### I000033 / version 2

Originator: Theorist; stance: MAINTAIN
The pooled specifications in Tables 4A-4B contain no year effects or time trend. The outcome is an absorbing state, so the number of countries coded 1 rises mechanically from 3 in 2015 to 14 in 2019 (Section 2, Figure 2). Any regressor that trends or cycles over 2014-2018 can load on this common rise without bearing on the decision. Candidates are credit growth, GDP growth and inflation, and the text says countries remain in an expansion phase. After activation, a country's later 1s are fixed, so the t-1 and t-2 covariates in those years carry no information about the decision. The large, significant credit-growth, GDP-growth and CPI coefficients (credit 39-56, CPI 61-133) can therefore partly reflect the drift of the 1s. The 'risk-sensitive CCyB' reading in the abstract relies on the credit-growth coefficient. The 2019 cross-section in Table 6 is too low-powered (about 14 events) to separate trend from within-year response. Its t-2 credit coefficient is 24.97 (t=1.94) and its t-1 coefficient is about zero, so I do not rely on it. Year dummies, or a first-activation hazard with calendar-time effects, would separate the two.
Each year more countries switch the buffer on, and the data never switch it off. Without year controls, anything that rises over time, such as credit growth, can look like a cause of switching on.
Severity: 5.0; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000034 / version 1

Originator: Theorist; stance: MAINTAIN
Table 2 allows country-level event counts by governance cell, and they show how thin the identifying variation is. Among the 14 activators, 7 are in FSC strongest (of 13 countries), 1 is in FSC weakest (Ireland, of 13), 3 are in FSC-but-neither (Bulgaria, Norway and Sweden, of 21), and 3 are in no-FSC countries (Czechia, Lithuania and Slovakia, of about 11). The ever-activated shares are about 54%, 8%, 14% and 27%. The raw pattern is not that FSCs generally help. Sole-authority countries activate at a higher rate than FSC-but-neither countries, and the FSC advantage sits in the strongest cluster alone. The Table 4A coefficients on FSC exists (+9 to +11) and No. of FSC agencies (−4.4 to −6.7) are identified mainly off 3 non-FSC activators in a reference group of about 11. The FSC weakest coefficient and the '3x' contrast rest on a single weakest-cluster event. The paper's functional-versus-symbolic tests (net FSC-exists plus agencies effect, weakest <0) and the 'three or fewer agencies' threshold are therefore driven by the exact placement of 1 to 3 countries. The paper reports no cell counts, no leave-one-out, no exact or penalized inference, and no sensitivity to Ireland's coding.
Just one country in the 'weakest' group and three countries with no committee carry much of the evidence on weak committees and on the number of agencies. The paper does not show how the results change if any one of them is moved or dropped.
Severity: 5.5; confidence: 6.7
Late: False; later valid response opportunities: 2

### I000035 / version 1

Originator: Theorist; stance: MAINTAIN
The paper reports random-effects logit coefficients, including 40-130 on credit growth, inflation and fiscal cost, and does not report the random-effect variance or rho. In a random-effects logit, coefficients are on a conditional latent scale. They are inflated relative to population-averaged effects by an amount that depends on the unobserved country-effect variance. With an absorbing outcome and only about 14 events, that variance is plausibly very large. The panel governance coefficients are 4-15 times larger than the 2019 cross-section analogues: FSC strongest 6.54 vs 1.44, FSC exists 9.18 vs 0.59, and No. of FSC agencies −4.90 vs −0.50. This is consistent with scale inflation, although the specifications differ. Table 5 reports 'probabilities with all other variables at their means' and does not say whether the random effect is set to zero or integrated out. If it is set to zero, these are probabilities for a hypothetical median-effect country and not population-average activation probabilities. Ratios such as '21% vs 7%' and the probability gaps by agency count then lack a clear interpretation. The 2019 cross-section cannot 'confirm' magnitudes that sit on different scales.
The paper does not say how much unexplained country-to-country variation the model assumes. That variation changes the size of every coefficient and the meaning of the percentages in Table 5, so the headline probabilities cannot be read as simple chances of activation.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000036 / version 1

Originator: Data_Scientist; stance: not yet stated
The paper's purge test for FSC strongest recodes the UK and France to 0 and keeps them in the sample (N stays 270 and 54 groups in col. 6). It does not drop them. These two countries are strong-governance activators, and they are moved into the comparison group together with all other FSC countries and sole-authority countries. This mechanically depresses the coefficient (6.54 to 4.65, t=1.63). The test therefore cannot be read as a clean estimate of the governance effect net of direct CCyB setting. The paper uses it to say 'stronger governance plays a role separate from a direct authority', and critics use the drop as evidence of contamination. Neither inference is warranted. A clean check would drop the two countries, or add a separate indicator for FSC-sets-CCyB while keeping them in the strongest group. Both would be needed alongside a strength index built without CCyB roles.
The check meant to separate general committee strength from direct control of the buffer moves the UK and France into the comparison group instead of removing them. That biases the result downward, so the check proves little in either direction.
Severity: 3.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000037 / version 1

Originator: Theorist; stance: not yet stated
FSC exists equals 1 exactly when N≥2, so the pair (FSC exists, No. of agencies) is a linear spline with a jump between N=1 and N=2. The exists coefficient is the intercept shift at the extrapolated point N=0. Its sign and significance are a mechanical mirror of the agency slope, because the two estimates are strongly negatively correlated. Requiring 'coefficient on FSC exists >0' as a necessary condition for functional delegation, and citing it as 'positive and significant', is therefore not a diagnostic of anything economically meaningful. Only the net contrasts at observed N (with standard errors) are interpretable. Those contrasts are positive only for N≤2 in most specifications, which conflicts with the text's 'three agencies or fewer'.
The paper treats 'FSC exists is positive and significant' as a test of the functional-delegation motive. But that coefficient is mostly offset by the agency-count coefficient, so its sign alone says very little.
Severity: 3.5; confidence: 6.0
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 16

Total tokens: 2096449

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
