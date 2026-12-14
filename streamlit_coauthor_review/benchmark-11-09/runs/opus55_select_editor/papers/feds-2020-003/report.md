# exp-12 review: COMPLETE

Run: 20261107_015611_cba34a7e98
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A valuable, transparent first full-information estimation of the finite-horizon NK model. It credibly shows that learning-driven endogenous trends fit U.S. data about as well as exogenous trends and far better than trendless rivals, with a modest rule-matched edge over Angeletos–Lian and Hybrid. The headline goes further than the design supports in four places:
- the RE and long-horizon rejection is confounded with the trend mechanism, since Exog. Trends at ρ=1 fits as well;
- the largest margins depend on a rule feature and on trendless rivals;
- endogenous persistence is not decomposed from near-unit-root shocks;
- the horizon-distribution and forward-guidance statements are unsimulated, model-implied extrapolations, and the near-term direction depends on the benchmark.
The stated modified Taylor principle is only sufficient relative to the paper's own appendix, and several numerical and notational slips need fixing. Novelty is medium (empirical) and low (methodological, theoretical, policy); insight is medium. Repair is substantial but stays within the existing model and data.

## Rationale

Overview. This is the first full-information Bayesian estimation, by SMC, of Woodford's finite-horizon (FH) NK model on 1966–2007 U.S. data. It is clearly organised around a block-recursive cycle/trend structure and compared against a broad set of benchmarks: Forward, Exogenous Trends, Hybrid habit/indexation, Angeletos–Lian and representative-agent FH variants. The authors report results that cut against their own story: the k=1 representative agent fits better, and Exog. Trends fits slightly better than FH-φ̄. All three reviewers independently judged the paper RESUBMIT with repair scope 2. Both debate rounds completed for every persona, no issue was retracted, and nothing in the record suggests a different verdict. The disagreements concern how large particular problems are, not the overall judgment.

Soundness: what holds. The qualitative fit ranking survives scrutiny. Any specification with a low-frequency component dominates the trendless Forward model by roughly 28–39 log points. The rule-matched FH-baseline (φ̄=φ, so its rule reduces to an ordinary Taylor rule) still leads Angeletos–Lian by about 3.5, Hybrid by about 9 and Forward by about 28. Argument A000003 corrected an over-broad reading of the 'like-for-like' concern, and the current versions of I000002, I000012 and I000018 all concede this. The core supported finding is therefore that learning-driven endogenous trends are empirically competitive with flexible exogenous trends and beat trendless rivals.

Soundness: the central interpretive gap (I000001). The abstract says FH outperforms rational-expectations NK models, and the introduction says the data reject long horizons. Neither claim isolates finite horizons. In the model ρ<1 is the only source of trends: the manuscript itself says trends collapse to constants as ρ→1. The relevant ρ=1 comparator with trends, Exog. Trends, fits at least as well (−712.52 vs −714.59). A plug-in calculation in the record (A000006/A000014) puts the learning block's trend persistence at about 0.96, close to the AR coefficients Exog. Trends imposes. This is consistent with a near tie driven by having any trend component. That calculation is at posterior means only, a limitation the reviewers acknowledge. The decisive missing test is an FH cycle block with ρ free combined with exogenous trends. The issue narrows the headline but does not remove the contribution.

Soundness: benchmark asymmetries and fit reliability (I000002, I000012, I000018, I000004, I000024). The largest quoted margins belong to FH-φ̄. Its belief-dependent rule intercept is worth about 11 log points and is offered to no rival. No Hybrid or Angeletos–Lian model is given trends, a time-varying target or smoothing. The lagged-rate result in footnote 12 is reported without numbers. Several further points weaken the close comparisons in particular:
- No prior-sensitivity analysis of the MDDs is reported.
- Prior informativeness differs across models.
- Two benchmarks (Exog. Trends and Hybrid) have κ collapsed at 0.00 near a prior singularity.
- Hybrid has poor SMC efficiency (Neff 35–138 for several parameters) under baseline sampler settings.
The close comparisons affected are the 3.5-point edge over Angeletos–Lian (about 33:1 odds) and the 2-point gap to Exog. Trends. The large gaps to Forward are not plausibly overturned.

Soundness: persistence attribution (I000003, I000013, I000020, I000025). The claim of persistence 'without habit or indexation' is not backed by a decomposition. Demand and policy shocks remain near unit root (≈0.97–0.98, versus 0.71 for i* in Forward). The policy-shock persistence near 0.97–0.99 in most models may stand in for omitted smoothing or target drift. The trend recursion acts as a long distributed lag of past data. Trend-block eigenvalues and Q at the posterior are never reported. These limit the mechanism interpretation; they do not invalidate the fit.

Soundness: horizon and policy claims (I000005, I000015, I000019, I000011, I000021, I000028, I000008). The '50% plan one quarter / under two years' statements rest on an imposed exponential distribution. The k=1 model fits better, and ρ ranges from 0.46 to 0.69 across variants. The abstract's forward-guidance sentence follows from eq. (7) with weights −σρ^s, and its direction depends on the horizon:
- Effects of distant promises are clearly dampened.
- Near-term effects are larger than in the estimated Forward model, because σ≈3.6–3.7 versus 0.45.
- The crossover depends on the benchmark: about T≈16 quarters against Forward, about 3–4 quarters against Exog. Trends.
No posterior-draw simulation is run. Extrapolating from a pre-2008, no-forward-guidance sample to announced paths is untested, and footnote 2 itself raises imperfect credibility as a rival explanation. Reviewers differed modestly on severity, about 4–5. A000002 and A000009 framed this as correctly signed for the forward-guidance-puzzle case, which supports treating it as a substantial rephrasal plus a missing simulation rather than a refutation. The 'fell behind the curve' narrative is a shock decomposition at posterior means under a constant-parameter rule. It carries no uncertainty bands, does not document initial conditions and is not a counterfactual (I000028, I000008). Weak identification of the Phillips-curve block (κ≈0.01–0.04, σ_y* up to about 17) qualifies the supply-shock stories (I000014).

Soundness: analytical and local defects. The stated modified Taylor principle (eq. 20) is presented as necessary and sufficient. It does not match the paper's own Appendix A.1/A.2 algebra, which yields Δ>0, i.e. φπ+((1−βρ)/κ)φy+(1−βρ)(1−ρ)/(κσ)>ρ (I000010). I re-checked det M=β/δ and the trace expression, and the reduction is correct. Eq. (20) is therefore only sufficient. The claim that trend stability depends only on 0<γ<1 is also incomplete, because the trend transition depends on Q. Practical impact is small: estimation is numerical, and the estimates appear to satisfy both conditions. It is nonetheless an error in the paper's own stated theoretical extension. Local slips are also confirmed:
- the 'eight trillion to one' / 20–30 log points attributed to FH-φ̄, whose gap to Forward is about 39;
- the Sec. 5.1 sum (≈2, not ≈1, so about 4.4×, not 9×);
- 1.5 vs 2.14 for φπ;
- the Q and ỹ definitional inconsistencies;
- label inconsistencies.
These are covered by I000009, I000017, I000022 and I000026. The survey-expectations validation is visual only and is not run for the Exog. Trends trend (I000007, I000016). The parsimony framing counts shocks rather than parameters, 17 vs 19 (I000023, I000027).

Issues raised late or not tested in debate. Several current versions were revised in round 2 or POST without further peer engagement: I000004, I000006, I000011, I000012 and I000019. In each case the revision narrowed the claim, for example I000006 dropped the 'data reject ρ=λ=ρ_f' reading after A000007. I000029, on subsample robustness given that Fig. 3 shows the FH preference emerging from 1979, was raised in POST as an extension and was never debated. I treat it as optional robustness, not a defect.

Novelty. Reviewers agreed, and I concur:
- Empirical: MEDIUM. A first likelihood-based estimate of a new behavioral NK class with an informative, honestly reported near tie.
- Methodological: LOW. Standard SMC/MDD tools plus a belief-dependent rule intercept.
- Theoretical: LOW. The model is Woodford's; the extension adds a modified Taylor principle, itself mis-stated, and closed-form Q and Λ.
- Policy: LOW. The forward-guidance and historical-policy claims are model-implied, with no simulations.

Insight: MEDIUM. The block-recursive exposition makes transparent how short horizons plus slow learning generate low-frequency movement. Including Exog. Trends is a well-chosen test. The paper does not then separate learning from shock persistence, or horizons from the trend mechanism.

Repair scope: level 2. The model, data and machinery stay. Repair needs additional estimations within the design (an FH cycle with exogenous trends, trend-augmented rivals, prior sensitivity), a persistence decomposition, posterior-draw forward-guidance simulations, a corrected determinacy and stability analysis, and a narrower headline. This is meaningful work, but it remains the same paper.

## Author letter

Dear authors,

Thank you for a careful and transparent paper. Bringing Woodford's finite-horizon model to U.S. data with full-information Bayesian methods is a worthwhile contribution. Reviewers valued several features in particular:
- the block-recursive cycle/trend exposition;
- the breadth of benchmarks;
- the expanding-sample MDD comparison;
- your candour in reporting that the k=1 representative agent and the exogenous-trends model fit at least as well as your preferred specification.

The record supports a clear finding: learning-driven endogenous trends are competitive with flexible exogenous trends and dominate trendless rational-expectations and behavioral NK rivals. Even with the policy rule matched (FH-baseline), the FH model leads Angeletos–Lian, Hybrid and Forward.

The main concerns are about interpretation and supporting analysis.

1. Headline claims. In your model ρ<1 is the only source of trends, and the ρ=1 Exog. Trends model fits slightly better. Neither the 'outperforms RE models' statement nor the 'rejection of long horizons' isolates finite planning horizons. Estimating an FH cycle block with ρ free together with exogenous trends would settle whether short horizons, rather than any trend component, are needed.

2. Like-for-like comparisons. The largest margins belong to FH-φ̄. Its belief-dependent intercept (about 11 log points) is offered to no rival, and no rival has trends or smoothing. Please:
- report the rule-matched FH-baseline margins as primary;
- estimate Hybrid and Angeletos–Lian with trends or a time-varying target;
- report the footnote-12 lag-rule numbers;
- provide prior-sensitivity analysis of the MDDs;
- address benchmark reliability, namely κ≈0 at the prior boundary and the low Hybrid effective sample sizes.

3. Persistence. Please decompose persistence into learning-driven and shock-driven components. Report the trend-block eigenvalues and Q at the posterior, and compare impulse responses with VAR evidence quantitatively. Demand and policy shocks remain near unit root.

4. Horizons and forward guidance. By eq. (7), with your estimated σ and ρ, distant promises are dampened but near-term rate changes have larger effects than in the estimated Forward model, and the crossover depends on the benchmark. Please:
- run forward-guidance experiments over posterior (ρ, σ) draws against both Forward and Exog. Trends;
- state the horizon range over which dampening holds;
- qualify the horizon-distribution shares, given the imposed exponential form, the k=1 result and the sensitivity of ρ across variants;
- acknowledge the pre-2008 sample and the imperfect-credibility alternative you cite in footnote 2.

5. Historical policy narrative. The 'fell behind the curve' interpretation is a shock decomposition under a constant-parameter rule. Please either support it with a rule or learning-gain counterfactual, with parameter uncertainty and subsample checks, or present it as model-conditional. Also document how the belief intercepts are initialised.

6. Analytical corrections. From your Appendix A.1 matrix M, the determinacy condition reduces to Δ>0, i.e. φπ+((1−βρ)/κ)φy+(1−βρ)(1−ρ)/(κσ)>ρ. Eq. (20) omits the last term and is therefore sufficient, not necessary. The trend-block stability region also depends on Q, and hence on ρ, σ and the long-run coefficients, not only on γ. Please also fix:
- the 'eight trillion to one' statement relative to the 39-point gap;
- the Sec. 5.1 arithmetic (about 4.4×, not 9×);
- the 1.5 vs 2.14 reference;
- the Q and ỹ definitions;
- the Exog. Trends specification;
- model labels.

We look forward to a revised version.

## Revision path

1. Reframe the abstract and introduction. Claim that learning-based endogenous trends are competitive with exogenous trends and beat trendless benchmarks. Remove or qualify 'outperforms RE models' and 'rejects long horizons'.

2. Estimate an FH cycle block with ρ free plus exogenous trends, and Hybrid and Angeletos–Lian with trends or a time-varying target. Report rule-matched FH-baseline margins as the primary comparison and FH-φ̄ separately. Report the lagged-rate rule results with numbers.

3. Provide prior-sensitivity analysis of the MDD ranking, and re-run the Hybrid and Angeletos–Lian benchmarks with enlarged sampler settings. Discuss κ≈0 boundary posteriors. Fully specify how the exogenous trends enter the Exog. Trends model and its rule, and correct the parsimony framing (17 vs 19 parameters).

4. Report a persistence decomposition (learning versus shock contributions), trend-block eigenvalues and Q across posterior draws, and a quantitative comparison of impulse responses with VAR evidence.

5. Run forward-guidance simulations over joint (ρ, σ) posterior draws against Forward and Exog. Trends. State the horizon range over which dampening holds and propagate uncertainty in ρ. Qualify the horizon-distribution interpretation using the k=1 result. Discuss regime dependence and imperfect credibility.

6. Add uncertainty bands and initial-condition documentation to the shock decompositions. Either run a policy-rule or learning-gain counterfactual for the 1970s, or label the narrative model-conditional. Discuss the weak identification of the Phillips-curve block.

7. Quantify the survey-expectations comparison, including for the Exog. Trends trend and a simple moving-average benchmark.

8. Correct eq. (20) to the Δ>0 condition and add a trend-stability region. Fix the odds/log-point mismatch, the Sec. 5.1 arithmetic, the φπ reference, the Q and ỹ definitions and the labels.

9. Optionally, add a post-1984 subsample comparison.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The paper is a competent, transparent structural estimation exercise with a real but bounded empirical contribution. The central evidence is a marginal-likelihood ranking. Its interpretation is too strong in three ways. (a) The finite-horizon advantage over rational-expectations models arises only against models without trends, and the ρ=1 Exog. Trends model fits at least as well. (b) Hybrid NK and Angeletos-Lian are handicapped benchmarks. (c) Persistence is not decomposed, and the estimated shocks are close to unit roots. The planning-horizon and forward-guidance interpretations are also not identified from aggregate data. Numerical inconsistencies in the odds statements should be fixed. These problems call for substantial re-analysis and a narrower headline, but they do not destroy the project.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimation uses standard Bayesian DSGE/SMC tools. The new ingredients are the time-varying policy intercept, the modified Taylor principle, and the algebra of the trend–cycle system. These are modest extensions of Woodford's framework. |
| empirical | MEDIUM | The paper provides what appears to be the first likelihood-based estimates of the FH model, including posteriors for ρ, γ and the trend/cycle policy coefficients. It also offers a cross-model fit comparison with trend and behavioral rivals. The advance is useful but bounded by benchmark design and weak identification of the interpretive parameters. |
| theoretical | LOW | The theory is Woodford (2018). The modified Taylor principle and the closed-form Q/Λ matrices are incremental derivations. |
| policy | LOW | The policy implications are the dampened forward-guidance effect and a 'fell behind the curve' narrative. Both are inferred from the model rather than identified from policy-relevant variation. The forward-guidance implication is not tested. |

Insight: MEDIUM — The trend–cycle block-recursive structure, in which cycle is independent of trends but trends depend on the cycle and on policy, clarifies how a behavioral model can generate low-frequency persistence. The comparison with exogenous trends makes this point transparent. The paper does less to explain why the data prefer the FH restrictions over rival behavioral restrictions, or to separate endogenous from shock persistence.
Repair scope: 2 — The data and model can stay. The work needed is a fairer set of benchmarks (Hybrid NK and Angeletos-Lian with trends, rate smoothing), prior-sensitivity analysis, a persistence decomposition, a quantitative validation against survey expectations, and a narrowed headline claim. All of this is substantial but within the existing design.
Revision path: (1) Narrow the headline: the evidence supports endogenous trends being competitive with exogenous trends, not that finite horizons (ρ<1) are needed. (2) Add benchmarks of equal flexibility: Hybrid NK and Angeletos-Lian with exogenous trends or time-varying inflation targets, and an inertial policy rule for all models, with the lag-rule fit reported. (3) Report prior-sensitivity of the MDDs, posterior predictive or autocovariance checks, and temper the Bayes-factor language; reconcile the 20-30 vs 39 log-point discrepancy. (4) Decompose persistence into endogenous and shock-driven components, and compare estimated impulse responses with VAR evidence. (5) Quantify the SPF validation and compare it against the Exog. Trends model's trend. (6) Test the ρ=λ=ρ_f restriction, for example by freeing λ and ρ_f in an FH-with-trends model. (7) Document initialization of the learning intercepts. Qualify the planning-horizon and forward-guidance interpretations, and consider out-of-sample forecast comparisons.

### Theorist: OK

Verdict: RESUBMIT
The empirical project is worthwhile and the model structure is coherent. Several central interpretive claims go beyond the evidence: that the better fit is due to endogenous persistence, that short horizons considerably dampen forward guidance, and that the planning-horizon distribution is identified. The analytical Taylor principle appears incomplete relative to the paper's own appendix. The comparison with rival models is confounded by differences in rule flexibility and trend treatment. None of this destroys the central finding that an FH model with a learned trend fits about as well as a model with three exogenous trends. It does require substantial re-analysis and recalibration of claims.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | MEDIUM | The paper builds an estimable state-space representation of the FH trend-cycle system, adds a time-varying policy intercept tied to trends, and uses SMC marginal likelihoods, including expanding-sample comparisons. These ingredients are useful but largely standard tools applied to a new model. |
| empirical | MEDIUM | This is the first reported estimation of the FH model on aggregate data. The paper reports posterior horizons and gains, a fit comparison against several benchmarks, and smoothed trend-cycle decompositions. The value is bounded by comparator confounds and weakly identified pieces such as κ and the supply-shock scale. |
| theoretical | LOW | The model, the trend-cycle decomposition and the learning rule come from Woodford (2018). The new theory is a modified Taylor principle, some analytical expressions for Λ and Q, and comparative statics. The Taylor condition as stated appears incomplete. |
| policy | LOW | The policy content is the estimated rule (more aggressive response to trend inflation) and the historical narrative. Policy-relevant counterfactuals, especially forward guidance, are asserted but not computed from the estimated model. |

Insight: MEDIUM — The block-recursive trend/cycle structure, with a cycle independent of beliefs and trends fed by the cycle through a rule-dependent matrix Q, is clearly exposited. The historical story is a good use of that structure: 'behind the curve' in the 1970s because the policy response to trend inflation was too slow, and the Volcker disinflation driven by policy shocks. The paper under-explains what the 'endogenous' persistence actually is. It is a geometric distributed lag on past inflation and output, and it inherits persistence from the highly persistent exogenous shocks. It also under-explains the ρ-σ trade-off.
Repair scope: 2 — The fixes are mostly re-derivation and reframing: the Taylor condition, the numerical slips, and the claims about persistence and forward guidance. The model comparison needs a few additional estimations within the existing design: a prior-sensitivity check, the policy rule extension applied to rival models, a hybrid model with trends, and a forward guidance experiment at the posterior. The core design survives.
Revision path: (1) Re-derive the determinacy condition for the cyclical block, reconcile it with the Δ in Appendix A.2, and state the trend-block stability condition in terms of the eigenvalues of (1-γ)I+(1-ρ)γQ. (2) Make the model comparison like-for-like: give the Angeletos-Lian, hybrid and Forward models the same rule flexibility, estimate a hybrid or Forward model with trends, and report prior sensitivity of the MDD ranking. (3) Report the ρ-σ posterior correlation and compute a forward guidance experiment at posterior draws before claiming dampening. (4) Reframe 'endogenous persistence' to acknowledge the geometric lag structure and the near-unit-root exogenous shocks. Show impulse responses that hold the shock persistence fixed, and compare quantitatively with identified VAR responses. (5) Discuss the κ≈0 and large σ_y* issues and qualify the shock narratives. (6) Qualify the planning-horizon distribution in light of Table 4 and the sensitivity of ρ across variants. (7) Correct the numerical and notational inconsistencies.

### Policymaker: OK

Verdict: RESUBMIT
The empirical exercise is useful and well executed technically. However, the headline claims go beyond what the comparisons support. The FH specification that wins by a large margin includes an author-introduced trend-sensitive policy rule that the benchmarks lack, and the data cannot separate FH-endogenous trends from exogenous trends (the exogenous-trends model fits about 2 log points better). The policy-relevant interpretation of the horizon estimates (weak forward guidance, a distribution of horizons) rests on a weakly identified, specification-sensitive ρ in a pre-ZLB sample. The persistence claimed as endogenous coexists with shock processes of near-unit persistence. Repair is within the current framework, but the framing needs to be narrower.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimation applies standard Bayesian SMC to a non-standard linear state-space model. The new ingredient is an ad hoc extension of the policy rule with a belief-dependent time-varying intercept. There is no new econometric method. |
| empirical | MEDIUM | Bayesian estimation of the FH model on 1966-2007 U.S. data and a head-to-head marginal-likelihood comparison with several behavioral and hybrid alternatives are new facts. Their interpretation is limited by the benchmark asymmetries and weak identification of ρ. |
| theoretical | LOW | The model is Woodford's. The additions are the modified Taylor principle, explicit trend-cycle matrices, and the observation that trend-cycle correlation is theory-restricted. These are bounded extensions. |
| policy | LOW | The policy content is mostly suggestive: dampened effects of future policy changes, and a narrative that policy fell behind the curve in the 1970s. Neither is tested directly, and both depend on the specification choices raised in the issues. |

Insight: MEDIUM — The paper clearly explains how finite horizons make the cycle independent of the trend while the trend inherits the cycle through slowly updated continuation values. It links this to persistence, a relaxed Taylor principle and the role of the long-run policy response. The economic interpretation of the fit is less well separated from the specification choices that drive it.
Repair scope: 2 — Like-for-like benchmark comparisons, prior and sample sensitivity, a closer look at identification of ρ, and rescoped policy claims all require substantial re-estimation. They can be done within the existing model, data and SMC framework.
Revision path: (1) Give all benchmarks the same policy-rule flexibility, for example a Forward model and Hybrid NK with a time-varying or persistent inflation-target intercept, and re-run the MDD comparison; report prior-sensitivity of MDDs. (2) Re-examine the degenerate or boundary posteriors (κ≈0 in Exog. Trends and Habit, high σ in FH) and explain what drives the ranking. (3) Report identification evidence for ρ (prior-versus-posterior overlap, profile or subsample estimates, post-1984 and pre-1979 splits) and show robustness to the lag-based rule and to alternative horizon distributions. (4) Rescope the policy conclusions: forward guidance is untested in a pre-ZLB sample, the exponential distribution of horizons is not identified, and the historical policy narrative depends on the persistent i* shock and a belief-dependent rule. Either add a direct test, such as using survey or forward-guidance-episode evidence, or reframe these as model-implied. (5) Formalize the external validation against survey expectations and the CBO gap. (6) Fix the numerical and text inconsistencies (the 20-30 versus 39 log point gap and the 'eight trillion' figure, the Taylor-principle formula, figure captions).

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
This is a technically competent and transparent estimation of a new class of behavioral NK model, and the authors report several results that cut against their own story. Its marginal-likelihood ranking holds up in qualitative terms: any model with a low-frequency component beats the trendless Forward model, and the rule-matched FH-baseline still leads Angeletos-Lian and Hybrid. The interpretation, however, goes beyond the design. First, the rational-expectations comparison that matters is Exog. Trends (ρ=1 with trends), which fits slightly better. The FH 'rejection of long horizons' is inseparable from its trend mechanism. Second, the largest margins belong to FH-φ̄, which has an extra rule feature, and rivals lack trends and are never given them. Third, persistence is not decomposed, and the shocks stay near unit-root. Fourth, the horizon-distribution and forward-guidance statements are model-implied extrapolations from a 1966–2007 sample. The forward-guidance sentence is correctly signed only for distant promises and depends on the comparator, because σ moves jointly with ρ. Several numerical and derivational slips (the determinacy condition, the odds statements, the Section 5.1 arithmetic) also need fixing. None of this removes the useful finding that learning-driven trends are empirically competitive with flexible exogenous trends. It does require re-analysis within the existing design and a substantially narrower headline, so RESUBMIT is appropriate.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | Estimation uses standard Bayesian DSGE tools (SMC, marginal-likelihood comparison). The new ingredients are an estimable linear Gaussian state-space form of the finite-horizon (FH) trend–cycle system and a belief-dependent time-varying policy-rule intercept. Both are modest extensions of existing work, and no new inference method is introduced. |
| empirical | MEDIUM | This appears to be the first likelihood-based estimation of the FH model on U.S. aggregate data. It reports posteriors for ρ, γ and the long-run rule coefficients, and compares marginal likelihoods against Angeletos-Lian, a hybrid habit/indexation NK model, an exogenous-trends model and representative-agent variants. The paper also reports unflattering results, such as the k=1 and Exog. Trends models fitting better. The advance is useful but bounded: benchmarks are not like-for-like, ρ is weakly pinned down, and prior sensitivity is not examined. |
| theoretical | LOW | The model, the learning rule and the trend–cycle decomposition are Woodford (2018). The additions are a modified Taylor principle and closed-form Λ and Q matrices. The paper's own Appendix A.2 definition of Δ implies that the stated determinacy condition omits a positive term, so even this extension is incomplete. |
| policy | LOW | The policy content is the claimed dampening of forward guidance and a 'fell behind the curve' narrative. Both are model-implied: no forward-guidance simulation or rule counterfactual is run, and the sample ends in 2007. The estimated rule (φ̄π≈2 against φπ≈1) is of some interest but is not tested for stability across regimes. |

Insight: MEDIUM — The block-recursive structure is clearly exposited: the cycle is independent of beliefs, while the trends are fed by the cycle through a rule-dependent matrix Q. It also shows how a behavioral model can generate low-frequency persistence and reinterpret the Great Inflation as drifting trend beliefs. Including Exog. Trends makes it possible to ask whether learning or trend flexibility does the work. The paper does not carry this through. It does not separate learning-driven persistence from the near-unit-root shocks (ρ≈0.97). It does not report the trend-block eigenvalues. And it does not reconcile its 'rejection of long horizons' with the ρ=1 Exog. Trends model that fits at least as well.
Repair scope: 2 — The model, data and SMC machinery can stay. Repair requires additional estimations within the same design: trend-augmented and rule-matched rivals, an FH cycle with exogenous trends (ρ free), prior-sensitivity of the MDDs, a persistence decomposition, and a forward-guidance simulation at posterior draws. It also requires a corrected determinacy condition and a narrower headline claim. This is substantial but not a different paper.
Revision path: (1) Narrow the headline. The evidence supports learning-based trends being competitive with ad hoc exogenous trends, and beating trendless rivals. It does not show that finite horizons (ρ<1) are required, because ρ<1 is the only source of trends. (2) Estimate an FH cycle block with exogenous trends (ρ free), and Hybrid NK and Angeletos-Lian with trends or a time-varying target. Give all models the same rule flexibility, report the lag-rule fit from footnote 12, and fix the benchmark specification (the κ≈0 boundary, the under-specified Exog. Trends rule, sampler efficiency). (3) Report prior-sensitivity of the MDD ranking, posterior predictive or autocovariance checks, and subsample or post-1984 comparisons. Scale the 'eight trillion to one' language and reconcile the 30 vs 39 log-point mismatch. Be explicit about which headline margins apply to FH-φ̄ and which to the rule-matched FH-baseline (3.5 over Angeletos-Lian, about 9 over Hybrid, 28 over Forward). (4) Decompose persistence into learning-driven and shock-driven parts, report the trend-block eigenvalues and Q at the posterior, and compare impulse responses quantitatively with VAR evidence. (5) Run a forward-guidance simulation at posterior (ρ, σ) draws against more than one RE benchmark and state the horizon range. Qualify the planning-horizon distribution given the k=1 result and the sensitivity of ρ across variants. (6) Quantify the survey-expectations validation, including against the Exog. Trends trend. (7) Add uncertainty bands and initial-condition documentation to the shock decomposition, and present the historical narratives as model-conditional. (8) Correct the determinacy condition (the omitted (1−βρ)(1−ρ)/(κσ) term), the Section 5.1 arithmetic, the Q and ỹ definitions, and the labels.

### Theorist: OK

Verdict: RESUBMIT
The project is a worthwhile, transparent first estimation of Woodford's finite-horizon NK model, with honest reporting of unflattering results (k=1 fits better, Exog. Trends fits slightly better). The debate narrowed several claims. The rule-matched FH-baseline still beats all behavioral and hybrid rivals, so the ranking does not hinge on the extra rule intercept. The Angeletos-Lian parameter differences are not evidence against the ρ=λ=ρ_f restriction, because that model lacks a trend block. Forward-guidance dampening holds for promises beyond about three quarters, or for multi-year horizons relative to an RE benchmark with trends. It does not hold for near-term changes relative to the Forward model, and it needs a posterior simulation. The core weaknesses stand. The abstract's rational-expectations and planning-horizon conclusions are confounded by the absence of trends in the comparator, and the Exog. Trends model (ρ=1) fits as well. The horizon distribution and its policy implications rest on an imposed exponential form and a weakly pinned-down ρ. The stated Taylor condition contradicts the paper's own Appendix A.2. Persistence is not decomposed from near-unit-root shocks. None of this destroys the competitive-fit finding, but a substantial re-analysis and a narrower headline are needed.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | Estimation uses standard Herbst–Schorfheide SMC on a linear Gaussian state-space system. The new ingredients are the belief-dependent policy-rule intercept, the closed-form trend-cycle matrices and the expanding-sample MDD plot. These are modest extensions of existing tools. |
| empirical | MEDIUM | This is a first likelihood-based estimation of the finite-horizon NK model, with posteriors for ρ, γ and the trend/cycle rule coefficients. It also offers a multi-benchmark MDD comparison and a trend-cycle decomposition. Even with matched rules, FH-baseline beats Angeletos-Lian (3.5 log points), Hybrid (about 9) and Forward (28). The near tie with Exog. Trends is an informative, honestly reported fact. The advance is bounded because the headline margins are partly driven by the extra rule feature and by the lack of trends in rivals. Identification of ρ and κ is also weak. |
| theoretical | LOW | The model, the trend-cycle block structure and the learning rule are Woodford's. The additions are a modified Taylor principle and closed-form Λ and Q. My re-derivation shows eq. (20) is only a sufficient condition relative to the paper's own Δ, so even the extension is partly flawed. |
| policy | LOW | The policy claims are that short horizons dampen forward guidance and that policy 'fell behind the curve' in the 1970s. Neither comes from a policy simulation or from policy-relevant variation. The forward-guidance sentence is correctly signed for distant promises but is stated without horizon or benchmark qualification. The historical narrative is a shock decomposition, not a counterfactual. |

Insight: MEDIUM — The block-recursive structure is clearly exposed: the cycle is independent of beliefs, and the trend inherits the cycle through (1−γ)I+(1−ρ)γQ. The paper links this to persistence, a relaxed Taylor principle and the role of the long-run rule coefficients. The comparison with exogenous trends is a useful test. The paper explains less well what drives trend persistence at the estimates. My plug-in calculation gives a trend eigenvalue modulus near 0.96, set by Q, σ and φ̄ and not by γ alone. It also does not separate learning-driven persistence from shock persistence, or discounting from the trend mechanism.
Repair scope: 2 — The model, data and design survive. Repair consists of a corrected determinacy and stability analysis, rival models with trends or time-varying intercepts, an FH-with-trends model that frees ρ, λ and ρ_f, prior-sensitivity checks, a persistence decomposition, a posterior-draw forward-guidance simulation, and narrower headline claims. This is substantial re-analysis within the existing framework.
Revision path: (1) Re-derive the cycle determinacy condition from Appendix A.1 and reconcile it with Δ: eq. (20) is sufficient, not necessary. State the trend-block stability region via the eigenvalues of (1−γ)I+(1−ρ)γQ in (ρ, φ̄, σ), and report the share of posterior draws satisfying it. (2) Narrow the headline. The evidence supports that learning-based trends are competitive with exogenous trends, and that FH beats trendless rivals. It does not show that finite horizons per se are required. Add an FH cycle with exogenous trends, or Exog. Trends with ρ free, to separate discounting from the trend mechanism. (3) Make rival models comparable: Hybrid and Angeletos-Lian with trends or a time-varying target, and a smoothing rule for all. Report FH-baseline (rule-matched) margins as the primary comparison, with FH-φ̄ separately. Add prior-sensitivity and predictive checks, and reconcile the 30 versus 39 log-point odds statement. (4) Run a forward-guidance experiment at posterior draws of (ρ, σ) against more than one benchmark (Forward and Exog. Trends), state the horizon range over which dampening holds, and qualify the policy claim given the pre-2008 sample and credibility alternatives. (5) Decompose persistence into learning-driven and shock-driven parts, and quantify the VAR comparison. (6) Fix the definition of cyclical output and ξ, the Q definition, the 9× versus about 4.4× arithmetic, and the 1.5 versus 2.14 figure. Specify the Exog. Trends rule and trend entry, and discuss κ≈0 and large σ_y*. (7) Describe the initialization of the belief intercepts, and present shock-decomposition narratives as model-conditional.

### Policymaker: OK

Verdict: RESUBMIT
The project is substantively valuable and technically careful in estimation. The central empirical finding is a bounded one: a finite-horizon model with learned trends fits far better than trendless rational-expectations and trendless behavioral rivals, and about as well as a rational-expectations model with exogenous trends. The rule-matched comparison already supports a modest FH advantage over Angeletos-Lian and Hybrid NK. The paper's policy-facing claims go beyond this evidence. The forward-guidance dampening is true only for distant promises and depends on the benchmark. It is not simulated, and ρ is wide and specification-sensitive. The 'fell behind the curve' narrative is a shock decomposition under a constant-parameter rule and is not a counterfactual. The rule requires the central bank to respond to latent private beliefs. The 1966–2007 sample cannot speak to forward-guidance regimes or to credibility. Persistence is not separated from the near-unit-root shocks, and an unreported lag-rule fit may mean policy inertia is absorbed in i*. None of this removes the core contribution, and the repairs are feasible within the existing framework. A resubmission with narrowed claims and the added simulations and benchmarks is warranted.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | Estimation uses standard SMC and marginal-likelihood tools on a linear Gaussian state space. The new ingredients are the belief-dependent policy-rule intercept and a closed-form trend–cycle system. The stated determinacy condition is not exactly consistent with the paper's own appendix. |
| empirical | MEDIUM | This is the first likelihood-based estimation of the finite-horizon model on U.S. data. It reports posteriors for ρ, γ and the trend/cycle rule coefficients, plus a cross-model fit comparison. Interpretation is bounded by benchmark asymmetries and by the near tie with the exogenous-trends model. The Exog. Trends benchmark is itself strained (κ≈0). |
| theoretical | LOW | The model and the trend–cycle theory are Woodford's (2018). The paper adds a modified Taylor principle and explicit Q and Λ matrices. These are incremental and not fully clean. |
| policy | LOW | The policy content is the forward-guidance dampening claim and the 'fell behind the curve' narrative. Neither is derived from a policy experiment or tested against policy-relevant variation. The dampening is real only for distant promises and depends on the benchmark and on the ρ–σ trade-off. The estimated rule requires the central bank to respond to latent private beliefs. The sample ends in 2007, before ZLB and forward-guidance episodes. |

Insight: MEDIUM — The block-recursive structure is clear: the cycle is independent of beliefs, and the trend is a slow-moving function of past cycles and policy. This gives a transparent account of how short horizons plus slow learning generate low-frequency movement. The comparison with exogenous trends is informative. The paper explains less well how much persistence comes from learning versus near-unit-root shocks. It also does not separate the trend mechanism from the horizon interpretation, nor trace what the ρ–σ trade-off implies for policy transmission.
Repair scope: 2 — The repair stays within the current model and data. It needs a few additional estimations: benchmarks with trends or inertia, an FH-with-trends model with ρ free, prior-sensitivity checks, and a posterior-draw forward-guidance and rule-counterfactual simulation. It also needs narrower claims on horizons, persistence and the historical policy narrative, and correction of the determinacy condition and the numerical slips.
Revision path: (1) Narrow the headline. The evidence supports 'learning-based endogenous trends are competitive with exogenous trends and beat trendless benchmarks', not 'finite horizons are required' or 'rational expectations is rejected'. (2) Add like-for-like benchmarks: Hybrid NK and Angeletos-Lian with exogenous trends or a time-varying target, and an FH cycle block with ρ free combined with exogenous trends. Report prior sensitivity of the MDDs. Present the matched-rule FH-baseline margins explicitly, and fix the 'eight trillion' versus 39-point inconsistency. (3) Run a forward-guidance experiment at posterior draws over the joint (ρ, σ) posterior. Show the horizon range over which dampening holds, against both the Forward and the Exog. Trends benchmarks. Discuss regime dependence of ρ and the imperfect-credibility alternative, and state that the sample is pre-ZLB. (4) Support the 'fell behind the curve' narrative with an actual rule or learning-gain counterfactual, with parameter uncertainty and subsample or regime checks. Discuss whether a central bank could observe or construct the belief-dependent intercept. (5) Decompose persistence into learning-driven and shock-driven parts. Address the near-unit-root policy shock as a possible stand-in for omitted smoothing, and report the lag-rule fit numbers. (6) Correct the determinacy condition so it matches Δ, state a trend-block stability region, and report eigenvalues across the posterior. Fix the arithmetic and definitional slips.

## Current issue record

### I000001 / version 1

Originator: Econometrician; stance: MAINTAIN
The claim that the FH model 'outperforms rational expectations versions of the NK model commonly used in empirical applications' and that the data reject long planning horizons does not isolate finite horizons. In the FH model ρ<1 is the only source of trends, since the trend matrix scales with (1−ρ) and the trends collapse to constants as ρ→1. The relevant RE benchmark is therefore the Exog. Trends model, which has ρ=1. It fits at least as well: log MDD −712.52 vs −714.59 for FH-φ̄ and −725.69 for FH-baseline. The large gap to 'Forward' (−753.63) thus reflects the absence of any low-frequency component rather than a rejection of RE or long horizons per se. The rejection of ρ near 1 is conditional on the FH-specific endogenous trend mechanism. The data show that learning-based trends are competitive with ad hoc stochastic trends, not that planning horizons are short.
The finite-horizon model beats the plain textbook model mostly because it can produce slow trends, and a rational model with simple added trends does equally well. So the data do not show that people have short horizons.
Severity: 6.3; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000002 / version 2

Originator: Econometrician; stance: MAINTAIN
The headline comparisons for 'FH outperforms other behavioral and hybrid NK models' mix a rule-matched comparison with a rule-unmatched one. The 15-point margin over Angeletos-Lian and 20-point margin over Hybrid belong to FH-φ̄, whose belief-dependent intercept (φ̄≠φ) is worth about 11 log points (−725.69 to −714.59) and is not offered to any rival. With the rule matched (FH-baseline, φ̄=φ), the margins are 28 over Forward, about 9 over Hybrid (−734.78) and only 3.5 over Angeletos-Lian (−729.22). The 3.5-point gap is about 33:1 odds, which is fragile given the absence of any prior-sensitivity analysis. Neither Hybrid NK nor Angeletos-Lian is estimated with exogenous trends or a time-varying inflation target, and the 'noticeably' worse lagged-rate fit (footnote 12) is reported without numbers and only for FH. The Hybrid posterior is also degenerate (κ≈0.00, ν≈0.87, a≈0.98). The matched-rule FH advantage over behavioral and hybrid rivals is therefore real but smaller than the headline, and it is not shown to arise from the FH microfoundations rather than from the presence of any trend component.
Against rival models using the same policy rule, the finite-horizon model wins by a modest margin (3.5 to 28 log points). The much larger margins quoted come from an extra policy-rule feature only the winner has. Rivals were also never given trends or interest-rate inertia.
Severity: 5.5; confidence: 6.8
Late: False; later valid response opportunities: 2

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
The claim that the FH model delivers persistence 'endogenously' and 'without habit or indexation' is not demonstrated with a persistence decomposition. The estimated FH models require exogenous shocks that are as persistent or more persistent than in the Forward model: ρ_ξ=0.98 vs 0.93, ρ_i*=0.97 vs 0.71, and only the supply shock is less persistent (0.53 vs 0.99). The impulse responses in Figure 4 are generated by a policy shock with AR coefficient ≈0.97, so part of the 'persistence' of responses is simply shock persistence. The illustrative Figure 1 uses a different calibration (ρ_i*=0.85, γ=0.5 or 0.05) than the estimated values. The paper does not compare estimated impulse responses against VAR-based evidence quantitatively. It also does not show autocovariances or variance shares attributable to learning dynamics versus shock persistence, and the hump-shaped response is not assessed formally.
The estimated model still leans on very persistent shocks, so it is unclear how much of the persistence truly comes from the finite-horizon mechanism.
Severity: 6.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000004 / version 2

Originator: Econometrician; stance: MAINTAIN
Marginal-likelihood inference is stated too strongly and is not checked for prior sensitivity or misspecification. Sampler standard deviations across runs measure only numerical error, not prior dependence. Priors differ in informativeness across models: informative Beta and Inverse-Gamma priors on the exogenous trends, uniform priors on ρ and γ. Several posteriors sit far from their priors (σ≈3.6–3.7 against a prior of 2±0.5, and σ_y* in the prior tail). Many shocks have near-unit-root persistence and the Forward posterior is bimodal, which suggests strain or misspecification. No prior-sensitivity analysis, posterior predictive check or out-of-sample forecast comparison is reported. Close comparisons, such as FH-baseline against Angeletos-Lian (3.5 points) and FH-φ̄ against Exog. Trends (2 points), are the ones most exposed to these choices.
The model ranking could change with different reasonable prior choices, and the paper never checks this. The closest comparisons are the most fragile.
Severity: 4.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The interpretation of ρ as a distribution of planning horizons ('about 50 percent of households and firms plan only the current quarter', 'horizons less than two years') and its implication for forward guidance are not identified from aggregate data. The geometric distribution ω_j=(1−ρ)ρ^j is imposed. Aggregate dynamics depend only on ρ, which enters as a discount factor on expectations (eqs. 4-5). The same reduced-form coefficient appears in Gabaix and Angeletos-Lian, and the representative-agent FH with k=1 fits better than the heterogeneous model (−710.57 vs −714.59, a gap of about 4 log points, described as 'slightly'). Moreover, the sample contains no variation in the horizon of policy commitments (1966-2007, no forward guidance), so the claimed damping of future policy changes is an extrapolation of the model's structure. The abstract's statements on horizons and forward guidance are therefore model-implied, not empirical findings.
The data pin down a discounting coefficient, not who plans how far ahead, and say little about how people would respond to promises about future interest rates.
Severity: 5.3; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000006 / version 2

Originator: Econometrician; stance: MAINTAIN
The FH model imposes ρ=λ=ρ_f, and the paper uses this to explain the link to Angeletos-Lian. The unrestricted Angeletos-Lian estimates (Table A-6: λ≈0.08 [0.01,0.22], ρ≈0.76, ρ_f≈0.86) are not evidence against the restriction. That model has no endogenous trend block, so its parameters also absorb low-frequency persistence, and ρ and ρ_f have wide bands. The gap is in the diagnostics. The paper neither estimates an FH-with-trends model in which λ and ρ_f are freed, nor an Angeletos-Lian model with trends. Readers therefore cannot tell whether the data support the ρ=λ=ρ_f restriction or only the trend mechanism. The Fisher-equation (money illusion) implication of λ=ρ is also left empirically unexamined.
The paper forces three discounting terms to be equal. It never tests whether the data accept this once trends are allowed. The rival model's different values are not a fair test because that model has no trends.
Severity: 3.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
The external validation of the model's trend inflation against survey long-run inflation expectations is informal. It is a visual comparison between smoothed (full-sample) model trends and a CPI-based series that is constructed from other surveys before 1991, while the model uses the GDP deflator. No correlation, level or regression statistic is reported, and the same comparison is not made for the Exog. Trends model, whose trend could match survey expectations equally well. Any slowly moving average of past inflation would also line up with survey expectations, so a match does not discriminate the FH mechanism. The model's trend is also an intercept of the marginal value function, not a literal inflation forecast. The one other external check (the CBO gap, correlation 0.65) shows notable disagreements the paper does not resolve, for example whether output was below potential in most of 1990-2007.
The match between the model's trend inflation and surveys is shown by eye only, and any smooth average of past inflation would look similar.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
The historical interpretations (policy 'fell behind the curve' in the 1970s; the Volcker disinflation driven by non-systematic policy tightening; the split between demand, supply and policy shocks) rest on smoothed shocks at posterior means from one model, without parameter uncertainty. The 'non-systematic' policy shock is nearly a random walk (ρ_i*≈0.97) and is observationally close to the persistent intercept φ̄·(trend), so the separation of systematic from non-systematic low-frequency policy is only weakly identified outside the model's restrictions. The treatment of initial conditions for the learning intercepts, which receive a separate contribution in Figure 9, is not described. The match of demand shocks with fiscal and balance-sheet narratives is anecdotal. The shock-decomposition story should be presented as model-conditional.
The story about why inflation rose and fell relies on one estimated model's labeling of shocks, and the policy shock is so persistent that it is hard to tell apart from the policy rule.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: Econometrician; stance: MAINTAIN
Several statements do not match the reported tables. (a) The 'eight trillion to one' odds (about 30 log points) are attributed to FH-φ̄, but Table 3 gives a 39-point gap versus Forward (−753.63 vs −714.59), implying odds near 10^16–10^17. The '20 to 30 log points' range fits FH-baseline (27.9) and FH-γ̃ (29.1) but not FH-φ̄. (b) The k=1 representative-agent model's 4-point advantage (−710.57 vs −714.59) is called 'slightly better', yet it also ranks above Exog. Trends (−712.52), which goes unremarked. The abstract's characterisation of FH relative to the exogenous-trends benchmark is affected. (c) The statement that essentially no posterior draws of ρ exceed 0.75 refers to FH-φ̄ only, while FH-γ̃ has Q95=0.85 and mean 0.69. (d) Model labels vary (FH-φ, FH-φ̄, FH-γ̃, 'FH-eγ'), and the notes to Figures 8–9 cite different variants.
Some sentences and labels in the results do not line up with the tables and should be corrected, in particular which model the quoted odds refer to.
Severity: 2.5; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000010 / version 1

Originator: Theorist; stance: MAINTAIN
The 'modified Taylor principle' in eq. (20), (1-ρβ)/κ·φy + φπ > ρ, does not follow from the matrix M given in Appendix A.1. With M=(1/δ)[[1, σ(1-βφπ)],[κ, κσ+β(1+σφy)]] and δ=1+σ(φy+κφπ), I get det M=β/δ and tr M=(1+κσ+β+βσφy)/δ. The condition 1-ρ·tr M+ρ²·det M>0 reduces to (1-βρ)(1-ρ+σφy)+κσ(φπ-ρ)>0, which is the same Δ that appears in Θ and Q. Equivalently, φπ + ((1-βρ)/κ)φy + (1-βρ)(1-ρ)/(κσ) > ρ. Eq. (20) drops the positive term (1-βρ)(1-ρ)/(κσ) and the σ dependence, so as stated it is only sufficient, not 'necessary and sufficient'. Appendix A.1 also invokes only one of the three Schur-Cohn conditions, contains a typo in δ ('κσπ'), and writes a matrix A with unclear entries. The paper also asserts that trend stability depends only on 0<γ,γ̃<1, but the trend transition matrix (1-γ)I+(1-ρ)γQ depends on Q and hence on φ̄π and φ̄y. No stability condition on the long-run rule coefficients is given.
The formula the authors give for when the model has a unique stable solution leaves out a term and is not exactly right. The paper also says the trend block's stability is guaranteed by the learning gains alone, but it also depends on the long-run policy coefficients.
Severity: 3.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000011 / version 2

Originator: Theorist; stance: MAINTAIN
The abstract says planning horizons under two years 'considerably dampen the effects of expected future changes of monetary policy'. Eq. (7) gives the effect of a cyclical real rate s quarters ahead on current cyclical output as -σρ^s. At FH-baseline values (σ≈3.57, ρ≈0.5) this is 3.57, 1.79, 0.89, 0.45, 0.22 for s=0..4, about 0.014 at s=8. Whether this is 'dampening' depends on the comparator. Against the estimated Forward model (σ≈0.45, Q05–Q95 0.23–1.30), the FH effect is larger for s≤2 and smaller only from about s≥3. For a rate cut sustained T quarters, the cumulative FH multiplier is σ(1-ρ^T)/(1-ρ), at most about 7.1, versus 0.45T, so the two cross near T≈16. Against Exog. Trends (σ≈1.75), the natural ρ=1 comparator with trends, FH is lower from about s≥2 and the cumulative crossing is near T≈3–4. The claim is therefore supported only for distant promises, and its extent depends on the benchmark. The dampening is also nonlinear in ρ, which ranges from 0.46 to 0.69 across FH variants (Q95 0.85 in FH-γ̃). No forward-guidance experiment at posterior draws and no joint (ρ,σ) posterior is reported. These are partial-equilibrium calculations of the real-rate channel. The inflation channel, the rule's response and credibility are not included.
Short planning horizons do weaken the effect of promises about interest rates far in the future. The estimated model is also much more sensitive to near-term rates, and whether it is weaker overall depends on which rival model you compare with. The paper should run an actual simulation and state the horizon range and benchmark.
Severity: 4.5; confidence: 7.0
Late: True; later valid response opportunities: 0

### I000012 / version 2

Originator: Theorist; stance: MAINTAIN
The headline fit margins for FH-φ̄ over the behavioral and hybrid rivals are not like-for-like, and the attribution of the gap to the FH mechanism is incomplete. With the rule matched (FH-baseline, φ̄=φ), the margins are 3.5 over Angeletos-Lian (−725.69 vs −729.22), about 9 over Hybrid (−734.78) and 28 over Forward (−753.63). The belief-dependent intercept adds about 11 more log points (−725.69 to −714.59) and is not offered to any rival. The rivals also have no low-frequency component, while the sample has a large inflation trend. No Hybrid or Angeletos-Lian model with exogenous trends or a time-varying target is estimated. The Exog. Trends comparison shows trends matter, but it cannot show that finite horizons, rather than any trend component, explain the advantage over the behavioral rivals. The 3.5-point matched-rule edge over Angeletos-Lian corresponds to odds of only about 33:1. The priors differ across models (informative priors on Exog. Trends trends, Beta priors in the Hybrid, uniform priors on ρ and γ). Forward and FH-γ̃ show posterior bimodality, and no prior-sensitivity analysis of the MDDs is reported. Language such as 'trillion to one' and 'outperforms other behavioral models' should be scaled to these facts.
Even with the same policy rule, the finite-horizon model beats its rivals, but by a modest margin over the closest one. The very large margins come partly from an extra policy-rule feature and from rivals having no trends. The paper does not show that the horizon idea itself, rather than having any trend, drives the gap.
Severity: 4.5; confidence: 6.3
Late: True; later valid response opportunities: 0

### I000013 / version 1

Originator: Theorist; stance: MAINTAIN
The claim that the FH model generates intrinsic persistence 'without' habit or indexation needs qualification. By eqs. (8), (10), (11), (13), trend inflation is a function of ṽ, an exponentially weighted moving average of past inflation with gain γ̃. This acts as a geometric distributed lag of inflation in the Phillips curve (and an analogous lag in the IS curve), a long-lag counterpart of indexation, so the comparison with the one-lag hybrid (where posterior indexation 1-a≈0.02) is a comparison of lag structures. The resulting persistence is also inherited: estimated demand and monetary shocks are near unit-root (ρξ≈0.97-0.98, ρi*≈0.97 in the FH variants, vs 0.71 for i* in Forward), and trend-block persistence is (1-γ)≈0.9, driven by those shocks. The illustrative IRFs use ρi*=0.85, and the claim of matching 'VAR evidence' is verbal. The estimated response in Fig. 4 shows a persistent, not clearly hump-shaped, output decline, and the inflation response is small.
The model's persistence mostly comes from a slow-moving average of past data and from very persistent shocks, not a new force that is independent of them. Saying it replaces indexation and habits is true in labels but not in the empirical content.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Theorist; stance: MAINTAIN
Several estimates suggest weak identification of the Phillips-curve block and a stretched supply-shock process. κ is about 0.03-0.04 in the FH models and 0.00 in the Exog. Trends and Hybrid models. The supply shock y* enters only the Phillips curve and needs a very large scale to move inflation: σ_y*≈5.9 in FH-baseline and FH-φ̄ and ≈17 in FH-γ̃, versus ≈1.2-1.6 in Forward and Exog. Trends. Fig. 8 shows y* ranging to about -30. The appendix notes the posterior mean lies in the tail of the prior. The supply-shock persistence ρy* also moves widely (0.99, 0.90, 0.53, 0.57, 0.31) across specifications. The narratives tying y* to oil shocks and TFP, and the shock decomposition, rest on this.
The model's link from output to inflation is estimated to be nearly flat, so a very large 'supply shock' has to do the work in explaining inflation. The stories about oil prices and productivity attached to that shock are therefore speculative.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Theorist; stance: MAINTAIN
The interpretation of ρ as a distribution of planning horizons (50% planning within the quarter, under two years for most agents) is not supported by the heterogeneity evidence. The representative-agent version with k=1 fits slightly better than the heterogeneous model (-710.57 vs -714.59), and fit deteriorates for longer k. The authors concede that the exponential distribution is chosen for tractable aggregation. The posterior of ρ also shifts materially across variants (0.46 to 0.69 in Table 3), implying a fraction of horizons beyond two years of about 0.4% to 5%. The abstract and introduction nonetheless report the horizon distribution as an estimate of household and firm behavior.
The headline numbers on how many agents plan only a quarter ahead come from a convenient distributional assumption and do not hold up in the one-horizon comparison. They should be described as a summary of how forward-looking aggregate dynamics are.
Severity: 3.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: Theorist; stance: MAINTAIN
Two claims in the trend-cycle discussion are overstated. (i) The statement that 'theoretical restrictions from the model preclude confounding of trend and cycle' means the decomposition is identified by functional-form restrictions (the specific learning rule, the rule coefficients), not that confounding is ruled out. No checks, such as estimating with alternative learning rules or comparing with unrestricted trend-cycle estimates, show the decomposition is not an artifact of those restrictions. (ii) The external validation against survey long-run inflation expectations is a visual comparison of a model GDP-deflator trend with a CPI-based series, with no correlation or level comparison. Moreover, the model's trend is a belief-implied component of continuation values, not a forecast, so the mapping to survey expectations is loose.
The trend and cycle split depends on the model's assumptions. The comparison with survey expectations is only qualitative and compares different series.
Severity: 3.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000017 / version 2

Originator: Theorist; stance: MAINTAIN
There are numerical and notational inconsistencies. (a) Section 5.1 says that with ρ=0.5 the cumulative effect of an 8-quarter output gap on inflation is κ(1-(βρ)^9)/(1-βρ)y≈κy and 'about 9 times smaller'. With βρ≈0.4975 this sum is about 2, so the effect is about 2κy and about 4.5 times smaller. (b) The text says the policy response to inflation is 'about 1.5 in the canonical model', but Table 3 reports φπ=2.14 for Forward and 1.57 for Exog. Trends. (c) In eq. (18) Q is defined as ΘΓΦ but the equation is written with (1-ρ)γQ, whereas Appendix A.2 defines (1-ρ)γQ=ΘΓΦ. The derivation from eqs. (16)-(17) gives (1-ρ)ΘΓΦ, so with γ=γ̃ we have Q=ΘΦ, which is inconsistent with the stated definitions. (d) The labels FH-φ and FH-φ̄ are used interchangeably, including in Fig. 8's note and Table 4's heading.
A few numbers and definitions in the text do not match the tables or the arithmetic, including one comparison that is off by about a factor of two.
Severity: 2.5; confidence: 8.5
Late: False; later valid response opportunities: 2

### I000018 / version 2

Originator: Policymaker; stance: MAINTAIN
The magnitude of the FH-φ̄ fit advantage (20-39 log points over Forward, Hybrid and Angeletos-Lian, 15 over Angeletos-Lian) is not like-for-like. FH-φ̄ adds a belief-dependent time-varying policy intercept with separate long-run coefficients, worth about 11 log points over FH-baseline (-725.69 to -714.59). The Forward, Hybrid NK and Angeletos-Lian benchmarks have constant-intercept rules and no trend component. The ordering FH-baseline > Angeletos-Lian > Hybrid > Forward does hold without this feature, but the headline margins conflate the FH mechanism with a flexible low-frequency policy-target feature. Several benchmarks also have boundary or degenerate posteriors (κ≈0.00 in Exog. Trends and Habit, ν=0.87 and a=0.98 in Habit, a bimodal σ in Forward). Exog. Trends carries tight informative trend priors. No prior-sensitivity analysis of the MDDs is reported. Claims that FH 'outperforms' rival models should be read as specific to these benchmark specifications and as conditional on the trend structure.
The finite-horizon model still beats its rivals even in its plainer version, but the largest winning margins come partly from an extra policy-rule feature the rivals did not get. The rivals also had no trends at all.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000019 / version 2

Originator: Policymaker; stance: NARROW
The abstract's claim that horizons under two years 'considerably dampen the effects of expected future changes of monetary policy' is a model-implied statement about distant promises, not an estimated or simulated result. By Eq. (7) the effect of a cyclical real rate s quarters ahead is −σρ^s. At σ≈3.6–3.7 and ρ≈0.46–0.5 this exceeds the estimated Forward response (σ≈0.45) for s≤2 and falls below it only from about s≥3. Against the Exog. Trends comparator (σ≈1.75), FH is lower from about s≥2. So the dampening depends on the benchmark and holds only beyond a few quarters. ρ ranges from 0.46 (band 0.22–0.68) in FH-φ̄ to 0.69 (Q95 0.85) in FH-γ̃, and the dampening is highly nonlinear in ρ. The share of agents with horizons of two years or more is roughly 0.4% at ρ=0.5, 5% at 0.69 and 27% at 0.85. The exponential horizon distribution is imposed, and the k=1 representative agent fits better. ρ is estimated from aggregate persistence in a 1966–2007 sample with no explicit forward guidance, so applying it to announced long rate paths extrapolates across communication and credibility regimes. Imperfect credibility, cited in footnote 2, is not separable from short horizons. No forward-guidance simulation at posterior draws and no joint (ρ,σ) posterior is reported.
Short planning horizons do weaken the effect of promises about interest rates far in the future. Near-term rate changes have a bigger effect in the estimated model. The overall verdict depends on which rival model is used as the comparison. The paper never runs the simulation that would show this, and a sample that ends in 2007 cannot say how people respond to forward guidance.
Severity: 5.0; confidence: 7.0
Late: True; later valid response opportunities: 0

### I000020 / version 1

Originator: Policymaker; stance: MAINTAIN
The claim that the model delivers persistence 'endogenously', without appeal to exogenous trend processes, is overstated. In the estimated FH models the demand and monetary shocks remain extremely persistent (ρξ≈0.97-0.98, ρi*≈0.97), and the supply shock has an enormous variance (σy*≈6 to 17). The FH-φ̄ model's marginal likelihood is also about 2 points below the exogenous-trends model, so the data do not discriminate between endogenous learning-driven trends and exogenous ones. The text interprets the lower AR(1) of the supply shock as evidence of improved explanation, yet persistence has partly moved into other shocks. The persistent i* shock also carries much of the historical narrative (the Volcker disinflation attributed to 'substantial and persistent' non-systematic tightening and the early-1970s accommodation), so those attributions may reflect residual persistence rather than structural identification of policy behavior.
The model is said to explain persistence on its own, but its estimated shocks are still extremely persistent, and a model with simple exogenous trends fits just as well. The historical story about monetary policy is therefore less certain than it appears.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000021 / version 1

Originator: Policymaker; stance: MAINTAIN
Interpretation of the estimated policy rule as a description of Fed behavior raises institutional and Lucas-critique questions. The rule assumes the central bank observes and responds to the private-sector belief states (trend inflation and trend output), which are latent objects constructed by the model. The coefficients are assumed constant across 1966-2007, spanning the pre-Volcker, Volcker and Greenspan regimes, while the same sample is used to infer that policy 'fell behind the curve'. The estimate of cyclical φπ≈0.94 (below one) combined with φ̄π≈2 is read as a more aggressive reaction to perceived trend inflation. Yet the authors also report that a lag-based rule fit noticeably worse, with no details, and no subsample or regime-switching estimates are given. Without such checks, statements about what policy should have done, or about the 1970s, are only model-conditional.
The estimated rule requires the central bank to see what households and firms believe about long-run inflation and assumes it behaved the same way for 40 years. The conclusions about past policy mistakes therefore depend heavily on these assumptions.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: Policymaker; stance: MAINTAIN
External validation is weaker than portrayed. Model trend inflation (GDP deflator) is compared to a CPI-based survey series only by visual similarity, without a formal comparison or a pre-1984 coverage check. The model-implied output gap correlates only 0.65 with the CBO gap and differs materially in the mid-to-late 1970s and 1990-2007, a divergence that is described but not evaluated. The paper also contains numerical inconsistencies: the text says the canonical model trails the FH models by 'about 20 to 30 log points' and cites odds of 'eight trillion to one' for FH-φ̄, whereas Table 3 shows a 39-point gap (odds near 10^16-10^17); the appendix and main-text Taylor-principle expressions differ in notation; and figure captions mislabel line colors.
The checks against survey data and the CBO output gap are informal, and some numbers quoted in the text do not match the tables.
Severity: 3.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000023 / version 1

Originator: Econometrician; stance: MAINTAIN
The 'parsimony' framing of the FH-φ̄ versus Exog. Trends comparison counts shocks, not parameters. The text says Exog. Trends is 'substantially more flexible' with '3 additional shocks'. Counting estimated parameters from the appendix tables, Forward has 13. FH-φ̄ has 17 (adding ρ, γ, φ̄π, φ̄y). Exog. Trends has 19 (adding three trend AR coefficients and three innovation standard deviations). The difference is two parameters, and the Exog. Trends trend parameters carry informative priors (Beta with mean 0.95 and sd 0.05; Inverse-Gamma with s=0.1), which further limits their effective flexibility. The FH-φ̄ trends are also deterministic functions of past data, so the gap is smaller than 'three extra shocks' suggests. The claim that FH-φ̄ is 'impressive in light of its parsimony' therefore rests on a small and prior-dependent difference. The authors also choose FH-φ̄ as the best of several FH variants on the same data, which gives it a selection advantage over single-specification rivals.
The paper says the finite-horizon model is much simpler than the model with added trends. By parameter count it is only two parameters simpler (17 vs 19), and the best finite-horizon version was picked after trying several.
Severity: 3.0; confidence: 5.8
Late: False; later valid response opportunities: 2

### I000024 / version 1

Originator: Econometrician; stance: MAINTAIN
The numerical reliability of the benchmark marginal likelihoods is not established. The Hybrid (Habit) posterior has by far the worst SMC efficiency in the paper: Table A-7 reports Neff of 35 for σξ, 82 for ρξ, 87 for ν, 102 for σy* and 138 for φy. Most other models show hundreds to thousands. The Hybrid also has the largest run-to-run MDD standard deviation (0.31). Appendix C says only the Forward and FH-γ̃ models received enlarged sampler settings (Npart=25,000, Nφ=2000, Nblocks=6). The Hybrid and Angeletos-Lian models (Neff of 207 for ρ, 215 for φy) use the baseline settings. Both Exog. Trends and Habit also have κ posteriors collapsed at 0.00 (Q05=Q95=0.00). The κ prior is Gamma with mean 0.05 and sd 0.1, which implies shape 0.25, so its density is unbounded at zero. The posterior may therefore pile up at a prior singularity. The run-to-run SD of log MDD captures only sampler noise within the region found. It cannot detect missed modes or poor mixing. The 9–20 point gaps to Hybrid are probably larger than this noise, but the benchmark's posterior and MDD are not shown to be well estimated, and the Hybrid is read as a fair representative of habit-and-indexation NK models.
The competing 'habit and indexation' model was hard to estimate (very few effective draws) and its Phillips-curve slope hit the zero boundary, so we cannot be sure its fit score is a fair number.
Severity: 3.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000025 / version 1

Originator: Theorist; stance: MAINTAIN
The paper attributes trend persistence to slow value-function updating (γ≈0.1, so 1-γ≈0.9) and never reports the implied eigenvalues or cross-effects of the trend block (19). By eqs. (19) and (21) the transition matrix is (1-γ)I+(1-ρ)γQ, with Q depending on σ, κ and the long-run coefficients φ̄. At the FH-φ̄ posterior means, the plug-in values are Δ≈0.58 and Q≈[[0.94,-7.0],[0.05,1.45]]. Q's eigenvalues are complex with modulus ≈1.3, and the trend-block eigenvalue has modulus ≈0.96. So the persistence is about 0.96, not about 0.89, and the extra persistence comes from the policy-rule/learning feedback. The large Q12 (about -7, scaled by (1-ρ)γ≈0.06 to about -0.4) comes from σ≈3.7, roughly eight times the Forward estimate (0.45), and from φ̄π≈2. The paper does not discuss this trend–cycle transmission, the implied relative risk aversion (about 0.27), or the fact that σ sits far in the tail of its prior (2±0.5). These objects drive the shock decompositions and the claimed 'endogenous persistence' but are neither reported nor checked for sensitivity. This is a plug-in calculation at posterior means, so uncertainty is not reflected.
The slow-moving trends in the model are described as coming from slow learning, but the policy rule and a very high estimated interest-rate sensitivity also feed into them. The paper never reports how persistent the trends really are or how strongly the business cycle moves them.
Severity: 3.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000026 / version 1

Originator: Theorist; stance: MAINTAIN
The definitions of cyclical output are inconsistent, so it is unclear where the demand shock ξ sits in the trend-cycle split. Footnote 9 defines cyclical output as ỹ=y-ξ-ȳ. Sections 2.2 and 3.1 write y=ỹ+ȳ. Eq. (15) defines the cycle vector as (ỹ-ξ, π̃)', which would subtract ξ twice under footnote 9. Eqs. (4)-(5) have a gap y-ξ-ȳ on the left of (4) but y-y*-ȳ in the Phillips curve (5). Footnote 10's formula π̃=κΣ(βρ)^s ỹ is therefore not exact. Whether ξ, which is near unit-root (ρξ≈0.97-0.98), is classified as 'cycle' or lies inside the 'trend' matters for the plotted output gap (Fig. 7), its comparison with the CBO gap, and the shock decomposition (Fig. 9).
The paper defines the cyclical part of output in two incompatible ways. It is therefore unclear whether the very persistent demand shock is counted as part of the cycle or the trend, which affects the plotted output gap and the shock stories.
Severity: 3.0; confidence: 5.8
Late: False; later valid response opportunities: 2

### I000027 / version 1

Originator: Theorist; stance: MAINTAIN
The key benchmark for the 'near tie' claim, the Exog. Trends model, is under-specified. Section 4.2 says only that three AR(1) trend processes are added with ρ=1. It does not say how ȳ, π̄ and ī enter the structural equations, in particular whether the policy rule responds to deviations from the exogenous trends as in the FH rule, or whether the trends enter only the measurement equations. Its posterior is degenerate: κ=0.00 with Q95=0.00 (Table A-2), so the Phillips curve is flat and inflation is driven by the trends and shocks alone. The 'parsimony' argument also counts '3 additional shocks' against FH-φ̄. But Exog. Trends adds six parameters (three AR coefficients and three scales) under informative priors, while FH-φ̄ adds four (ρ, γ, φ̄π, φ̄y) under uniform priors. The MDD difference of 2 points therefore cannot be read as a clean flexibility-adjusted comparison. The paper should state the exact trend specification and rule and show the result is not sensitive to them.
The rival model with added trends is not described precisely, and its estimated Phillips curve is completely flat. The paper's argument that the finite-horizon model does as well with less flexibility is less clean than it sounds.
Severity: 3.5; confidence: 5.3
Late: False; later valid response opportunities: 2

### I000028 / version 1

Originator: Policymaker; stance: MAINTAIN
The policy narrative that monetary policy 'fell behind the curve' in the 1970s is presented as a counterfactual claim, yet the evidence is a shock decomposition (Figure 9) under the estimated rule with constant parameters. No experiment varies the long-run response φ̄π, the learning gain γ or the horizon ρ to show what a faster response to trend inflation would have implied. The conclusion that the FH framework is promising for 'analyzing monetary policy' is also not backed by any policy exercise, such as a rule counterfactual, a disinflation-cost experiment or a robustness-of-rule exercise. The estimated ρ, γ and rule coefficients are treated as invariant across the 1966-2007 regimes. Learning gains and rule coefficients are plausibly regime-dependent, which is a Lucas-critique concern. 'Too slow' is an inference from the signs of shock contributions, not from a comparison against an alternative policy.
The paper says the Fed was too slow in the 1970s, but it never re-runs history with a different policy to show it. A shock breakdown under the estimated rule cannot by itself show that a different policy would have done better.
Severity: 4.0; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000029 / version 1

Originator: Econometrician; stance: not yet stated
The model comparison is reported only for the full 1966–2007 sample, plus a cumulative-MDD plot (Fig. 3) that the text says begins to favor FH-φ̄ in 1979 and attributes to the Great Inflation and Volcker episode. No separate estimation or comparison is given for a post-1984 (Great Moderation) subsample. A large share of the log-MDD advantage over the trendless benchmarks may therefore come from one low-frequency episode. Whether the FH model beats the benchmarks in the sample with stable trend inflation, and whether ρ and γ are stable across regimes, is not shown. This is an optional robustness extension.
The finite-horizon model's winning margin seems to come largely from fitting the 1970s–80s inflation episode. The paper does not show how it does after the mid-1980s on its own.
Severity: 3.0; confidence: 4.0
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 19

Total tokens: 1960581

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
