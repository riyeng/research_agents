# exp-12 review: COMPLETE

Run: 20261107_022604_37f1d9ac93
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

The paper's core is a credible, bounded methodological advance. It pairs continuity-restricted piecewise-linear decision rules with a conditionally optimal particle filter that has a closed-form, directly samplable proposal and illuminating limit cases. This makes particle-MCMC for ZLB models feasible on a desktop.

The empirical and policy conclusions are not yet supported, for four reasons:
- the PLC approximation is never validated against the true model;
- the ARRA multiplier of about 0.8 is a MAP point estimate with no uncertainty and an undocumented denominator, which matters because G is a share of output;
- filter diagnostics are absent at the measurement-error setting actually used;
- several printed weight formulas are inconsistent and unverified.

All of these are repairable with existing model output and the authors' own global-solution tools. Methodological novelty is medium; empirical, theoretical and policy novelty are low; insight is medium. Repair scope is substantial but within the current design.

## Rationale

Scope of this assessment. The manuscript text supplied to me ends partway through Section 3.4 (the canonical form). I could directly check the abstract, introduction, model (Section 2), the construction of the piecewise-linear continuous (PLC) rules and the continuity restrictions (Sections 3.1–3.3). Claims about the filter formulas (Sections 5 and Appendix B), the Monte Carlo (Section 6), the estimation and ARRA counterfactuals (Section 7) and Appendix C rest on the reviewers' quotations and locators. Where those claims bear on the decision, they were raised independently by two or three reviewers with consistent locators. I treat them as credible but note that I could not confirm them in the excerpt.

Strongest contribution. All three reviewers agree on the contribution, and the excerpt supports it. It is a modular pipeline for DSGE models with one occasionally binding constraint. Continuity-restricted piecewise-linear decision rules have a state-dependent kink, with an explicit count of free coefficients, k(n+1) (eqs. 20–25, footnote 3). The identity h = c(ϑ)[x1 − δ'X2] (eq. 28) ties regime labelling to the sign of c(ϑ). The solution maps into an endogenous-threshold regime-switching VAR (eq. 30). That structure admits a conditionally optimal particle filter (COPF) whose proposal is a directly samplable mixture of truncated normals with a closed-form incremental weight. It nests a known-regime variant and an inversion-filter limit as measurement error vanishes. Reviewers judged the variance reduction relative to the bootstrap filter (BSPF) convincing in direction. Making single-core particle-MCMC (PMCMC) for a nonlinear zero-lower-bound (ZLB) model feasible is a useful, reusable advance.

Soundness: what the evidence currently licenses. The current concerns fall into five clusters. None was retracted, and every originator maintained or narrowed their issue after debate.

(1) PLC solution accuracy is unvalidated (I000001, I000007, I000014; reviewers flagged these as possible duplicates). The excerpt contains the authors' own concession that the PLC rules have no asymptotic accuracy guarantee. Section 3 shows that the binding-regime coefficients α_{2,2} and δ are fixed by continuity, not separately disciplined. Reviewers report that Section 6 simulates from the PLC model itself, so the documented 'accuracy of the likelihood approximation' is Monte Carlo dispersion conditional on the approximation, not bias relative to the model. Debate sharpened the point. The posterior moves to larger ρ_d and σ_d, outside the prior's central mass, which is the region where the binding-regime coefficients matter for the multiplier. The grid's percentile scaling is not tied to a specific θ. The Theorist correctly noted that falling outside the 10th–90th percentile grid is not itself an error if the true rule is linear there. The surviving proposition is therefore the absence of any residual or Euler diagnostics, or global-solution comparison, where the counterfactual is computed. A further, untested mechanism (A000011) is that a single average slope per regime may mechanically damp state dependence within the binding regime. This is serious for the estimates and the multiplier, but it does not touch the filter's correctness for the PLC model.

(2) The headline multiplier rests on a single point estimate (I000002, I000011, I000019). The intro states the ex post ARRA multiplier is 'approximately 0.8'. Reviewers report it is computed at the MAP (maximum a posteriori estimate) and at filtered shocks, with no intervals. The MAP sits at or beyond marginal 90% HPD (highest posterior density) bounds for several parameters. Two explanations were debated and remain unresolved: winner's-curse selection on likelihood noise, or a joint mode of a skewed, correlated posterior. Both lead to the same remedy, a posterior distribution of the multiplier. At the ZLB the monetary innovation is only weakly identified, so interpreting filtered ε_R as Fed effort and the 'very little room' conclusion also need qualification.

(3) The multiplier denominator is undocumented (I000021, I000022, I000024; reviewers flagged these as possible duplicates). This is verifiable in the excerpt. Eq. (6) defines G_t = (1 − 1/g_t)Y_t, so measured spending moves with output. Three reviewers independently derived that if the denominator is the equilibrium change in G, the exogenous-only multiplier is about μ/(1 − 0.21μ) ≈ 0.96 for μ = 0.8. That figure uses the reviewers' reported g* ≈ 1.27, which I could not confirm in the excerpt. The effect is conditional on which convention was used, and the paper does not say. It bears directly on the 0.8-vs-0.65 'modest increase' claim. That 0.65 benchmark is also reported to be undocumented (I000005 v2, I000019).

(4) Empirical-setting diagnostics are missing (I000004 v2, I000017). Reviewers report the filter is validated at ς = 0.05–0.2 but run empirically at ς = 0.001 with M = 150. No sd(ln p̂), effective sample size (ESS), multi-chain diagnostics, frequency of Case-4 zero likelihoods, sensitivity to ς, or inversion-filter benchmark is reported. The 25% acceptance rate is indirect comfort only. The CS_Expert's challenge (A000009) reasonably tempered the claim that tight HPDs are evidence of failure.

(5) Filter formulas and solver checks need verification (I000009, I000016 narrowed; I000008; I000015). Two reviewers independently re-derived that the printed determinant exponent in (47) and the Φ1 sign in (46), among others, conflict with the appendix. Both narrowed the issue to probable typos plus a verification request, correctly noting that the ς-power term is θ-independent and equals 1 when ny = nη = 4. The excerpt confirms that only c(ϑ) > 0 is checked (Section 3.3). The Theorist's derivation that the binding-regime labelling also requires c2 = γ1 + Σγ_y α_{2,1} > 0 is plausible from eqs. (21)–(28) and is cheap to close.

Secondary items. The efficiency claim rests on one chain per filter, an untuned BSPF at 4% acceptance, autocorrelation functions only and an unreconciled timing breakdown (I000003, I000010, I000018, I000025). 'Drastically speeds up computations' overstates a roughly 25% wall-clock saving (I000006; the abstract wording is confirmed). The log-form Euler residual (12) versus the exact condition is confirmed by eq. (12) and footnote 2 (I000012). δ_ARRA units are inconsistent (I000013). Regime coding of 0–25bp rates as zero is unexamined (I000020; the dimension-mixing component was correctly withdrawn after A000005). The bounded-rationality reading is thin (I000023).

In the excerpt I also noticed small notational slips that authors should check. The γ2' vector in Section 3.3 lists five entries while X2 has six. The shock-vector ordering differs between Sections 2.1 and 3.4. Eq. (24) mixes B and b. I flag these as editorial checks, not as reviewer-tested issues.

Procedural notes. Several current versions (I000004 v2, I000005 v2, I000016 v2) were narrowed late and have no response opportunities, so their current form is untested by peers. Silence is not taken as confirmation. All debate calls and POST assessments completed.

Novelty. Methodological novelty is MEDIUM: a real but bounded combination of standard ingredients specialised to one constraint with a scalar threshold shock. Empirical, theoretical and policy novelty are each LOW, for the reasons the reviewers gave: a stylised NK application, Gaussian/truncation algebra without accuracy theory, and policy claims without uncertainty or a documented convention. All three reviewers agreed on these levels.

Insight. Insight is MEDIUM. The Cases 1–4 taxonomy, the inversion-filter limit and the observation that the interest rate identifies the regime genuinely illuminate why the filter works. The economic interpretation of the multiplier is thinner.

Repair scope. All reviewers set repair scope at level 2: substantial work within the existing model and design, with no new identification or model required.

Verdict. The methodological core is credible, but the empirical and policy conclusions and the 'documented accuracy' claim are not yet supported. The repairs are well defined and feasible with existing tools, including the authors' own global solution. This is RESUBMIT, not ACCEPT or REJECT.

## Author letter

Dear Authors,

Thank you for a clearly structured paper. The reviewers and I see real value in combining continuity-restricted piecewise-linear decision rules with a conditionally optimal particle filter. The proposal is a directly samplable mixture of truncated normals. The known-regime and vanishing-measurement-error analysis (Cases 1–4, the inversion-filter limit) is illuminating. Making PMCMC estimation of a nonlinear ZLB model feasible on a single core is a useful contribution. We are recommending resubmission because several claims built on this machinery are not yet supported by the evidence presented.

1. Accuracy of the PLC solution. You state that the PLC rules carry no asymptotic accuracy guarantee. Your Monte Carlo simulates from the PLC model itself, so it measures filter dispersion, not approximation bias. The posterior moves toward large, persistent discount shocks. That is where the binding-regime coefficients, which are fixed by continuity, drive the ZLB multiplier. Please do the following:
- Report Euler or residual errors on the grid, on the filtered 2008–15 states, and at posterior draws.
- Compare policy functions, ZLB durations and multipliers with a global (e.g., Chebyshev) solution.
- Run at least one experiment whose data-generating process is not the PLC model.
- State the Smolyak level and the θ at which the percentile grid is scaled.

2. The multiplier. The 0.8 figure is computed at the MAP and filtered shocks, without uncertainty, while the MAP lies at or beyond marginal HPD bounds for several parameters. Please report the multiplier's posterior distribution. Use smoothed shocks if feasible. Explain how the MAP was obtained.

In addition, eq. (6) defines G_t = (1 − 1/g_t)Y_t, so Σ(G^o − G^C) may include output-induced spending. Please state whether your denominator is the exogenous ARRA increment or total G, and report both. Under the total-G reading, reviewers estimate the exogenous-only multiplier could be near 0.96. Document how the 0.65 benchmark is computed, with a matched shock size and state. Fix the δ_ARRA units across eq. (51), Algorithm 2 and Appendix C. Qualify the interpretation of filtered monetary innovations at the ZLB, where they are only weakly identified.

3. Diagnostics at the empirical settings. At ς = 0.001 and M = 150, please report sd(ln p̂) along the chain, the frequency of zero-likelihood (Case 4) events, ESS and multi-chain diagnostics, and sensitivity to ς and to the 0–25bp regime coding. Add an inversion-filter benchmark.

4. Formulas and solver checks. Two reviewers independently found that several printed expressions conflict with the appendix derivation: the determinant exponent in (47), the Φ1 sign in (46), Σu vs ςΣu and ν_t(n) in (A.6)–(A.7), the ζ normalisation, Φη in (48)–(49), and 'ς→∞'. Please correct them. Verify numerically that the COPF reproduces the Kalman-filter likelihood in the linear or no-ZLB limit. Add a c2 > 0 check alongside c(ϑ) > 0, state the rejection rule and failure frequencies, and document solver tolerances and failure handling.

5. Efficiency claims. Compare COPF and BSPF by ESS per CPU-hour, with a tuned BSPF and repeated chains. Reconcile the reported timings and state the number of draws. Recast 'drastically speeds up computations' as a statistical-efficiency claim. Fix the COPF/BSPF typo in Section 6.2.

Minor points. Acknowledge or quantify that the Euler residual (12) imposes an expectation of logs rather than the exact condition. Develop or drop the bounded-rationality reading of the PLC rules. Check small notation slips in Section 3: the length of γ2' versus X2, the ordering of the shock vector, and B vs b in (24).

We look forward to a revised version.

## Revision path

1. Validate the PLC approximation.
- Report Euler or residual errors on the grid, on the filtered 2008–15 states at the MAP, and at posterior draws, including within the binding regime.
- Compare against a global solution: policy functions, ZLB duration and multipliers.
- Add a Monte Carlo with a data-generating process outside the PLC family.
- Document grid level, scaling θ, solver tolerances and failure handling.

2. Verify the likelihood.
- Correct eqs. (46)–(49) and (A.2)–(A.7).
- Demonstrate numerical equivalence with the Kalman-filter likelihood in the linear or no-ZLB limit.
- Add c1 > 0 and c2 > 0 checks with rejection rules and frequencies.
- Release code if possible.

3. Provide empirical-setting diagnostics at ς = 0.001 and M = 150.
- Report sd(ln p̂), Case-4 frequencies, ESS, multiple chains and sensitivity to ς and to ZLB regime coding.
- Add an inversion-filter benchmark.

4. Rework the multiplier.
- Report its posterior distribution over parameters and shocks.
- Define and report both denominator conventions (exogenous ARRA vs total G under eq. 6).
- Document the 0.65 benchmark with a matched shock and state.
- Fix δ_ARRA units and show the Figure A-1 fit and sensitivity to ρ_g.
- Qualify the identification of ε_R at the ZLB.
- Restate the 'modest increase' and 'little room for monetary policy' claims in light of the results.

5. Recalibrate efficiency claims.
- Compare tuned BSPF and COPF by ESS per CPU-hour over repeated chains, with reconciled timings.
- Soften the abstract's speed-up wording.

6. Make minor fixes: the Euler log-form discussion, the bounded-rationality framing and the notational slips in Section 3.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The methodological core (the PLC solution and the COPF) is coherent, derived in detail, and shows convincing Monte Carlo variance reduction at the reported measurement-error scales. The headline claims that the method delivers accurate estimation of a nonlinear ZLB model and a credible ARRA multiplier are less well supported. Solution accuracy, the only source of bias relative to the true nonlinear model, is not assessed. The efficiency comparison is a single-chain, untuned-BSPF comparison. The empirical filter runs at a much smaller measurement-error scale than anything validated, with no diagnostics. The policy results are point estimates at MAP values that sit near HPD edges, with no uncertainty. These gaps are addressable within the existing project, so the verdict is resubmit.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The paper derives a continuity-constrained piecewise-linear decision rule. It casts the solution as an endogenous regime-switching VAR with a shock-driven threshold. It derives a directly samplable conditionally optimal particle-filter proposal for this class, including a link to the inversion filter. This is a bounded but real advance. It is limited to a single constraint, a scalar threshold shock, and linear-Gaussian measurement. The optimal-proposal idea itself is established. |
| empirical | LOW | The empirical content is an estimated small-scale NK model and an ARRA multiplier of about 0.8. The model is stylized, the result is a point estimate, and the multiplier is not benchmarked against alternative specifications. The numerical comparisons of COPF and BSPF are informative but come from one simulated dataset. |
| theoretical | LOW | Proposition 1 is Gaussian conjugacy algebra with truncation. There is no formal result on approximation quality, existence or uniqueness of the PLC solution, or convergence. The authors state explicitly that the PLC rules have no asymptotic accuracy guarantee. |
| policy | LOW | The ARRA counterfactual gives a quantitative answer within a stylized model. The conclusion that the ZLB raises the multiplier only modestly (0.8 vs 0.65) is not supported by reported uncertainty or robustness. The point about little room for conventional monetary policy is an interpretation of filtered shocks. |

Insight: MEDIUM — The paper clearly explains why exploiting the piecewise-linear structure yields a conditionally optimal proposal. It also shows how the COPF's accuracy rises as measurement error falls, while the BSPF's weights degenerate, and connects this to the inversion filter. The four-case taxonomy in the vanishing-error limit and the observation that the observed interest rate pins down the regime are useful. The economic analysis of the multiplier is less illuminating because it relies on a point estimate.
Repair scope: 2 — The fixes are substantial but within the current model and design. They are: a solution-accuracy exercise against a global solution; efficiency comparisons on a common basis; diagnostics and sensitivity to the measurement-error scale in the empirical run; and uncertainty propagation for the multiplier. No new core identification strategy is needed.
Revision path: (1) Document the PLC solution's accuracy: Euler or residual errors on simulated paths, and a comparison to the authors' own global solution for ZLB duration, decision rules and filtered states. Include a Monte Carlo in which the DGP is the more accurate or global model and estimation uses PLC/COPF. Validate the integration at the kink. (2) Compare COPF and BSPF on a common basis (ESS per hour; BSPF with tuned proposal scale; multiple seeds and data sets; also M=10,000 or correlated pseudo-marginal). Correct the 'COPF/COPF' typo and the 'drastically speeds up' wording. (3) For the empirical run, report convergence and ESS diagnostics. Report the PF log-likelihood variance at posterior draws for varsigma=0.001. Show sensitivity of posteriors and multipliers to varsigma, and describe Sigma_u. (4) Report the multiplier as a posterior distribution, integrating over parameters and the uncertainty in filtered or smoothed shocks. Do not rely on the MAP, which sits at the edges of several HPD intervals. (5) Clarify how filtered monetary shocks at the ZLB are identified. Justify the AR(1)-persistent ARRA shock against the actual disbursement path, and document the 0.65 comparison under matched shock size, persistence and state. Add robustness to model features such as lump-sum taxation and the absence of investment.

### Theorist: OK

Verdict: RESUBMIT
The solution-plus-filter pairing is technically coherent and the optimal-proposal derivation is mostly correct, so the central methodological contribution is plausible. Several gaps limit what readers can conclude. The paper provides no direct evidence of PLC solution accuracy, and the simulation study cannot test it because the data come from the same family. The regime-classification check is incomplete. The key likelihood formulas are inconsistent between the text and the appendix. The filter comparison is not tuned or time-normalised and is silent on the near-inversion regime used in the application. The policy numbers rest on MAP point estimates and filtered shocks that are partly unidentified at the ZLB. These issues call for substantial but feasible repair of the same paper rather than rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The continuity-constrained PLC parameterisation with an endogenous kink, the exact truncated-normal-mixture optimal proposal for piecewise-linear transitions, and the treatment of a perfectly observed regime are specific new ingredients. The building blocks (residual minimisation on Smolyak grids, optimal-proposal particle filters, PMCMC) are standard, so the advance is bounded. |
| empirical | LOW | The application estimates a standard small NK model on public U.S. data and reports ARRA multipliers of about 0.8 (and about 0.65 away from the ZLB). The finding is useful but is not backed by uncertainty quantification or validation of the approximation. |
| theoretical | LOW | There is no new economic theory. The formal content is a derivation of a proposal density and a regime-labelling condition, with no statements on existence, uniqueness, convergence or accuracy of the PLC solution. |
| policy | LOW | The policy content is a counterfactual for the government-spending part of ARRA. The remark that conventional monetary policy had little room is interesting but is conditional on a stylised model and point estimates. |

Insight: MEDIUM — The paper shows why exploiting the PLC structure delivers exact conditional sampling. It explains how the COPF avoids the weight degeneracy of the BSPF as measurement error shrinks and how it nests an inversion filter, with case-by-case multiplicity of inversions. It also gives economic intuition for the larger ZLB multiplier. The illumination is bounded because the approximation quality is not assessed and the policy interpretation is not tied to identified objects.
Repair scope: 2 — Repair needs substantial additional work within the existing model and design. This means solution-accuracy diagnostics (residuals and a comparison with the authors' own global solution), a time-normalised and tuned filter and sampler comparison, correction and verification of the likelihood formulas, and uncertainty-aware counterfactuals. The core framework is retained.
Revision path: (1) Report accuracy of the PLC rules: Euler residuals off and on the grid, comparison with a global (Chebyshev) solution, and an estimation or likelihood experiment where the DGP is not the PLC model. Also report grid and solver details. (2) Add checks of c2(ϑ)>0 and of regime consistency, and correct the formula inconsistencies in (46)–(47), the ζ normalisation and the appendix. (3) Compare COPF and BSPF with per-chain tuned proposals and effective sample size per CPU-time, include an inversion-filter or other benchmark at the ς used in the application, and report likelihood-estimate variance at the posterior. (4) Make the fiscal analysis posterior-based or at least report parameter and shock uncertainty. Use smoothed shocks, and clarify what is identified for ε_R at the ZLB and what the 'combined multiplier' means. Fix the ARRA unit inconsistency. (5) Tone down 'drastically faster' and accuracy claims to what is shown.

### CS_Expert: OK

Verdict: RESUBMIT
The core algorithms are coherent and the COPF idea is sound and computationally attractive. Several claims outrun the evidence. These are the 'accuracy' of the likelihood (measured only as Monte Carlo dispersion on data simulated from the PLC model itself), the speed-up, and the empirical multiplier. The PLC solution is never validated against the true or global solution. There are inconsistencies in key filter formulas, and key implementation details are missing. These are repairable within the same paper by additional analysis and corrections.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The paper contributes continuity-restricted PLC global decision rules estimated by Smolyak-grid least squares. It also contributes a conditionally optimal proposal for endogenous-threshold two-regime VARs, including the known-regime special case. These are useful new ingredients built from standard tools (Smolyak grids, Gaussian conjugacy, truncated normals). The solution step is a bounded extension of earlier piecewise Chebyshev work. |
| empirical | LOW | The empirical output is an estimated small NK model with a ZLB and an ex post ARRA multiplier of about 0.8. The multiplier is a single-point MAP-based number whose reliability depends on unvalidated PLC accuracy. The Monte Carlo evidence uses one simulated dataset from the PLC model itself. |
| theoretical | LOW | Proposition 1 is a conjugate-Gaussian derivation with truncation. Its limiting-case analysis is informative but not a new theoretical result. No convergence or accuracy theory is given for the PLC rules, and the authors state none exists. |
| policy | LOW | The conclusion that fiscal multipliers are only modestly higher at the ZLB and that there was little room for monetary policy is a stylized-model finding with no robustness analysis. |

Insight: MEDIUM — The paper explains why the COPF's advantage grows as measurement error shrinks: the BSPF weights degenerate while the COPF approaches an inversion filter. The four-case taxonomy (non-binding only, binding only, both, neither) and the observation that the regime is identified by the interest-rate observation give concrete intuition. The economic discussion of the ZLB multiplier is standard.
Repair scope: 2 — The framework can remain, but the paper needs substantial additional work within the existing design. Needed are solution-accuracy diagnostics against a global solution, filter diagnostics at the estimation settings, a comparison with the inversion filter, formula corrections, and policy-analysis uncertainty. No new core model is required.
Revision path: (1) Report residual and Euler-equation errors for the PLC rules, and compare policy functions, simulated moments and the ZLB-regime multiplier with the Chebyshev global solution of the earlier paper. Also document the Smolyak level, grid size, optimizer, tolerances, failure handling, per-draw solution time and the unspecified Σu. (2) Correct and verify the formulas (46)–(49) and (A.6)–(A.7), the threshold normalization, and the log-domain implementation, and release code. (3) At the estimation settings (ς=0.001, M=150), report the log-likelihood standard deviation along the chain, ESS, zero-likelihood frequency and sensitivity of the posterior to ς. Benchmark against the inversion filter. (4) Report ESS per unit time from multiple chains and a tuned BSPF; temper the speed claims. (5) For the ARRA analysis, propagate parameter and state uncertainty, use smoothed shocks, resolve the δ_ARRA units, document the 0.65 benchmark, and test sensitivity to the fixed parameters and to the ZLB regime coding.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The central methodological contribution is coherent and plausible: the PLC solution and the conditionally optimal particle filter exploit the structure, and the variance reduction relative to the BSPF is convincing at the validated ς. The claims built on it are less well supported. Solution accuracy against the true or global solution is never assessed, and the Monte Carlo cannot detect it. The posterior moves toward larger ρ_d and σ_d, the states where the b-regime coefficients matter most and which the grid may not cover. The empirical filter runs at a ς far smaller than anything validated, with no diagnostics. The printed filter formulas are inconsistent and unverified. The efficiency evidence is a single untuned comparison. The ARRA multiplier is a MAP point estimate with an undocumented denominator, since government spending is a share of output, and an undocumented benchmark. These are largely documentation, diagnostics and re-analysis gaps within the same project, so the right verdict is resubmit rather than reject.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The paper contributes two linked ingredients. The first is a continuity-restricted piecewise-linear decision rule with a kink that depends on the states, with the free-coefficient count worked out (k(n+1)). The second is a directly samplable conditionally optimal particle-filter proposal for the resulting threshold regime-switching VAR. The proposal is a mixture of truncated normals, with a known-regime variant and an inversion-filter limit. This is a real but bounded advance. The building blocks are standard: Smolyak residual minimisation, Gaussian conjugacy with truncation, and PMCMC. The class is limited to one constraint, a scalar threshold shock and linear-Gaussian measurement. |
| empirical | LOW | The application is a small NK model estimated on public US data. The result is an ex post ARRA multiplier of about 0.8, reported as a single MAP-based point estimate. The denominator convention, the 0.65 benchmark and the filtered shocks are undocumented. The Monte Carlo evidence is one simulated dataset from the PLC model itself. The estimation is a useful demonstration, but there is no strong new empirical fact. |
| theoretical | LOW | Proposition 1 is Gaussian algebra with truncation. There is no result on existence, uniqueness or accuracy of the PLC solution. The authors state that the rules do not become more accurate asymptotically. The bounded-rationality reading is only sketched. |
| policy | LOW | The finding that the ZLB raises the multiplier only modestly (about 0.8 vs 0.65), and that there was little room for conventional monetary policy, comes from a stylised model. It comes with no uncertainty bands, no documented benchmark and an unspecified multiplier convention. This limits its usefulness for policy. |

Insight: MEDIUM — The paper explains clearly why exploiting the piecewise-linear structure gives exact conditional sampling. It also explains why BSPF weights degenerate as measurement error shrinks while the COPF approaches an inversion filter. The four-case taxonomy and the point that an observed interest rate pins down the regime are useful. The economic discussion of the multiplier is standard. Because solution accuracy and posterior uncertainty are not examined, the policy interpretation adds little.
Repair scope: 2 — The repairs are substantial but fit the existing design. They are: PLC accuracy diagnostics against the authors' own global solution; filter and chain diagnostics at the empirical ς; a tuned, ESS-based BSPF comparison; verification and correction of the printed formulas; and posterior-based, documented multipliers. No new identification strategy or model is needed.
Revision path: (1) Report Euler or residual errors for the PLC rules, including on the filtered 2008-15 states at the MAP and at posterior draws. Compare decision rules, ZLB duration and the multiplier with a global solution. Run a Monte Carlo whose DGP lies outside the PLC family. State the grid scaling parameter and whether the filtered states fall inside the grid. (2) Verify the likelihood code against the Kalman-filter likelihood in the linear or no-ZLB limit, correct the printed formulas (46)-(49) and (A.2)-(A.7), and check c2>0 as well as c1>0 with a stated rejection rule. (3) At ς=0.001, M=150, report sd(ln p̂), zero-likelihood frequencies, ESS, multi-chain convergence and sensitivity of the posterior to ς. Add the inversion-filter benchmark, and the sensitivity to the ZLB regime coding. (4) Compare COPF and BSPF on ESS per CPU hour with a tuned BSPF and repeated chains, and soften the 'drastic speed-up' claim. (5) Report the multiplier as a posterior distribution, or at least at the posterior mean with spread. Document the denominator convention, using the exogenous ARRA increment versus total G=(1-1/g)Y, and how the 0.65 benchmark is computed. Show the Figure A-1 fit and sensitivity to ρ_g. Clarify what is identified for ε_R at the ZLB. Fix the δ_ARRA units.

### Theorist: OK

Verdict: RESUBMIT
The central methodological contribution is coherent. It combines a continuity-restricted piecewise-linear solution with a COPF whose proposal and incremental weight are available in closed form. My re-derivations support the regime-labelling identity (h = c(x1 − δ'X2) in the n regime), the structure of the proposal, and the dimensional bookkeeping in the known-regime filter. I checked and agree with the CS_Expert that the determinant-exponent sign in (47) and the Φ1 sign in (46) are inconsistent with the appendix. I also checked that the missing ς-power is harmless here because ny=nη. The Dirac-measure treatment of the known regime is valid. I therefore treat the formula problems as correction items, not a failure of the method. The concerns that most limit what can be concluded are these. First, the PLC solution's accuracy is never assessed, and the Section 6 simulations cannot detect solution bias because the data come from the same family. The posterior moves toward larger ρd and σd, exactly where the b-regime coefficients, fixed by continuity and fit by equal-weight residuals on a percentile-scaled grid, matter most. Second, the b-regime sign condition c2>0 is neither imposed nor checked. Third, the empirical run at ς=0.001 has no diagnostics. Fourth, the multiplier is a MAP point estimate whose denominator convention is undocumented. With G=(1−1/g)Y and G/Y≈0.21, a reported 0.8 would correspond to about 0.96 on an exogenous-spending definition. This changes the ZLB-versus-normal contrast. I withdraw nothing material, though range coverage by the grid alone does not establish error. The gaps are repairable within the existing project, so I recommend RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The continuity-restricted piecewise-linear decision rules, with an endogenous kink and a degrees-of-freedom count, are a specific new construction. So is the conditionally optimal proposal for the resulting endogenous-threshold regime-switching VAR: a directly samplable mixture of truncated normals with a closed-form incremental weight p(y_t\|s_{t-1}). The known-regime variant and the Cases 1–4 limit analysis add to this. The ingredients (Smolyak residual minimisation, Gaussian conjugacy, optimal-proposal particle filters, PMCMC) are standard. The scope is limited to one constraint, a scalar threshold shock and a linear-Gaussian measurement equation, so the advance is real but bounded. |
| empirical | LOW | The application estimates a standard small New Keynesian model on public U.S. data and reports an ex post ARRA multiplier of about 0.8. The numerical experiments are informative. They rest on a single simulated sample, a single chain per filter, and data generated from the PLC model itself. The multiplier is a MAP point estimate without uncertainty. Its denominator convention is undocumented, and the roughly 0.65 benchmark has no stated computation. This limits the new empirical facts. |
| theoretical | LOW | There is no new economic theory. Proposition 1 is truncated-Gaussian conjugacy algebra. The paper gives no result on existence, uniqueness or accuracy of the PLC solution and states that none holds asymptotically. The bounded-rationality reading of the rules is only sketched. |
| policy | LOW | The policy content is a counterfactual within a stylised model: passive fiscal policy, separable preferences, Ricardian taxes and no investment. The claim that the ZLB raises the multiplier only modestly, and that monetary policy had little room, depends on MAP estimates, on filtered shocks that are partly unidentified at the ZLB, and on an undocumented multiplier convention. No robustness or error bands are reported. |

Insight: MEDIUM — The paper explains why exploiting the piecewise-linear structure gives exact conditional sampling, and why the BSPF weights degenerate as measurement error shrinks while the COPF approaches an inversion filter. The four-case taxonomy (Cases 1–4) and the observation that the observed interest rate identifies the regime give real understanding of the filter's behaviour. The economic illumination is weaker. The PLC accuracy question is untouched, the bounded-rationality reading is undeveloped, and the multiplier discussion rests on point estimates.
Repair scope: 2 — The fixes are substantial but stay within the same model and design. They are: solution-accuracy evidence (Euler residuals and a comparison with the authors' own global solution, plus a Monte Carlo whose DGP is not the PLC model); an exact-likelihood check against the Kalman filter in the linear limit; correction of the printed filter formulas and the regime checks, including c2>0; diagnostics at the empirical ς=0.001; a tuned, ESS-based filter comparison; and a posterior-based multiplier with a documented denominator. No new identification strategy or model is required.
Revision path: (1) Validate the PLC solution. Report Euler or residual errors on the solution grid and on the filtered 2008–15 states at the MAP and at posterior draws, including the b-regime region. Compare policy functions, ZLB durations and multipliers with the Chebyshev global solution. Run one Monte Carlo in which the DGP is not the PLC model. State the Smolyak level, the θ at which the percentile scaling is computed, and the solver and failure handling. (2) Correct the printed formulas and verify them numerically. Fix the Φ1 sign in (46), the +1/2 determinant exponent in (47), Σu versus ςΣu and ν_t(n) in (A.2)/(A.6)/(A.7), the ζ normalisation, the Φη omission in (48)–(49), and 'ς→∞' in the vanishing-error paragraph. Show that the COPF reproduces the Kalman-filter likelihood when the rules are made linear. Add regime-consistency checks c1>0 and c2>0 for every solve, with the rejection rule and failure frequencies along the chain. (3) At the empirical settings (ς=0.001, M=150) report the variance of ln p̂ along the chain, zero-likelihood frequencies, ESS and multi-chain diagnostics, and sensitivity of the posterior to ς and to the regime coding. Include an inversion-filter benchmark. (4) Compare COPF and BSPF with a tuned proposal scale, ESS per CPU-hour, multiple seeds, and the number of draws stated. Soften 'drastically speeds up' to a statistical-efficiency claim and fix the COPF/BSPF typo. (5) Report the multiplier as a posterior distribution over parameters and smoothed shocks, not only at the MAP. State whether the denominator is exogenous ARRA spending or total G=(1−1/g)Y and report both. Document the 0.65 benchmark under matched shock size and state. Fix the δ_ARRA units across (51), Algorithm 2 and Appendix C. Clarify what is identified for ε_R at the ZLB. Report sensitivity to ρ_g.

### CS_Expert: OK

Verdict: RESUBMIT
The COPF construction and the PLC canonical form are coherent and mostly correctly derived. The Monte Carlo variance reduction at the reported ς and M is convincing in direction. The weaknesses are in what the evidence licenses. The accuracy documented is the filter's dispersion given the PLC model, not accuracy relative to the true model. Several printed weight formulas are wrong as written, and nothing in the paper verifies the implementation. The empirical run uses ς=0.001, a setting for which no diagnostics are shown. The multiplier is a MAP point estimate with an undefined denominator convention. These gaps are repairable within the same project, so the verdict is resubmit. The debate supports the missing-validation concerns. It also showed that some alleged flaws are narrower: the ς-power term is θ-independent and equals 1 when ny=nη, the Dirac and dimension mixing is valid, and the winner's-curse explanation for the MAP is speculative.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The paper builds continuity-restricted piecewise-linear decision rules with an endogenous kink, fitted by residual minimisation on a Smolyak grid. It casts them as an endogenous-threshold regime-switching VAR and derives a directly samplable conditionally optimal proposal as a mixture of truncated normals. It also handles the known-regime case and links the zero-measurement-error limit to the inversion filter. The ingredients (Smolyak grids, Gaussian conjugacy, optimal-proposal particle filters, PMCMC) are standard, but their combination for one occasionally binding constraint is a useful, bounded advance. |
| empirical | LOW | The application estimates a stylised small NK model on public U.S. data and reports ARRA multipliers of about 0.73-0.86. These are MAP-based point values with no uncertainty. The multiplier definition and the 0.65 comparison are undocumented. The numerical filter comparison uses a single simulated dataset drawn from the PLC model itself. |
| theoretical | LOW | Proposition 1 is Gaussian conjugacy algebra with truncation. No result is given on existence, uniqueness or accuracy of the PLC solution. The authors say the rules have no asymptotic accuracy guarantee. The bounded-rationality reading is only sketched. |
| policy | LOW | The ARRA counterfactual is a model-specific number. Its ZLB-versus-normal contrast and the claim of little room for monetary policy lack uncertainty bands, a documented denominator convention and robustness checks. |

Insight: MEDIUM — The paper explains why exploiting the piecewise-linear structure yields an exact conditional proposal. It shows why the bootstrap filter's weights degenerate as measurement error shrinks while the COPF does not. The four-case taxonomy and the observation that the interest rate identifies the regime are real illumination. The economic interpretation of the multiplier is thinner and rests on undocumented conventions.
Repair scope: 2 — The model and filter stay. Substantial work is needed within the existing design: PLC accuracy diagnostics against a global solution, numerical verification of the likelihood weights against a Kalman-filter limit, diagnostics at the empirical ς=0.001, a tuned efficiency comparison, and a posterior-based multiplier with a documented definition. No new core design is required.
Revision path: (1) Report Euler or residual errors for the PLC rules on and off the grid, at posterior draws, and on the filtered 2008-15 states. State at which θ the grid percentiles are computed. Compare policy functions and ZLB duration with the authors' Chebyshev global solution. Run an estimation or likelihood experiment where the DGP is not the PLC model. (2) Correct the printed formulas: the determinant exponent in (47), the sign of Φ1 s in (46), Σu vs ςΣu in (A.2)-(A.7), νt(n) in D(b), the ζ normalisation, and 'ς→∞' for ς→0. Verify numerically that the COPF reproduces the Kalman-filter likelihood in the linear or no-ZLB limit. Specify Σu, the log-domain implementation and tail sampling, and release code. (3) Document the solver: grid level, tolerances, failure handling, per-draw solve time, and checks of both c1 and c2 > 0 with their rejection frequencies. (4) At ς=0.001 and M=150, report the sd of ln p̂, zero-likelihood frequency, ESS, multiple chains, and the sensitivity of the posterior to ς. Add an inversion-filter benchmark. (5) Compare COPF and BSPF by ESS per CPU-hour with a tuned BSPF and multiple chains. Reconcile and report the run times, with the number of draws and the solve/filter split. Temper the 'drastically' wording. (6) Report the multiplier over posterior draws, not only at the MAP. Define the denominator (exogenous ARRA change vs total ΔG with G=(1−1/g)Y). Document the 0.65 benchmark. Fix the δ_ARRA units. Check sensitivity to the ZLB regime coding.

## Current issue record

### I000001 / version 1

Originator: Econometrician; stance: MAINTAIN
The accuracy of the PLC decision rules relative to the true nonlinear equilibrium is never assessed. There are no Euler or residual errors on simulated paths and no comparison with the global (Chebyshev) solution of Aruoba et al. (2018), even though that solution motivated PLC. The paper concedes that PLC accuracy is model dependent and has no asymptotic guarantee. The Section 6 Monte Carlo simulates data from the same DSGE model and appears to estimate with the same PLC/COPF, so it cannot reveal bias from solution error. The b-regime coefficients are pinned down by continuity restrictions (eq. 25), not by economics. The minimization uses a Smolyak grid restricted to the 10th-90th percentile range, with M2 monomial integration over a kinked function, justified only by an unreported claim that results resemble Gauss-Hermite. The extreme 2008-09 discount shocks used in the policy exercise may lie outside the grid. The estimates and the multiplier of 0.8 therefore rest on an unvalidated approximation of the very nonlinearity (ZLB-state dependence) they are meant to measure.
The paper never checks that its fast approximate solution is close to the true model. All the estimation and multiplier results depend on it being good enough near the zero lower bound.
Severity: 6.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000002 / version 1

Originator: Econometrician; stance: MAINTAIN
The headline ex post multipliers (Table 3) and the counterfactual paths are computed at the MAP estimate and the filtered shocks, with no uncertainty from the parameters or the filtered or smoothed shocks. The MAP lies at or near the HPD boundary for several parameters: kappa (MAP 0.17 = HPD upper 0.17), sigma_d (0.0361 vs HPD upper 0.0370), piAnet (3.34 vs 3.36). Several MAP values also differ markedly from the posterior means. This suggests a noisy or unrepresentative MAP, especially since the likelihood is stochastic. The multiplier depends on the Phillips-curve slope and discount-factor persistence. The reported 'approximately 0.8', and the claim that the ZLB increases the multiplier only 'modestly' (0.8 vs 0.65), are given as point statements. Filtered rather than smoothed shocks (epsilon_{t|t}) are used as the counterfactual base.
The 0.8 multiplier is a single number from one parameter point. The authors give no error band, and the chosen parameter point looks unrepresentative of the posterior.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
The COPF-versus-BSPF efficiency claim rests on a single chain per filter, on one simulated dataset, with the same random-walk proposal scale (c=0.1) for both. The BSPF was not retuned for its 4% acceptance rate, and the comparison is based on autocorrelation functions. No effective sample size per unit time, no comparison with larger-M or correlated pseudo-marginal BSPF, and no repeated chains are provided. The summary statement contains a typo (the standard deviation for the 'COPF' is said to be 3-5, presumably the BSPF). The 6.1 simulation also uses a data-generating process with no measurement error but a filter with varsigma>0, and π* is set far from the prior centre. Whether the known-regime modification is used in the Section 6 comparison is unclear. If it is, BSPF and COPF do not use the same information.
The test showing the new filter beats the old one uses one run each with settings that favour the new filter. A fairer test would show the gain holds after tuning and repetition.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000004 / version 2

Originator: Econometrician; stance: MAINTAIN
The empirical estimation uses ς=0.001 with M=150 and N=55,000 draws. All reported filter-accuracy and chain-persistence evidence is for ς between 0.05 and 0.2. At the empirical setting the paper reports no standard deviation of ln p̂ along the chain, no frequency of zero-likelihood outcomes (the Case 4 situation), no ESS, and no multi-chain or other convergence diagnostics. It also reports no sensitivity of the posterior to ς. A 25% acceptance rate suggests the chain is not stuck, but it does not replace these diagnostics. With four observables and four shocks and small ς, the n-regime states are nearly pinned by the data and the initial state, so the initial-state parameters (Table A-1) should be covered by the diagnostics. The posterior and the filtered shocks used in the policy exercise depend on this single run.
The real-data estimation uses much tighter settings than anything shown to work in the experiments. The 25% acceptance rate is reassuring, but the paper reports no convergence checks and no test of how much the results depend on the measurement-error setting.
Severity: 4.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000005 / version 2

Originator: Econometrician; stance: MAINTAIN
Several elements of the counterfactual are weakly identified or loosely argued. (a) At the ZLB the observed rate is censored, so ε_R,t is informed only through the inequality constraint. The filtered mean is negative partly by truncation, yet it is interpreted as 'an effort by the Federal Reserve', and the fiscal-plus-monetary row of Table 3 depends on it. (b) ARRA enters as an AR(1) shock with ρ_g≈0.98. Appendix C calibrates δ_ARRA to match the disbursement path (Figure A-1), so the realised path is fitted. Agents in the model nevertheless expect a persistent spending path, which matters for the ZLB multiplier. The fit and the sensitivity of the multiplier to ρ_g and to the expected path are not shown in the main text. (c) The roughly 0.65 non-ZLB comparison multiplier is asserted without a documented state, shock size or table. (d) Multipliers depend on model-specific features (Ricardian lump-sum taxes, separable preferences, no investment), with only an acknowledgement. Together these weaken the claim that the ZLB raises the multiplier only modestly.
Part of what the model calls Fed stimulus comes from how the zero bound is handled. The model's expectation that ARRA spending persists drives the result, but the paper does not show how sensitive the answer is to it. The comparison with a non-ZLB multiplier is not documented. So the claim that the ZLB matters only a little is not well supported.
Severity: 4.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The abstract states that the COPF 'drastically speeds up computations'. The reported full-chain runtime falls from 10.2 hours (BSPF) to 7.7 hours (COPF), about 25%. The large gains are in statistical efficiency (variance of the likelihood estimate, acceptance, autocorrelation), not wall-clock time. The 13.5-hour run time for the empirical application is not compared to any alternative method.
The claim of a drastic speed-up is really a claim about statistical efficiency per particle. The runtime saving shown is modest.
Severity: 2.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Theorist; stance: MAINTAIN
The paper claims the PLC solution captures an important aspect of the decision-rule nonlinearity and the abstract says it documents 'the accuracy of the likelihood approximation'. What is documented is only the Monte Carlo dispersion of particle-filter likelihood estimates conditional on the PLC model, not the bias from the PLC solution itself. The authors concede there is 'no sense in which the PLC rules become more accurate asymptotically', and justify the method by the near-piecewise-linearity of Chebyshev rules in a different paper. The manuscript reports no Euler or residual errors, no comparison with a global solution, and no estimation experiment with a DGP outside the PLC family. The numerical experiments appear to simulate from the model solved with the same approximation. Grid size or level, solver convergence and uniqueness of the least-squares minimiser, and integration accuracy across the kink (33-node monomial rule, the claim that it matches Gauss–Hermite is asserted only) are also unreported. Section 7's parameter and multiplier results therefore inherit an unquantified approximation error.
The paper shows its filter is precise, but never shows that the simplified piecewise-linear model solution is close to the true model solution. All empirical conclusions depend on that closeness.
Severity: 6.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Theorist; stance: MAINTAIN
Regime labelling is verified only through c1(ϑ)=ρ+(1−ρ)ψ1α^π_{1,1}+(1−ρ)ψ2α^y_{1,1}>0. Using continuity (21) and (25), the constraint function evaluated with the 'b' rules equals h = c2(ϑ)(x1−δ'X2), with c2 = γ1+Σγ^i_y α^i_{2,1}. The 'b' rules therefore correspond to h≤0 on x1<ℓ(X2) only if c2>0 as well. If c2≤0 (nothing in the free coefficients rules this out, since α_{2,1} is unrestricted), the max operator in the policy rule implies a second kink or a wrongly signed regime. The canonical-form equivalence in (30) and the threshold ζ then fail. Section 3.3 mentions only a check of c1 during solves.
The paper checks that the 'slack' side of the kink behaves sensibly but not that the 'binding' side does. If it does not, the two-regime structure underlying the filter is wrong.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: Theorist; stance: MAINTAIN
Several printed expressions in the COPF text disagree with the appendix derivation. (i) Equation (47) has |ςI+Φη'A'Σu^{-1}AΦη|^{+1/2}, while (A.2)–(A.6) imply the exponent −1/2. Because Φη depends on θ, the exponent affects the posterior. The omitted ς^{(nη−ny)/2} is a constant at fixed ς and is harmless. (ii) Equation (46) uses Φ0−Φ1 s_{t-1}, whereas the appendix has +. (iii) (A.7) uses ν_t(n) in D(b) and Σu^{-1} in place of (ςΣu)^{-1}. (iv) The threshold ζ must be divided by ‖φε(n)‖ to be comparable with the normalised η_{1,t}. (v) Equations (48)–(49) omit Φη in s̃. The derivation in the appendix is internally coherent and the reported results look sensible, so these are probably typographical. The manuscript nonetheless cannot be verified as printed.
Some formulas for the particle weights in the main text do not match the appendix derivation. Most look like typos, and one affects the likelihood if implemented literally. They should be corrected so the method can be reproduced.
Severity: 3.0; confidence: 7.5
Late: False; later valid response opportunities: 2

### I000010 / version 1

Originator: Theorist; stance: MAINTAIN
The claims that the COPF 'drastically' reduces chain persistence and speeds computations rest on one simulated data set and one chain per filter, with a BSPF run at M=1,000 and the same proposal scale c=0.1 as the COPF. The BSPF has 4% acceptance, so it was not tuned (a smaller c, or the 10,000-particle setting from Section 6.1, is not tried). Efficiency is shown through autocorrelation functions, not effective sample size per unit CPU time (run times are 7.7 vs 10.2 hours). The relevant alternative at the measurement error used in the application (ς=0.001, four shocks and four observables), where the COPF essentially reduces to an inversion filter, is not compared with the inversion filter or other proposal-improved filters. For the application, the standard deviation of the log-likelihood estimate at the posterior with M=150 is not reported. The text also contains a typo ('COPF… whereas the standard deviation for the COPF ranges from 3 to 5').
The comparison with the bootstrap filter is favourable but not on equal footing, and it does not test the setting actually used in the empirical work. The speed-up claim should be narrower.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Theorist; stance: MAINTAIN
The ARRA counterfactuals are computed at the MAP and at filtered shock means (ε_{t|t}), with no parameter, filtering or shock uncertainty and no smoothing. In Table 2 the MAP lies at or beyond the edge of the 90% HPD for several parameters (e.g. κ: MAP 0.17 vs HPD upper 0.17; ρd 0.97 vs 0.97; σd 0.0361 vs 0.0370; π_A: 3.34 vs 3.36), which suggests a skewed posterior or the upward noise in a PF-based mode. The statements that the ZLB 'only generates a modest increase' (≈0.8 vs 0.65) and that there was 'very little room' for monetary policy are given without error bands. The 'Fiscal + Monetary' column divides the output effect of both interventions by the fiscal ΔG, so it is not a government-spending multiplier. This compounds the interpretive gap. Finally, in ZLB quarters ε_R and the other innovations are not point-identified (the regime restricts only a linear combination, and 3 observables remain for 4 shocks), so the filtered 'negative monetary innovations' and the effect of zeroing them partly reflect the truncated-posterior and particle draws, not data-identified quantities.
The headline multiplier of about 0.8 and the conclusion about limited monetary room are point estimates built on partly unidentified shocks, with no sense of how uncertain they are.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: Theorist; stance: MAINTAIN
The Euler residual (12) is a sum of log-differences placed inside an expectation, so the condition E_t[R_c]=0 restricts an expectation of logs. The household's exact Euler equation (Appendix A.1) is 1=βE_t[exp(…)], which includes variance (Jensen) terms. The text and footnote 2 describe the Euler equation as log-linear. The model whose decision rules are 'pinned down by the nonlinear system of equilibrium conditions' is thus not exactly the one stated, and precautionary motives through consumption and inflation volatility are dropped, apart from the regime-switching channel. The effect on results is probably small but is not discussed.
One of the model's core equations is written in a log form that differs slightly from the exact condition derived in the appendix. This should be stated or corrected.
Severity: 3.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000013 / version 1

Originator: Theorist; stance: MAINTAIN
The ARRA shock is described inconsistently. The text and Appendix state δ_ARRA=0.0077, 'roughly 3.2σg', as a shock to the ĝ process. Appendix C writes ĝ_{t+h}=ρ^h σg ε with ε=0.0077, which would imply a 3.2 standardised shock only if ε were 3.2. Algorithm 2 subtracts δ_ARRA from the innovation ε_{g,T*}, which is in standard-deviation units. Equation (51) subtracts it from ĝ in level units. These are not equivalent and the actual shock size applied is ambiguous. The text also calls ĝ a 'demand shock process' in one place.
The size of the simulated stimulus is described in two incompatible units, so a reader cannot tell what was actually applied.
Severity: 2.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: CS_Expert; stance: MAINTAIN
The accuracy of the PLC decision rules relative to the model's true equilibrium is never assessed. Section 4 concedes the rules need not be accurate and do not improve asymptotically. All numerical illustrations (Section 6) simulate data from the PLC model itself, so the 'accuracy of the likelihood approximation' is only the Monte Carlo dispersion of the filter given the PLC model, not bias relative to the exact likelihood or the true model. No residual or Euler-error statistics, no comparison with the Chebyshev global solution (which motivated the PLC form), and no check of b-regime coefficients are reported. The coefficients are fit on a Smolyak grid spanning only the 10th–90th percentile range with equal weights. The ZLB region lies at the grid edge, yet the ZLB multiplier and the estimates depend on exactly these b-regime coefficients.
The paper shows its filter is precise for its own approximate model, but never shows the approximate model is close to the true model. The ARRA multiplier relies on that unchecked approximation.
Severity: 6.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: CS_Expert; stance: MAINTAIN
The solution step is under-specified and its robustness is undocumented. Missing items are the Smolyak level, the number of grid points relative to the roughly 16 unknowns, the solver and its tolerances, uniqueness or multiplicity of minimizers of the non-convex least-squares problem, and the handling of draws where the solver fails or c(ϑ)≤0. Only c(ϑ)>0 is checked. The solver is run tens of thousands of times in PMCMC, so failures or local minima would enter the posterior. The time split between solution and filtering is not reported.
Readers cannot tell how reliably the model solver converges for every parameter draw, or how long it takes, so the 'fast and desktop-feasible' claim cannot be reproduced.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000016 / version 2

Originator: CS_Expert; stance: NARROW
Several printed COPF expressions disagree with the appendix derivation and with each other. (47) has |ςI+Φη'A'Σu^{-1}AΦη|^{+1/2}, while the derivation gives exponent −1/2. The omitted ς^{(nη−ny)/2} is a θ-independent constant at fixed ς and equals 1 when ny=nη=4. (46) uses Φ0−Φ1 s_{t−1} where the transition implies +Φ1 s_{t−1}. (48)-(49) omit Φη in s̃. (A.6)-(A.7) use Σu^{-1} where (ςΣu)^{-1} is required, and D(b) uses νt(n). ζ is not divided by ‖φε(n)‖. The text says 'ς→∞' where ς→0 is meant. Σu is never specified. Because Φη depends on θ, an exponent-sign error in code would distort the posterior. Nothing in the paper, such as a Kalman-filter equivalence check in the linear limit or released code, lets a reader verify that the implementation is correct. The most likely reading is typographical errors.
Several formulas for the particle weights are misprinted, and one would distort the likelihood if coded as written. They are probably typos, but the paper gives no way to check, so they should be fixed and verified against the exactly known linear case.
Severity: 3.5; confidence: 7.5
Late: True; later valid response opportunities: 0

### I000017 / version 1

Originator: CS_Expert; stance: MAINTAIN
Filter performance is documented only at settings different from the estimation settings. The precision guidance (log-likelihood standard deviation about 1, M=250, ς=0.1) comes from Figure 2. The MCMC comparison uses M=150, ς=0.1. The empirical estimation uses M=150 and ς=0.001, a near-inversion regime where Case-4 particles (zero weight) and weight dispersion across particles can be severe. No standard deviations of ln p̂, ESS, zero-likelihood frequencies, or acceptance diagnostics are shown at ς=0.001 along the chain, and no sensitivity of the posterior to ς is reported. As ς→0 the COPF is the inversion filter with branch selection, yet no comparison with a deterministic inversion filter (cheaper, no pseudo-marginal noise) is given to justify particles. The text also states the COPF std is 1 and 'the COPF ranges from 3 to 5' (apparently BSPF), and Figure 2 uses M=250, not 150.
The accuracy checks were done under different settings than the real estimation. It is unknown whether the filter is reliable at the very small measurement-error level actually used, or whether a simpler inversion approach would do as well.
Severity: 5.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000018 / version 1

Originator: CS_Expert; stance: MAINTAIN
The efficiency claims ('drastically speeds up computations', 'significantly reduces persistence') rest on one chain per filter with different acceptance rates (30% versus 4%), different M (150 versus 1,000), and run times of 7.7 versus 10.2 hours. Wall-clock saving is about 25%. No effective sample size per unit time, multiple chains, convergence diagnostics (e.g. R-hat), or tuned BSPF (e.g. proposal scale tuned to its lower acceptance) are provided. The comparison is also at small measurement error, which is most favorable to the COPF. The 'seven times' saving applies only to equal-accuracy likelihood evaluation at ς=0.1.
The statistical-efficiency gains look real, but the claim of drastic speed-up is stronger than a single-chain comparison supports.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: CS_Expert; stance: MAINTAIN
The ex post fiscal analysis lacks uncertainty quantification and has internal inconsistencies. (i) Results use the MAP parameters and the mean filtered shocks, not the posterior. Averaging nonlinear counterfactual paths is not the same as taking one path from mean shocks. Filtered ε_t|t (not smoothed) from a particle filter need not reproduce the observed data when fed back through the nonlinear solution, and regime paths may differ. (ii) The units of δ_ARRA are inconsistent. The text and (51) treat 0.0077 as an increment to ĝ (3.2σg), but Algorithm 2 subtracts δ_ARRA from the standardized ε_g (N(0,1)), and Appendix A defines ε^ARRA=0.0077. (iii) The 'about 0.65' away-from-ZLB multiplier is not documented (no table or method). (iv) The 'fiscal only' versus 'fiscal+monetary' definitions are muddled: counterfactual versus baseline ε_R treatment is unclear. (v) Fixed parameters (η, ν) and the ZLB coding (rates of 0–25bp set to zero for 2009–2015) are not varied. Headline numbers (0.73–0.86) come with no bands, yet differences of a few hundredths are interpreted.
The multiplier of 0.8 is a single point calculation from one parameter value and averaged shocks, with unclear units for the ARRA shock and no error bands, so the conclusions about the ZLB and monetary room are not firmly supported.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000020 / version 2

Originator: CS_Expert; stance: MAINTAIN
The 'perfectly observed regime' filter makes the likelihood depend on a data-based regime classification and an asymmetric measurement model. In the b regime the interest rate is observed exactly (Dirac at c), while in the n regime it carries error ςΣu. The ZLB regime is coded for 2009:Q1–2015:Q4 by rounding 0–25bp rates to zero. Rates just above that threshold are treated as non-binding with certainty. The mixed-dimension density is valid when the regime is truly known, so the dimension difference is not itself an error. The concern is that the coding is a measurement choice with no sensitivity analysis. Near-zero quarters could be misclassified. In the b regime the interest rate has no measurement error, while the n regime allows error (ς=0.001). When the coded regime is inconsistent with what the model's states imply (Cases 2 and 4 in the small-ς limit), particles receive zero or tiny weight, which can drive the likelihood estimate to zero or to high variance. No alternative coding, and no allowance for measurement error on the rate in the b regime, is examined.
The method treats the data as telling exactly which quarters were at the zero bound, using a rounding rule for near-zero rates. If a few quarters are coded wrongly, the likelihood can be very sensitive, and the paper does not check this.
Severity: 3.5; confidence: 4.0
Late: False; later valid response opportunities: 2

### I000021 / version 1

Originator: Econometrician; stance: MAINTAIN
The definition of the ex post multiplier is not shown to isolate the exogenous fiscal impulse. The model has G_t = (1 - 1/g_t) Y_t (eq. 6), so government spending is a fraction of output. The paper computes mu_H = sum(Y^o - Y^C) / sum(G^o - G^C) from the intervention and no-intervention paths. Removing the ARRA shock changes g, and it also changes Y endogenously. The denominator G^o - G^C therefore contains both the exogenous change in g and a mechanical term (1 - 1/g) * (Y^o - Y^C). With g* about 1.27, the spending share is about 0.21. If that term is included, 1/mu = share + 1/mu_standard, so a reported 0.8 would correspond to a multiplier of roughly 0.95-1.0 on an exogenous-spending definition. The same adjustment applies, with a possibly different size, to the 0.65 comparison, so the 0.8-vs-0.65 contrast and the claim that the ZLB adds only 'a modest increase' depend on a convention that is not documented. The manuscript does not state whether the denominator holds the share or the level of spending fixed, whether the calculation is in levels with the trend A_t, or how the 0.65 is computed. Appendix C also calibrates the shock through a log-linear mapping of the spending-to-output ratio rather than a spending level.
In the model, government spending is a fixed share of output. When the stimulus raises output, 'government spending' rises too, which inflates the denominator of the multiplier. The reported 0.8 and the comparison with 0.65 may therefore not measure what readers expect, and the paper does not say how the ratio was computed.
Severity: 4.0; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000022 / version 1

Originator: Theorist; stance: MAINTAIN
The ex post 'dollar-for-dollar' multiplier uses the denominator Σ(G^o − G^C). In the model, G_t = (1 − 1/g_t)Y_t (eq. 6), so government spending is a share of output and moves endogenously with Y. The denominator therefore contains the induced spending (1 − 1/g)ΔY, with G/Y = 1 − 1/1.27 ≈ 0.21 at the estimated g*. It is not only the exogenous ARRA increment. Write μ = ΔY/ΔG_total and ΔG_total = ΔG_exog + 0.21·ΔY. Then ΔY/ΔG_exog = μ/(1 − 0.21μ). For μ ≈ 0.8 this is about 0.96, a large change. This is an approximate, illustrative calculation. It ignores cumulation over horizons and the monetary arm. The headline level of about 0.8, the comparison with about 0.65, and the comparison with the literature all depend on this convention, and the paper does not say which one is used. The same issue affects the 'Fiscal + Monetary' column, where ΔY also reflects removal of the monetary shocks.
In the model, government spending is a fixed share of output, so when output rises measured spending rises too. Dividing by that total spending probably understates the multiplier. A multiplier based only on the ARRA increment could be nearer 1 than 0.8.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000023 / version 1

Originator: Theorist; stance: MAINTAIN
The paper gives two incompatible readings of the PLC rules. Under the first they approximate the true equilibrium decision rules. Under the second they describe boundedly rational behaviour, which would make accuracy against the global solution beside the point. The second reading is only sketched. It has no behavioural micro-foundation and no argument that the equal-weight sum of squared residuals over a θ-dependent, percentile-scaled Smolyak grid describes agents' behaviour. Under it, the grid design, norm weights and scaling become behavioural assumptions that drive the estimates and the counterfactual multiplier. The ARRA experiment also changes the fiscal process while holding the agents' rules fixed in this reduced form, and the paper does not discuss whether the rules should respond. The bounded-rationality interpretation therefore cannot replace the accuracy validation that the first reading requires, and it sits uneasily with the policy conclusions.
The paper says its simplified decision rules are either an approximation to the true model or a description of less-than-fully-rational agents. The second reading is not developed. It cannot excuse skipping accuracy checks, because then the numerical grid choices effectively become part of the behavioural assumptions.
Severity: 3.0; confidence: 4.5
Late: False; later valid response opportunities: 2

### I000024 / version 1

Originator: CS_Expert; stance: MAINTAIN
The multiplier's denominator is not clearly an exogenous-spending change. Government spending is defined as G_t=(1−1/g_t)Y_t (eq. 6), so G moves mechanically with output. The reported µ_H = Σ(Y^o−Y^C)/Σ(G^o−G^C) uses the observed-minus-counterfactual difference in G. That difference contains the exogenous ARRA component, 1/g^C−1/g^o times Y, plus an induced component of about (1−1/g)·ΔY. With g*≈1.27 (Table 2), G/Y≈0.21. If ΔG is computed from eq. (6), a reported ΔY/ΔG=0.8 implies ΔY/ΔG_exog≈0.8/(1−0.21×0.8)≈0.96. This is roughly 20% higher and would change the comparison with the 0.65 benchmark and with other studies. The text never says which G is used, the denominator is written with 'G^0', and the benchmark computation for 0.65 is not documented. 'Dollar-for-dollar' is asserted but the conversion from log-deviation ĝ and detrended y to dollar levels is not shown. The 'fiscal + monetary' column is also divided by the same fiscal ΔG, so the two rows are not comparable as multipliers of the same object.
In the model, government spending is a fixed share of output, so spending rises when output rises. If the 0.8 divides the output gain by the total change in spending, rather than by the stimulus alone, the true stimulus multiplier could be noticeably larger, and the comparison with 0.65 is unclear.
Severity: 4.0; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000025 / version 1

Originator: CS_Expert; stance: MAINTAIN
The timing figures cannot be reconciled and the cost breakdown is not reported. Section 6.1 gives 2.6 s per COPF likelihood evaluation at M=250 and 1.8 s for the BSPF at M=1,000. Scaling the COPF linearly to M=150 gives about 1.6 s per filter run. Section 7.1 reports 13:27:23 for 55,000 draws, about 0.88 s per draw, and this includes solving the PLC model. Section 6.2 reports 7:39:20 (COPF) and 10:10:27 (BSPF) without giving the number of draws, so per-draw costs and the solution/filter split cannot be recovered. Possible explanations are that the known-regime filter is cheaper, that the code, hardware or ς differ, or that cost is not linear in M. None is stated. The 'seven times' and 'drastically speeds up' claims, and the 'desktop-feasible' claim, therefore cannot be checked from the paper.
The reported run times do not add up in an obvious way across sections, and the number of MCMC draws behind the speed comparison is not given, so the speed claims cannot be verified.
Severity: 2.5; confidence: 4.0
Late: False; later valid response opportunities: 2

## Availability and diagnostics


## Usage

Calls: 14; attempts: 14

Total tokens: 1585278

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
