# exp-12 review: COMPLETE

Run: 20261107_015610_06dc59295b
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A well-designed cautionary Monte Carlo. Using an exact inversion-filter benchmark in a borrowing-constraint model, it shows that a fixed measurement error imposed in a particle filter produces a persistent, T-invariant upward bias in risk aversion and a collapse in coverage, and that this bias compounds with OccBin solution error. The empirical pattern is credible and useful (empirical novelty MEDIUM, insight MEDIUM; methodological and policy novelty LOW; theoretical novelty disputed between NONE and LOW). The broader claims are not yet supported: uniqueness to occasionally binding constraints, the regime-misclassification mechanism, biased binding frequencies, and the practical advice to rebalance effort between solution accuracy and measurement-error assumptions. They rest on one calibration with one free parameter, an untested mechanism with a live variance-matching alternative, and an asymmetric zero-ME comparison with no estimated-Ω case. Targeted added computations within the existing model, together with narrower wording and better documentation, would make this a solid contribution.

## Rationale

Basis of this synthesis. The supplied manuscript text ends at the start of Section 4.5, so Table 1, Appendix A.3, the online appendix and the Conclusion are not directly visible. Figures and quotations from those parts (the Table 1 means and coverage rates, the A.3 modes of 3.96 and 1.59, and the 'unique to models with occasionally binding constraints' sentence) are taken from consistent reviewer citations and not verified independently. Both debate rounds completed for all three personas. All three POST assessments succeeded and agree on RESUBMIT, repair level 2. No issue was retracted.

Strongest contribution. The paper is a clean, transparent cautionary Monte Carlo built on a factorial design.
- The DGP is a globally solved consumption model with negligible Euler errors.
- The VFI plus inversion-filter likelihood serves as an exact benchmark. It centres on γ≈0.99 with about 88% coverage of a nominal 90% set, according to reviewers.
- This benchmark is crossed with solution error (OccBin, linearization) and with likelihood misspecification (a particle filter with fixed measurement error, ME, at 5% and 20% of consumption variance in a DGP that has no ME).
- The central empirical pattern was not seriously contested and was strengthened in debate. Spurious fixed-variance ME biases γ upward, and the bias does not shrink with T (PF-ME5 mean 1.28 at both T=100 and T=500). Coverage collapses as T grows. A modest OccBin error pushes in the same direction, and the two combine to a larger bias.
- The T-invariance argument led all parties to agree that the IF/PF initialization asymmetry is immaterial (0.9^50≈0.005). Initialization is therefore a documentation point only (I000004 v2, I000017 v2, and the concession in I000009 v2).

Soundness: what remains open.
- Scope of the claims (I000013, duplicated by I000001). The evidence comes from one model, one calibration, one estimated parameter and one observable, with all other parameters fixed at truth. The Conclusion, as cited, says some results are 'bound to extend', calls regime-misattribution 'unique' to models with occasionally binding constraints (OBC), and predicts biased binding frequencies, yet binding frequencies are never computed. The introduction does say results are 'certainly conditional on this particular example'. That softens but does not cure the overreach in the conclusions.
- Mechanism (I000007 v2, I000005, I000015, I000022). The kink and regime-misclassification explanation is supported only by a one-dimensional policy slice at fixed debt. A competing variance-matching channel is not excluded. With σ and ρ pinned at truth, added fixed-variance ME inflates model-implied observed variance, and a higher γ (which flattens the slack-region consumption function) could offset it even in a smooth model. After debate, the Econometrician and CS_Expert accepted this as a live alternative. They also agreed that A.3 cannot isolate it, because it frees ρ and σ jointly in one sample. All agree the defect is an untested mechanism plus overreaching attribution, not a failure of the reported Monte Carlo. This is why I000007 was moved from substantive_flaw to substantial_rephrasal.
- Practical comparison (I000014, I000002, I000008). The DGP has Ω=0, so any fixed ME is misspecification by construction. Only two ME fractions are examined, with no near-zero case and no estimated-Ω case. The paper itself notes that an estimated Ω would make the PF correct under ME in the DGP. 'Can be just as pernicious' holds as an existence claim at ME5 versus OccBin. The advice to rebalance attention rests on an untested, asymmetric counterfactual.
- Robustness illustrations. The single A.3 joint-estimation sample has no stated selection rule. Reviewers note its mode of 3.96 sits above the Table 1 average upper bound of 3.38 for the same cell, which the originator calls suggestive rather than conclusive. The 'representative' Section 4.4 sample (1.34, 1.21, 1.61) differs from the Table 1 means.

Soundness: lower-severity points.
- Compounding (I000003 narrowed in POST, I000012, I000016). Superadditivity at ME5 is not driven by the prior bound, but 'greater than the sum' is measured in γ levels. That yardstick is parameterization-dependent, and the result applies only to these same-signed errors.
- Prior effects (I000020, narrowed after the Theorist's challenge). The effect of the Uniform[0,4.5] prior on posterior means is confined to the T=100 ME20 and OccBin-PF cells.
- Flattening illustration (I000023). The 40-versus-2 log-point comparison is confounded with the peak shift. Credible-set widths support the flattening conclusion instead.
- Linear solution (I000006, I000011, I000018). Non-identification of γ under the always-binding linearization holds by construction, as the paper itself says. It does not support the introduction's general statement that worse solution quality makes parameters harder to identify. That statement is visible in the supplied text.
- Documentation and reproducibility (I000004, I000009, I000010, I000017, I000021). Gaps include:
  - PF likelihood noise, ESS and resampling rule;
  - MCMC convergence;
  - how OccBin is evaluated for 2M particles;
  - Tauchen discretization versus continuous shocks;
  - the Jacobian across the kink;
  - benchmark accuracy only at γ=1;
  - which variance defines the ME fraction.
  These are credible gaps, but reviewers judge them unlikely to reverse the direction of the result.
- Cosmetic errors (I000019). The text states sd(ln Y)=2.5%, but the stated parameters imply 0.01/√0.19≈2.3%. There are also cross-reference and percentile slips.

Late or thinly tested revisions. Several issue versions were revised late with no subsequent peer response: I000003 v2 (POST), I000020 v2 (POST), and I000007, I000009, I000010 and I000017 v2 (round 2). I000021 drew no direct peer argument. None of these was rebutted, but silence is not treated as confirmation.

Novelty.
- Methodological: LOW, unanimously. The components are credited to prior work.
- Empirical: MEDIUM, unanimously. The facts are bounded but useful.
- Policy: LOW, unanimously. The guidance is qualitative and none of the alternatives is evaluated.
- Theoretical: divided. The Econometrician rates it NONE (no formal result). The CS_Expert and Theorist rate it LOW (a useful heuristic conjecture). This disagreement is recorded, not resolved.

Insight. Rated MEDIUM unanimously. The kink-location account usefully explains why spurious ME biases γ upward, unlike regression attenuation, and why the errors compound. It is untested against alternatives.

Repair scope. Level 2, unanimously. A minimal path that narrows the conclusions to conjecture is conceivable for some items. However, keeping the mechanism and practical-advice claims requires added computation within the same model: a pseudo-true γ map, a no-kink or σ-free control, an ME grid including near-zero, an estimated-Ω case, and multi-draw joint estimation.

Verdict: RESUBMIT. The central cautionary result stands, but the interpretive and practical claims that give the paper its broader message need substantial support or narrowing.

## Author letter

Dear authors,

All reviewers found the paper a clear and useful cautionary exercise. The factorial design, crossing solution method with likelihood evaluation, isolates the error sources cleanly. The VFI plus inversion-filter benchmark behaves well. The core finding is credible: a fixed measurement error in the particle filter, absent from the data-generating process, biases γ upward by an amount that does not shrink with sample size and collapses credible-set coverage. Combined with OccBin solution error, the distortion is larger still. The debate also established that the difference in initialization between the inversion filter and the particle filter is not a material driver, given the T-invariance of the bias.

The main concerns are interpretive and concern scope, not the validity of the Monte Carlo itself.

1. Generality. The evidence comes from one model, one calibration and one estimated parameter, with σ, ρ and the other parameters fixed at truth. Statements that results are 'bound to extend', that regime-misattribution is 'unique' to occasionally-binding-constraint models, and that binding frequencies will be biased go beyond what is shown. Binding frequencies are never computed.

2. Mechanism. The kink-location and regime-misclassification explanation rests on a policy-function slice at fixed debt. A variance-matching alternative is not ruled out. With σ pinned, added measurement error inflates model-implied observed variance, and a higher γ could offset that even in a smooth model. Appendix A.3 frees ρ and σ jointly in one sample with no stated selection rule, so it cannot separate the two channels.

3. The practical comparison is asymmetric. With Ω=0 in the DGP and only two imposed ME fractions, the claim that the measurement-error assumption 'can be just as pernicious' as solution error, and the advice to rebalance effort, depend on the chosen magnitudes. You do not evaluate the alternative you yourselves note is correct when ME is present, namely estimating Ω.

4. Several claims need recalibration.
- The 'greater than the sum' compounding is measured in γ levels and holds for same-signed errors.
- Posterior means in the T=100 high-ME cells are partly shaped by the Uniform[0,4.5] prior.
- The 40-versus-2 log-point flattening example is confounded with the shift in the likelihood peak.
- Non-identification under the linear solution follows by construction from always-binding linearization. It is not a point on a continuum of solution quality.

5. Documentation needs strengthening.
- Particle-filter settings, effective sample size and likelihood variance.
- MCMC convergence diagnostics.
- How the OccBin policy is evaluated inside the particle filter.
- Tauchen discretization versus continuous shocks in the DGP.
- Treatment of the Jacobian across the kink.
- Benchmark accuracy for γ well away from 1.
- Which variance defines the measurement-error fraction.

6. Please also correct the minor errors. The stated sd of ln Y should be about 2.3%, not 2.5%. The Euler-equation cross-reference and the 20th versus 23rd percentile slip should be fixed.

The revision path below lists concrete steps. Several are cheap computations with your existing code, notably a long-sample pseudo-true γ calculation and an ME grid down to near zero. These would turn the mechanism and practical-advice sections from conjecture into evidence. Where you prefer not to run an experiment, narrowing the corresponding claim is an acceptable alternative.

## Revision path

1. Narrow the abstract, introduction and conclusion to the studied environment. Remove the 'unique to occasionally binding constraints', 'bound to extend' and biased-binding-frequency claims, or support each with evidence.
2. Compute the pseudo-true γ, using the long-sample expected log-likelihood on a γ grid, as a function of the assumed ME fraction and of the solution method. Report filtered binding-regime frequencies under each filter.
3. Separate the kink channel from variance matching. Options are a kink-free or never-binding control with the same fixed-fraction ME, a particle-filter run that frees σ alone, or both.
4. Make the ME comparison symmetric. Add an ME-size grid including near-zero values, showing that the PF likelihood converges to the IF likelihood. Add a case where Ω is estimated in the zero-ME DGP. Add a DGP with true ME, summarized across Monte Carlo draws rather than in a single-sample figure.
5. Run the joint estimation of γ, ρ and σ across all replications, or state the A.3 sample-selection rule and present the result as illustrative only. Likewise justify the 'representative' Section 4.4 sample.
6. Report modal or MLE bias and Monte Carlo standard errors alongside posterior means. Show sensitivity to the 4.5 prior upper bound in the T=100 high-ME cells. Qualify the compounding claim as larger than additive in γ units for these same-signed errors, or replace it with a pseudo-true decomposition.
7. Replace the 40-versus-2 log-point flattening illustration with curvature at each likelihood peak or with credible-set widths.
8. Reframe the non-identification under the linear solution as a feature of always-binding linearization, and drop the general solution-quality-to-identification statement.
9. Document the computational pipeline:
   - particle-filter resampling rule, ESS and likelihood variance;
   - MCMC tuning, acceptance and convergence diagnostics;
   - OccBin evaluation inside the particle filter, including any tabulation or interpolation;
   - whether common random numbers are used across configurations;
   - continuous versus discrete shocks in the DGP;
   - Jacobian handling across the kink and treatment of non-invertible observations;
   - grid and Tauchen refinement checks at γ well above 1;
   - the exact variance that defines the ME fraction;
   - a code reference.
10. Fix the minor errors: sd(ln Y)≈2.3%, the Euler-equation cross-reference, and the 20th versus 23rd percentile.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The paper is a controlled Monte Carlo study with a clear design. The DGP is a globally solved consumption model with no measurement error. Solution error (VFI vs OccBin vs linear) and likelihood misspecification (inversion filter vs particle filter with 5% or 20% additive measurement error) are varied separately and jointly. The benchmark is validated internally: VFI with the inversion filter recovers γ (mean 0.99, 88% coverage at a 90% nominal level). The qualitative findings follow from the evidence. Fixed, misspecified measurement error shifts γ upward and flattens the likelihood. A small solution error can produce a bias of similar size. The combination is worse than either alone. The concerns are about calibration of claims and design completeness, not about invalidity. First, the exercise is narrow: one parameter, one observable, one calibration, and the other parameters held at truth. Second, the 'misspecification' is imposed at two arbitrary magnitudes, with no estimated-Ω case and no small-ME limit. Third, the 'compounding' claim uses an ad hoc additivity yardstick and is reported with a truncated-prior posterior mean and no Monte Carlo uncertainty. Fourth, the mechanism is argued verbally and the recommendations are untested. These items require extra experiments and rewording within the same paper, so I recommend RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper uses existing tools (VFI, OccBin, inversion filter, bootstrap particle filter, Kalman filter) in a controlled comparison. Its main methodological ingredient is using the inversion filter as an exact-likelihood benchmark, which the paper credits to prior work. No new estimator or diagnostic is proposed. |
| empirical | MEDIUM | The Monte Carlo evidence on the joint effects of solution error and measurement-error misspecification in a model with an occasionally binding constraint is a bounded new fact. It includes bias and coverage tables. Its scope is limited to one parameter and one calibration. |
| theoretical | NONE | There is no formal result. The mechanism is explained verbally and graphically. |
| policy | LOW | The paper offers practical guidance for applied DSGE estimation, namely to rebalance attention between solution and measurement-error assumptions. The guidance is qualitative, and the alternatives it lists are not evaluated. |

Insight: MEDIUM — The paper links parameter inference to the position of the kink in the decision rule. It explains why measurement error blurs regime identification, why this differs from the usual attenuation in linear regressions, and why small shifts in the kink require disproportionately large changes in γ. The intuition is useful but not verified with direct diagnostics.
Repair scope: 2 — The repairs fit the existing model and design. They are: a grid of measurement-error sizes including near-zero; a case where Ω is estimated; more parameters estimated jointly in the Monte Carlo; reporting of particle-filter and MCMC diagnostics and Monte Carlo standard errors; direct regime-frequency diagnostics; and narrower claims. This is substantial new computation but not a different paper.
Revision path: (1) Add a grid of assumed measurement-error sizes, including values near zero, to show that the PF likelihood converges to the IF likelihood, and add a case where Ω is estimated. (2) Report particle-filter likelihood noise, MCMC convergence diagnostics, the effect of the Uniform[0,4.5] prior truncation on posterior means and coverage, and Monte Carlo standard errors for bias and coverage. Use modes or medians alongside means. (3) Make the IF and PF comparison like-for-like, with matched initial conditions. (4) Replace the 'greater than the sum' yardstick with a transparent decomposition, and acknowledge sign dependence by including a case where the errors offset. (5) Measure the binding-constraint frequency and regime classification under each filter, to support the stated mechanism and the conclusion about biased binding frequencies. (6) Extend the Monte Carlo to joint estimation of γ, ρ, σ (and ideally m or β), not just a single sample, or narrow the generalizations. (7) Either test the recommended alternatives (small-ME PF, overdetermined PF, SMM) or present them as untested suggestions. (8) Rephrase the linear-solution non-identification result as a feature of this specific approximation.

### CS_Expert: OK

Verdict: RESUBMIT
The paper delivers a clean, mechanistically intuitive, partly credible numerical demonstration that fixed-fraction measurement error in a particle filter can badly distort γ inference in a simple OBC model, and that this can compound with OccBin's approximation error. The IF/VFI benchmark behaves as it should. Several load-bearing elements are under-documented or under-controlled. These are the claim that OBC specifically drive the effect (no control), the accuracy of the 'true likelihood', the arbitrary ME fractions, the additivity claim and the reproducibility of the inference pipeline. The linear-solution result (non-identification) is true by construction and is overinterpreted. Nothing shown invalidates the central finding, which is the direction and magnitude of bias under misspecified ME, but its scope and attribution need tightening and extra experiments. No fundamental redesign is needed.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The inversion filter (Fair–Taylor), its OccBin implementation (the authors' earlier work), the bootstrap particle filter and the Kalman filter are all existing tools. The contribution is a systematic crossing of solution and filter choices, with no new algorithm. |
| empirical | MEDIUM | The paper provides new Monte Carlo evidence on the joint effect of solution error and ME misspecification on likelihood shape, bias and credible-set coverage for an OBC model. It is bounded to one parameter in one stylized model, with other parameters fixed at truth. |
| theoretical | NONE | The paper has no formal result. The explanations are heuristic: the kink position and the effect of ME on skewness. |
| policy | LOW | The paper offers practical guidance for applied researchers: use little ME with many particles, prefer the inversion filter, or add shocks, with caveats. This is mostly a qualitative recommendation without quantified tradeoffs. |

Insight: MEDIUM — The kink-location mechanism explains why ME misspecification biases γ upward, the opposite of the usual attenuation intuition. It also gives an account of why shifts in the kink need disproportionate increases in γ. The point that the econometrician's ME is ignored by agents is useful framing. The mechanism remains verbal and untested against a control without the kink.
Repair scope: 2 — The core design is sound. Repair requires added experiments within the existing model: a no-kink control, ME-variance estimation, grid-refinement checks of the benchmark likelihood, a multi-parameter Monte Carlo, and full documentation of the inference computation. It also requires narrowing the generality claims.
Revision path: (1) Add a control with the same experiment in a model where the constraint never binds, or in a smooth nonlinear model, to substantiate that the bias magnification is specific to the kink. (2) Report experiments in which the ME variance is estimated (the DGP has none) and in which other parameters are also estimated, over all 100 samples. (3) Validate the benchmark likelihood by grid, interpolation and Tauchen-node refinement, and explain Jacobian computation across the kink, inversion failures and initial-state treatment for IF versus PF. (4) Fully document the ME definition (whether it varies with γ), PF settings (resampling, ESS, likelihood noise), MCMC diagnostics and prior-truncation effects, and provide code. (5) Reframe the first-order comparison and the additivity claim, and temper claims of generality.

### Theorist: OK

Verdict: RESUBMIT
The Monte Carlo itself looks sound and the main empirical pattern is credible: fixed-variance measurement error biases γ upward and ruins coverage even with a near-exact solution, and a cruder solution compounds this. The damage lies in the interpretation and the breadth of the claims. The mechanism is argued only heuristically. The superadditivity claim is measured against an additive benchmark that is not natural for a nonlinear estimator. The 'unique to occasionally binding constraints' and regime-misclassification claims have no control model or diagnostics. The practical advice is derived entirely from a DGP with zero measurement error. The paper does not show that estimating the measurement-error variance resolves the problem, and the measurement-error-in-DGP case appears only in one single-sample figure. These are fixable through added simulations and narrower claims, and the central finding survives, so a resubmission is warranted.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper uses existing tools: inversion filter (Fair–Taylor), bootstrap particle filter, OccBin, VFI and Kalman filter. The contribution is a combination and comparison design, not a new method. |
| empirical | MEDIUM | The Monte Carlo evidence on bias, flattening and coverage across solution and filter combinations in an occasionally-binding-constraint model is a bounded but concrete new set of facts. It is restricted to one model, one parameter and one calibration. |
| theoretical | LOW | There are no propositions or derivations. The kink-location argument for why measurement error and omitted precautionary motives bias γ is heuristic and rests on a one-dimensional slice of the policy function. |
| policy | ABSTAIN | The paper has no economic policy content. Its recommendations concern estimation practice, which is covered under the methodological and empirical domains. |

Insight: MEDIUM — The kinked consumption function gives a plausible, intuitive channel through which measurement error and solution error both distort the inferred position of the kink. The contrast with the standard attenuation intuition from linear regression is useful. The factorial presentation separates error sources clearly. The explanation is not developed or tested, however: there are no regime-classification diagnostics or pseudo-true values, and the interaction story is conjectural.
Repair scope: 2 — The core results stand within the existing framework. Strengthening the paper requires added simulations in the same model: a Monte Carlo with measurement error in the DGP, joint estimation of the measurement-error variance, a sensitivity analysis over calibration, and a diagnostic of regime classification. It also requires a recalibration of the generality and uniqueness claims. This is substantial work but not a different paper.
Revision path: (1) Narrow the headline and concluding claims to the studied environment, and drop or support the claims that the problem is 'unique to' occasionally binding constraints and that results are 'bound to extend'. (2) Add a Monte Carlo with positive measurement error in the DGP, covering both the particle filter with correct, over- and under-sized fixed error and the inversion filter. Also estimate the measurement-error variance jointly in the zero-ME DGP, so that the practice-relevant comparison is symmetric. (3) Show the mechanism: report pseudo-true γ as a function of the assumed ME fraction and of solution error. Show filtered regime-classification accuracy or implied binding frequencies, and a control model without a kink. (4) Reformulate the 'interaction' claim using pseudo-true values, check sensitivity to the 4.5 prior bound, and state which baseline is used. (5) Clarify DGP and filter consistency: the Tauchen discretization against a continuous-normal likelihood, the initialization asymmetry between IF and PF, and which variance defines the ME fraction. (6) Add sensitivity to m, ρ, σ, β, and move the multi-parameter results into a Monte Carlo. (7) Fix the small errors: the Euler-equation cross-reference and the stated standard deviation of ln Y.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The core Monte Carlo is credible. The benchmark centres on γ=1 with about 88% coverage. The PF-ME5 bias is identical at T=100 and T=500, which indicates a pseudo-true shift from misspecified measurement error, not a numerical or initialization artefact. The debate reinforced this. The initialization asymmetry is minor given ρ=0.9. The prior-truncation concern applies mainly to T=100 high-ME cells. The ME5 superadditivity in Table 1 (0.91 joint versus 0.57 summed at T=100) is not driven by truncation. What remains is overreach and untested interpretation. The paper generalizes from one model with one estimated parameter. It asserts uniqueness to occasionally binding constraints and a regime-misclassification channel without a control or diagnostic. A variance-matching channel is not excluded, because σ and ρ are pinned at truth. The practical comparison is asymmetric because the DGP has Ω=0 and no estimated-Ω case is run. The single selected A.3 sample appears atypical (mode 3.96 versus a Table 1 upper bound of 3.38). These are fixable with additional experiments and narrower claims, so RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper assembles existing tools in a factorial comparison: VFI, OccBin, linearization, inversion filter, bootstrap particle filter and Kalman filter. Using the inversion filter as an exact-likelihood benchmark is credited to prior work. No new estimator, diagnostic or inference procedure is proposed. |
| empirical | MEDIUM | The Monte Carlo shows bias, likelihood flattening and a collapse in credible-set coverage in an occasionally-binding-constraint model with a near-exact benchmark. The ME5 interaction with OccBin error is a concrete, bounded new fact. The main bias results are T-invariant (1.28 at T=100 and T=500), which makes them credible as pseudo-true shifts. Scope is limited to one parameter, one calibration and one observable. |
| theoretical | NONE | There is no formal result. The kink-location and skewness mechanism is verbal and graphical, based on a one-dimensional policy slice. No pseudo-true parameter is derived. |
| policy | LOW | The practical advice is to rebalance attention between solution and measurement-error assumptions and to consider four options. It is qualitative, and none of the options is evaluated. In particular, the symmetric case of estimating Ω is never run. |

Insight: MEDIUM — The kink-location story explains why spurious measurement error pushes γ up, unlike regression attenuation. It also explains why leftward kink shifts need disproportionate increases in γ, which accounts for the compounding with OccBin error. The factorial layout separates the error sources clearly. The mechanism is not tested, and a variance-matching alternative is not excluded.
Repair scope: 2 — The qualitative finding stands in the current design. Repair requires additional computation within the same model and data-generating setup: an ME-size grid including near-zero, an estimated-Ω case, a multi-parameter Monte Carlo, a no-kink control, a pseudo-true γ or regime-probability diagnostic, and PF/MCMC diagnostics. It also requires narrowing the generality and uniqueness claims. This is substantial work but not a different paper.
Revision path: (1) Narrow the abstract and conclusion to the studied environment. Drop or support 'unique to occasionally binding constraints', 'bound to extend', and the biased-binding-frequency claim. (2) Add an ME-size grid including near-zero values, showing that the PF likelihood converges to the IF likelihood. Add a case in which Ω is estimated in the zero-ME DGP, and a case with ME in the DGP summarized across Monte Carlo draws. (3) Compute the pseudo-true γ as a function of the ME fraction and solution error, or filtered regime probabilities. Add a kink-free or never-binding control, and a run that frees σ, to separate the kink channel from the variance-mismatch channel. (4) Report modal or MLE bias alongside posterior means. Add a prior-sensitivity check on the 4.5 upper bound for the T=100 high-ME cells, plus Monte Carlo standard errors. (5) State the PF settings (resampling rule, ESS, likelihood variance, MCMC acceptance and convergence) and how the OccBin policy was evaluated inside the PF. (6) Run the joint estimation of γ, ρ and σ over all replications, or state the selection rule for the single A.3 sample and treat it as illustrative. (7) Reframe the linear-solution non-identification as a feature of an always-binding approximation, not a point on a solution-quality continuum. (8) Fix the small numerical and equation-reference errors.

### CS_Expert: OK

Verdict: RESUBMIT
The Monte Carlo is well structured, and the central empirical pattern is credible. Fixed-fraction ME in the PF yields a persistent upward γ bias that does not decline with T, since the PF-ME5 mean is 1.28 at both T=100 and T=500. It also collapses coverage and compounds with OccBin solution error. After debate, the initialization asymmetry between IF and PF looks minor. The 50-period start with ρ=0.9 leaves about 0.5% of the initial deviation, and the bias does not decay with T. The remaining computational concerns are mostly reproducibility and attribution gaps. These are missing PF noise and MCMC diagnostics, undocumented OccBin-in-PF evaluation at N=2M, benchmark accuracy only checked at γ=1, and posterior-mean summaries under a bounded prior. They limit the quantitative claims, especially in high-ME cells near the prior boundary, but are unlikely to reverse the direction of the result. The more consequential problems are interpretive. The OBC-specific and 'unique' attribution, the regime-misclassification channel and the variance-mismatch alternative are untested, because σ and ρ are pinned at truth and no kink-free control exists. The 'as pernicious as solution error' comparison rests on two arbitrary ME fractions in a zero-ME DGP with no estimated Ω. The single-sample robustness checks appear atypical: the 3.96 mode exceeds the Table 1 average upper bound of 3.38 for the same cell, and no selection rule is given. These can be repaired with added experiments and narrower claims in the same paper, so RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper builds on existing tools: VFI, OccBin, the Fair–Taylor inversion filter, the bootstrap particle filter and the Kalman filter. Its design contribution is to use the exactly determined inversion filter as a true-likelihood benchmark and cross it with solution and filter choices. No new estimator, diagnostic or algorithm is proposed. The factorial design is useful, but the paper credits the components to prior work. |
| empirical | MEDIUM | The Monte Carlo gives a bounded set of new facts for an occasionally binding constraint model. Fixed-fraction measurement error in the PF produces a sample-size-invariant upward bias in γ and collapses coverage. A modest OccBin solution error shifts the likelihood in the same direction. The two errors reinforce each other. The scope is one model, one estimated parameter and one calibration. The Monte Carlo SEs, prior-truncation effects and the representativeness of the single-sample figures are not documented, so magnitudes are less firm than the qualitative pattern. |
| theoretical | LOW | There is no formal result. The kink-location argument, in which assumed-but-absent ME is read as skewness and so pushes γ up, is a heuristic explanation. It is the mirror image of the case where unmodeled ME biases γ down. It is a useful conjecture, but it rests on a one-dimensional policy slice. No pseudo-true calculation or regime diagnostic supports it, and the variance-mismatch alternative is not excluded. |
| policy | LOW | The guidance for applied DSGE estimation is to rebalance effort between solution accuracy and the measurement-error assumption. It lists four practical options. It is qualitative, and none of the alternatives is evaluated. The comparison underlying it is asymmetric because the DGP has zero ME and Ω is never estimated. |

Insight: MEDIUM — The factorial layout separates solution error from likelihood misspecification cleanly. The kink-location account explains why bias is upward, contrary to regression-attenuation intuition. It also explains why the two error sources push in the same direction and compound through a nonlinear γ-to-kink mapping. The framing that the econometrician's ME is disregarded by agents is useful. The explanation is not tested against alternatives such as variance matching, which a σ-fixed design makes live. The flatness illustration is confounded with the peak shift. The non-identification result for the linear case holds by construction and is overread as evidence on solution quality.
Repair scope: 2 — The design and the headline qualitative finding survive. Repair needs substantial new computation within the existing model and code. This includes an ME-size grid with a near-zero limit, an estimated-Ω case, and a no-kink control or pseudo-true γ calculation. It also includes a multi-parameter Monte Carlo and PF/MCMC diagnostics, modal bias alongside means, and prior-sensitivity checks. Benchmark grid-refinement checks away from γ=1 and documentation of the OccBin-PF evaluation are also needed, together with narrower wording on generality and uniqueness. None of this requires a different paper.
Revision path: (1) Narrow the generality, 'unique to OBC' and 'bound to extend' claims, and recast the regime-misclassification mechanism as a conjecture unless it is tested. (2) Test the mechanism by computing pseudo-true γ as a function of the ME fraction and of solution error. Add a kink-free or never-binding control with the same ME, and free σ alone to separate variance-matching from kink-location channels. Report filtered binding-regime frequencies. (3) Add a grid of ME sizes including near-zero, to show PF→IF convergence. Add a case where Ω is estimated in the zero-ME DGP, and a symmetric case with ME in the DGP summarized across Monte Carlo draws. (4) Report PF log-likelihood variance, ESS and resampling rule, and MCMC acceptance and convergence diagnostics. State how the OccBin policy is evaluated inside the PF at N=2,000,000, including any tabulation or interpolation and whether common random numbers are used. Give runtime and code. (5) Report modal or MLE bias and Monte Carlo SEs alongside posterior means. Show sensitivity to the Uniform[0,4.5] bound, and restrict compounding claims to cells away from the boundary. Replace the additivity yardstick with a transparent decomposition, ideally in pseudo-true terms. (6) Validate the benchmark likelihood by grid, Tauchen-node and interpolation refinement at γ values well above 1, and document Jacobian handling across the kink, non-invertible observations, and the discrete versus continuous shock mapping. State which variance defines the ME fraction. (7) Extend the joint-estimation check from one unexplained sample to all 100 draws, or state the selection rule and narrow the claims. (8) Reframe the linear-solution result as a feature of that specific approximation, and fix the small errors (the stated sd of ln Y, the equation cross-reference, and the 20th versus 23rd percentile).

### Theorist: OK

Verdict: RESUBMIT
The Monte Carlo is well designed and the empirical pattern is credible. Fixed-variance ME absent from the DGP biases γ upward, the bias is stable in T (1.28 at both T=100 and T=500, indicating a pseudo-true shift), coverage collapses, and OccBin error adds to it. The debate settled that the IF/PF initialization asymmetry is minor (0.9^50 ≈ 0.005, T-invariant bias), and that the tested bias findings do not depend on the 'unique to OBC' sentence. What remains is interpretation and scope. The kink mechanism is unverified: with σ and ρ pinned at truth, fixed-variance ME inflates the model-implied variance of consumption, and a variance-matching shift in γ could arise in a smooth model, which A.3 is consistent with but does not isolate. The 'compounding' claim uses an additivity yardstick that is not a natural null for a nonlinear estimator, and its largest cells are affected by the 4.5 prior bound. The practical advice rests on a zero-ME DGP with two arbitrary ME fractions and no estimated-Ω comparison. The single-sample checks (A.3, Section 4.4) look unrepresentative. Novelty is bounded (a systematic crossing of existing tools), but the cautionary evidence is useful. The fixes are additional experiments and recalibration of claims within the same paper, so RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper crosses existing solution methods (VFI, OccBin, first-order perturbation) with existing likelihood tools (inversion filter, bootstrap particle filter, Kalman filter). It proposes no new estimator or diagnostic. Using the inversion filter as an exact-likelihood benchmark is credited to prior work. |
| empirical | MEDIUM | The controlled Monte Carlo documents a bounded new fact for an occasionally-binding-constraint model. Fixed-fraction measurement error that is absent from the DGP biases γ upward by roughly as much as the OccBin solution error does, and the two combined are larger still. The bias does not vanish as T rises from 100 to 500, and credible-set coverage collapses. The scope is one model, one calibration and one estimated parameter. |
| theoretical | LOW | There are no propositions or derivations. The kink-location and skewness story is a plausible, intuitive account that contrasts with attenuation in linear regression. It is heuristic, rests on a one-dimensional policy slice, and does not rule out a variance-matching alternative. |
| policy | LOW | The guidance for applied DSGE estimation is to rebalance attention between solution accuracy and measurement-error assumptions, plus four listed options. It is qualitative. The alternatives are not evaluated, and the practical comparison rests on a zero-ME DGP. |

Insight: MEDIUM — The kinked policy function offers a clear channel for how both solution error and spurious measurement error move the inferred kink, and why joint shifts need disproportionately large γ changes. The factorial presentation separates the error sources cleanly. The mechanism is untested against a variance-matching alternative or a no-kink control, so the illumination is useful but bounded.
Repair scope: 2 — The core Monte Carlo is credible. Strengthening it requires added experiments in the same model: a grid of ME sizes including near-zero, estimated Ω, pseudo-true γ calculations, a no-kink control, joint estimation across all draws, and PF/MCMC diagnostics. It also requires narrowing the generality and uniqueness claims. This is substantial work but not a different paper.
Revision path: (1) Narrow the abstract and conclusion to the studied environment. Drop or support 'unique to occasionally binding constraints', 'bound to extend', and the claim about biased binding frequencies. (2) Compute pseudo-true γ (long-sample expected log-likelihood) as a function of the assumed ME fraction and of solution error. Include near-zero ME to show convergence to the IF likelihood. (3) Separate the kink channel from variance-matching: run a kink-free or never-binding control with the same ME fraction, and run PF with σ freed. Report filtered regime probabilities or binding frequencies. (4) Add a symmetric comparison: estimate Ω in the zero-ME DGP, include a DGP with true ME, and put the latter in the Monte Carlo summary rather than a single-sample figure. (5) Report modal or MLE bias and prior-sensitivity alongside posterior means. Replace the additivity yardstick with a pseudo-true or counterfactual decomposition, state the sign dependence, and add Monte Carlo standard errors. (6) Replace the 40-versus-2 log-point flattening illustration with curvature or credible-set width. (7) Document benchmark exactness (Tauchen versus continuous shocks, the ME variance definition, the Jacobian across the kink, and the IF versus PF initialization) and PF/MCMC settings. (8) Reframe the linear-solution non-identification as a feature of the always-binding approximation. (9) Fix the 2.5% versus 2.3% sd of ln Y, the Euler equation cross-reference, and the 20th versus 23rd percentile.

## Current issue record

### I000001 / version 1

Originator: Econometrician; stance: MAINTAIN
The stated conclusions about models with occasionally binding constraints are generalized from a narrow experiment. The design has one estimated parameter (γ, with all others fixed at truth), one observable (consumption), one calibration (γ=1, m=1, ρ=0.9, σ=0.01, R=1.05, β=0.945), and a single exactly-determined shock structure. The only joint-estimation check is a single sample (Appendix A.3) in which the bias in γ falls from a mode of 3.96 to 1.59 when ρ and σ are also estimated, showing that the headline magnitudes depend on the fixed-parameter design. The conclusion claims that fixed-fraction measurement error 'is likely to result in biased estimates of the frequency at which the constraints bind,' but the binding frequency, or the regime classification, is never computed or reported under any filter.
The experiment estimates one parameter in one calibrated model, yet the paper speaks about occasionally binding constraint models in general. It also asserts an effect on how often the constraint binds, without ever measuring it.
Severity: 5.3; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000002 / version 1

Originator: Econometrician; stance: MAINTAIN
The measurement-error misspecification is imposed at two arbitrary levels (5% and 20% of consumption variance), with no sensitivity to magnitude, no near-zero case showing convergence to the exact IF likelihood, and no case where Ω is estimated. The abstract and introduction note that when Ω is estimated the PF is unbiased conditional on the model. The abstract's discussion of the 'treatment of measurement error' and the claim that the measurement-error assumption 'can be just as pernicious as an inaccurate model solution' therefore depend on the chosen magnitudes. The comparison between PF-ME5 (bias ~0.28) and OccBin-IF (bias ~0.29) is a coincidence of two arbitrary choices. Claims that bias 'grows with the size of the assumed measurement error' rest on only two non-zero points. The paper does not show how an estimated Ω would behave in a DGP with true Ω=0, which is the relevant practical alternative.
The paper's key comparison depends on two hand-picked measurement-error sizes. It never shows what happens with tiny error or when the error size is estimated, so 'as damaging as a bad solution' is shown only for chosen numbers.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000003 / version 2

Originator: Econometrician; stance: NARROW
The 'greater than the sum' claim measures additivity in levels of γ, while the paper itself says the kink location depends nonlinearly on γ. Superadditivity in levels therefore need not indicate a structural interaction. The pattern is supported by Table 1 at ME5 (T=100: joint bias 0.91 versus 0.28 plus 0.29), where prior truncation is not binding, so the qualitative finding is robust. The claim is also sign-specific, since both errors push γ upward and no offsetting combination is studied. The single-sample illustration (0.61 versus 0.55) is close to additive, and no Monte Carlo standard errors are given for the cell differences. The claim should be worded as 'larger than additive in γ units for these same-signed errors' and supported with standard errors.
The finding that the two errors make each other worse is credible at the 5% error level. But 'worse than adding them up' depends on how risk aversion is scaled and on both errors pushing the same way, so the wording should be softened.
Severity: 3.3; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000004 / version 2

Originator: Econometrician; stance: MAINTAIN
The attribution of the PF-versus-IF gap to measurement-error misspecification is not separated from particle-filter simulation noise and sampler performance. The paper reports no PF log-likelihood variance, effective sample size or resampling schedule. It also reports no check that the PF likelihood converges to the IF likelihood as the assumed ME shrinks toward zero, and no MCMC convergence diagnostics for 20,000-draw chains (10,000 burn-in) run on a noisy simulated likelihood. N=2,000,000 particles probably keeps noise small, and the T-invariant PF-ME5 bias (1.28 at T=100 and T=500) supports a pseudo-true misspecification interpretation. But the coverage statistics in Table 1 and the claim that the gap is due to ME misspecification are not fully established without these checks. The initialization difference between the IF (true states) and the PF (50-period simulation) is a minor documentation point and is unlikely to matter, since 0.9^50 is about 0.005.
The particle method is noisy and was run inside a sampler, but the paper does not show how noisy or whether the sampler converged. It also does not show that the particle results approach the exact results when the assumed error is tiny. The remaining starting-point difference between the two methods is probably unimportant.
Severity: 3.5; confidence: 4.5
Late: False; later valid response opportunities: 2

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The mechanism, that measurement error blurs regime identification and the kink location drives the estimates of γ, is supported only by a verbal argument and Figure 4. Figure 4 plots consumption against income at a fixed debt level, but the model has debt as a second state, and the likelihood depends on the whole state path. The paper does not compute direct diagnostics such as filtered binding-regime probabilities, the implied shock distribution (skewness), or profile or counterfactual likelihoods that hold the kink position fixed. The 'mirror image' argument for Figure 5 is also shown only through likelihood contours for a single sample, not across Monte Carlo draws.
The explanation for why the bias goes upward sounds plausible but is never directly checked with the quantities it appeals to, such as how often the filter thinks the constraint binds.
Severity: 3.8; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The linear-solution result (γ not identified with the Kalman filter, Figure 6) is a by-construction implication of an approximation that imposes a permanently binding constraint. Under it, the consumption function is independent of γ at the constraint. It therefore says little about linearization in general, and the broader remark that 'as the quality of the solution deteriorates, some parameters become more difficult to identify' rests on this single degenerate case. The linear case also does not appear in Table 1.
The linearized model cannot identify γ because the approximation removes γ entirely, which is a special feature of this approximation and not evidence about how solution quality affects identification generally.
Severity: 3.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000007 / version 2

Originator: CS_Expert; stance: MAINTAIN
The paper attributes the upward bias in γ and its magnification to the occasionally binding constraint (kink), and calls misattribution of measurement error 'a challenge unique to models with occasionally binding constraints'. The Monte Carlo documents bias, flattening and coverage loss in this model, but it does not test the OBC-specific attribution. There is no kink-free or never-binding control with the same fixed-fraction ME in the PF. There are no filtered regime-probability or pseudo-true γ diagnostics. A competing channel is not excluded: with σ and ρ fixed at truth, fixed-variance ME inflates model-implied consumption variance, and a higher γ (which flattens the slack-region consumption function) could reduce that variance in a smooth model too. The 'unique' claim and the kink/regime-misclassification mechanism should be presented as conjecture, or supported with a control.
The bias is real in this model, but the paper claims it is caused by, and specific to, the borrowing constraint's kink without running the same test without a kink. Other explanations are not ruled out.
Severity: 4.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000008 / version 1

Originator: CS_Expert; stance: MAINTAIN
The headline that assumed ME can be 'just as pernicious as an inaccurate model solution' rests on two arbitrary ME fractions (5% and 20% of consumption variance) imposed on a DGP with zero ME. The bias is then mostly by construction and scales with the chosen fraction: ME5 gives bias comparable to OccBin, ME20 far larger. There is no experiment in which Ω is estimated jointly (the practice the introduction says delivers an unbiased likelihood when ME is in the DGP), so the bias is not shown for a researcher who estimates ME. All structural parameters except γ are fixed at truth in the main experiments. The joint-estimation robustness check (A.3) uses a single sample and still shows noticeable bias, but its relevance to the general claim is limited. The definition of ME as a fraction of 'the variance of consumption in the model' is not specified: model-implied at each γ, at true γ, or sample variance. If it varies with γ along the likelihood profile, that adds a γ-dependent term to the likelihood and confounds the results.
The measurement error in the filter is assumed rather than estimated, and only two sizes are tried, so the bias partly reflects those choices. The comparison with solution error depends on them.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: CS_Expert; stance: MAINTAIN
The 'true likelihood' (VFI plus inversion filter) is documented only through Euler residuals. Implementation details that determine whether it is exact for the simulated data are not given. (a) The VFI uses a 15-node Tauchen chain truncated at ±3 standard deviations, but the DGP shocks and the likelihood assume continuous normal innovations, and the paper does not say how the data are simulated from the discretized solution. (b) The Jacobian is computed by finite difference on an interpolated policy function with a kink, with step size and kink handling unspecified. (c) Invertibility is shown only for B_{t-1}=1 (Figure 1), and the handling of observations outside the attainable consumption range is not described, which matters especially for OccBin applied to VFI-generated data. The IF/PF initialization difference is a minor documentation point and is not part of this concern.
The reference calculation is checked mainly by one accuracy measure. How it handles discrete versus continuous shocks, the kink in the derivative, and data points it cannot match is not explained, so a small part of the measured bias could come from the numerical setup.
Severity: 3.8; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000010 / version 2

Originator: CS_Expert; stance: MAINTAIN
The inference pipeline is not documented well enough to reproduce or to separate numerical from misspecification effects. With N=2,000,000 particles, T up to 500, 20,000 random-walk Metropolis draws and 100 samples per cell, the workload is large but feasible, provided policy functions are tabulated and interpolated and the computation is parallelized. The paper does not say whether this was done, or whether the OccBin policy (defined via a shooting algorithm) was tabulated on a grid for the PF. If so, interpolation error enters the OccBin-PF cells and is not separated from 'solution error'. The paper also gives no resampling rule, ESS, PF log-likelihood variance, proposal tuning, acceptance rates or convergence diagnostics, and no common random numbers across configurations. Code or software is not referenced. Prior truncation at 4.5 is treated in I000020.
The paper does not explain how the very heavy particle-filter and sampling runs were done or checked, or how the OccBin results were computed inside the particle filter. Readers cannot reproduce them or tell numerical effects from the effect of the assumed error.
Severity: 3.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000011 / version 1

Originator: CS_Expert; stance: MAINTAIN
The first-order perturbation case is treated as a solution-accuracy comparison ('the less accurate a solution method is, the harder it gets to retrieve the parameter values'). The result is non-identification of γ because the linearization imposes always-binding constraints, under which the consumption function is C_t=(1+m)Y_t−R m Y_{t−1}, independent of γ. The flat likelihood follows algebraically from the specification, and the Euler errors up to $1 per $10 reflect a model that deletes the slack regime, not a generic linearization error. This case carries little information on how graded approximation error affects identification, and the text overgeneralizes from it. The Kalman-filter likelihood is therefore not an informative member of the solution-accuracy ordering.
The linear method ignores the whole slack-constraint part of the model, so it cannot reveal risk aversion by construction. That is a modelling choice, not evidence that less accurate solutions generally weaken identification.
Severity: 4.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: CS_Expert; stance: MAINTAIN
The claim that biases 'compound' (the joint bias exceeds the sum of individual biases) is measured in levels of γ. The authors themselves argue that the kink location depends nonlinearly on γ, so superadditivity in γ units is not parameterization-invariant and partly reflects the nonlinear mapping between γ and the kink position. The headline numerical illustration (1.34, 1.21, 1.61) comes from a single sample, where the excess over additivity is modest (0.61 vs 0.55). Table 1 posterior means support the pattern more strongly but are affected by prior truncation at 4.5. The wording 'greater than the sum' should be qualified.
The 'errors compound' finding may partly come from how risk aversion is scaled, and the single-sample example shows only a small excess over simple addition.
Severity: 3.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000013 / version 1

Originator: Theorist; stance: MAINTAIN
The conclusions generalize well beyond the evidence. The evidence is one 1-state, 1-shock consumption model with a single calibration (γ=1, m=1, ρ=0.9, σ=0.01, R=1.05, β=0.945). Only γ is estimated in the main experiments, with all other parameters fixed at truth, and 100 replications. The conclusion asserts that 'some of the results ... are bound to extend to other models', that misattributing measurement error to inference on whether constraints bind is 'a challenge unique to models with occasionally binding constraints', and that fixed-fraction measurement error will bias estimates of the frequency at which constraints bind. No control model without the kink, no regime-frequency estimates and no calibration sensitivity (binding frequency, shock size) are reported. The multi-parameter robustness exercise (Appendix A.3) uses one sample.
The paper shows a problem in one carefully chosen example but writes as if it applies to a whole class of models, and it never directly checks the mechanism it names (misreading whether the constraint binds).
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Theorist; stance: MAINTAIN
The comparison and its practical advice are asymmetric. The DGP has zero measurement error (Ω=0), so the inversion filter is the correctly specified likelihood by construction, and any positive fixed-variance error in the particle filter is misspecification. The paper itself notes that if measurement error is in the DGP and its variance is estimated, the particle filter is correct. Estimating Ω in the zero-ME DGP, which is what applied researchers who care about misspecification would do, is not reported. The case where the DGP does contain measurement error appears only in Figure 5, a single-sample likelihood plot. It is not part of the Monte Carlo summary in Table 1. The reading that the measurement error assumption is 'just as pernicious as an inaccurate model solution' and the advice to rebalance effort toward estimation therefore depends on an arbitrarily chosen ME size (5–20%), compared with a particular OccBin error. The paper offers no calibrated assessment of how large real measurement error is, nor of what happens to the inversion-filter alternative when real measurement error is present.
The test is rigged in one direction: the world is set up with no measurement error, so any measurement error added to the filter looks bad. The paper does not show how the competing recommendations fare when measurement error is actually present, or when its size is estimated.
Severity: 5.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Theorist; stance: MAINTAIN
The explanation of the sign and size of the biases is heuristic and not shown to hold. It relies on Figure 4, a slice of the policy function at debt fixed at 1, although the policy function is two-dimensional in (B_{t-1}, Y_t) and the debt state evolves with the history. It also asserts that measurement error 'dampens skewness' so that the econometrician infers a larger γ in the mirror case. The text on kink position is hard to follow: lower γ moves the kink right, OccBin moves the kink right, and 'additional shifts to the left ... require disproportionately larger increases in γ'. No computation is provided of the pseudo-true value γ* (the Kullback–Leibler minimizer) as a function of the ME fraction or of solution error. Nor is there a diagnostic such as filtered binding-regime frequencies or the estimated shock distribution under each specification. Such a computation would show whether the T-invariant biases in Table 1 (e.g., 1.28 at both T=100 and T=500) are pseudo-true values and whether the mechanism is the one claimed.
The paper offers a plausible story for why the estimates are pushed upward, but it never directly tests the story. The picture it uses leaves out how debt changes over time.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: Theorist; stance: MAINTAIN
The headline claim that the combined bias 'is greater than the sum of the biases for each error in isolation' is not cleanly supported as an interaction. Additivity of biases is not a natural null for a nonlinear estimator whose bias is a convex function of each error source, so superadditivity can arise without interaction. In the single illustrative sample the numbers are close to additive (1.34−1 + 1.21−1 = 0.55 vs 0.61 combined). The evidence for superadditivity comes from Table 1 (e.g., T=100: 0.28 and 0.29 individually, 0.91 combined), where the averages are posterior-based and the uniform prior is truncated at 4.5, which affects the ME20 cases (e.g., OccBin PF ME20 upper bound 4.21, mean 3.37). Table 1 also reports a single mean across samples and does not decompose Monte Carlo variability.
The paper says the two errors make each other worse, but the comparison it uses (adding up separate biases) would also show 'more than the sum' if each bias simply grows faster than proportionally. The cap on the parameter range also distorts the largest cases.
Severity: 4.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000017 / version 2

Originator: Theorist; stance: MAINTAIN
The paper under-documents several details needed to confirm that the VFI plus inversion-filter 'true likelihood' is exact for the simulated data. (i) The VFI solution discretizes ln Y with a 15-node Tauchen chain truncated at three standard deviations, while the likelihood assumes continuous normal innovations. The paper does not state whether the DGP draws continuous shocks and interpolates the policy function or draws from the discrete chain, and so whether the inversion likelihood is exact. (ii) The measurement-error variance is 'a fixed fraction of the variance of the observed variables', without saying which variance (model-implied, sample, or true-γ) is used. (iii) The Jacobian is computed by finite differences on an interpolated policy function with a kink, with details unspecified. The initialization asymmetry between the IF (true states) and the PF (50-period simulation) is a minor documentation point. It is unlikely to matter, since 0.9^50 is about 0.005 and the PF-ME5 bias is identical at T=100 and T=500. The 88% coverage at nominal 90% shows the benchmark is approximately well-calibrated at γ=1, but not that it is exact.
Some details of how the reference calculation matches the simulated data are not spelled out: how shocks are drawn, which variance the measurement error is a fraction of, and how the slope is computed across the kink. The benchmark looks adequate, but the paper does not show it is exact. The different starting points of the two filters are probably unimportant.
Severity: 3.0; confidence: 3.5
Late: True; later valid response opportunities: 0

### I000018 / version 1

Originator: Theorist; stance: MAINTAIN
The claim that 'as the quality of the solution deteriorates, some parameters become more difficult to identify' rests entirely on the first-order perturbation case. That case is not an approximation error of the same model: it solves a different model in which the constraint always binds. Its non-identification of γ follows analytically from linearizing at the constraint. It is shown in a single-sample likelihood (Figure 6), is not included in Table 1, and the OccBin case shows no flattening. Describing it as the end of a continuum of solution quality overstates what the experiments show.
The linear solution cannot identify γ because it throws away the constraint. That is a model-misspecification result and does not show that worse numerical accuracy generally makes parameters harder to identify.
Severity: 3.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: Theorist; stance: MAINTAIN
Small inconsistencies. The standard deviation of ln Y implied by ρ=0.9 and σ=0.01 is 0.01/√(1−0.81) ≈ 2.3%, not the stated 2.5%. The appendix says the Euler equation is 'Equation (10)', but the Euler equation is (9). Section 4.1 describes the credible-set procedure for the Table without stating that the 'mean' is a posterior mean averaged over samples. The text cites a 20th percentile where Table 1 reports 23.
Some numbers and equation references in the text do not match the model or the table.
Severity: 1.0; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000020 / version 2

Originator: Econometrician; stance: NARROW
Table 1 reports 'bias' as the average posterior mean under a Uniform[0,4.5] prior. For the T=100 high-error cells (VFI/PF ME20 credible set about 1.53 to 3.68; OccBin/PF ME20 about 2.03 to 4.21), the posterior is wide and partly shaped by the prior and its upper bound. In these cells the reported means are not clean measures of the likelihood-peak bias, and compounding arithmetic using them is distorted. At T=500, and for ME5, the posteriors are concentrated away from the bound, so the direction of bias and the coverage loss are robust. No modal or MLE bias table, no prior-sensitivity check (for example a wider upper bound) and no Monte Carlo standard errors are reported. Modes appear only in Figure A.2.
In the largest-error, shortest-sample cases the 'average estimate' is partly shaped by the allowed range of 0 to 4.5. This does not affect the main conclusion that the estimates are biased upward and poorly covered, but it does affect the exact size in those cells.
Severity: 3.0; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000021 / version 1

Originator: CS_Expert; stance: MAINTAIN
The 'true likelihood' (VFI plus inversion filter) is validated for numerical accuracy only at the calibrated γ=1 (Euler errors in Section 3.3 and Figure A.1). Every likelihood and posterior in the paper is evaluated over γ in [0, 4.5], and in Appendix A.3 also over ρ and σ. The VFI uses a fixed debt grid of 200 nodes on [0.75, 1.08] times the steady state, plus a 15-node Tauchen chain truncated at three standard deviations. Larger γ strengthens precautionary saving and shifts the ergodic debt distribution, so the fixed debt bounds may be hit. Very small γ, and ρ near 1, strain the grid and the Tauchen approximation. The paper reports no Euler errors, ergodic-support checks, or likelihood convergence under grid refinement for γ away from 1. Key quantitative claims depend on the likelihood far from γ=1. One example is the 40 log-point decline of the true likelihood at γ=3 versus 2 log points for PF ME20. Another is the compression of ME20 results near the prior bound of 4.5, with upper bounds of 3.68–4.21. Numerical truncation of the benchmark at large γ could therefore enter the measured flattening and the bias attribution.
The reference calculation is shown to be accurate only for the true risk-aversion value. The paper's plots and estimates rely on its behavior at much larger values, where the numerical grid may not be adequate, and this is never checked.
Severity: 4.0; confidence: 4.0
Late: False; later valid response opportunities: 2

### I000022 / version 1

Originator: Theorist; stance: MAINTAIN
The paper attributes the upward bias in γ to the kink position and to measurement error 'dampening skewness'. It never rules out a competing channel: variance mismatch when σ and ρ are held at truth. Adding fixed-variance ME inflates the model-implied variance of observed consumption. With σ pinned, the likelihood can be improved by moving γ so that the model-implied consumption distribution tightens, and higher γ flattens the slack-region consumption function. Such a pseudo-true shift would arise even in a smooth model. Appendix A.3 is consistent with this channel: releasing ρ and σ reduces the γ mode from 3.96 to 1.59, which removes most of the bias. The 3.96 mode for the selected T=500 sample also exceeds the average 90% upper bound for the same cell in Table 1 (VFI/PF ME20, T=500: mean 2.67, upper bound 3.38). The selection criterion is not stated, so the sample may be atypical, and the size of the 'robustness' reduction may be misstated. Without a decomposition (profile likelihoods holding the kink fixed, estimated σ across all 100 draws, or pseudo-true γ as a function of ME), the kink story is one candidate among others. The paper's explanation of why the bias is upward is therefore unverified.
The paper says measurement error pushes risk aversion up because it blurs where the constraint kicks in. But because the shock size is fixed at its true value, the added noise also makes the model's consumption look too variable. Raising risk aversion could simply be the cheapest way to compensate. The one check that frees the shock parameters removes most of the bias, and it uses a single sample that looks unusually extreme.
Severity: 4.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000023 / version 1

Originator: Theorist; stance: MAINTAIN
The flattening illustration in Section 4.3 is confounded with the peak shift. It says that moving γ to 3 changes the true likelihood by about 40 log points but the VFI,PF 20% likelihood by only 2 log points. The PF 20% likelihood peaks well above 1 (the Table 1 mean is about 2.5 to 2.7). Moving to γ=3 therefore moves toward the PF peak, not away from it. A small change there reflects proximity to the maximum, not low curvature. Flattening should be assessed through curvature at each peak or through credible-set width. The Table 1 widths do show widening (IF about 0.6 versus PF ME20 about 2.2 at T=100), so the conclusion survives. The specific numerical comparison does not support it as stated.
The paper shows the noisy-filter likelihood is 'flatter' by comparing how much it drops between γ=1 and γ=3. But that curve peaks near 2.5, so it barely drops when moving to 3. A better comparison is the width of the credible sets, which does show widening.
Severity: 2.5; confidence: 5.0
Late: False; later valid response opportunities: 2

## Availability and diagnostics


## Usage

Calls: 14; attempts: 14

Total tokens: 1202582

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
