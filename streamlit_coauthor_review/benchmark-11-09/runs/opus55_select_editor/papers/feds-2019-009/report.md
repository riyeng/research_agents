# exp-12 review: COMPLETE

Run: 20261107_022603_90b728fe80
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

The study offers a transparent FRB/US comparison of ten rules under full-credibility (MCE) and non-adapting nonfinancial expectations (MCAP). Its core result holds within that design: several L4L rules keep clear advantages over Taylor rules when households' and firms' expectations do not adjust. Temporary-PLT and Reifschneider-Williams gains over their own base rule are cleanly attributable to the lower-for-longer feature, and the stimulus-versus-overshoot heuristic is useful.

Novelty is LOW methodologically, MEDIUM empirically and for policy, and NONE theoretically; insight is MEDIUM. The main needed repairs are mostly local but collectively meaningful:
- narrow the 'imperfect credibility' headline to the polar MCAP bound with fully credible asset markets;
- state the Taylor benchmark behind each comparison, since several claims hold against one variant only;
- fix the inconsistent Table 2 line 5 loss;
- add simulation uncertainty for close rankings;
- discuss the inflation/output volatility shift under MCAP;
- soften the single-shock overshoot and mechanism claims.

A threshold rule built on the non-inertial base is strongly advised. Learning variants and broader sensitivity analysis are valuable optional extensions.

## Rationale

Overview. The manuscript is a short stochastic-simulation study in FRB/US. It compares ten policy rules (two Taylor variants, three flexible-PLT variants, three threshold/temporary-PLT variants, two shadow-rate rules) under two expectations regimes, MCE and MCAP. Its headline is that imperfect credibility 'reduces but does not eliminate' the advantages of lower-for-longer (L4L) rules. Its organizing lesson is that robust rules provide enough stimulus at the ELB without large post-liftoff overshoots.

All three reviewers completed PRE and POST assessments, and both debate rounds returned successfully for all personas. No issue was retracted. All three POST verdicts are RESUBMIT with repair level 2. I reach the same verdict, but I separate the repairs that are required from those that are optional, because several requests go beyond what a short paper of this kind must do.

Soundness: what survives.
- The debate strengthened the paper's core on one point. Temporary PLT is stated to coincide with the inertial Taylor rule away from the ELB, and Reifschneider-Williams is the Taylor prescription reduced by forgone accommodation. Their gains over their own base are therefore attributable to the L4L state-dependence. Arguments A000001, A000006 and A000010 established this, and the originators accepted it in I000009 v3 and I000016 v2.
- 'A number of L4L policies retain a substantial advantage' holds even against the stronger non-inertial Taylor benchmark under MCAP. 1-year TPLT scores 10.7, RW 11.4 and Kiley-Roberts 5.3, against 15.2.
- The loss column reconciles with the reported RMSDs in every row but one. I checked this independently.
- 'Does not eliminate' is therefore well supported within the design.

Soundness: what is current and material.
1. Credibility interpretation (I000001, I000008, I000015; I000002 related). MCAP keeps asset prices fully model-consistent with the new rule. Nonfinancial expectations come from a fixed VAR that never adapts. Statistics come from quarters 101-200. MCAP is thus a polar, permanently non-learning bound, not a transition or a graded credibility parameter. It cannot speak to the un-anchoring risk the Introduction raises.
   - Section III already states the result precisely: 'even when expectations outside the financial sector do not adjust', and the transition reading is hedged with 'arguably'. The Conclusion's general 'imperfect credibility of the policy regime' overreaches.
   - This is a substantial rephrasal, not a flaw. The simulations remain informative as a bound. No peer contested these issues, and all three remain at confidence around 6.5.
   - The VAR specification and the policy regime it embodies are not reported. Readers therefore cannot judge whether the MCE-to-MCAP change is a credibility discount or partly reflects VAR consistency with Taylor-type behavior (I000008).
2. Benchmark dependence (I000011, I000017, I000003). These are now well calibrated after debate corrections; A000002, A000003, A000008, A000011 and A000012 fixed row attributions and over-strong claims.
   - 'All three threshold rules perform reasonably well' is true against the inertial Taylor base (27.4). It is false against the non-inertial rule for unlimited and 3-year memory (16.1 and 16.2 vs 15.2).
   - 'Advantage ... generally somewhat less under MCAP' holds against the non-inertial rule. It reverses against the inertial rule, where the Kiley-Roberts gain rises from 15.0 to 22.1.
   - 'Modest advantage' of shadow-rate over threshold rules does not hold under MCAP for RW (11.4 vs 10.7).
   - The 3-year-memory rule is no better than unlimited memory under MCAP.
   - These are local text-table calibration problems. Collectively they touch the headline 'reduces' clause and the rule recommendations readers will quote.
3. Table 2 line 5 (I000006, I000014). The RMSDs 5.0 and 1.7 imply a loss of about 27.9, not the reported 25.0. Every other row reconciles within about 0.5, which I verified. Table 1 repeats the label '3.', and the reference list has a '(20017)' typo. The fix is local, but the authors must check the underlying computation.
4. No Monte Carlo uncertainty (I000010, I000018). Load-bearing gaps are large. The text leans on close comparisons, though, including 'significant improvements' and 'modest advantage', and on orderings such as 8.0 vs 8.5 and 10.7 vs 11.4. The disagreement here is about severity, not substance. The Theorist (A000004) argued it is a reporting extension. The Econometrician noted that 20-34-quarter ELB spells suggest heavy-tailed losses. Paired standard errors from existing draws resolve it cheaply.
5. Attribution for Kiley-Roberts and cross-family rankings (I000009, I000016). The authors themselves say Kiley-Roberts' performance 'may owe to the sizable long-run policy responses'. Its best-loss status is therefore not evidence for the L4L feature as such, and cross-family rankings are at untuned parameters.
   - The Theorist's unanswered question (A000015) is whether the 0.85 smoothing applies to the lagged floored rate. If it does, part of the threshold rules' gain over the inertial base may repair a smoothing-induced persistence problem, given 30.1 vs 13.3-quarter spells. A threshold rule built on the non-inertial base would answer this. The question is legitimate but untested, since the manuscript is silent.
6. Overshoot evidence (I000012, I000020). 'Robust frameworks share two characteristics' and 'does not overshoot' are drawn from one illustrative shock shown for three rules. The tables report mean inflation of 2.4-2.6 and mean gaps of 1.0-1.6 for short-memory TPLT under MCAP. This is a calibration problem, not a refutation; the heuristic itself is reasonable.
7. Lower-severity items:
   - Mechanism claims are untested (I000005). The FRB/US-vs-New-Keynesian inference rests on one ad hoc flexible PLT rule.
   - The loss omits ELB-time and rate costs that the text invokes (I000004, I000018). The Kiley-Roberts rule has more MCAP ELB time than both Taylor rules.
   - Extensions: other tools (I000007), r*, shock-sample and parameter sensitivity (I000013, I000019), and institutional feasibility (I000021).

Caveats on late or untested issues.
- Several current versions were created late with zero response opportunities: I000003 v2, I000009 v3, I000016 v2, I000017 v2, I000018 v2, I000019 v2, and I000022 v2, which was created in the POST phase. Their substance largely consolidates earlier debated points, but peers did not test their final wording.
- On I000022, the tables already report the output and inflation RMSDs, so the components are derivable; the reviewers derived them. The real gap is that the paper does not discuss the observed pattern: output RMSD rises for every rule while inflation RMSD falls for most, so the Taylor and Kiley-Roberts losses improve under MCAP. Nor does it test why. This is an insight and interpretation weakness, as the originator now frames it.

Novelty. The three reviewers agree, and I concur:
- Methodological: LOW. The paper reuses the Kiley-Roberts design and the MCE/MCAP devices.
- Empirical: MEDIUM. It reports new model-based facts for ten rules under MCAP, including limited-memory TPLT and shadow-rate rules.
- Policy: MEDIUM. It addresses a live framework question, offers a usable stimulus-versus-overshoot criterion, and shows that short-memory threshold rules cut both overshoot and ELB time.
- Theoretical: NONE. There is no formal model or tested mechanism.

Insight. MEDIUM. The balance heuristic and the counterintuitive memory/ELB-time result are illuminating. Mechanisms are conjectural, and the MCAP credibility effect is presented as a uniform discount when the tables show a heterogeneous shift in the volatility mix.

Repair scope. Reviewers assessed level 2. My view is that the required repairs sit at roughly level 1-2 and are mostly within existing simulations:
- reframe MCAP as a bound;
- name the benchmark in each claim;
- recheck Table 2 line 5;
- report paired Monte Carlo standard errors from the existing draws;
- discuss the inflation/output composition shift;
- soften the single-shock overshoot generalization and the mechanism claims;
- document the VAR specification and the smoothing treatment.

One new simulation is strongly advised: a threshold rule on the non-inertial base, or an equivalent check. Learning or intermediate-credibility variants, r* and parameter sensitivity, tuned benchmarks and institutional discussion would strengthen the paper but are extensions for a paper of this format, not conditions.

Verdict. RESUBMIT. The central contribution holds within its design, so REJECT is not warranted. Several issues together go beyond minor/local edits: the headline credibility framing, multiple text-table mismatches, a likely erroneous table entry, and absent uncertainty for close comparisons. They are repairable within the same paper.

## Author letter

Dear authors,

Thank you for a clear, policy-relevant and transparently organized simulation study. The reviewers and I agree that the core message survives scrutiny. Temporary-PLT and Reifschneider-Williams rules coincide with their Taylor base away from the ELB, so their gains over that base cleanly reflect the lower-for-longer feature. Several L4L rules (1-year-memory temporary PLT, Reifschneider-Williams, Kiley-Roberts) retain clear advantages under MCAP even against the stronger non-inertial Taylor rule. The stimulus-versus-overshoot heuristic is a useful organizing idea. We nonetheless ask for a revision, because several statements are framed more broadly or more tidily than the design and tables support.

Required changes:

1. Credibility framing. Under MCAP, asset prices remain fully model-consistent with the new rule, while nonfinancial expectations come from a fixed VAR that never adapts. Statistics are taken from quarters 101-200 after burn-in. MCAP is therefore a polar, permanently non-learning bound, not a transition or a graded degree of credibility, and it cannot address the un-anchoring risk you cite from Brainard.
   - Section III already phrases the result precisely ('even when expectations outside the financial sector do not adjust'). Please carry that precision into the abstract-level summary and the Conclusion.
   - Please document the VAR specification and the policy regime it embodies, including whether its long-run inflation forecasts are anchored at 2 percent.

2. Benchmarks. Several claims are true against one Taylor variant and false against the other. Please name the benchmark in each claim and report L4L advantages against both.
   - 'All three threshold approaches perform reasonably well': under MCAP, unlimited and 3-year memory (16.1, 16.2) do not beat the non-inertial Taylor rule (15.2).
   - 'Generally somewhat less under MCAP': this reverses against the inertial Taylor rule, whose MCAP loss is 27.4.
   - Memory length: the 3-year-memory MCAP loss is no better than unlimited memory, and ELB time is non-monotone between 3-year and 1-year memory.
   - Shadow-rate vs threshold: the 'modest advantage' does not hold for Reifschneider-Williams under MCAP (11.4 vs 10.7).

3. Table 2 line 5 loss. The reported 25.0 is inconsistent with the RMSDs of 5.0 and 1.7, which imply about 27.9, and every other row reconciles. Please recheck the computation. Also fix the repeated '3.' row label in Table 1 and the '(20017)' typo.

4. Simulation uncertainty. Please report Monte Carlo standard errors, preferably for paired differences on common shock draws, and state whether draws are common across rules. Please also temper language such as 'significant improvements' and the close orderings unless they survive this check.

5. Composition of losses under MCAP. The RMSD columns show that output volatility rises for every rule while inflation volatility falls for most, which is why the Taylor and Kiley-Roberts losses improve under MCAP. Please discuss this explicitly so readers do not read the MCE-to-MCAP change as a uniform credibility cost. Present any mechanism, such as anchoring by VAR expectations, as a hypothesis unless you test it.

6. Overshoot and robustness lessons. The general lesson in Section IV and the claim that 1-year-memory TPLT 'does not overshoot' rest on one illustrative shock shown for three rules. The stochastic means show inflation of 2.4-2.6 and positive output gaps for short-memory TPLT under MCAP. Please either add simple overshoot-frequency or tail statistics from the existing simulations, or soften the generalization.

7. Attribution and mechanisms. Since you attribute Kiley-Roberts' performance partly to strong long-run responses, please avoid presenting its best-loss status as evidence for the L4L feature as such. Please treat cross-family rankings as conditional on the chosen parameters.
   - State whether the 0.85 smoothing term applies to the lagged actual (floored) rate. If it does, a threshold rule built on the non-inertial base would show how much of the gain over the inertial base is commitment and how much repairs smoothing-induced persistence. We strongly encourage this check.
   - Please support or soften the inference that FRB/US lacks the New Keynesian link between price and output stability. It currently rests on one ad hoc flexible-PLT rule.

Recommended but not required: an intermediate-credibility or learning variant; sensitivity to the neutral rate, rule coefficients and the shock sample; a tuned or more aggressive non-L4L benchmark; brief discussion of other policy tools; and a short treatment of commitment, mandate fit and reneging incentives after overshoots.

We look forward to the revised version.

## Revision path

Required (mostly within existing simulations):
1. Reframe MCAP throughout as a polar bound: fully credible asset markets, with nonfinancial expectations fixed to a VAR that never adapts, measured as long-run moments.
   - Align the Conclusion with Section III's precise wording.
   - Drop or heavily hedge the 'transition' and general 'imperfect credibility' readings.
   - Report the VAR specification and the regime it embodies.
2. Name the benchmark (inertial vs non-inertial Taylor) in every comparative claim, and report advantages against both. Correct:
   - 'all three threshold rules perform reasonably well';
   - 'somewhat less under MCAP';
   - the memory-length ordering;
   - the 'modest advantage' of shadow-rate rules.
3. Recompute and verify the Table 2 line 5 loss. Fix the Table 1 row label and the citation typo.
4. Add paired Monte Carlo standard errors from existing draws, state whether draws are common across rules, and recalibrate wording on close comparisons.
5. Discuss the MCE-to-MCAP shift in inflation versus output volatility evident in the RMSD columns. Frame any anchoring mechanism as a hypothesis.
6. Add overshoot-frequency and tail metrics from existing runs, or soften the single-shock generalization and the 'does not overshoot' claim.
7. Clarify the smoothing treatment at the ELB. Do not attribute the Kiley-Roberts result to the L4L feature, and soften the untested mechanism and New Keynesian-comparison claims.

Strongly advised (one new simulation within FRB/US): a threshold rule on the non-inertial Taylor base, or equivalent evidence separating commitment gains from repair of the inertial base.

Optional extensions: a learning or partial-credibility variant; r*, parameter and shock-sample sensitivity; a tuned or aggressive non-L4L benchmark; other policy tools; and a brief institutional-feasibility discussion.

## PRE assessments

### Theorist: OK

Verdict: RESUBMIT
The exercise is competently designed, and its tables mostly cohere with the stated loss definition. The headline claim, that imperfect credibility reduces but does not eliminate the L4L advantage, rests on a single operationalization of imperfect credibility (MCAP). In MCAP, asset markets fully understand and believe the rule, and non-financial expectations never adapt in a steady-state simulation. It is therefore weakly informative about transition credibility, and the surviving L4L advantage is partly built in by the assumption. Several text claims are only partly supported by the tables. The Kiley-Roberts rule has the best loss but also the highest ELB frequency and improves under MCAP, which complicates the narrative. Parameter and robustness evidence is thin, and one table entry is inconsistent. These problems are repairable within the same paper, so the right path is a narrower, better-supported version.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the Kiley-Roberts stochastic-simulation design and the MCE/MCAP expectations setups from Reifschneider-Roberts (2006). The only new ingredients are limited-memory temporary PLT variants and the pairing of rules with MCAP. |
| empirical | MEDIUM | It provides new simulation facts: performance of ten rules under a non-fully-credible regime, including 3-year and 1-year memory temporary PLT. These results were not previously reported in the cited work. The evidence is model-based, from one model, with no data-based identification. |
| theoretical | NONE | There is no formal model, proposition, or new mechanism. Theory enters only through references, such as Eggertsson-Woodford for PLT. |
| policy | MEDIUM | It speaks directly to framework debates about whether L4L approaches survive imperfect credibility. It also offers practical considerations such as communicability and the financial-stability cost of long ELB spells. The policy conclusions are tied to the credibility construct and rule calibrations, which limits their generality. |

Insight: LOW — The organizing heuristic is that robust rules need enough stimulus at the ELB without large overshoots. It is useful but close to tautological, and the paper does not decompose why particular rules succeed or fail. Several mechanism statements are speculative ('may owe to', 'presumably', 'one reason may be') and some are not supported by the tables.
Repair scope: 2 — The core claims need to be recast, and more simulations are needed within the existing FRB/US framework: partial-credibility or learning variants, transition-path experiments, sensitivity to rule parameters and the neutral rate, and Monte Carlo uncertainty. Documentation and table errors are fixable locally. No new model or different paper is required.
Revision path: (1) Reframe MCAP as one polar case of backward-looking non-financial expectations with fully credible financial markets, and narrow the 'imperfect credibility' language accordingly. (2) Add at least one genuinely intermediate credibility or learning experiment, for example a probability-weighted rule belief or adaptive VAR updating, and a transition-path analysis rather than only steady-state stochastic statistics. (3) Add Monte Carlo standard errors, sensitivity to rule parameters (α, the price-level-gap weight, the Taylor coefficients) and to the neutral rate, and consider a loss that includes interest-rate variability and ELB time. (4) Bring the textual claims in line with Tables 1-2: memory monotonicity, the direction of the credibility effect by benchmark, and the claim that short memory is best. (5) Fix Table 2 row 5 and the Table 1 labelling, and move the rule algebra and MCAP-VAR specification into the paper or a clearly referenced appendix. (6) Support or drop the claim about FRB/US versus New Keynesian price/output stability.

### Econometrician: OK

Verdict: RESUBMIT
This is a model-based policy simulation, not a causal identification exercise. The question is whether the stochastic FRB/US experiments support the headline claim that imperfect credibility reduces but does not eliminate the advantages of lower-for-longer (L4L) rules, and the specific rule rankings. The design is transparent and internally coherent: the same shock bootstrap, a burn-in period, two expectations regimes, and ten rules. The reported loss figures are also mostly consistent with the reported RMSDs. However, the credibility claim rests on one polar case (MCAP) that does not map cleanly onto imperfect credibility. The rule comparison is not parameter-matched, so rule family is confounded with policy aggressiveness. No simulation uncertainty is reported, although small loss gaps are interpreted. The prose overstates Table 2 for several threshold rules. The overshoot and de-anchoring concerns that motivate the paper are not measured beyond mean and RMSD statistics and one illustrative shock. Robustness to the neutral rate, the shock sample, and the loss function is not shown. These issues limit the generality of the conclusions but leave the core simulation exercise intact. The headline needs narrowing and the analysis needs more supporting work within the same framework, so I recommend resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | It applies the existing FRB/US stochastic-simulation approach and the MCE/MCAP expectations devices from prior work. The new element is a wider rule set and the use of MCAP for L4L rules. There is no new method. |
| empirical | LOW | The new facts are model-simulated results under MCAP for a set of L4L rules. They extend the earlier MCE-only results. They are not data-based evidence, and they depend entirely on a single model. |
| theoretical | NONE | No new theoretical model or proposition is developed. The mechanisms are asserted informally. |
| policy | MEDIUM | Evaluating the leading L4L proposals, including Bernanke's temporary PLT with limited memory, under a non-credible-regime scenario speaks directly to a live framework debate. The finding that shorter memory reduces the overshoot risk and ELB time is useful. The bounded generalizability limits the novelty. |

Insight: MEDIUM — The organizing idea is that robust frameworks must provide enough stimulus at the ELB without large post-liftoff overshoots. The observation that shorter-memory threshold rules can lower both overshoot risk and ELB time is illuminating. The observation that FRB/US lacks the tight NK link between price and output stability is also useful. Explanations of why particular rules work are largely conjectural and untested.
Repair scope: 2 — Work within the existing model is needed. This includes simulation standard errors or common-random-number paired differences, comparing rules at matched or optimized parameters, sensitivity to r*, the shock sample, and the loss weights, and tail and overshoot metrics. It also includes a more careful treatment or relabeling of MCAP. The prose must also be tightened to match the tables. No new data or model is needed.
Revision path: (1) Reframe MCAP as a polar non-adapting-expectations case. Either add a partial-credibility or learning variant, or narrow the headline claim and clarify what MCAP says about a transition versus a steady state. (2) Report Monte Carlo uncertainty, using paired differences across rules on common shocks, and limit the language about rankings to differences that are distinguishable. (3) Compare rules at optimized or matched parameter settings, including an optimized Taylor-type benchmark, so the rule family is separated from policy aggressiveness. (4) Add robustness to r* (for example 1-3 percent), to the shock sample (excluding the 1970s or the crisis), and to alternative loss weights. (5) Add tail and overshoot statistics, such as the frequency of inflation above a threshold, the maximum overshoot, and inflation-expectations variability, and multiple or varied demand-shock scenarios. (6) Align the text with Tables 1-2, especially for the MCAP threshold rules and the baseline Taylor loss, and fix the table numbering and the Table 2 loss inconsistency.

### Policymaker: OK

Verdict: RESUBMIT
The qualitative conclusion that some L4L designs retain value under limited expectational adjustment looks plausible and is useful for policy discussion. As written, however, the paper overstates what the design identifies. MCAP is a steady-state, no-learning bound, not a credibility transition. The benchmark set does not isolate L4L from simply more aggressive rules, as the best-performing Kiley-Roberts rule has the longest ELB episodes. Rule rankings come without uncertainty bands. Several claims do not match the tables, for example the MCAP comparisons with the non-inertial Taylor rule and the monotone effect of shorter memory. Side effects such as financial stability, which are used to motivate rule choice, are not measured. Robustness to r*, output-gap mismeasurement and implementation is largely untested. The central contribution survives, but it needs narrowing and additional model-internal analysis rather than a different paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the Kiley-Roberts simulation design, the FRB/US model and the MCAP expectational device from earlier work. The only new ingredient is applying them to the extra temporary-PLT variants. |
| empirical | MEDIUM | The paper gives new simulated comparisons of temporary-PLT memory lengths and shadow-rate rules under partial-expectations assumptions in the Fed's workhorse model. This is a useful, specific set of results, but it is model-based, covers one calibration, and extends existing work. |
| theoretical | NONE | There is no new theoretical model or proposition. Explanations of the results are brief and conjectural, for example 'presumably reflecting' and 'may owe to'. |
| policy | MEDIUM | The paper addresses a live framework-review question, how robust L4L is to imperfect credibility. It offers the practical finding that short-memory threshold rules and shadow-rate rules limit overshoot while still helping at the ELB. Its policy reach is limited by the single-model, single-calibration design and by little treatment of implementation. |

Insight: MEDIUM — The two-criterion framing (enough stimulus at the ELB, no big overshoot after liftoff) and the observation that shorter-memory rules can reduce ELB time are useful. Explanations are thin, though: there is no decomposition of why rules differ, and no separation of ELB-specific gains from general stabilization gains.
Repair scope: 2 — The repairs need additional simulations within the existing FRB/US framework: a higher-r* control, an optimized or more aggressive Taylor benchmark, sensitivity to r*, simulation standard errors and a broader loss. They also need table corrections and recalibrated claims. No new model or design is required, but the work is more than local rewording.
Revision path: (1) Reframe MCAP as a no-learning, steady-state bound with fully credible financial markets, not a transition or un-anchoring experiment, and either add a learning or partial-credibility variant or soften the credibility and Brainard claims. (2) Add a control that separates ELB-specific gains from general stabilization: rerun the rules with a high neutral rate, and add stronger-response or optimized non-L4L benchmarks, so the 'L4L beats traditional rules' conclusion is not confounded by rule aggressiveness (especially the Kiley-Roberts rule). (3) Report simulation uncertainty and sensitivity to r*, and include real-time output-gap and r* mismeasurement for gap-integrating rules. (4) Widen the evaluation to interest-rate variability, ELB duration and a financial-stability proxy, or stop leaning on those considerations. (5) Correct the table inconsistencies and align the text with the numbers. (6) Bring the key appendix scenarios into the paper, and add a short discussion of mandate, commitment, communication and transition feasibility.

## POST assessments

### Theorist: OK

Verdict: RESUBMIT
The paper is a transparent, replicable stochastic-simulation comparison of ten rules under two polar expectations regimes. Its qualitative message survives debate: some L4L designs retain a large advantage over their matched Taylor base when nonfinancial expectations do not adjust. For temporary PLT and Reifschneider-Williams, which coincide with the inertial Taylor rule away from the ELB, the within-base attribution is clean. That narrows several objections. These include the confounding-by-aggressiveness issue and the 'reasonably well' mismatch, which now depend on which Taylor variant is the benchmark. The headline wording still overreaches. 'Imperfect credibility' is operationalized as one no-learning steady state with fully credible financial markets, so the surviving L4L advantage is partly assumed and the size of the reduction is not a credibility discount. The tables show that fixed-VAR expectations lower inflation volatility and raise output volatility for most rules, and the equal-weight loss blends these effects. The best rule, Kiley-Roberts, is not identified as an L4L effect. Rankings come without sampling uncertainty, and a text-table mismatch and a Table 2 line 5 loss inconsistency remain. These are repairable within the same project through reframing, decomposition and added robustness, so RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the Kiley-Roberts FRB/US stochastic-simulation design, the same summary statistics, and the MCE/MCAP expectations devices from earlier work. The only new design ingredients are the limited-lookback temporary-PLT variants and applying MCAP to the L4L rule set. No new estimation, identification or computational technique is introduced. |
| empirical | MEDIUM | These are model-simulated facts, not data-based evidence. They are still new and specific: ten rules evaluated under a regime where nonfinancial expectations do not adapt, including 3-year and 1-year memory temporary PLT and two shadow-rate rules. The tables reveal a clear gradient of ELB time and overshoot across memory length. They also show that the MCE-to-MCAP change differs across rules; for example, the Taylor and Kiley-Roberts losses fall. This is a useful, bounded advance with a single model and calibration. |
| theoretical | NONE | There is no formal model, proposition or new mechanism. Explanations are informal and hedged ('may owe to', 'presumably reflecting', 'One reason may be'), and rule algebra is deferred to an online appendix. Theory enters only through citations such as Eggertsson-Woodford. |
| policy | MEDIUM | The paper addresses a live framework question: whether L4L rules, including Bernanke's temporary PLT and its shortened-memory variants, still help when nonfinancial expectations do not adjust. It offers a practical stimulus-versus-overshoot criterion and the finding that short-memory threshold rules cut both overshoot and ELB time. Policy reach is limited. Imperfect credibility is represented by one polar case, there is a single calibration, and the paper has little on implementation. |

Insight: MEDIUM — The stimulus-versus-overshoot framing is clear and is supported by a visible gradient across memory lengths and by the Figure 1 inflation path. The counterintuitive result that shorter memory also shortens ELB spells is informative. Illumination is bounded. The paper does not decompose why rules succeed or fail, mechanism claims are conjectural, and the MCAP result is read as a 'credibility cost' even though the tables show a mixed shift between inflation and output volatility. Several summary statements are tidier than the tables support.
Repair scope: 2 — The fixes stay within the same FRB/US simulation project. They are: reframing MCAP, adding an intermediate-credibility or learning variant, reporting Monte Carlo uncertainty and parameter and r* sensitivity, decomposing loss into inflation and output components, adding a threshold rule on a non-inertial base or a tuned benchmark, and correcting the table and text mismatches. This is substantial additional work, but no new model or different paper is required.
Revision path: (1) Reframe MCAP as a polar bound: financial markets fully believe the rule while nonfinancial expectations are fixed to a VAR. Drop the language that it represents a transition or a graded credibility discount. Document the VAR specification and the regime it embodies, or add an intermediate-credibility or learning case. (2) Report inflation and output loss components separately, and decompose the MCE-to-MCAP change, so readers can see that fixed-VAR expectations shift volatility from inflation to output for most rules and that the credibility effect is heterogeneous. (3) State the benchmark explicitly for every claim. Threshold rules and Reifschneider-Williams nest the inertial Taylor rule, so gains over that base are cleanly attributable to the L4L feature. Also report a threshold rule on a non-inertial base or a tuned or more aggressive non-L4L benchmark, and treat Kiley-Roberts and cross-family rankings as confounded with response strength. (4) Add Monte Carlo standard errors, preferably paired differences on common draws, and sensitivity to r*, rule coefficients and the shock sample. (5) Correct the text-table mismatches (memory-length ordering, 'perform reasonably well', 'somewhat less', the 'modest advantage' of shadow-rate rules, and the ELB-duration descriptions). Fix the Table 2 line 5 loss, the duplicated Table 1 row label and the citation typo. (6) Support or drop the inference about FRB/US versus New Keynesian price and output stability, and either test or soften the mechanism statements. (7) Add overshoot and tail statistics beyond means and a single shock.

### Econometrician: OK

Verdict: RESUBMIT
The paper is a transparent, replicable FRB/US simulation exercise with a policy-relevant question. The loss column reconciles with the RMSDs in nearly every row. The core qualitative finding survives scrutiny: temporary PLT, Reifschneider-Williams and Kiley-Roberts clearly beat their matched inertial Taylor base, and flexible PLT does poorly under MCAP. The debate corrected several of my initial points. The confound with aggressiveness is rule-specific, not general. The 'reasonably well' claim is benchmark-dependent, not false. Close comparisons are hedged in the text. The residual problems are real. MCAP is a polar, no-learning steady-state case and is not a graded credibility parameter. The size of the L4L advantage depends on which Taylor variant is the benchmark. No sampling uncertainty is reported. Robustness to r*, parameters and shocks is missing. Overshoot claims rest on one shock plus means that show inflation above target. These weaken supporting claims and the policy reading, and they place the 'reduces but does not eliminate' headline on a narrower footing. They do not overturn the central contribution, and they are repairable within the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the Kiley-Roberts FRB/US stochastic-simulation design, the bootstrapped shocks and the MCE/MCAP expectations devices from earlier work. The only new ingredients are the limited-memory temporary-PLT variants and applying MCAP to the L4L rule set. No new estimator, identification device or inference method is introduced. |
| empirical | MEDIUM | The paper supplies new model-based facts that the cited MCE-only work does not: ten rules evaluated under MCAP, including 1-year and 3-year memory temporary PLT and two shadow-rate rules. The finding that MCAP can lower inflation volatility while raising output volatility is itself a useful fact, because it shows MCAP is not a uniformly conservative stress test. The facts come from one model, one calibration and no reported uncertainty, so the novelty is bounded. |
| theoretical | NONE | There is no formal model, proposition or new mechanism. The mechanism statements are conjectural ('presumably', 'may owe to', 'One reason may be') and are not backed by decompositions. |
| policy | MEDIUM | The paper addresses a live framework-review question: whether L4L strategies, including Bernanke's temporary PLT and shadow-rate rules, survive when nonfinancial expectations do not adapt. The stimulus-versus-overshoot criterion and the finding that shorter memory can cut both overshoot risk and ELB time are useful for policy. Generality is limited by the polar MCAP case, untuned rule parameters, and the absence of robustness checks and institutional analysis. |

Insight: MEDIUM — The two-criterion framing (enough stimulus at the ELB, no large overshoot after liftoff) and the observation that short-memory threshold rules can reduce ELB time are useful. Illumination is bounded. The paper does not explain why MCAP changes outcomes, even though its tables show MCAP shifts volatility from inflation to output for most rules and improves some rules' losses. It also does not separate ELB-specific L4L gains from generic aggressiveness, and its mechanism statements are not tested.
Repair scope: 2 — Repair stays within the existing FRB/US framework but is more than rewording. It needs Monte Carlo uncertainty (paired differences on common shocks), sensitivity to r*, rule parameters and the shock sample, matched or tuned benchmarks (including threshold rules on a non-inertial base), a decomposition of the MCE-to-MCAP change into inflation and output components, overshoot and tail statistics, and recalibration of text claims to the tables. A partial-credibility or learning variant would be the main substantive addition. No new model or different paper is required.
Revision path: (1) Reframe MCAP as a polar no-adaptation bound with fully credible financial markets. Either add an intermediate-credibility or learning variant, or narrow the 'imperfect credibility' language, and state the VAR specification and the policy regime it embodies. (2) Report inflation and output loss components separately and decompose the MCE-to-MCAP change, since the Taylor and Kiley-Roberts losses improve under MCAP. (3) Report Monte Carlo standard errors, preferably paired differences on common shock draws, and say whether shocks are common across rules. (4) Separate L4L features from aggressiveness. Attribution is clean for temporary PLT and Reifschneider-Williams relative to their Taylor base, but not for Kiley-Roberts or the cross-family ranking. Add tuned or more aggressive non-L4L benchmarks and a threshold rule on a non-inertial base, and report L4L advantages against both Taylor variants. (5) Add sensitivity to r*, rule parameters and the shock sample, plus overshoot-frequency and tail metrics and more than one shock scenario. (6) Correct the table inconsistencies (Table 2 line 5 loss, Table 1 row labels) and align the text with the tables on 'reasonably well', memory-length monotonicity, 'somewhat less' and 'modest advantage'. Correct the claims about the longest ELB episodes.

### Policymaker: OK

Verdict: RESUBMIT
The core exercise is a transparent, internally coherent FRB/US comparison, and its main qualitative message survives scrutiny. Rules that nest a Taylor base away from the ELB (temporary PLT, Reifschneider-Williams) gain cleanly over that base, and the large gaps are unlikely to be sampling noise. The policy reading is stronger than the design supports. MCAP is a no-learning steady state with fully credible asset markets, so the surviving L4L advantage is partly assumed. It also cannot speak to the un-anchoring risk the paper itself raises. The headline margin over 'traditional' rules depends on which Taylor variant is the benchmark. Against the matched inertial rule the threshold rules look excellent. Against the non-inertial rule, unlimited and 3-year memory do not beat it under MCAP (16.1 and 16.2 vs 15.2). The best-loss rule is attributed by the authors to strong long-run responses, so its performance is not evidence for lower-for-longer. Rankings come without uncertainty and rest on a narrow loss. Overshoot claims rest on one illustrative shock while the tables show mean inflation of 2.6 and a mean gap of 1.6 for 3-year memory. Institutional feasibility is thin. These problems are repairable within the same project, so the right outcome is a narrower, better-benchmarked paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the Kiley-Roberts stochastic-simulation design, the FRB/US model, and the MCE/MCAP expectations devices from earlier work it cites. The new ingredients are a wider rule menu and applying MCAP to it. There is no new method. |
| empirical | MEDIUM | It reports new simulated facts: ten rules under a non-fully-credible expectations regime. These include 3-year and 1-year memory temporary PLT and two shadow-rate rules, with ELB frequency and duration. This is a bounded advance. It is model-based, uses one calibration, and has no sampling-uncertainty measures. |
| theoretical | NONE | There is no formal model or proposition. Mechanisms are offered conjecturally ('may owe to', 'presumably reflecting') and theory enters only through citations. |
| policy | MEDIUM | The paper addresses a live framework-review question: do L4L strategies survive imperfect credibility? Its stimulus-versus-overshoot criterion and the finding that short-memory threshold and shadow-rate rules limit overshoot are practically useful. The reach is limited because MCAP is a no-learning bound and not a credibility transition. The calibration is a single one, and mandate, commitment and implementation feasibility are barely addressed. |

Insight: MEDIUM — The organizing idea is that robust frameworks must give enough stimulus at the ELB without large post-liftoff overshoot. The observation that shorter memory can reduce both overshoot risk and ELB time is illuminating. The debate also showed that the MCE-to-MCAP change mixes inflation and output volatility effects, which the paper does not decompose. That limits understanding of what the credibility discount is. Explanations of why particular rules win are largely conjecture.
Repair scope: 2 — The repairs are substantial but stay within FRB/US and the current design. They include simulation standard errors or paired differences, a higher-r* or aggressive/optimized non-L4L benchmark, sensitivity to r* and rule parameters, separate inflation and output loss components, overshoot and tail statistics, and a partial-credibility or learning variant. The text must be recalibrated to name the benchmark, and the table errors fixed. A short institutional-feasibility discussion is also needed. No new model or different paper is required.
Revision path: (1) Reframe MCAP explicitly as a no-learning steady-state bound with fully credible financial markets. Soften the 'transition', 'imperfect credibility' and un-anchoring language, or add a partial-credibility or learning experiment. (2) Report every L4L advantage against both Taylor variants and state the benchmark in each claim. Correct the text on 'reasonably well', the memory-length ordering, the 'somewhat less' advantage, and shadow-rate versus threshold rules. (3) Separate generic aggressiveness from the L4L feature with a high-r* control and a more aggressive or optimized non-L4L benchmark, especially for Kiley-Roberts. Consider a threshold rule on a non-inertial base. (4) Add Monte Carlo uncertainty with paired differences, sensitivity to r*, the shock sample and rule parameters, and separate inflation and output loss components. (5) Add overshoot-frequency and tail statistics, and bring more of the shock-scenario evidence into the paper. (6) Fix the Table 2 line 5 loss, the duplicated row label and the typo. Correct the 'longest ELB' wording. (7) Add a short discussion of mandate fit, commitment and reneging risk, and communication.

## Current issue record

### I000001 / version 1

Originator: Theorist; stance: MAINTAIN
The central conclusion that 'imperfect credibility ... reduces but does not eliminate the advantages of L4L' is derived from MCAP. In MCAP, bond yields, equity prices and the exchange rate remain fully forward-looking and model-consistent, with complete knowledge of the new rule. Only expectations of income, inflation and other non-financial variables follow a fixed VAR. L4L rules work largely by lowering expected future short rates and long-term real yields, so the main transmission channel is assumed fully credible. The surviving advantage is therefore partly built into the assumption. MCAP is also a polar case of non-adaptive expectations rather than a graded credibility parameter. No intermediate credibility case (for example agents placing probability on the old rule) is examined, so the claim about 'imperfect credibility' in general is not identified.
The 'imperfect credibility' test still lets financial markets fully believe the new policy, which is the main way these policies are supposed to work, so surviving benefits are partly assumed.
Severity: 6.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000002 / version 1

Originator: Theorist; stance: MAINTAIN
MCAP is justified as describing 'the situation during a transition to a new policy rule', but the exercise reports stochastic moments from quarters 101-200 after a 100-quarter burn-in, with the VAR forecast rule never updating. This gives permanent, systematic expectational errors in a long-run regime rather than a transition with learning and gradual credibility building. Statistics such as overshoot probability, mean inflation and the loss measure thus describe a permanently non-learning economy. Transition risks, such as the one-time overshoot as expectations catch up, are not the object measured. The impulse-response exercise (a single shock under each rule) is the only dynamic evidence, and its results are mostly reported in an unseen online appendix.
The simulations describe an economy that never learns the new rule, not a transition period in which people gradually catch on, even though the transition is the motivation.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000003 / version 2

Originator: Theorist; stance: MAINTAIN
Some summary statements about memory length and the credibility effect are stated more tidily than the tables support. (i) Under MCAP the ordering across memory lengths is not monotone. ELB frequency is 21.7% (unlimited), 8.3% (3-yr) and 11.2% (1-yr), and mean duration is 16.1, 7.8 and 8.6 quarters. The 3-year loss (16.2) is no better than unlimited memory (16.1), and its mean output gap (1.6) and mean inflation (2.6) point to overshoot. So 'shorter memory gives the best outcomes' needs qualification. Compared with unlimited memory, shorter memory does reduce ELB time and spell length. (ii) 'L4L advantages are generally somewhat less under MCAP' depends on the benchmark. Against the non-inertial Taylor rule, the Kiley-Roberts gap falls from 11.5 to 9.9 and the 1-year TPLT gap from 8.7 to 4.5. Against the inertial Taylor rule, the Kiley-Roberts gain rises from about 15.0 to 22.1. The non-inertial Taylor loss itself falls from 17.2 to 15.2, and Kiley-Roberts improves from 5.7 to 5.3, while TPLT and RW losses worsen. The effect of the credibility assumption is heterogeneous across rules, and the text should name the benchmark.
A few summary statements about shorter memory and about how much lower-for-longer helps when expectations do not adjust are tidier than the tables. The size of the benefit depends on which plain rule is the comparison.
Severity: 3.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000004 / version 2

Originator: Theorist; stance: MAINTAIN
The ranking and the 'balance' narrative are driven by an unweighted squared inflation/output deviation loss that ignores interest-rate variability, ELB time and financial-stability costs, which the text itself invokes as relevant. The best-loss rule (Kiley-Roberts) spends 37.0% (MCE) and 42.3% (MCAP) of time at the ELB, with mean spells of 16.9 and 21.8 quarters. These spells are longer than for every other well-performing rule, and under MCAP the ELB share is above the Taylor rule's (39.1%). Only the poorly performing inertial flexible PLT rule has more (44.0%, 34.2 quarters). This is in tension with the text's stated virtue of rules that reduce time at zero. Rules are compared at single, partly arbitrary parameterizations (α = 0.4, unit price-level-gap weight, one inertia coefficient, one neutral rate of 3%). There are no Monte Carlo standard errors for differences such as 8.0 versus 8.5. The conclusions about which L4L variants are 'best' and 'robust' are therefore sensitive to unmeasured criteria.
Which rule looks best depends on a narrow scorecard and untuned settings. The best-scoring rule also spends the most time at zero rates among the rules that perform well, which the paper elsewhere treats as a drawback.
Severity: 3.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000005 / version 2

Originator: Theorist; stance: MAINTAIN
Mechanism claims are asserted without diagnostics. The inference that 'FRB/US does not share the close connection between price and output stability' present in New Keynesian models is drawn from an ad hoc, non-state-contingent flexible PLT rule with unit gap weights. The Eggertsson-Woodford result concerns optimal commitment policy, so poor performance of this specific rule does not test the model-property claim. L4L rules also run mean inflation 0.2-0.4pp above target (2.3-2.4 for the PLT variants), which shifts the average nominal rate up and lowers ELB incidence. That channel looks quantitatively small relative to the observed ELB reductions, but the paper does not separate it from the history-dependence effect. The 1-year-memory 'temporary PLT' cumulates very little of the shortfall and is close to a threshold-delayed liftoff, so calling it price-level targeting may mislead about why it works.
The paper offers explanations for why some rules work or fail without testing them. Some of the rules are also labeled 'price-level targeting' even though they act more like a delayed liftoff condition.
Severity: 3.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000006 / version 1

Originator: Theorist; stance: MAINTAIN
Table 2 row 5 reports a loss of 25.0, but its RMSDs (5.0 and 1.7) imply about 27.9. All other rows reconcile to within about 0.4, so this entry looks inconsistent and affects the ranking of flexible temporary PLT against flexible PLT. Table 1 labels two rows '3.', so the rule list has no row 4 while the text refers to 'lines 3-5' and 'lines 3-4'. The reference list also has a '(20017)' typo and the text has 'forgone accumulation' wording errors. Rule algebra and the MCAP VAR specification are deferred to an online appendix, so the supplied text does not allow independent verification of the rule definitions.
One table entry doesn't add up, row labels are off, and the exact rule formulas are not in the paper itself.
Severity: 2.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Theorist; stance: MAINTAIN
The benchmark 'traditional' rules operate without balance-sheet policy, forward guidance beyond the rule, or fiscal responses, and negative rates are excluded by assumption (ELB = 0). The measured L4L advantage over these benchmarks may therefore overstate the marginal value of L4L relative to the actual toolkit. Comparison with the Taylor rule augmented by other tools would sharpen the policy reading.
The comparison rules lack other tools the Fed used at zero, so gains from lower-for-longer may look larger than they would in practice.
Severity: 2.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000008 / version 2

Originator: Econometrician; stance: MAINTAIN
The headline claim that imperfect credibility reduces but does not eliminate L4L advantages rests on MCAP alone. In MCAP, asset-market participants know and believe the new rule, and nonfinancial expectations come from a fixed VAR that never responds to the rule. This is a polar non-adapting-expectations case, not regime uncertainty or learning. The authors say it 'arguably' describes a transition, but all statistics come from quarters 101-200 after a 100-quarter burn-in. They are long-run moments of a permanently non-adapting economy, not transition dynamics. The manuscript also does not report the VAR specification or the policy regime it embodies, nor whether its long-run forecasts are anchored at the target. If it reflects historical Taylor-type behavior, the baseline rule faces roughly rule-consistent expectations while L4L rules face systematic errors. The MCE-to-MCAP change in L4L advantage then mixes credibility with baseline-VAR consistency. The Taylor loss falling from 17.2 to 15.2 is compatible with this. The size of the reduction is therefore not interpretable as a general credibility discount.
The 'imperfect credibility' scenario is one extreme assumption about how households and firms form expectations, held fixed forever. It is not a gradual, doubtful transition, and the paper does not say enough about the expectations model to read the size of the effect as a credibility penalty.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000009 / version 3

Originator: Econometrician; stance: MAINTAIN
Rules that coincide with a Taylor-type base away from the ELB (temporary PLT, Reifschneider-Williams) have gains over that base that are attributable to the L4L state-dependence. The following claims are not identified. (1) The Kiley-Roberts change rule has a different long-run functional form. The authors say its performance 'may owe' to 'sizable long-run policy responses', and the flexible PLT rules add a permanent price-level term. Their best-loss status therefore cannot be attributed to the L4L feature. (2) Cross-family rankings (shadow-rate versus threshold versus flexible PLT) are made at ad hoc, non-matched parameters (inertia 0.85, unit price-level-gap weight, alpha = 0.4, 1- and 3-year memory) with no tuned benchmark or sensitivity. (3) The threshold rules are built on the inertial Taylor rule, the weakest baseline (MCAP loss 27.4 versus 15.2 for the non-inertial rule). The size of the 'L4L beats traditional' margin therefore depends on the base. Against the non-inertial rule the MCAP gain of unlimited- and 3-year-memory temporary PLT disappears (16.1 and 16.2 versus 15.2). No threshold rule on a non-inertial base is reported.
Where a lower-for-longer rule is the same as a plain rule away from zero rates, its gain over that rule is a fair measure. The best-scoring rule and the ranking across rule families may instead reflect how strongly they react. The headline gap also depends on which plain rule is the yardstick.
Severity: 4.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000010 / version 2

Originator: Econometrician; stance: MAINTAIN
No Monte Carlo uncertainty is reported for any statistic. There are no standard errors, no paired differences on common shock draws, and no statement about whether the same bootstrap draws are used across rules. The 500 paths are independent, so standard errors are easily computed. Fine-grained statements and the memory-length ordering (e.g., 9.6 versus 8.5 for 3-year versus 1-year memory under MCE; 10.7 versus 11.4 under MCAP; the 'significant improvements' language) cannot be checked against sampling noise. Large gaps, such as Taylor versus short-memory TPLT, are likely robust.
The tables give single numbers with no margin of error, so readers cannot tell whether small gaps between rules are real. The big gaps are probably fine.
Severity: 3.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000011 / version 2

Originator: Econometrician; stance: MAINTAIN
The text says all three threshold rules (lines 6-8) 'perform reasonably well under both expectational assumptions' and that 'a number of L4L policies retain a substantial advantage'. Under MCAP the unlimited-memory and 3-year-memory temporary PLT rules (losses 16.1 and 16.2) are no better than the non-inertial Taylor rule (15.2), and flexible temporary PLT (line 5, 25.0) is clearly worse. Only the 1-year-memory TPLT (10.7), Reifschneider-Williams (11.4) and Kiley-Roberts (5.3) retain a clear advantage over it. 'Reasonably well' holds against the inertial Taylor rule (27.4) but not against the stronger non-inertial baseline. The non-inertial Taylor loss also falls from 17.2 (MCE) to 15.2 (MCAP), so part of the apparent shrinkage of L4L advantage comes from the baseline improving. The headline should name the rules that retain the advantage and the benchmark used.
Several lower-for-longer rules do not beat the plain Taylor rule when nonfinancial expectations do not adjust. The text suggests the benefit holds for more rules than the tables show.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000012 / version 2

Originator: Econometrician; stance: MAINTAIN
The overshoot, un-anchoring and financial-risk concerns that motivate the paper are not measured with suitable statistics. Evidence is means, RMSDs, an equal-weight quadratic loss and one illustrative demand shock (Figure 1, three rules, MCAP). Statements that short-memory rules 'keep inflation close to target both during and after ELB episodes' and 'do not overshoot' go beyond a single scenario. The tables show mean inflation of 2.2-2.6 and mean output gaps up to 1.6 for temporary PLT variants (e.g. 3-year memory under MCAP: 2.6 and 1.6), which signals sustained overshoot on average. There are no tail or overshoot-frequency metrics, no inflation-expectations variability, and no variation in shock size or sign.
The paper says some rules avoid overshooting, but that rests on one example shock and averages that actually show above-target inflation for several of these rules.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000013 / version 1

Originator: Econometrician; stance: MAINTAIN
All results rely on one model (FRB/US) and one neutral-rate and ELB assumption (r* = 3 percent, ELB = 0). The shocks are bootstrapped residuals from 1970-2015, which mix high-volatility 1970s-80s periods with the post-2008 ELB period, when residuals may embed unmodeled unconventional policy. ELB frequencies of 15-44 percent and the ranking of rules depend on these choices. There is no sensitivity to r*, the shock sample or variance regime, model uncertainty, or loss weights. The conclusion is phrased for 'when neutral interest rates are low', which is more general than the single calibration supports. The authors disclaim definitiveness about the best rule, but the main qualitative conclusion about robustness to credibility is not stress-tested.
Everything depends on one model and one set of assumptions about the neutral rate and past shocks. The paper does not show how the conclusions change if those assumptions are altered.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000014 / version 2

Originator: Econometrician; stance: MAINTAIN
Table 2 line 5 reports a loss of 25.0 for flexible temporary PLT, but its RMSDs (5.0 and 1.7) imply about 27.9, outside rounding. Other rows reconcile to within about 0.4, so this entry looks wrong and affects how line 5 is compared with line 3 and the Taylor rule. Table 1 numbers two rows '3.' and has no row 4. The text refers to 'lines 3-5' and 'lines 3-4' without clarifying the grouping. The reference list also has a '(20017)' typo.
A table entry does not add up with the numbers next to it, and a few labels and typos make the tables harder to read.
Severity: 2.0; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000015 / version 1

Originator: Policymaker; stance: MAINTAIN
MCAP is presented as describing a 'transition to a new policy rule' and as testing the effect of 'imperfect credibility', including the un-anchoring risk raised by Brainard. In the design, however, asset-market participants know and fully believe the rule, and non-financial expectations come from a fixed VAR that never adapts. Statistics are taken from quarters 101-200 after a 100-quarter burn-in, so there is no learning dynamic and no transition. The exercise is a permanent-non-adaptation steady state. It differs from MCE in one respect only: nonfinancial agents do not update. It does not represent partial belief in the commitment, market doubt about liftoff, or endogenous drift in long-run expectations. The headline conclusion that imperfect credibility 'reduces but does not eliminate' L4L advantages, and the implied comfort about overshoot and un-anchoring risk, therefore apply to a specific bounding case.
The 'imperfect credibility' test is really a case where households and firms never learn about the new rule at all, while financial markets believe it completely. That is a useful bound, but it is not a realistic picture of a gradual, doubtful transition.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000016 / version 2

Originator: Policymaker; stance: MAINTAIN
The best loss in both tables comes from the Kiley-Roberts change rule. Its advantage cannot be attributed to the lower-for-longer feature rather than to generic aggressiveness. The authors say its performance 'may owe to the sizable long-run policy responses', and footnote 3 notes that strong-response rules do well in FRB/US. Under MCAP its ELB share (42.3%) exceeds both Taylor rules (39.1%, 39.6%), although it is not the longest-spell or highest-frequency rule, since inertial flexible PLT has 44.0% and 34.2 quarters. The cross-family ranking (shadow-rate versus threshold versus change rules) is likewise untuned, with fixed coefficients and no optimized non-L4L benchmark. By contrast, the temporary-PLT and Reifschneider-Williams gains over the inertial Taylor base are cleanly attributable to the L4L feature, because those rules coincide with their base away from the ELB. The 'L4L beats traditional' contrast is therefore sound for those families. It is unsupported for Kiley-Roberts and for the family rankings. It also depends on the weak inertial Taylor base, and no high-r* control or aggressive Taylor-type benchmark is reported.
The best rule may win mainly because it reacts more strongly, not because it promises lower rates for longer. The paper does not run the comparison that would separate these. The gains for the simpler lower-for-longer variants over their own base rule do hold up.
Severity: 4.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000017 / version 2

Originator: Policymaker; stance: MAINTAIN
Several textual claims need the benchmark stated or need qualifying. (i) Under MCAP, temporary PLT with unlimited and with 3-year memory (losses 16.1, 16.2) do not beat the non-inertial Taylor rule (15.2). Against the matched inertial Taylor base (27.4) they do very well. 'Perform reasonably well' and 'a number of L4L policies retain a substantial advantage' should name the benchmark. (ii) The statement that shorter memory gives the best outcomes does not hold in loss for 3-year versus unlimited memory under MCAP (16.2 versus 16.1), and ELB time is non-monotone between 3-year and 1-year memory (8.3% versus 11.2%). (iii) The 'somewhat less' advantage under MCAP holds against the non-inertial Taylor rule (Kiley-Roberts gap 11.5 to 9.9). It does not hold against the inertial Taylor rule (gap 15.0 to 22.1), so the claim is benchmark-dependent. (iv) The conclusion's 'modest advantage' of shadow-rate over threshold rules does not match MCAP, where Reifschneider-Williams (11.4) is worse than 1-year temporary PLT (10.7). (v) The Table 2 line 5 loss (25.0) is inconsistent with its RMSDs (5.0 and 1.7 imply about 27.9). Table 1 repeats the row label '3'. (vi) The 3-year-memory rule has mean inflation of 2.6 and a mean output gap of 1.6 under MCAP, which sits awkwardly with claims of no sizable overshoot.
Some statements in the text are only true against one of the two Taylor-rule benchmarks, and one table entry does not add up. The fix is to say which benchmark is meant.
Severity: 3.5; confidence: 7.0
Late: True; later valid response opportunities: 0

### I000018 / version 2

Originator: Policymaker; stance: MAINTAIN
The policy ranking uses an equal-weighted squared-gap loss and treats close rankings (8.0 vs 8.5; 5.3 vs 5.7) as informative, with no simulation standard errors. The paper invokes side effects to favor designs, including financial-stability risk from long zero-rate periods, but interest-rate variability, ELB time and financial-stability proxies are not in the objective. The loss-minimizing rule (Kiley-Roberts) spends more time at the ELB under MCAP (42.3%, 21.8 quarters) than both Taylor rules (39.1%, 39.6%), although other rules have longer spells. The text's stated preference for shorter ELB episodes and the loss ranking therefore point in different directions. Recommendations on which L4L variants are preferable depend on unmeasured criteria and on differences of uncertain size.
The rankings use one narrow scorecard with no margin of error. The best-scoring rule spends more time at zero rates than plain Taylor rules, which the paper elsewhere treats as a drawback.
Severity: 3.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000019 / version 2

Originator: Policymaker; stance: MAINTAIN
The conclusions are described as 'robust' and are meant to guide whether policymakers should adopt L4L, but they come from one model, one neutral rate (3 percent), one bootstrap shock set (1970-2015) and fixed rule parameters (alpha = 0.4, unit price-level-gap weight). No sensitivity to r* or rule parameters is shown. The manuscript is silent on whether the gap-accumulating rules (change rule, cumulative-shortfall PLT) are evaluated with real-time mismeasurement of the output gap and r*. This real-time question is an extension, and its relevance rises because the best rules depend on accumulated gaps. The broader sensitivity omission overlaps I000013.
The results come from one model and one assumed normal interest rate. The paper does not show whether the recommended rules still work if officials mismeasure the economy's slack or if the neutral rate differs.
Severity: 3.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000020 / version 1

Originator: Policymaker; stance: MAINTAIN
Section IV generalizes ('robust policy frameworks share two characteristics') from a single large consumption shock calibrated so that the Taylor rule produces a 20-quarter ELB episode and an almost 8 percent output decline. The main text shows only inflation under MCAP for three rules in one figure. Claims about the other rules, expectations and interest-rate paths rely on an online appendix not included in the manuscript. A single scenario cannot establish the general characteristics of robust frameworks, and the 'no overshoot' conclusion for short-memory temporary PLT sits uneasily with the positive mean gaps in the stochastic results.
The 'lessons' about what makes a good rule come from one illustrative shock, with most of the supporting charts relegated to an appendix.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000021 / version 1

Originator: Policymaker; stance: MAINTAIN
Institutional feasibility is only briefly acknowledged. The paper does not discuss how a committee could bind future committees to a price-level or shortfall commitment, how such rules fit the Fed's statutory dual mandate and symmetric 2 percent objective, how threshold or shadow-rate rules would be operationalized and communicated, or the transition costs and the risk of reneging when overshoots occur. These factors determine real-world credibility, which is the paper's motivating concern, and they could reverse rule rankings. A short institutional discussion would strengthen the policy relevance, but a full analysis lies beyond a short simulation paper.
The paper says little about whether the Fed could actually adopt and stick to these commitments, which affects how credible they would be.
Severity: 3.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000022 / version 2

Originator: Theorist; stance: NARROW
Moving from MCE to MCAP, the output-gap RMSD rises for all ten rules (e.g., Taylor 3.5 to 3.6, inertial Taylor 3.9 to 4.9, temporary PLT 3.1 to 3.8, 3-year memory 2.7 to 3.8, Kiley-Roberts 1.9 to 2.1). The inflation RMSD falls for seven rules (Taylor 2.2 to 1.5, temporary PLT 1.7 to 1.3, Reifschneider-Williams 1.6 to 1.2, Kiley-Roberts 1.4 to 1.0) and is flat or higher for the flexible PLT rules. The equal-weight loss nets these opposing movements, which is why the non-inertial Taylor loss (17.2 to 15.2) and the Kiley-Roberts loss (5.7 to 5.3) fall while others rise. MCAP is therefore not a uniform degradation. One hypothesis is that fixed-VAR expectations act partly as a nominal anchor that shifts adjustment from inflation into output, but the tables do not establish it. The paper never separates inflation and output loss components, and it never separates the loss of the expectations-based stimulus channel from the effect of VAR-anchored expectations. The MCE-to-MCAP change, and the MCAP ranking, therefore cannot be read as the price of low credibility.
When people stop updating their expectations in the simulations, inflation becomes steadier under most rules but output becomes more volatile. The paper's single loss number blends these two effects, so it is unclear what the 'credibility cost' actually is. Why this happens is a guess that the paper does not test.
Severity: 3.5; confidence: 6.5
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 14

Total tokens: 1095189

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
