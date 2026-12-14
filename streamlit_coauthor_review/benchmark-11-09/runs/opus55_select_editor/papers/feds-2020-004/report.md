# exp-12 review: COMPLETE

Run: 20261107_022604_8e7e73478e
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A useful descriptive study on a valuable data combination (2016 SCF literacy, self-assessed knowledge, expectations and balance sheets). It credibly shows that objective literacy is robustly associated with equity participation and more weakly with bond participation. Self-rated knowledge has a small additional association with equity participation, and conditional shares are largely unrelated to either. The manuscript overstates its findings. The abstract and conclusion contradict several of its own estimates and advertise heterogeneity analyses that are absent. The discretized confidence check is inconclusive but presented as confirmatory. The intensive-margin and quantile results lack selection treatment and diagnostics. Asymmetric equity and bond definitions and the omitted financial wealth control cloud interpretation, and causal and policy language contradicts the stated correlational design. All of this is repairable with existing data. Novelty: empirical MEDIUM, methodological LOW, theoretical NONE, policy LOW. Insight LOW. Repair scope 2. Verdict: RESUBMIT.

## Rationale

Scope of the record. All three reviewers (Econometrician, Data_Scientist, Policymaker) completed PRE, both debate rounds and POST. Every debate call returned successfully. No issues were retracted. One issue (I000020) was narrowed in POST.

The supplied manuscript text is truncated partway through the conclusion, and the regression tables are not reproduced in it. Claims about specific coefficients (Tables 2–4, E.1) and about the conclusion's later wording therefore rest on reviewer reports. Those reports are mutually consistent and were cross-checked in debate (A000011 and the I000009 owner reply). Several of the most consequential mismatches can be confirmed directly from the visible text:
- The abstract says confidence 'additionally increases the probability of holding risky assets and bonds'. Section 5.2 says that for bonds 'only the impact of objective financial literacy is positive and precisely measured'.
- The abstract claims heterogeneity 'with the distribution of wealth' and across age, education and race. Section 5.3 presents only the overconfidence dummies and the gender interactions.
- Section 5.3 says discretized confidence measures 'matter on top of' measured literacy.
- Section 5.2 reads UQR coefficients as describing 'households generally holding riskier assets – given their set of covariates'.
- Section 5.4 says the estimates are conditional correlations, yet the introduction offers the findings as 'a potential policy tool'.
- The introduction reports a mean of 7.35 and refers to expectations of 'much better' on a three-category item.

Strongest credible contribution. All reviewers agree on what survives. The 2016 SCF pairs the three standard literacy items, a 0–10 self-assessed knowledge score and an economic-expectations item with a full household balance sheet. The paper handles multiple imputation and replicate-weight inference appropriately. It produces a useful US descriptive benchmark: objective literacy is robustly associated with equity participation (about 0.06 per point) and more weakly with bond participation. Self-rated knowledge has a small positive association with equity participation only (about 0.005 per point). Conditional shares are largely unrelated to either. The authors also openly disclaim causality.

Soundness: current concerns. The current objections fall into five clusters.

(1) Reporting fidelity (I000005, I000009, I000019 as overlapping duplicates; I000001, I000013 as duplicates). The abstract and conclusion misstate the paper's own results and advertise heterogeneity analyses that do not exist. The UQR varies outcome quantiles, not wealth. Confidence was high and uncontested. The query in A000011 about rounded coefficients was answered by the owner, who reported the age and p90 confidence SEs as insignificant.

(2) Confidence beyond literacy (I000002, I000010, I000018). Debate materially refined this cluster. A000001, A000006, A000007, A000009 and A000010 established that the Table E.1a within-stratum gaps (about 0.008–0.009, SEs 0.012–0.020, untested) are compatible with the small continuous slope. All owners accepted that the check is inconclusive rather than contradictory, and that the gaps are not a mechanical collinearity artifact. The current versions say the robustness check provides no independent support and is misreported as confirmatory. Coarse three-item literacy measurement and the respondent-versus-couple wording also leave the 'beyond literacy' interpretation open.

(3) Intensive margin (I000004, I000012; I000006, I000011). The 'breaks down' claim compares significance across separate participant-only regressions. There is no test of equality across margins and no selection treatment. Debate narrowed the power concern (A000004, A000012): the equity null is fairly tight, so power matters mainly for bonds. Debate also showed the bond economic-confidence sign flip is ambiguous between selection and a safe-asset classification story (A000013, A000014). On the UQR, A000002 and A000005 showed that the p90 constants are not evidence of a ceiling. That evidence was dropped. What remains is missing mass-point and density diagnostics, very large p90 bond SEs, a conditional-quantile misreading of unconditional estimates, and roughly 30 focal coefficients with no multiplicity consideration.

(4) Measurement and specification (I000007, I000014, I000020, I000022). Equity includes retirement accounts, annuities and 529 plans, with no direct-versus-plan split. Bonds are measured only through direct instruments, largely cash-like, yet are labelled 'risky'. Financial wealth is omitted as a control. I000020 was narrowed in POST to drop the ceiling assertion. I000012 v2, I000018 v2 and I000020 v2 were raised or revised late and received no peer response. They should be read as owner-narrowed propositions that were untested in their final form, not as conceded. Their substance overlaps heavily with versions that were debated.

(5) Causal and policy overreach (I000003, I000015, I000017), plus the interpretation of the expectations variable (I000008, I000021) and documentation gaps (I000016). These are calibration and reporting defects with high confidence. No reviewer treats them as fatal.

Disagreement and residual uncertainty. No reviewer argues that the central participation association is invalid. The remaining disagreement is about magnitude and interpretation. Is the confidence slope small but real, or an artifact of literacy measurement error? Is the intensive-margin null driven by selection, by plan defaults, or by genuine absence of an effect? The record cannot settle these questions. The paper's missing diagnostics are what prevent resolution, and silence on the late versions does not confirm them.

Novelty. Empirical novelty is MEDIUM: a new joint measurement of literacy, confidence and balance sheets in a representative US survey, bounded by a single cross-section and associational design. Methodological novelty is LOW, since LPM, OLS, RIF-UQR and Rubin rules are all standard. Theoretical novelty is NONE, as there is no model and the hypotheses are drawn from prior work. Policy novelty is LOW: one generic sentence with no welfare, cost or targeting analysis.

Insight is LOW. The extensive/intensive and objective/subjective framing is useful. However, the paper does not explain the margin difference or the sign reversal of economic confidence across bond margins, and it overreads both the UQR results and Table E.1a.

Repair scope is 2 for all three reviewers. Substantial reanalysis and rewriting are needed, but the data and design can deliver them and no new identification is required.

Verdict. The central descriptive contribution holds. The headline framing, the confidence-beyond-literacy robustness claim, the intensive-margin interpretation and the policy language do not hold as written. Repair is feasible within the same paper. RESUBMIT.

## Author letter

Dear authors,

Thank you for a paper built on a valuable data combination. The 2016 SCF lets you study objective literacy, self-assessed financial knowledge and expectations about the economy alongside a full household balance sheet. Your handling of multiple imputation and replicate weights is careful, and your Limitations section is candid about causality. All three reviewers regard the core descriptive finding as credible and useful. Objective literacy is robustly associated with equity participation and more weakly with bond participation. Self-assessed knowledge has a small additional association with equity participation. Conditional portfolio shares are largely unrelated to either. The manuscript in its current form, however, claims considerably more than its own estimates show. A substantial revision is needed before it can be assessed as a finished contribution.

1. Align the summary text with your tables. The abstract says self-confidence increases the probability of holding bonds, but Section 5.2 says only literacy is precisely estimated for bonds. Reviewers report Table 2b confidence coefficients of about −0.000 to −0.001, not significant. Reviewers also report three problems with the conclusion: it says the conditional equity share still rises with literacy, against a Table 3a coefficient of 0.007 (n.s.); it places the negative quantile effect at p75, whereas it appears at p90; and it attributes share differences to race when the race result concerns participation. The significant negative coefficient on economic confidence for bond participation is not discussed, even though the same variable is positive for bond shares. The text gives a confidence mean of 7.35 where Table 1 gives 7.27. It describes a 'much better' category that the three-category item does not contain. It calls a sample correlation 'imprecisely measured'.

2. Either run or remove the heterogeneity claims. The abstract and conclusion state that relevance varies with the wealth distribution and across age, education and race. No such analysis appears; the UQR is over the outcome share distribution, not over wealth.

3. Recalibrate the 'confidence beyond literacy' claim. Table E.1a does not confirm it. The within-literacy-group confidence gaps are about 0.008–0.009 with SEs of 0.012–0.020, and no tests are reported. The table is compatible with your small continuous slope but provides no independent evidence for it. Please do the following:
- Report the cutoffs and cell sizes.
- Test sound = under and over = base, separately and jointly.
- Report standardized effect sizes.
- Estimate literacy flexibly (item dummies and interactions) to address measurement error in a three-item score.
- Discuss the mismatch between the self-rating, which asks about the respondent and partner, and literacy, which is measured for the respondent only.

4. Rework the intensive-margin analysis. 'Breaks down' currently rests on comparing significance across separate participant-only regressions. Please do the following:
- Test whether participation and share coefficients differ.
- Add a two-part, fractional-response, selection-corrected or bounds analysis.
- Distinguish the reasonably precise equity null from the underpowered bond results (N=769).
- For the UQR, report the share of participants at 0 and 1 and show density and bandwidth sensitivity.
- Acknowledge multiplicity across the many quantile coefficients.
- Interpret the coefficients as unconditional distributional effects, not as the behaviour of particular households or as 'mean reversion'.

5. Stress-test outcome definitions and controls:
- Separate direct equity holdings from retirement-account, annuity and 529 exposure, since the latter is shaped by employer plans and defaults.
- State how bond funds and fixed-income retirement holdings are classified.
- Show bond results excluding savings bonds, CDs and T-bills, and stop labelling the bond category 'risky'.
- Add financial wealth or a defensible financial-resource control, or show sensitivity to its omission.
- Treat the economic-expectations item as categorical in a robustness check, and discuss fieldwork timing and partisanship.

6. Bring causal and policy language in line with Section 5.4. Replace 'impacts', 'positively affect', 'increases the probability' and 'dampens risk appetite' with associational wording. Drop the policy-tool sentence, or restrict it to motivating experimental evidence. The paper has no welfare, cost, targeting or institutional-channel analysis, and the speculation that literacy effects would strengthen under IV is not evidence.

7. Improve documentation:
- State how weights enter the point estimates.
- Describe how don't-know and refused answers are coded.
- Explain how N is obtained.
- Give the units for the IHS transformation.
- Fix the appendix cross-references and the 'Working' versus 'Employed for wage' labelling.
- Report the Probit results rather than making them available on request.

We believe a revised paper framed as a careful descriptive benchmark, with these corrections, could make a clear and credible contribution.

## Revision path

(1) Line-by-line audit of the abstract, introduction, Section 5 and conclusion against Tables 1–4 and E.1–E.2. Correct the bond-confidence, conditional-share, p75/p90, age, race-share and descriptive-statistic statements, and discuss the −0.008** economic-confidence coefficient on bond participation and its sign reversal for bond shares.
(2) Either estimate wealth-, age-, education- and race-stratified or interacted models, or delete those claims. Do not equate outcome quantiles with the wealth distribution.
(3) For confidence beyond literacy:
- Report cutoffs and cell sizes for the discretized groups.
- Report formal and joint tests of the within-stratum contrasts.
- Report standardized effects.
- Add item-level or flexible literacy specifications.
- Describe Table E.1a as inconclusive.
(4) For the intensive margin:
- Test equality of participation and share coefficients.
- Add a two-part, fractional, selection or bounds analysis.
- Report mass points at 0 and 1 plus RIF density and bandwidth diagnostics.
- Address multiplicity.
- Reinterpret the UQR coefficients correctly.
- Separate the equity (bounded small effect) and bond (underpowered) conclusions.
(5) Outcome and control robustness:
- Split direct from retirement-account equity.
- Document the bond classification and show results excluding cash-like instruments.
- Relabel bonds.
- Add a financial-resource control or sensitivity check.
- Add a categorical treatment of the expectations item.
(6) Replace causal language with associational language, and remove or tightly qualify the policy-tool statement.
(7) Complete the documentation of weights, missing-response coding, sample size, IHS units, appendix references and the Probit results.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The data and basic design support a credible descriptive paper. Literacy robustly predicts equity participation, and bonds participation more weakly; the confidence association is small; allocation results are mostly null. However, the manuscript's headline claims outrun its evidence. The abstract asserts heterogeneity by wealth, age, education and race that is not presented. It uses causal vocabulary and policy implications despite the admitted lack of identification. The 'confidence matters beyond literacy' claim is fragile: the over/under-confidence robustness table does not show an independent confidence effect, and the measured effect is small. The conclusion misstates several results relative to the tables. These are repairable within the same paper through reanalysis and reframing, so RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimators are standard: LPM/OLS on SCF implicates and RIF/UQR from the literature. They are applied without any new identification or estimation idea. |
| empirical | MEDIUM | This is the first SCF wave with literacy and confidence items jointly observed alongside detailed balance-sheet data. It provides US evidence on the participation and allocation margins that complements the European and Chinese literature. The contribution is bounded because the design is cross-sectional, correlational, and based on a single wave. |
| theoretical | NONE | No model is developed. The hypotheses are directional, taken from prior literature, and not derived from any structure. |
| policy | LOW | Policy relevance is asserted ('potential policy tool', financial-knowledge initiatives), but correlational evidence and mixed intensive-margin results do not support specific policy implications. |

Insight: LOW — The paper reports a useful extensive-versus-intensive-margin contrast. It offers little explanation for why confidence or literacy should matter for participation but not for shares, or for the sign reversal of economic confidence across bonds participation and shares. The 'mean-reverting' reading of the UQR results is an unsupported narrative.
Repair scope: 2 — The data are sufficient for the corrected descriptive paper. Repair requires substantial reanalysis and reframing. This includes dropping or demonstrating the unsupported heterogeneity claims, probing the confidence-beyond-literacy result, treating selection and outcome definition on the intensive margin, reconciling text and tables, and removing causal and policy language. It does not require new data.
Revision path: (1) Reframe throughout as conditional associations: remove 'impact', 'affects', 'dampens risk appetite' and the policy-tool framing. (2) Either show the claimed heterogeneity by wealth, age, education and race, or delete it from the abstract and conclusion. Do not equate quantiles of the outcome with wealth distribution. (3) Re-examine 'confidence beyond literacy': report standardized effect sizes, model literacy flexibly (item-level dummies, interactions), reconcile with Table E.1, and discuss measurement error in a 3-item literacy score. (4) Treat the intensive margin explicitly: address selection, separate retirement-account holdings from discretionary holdings, and test whether participation and allocation effects differ rather than comparing significance. (5) Add financial wealth or a defensible alternative control, state how survey weights enter the regressions, and define the economic-confidence variable consistently. (6) Audit every text claim against Tables 2–4 and E (details below) and correct the discrepancies. (7) Limit UQR interpretation, report mass points at 0 and 1 and sample sizes, and acknowledge multiple testing.

### Data_Scientist: OK

Verdict: RESUBMIT
The project is a sensible descriptive study on valuable data, and the core result (literacy predicts equity and bond participation, with a small additional confidence association for equities) appears supported. But the headline text materially misstates the paper's own tables on bonds, intensive-margin literacy and the quantile results. The discretized overconfidence robustness check does not support the confidence-beyond-literacy claim it is cited for, and several abstract-level claims (wealth, age, education and race heterogeneity) have no corresponding analysis. The quantile and conditional-share analyses ignore the bounded outcome, mass points and selection. These problems can be repaired within the existing data and the same paper, so a resubmission is warranted rather than rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper applies a linear probability model, OLS on shares, and RIF unconditional quantile regressions. All are standard and none is adapted to the bounded, mass-point share outcome. The multiple-imputation and replicate-weight handling follows SCF convention. |
| empirical | MEDIUM | The 2016 SCF is the first wave to combine literacy, self-assessed knowledge and economic expectations with detailed holdings, and the paper reports new US facts on both margins. The novelty is bounded because the analysis is cross-sectional and associational, and several reported results are misdescribed in the text. |
| theoretical | NONE | There is no model. The hypotheses are directional expectations drawn from prior empirical work, and the 'mean-reverting' interpretation is informal. |
| policy | LOW | The policy statements are generic (increase financial knowledge to foster participation) and are not supported by causal evidence. The paper itself says its estimates are not causal. |

Insight: LOW — The participation/allocation split and the distinction between literacy and confidence are useful framings. Explanation of mechanisms is thin, however. The 'mean-reverting' reading of the quantile results conflates unconditional and conditional distributions. The text does not reconcile the continuous and discretized confidence results, and several interpretations do not match the tables.
Repair scope: 2 — The data are adequate, but the text must be reconciled with the tables. The quantile analysis needs redoing for the bounded, mass-point outcome, and the intensive-margin analysis needs a selection and fractional-outcome treatment. The overconfidence section must be re-read, and measurement and documentation gaps must be closed. The claimed wealth, age, education and race heterogeneity must either be shown or dropped. All of this can be done within the existing data.
Revision path: (1) Rewrite the abstract, Section 5.1 and the conclusion to match Tables 2b, 3a, 3b and 4a. Bond participation is unrelated to self-confidence, confidence in the economy is negatively related to bond participation, literacy is not significantly related to conditional shares, and the negative UQR literacy effect is at p90, not p75. (2) Reconcile the continuous-confidence results with the discretized specification in Tables E.1a/E.1b, define the 'average' thresholds, and drop or qualify the claim that confidence matters beyond literacy. (3) Handle the bounded share outcome: report how much mass sits at 0 and 1, use fractional-response or two-part models, address selection into participation, and re-examine the RIF quantiles where the density is ill-defined (p90 equity, p75/p90 bonds). Correct the conditional/unconditional interpretation. (4) Either show the wealth, age, education and race heterogeneity claimed in the abstract and conclusion or remove those claims. (5) Document weights, the coding of 'don't know' and refusals, the six dropped observations, the IHS scaling, the risk-tolerance coding, the classification of retirement-account and bond-fund holdings, and the respondent-level versus household-level mismatch. Release replication code and the Probit results. (6) Moderate the policy language, which conflicts with the stated non-causal design.

### Policymaker: OK

Verdict: RESUBMIT
The data and basic descriptive findings are valuable and the authors disclaim causality. However, the abstract, conclusion and policy statements contradict the paper's own tables in several places, and the robustness evidence on overconfidence undercuts the confidence-beyond-literacy headline. The policy recommendation does not follow from a single-wave conditional-correlation design with no intervention, no welfare analysis, and an outcome definition dominated by retirement-account channels. These are repairable within the same paper by narrowing claims and adding analyses on existing data.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper applies standard tools: linear probability models, OLS on conditional shares, RIF/unconditional quantile regressions, and Rubin's multiple-imputation rules. Nothing new is developed. |
| empirical | MEDIUM | The 2016 SCF wave newly pairs the standard literacy questions, self-assessed knowledge and economic expectations with detailed US household balance sheets. This is a bounded but real new fact base, limited by a single cross-section and by associational identification. |
| theoretical | NONE | Hypotheses are motivated by prior literature. No model or new theoretical mechanism is offered, and the rationale for the 'confidence in the economy' channel is thin. |
| policy | LOW | The policy content is a single generic sentence that results 'could be seen' as informing financial-knowledge initiatives. It is not tied to any evaluated intervention, institutional channel or welfare calculation. |

Insight: LOW — The paper clearly distinguishes extensive from intensive margins and objective literacy from confidence, and it reports that associations vanish at the intensive margin. It offers little explanation of why, and several interpretations (for example 'dampens risk appetite', 'mean-reverting allocation') are not supported by the estimates. The robustness evidence on overconfidence is misread relative to the headline message.
Repair scope: 2 — The text, abstract, conclusion and policy language need systematic reconciliation with the tables, and the overconfidence evidence needs reinterpretation. Meaningful additional analysis is also needed within the existing data: separating retirement-account from direct holdings, controlling for financial resources, and examining selection in the intensive margin. The paper remains the same paper.
Revision path: (1) Reconcile the abstract, introduction and conclusion with the tables: the intensive-margin literacy claim, percentile statements, race-share claim, the claimed heterogeneity by wealth, age and education, and the negative bond-participation coefficient on economic confidence. (2) Reinterpret Table E.1a honestly and report standardized effect sizes for literacy versus confidence. (3) Add analyses separating employer/retirement-account holdings from direct holdings, and check sensitivity to controlling for liquid or financial resources, to dropping the risk question from the literacy score, and to a selection correction for the conditional shares. (4) Replace causal wording ('impacts', 'affect', 'influence') with associational wording. (5) Either drop or substantially qualify the policy claim: state what intervention is implied, why higher participation is welfare-improving, and what institutional channels (such as employer plan design) likely dominate. (6) Describe the fieldwork timing of the economic-expectations item and treat it as a control rather than a behavioural lever.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The project is a credible descriptive study on valuable data. Literacy is robustly associated with equity participation, and more weakly with bond participation. The confidence association is small, and allocation results are mostly null. The headline text outruns the evidence in several ways. Unsupported heterogeneity claims appear in the abstract. Causal and policy language contradicts the paper's own Section 5.4. The conclusion misstates several table results, including the intensive-margin literacy effect and the p75 versus p90 UQR result. The 'confidence beyond literacy' claim rests on a small continuous coefficient, while the discretized check shows within-literacy confidence gaps of about 0.008, with standard errors of 0.012–0.020 and no reported test. That check is therefore uninformative, not contradictory, and it is misreported as confirmatory. The share and UQR analyses lack selection treatment and mass-point diagnostics. The debate corrected two of my earlier points: the UQR constants are not diagnostic of a ceiling, and the power concern is stronger for bonds than for equities. The central participation finding on literacy survives. The problems are repairable within the same paper, so RESUBMIT is appropriate.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper uses a linear probability model, OLS on conditional shares, RIF unconditional quantile regressions and Rubin-rule multiple-imputation inference. All are standard, and none is adapted to the bounded outcome with mass points or to selection into participation. |
| empirical | MEDIUM | The 2016 SCF is the first wave to combine the three standard literacy items, a self-assessed knowledge score and a macro-expectations item with detailed holdings. The paper therefore produces new US conditional-correlation facts on both the participation and share margins. The novelty is bounded by a single cross-section, associational identification, and text that misdescribes several of the reported results. |
| theoretical | NONE | No model is developed. The hypotheses are directional and taken from earlier empirical work. |
| policy | LOW | The policy claim is a single generic sentence about financial-knowledge initiatives. The paper says its estimates are not causal, and it offers no welfare or intervention evidence. |

Insight: LOW — Separating the participation margin from the allocation margin, and objective literacy from subjective confidence, is a useful framing. The paper does not explain why confidence matters at the extensive margin but not at the intensive margin. It does not explain the sign reversal of economic confidence across the bond margins. Its 'mean-reverting' reading of the UQR results is a narrative that the method does not license. It reads the discretized confidence table as support when that table gives no independent confirmation.
Repair scope: 2 — The data are adequate for a corrected descriptive paper. The repair needs substantial reanalysis and reframing within existing data. Text and tables must be reconciled. The unsupported heterogeneity claims must be shown or deleted. Table E.1a needs formal tests. The intensive-margin and UQR analysis needs diagnostics and a selection treatment. Retirement-account holdings need to be separated from direct holdings. Causal and policy language must be removed. No new data or identification strategy is required.
Revision path: (1) Rewrite the abstract, Section 5.1 and the conclusion to match the tables. Confidence in own knowledge is not related to bond participation. Economic confidence is negatively related to bond participation. Conditional equity share is not significantly related to literacy. The negative UQR literacy effect is at p90, not p75. (2) Delete or actually perform the wealth, age, education and race heterogeneity analyses. Do not equate quantiles of the outcome with the wealth distribution. (3) For 'confidence beyond literacy', report the cutoffs and cell sizes, add formal tests of sound-confident versus under-confident and of over-confident versus base, and add standardized effect sizes. Estimate literacy flexibly (item dummies, interactions), and say that Table E.1a is low-powered and not confirmatory. (4) On the intensive margin, test whether participation and share coefficients differ, and address selection with a two-part, fractional-response or bounds approach. Report the shares at 0 and 1, and show density and bandwidth sensitivity for the RIF. Acknowledge multiplicity. (5) Split equity holdings into direct and retirement-account components, add financial wealth or a defensible alternative control, and state how survey weights enter estimation. Define the economic-confidence variable consistently. (6) Replace causal wording ('impacts', 'increases', 'dampens risk appetite') with associational wording, and drop or heavily qualify the policy-tool statement.

### Data_Scientist: OK

Verdict: RESUBMIT
The data are valuable and the core descriptive finding stands. Objective literacy is robustly associated with equity participation (0.059–0.060) and more weakly with bond participation (0.014). Self-rated knowledge has a small positive association with equity participation only, and share regressions are mostly null. The paper also states that its estimates are non-causal. The problems lie in how the evidence is reported and interpreted. The abstract and conclusion misstate the paper's own tables on bonds, intensive-margin literacy and the quantile results. They also advertise wealth, age, education and race heterogeneity for which no analysis exists. The discretized overconfidence check is low-powered and untested, and does not corroborate the claim it is cited for. It also does not refute a small confidence effect. The UQR on a bounded share with possible mass points is undiagnosed and over-read. Selection on the intensive margin is unaddressed. Equity (including retirement accounts) and bonds (direct instruments only) are constructed asymmetrically. Several of these concerns were narrowed in debate. Constants in the UQR tables are not diagnostic of a ceiling. The 'contradiction' reading of Table E.1a overstated what the table shows. The equity null is relatively tight, so power matters mainly for bonds. What remains is repairable within the same paper and data, so RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper uses a linear probability model, OLS on participant shares, RIF unconditional quantile regressions, and Rubin-rule multiple-imputation inference. All are standard. None is adapted to the bounded, mass-point share outcome. |
| empirical | MEDIUM | The 2016 SCF newly pairs the three standard literacy items, a 0–10 self-assessed knowledge score and an economic-expectations item with detailed household balance sheets. That yields new US facts on both the participation and share margins. The advance is bounded: it rests on one cross-section, associational identification, and text that misdescribes several of the tables. |
| theoretical | NONE | No model is developed. The hypotheses are directional expectations taken from earlier empirical work. The 'mean-reverting' reading of the quantile results is informal. |
| policy | LOW | The policy content is one generic sentence that the results 'could be seen as' a policy tool. The paper itself says the estimates are not causal. No intervention, welfare criterion, targeting or institutional channel is analysed. |

Insight: LOW — Separating the extensive margin (participation) from the intensive margin (share) is a useful framing. The paper does not explain why literacy or confidence should matter for one margin and not the other. It does not reconcile the continuous and discretized confidence results, or the sign reversal of economic confidence across the bond participation and share regressions. The 'dampens risk appetite' and 'mean-reverting' narratives treat unconditional quantile coefficients as household behaviour, which the method does not support.
Repair scope: 2 — The data are adequate for a corrected descriptive paper, but the repair is substantial. The abstract, conclusion and policy text must be reconciled with the tables. Unsupported heterogeneity claims must be shown or dropped. The bounded-share and quantile analysis needs diagnostics and fractional or two-part alternatives. The bond and retirement-account outcome definitions and the selection treatment need sensitivity checks. All of this can be done within the existing SCF data.
Revision path: (1) Audit every abstract, introduction and conclusion statement against Tables 2–4 and E. Fix the bond-confidence claim (Table 2b: −0.000 to −0.001, n.s.), the 'share still rises with literacy' claim (Table 3a: 0.007, n.s.), the p75 versus p90 statement (Table 4a), the unsupported age statement for bonds, and the 7.35 versus 7.27 mean. Discuss the −0.008** economic-confidence coefficient on bond participation. (2) Show the claimed wealth, age, education and race heterogeneity, or delete it. Quantiles of the share distribution are not wealth quantiles. (3) Reinterpret Table E.1a as uninformative about an independent confidence effect, not as support. Report the cutoffs, formal tests of sound = under and over = base, and cell sizes. Reconcile with the Table 2a slope, report standardized effect sizes, and model literacy flexibly. (4) For the intensive margin, report the share of participants at 0 and 1 and the RIF density and bandwidth sensitivity. Add fractional-response or two-part models, an explicit test that participation and share coefficients differ, and a selection or bounds exercise. Treat the equity result as a fairly precise small effect and the bond result as underpowered. Interpret UQR as an unconditional distributional effect. (5) Rebuild or stress-test the outcomes: separate direct from retirement-account equity, state how bond funds and fixed-income IRA holdings are classified, show results excluding savings bonds, CDs and T-bills, and drop the 'risky assets' label for bonds. Add financial wealth or a defensible alternative control. (6) Document the weighting of point estimates, the coding of don't-know and refused answers, the N, the IHS units, and the definition mismatches between the appendix and the tables ('Working' includes self-employed, but the table label says 'employed for wage'). Fix the appendix cross-references and release the Probit results and code. (7) Replace causal wording ('impacts', 'affect', 'increases') with associational wording, and remove or heavily qualify the policy-tool sentence.

### Policymaker: OK

Verdict: RESUBMIT
The 2016 SCF pairing of literacy, self-assessed knowledge and detailed balance sheets supports a useful descriptive paper. The robust finding is that objective literacy is strongly associated with equity participation and more weakly with bond participation. Self-rated knowledge has a small positive association with equity participation. Conditional shares are largely unrelated to either. The manuscript's headline framing outruns this. Several abstract and conclusion statements contradict its own tables or rest on analyses never shown. The policy-tool inference does not follow from a correlational single-wave design with no welfare or institutional analysis. The retirement-account composition of the equity outcome and the omitted financial-resource control further limit what the literacy coefficient says about active participation. The debate sharpened two points. The Table E.1a check is inconclusive, not contradictory: within-group confidence gaps of about 0.008 are untested and fit a small positive slope. The p90 constants are non-diagnostic as evidence of a ceiling, so the quantile concern rests on missing diagnostics and over-interpretation. These adjustments narrow some objections but leave the main problems standing: text-table mismatches, unsupported heterogeneity and policy claims, and an uninformative robustness check. All are repairable within the existing data, so this is a resubmission, not a rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper uses a linear probability model, OLS on conditional shares, RIF unconditional quantile regressions and Rubin-rule inference across SCF implicates. These tools are standard. None is adapted to a bounded share outcome with possible mass points, and no identification or estimation idea is new. |
| empirical | MEDIUM | The 2016 SCF is described as the first wave pairing the three standard literacy items, a 0–10 self-assessed knowledge score and an economic-expectations item with detailed US household balance sheets. The paper gives new US facts on participation and conditional shares. The contribution is bounded: it is a single cross-section and purely associational. The text also misreports several of its own results, and the confidence-beyond-literacy robustness check is inconclusive. |
| theoretical | NONE | No model is developed. The hypotheses are directional expectations taken from earlier empirical work, and the 'mean-reverting' reading of the quantile results is informal. |
| policy | LOW | The only policy content is one generic sentence that the findings 'could be seen' as informing financial-knowledge initiatives. Nothing is evaluated: no intervention, targeting rule, cost, welfare criterion or institutional channel. The authors also say the estimates are not causal. |

Insight: LOW — Separating the participation margin from the allocation margin, and objective literacy from self-assessed confidence, is a useful frame. The paper explains little about why associations vanish on the intensive margin. It does not reconcile the sign reversal of economic confidence across the bond participation and bond share regressions. It also reads the quantile coefficients as behavioural 'mean-reverting' responses, which the method does not support. The Table E.1a check is read as confirming a confidence effect it does not show.
Repair scope: 2 — The data are adequate, and the paper stays the same paper once repaired. Substantial work within the existing data is still needed. The abstract and conclusion must be reconciled with the tables. The unsupported heterogeneity claims must be shown or deleted. The confidence-beyond-literacy evidence needs formal tests and a flexible literacy specification. The intensive margin needs diagnostics for mass points and selection. Equity and bond definitions need robustness checks, such as separating retirement-account from direct holdings and adding a financial-resource control. The causal and policy language must be recast. No new data are required.
Revision path: (1) Audit every statement in the abstract, introduction and conclusion against Tables 2–4 and E.1–E.2. Fix: the 'still rises with literacy' claim for conditional shares (Table 3a shows 0.007, n.s.); p75 versus p90 for the negative quantile effect; the undiscussed -0.008** for economic confidence on bond participation; the claim of a confidence effect on bonds; the race-share claim; and 7.35 versus 7.27. (2) Delete the wealth, age, education and race heterogeneity claims, or run and report those analyses. Do not equate quantiles of the outcome with the wealth distribution. (3) For confidence beyond literacy, report cutoffs and cell sizes for the discretized groups. Test sound = under and over = base, both separately and jointly. Show standardized effects and a flexible or item-level literacy specification. Say plainly that Table E.1a is low-powered and does not independently corroborate the continuous coefficient. (4) For the intensive margin, test whether participation and share coefficients differ instead of comparing stars. Report the share of participants at 0 and 1 and density or bandwidth sensitivity for the RIF. Treat the bond results as imprecise (N=769) and the equity null as a bounded small effect. Add a selection bound or two-part check. (5) Separate retirement-account from direct holdings. Add a financial-resource or liquid-wealth control, or justify its absence with sensitivity checks. Describe how bonds are defined and what is excluded. Treat economic confidence as an expectations control, and discuss fieldwork timing and partisanship. (6) Remove 'impacts', 'affect' and 'dampens risk appetite'. Either drop the policy-tool sentence or tie it explicitly to a call for experimental evidence. If kept, state which households, which institutional channels such as employer plan defaults, and what welfare case supports more participation.

## Current issue record

### I000001 / version 1

Originator: Econometrician; stance: MAINTAIN
The abstract and conclusion claim the relevance of literacy and confidence 'varies considerably with the distribution of wealth as well as across … age, education and race' and that 'the effects are likely decreasing somewhat over the distribution of net wealth.' No such analysis is presented. The only extensions are overconfidence dummies (E.1) and gender interactions (E.2). The UQR in Tables 4a/4b varies the quantile of the outcome (the conditional share of equity or bonds), not the wealth distribution. The text appears to conflate the two, and no age, education, race or wealth interactions or subsample analyses appear.
The paper says the effects differ by wealth, age, education and race, but it never shows those comparisons. The quantile results are about people with high versus low equity shares, not rich versus poor people.
Severity: 5.0; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000002 / version 2

Originator: Econometrician; stance: MAINTAIN
The claim that confidence 'matters above the actual skills' rests on a small positive coefficient (0.005–0.006 per scale point) on self-assessed knowledge, conditional on a coarse three-item literacy score (values 0–3, about half of respondents at the ceiling). Measurement error in literacy leaves residual confounding. The measured-literacy/self-rating correlation is only 0.173, so self-rating can proxy for true unmeasured knowledge, cognitive ability or experience with financial products, rather than capturing confidence or overconfidence. The magnitude is small: about 1 pp per SD of confidence (0.005×2.19) versus about 5 pp per SD of literacy (0.059×0.86), against a 52% base rate. The paper offers no reliability check, no item-level or flexible literacy specification, and no standardized effect sizes. The discretized robustness check (Table E.1a) provides no independent significant support. The within-literacy-group confidence gaps are about 0.008 (over-confident versus base; sound-confident 0.114 versus under-confident 0.106) and are insignificant, yet the text reads the table as confirming a confidence effect. The self-assessment item refers to 'you (and your husband/wife/partner)' while literacy is measured for one respondent, which adds a unit mismatch. The 'confidence beyond literacy' interpretation is therefore not established.
The claimed independent role of confidence is small and may just reflect that a three-question quiz is a rough measure of what people actually know. The paper's own alternative table does not show a clear confidence effect either, although it does not rule out a small one.
Severity: 6.0; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
Despite Section 5.4's statement that results are conditional correlations, the abstract, introduction and conclusion use causal and policy language: 'impacts', 'positively affect', 'additionally increases the probability', 'financial literacy dampens risk appetite', 'potential policy tool', 'initiatives to increase financial knowledge … to foster stock-market participation.' The design is a single cross-section with plausible reverse causality (holding equity or being in an employer plan raises knowledge and self-assessed expertise). It has omitted common determinants (cognitive ability, financial-sector exposure, parental background) and no instrument. The admitted endogeneity of both literacy and confidence is exactly what undercuts these statements. The claim that literacy effects 'would strengthen after addressing endogeneity' is speculative.
The paper says in one place that the results are only correlations, but elsewhere it talks about effects and policy levers as if literacy and confidence cause investing.
Severity: 5.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
The headline contrast that associations 'break down' on the intensive margin is drawn from comparing significance across separate regressions, not from testing whether the participation and allocation coefficients differ. The allocation regressions use only participants (3770 for equities, 769 for bonds), with no selection correction or sensitivity analysis. Participation is strongly related to the same regressors, so conditioning on it can induce selection bias and attenuate or flip coefficients. The 'share' outcome is also a fractional response, and for bonds the sample is small. Non-significance in the bond sample (N=769, wide SEs) is not evidence of zero effect. Further, the share outcome is measured over total financial assets including retirement accounts, whose allocation is substantially determined by employer plan menus and defaults, which attenuates any link to the respondent's own literacy or confidence.
The finding that confidence matters for whether people hold stocks but not how much they hold could just reflect who ends up holding stocks and noisy small samples, not a real difference.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
Several textual claims conflict with the reported tables. (i) The abstract says the 'relationships' break down on the intensive margin, whereas the conclusion says the share 'still rises with financial literacy'; Table 3a gives a literacy coefficient of 0.007 (SE 0.007–0.008), insignificant. (ii) The text says only literacy matters for bond participation, but Table 2b shows a significant negative coefficient on economic confidence (−0.008, p<0.05) that is not discussed, while the same variable is positive for bond shares (Table 3b) and is presented as evidence that economic confidence 'shapes' investment, with no explanation of the sign change. (iii) The conclusion states that literacy has a negative effect on the 75th percentile of equity shares, but Table 4a shows the 75th percentile is insignificant (0.013); the negative estimate is at the 90th. Section 5.2 also says confidence is lower at the top, but its coefficient is −0.000. (iv) The conclusion says economic confidence is positively related to equity participation 'whether analyzed separately or together,' yet it is significant only at 10% (0.009*). (v) The conclusion states that white families have larger 'shares' of risky assets, but the race results are for participation. (vi) The text reports mean confidence 7.35, Table 1 gives 7.27. (vii) The text describes the 0.173 correlation as 'imprecisely measured' although it is a sample correlation. (viii) The confidence p10 coefficient in Table 4a (−0.006***) is not discussed.
Several statements in the text and conclusion do not match the paper's own tables, so readers cannot rely on the summary.
Severity: 4.5; confidence: 8.5
Late: False; later valid response opportunities: 4

### I000006 / version 2

Originator: Econometrician; stance: MAINTAIN
The UQR results are interpreted too strongly. The coefficients are population-level effects of marginal shifts in a covariate's distribution on an unconditional quantile of the pooled participant share distribution. They do not show that individual households 'revert to the mean' or that literacy 'dampens risk appetite' among risk-tolerant households, and the text's 'households generally holding riskier assets – given their set of covariates' is a conditional-quantile reading. The outcome is bounded in [0,1], and the paper reports neither how many participants sit at 0 or 1 nor density or bandwidth diagnostics. The RIF scales by 1/f(q), so it is unstable where the density is thin. The bond p90 coefficients and SEs (e.g., SE 0.042 on literacy and 0.263 on high school, versus about 0.001–0.010 at p10/p25) are consistent with that instability, and with N=769 the bond UQR is imprecise. The reported heterogeneity rests on a handful of significant coefficients, namely equity literacy at p25, p50 and p90 and a few economic-confidence coefficients on bonds, among roughly 30 coefficients on the three focal regressors (2 assets × 5 quantiles × 3 regressors). No multiple-testing consideration is given. The claim that the conditional-mean null 'masks substantial heterogeneity' is therefore not established.
The quantile results are noisy and describe the whole distribution, not how any individual household changes its portfolio, so the story about literate investors toning down risk goes beyond the evidence.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
The control set and outcome definitions raise specification concerns for the participation results. (a) The paper controls for net real estate wealth and income but excludes financial wealth to avoid simultaneity. Financial wealth is a key determinant of participation (fixed costs) and is plausibly correlated with literacy, so the omission risks upward-biased literacy and confidence coefficients, and the proxy is a poor substitute. (b) 'Holds equity' includes IRA, thrift/401(k) accounts invested in stocks, annuities and 529 plans. Many such holdings arise from employer plan enrollment and defaults, not active choice, so the interpretation as 'stock market participation' and the literacy/confidence mechanism are unclear. (c) The regression notes do not state whether SCF sampling weights are used (Table 1 does), which matters in a survey that oversamples the wealthy and affects both estimates and the claim of national representativeness. (d) Controls such as education, income and risk tolerance may themselves be channels through which literacy operates, which affects interpretation of the conditional coefficients.
Leaving out financial wealth and counting retirement-account holdings as 'stock market participation' may overstate how much literacy and confidence matter for active investing.
Severity: 4.5; confidence: 5.2
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
The 'confidence in the economy' variable is a three-category expectation about U.S. economic performance relative to the past five years (better/same/worse), treated as a linear cardinal regressor. The text variously describes it as relative to the survey year and reports 'nearly 40% … much better', a category not in the quoted question. It then interprets results as confidence in 'the performance of the financial markets.' This is an expectations variable, not a measure of confidence or trust in stock markets, and the claims linking it to bond holdings, which are safe assets, are not interpretable without further argument. The ordinal-as-linear coding and the unexplained sign pattern across Tables 2b, 3b, 4b should be addressed. The claimed novelty of 'controlling for confidence in the economy' is thus weakly connected to the mechanism.
The economic-confidence variable is a crude three-way expectation question, and the paper describes it inconsistently and reads more into it than it can bear.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Headline statements contradict the paper's own estimates. The abstract says confidence in own financial skills 'additionally increases the probability of holding risky assets and bonds', and Section 5.1 says confidence matters for holding bonds. Table 2b gives confidence coefficients of -0.000, -0.001 and -0.000 (all insignificant), while the text in Section 5.2 itself says only literacy is precisely measured. Table 2b also shows a significant negative coefficient on confidence in the economy (-0.008**), which is not discussed even though it contrasts with the positive coefficient on the conditional bond share. The conclusion says the conditional equity share 'still rises with financial literacy', but Table 3a gives 0.007 (SE 0.007–0.008), insignificant, and Section 5.2 says there is 'little to no relationship'. Table 4a shows the negative literacy effect on equity shares at p90 (-0.027**), not p75 (0.013, insignificant) as the conclusion states, and the confidence coefficient at p90 is -0.000, not negative as implied. Section 5.2 says bond-holding probability rises with age, but Table 2b shows age coefficients of 0.000 to 0.001. The introduction reports mean self-rated knowledge of 7.35 whereas Table 1 reports 7.27, and refers to 'much better' economic expectations although the variable has three categories.
Several of the paper's main written conclusions say something different from what its own tables show, especially for bonds.
Severity: 6.2; confidence: 8.5
Late: False; later valid response opportunities: 4

### I000010 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The text says the discretized overconfidence measures 'matter on top of the actual measured literacy', but Tables E.1a/E.1b do not demonstrate this. Over-confident versus the low/low base is 0.008 and 0.007 (SE 0.012), insignificant. Sound-confident versus under-confident is 0.114 versus 0.106 (col. 1) and 0.071 versus 0.062 (col. 2), a gap of 0.008–0.009 with SEs of 0.012–0.020 and no reported test. The check therefore provides no affirmative evidence of an independent confidence effect, and it does not reconcile with the significant continuous coefficient in Table 2a. The point estimates are positive but small, which is consistent with a low-powered test of a small effect, not with the text's statement. The cutoffs for 'above-average' and 'below-average' are not reported. With literacy mean 2.18 on a 0–3 scale and about half of respondents scoring 3, 'below-average literacy' includes those answering two of three correctly, so the groups are coarse and dichotomization discards information. No formal tests of sound = under or over = base are given.
The check meant to show that confidence matters beyond skill does not show it. Skill clearly matters in the group comparisons, while any extra effect of confidence is too small to detect, and the text claims more than the table supports.
Severity: 4.5; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000011 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The RIF-based UQR is applied to portfolio shares in [0,1] that plausibly have mass points: many all-equity holders, and bond shares with mean 0.09, SD 0.18 and N=769. The RIF depends on the density at the quantile, which is unstable at an atom or in a sparse tail. The paper reports no share of participants at 0 or 1, no density estimate, and no bandwidth sensitivity. The negative p90 equity-share literacy coefficient (−0.027**) could be mechanical if p90 sits near the ceiling. The p90 bond coefficients are very imprecise (SEs up to 0.26 on education dummies; 0.042 on literacy). The interpretation is also conceptually off. UQR coefficients describe the effect of shifting a covariate's distribution on an unconditional quantile of the outcome. The text's 'households generally holding riskier assets – given their set of covariates' is a conditional-quantile reading. 'Mean-reverting allocation behavior' is therefore not supported by the method. Shares are modelled by OLS and not by fractional-response or two-part models. (The p90 intercepts in Tables 4a–4b are not used as evidence, since they are extrapolated at zero covariates.)
The quantile method is shaky for shares that can pile up at 0 or 1, and the paper describes its results as though they were about a different group of households than the method actually covers.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000012 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The headline claim that the literacy and confidence relationships 'break down' on the intensive margin rests on participant-only OLS and RIF regressions (Tables 3a/3b, 4a/4b; N=3,770 equity, N=769 bond), with no selection treatment. The same regressors strongly predict participation, so conditioning on participation can attenuate or flip coefficients. The paper compares significance across separate regressions and never tests whether participation and share coefficients differ. A suggestive selection signature appears: economic confidence is -0.008** for bond participation (Table 2b) but +0.022** for the conditional bond share (Table 3b) and +0.031*** at p75 (Table 4b). This is offset by an alternative safe-asset classification explanation (see I000022), so it is suggestive only. The power concern differs by asset. For equities the share-on-literacy estimate is about 0.007 with SE about 0.007–0.008 against a mean share of 0.43, so the null is fairly tight and bounds any literacy slope to a small value, though not necessarily zero in the population of potential participants. For bonds (N=769, mean share 0.09, SE about 0.010) the estimates are too imprecise to distinguish an absent effect from a modest one. Neither a selection model nor bounds are reported, and the abstract states the breakdown without these qualifications.
Looking only at people who already hold the assets can mask or distort effects, because the traits that drive ownership also decide who is in the sample. For stocks the near-zero result is fairly precise, so the main caution is about who is in the sample. For bonds the sample is too small to say much.
Severity: 4.3; confidence: 5.2
Late: True; later valid response opportunities: 0

### I000013 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Several claims in the abstract and conclusion have no corresponding analysis in the paper. The abstract says the relevance of literacy and confidence 'varies considerably with the distribution of wealth as well as across several socio-economic dimensions such as age, education and race', and the conclusion says robustness checks suggest 'the effects are likely decreasing somewhat over the distribution of net wealth'. The only robustness and extension exercises presented are the overconfidence categories (Tables E.1a/E.1b) and gender interactions (Tables E.2a/E.2b); the quantile analysis is over the outcome distribution, not over wealth, and there are no interactions with wealth, age, education or race. The statement that 'white families tend to have larger shares of risky assets' is not supported by the share regressions in Table 3a, where the Black and Hispanic coefficients are mostly insignificant, and is only clearly supported for participation.
The abstract and conclusion promise results about wealth, age, education and race differences that the paper never presents.
Severity: 5.5; confidence: 8.5
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Outcome and regressor construction raises measurement questions that bear on interpretation. (i) The equity indicator includes IRAs/Keoghs and thrift-type retirement accounts invested in stocks, 529 accounts and combination funds. Much of this holding arises through employer defaults and tax-advantaged plans, not an active portfolio choice linked to literacy or confidence, and the paper does not report results separating direct from retirement-account holdings. (ii) The bond category lists direct instruments, and the classification of bond mutual funds and fixed-income IRA components is not stated; only about 10% hold 'bonds', so classification choices matter greatly. (iii) Literacy and the demographic regressors are measured for a single 'respondent' (chosen as the most financially knowledgeable person), while outcomes are for the whole primary economic unit, and the self-assessment wording asks about 'you (and your husband/wife/partner)', so the unit of the confidence variable is ambiguous. (iv) The 'confidence in the economy' variable is a three-category forecast question treated as continuous, and calling it 'confidence' (a distinct notion from expectations) is not validated. (v) Risk attitude is a coarse binary 'above-average' indicator, which leaves much of risk preference, plausibly correlated with self-assessed knowledge, uncontrolled. (vi) Financial wealth is not controlled (only net real estate wealth), which the paper justifies for simultaneity but which leaves the participation regressions without the main resource variable.
How stocks, bonds, confidence and the respondent were defined may not match the behavior the paper wants to interpret, so the coefficients may reflect plan defaults or household composition more than personal choices.
Severity: 4.8; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Causal and policy language conflicts with the stated non-causal design. The abstract says confidence 'additionally increases' the probability of holding assets, the text speaks of 'impacts' and 'effects', and the conclusion says the results 'could be seen as a potential policy tool' to foster participation through initiatives to increase financial knowledge. Section 5.4 acknowledges that literacy and confidence are likely endogenous, and no identification strategy is provided. The speculation that addressing endogeneity would strengthen the literacy effect rests on prior literature, not evidence here. The 2016 cross-section also cannot separate learning-by-investing from literacy-driven participation.
The paper says its results are correlations but then talks as if literacy and confidence cause investing and as if training programs would work.
Severity: 3.8; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Documentation gaps limit auditability. The tables do not say whether point estimates are weighted (Table 1 says weights are used, regression notes mention only replicate weights for SEs). Coding of 'Don't know' and 'Refuse' for the literacy and confidence questions is not described, and the literature standard of counting them as incorrect is not confirmed. N=6,248 is reported without explaining the exclusion of any households from the full sample. The unit in which wealth and income enter the inverse hyperbolic sine transformation is not stated, and IHS coefficients are not scale-invariant when many values are near zero, contrary to the claim that interpretation is 'very similar' to a log. The Probit robustness results are only 'available upon request', no replication code is referenced, and Appendix cross-references are inconsistent (the text refers to Appendix A for literacy and confidence construction and Appendix B for controls, while Appendix B contains the literacy question wording and Appendix A the variable list).
Important data-handling details, such as weighting, treatment of 'don't know' answers and units for transformed variables, are missing or inconsistent, so others cannot easily replicate the work.
Severity: 3.2; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000017 / version 1

Originator: Policymaker; stance: MAINTAIN
The policy implication that results 'could be seen as a potential policy tool' to foster stock-market participation, 'perhaps through initiatives to increase financial knowledge', does not follow from the evidence. The design is a single cross-section of conditional correlations, which the Limitations section itself says should not be read causally. Nothing evaluates an intervention, and no welfare criterion is given for why more equity participation is desirable for the households whose literacy would change. The paper also notes that overconfidence can reduce performance, and it assumes participation is below a 'theory' benchmark without engaging with participation costs, wealth thresholds or the retirement-account channel. The estimated confidence association is small (about 0.005 per point on a 0-10 scale, versus about 0.06 per literacy point), so confidence is not a credible lever. The literacy association also vanishes for allocation shares.
The paper shows who tends to hold stocks, not that teaching financial literacy would get people to hold more stocks or that they would be better off. The policy recommendation goes further than the evidence allows.
Severity: 6.0; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000018 / version 2

Originator: Policymaker; stance: MAINTAIN
The robustness exercise with discretized over/under/sound-confidence (Table E.1a) does not support the text's statement that the discretized measures 'matter on top of the actual measured literacy'. The sound-confident (0.114) and under-confident (0.106) coefficients differ by about 0.008. The over-confident group (high self-rating, low literacy) is indistinguishable from the low/low base (0.008, SE 0.012). With the literacy score added, the pattern is similar (0.071 vs 0.062 vs 0.007). These within-literacy-group confidence gaps are positive but small and statistically indistinguishable from zero, so they are consistent with a small continuous slope like Table 2a's 0.005 per point. They also do not rule out a null. The table therefore supplies no independent evidence of a confidence effect, and the text misreports it as confirming one. No formal test of sound = under or over = base is reported, and the cutoffs defining 'above-average' are not given. The continuous confidence coefficient is also insignificant for bonds and for allocation shares. Confidence therefore cannot be presented as a separate lever.
The paper's alternative test does not show that confidence adds anything beyond skill. It also does not prove that confidence adds nothing, because the differences are tiny relative to the noise. The text claims more than the table delivers.
Severity: 5.0; confidence: 7.0
Late: True; later valid response opportunities: 0

### I000019 / version 2

Originator: Policymaker; stance: MAINTAIN
The abstract, introduction and conclusion contain statements that are inconsistent with the tables or unsupported by any reported analysis. (a) The conclusion says the conditional equity share 'still rises with financial literacy', while Table 3a shows 0.007 (n.s.). (b) The conclusion reports a negative literacy effect at the 75th percentile, whereas Table 4a shows 0.013 (n.s.) at p75 and -0.027** only at p90. The text also says higher confidence lowers the share, yet the p90 confidence coefficient is -0.000. (c) The abstract and conclusion claim relevance 'varies considerably with the distribution of wealth' and across age, education and race, and that effects decrease over the net-wealth distribution. No wealth-stratified or age/education/race-interacted analysis is shown. The only heterogeneity analyses are UQR over the share distribution and gender interactions. (d) The conclusion says white families hold 'larger shares of risky assets', but the participation results concern ownership, and the share regressions do not show a robust race difference. (e) Table 2b shows a significant negative coefficient for confidence in the economy on bond participation (-0.008**) that is never discussed. The text and conclusion nonetheless present economic confidence as shaping bond decisions, citing the positive intensive-margin coefficients (Tables 3b, 4b), with no discussion of the sign reversal across margins. (f) The abstract uses 'impacts' and the introduction 'positively affect', contradicting the stated non-causal interpretation. (g) Descriptive statistics differ between text and Table 1 (confidence mean 7.35 vs 7.27).
Several statements in the abstract and conclusion do not match what the tables actually show, or refer to analyses that are not in the paper. A reader relying on the summary would be misled.
Severity: 5.0; confidence: 8.0
Late: False; later valid response opportunities: 2

### I000020 / version 2

Originator: Policymaker; stance: NARROW
The participation outcomes and controls limit what the associations show about a literacy-to-participation channel. 'Equity' includes IRAs/Keoghs and thrift-type retirement accounts invested in stocks, other managed assets, and 529 plans. The paper does not separate employer-plan and retirement-account holdings from direct holdings. Holding through such accounts reflects plan design, defaults and employment (the employment coefficient on participation is 0.19), not necessarily an active portfolio choice by a more literate household. The controls omit financial wealth and use only net real estate wealth to avoid simultaneity. Under standard participation-cost logic, financial resources are a first-order determinant of participation. Literacy and self-rated knowledge are plausibly correlated with them, which risks omitted-variable and reverse-causation bias, since holders learn and gain confidence. One literacy item (single stock vs stock fund) is directly informative about the outcome. The conditional-share regressions condition on participation with no selection treatment, and the bonds dummy appears to cover directly held securities only. For the UQR, the paper reports no share of participants at 0 or 1 and no density diagnostics. A ceiling at p90 is therefore a possibility the paper has not ruled out, not an established fact. The behavioural readings of the null intensive-margin results and of the quantile patterns ('dampens risk appetite') remain unsupported given selection and these missing diagnostics.
A lot of 'stock holding' here is just having a 401(k) or IRA, which depends on the employer and default settings. Wealthier or more experienced people may also be both more confident and more likely to invest, so the link may not be about knowledge at all. The paper also does not show whether many shares pile up at 0 or 1, so the quantile story cannot be taken as behaviour.
Severity: 5.3; confidence: 6.2
Late: True; later valid response opportunities: 0

### I000021 / version 1

Originator: Policymaker; stance: MAINTAIN
The 'confidence in the economy' variable is a three-category expectation about US economic performance, asked at the start of the interview in 2016. It is treated as an interval-scaled confidence measure and given behavioural interpretations such as 'trust in the economy appears to help shape their investment decisions'. The paper does not discuss fieldwork timing within the 2016 political cycle or the possible confounding of this expectation with partisanship, recent portfolio performance, or the respondent's own financial circumstances. The measure is also not specific to financial markets, as the authors acknowledge.
A general opinion about the economy, recorded once in 2016, may reflect politics or personal circumstances rather than a belief that drives investment choices.
Severity: 3.5; confidence: 4.5
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The equity and bond outcomes are built asymmetrically, and the 'bonds' category is not a risky-asset measure. D_equity counts direct holdings and indirect exposure through stock mutual funds, combination funds, IRAs/Keoghs, thrift-type plans, annuities/trusts and 529 accounts. D_bonds lists only directly held instruments: savings bonds, corporate/municipal/foreign bonds, commercial paper, negotiable CDs, T-bills, T-certificates, T-bonds and zero-coupons. Bond mutual funds and fixed-income allocations inside retirement accounts are not listed in either category. So bond exposure is measured on a narrower and different basis than equity exposure, and W_bonds is a share of total financial assets including pensions, which understates the bond share. The category also mixes low-risk or cash-like instruments (savings bonds often received as gifts, T-bills, CDs) with corporate and foreign bonds. Yet the abstract and introduction describe 'investment in risky financial assets (equity and bonds)'. The equity–bond contrasts that the paper emphasizes are therefore partly artifacts of classification. These include literacy mattering for both, confidence mattering only for equity, and the opposite signs of economic confidence for bond participation (−0.008**) and bond share (+0.022**). The sign pattern is natural for a safe-asset category, but the paper reads it as evidence about confidence in markets. Bond ownership is about 10%, so classification choices can change the results.
The paper's 'stocks' measure counts funds and retirement accounts, but its 'bonds' measure counts only directly held bonds, savings bonds, T-bills and CDs. These are two different kinds of measurement, and the bond group is mostly safe assets, not 'risky assets'. Differences between the stock and bond results may therefore reflect how the categories were built.
Severity: 4.2; confidence: 5.5
Late: False; later valid response opportunities: 2

## Availability and diagnostics


## Usage

Calls: 14; attempts: 14

Total tokens: 1411631

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
