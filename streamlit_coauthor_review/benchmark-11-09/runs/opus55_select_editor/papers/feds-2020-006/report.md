# exp-12 review: COMPLETE

Run: 20261107_012735_d612d23730
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A useful, transparent benchmark of 1OA, 2OA, RSS and DynareOBC against global FiPIt solutions in three nested open-economy models. Its credible core message is that near-unit-root NFA amplifies small persistence errors, and that fixing persistence through ψ removes precautionary savings. The main repairs are four. First, add a global solution of the DEIR economy so approximation error is separated from model change. Second, demonstrate that the coarse-shock global benchmark has converged. Third, define what counts as a binding constraint in DynareOBC. Fourth, correct two flawed analytic explanations, document simulation uncertainty, fix numerical inconsistencies, and narrow over-general recommendations about first-order methods, speed and Euler errors. Novelty is MEDIUM for empirical/quantitative facts and LOW for methodological, theoretical and policy contributions. Insight is MEDIUM. Repair is substantial but within the current project.

## Rationale

Scope of the record. All three reviewers (Theorist, CS_Expert, Econometrician) completed both debate rounds and their POST assessments; no call failed. All three independently returned RESUBMIT with repair scope 2. No issue was retracted. Several issues were narrowed by their originators: I000001, I000012, I000013 and I000019 in debate; I000020, I000022, I000025 and I000028 at POST. I000007 v2 was flagged as late-raised. The latest revisions of I000019, I000020, I000022, I000025 and I000028 came at or after the final debate round, so peers did not test them in their revised form. I treat them as owner-calibrated propositions, not as debated conclusions.

Strongest credible contribution. All PRE strength statements agree. The paper is a systematic, transparent benchmark across three nested small-open-economy models (endowment, RBC, Sudden Stops). It compares 1OA, 2OA, full and partial RSS, and DynareOBC against FiPIt global solutions, in both time and frequency domains. It organises the results around a clear mechanism. NFA is near unit root, so small errors in ρb become large errors in mean NFA, ρnx and spectra. Calibrating the DEIR parameter ψ to repair persistence works like an adjustment cost and suppresses precautionary savings, which is a real trade-off. 1OA, 2OA and partial RSS nearly coincide outside first moments because hb is nearly common and the quadratic terms are small. First-order DynareOBC sets RP=0 by construction, so its equity-premium gap comes through SIP. No reviewer disputed this qualitative message, and Tables 1–2 document the widespread practice it addresses.

Soundness: current central concerns.
(1) Attribution of gaps to approximation versus specification (I000001, I000009, I000019; flagged as possible duplicates by all three reviewers). In the endowment and RBC comparisons, the DynareOBC-DEIR variant and the targeted-ψ exercises, the local solutions solve a different economy from GLB. The local models have βR=1 with DEIR and bdss=ϕ. GLB has βR<1 (wedges of about 0.9955 and 0.9988) plus a calibrated ad-hoc limit ϕ. No global solution of the DEIR or quadratic-cost economy is provided, so mean-NFA, ρb and ρnx gaps cannot be split into approximation error, stationarity-device error and the policy kink at ϕ.
The debate narrowed this concern. A000004 and A000005 showed that DynareOBC-βR<1 uses calibrations identical to GLB, and that full RSS versus the NDL global solution is close in means. CS_Expert conceded this in A000016, and the current versions exclude those cases. All parties agree that, given the paper's own framing (local methods require the stationarity device), the comparisons are legitimate practitioner benchmarks. The defect is therefore attribution, wording, and a missing like-for-like control. It does not refute the central result. Severity is about 6 and confidence is strong.

(2) Validity of the global benchmark itself (I000002, I000010, I000020). The 'exact' benchmark uses a 5-point Tauchen-Hussey chain and 2-point ±1 s.d. Simple Persistence chains. Apart from an endowment VFI cross-check, no convergence analysis in shock nodes or grid size is shown. Binding frequency, premia and tail-dependent first moments are exactly the outputs most exposed to this. The concern went unrebutted. Confidence is moderate because no reviewer showed that a headline number moves. I000020 was narrowed after A000015 to drop the Table 9 σ(y) evidence.

(3) Classification of DynareOBC 'binding' states (I000013, with I000005). Quintile upper bounds of log10 µ near −15 against marginal utility of about 10^−4.7 imply multipliers around 1e−10 of u′. SIP and EP are 0.00 in four of five quintiles, yet those states enter Prob(µ>0) of 51.8% and 71.1% and the conditional macro 'responses'. No tolerance is stated. Two other reviewers independently supported this (A000003, A000013). It weakens the SS-section conditional comparisons and the claim that DynareOBC binds far more often. It does not touch the unconditional gaps or the qualitative finding that first-order DynareOBC omits risk.

Soundness: supporting-claim issues, all repairable.
- Eq. (7) and footnote 10 (I000011). Three independent numerical checks (A000001, A000012) show the AR(1) formula reproduces Table 4 only for iid income. With persistent income it misses by roughly 0.3–0.5 (≈0.05–0.06 against 0.547 at ρb=0.977). The 'actually applies' claim is unsupported quantitatively; the amplification story survives qualitatively.
- The 'fixed cost' argument after eq. (10) (I000003). It is algebraically wrong: the constant is (ψ̃/2)bdss², and in any case a b′-independent term cannot affect the optimum. A000007 confirmed this.
- Ill-conditioning of local mean NFA (I000027). E[b]−bdss scales with 1/(1−hb), local means lie far from the expansion centre, and no Euler residuals are given along local paths. Two peers supported this.
- Euler-error claims (I000015, I000023). Table 8 shows GLB and 2OA b-Euler errors essentially equal (1.17E−07 vs 1.33E−07). GLB k-Euler errors at about 1e−16 are by construction. Normalisation and treatment at ϕ are unstated. The Conclusions' 'significantly smaller ... in all cases' is overstated.
- Speed claims (I000007, I000016, I000023). The '2/3rds ... instead of 1/4th' sentence conflicts with Table 5. Timings are single runs, grid sizes are unreported, and the global code uses a parallel toolbox. The Dynare pre-processing attribution was dropped from I000007 after A000010; the originator now treats the overhead explanation in I000016 only as conjecture.
- Simulation uncertainty (I000012, I000021). No simulation length, seeds, pruning detail or standard errors are reported for near-unit-root moments and 4,500-period periodograms. The apparently erratic Table 6 σ(b)/σ(y) entries were shown in A000002, A000008 and A000011 to be coefficient-of-variation artefacts near a zero mean (I000006). That challenge was directed at the historical I000012 v1, so the current I000012 is a documentation gap, not evidence of numerical failure.
- Table 9 σ(y) and ρ(y) gap (I000028, narrowed). This is a missing diagnostic only; model-side explanations are plausible.
- NDL benchmark accuracy near a singular boundary (I000029). No peer engaged with it, confidence is modest, and it bears only on the secondary full-RSS conclusion.
- IRF start-point mismatch (I000006).
- Textual and numerical inconsistencies (I000008, I000017, I000026). Examples are ρ(y,b/y)=5.593, 0.996 vs 0.977, ψ values in the Introduction vs Table 7, ρnx of 0.85 vs 0.768, and 'parametric' vs 'nonparametric'. These are local errors but they reduce trust in the tables.

Scope and calibration of headline claims (I000004, I000018, I000024, I000014, I000022, I000025). The abstract states '1OA preferable because very similar to 2OA' and general lessons about 'local methods' in the SS model. The paper's own RBC baseline (brss 36% vs bdss −76% of GDP) and the interest-rate-shock columns of Table 6 show material 2OA/RSS divergence. Everything rests on one Mexico-based calibration family with DEIR as the main device. The SS evidence uses only first-order DynareOBC; the second-order variant is dismissed in footnote 31 without results. These are substantial rephrasals, not refutations.

Stated novelty, assessed separately. The three POST assessments agree.
- Methodological: LOW. Existing methods are compared; the new ingredients are the targeted-ψ design, the frequency-domain comparison and the closed-form hb(ψ,b*).
- Empirical/quantitative: MEDIUM. It offers a useful, systematic set of facts on mean NFA, ρnx, spectra and SS premia, including the persistence–precaution trade-off, but is bounded by one calibration family and the attribution problem.
- Theoretical: LOW. The analytics are special-case interpretive tools, two of them flawed.
- Policy: LOW. Tables 1–2 document practice, but no policy model is evaluated and the guidance is generic.
LOW novelty in some domains is not by itself a reason to reject. The value of the paper lies in a carefully documented, practitioner-relevant benchmark.

Insight: MEDIUM. The near-unit-root amplification and the ψ trade-off give a coherent organising account. Illumination is reduced by the wrong eq. (7) mapping under persistent income, the invalid fixed-cost argument, the unexploited ill-conditioning point, and the non-separation of model and approximation error.

Repair scope: level 2, with all reviewers agreeing. The required work stays inside the existing models and code:
- a global DEIR/quadratic-cost solution;
- benchmark convergence checks and off-grid Euler errors;
- a µ>0 threshold with robustness;
- documented simulations with sampling uncertainty;
- corrected analytics;
- narrowed claims and fixed inconsistencies.
This is substantial but not a different paper.

Verdict reasoning. The central qualitative contribution holds and is useful. The decisive problems are (a) the quantitative attribution of gaps to 'local approximation' without a like-for-like global DEIR benchmark, (b) the unverified accuracy of the discretised global benchmark that defines 'truth', and (c) the unstated binding threshold driving the SS conditional comparisons. Each is repairable within the current project. Combined with several overstated headline claims, they warrant RESUBMIT rather than ACCEPT. None places the project beyond credible repair, so REJECT is not warranted.

## Author letter

Dear authors,

Thank you for a careful and transparent comparison of global and local solution methods across endowment, RBC and Sudden Stops models. The reviewers agree that the paper delivers a useful, practitioner-relevant message. The near-unit-root nature of NFA amplifies small persistence errors into large errors in mean NFA, net-export autocorrelation and spectra. Raising ψ to repair persistence effectively removes precautionary savings. 1OA, 2OA and partial RSS are nearly equivalent outside first moments under DEIR. First-order DynareOBC omits risk effects by construction. The documentation of current practice in Tables 1–2 and the frequency-domain comparison are valued additions. We are inviting a substantial revision.

1. Separating approximation error from model change. In the endowment and RBC comparisons, the DynareOBC-DEIR variant and the targeted-ψ exercises, the local solutions solve a different economy (βR=1 with DEIR, bdss=ϕ) from your global benchmark (βR<1 with a calibrated ad-hoc limit). Without a global solution of the DEIR or quadratic-cost economy itself, the gaps in mean NFA, ρb and ρnx cannot be decomposed into approximation error, stationarity-device error and the kink at ϕ. Please add this FiPIt benchmark and report both gaps: original model vs DEIR model, and DEIR-global vs DEIR-local. The reviewers accept that, given your framing, comparing against the original model is a legitimate practitioner benchmark. They also recognise that the DynareOBC-βR<1 comparison and full RSS vs the NDL global solution are already close to like-for-like. Please say so explicitly and reserve 'approximation error' language for comparisons that isolate it.

2. Accuracy of the benchmark. The 'exact' solutions use 5-point and 2-point (±1 s.d.) shock chains. Apart from the endowment VFI check, no convergence analysis is reported. Please show robustness of mean NFA, binding frequency and premia to the number of shock nodes and grid points. Please also report off-grid or continuous-shock Euler errors with a defined normalisation and treatment of states at the constraint. Document the grid, bounds and interpolation for the NDL case, where the ergodic mean sits close to the natural debt limit. Explain how the DynareOBC 'same shock sequence' accuracy check aligns continuous and discrete shocks. Diagnose the σ(y) and ρ(y) differences in Table 9, including whether the simulated exogenous processes hit their targets.

3. Binding classification in DynareOBC. In Table 10 the first four quintiles of log10 µ lie near −15, about 1e−10 of marginal utility, and SIP and EP are 0.00 there. These states are nonetheless counted in Prob(µ>0) of 51.8% and 71.1% and in the conditional macro responses. Please state the numerical tolerance, redo the binding frequencies and Table 10 for a range of thresholds (for example relative to u′), and interpret the conditional comparisons accordingly.

4. Analytical explanations.
- Eq. (7) reproduces Table 4 only for iid income. With persistent income it misses by roughly 0.3–0.5 (for example ≈0.05 against 0.547 at ρb=0.977), and footnote 10's AR(1) claim fails once ρz>0. Please replace it with the appropriate ARMA mapping or report the simulated mapping, and soften 'actually applies'.
- The 'fixed cost' decomposition after eq. (10) is incorrect: the constant is (ψ̃/2)bdss², and a term independent of b′ cannot affect the optimum. Please restate the argument in marginal-cost terms and note that eq. (10) is derived for log utility and iid income.
- Consider noting that E[b]−bdss scales with 1/(1−hb), so local means are highly sensitive to ψ near baseline. Report that sensitivity together with Euler residuals along simulated local paths.

5. Simulation documentation and metrics. Please report simulation lengths, burn-in, seeds and pruning for 2OA, and give standard errors or multi-seed bands for near-unit-root moments and periodograms. Replace the coefficient-of-variation statistic for b with a standard deviation of b/y; the Table 6 spikes arise where mean NFA is near zero. Align IRF initial conditions across methods or show state-matched IRFs.

6. Calibration of headline claims.
- '1OA preferable because very similar to 2OA' should carry the first-moment caveat and acknowledge the RBC baseline and interest-rate-shock exceptions.
- 'Full RSS performs poorly in general' should be reconciled with the close match to the NDL global means in Table 6.
- The Sudden Stops conclusions should be restricted to first-order DynareOBC unless second-order results are shown.
- 'Significantly smaller Euler errors in all cases' conflicts with Table 8 (b-Euler 1.17E−07 GLB vs 1.33E−07 2OA).
- Speed claims should rest on like-for-like timings: reported grid sizes, repeated runs, and serial vs parallel. The '2/3rds ... instead of 1/4th' sentence conflicts with Table 5.
- Please also qualify that the evidence comes from one calibration family with DEIR as the main stationarity device, and support the 'best chance' rationale for ρb-targeting against the alternatives in footnotes 6 and 20.

7. Internal consistency. Please reconcile:
- ρ(y,b/y)=5.593 in Table 5;
- ρb=0.996 cited as the Table 5 GLB value (Table 5 shows 0.977);
- ρnx 0.85 vs 0.768;
- the targeted ψ values in the Introduction vs Table 7 (0.0063/0.0045 vs 0.0109/0.008) and 0.0468 vs 0.0469;
- identical 2OA and RSS decision-rule differences in Table 8;
- 'parametric' vs 'nonparametric' spectra;
- the 'log base 10 ... percent' accuracy statistic.
Please also document tolerances and damping, and indicate code availability.

We believe these revisions would make the paper's central cautionary message both sharper and more convincing.

## Revision path

1) Add a global (FiPIt) solution of the DEIR or quadratic-cost version of each model, with the same β and ψ as the local solutions. Decompose each local-vs-global gap into specification gap and approximation gap. Label the DynareOBC-βR<1 and full-RSS-vs-NDL comparisons as like-for-like. Restrict 'approximation error' wording accordingly.
2) Show convergence of the global benchmark in shock nodes (more Tauchen-Hussey nodes or quadrature against the 2-point chains) and in grid size. Report off-grid Euler errors with a defined normalisation and treatment at the constraint. Document the NDL grid and boundary handling. Verify that simulated exogenous processes hit their targets, and explain the Table 9 σ(y)/ρ(y) gap.
3) Define the µ>0 tolerance in DynareOBC relative to marginal utility. Recompute Prob(µ>0) and Table 10 for several thresholds and interpret the quintile comparisons with this in mind.
4) Replace eq. (7) with the ARMA-based or simulated ρb→ρnx mapping for persistent income, and correct footnote 10. Restate the quadratic-cost intuition in marginal terms, and flag the log/iid scope of eqs. (9)–(10). Report the sensitivity of local mean NFA to ψ near baseline, and Euler residuals along simulated local paths.
5) Document simulation length, burn-in, seeds and pruning, and add standard errors or multi-seed bands for moments and periodograms. Replace the CV of b with the standard deviation of b/y. Use state-matched IRF starting points.
6) Narrow the headline claims: the 1OA recommendation conditional on first moments not being central; DynareOBC conclusions limited to the first-order variant (or report second-order results); the Euler-error and speed claims consistent with Tables 5 and 8, with like-for-like timings; scope stated as one calibration family with DEIR.
7) Fix all listed numerical and textual inconsistencies, and document tolerances, damping, interpolation and code availability.

## PRE assessments

### Theorist: OK

Verdict: RESUBMIT
The paper is a valuable and mostly carefully executed numerical comparison with a clear mechanism: ψ pins down NFA persistence, which is amplified into NX moments. Its central empirical message, that local methods with DEIR distort precautionary savings, persistence and SS premia, is plausible and supported by the tables. However, the 'exact' benchmark is a differently specified and discretized model. It uses a calibrated ad-hoc debt limit that binds at the deterministic steady state, a different β, and two-point or five-point shocks. Some reported local-method failures may therefore reflect specification differences or the kink at ϕ rather than approximation error, and this is not isolated. Some analytic explanations are heuristic or wrong, several headline claims are over-general, and there are numeric inconsistencies in the text. These are repairable within the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper uses existing algorithms (FiPIt, DynareOBC, RSS, 1OA/2OA). The new ingredients are the spectral-density comparison, the 'targeted ψ' calibration, and the hb(ψ,b*) expression. There is no new solution method. |
| empirical | MEDIUM | The paper provides new quantitative facts, not evidence about the world. Examples: how local solutions mis-state mean NFA and NX persistence, the spectral differences, the DynareOBC financial-premia gaps, and the vanishing of precautionary savings at high ψ. These facts are bounded by the specific calibrations and the discretized benchmark. |
| theoretical | LOW | The analytic content is limited to the log-utility, i.i.d. case (eq. 9, 10), the NX autocorrelation formula, and a reinterpretation of DEIR as a quadratic cost. It is a modest characterization that serves the numerics. |
| policy | LOW | The practitioner guidance is useful but modest: use global methods when feasible, and use 1OA otherwise. Policy-model implications are only suggested by the survey tables. |

Insight: MEDIUM — The near-unit-root amplification into NX moments, the ψ-persistence-precaution trade-off, and the DynareOBC risk-premium decomposition give real understanding. Some explanations are heuristic or incorrect (the 'fixed cost' argument). The benchmark-versus-model distinction is not fully drawn.
Repair scope: 2 — The repairs stay within the existing models and code. They include solving the global DEIR-closed model to separate approximation error from specification, finer shock discretization checks, like-for-like conditioning and IRF definitions, fixing the inconsistencies, and narrowing the headline claims. This is more than local rewording but is not a new design.
Revision path: (1) Add a global solution of the same DEIR-augmented (or quadratic-cost) model that the local methods approximate, so approximation error is separated from specification differences. Use it as a benchmark alongside the ad-hoc-limit global model. Also compare full RSS only with the NDL global solution. (2) Show robustness of the global benchmark and the local-versus-global gaps to the number of shock nodes and to continuous versus discrete shocks. Evaluate Euler errors for the local methods against the equations of the model they solve. (3) Make the IRF and conditional-moment comparisons like-for-like, or discuss their dependence on initial states and binding frequencies. (4) Correct the quadratic-cost 'fixed cost' argument, state clearly the scope of the log/i.i.d. analytic results, and ideally verify hb and E[b] numerically for CRRA=2 and AR(1). (5) Fix the inconsistencies (ψ values, timing ratios, factors) and temper the claims 'global faster', '1OA preferable', and 'full RSS poor'.

### CS_Expert: OK

Verdict: RESUBMIT
The core message holds up qualitatively and is useful: local DEIR-based solutions misrepresent NFA persistence and precautionary savings, and the targeted ψ trade-off is real. However, the 'exact' benchmark is itself a coarse discretization, with 2-point shock chains in the RBC and SS models. Accuracy checks are performed at grid nodes, and several diagnostics are numerically fragile: erratic near-unit-root moments, µ>0 classification at machine-noise levels, and an analytic ρ_nx mapping that fails for persistent income. The comparison also conflates approximation error with model differences (debt limit, β, DEIR). The timing claims are implementation-dependent and not like-for-like. These weaken the headline attributions and the strength of the recommendations but do not overturn the qualitative conclusions, so substantial repair within the same paper is feasible.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper uses existing solution methods (FiPIt, 1OA/2OA, RSS, DynareOBC). The new ingredients are the 'targeted ψ' comparison design and a spectral-density comparison, not new algorithms. |
| empirical | MEDIUM | The paper delivers a systematic quantitative comparison across three standard models. It covers moments, IRFs, spectra, financial premia, and conditional macro responses, and it uses a literature survey of how ψ is set (Tables 1-2). The facts are bounded by a single calibration family and by the benchmark concerns raised in the issues. |
| theoretical | LOW | The only theoretical content is the closed-form h_b(ψ, b*) for log utility and i.i.d. income, the AR(1) mapping from ρ_b to ρ_nx, and heuristic cost-of-deviation arguments. These are illustrative, not new theory. |
| policy | LOW | The paper offers general practitioner guidance (prefer global methods when feasible; prefer 1OA among local methods). It does not evaluate any actual policy model, even though it surveys them in Table 2. |

Insight: MEDIUM — The paper gives a coherent explanation of why local DEIR solutions err. A near-unit-root NFA process amplifies small ρ_b errors, and a ψ large enough to fix persistence acts like an adjustment cost that removes precautionary savings. It also explains why 2OA ≈ RSS ≈ 1OA outside the first moments, and why Fisherian separation keeps real variables close across methods. Some of the explanation is quantitatively overstated (see issues), and the paper does not isolate approximation error from model change.
Repair scope: 2 — Substantial work within the existing design is needed. This includes a global solution of the DEIR model to separate approximation error from model change, refined or continuous-shock global benchmarks with off-grid accuracy checks, documented simulation and tolerance settings with standard errors, a corrected treatment of eq. (7), and a stronger local SS benchmark or narrowed claims. No new model or core framework is needed.
Revision path: (1) Add a global solution of the DEIR/stationarized model so that approximation error is separated from stationarity-assumption and debt-limit error; report which differences persist. (2) Verify the global benchmark: more shock nodes (e.g., Tauchen-Hussey with more points) versus the 2-point chains, grid-refinement checks, off-grid Euler errors with continuous-shock quadrature, and the tolerance and interpolation details. (3) Use the same shock process for local and global solutions, or quantify the discretization mismatch. (4) Correct or restrict the use of eq. (7) with persistent income, using the ARMA structure of b or the simulated mapping. (5) Document simulation lengths, burn-in, seeds, pruning for 2OA, and standard errors for near-unit-root moments, and explain erratic entries (Table 6). (6) For DynareOBC, state the tolerance defining µ>0, redo Table 10 and the binding frequencies with a robust threshold, clarify the accuracy metric units, and show results for the second-order/uncertainty-integrating DynareOBC or narrow the conclusions to first-order DynareOBC. (7) Make the timing comparison like-for-like (grid sizes, parallelism, simulation time, repeated runs), and fix the table and text inconsistencies. (8) Release code and settings.

### Econometrician: OK

Verdict: RESUBMIT
The paper is a careful, informative comparison with a clear mechanism: near-unit-root NFA, the role of ψ, and the lack of risk effects in first-order DynareOBC. The global-versus-local differences are large and mostly consistent across models. The main weakness is attribution. Local solutions solve a different economic model (DEIR, no calibrated debt limit, continuous shocks) from the global benchmark, whose parameters are calibrated to target moments. The paper therefore cannot cleanly say that local methods are 'inaccurate' rather than that DEIR-based models differ from the original model. Other weaknesses are an untested 'truth' (coarse shock discretization), no sampling uncertainty, a one-calibration scope, and first-order-only DynareOBC. These are repairable within the same paper. Results themselves remain informative.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper compares existing methods (1OA, 2OA, RSS, DynareOBC, and FiPIt, which comes from a companion paper). The new ingredients are mainly the 'targeted ψ' device, the frequency-domain comparison, and an analytic characterization of the local NFA decision-rule coefficient. None is a new estimator or solution algorithm. |
| empirical | MEDIUM | The paper gives systematic quantitative evidence of where and how much local (DEIR-based) solutions differ from global solutions. It covers three models, moments, impulse responses, spectra and, for the Sudden Stops model, constraint-binding premia and macro responses. The Sudden Stops comparison with a two-state, price-dependent constraint extends earlier comparisons in a bounded way. |
| theoretical | LOW | Analytics are limited to ρnx as a function of ρb (eq. 7) and the closed-form hb(ψ, b*) under log utility and i.i.d. income (eq. 9). These are small tools that support the interpretation. They are not a new theoretical result. |
| policy | MEDIUM | The paper gives practical guidance to applied and policy modelers. It shows how the stationarity-inducing DEIR parameter affects results, and it documents that all eight listed policy models use 1OA, most with small ψ. The guidance is bounded by the specific models and calibration studied. |

Insight: MEDIUM — The paper supplies a unifying explanation for why local solutions differ. NFA is near-unit-root, so small differences in ρb translate into large differences in ρnx, means and spectra. The ψ needed to match ρb acts like an adjustment cost that eliminates precautionary savings. The paper also explains why 1OA, 2OA and RSS are nearly identical (equal hb, negligible second-order terms, close steady states). The explanation is bounded by special-case analytics and a single calibration.
Repair scope: 2 — The main repair is analysis within the existing models. It would solve the DEIR model globally as a like-for-like benchmark and test numerical accuracy and discretization sensitivity. It would also add simulation uncertainty and correct the inconsistencies. It would not change the research question.
Revision path: (1) Add a like-for-like benchmark by solving the DEIR/adjustment-cost model globally. Then separate approximation error from specification error, and report the specification-error component against the original-model global solution. (2) Show that the global 'truth' is robust to grid size and to the number of shock points. Include continuous-shock or finer quadrature comparisons, and use identical shock processes for DynareOBC and the global solution. (3) Report standard errors or simulation-length sensitivity for the simulated moments, and confidence bands for the periodograms. (4) Equalize or document accuracy targets in the timing comparison, and evaluate Euler errors on regions where all methods impose the same constraints. (5) Include (or at least summarize) second-order DynareOBC and state-matched IRFs, and add robustness to calibration. (6) Calibrate the claims to what is shown ('local methods combined with DEIR'), and fix the numerical inconsistencies and mislabelled items noted.

## POST assessments

### Theorist: OK

Verdict: RESUBMIT
The paper is a useful, transparent comparison with a real mechanism. The qualitative results are credible: local DEIR solutions misstate NFA persistence and precautionary savings, high ψ removes precaution, and first-order DynareOBC omits risk. The main weakness is attribution. Part of each local-versus-global gap comes from solving a different economy, with a DEIR stationarity device instead of βR<1 plus a calibrated ad-hoc debt limit. Several peers confirmed that some comparisons are already like-for-like, so the problem is concentrated in the endowment, RBC and DynareOBC-DEIR comparisons. Other issues are the coarse and unchecked shock discretization of the benchmark, the unstated µ>0 threshold, the quantitatively failing eq. (7), the wrong fixed-cost argument, and the ill-conditioned local mean NFA. The apparent instability in Table 6 is mostly a coefficient-of-variation artefact and not a numerical failure. These problems are repairable inside the existing project. The central message survives, but the attribution and the breadth of the recommendations need narrowing.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper compares existing solution methods: FiPIt (from companion work), 1OA/2OA, RSS and DynareOBC. The new ingredients are the 'targeted ψ' calibration device, the frequency-domain comparison, and the closed-form hb(ψ,b*). None is a new algorithm or estimator. |
| empirical | MEDIUM | The paper gives systematic quantitative facts across three nested models. It shows how local DEIR solutions mis-state mean NFA and NX persistence, how spectra differ, and how SS premia and conditional responses differ. It also shows that precautionary savings vanish at the ψ needed to match persistence. These facts are bounded by one Mexico-based calibration family and by benchmark and attribution concerns. |
| theoretical | LOW | The analytics are limited to the AR(1) mapping from ρb to ρnx (eq. 7), the log-utility/iid closed form for hb (eq. 9), and the mean-NFA expressions (eq. 10). The quadratic-cost intuition is partly incorrect. Eq. (7) does not reproduce Table 4 for persistent income. These are interpretive tools, not new theory. |
| policy | LOW | The paper offers modest practitioner guidance: prefer global methods when feasible, prefer 1OA among local methods, and be wary of the arbitrary-ψ convention. Tables 1-2 document how common the practice is in research and policy models, but no policy model is evaluated. The guidance rests on one calibration family. |

Insight: MEDIUM — The paper gives a coherent organizing mechanism. NFA is near unit root, so small errors in ρb become large errors in ρnx, means and spectra. A ψ large enough to fix persistence acts as an adjustment cost that removes precautionary savings. 1OA, 2OA and RSS coincide because hb is nearly common and the second-order terms are small. First-order DynareOBC sets RP=0, so the EP gap comes mostly from SIP. The explanation is weakened by an incorrect fixed-cost argument and an eq. (7) that fails quantitatively under persistent income. It is also weakened by not separating specification error from approximation error, and by not noting that the local mean is ill-conditioned (1/(1-hb)).
Repair scope: 2 — The required work stays within the paper's models and code. It includes a global solution of the DEIR/quadratic-cost economy as a like-for-like benchmark, finer shock-discretization checks, a defined threshold for µ>0 with a robust Table 10, a corrected CV statistic, a corrected eq. (7) and fixed-cost argument, simulation documentation, and narrower headline claims. This is more than local rewording but does not require a new design.
Revision path: (1) Solve the DEIR or quadratic-cost version of each model globally and compare local approximations with it. Report separately the specification gap (original model vs DEIR model) and the approximation gap. State plainly which comparisons are already like-for-like (DynareOBC-βR<1 vs GLB, full RSS vs NDL-global). (2) Show that the global benchmark is robust to the number of shock nodes and grid points, to continuous vs discrete shocks, and to the NDL boundary treatment. Reconcile the σ(y) and ρ(y) gaps in Table 9. (3) Define the µ>0 tolerance relative to marginal utility and redo Table 10 and the binding frequencies with threshold sensitivity. Compare quintiles across solutions with the same state-matched initial conditions. (4) Replace the CV statistic for b with a standard deviation in GDP units. Document simulation length, burn-in, seeds and pruning, and add standard errors or multi-seed bands. Report the local mean-NFA sensitivity to ψ near the baseline, with Euler residuals along simulated paths. (5) Replace eq. (7) with the ARMA-based mapping or report the simulated mapping when ρz>0. Correct the quadratic-cost argument to a marginal-cost one. (6) Fix numerical inconsistencies (ψ values, timing ratios, ρ(y,b/y)=5.593, ρb citations). Qualify the speed, '1OA preferable', and 'full RSS poor' claims, and restrict the DynareOBC conclusions to the first-order variant.

### CS_Expert: OK

Verdict: RESUBMIT
The paper is a careful, informative comparison with a clear qualitative message that holds: DEIR-closed local solutions misstate NFA persistence and precautionary savings, and fixing persistence through ψ removes precaution. The gaps are large and consistent, and the debate left that qualitative message intact. The problems are attribution and verification, not the existence of the gaps. Local DEIR economies are compared with a differently specified global economy, and no global DEIR benchmark separates approximation error from specification error. This is partly mitigated by like-for-like cases (DynareOBC-βR<1, full RSS versus NDL). The global benchmark rests on coarse 2-point and 5-point shock chains with no convergence analysis, and the 'binding' classification in DynareOBC has no stated tolerance. The analytic eq. (7) fails quantitatively with persistent income. The Euler-error and timing claims are overstated relative to the paper's own tables, and numerical inconsistencies persist. Several initially suspect features proved to be metric artefacts: the erratic Table 6 entries come from the coefficient-of-variation statistic near a zero mean. The Table 9 volatility gap has plausible model-side explanations that the manuscript neither tests nor reports. These points leave the project substantially the same paper after meaningful repair.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper compares existing solution methods (FiPIt, 1OA/2OA, RSS, DynareOBC). The new ingredients are the 'targeted ψ' comparison design and the spectral-density comparison, not a new algorithm. |
| empirical | MEDIUM | Across three nested models the paper delivers systematic quantitative facts. These include the mis-statement of mean NFA and ρnx, the loss of precautionary savings at the ψ needed to match persistence, spectra, and Sudden Stop premia and responses. The facts are bounded by one calibration family and by benchmark and attribution concerns, so the advance is useful but not large. |
| theoretical | LOW | The analytics are limited to the AR(1) mapping from ρb to ρnx (eq. 7), the closed-form hb(ψ,b*) and E[b] under log utility and i.i.d. income, and a quadratic-cost reinterpretation of the DEIR. They support interpretation but are not new theory. Eq. (7) fails quantitatively with persistent income, and the 'fixed cost' argument is algebraically wrong. |
| policy | LOW | The practitioner guidance is useful but generic: prefer global methods when feasible, otherwise 1OA. No policy model is evaluated, and the recommendations are stated more broadly than the single-calibration evidence supports. |

Insight: MEDIUM — The paper gives a coherent unifying account. A near-unit-root NFA process amplifies small ρb errors into large ρnx, mean and spectral errors. A ψ large enough to repair persistence acts as an adjustment cost that eliminates precautionary savings. First-order DynareOBC has RP=0 by construction, so EP=(1−κ)SIP. Fisherian separation explains why real variables are close across methods. The explanation is bounded because several pieces are special-case or heuristic. The ill-conditioning of E[b] in 1/(1−hb) is not exploited, and the benchmark and model differences are not disentangled.
Repair scope: 2 — The repairs stay within the existing models and code. They include solving the DEIR or quadratic-cost economy globally so that approximation error is separated from specification error. They also include a convergence check of the global benchmark in shock nodes and grids, with off-grid Euler errors. A threshold for µ>0 and robustness of Table 10 are needed, and so are documented simulation settings with sampling uncertainty. Eq. (7) must be corrected, claims narrowed, and inconsistencies fixed. This is substantial work, but it neither changes the research question nor requires new core design.
Revision path: 1) Add a global (FiPIt) solution of the same DEIR or quadratic-cost economy the local methods approximate, so approximation error, stationarity-device error and the ϕ kink can be separated. Reserve the full-RSS comparison for the NDL global solution. Restrict language about 'local method error' to like-for-like comparisons. 2) Show that the global benchmark is stable to the number of shock nodes and grid points, including more Tauchen-Hussey nodes or continuous-shock quadrature versus the 2-point chains. Report off-grid Euler errors and document the NDL grid, bounds and interpolation. 3) Define a numerical threshold for µ>0 in DynareOBC and redo binding frequencies and Table 10 for a range of thresholds, for example relative to u′. Report whether the simulated exogenous processes match their targets, and explain the σ(y) and ρ(y) gaps in Table 9. 4) Replace eq. (7) with the ARMA-based mapping, or report the simulated ρb-to-ρnx mapping, when income is persistent. Correct the 'fixed cost' argument by restating it in marginal terms. 5) Document simulation length, burn-in, seeds, pruning and sampling error for near-unit-root local moments, and show the sensitivity of mean NFA to ψ near baseline. Report a standard-deviation measure for b that is not a coefficient of variation. 6) Make timing comparisons like-for-like (grid sizes, parallelism, repeated runs) and reconcile the 'two-thirds vs one-quarter' text with Table 5. Temper the Euler-error claim, since the RBC b-Euler errors for 2OA and GLB are essentially equal. Fix the numerical inconsistencies, and restrict the DynareOBC conclusions to first-order DynareOBC unless a second-order variant is reported.

### Econometrician: OK

Verdict: RESUBMIT
The paper's qualitative message survives the debate. DEIR-based local solutions misstate NFA persistence and mean NFA in a way driven by near-unit-root amplification, high ψ suppresses precautionary savings, and first-order DynareOBC omits risk. The main weakness is attribution. In the endowment, RBC and DynareOBC-DEIR comparisons the local and global solutions solve different economies (βR=1 with DEIR versus βR<1 with a calibrated ϕ). Some comparisons are already like-for-like: SS βR<1 and full RSS versus NDL. The paper's own framing bundles the stationarity device into 'local methods', so the problem is chiefly one of wording plus a missing DEIR-global benchmark, not a refutation. Other weaknesses are an under-validated discretized benchmark, undocumented simulation uncertainty, an unstated binding threshold that makes many 'binding' observations economically slack, an eq. (7) formula that fails quantitatively with persistent income, and over-general recommendations. Some apparent anomalies, such as the Table 6 σ(b)/σ(y) spikes, are metric artifacts (CV with a mean near zero), not instability. These are repairable within the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper compares existing solution methods: 1OA/2OA, risky steady state, DynareOBC and FiPIt. The new ingredients are the 'targeted ψ' comparison design, frequency-domain (periodogram) comparison and the closed-form h_b(ψ,b*) expression. No new estimator or algorithm is introduced. |
| empirical | MEDIUM | The paper offers systematic quantitative comparisons across three nested models. It covers NFA persistence, mean NFA and precautionary savings, NX autocorrelation, spectra, IRFs, and Sudden Stop premia conditional on a binding constraint. Several findings are new facts: precautionary savings vanish at the ψ needed to match persistence, and first-order DynareOBC understates SIP and EP. These facts are bounded by one calibration family and by the attribution problem between model differences and approximation error. |
| theoretical | LOW | The analytics are limited to ρnx as a function of ρb (eq. 7, valid only for AR(1) b), a closed-form h_b for log utility and iid income (eq. 9), and the E[b] expressions (eq. 10). The 'fixed cost' intuition after eq. (10) is flawed. These are supporting tools, not new theory. |
| policy | LOW | The paper gives practitioner guidance: prefer global methods when feasible, prefer 1OA among local methods, and beware small ψ. It surveys the methods used in policy models (Table 2) but evaluates no policy model, and the guidance rests on one calibration family. |

Insight: MEDIUM — The paper offers a coherent unifying mechanism. NFA is near-unit-root, so small ρb errors are amplified into NX moments, means and spectra. The ψ that restores persistence acts like an adjustment cost and removes precautionary savings. First-order DynareOBC has RP=0 by construction, so EP=(1−κ)SIP. Some of the supporting explanation is flawed: eq. (7) is wrong quantitatively with persistent income, and the 'fixed cost' argument is invalid. The attribution of gaps to approximation versus model change is not separated. Insight is therefore useful but bounded.
Repair scope: 2 — The repairs stay within existing models and code. They include a global solution of the DEIR/adjustment-cost model as a like-for-like benchmark, discretization and grid-refinement checks, simulation uncertainty and tolerance documentation, a corrected treatment of eq. (7), a threshold for µ>0, and narrowed claims. This is substantial new analysis but not a different paper.
Revision path: (1) Solve the DEIR-augmented or quadratic-cost model globally, with the same ψ, β and no ϕ. Decompose each local-versus-global gap into approximation error and stationarity-device error. Reserve 'approximation error' wording for the like-for-like comparisons (SS βR<1, full RSS versus NDL). (2) Show robustness of the global benchmark to shock nodes and grid size, and give details for the NDL case. Verify that simulated exogenous processes in all solutions reproduce target moments, and explain the σ(y) gap in Table 9. (3) Report simulation lengths, burn-in, seeds, pruning and standard errors or multi-seed variation for near-unit-root moments and spectra. Replace the CV statistic for b with a standard deviation of b/y. (4) State the numerical threshold defining µ>0 and redo Table 10 and the binding frequencies for several thresholds. (5) Replace eq. (7) with the ARMA mapping or report the simulated mapping for persistent income, and correct the fixed-cost argument. (6) Make timing and Euler-error comparisons like-for-like (grid sizes, repeated runs, regions where all methods share constraints). Fix the text and table inconsistencies. (7) Restrict the DynareOBC conclusions to the first-order variant, or report the second-order variant. Temper the recommendations ('1OA best', 'global faster', 'robust') to the cases examined.

## Current issue record

### I000001 / version 2

Originator: Theorist; stance: MAINTAIN
In the endowment and RBC models, and for DynareOBC-DEIR in the Sudden Stops model, the global benchmark (β≈0.92–0.94, an ad-hoc debt limit ϕ that binds at the deterministic steady state and is calibrated to hit mean NFA and σ(c), no DEIR) and the local solutions (β=1/R, DEIR with bdss set equal to ϕ, no representation of the occasionally binding limit) solve different economies. No global solution of the DEIR-augmented model is provided, so the gaps in mean NFA, ρb, ρnx, the ψ-dependence of results, and the verdict that local methods are 'poor approximations' cannot be split into approximation error, stationarity-device error and the policy kink at ϕ. The authors note that the largest NFA decision-rule gaps occur at ϕ. Not affected: the DynareOBC-βR<1 Sudden Stops comparison (same β and constraints as GLB) and the Table 6 comparison of full RSS with the NDL global solution (means -11.21 vs -10.778). The paper's framing that local methods require the stationarity device makes the comparison with the original model a legitimate practitioner benchmark. The defect is therefore chiefly one of attribution and wording, plus the missing DEIR-global benchmark.
For the endowment, RBC and DEIR-based comparisons, the local and global versions are not the same economy. Some of the 'errors' of local methods therefore reflect the model change, not just the approximation. Some comparisons, such as the Sudden Stops DynareOBC-βR<1 case, are already like-for-like.
Severity: 5.8; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000002 / version 1

Originator: Theorist; stance: MAINTAIN
The global benchmark uses coarse discretized shocks (a 5-point Tauchen-Hussey chain for the endowment model, 2-point Simple Persistence chains with 4 or 8 states for the RBC/SS models) with bounded support, whereas the local methods are driven by continuous Gaussian-type processes. The probability of binding (2.6%), the precautionary-savings level, and the third-moment/tail risk that drive mean NFA and premia all depend on this discretization. No convergence analysis in nodes or grids is shown. Euler errors are computed only on the discretized state space, so they do not certify accuracy against the continuous AR(1) process the local methods approximate. The DynareOBC accuracy test ('same sequence of shocks') is unclear about how continuous and discrete shocks are aligned.
The 'true' answer rests on very coarse shock approximations, and the paper does not show that the answer is stable when the approximation is refined.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000003 / version 1

Originator: Theorist; stance: MAINTAIN
The mechanism explanation for why mean NFA collapses to bdss as ψ rises is partly incorrect or unverified. (i) The DEIR is re-interpreted as a quadratic cost (ψ̃/2)(b'-bdss)², then decomposed into a 'variable' and a 'fixed' component, and the argument is that if the 'fixed cost' exceeds the precautionary benefit, deviating from bdss is suboptimal. A term independent of the choice cannot affect the optimum. The relevant force is the curvature of the penalty (the marginal cost), and the stated fixed component should be (ψ̃/2)bdss², not (ψ̃/2)bdss. (ii) Eq. (10) is derived only for log utility and i.i.d. income and is applied to a CRRA=2, AR(1) calibration. The authors concede that the ψ-dependence of hσzσz and gy is unresolved ('same direction or more than offset'). The equivalence of DEIR and quadratic costs holds only for the log-linearized Euler equation.
The explanation for why high ψ wipes out precautionary saving relies on a 'fixed cost' argument that does not make sense, and the supporting formula is only derived in a special case.
Severity: 4.0; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Theorist; stance: MAINTAIN
The headline recommendation that first-order solutions are preferable because they are very similar to second-order methods is over-general. The similarity is shown only within the DEIR-closed family, with small shocks and negligible quadratic terms, and it is partly a consequence of ψ making the NFA rule nearly linear. It fails for first moments, and the paper's own results show exceptions: RBC baseline 2OA vs RSS (large differences in moments, IRFs and periodograms), the interest-rate-shock experiments (Table 6, where baseline 2OA and RSS higher moments diverge), and full vs partial RSS. In addition, the finding that local methods 'do poorly at quantifying precautionary savings' is partly mechanical for 1OA, which imposes certainty equivalence by design.
The advice 'just use first-order' holds only in the particular setups tested and not across the paper's own examples.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Theorist; stance: MAINTAIN
The Sudden Stops comparison of premia and macro responses (Table 10) is conditional on µ>0, whose probability differs enormously across solutions (2.6% GLB vs 51.8% and 71.1% for DynareOBC). Conditional means are then taken over very different sets of states. The Sharpe-ratio and RP comparison is mechanical because RP=0 is imposed by construction in DynareOBC. The statement that DynareOBC 'underestimates the tightness of the constraint' is not a like-for-like comparison. The paper criticizes DynareOBC for non-monotone responses across µ-quintiles, yet the GLB column is also non-monotone (e.g., investment +2.70 in the second quintile and -1.76 in the first). Quintile boundaries are defined by each solution's own µ distribution.
Comparing 'when the constraint binds' across methods mixes very different situations and partly reflects built-in features of DynareOBC, so the size of the gap is not cleanly measured.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Theorist; stance: MAINTAIN
Impulse responses and some moments are not defined like-for-like. GLB IRFs are conditional forecast functions starting at the ergodic means E[b], E[k] (e.g., -0.41 for the endowment model). Local IRFs start at bdss (-0.51), or at the GLB average only in DynareOBC-DEIR. In a nonlinear model the response depends on the initial state, so part of the reported IRF gaps reflects different starting points and Jensen effects. In addition, CV-based statistics for b (Table note: σ(·) is the coefficient of variation for levels) explode when mean NFA is near zero or changes sign (e.g., σ(b)/σ(y)=1327.8 in Table 6), which makes comparisons across solutions with different means misleading.
Some of the impulse-response and variability gaps may come from starting points and units, not just from the solution method.
Severity: 3.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000007 / version 2

Originator: Theorist; stance: MAINTAIN
The speed claims are fragile and partly inconsistent. The text of Section 3.3 says local solutions take 'about 2/3rds of the time ... instead of 1/4th for the endowment model', whereas Table 5 shows local-to-GLB execution-time ratios of 1.44–1.68. The abstract's 'faster for the endowment model' rests on single-run timings of roughly 5.9 s against 8.5–9.9 s, with unreported global grid sizes and a global code that uses a parallel toolbox. Absolute gaps are small, and the paper's own DynareOBC runs show large sensitivity to simulation length and shocks (e.g., 350 s vs 268 s at 150,000 periods; 230 vs 42 s in another configuration). The ranking is therefore implementation- and configuration-specific. The cause of the endowment-model gap is not established (I no longer assert that it reflects Dynare pre-processing, which the manuscript does not state), and the abstract should be worded accordingly.
The 'global is as fast as local' claim depends on software and settings, and one sentence in the text contradicts the paper's own table.
Severity: 2.8; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000008 / version 1

Originator: Theorist; stance: MAINTAIN
There are several numerical inconsistencies between the Introduction and the body or tables. The Introduction reports targeted RBC ψ values of 0.0063 (2OA) and 0.0045 (RSS) and 'factors of 4.5 to 25', whereas Table 7 and Section 3.3 give 0.0109 (2OA) and 0.008 (RSS). Footnote 15 and the text give targeted ψ as 0.0468 vs 0.0469. The abstract and text claim that full RSS 'performs poorly in general' at approximating long-run NFA 'even if we remove the ad-hoc debt limit', while Table 6 shows full RSS mean E(b/y) of -11.21 to -3.08 against -10.78 to -3.96 for the NDL global solution, which is a reasonably close match. These should be reconciled and the claims calibrated.
Some numbers in the introduction do not match the tables, and one claim about the full RSS method is stronger than the table supports.
Severity: 2.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: CS_Expert; stance: MAINTAIN
The comparison does not isolate local-approximation error. The global benchmark solves a different model from the local ones. It has an occasionally binding ad hoc debt limit ϕ = −0.51 that equals the deterministic steady state, with β = 0.94 calibrated jointly with ϕ to match mean NFA and consumption volatility. The local models instead use β = 1/R and a DEIR that changes the Euler equation. Mean NFA and 'precautionary savings' are therefore measured relative to a debt-limit-pinned steady state that local methods cannot represent. No global solution of the DEIR model itself, with the same ψ and β as the local solutions, is reported, so gaps in means, ρ_b, ρ_nx, and spectra mix approximation error, stationarity-device error, and model differences. The statement that local methods 'do poorly at quantifying precautionary savings' is therefore not cleanly identified.
The 'right answer' and the approximations are not solving the same problem, so the gaps cannot all be blamed on the approximation method.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: CS_Expert; stance: MAINTAIN
The 'true' global benchmark uses coarse discrete shock approximations. The endowment model uses a 5-point Tauchen-Hussey chain. The RBC and SS models use symmetric 2-point 'Simple Persistence' chains with realizations ±1 s.d. for each of three shocks (8 states). Local methods use continuous AR(1)/VAR Gaussian shocks. Tail events, conditional covariances (risk premium), the probability and severity of the credit constraint binding (2.6%), and fourth-order features are all sensitive to this discretization. There is no convergence analysis with respect to shock nodes or grid size. Hence differences in premia, binding frequency, and conditional Sudden Stop responses could partly reflect the global discretization rather than local error. The same-shock-sequence DynareOBC accuracy test is also unclear when the global solution only admits discrete shocks.
The 'exact' answer rests on a very rough, few-point version of the random shocks, which may itself be off, particularly in rare, extreme situations.
Severity: 6.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: CS_Expert; stance: MAINTAIN
Eq. (7) assumes that b follows an AR(1) process. This holds approximately only when income is i.i.d. With persistent income, b_{t+1}=h_b b_t+h_y y_t is ARMA(2,1)-type and nx_t=q b_{t+1}−b_t inherits y's persistence. Plugging the reported ρ_b into (7) reproduces Table 4 for ρ_z=0 (e.g., ρ_b=0.995 gives ρ_nx≈0.238, matching) but fails badly for persistent income. For ρ_b=0.977 (the calibrated ρ_z=0.597 case) eq. (7) gives ρ_nx≈0.05, versus 0.54 reported; for ρ_b=0.993 (ρ_z=0.8), ≈0.19 versus 0.77 reported. The claim that the AR(1)-derived implications 'actually apply' (Section 2.5a) is therefore unsupported quantitatively for the calibrated case. Footnote 10's statement that NFA is an AR(1) is incorrect with persistent income, so the analytic amplification story only qualitatively explains the numerical ρ_nx gaps.
The formula used to explain why small errors in NFA persistence become big errors in net-export persistence does not match the paper's own numbers once income shocks are persistent.
Severity: 4.0; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000012 / version 2

Originator: CS_Expert; stance: MAINTAIN
Simulation design for the local-solution moments is not documented in the main text: simulation length, burn-in, seeds, the pruning treatment of 2OA (Andreasen et al. appears only in a footnote), and any standard errors or replications. The state is near unit root (rho_b of about 0.999), so finite-sample bias and variance of sample moments can be large (the paper itself notes slow convergence for DynareOBC). The apparently erratic sigma(b)/sigma(y) entries in Table 6 are not evidence of instability, because they reflect the coefficient-of-variation definition when mean b/y is near zero. The remaining concern is that mean NFA and variability gaps for near-unit-root local solutions come without sampling-error bands.
The paper does not say how long or how often the approximate models were simulated or how noisy the resulting averages are, which matters for very persistent series. The strange-looking Table 6 numbers are mostly a units issue, not a computing failure.
Severity: 3.2; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000013 / version 2

Originator: CS_Expert; stance: MAINTAIN
The DynareOBC binding frequencies and the conditional-on-mu>0 analysis depend on an unstated tolerance for classifying a period as binding. In Table 10 (DEIR panel), the quintile upper limits for log10(mu) are -15.38, -15.06, -14.86 and -14.66 for the first four quintiles, and only the fifth is near -5.6. The paper reports marginal utility of about 2.05E-05 (log10 = -4.688), so multipliers of about 1e-15 are roughly 1e-10 of marginal utility. They are economically zero, though not necessarily floating-point noise, and probably reflect solver or feasibility tolerances. Yet these observations are counted in Prob(mu>0) = 51.8% and 71.1% (vs 2.6% in GLB) and in the quintile means of macro variables. The Sudden-Stop responses for DynareOBC (e.g., consumption and investment above average when 'binding' in the DEIR case) and the Sharpe/premium comparisons are then driven largely by states with negligible multipliers. The threshold and robustness of binding frequency and conditional responses to it are not reported. Quintiles of mu are also compared across solutions with very different supports.
Many periods that DynareOBC labels as 'constraint binding' have a constraint multiplier that is effectively zero. The paper does not say what counts as binding, so the 'crisis' averages for the approximate method partly describe non-crisis periods.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000014 / version 1

Originator: CS_Expert; stance: MAINTAIN
The Sudden Stops conclusion that local methods fail to capture risk effects and premia rests on first-order DynareOBC, which by construction ignores uncertainty. The more relevant local alternative (second-order, integrating over future uncertainty) is dismissed in footnote 31 with the assertion that it was slow and produced results with negative autocorrelation of investment and net exports and near-zero NFA autocorrelation. No results are shown. Such pathologies are more suggestive of an implementation or numerical issue than a property of local methods. The abstract's and conclusion's statements about 'local solutions' in the SS model should be restricted to first-order DynareOBC, or the stronger variant should be evaluated.
The paper tests only a version of the approximate method that cannot capture risk by design, then concludes about 'local methods' in general.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: CS_Expert; stance: MAINTAIN
The accuracy evidence is weaker than the claim that global solutions 'yield significantly smaller Euler equation errors in all cases'. Euler errors are evaluated on the global solution's own state-space nodes with the discretized shocks, where the fixed-point iteration enforces the conditions by construction. This is visible in k-Euler errors of 3.84E-16 and 4.25E-16 for the global RBC and SS solutions. Off-grid and continuous-shock errors, which would capture interpolation and discretization error, are not reported. Local-solution errors are computed at points possibly far from the approximation center and at the debt limit, which the local methods do not handle. The error units and normalization are not defined. The DynareOBC accuracy measure ('maximum differences in log base 10 are 1.292 percent') is ambiguous in units and is computed against a global solution that uses a different shock structure.
The reported 'error' figures for the global method are measured where it is guaranteed to look good, and some error units are unclear.
Severity: 4.5; confidence: 6.8
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: CS_Expert; stance: MAINTAIN
The computational-speed claims in the abstract (global is faster for the endowment model, comparable for SS, and slower for RBC) rest on single-run timings that are not like-for-like. Grid sizes for the endowment model are not given, and the global code is run with the Parallel Computing Toolbox 'set to minimize execution time' on a 20-core machine, while the local methods run under Dynare. For the endowment model the 5.9 s versus 8.5 s difference plausibly reflects fixed Dynare overhead. Reported global times stop at the decision rules, while DynareOBC times necessarily include a 100,000-period simulation and are highly sensitive to T, simulation length, κ, and the number of shocks, as the paper's own sensitivity runs show (230 versus 42 s; 350 versus 268 s). No repeated-run variability is reported. The speed ranking is therefore implementation- and configuration-specific.
The speed comparisons depend on how each program was set up and what is counted as run time, so 'faster' or 'comparable' is shaky.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000017 / version 1

Originator: CS_Expert; stance: MAINTAIN
Reproducibility and internal-consistency gaps. The main text omits convergence tolerances, damping parameters, interpolation scheme, the endowment grid size, and DynareOBC settings (T, MILP tolerances, shock draws, seeds). The code is not described as released, although Mendoza-Villalvazo (2019) is cited for 'Matlab codes'. Several reported numbers are inconsistent or look mistyped. (a) ρ(y, b/y)=5.593 for targeted RSS in Table 5 is impossible for a correlation. (b) The text says ρ_b=0.996 is the GLB value in Table 5, but Table 5 shows 0.977 (0.996 is the RBC value). (c) ψ is given as 0.0468 and 0.0469. (d) RBC realizations are stated as ε^R_1=ε^R_2=0.0196, which would remove variation, and σ_εA is given as 0.013 and 0.0134. (e) Table 8's decision-rule difference entries are identical for 2OA and RSS under the baseline despite the large b_rss versus b_dss gap. (f) Figure notes say 'parametric' while the text says 'nonparametric' spectral estimates.
Key settings are missing and several numbers in tables and text conflict, making it hard to replicate or fully trust the reported results.
Severity: 3.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000018 / version 1

Originator: CS_Expert; stance: MAINTAIN
The practical recommendations ('favor global methods', '1OA is the best local alternative', 'results are robust') are stated more broadly than the evidence supports. They rest on one Mexican-based calibration family, small-variance shocks, specific DEIR forms, and a benchmark with the issues noted above. The finding that 1OA ≈ 2OA ≈ partial RSS follows partly from the near-zero second-order terms that occur when ψ is small and b_rss ≈ b_dss. In the baseline RBC model, 2OA and RSS clearly differ, and the full RSS fails in the endowment model with interest-rate shocks. The 'robust' statement in the conclusions should be qualified accordingly.
The 'use 1OA' and 'global is best' advice is stated too generally given the limited set of cases examined.
Severity: 3.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000019 / version 2

Originator: Econometrician; stance: MAINTAIN
In the endowment and RBC comparisons, in the DynareOBC-DEIR variant of the Sudden Stops model, and in the targeted-ψ exercises, the local solutions solve a different economy from the global benchmark. The local models use DEIR or no debt limit with βR=1 at the steady state. The global benchmark has βR<1 and a calibrated ad-hoc debt limit ϕ, with β and ϕ chosen to hit mean NFA and σ(c). Differences in mean NFA, σ(c), ρb and ρnx therefore mix approximation error, stationarity-device error and the policy kink at ϕ. The paper does not solve the DEIR or quadratic-cost model globally, so these components cannot be separated. The headline attribution of the gaps to 'local approximation' is thus not identified for these comparisons. Not affected: the DynareOBC-βR<1 Sudden Stops comparison, which uses the same β and constraints as GLB, and the full-RSS versus NDL-global comparison in Table 6. The comparisons remain valid descriptions of what a practitioner using DEIR would obtain. The defect is the attribution and wording, plus the missing DEIR-global benchmark.
For the endowment, RBC and DEIR-based comparisons, the local and global versions are different economies. Part of each 'error' of local methods therefore reflects the model change and not the approximation. Some comparisons, such as the Sudden Stops DynareOBC-βR<1 case and full RSS versus the no-debt-limit global solution, are already like-for-like.
Severity: 6.2; confidence: 7.0
Late: True; later valid response opportunities: 0

### I000020 / version 2

Originator: Econometrician; stance: NARROW
The global solution is treated as the 'true' benchmark but its numerical accuracy is not demonstrated. Income is a 5-point Tauchen-Hussey chain in the endowment model. The RBC and Sudden Stops shocks are symmetric two-point (±1 s.d.) Simple Persistence chains. The local methods use continuous AR(1)/VAR processes. Bounded two-point support and different higher moments affect precautionary savings, constraint-hitting probability and premia. Euler errors are evaluated only on the global grid. The manuscript reports no sensitivity to the number of shock nodes or grid points beyond a VFI check for the endowment model. Whether the Table 9 differences in σ(y) and ρ(y) are discretization, simulation or model effects is not diagnosed.
The 'right answer' is computed with a very coarse description of the shocks, and the paper does not show the answer is stable when this is refined.
Severity: 5.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000021 / version 1

Originator: Econometrician; stance: MAINTAIN
Simulated-moment and spectral comparisons lack uncertainty measures. The processes are near-unit-root (ρb 0.99-0.999). Periodograms are built from 4,500-period simulations with a Bartlett window of 100, and the DynareOBC moments from 100,000-period simulations that the authors admit converge slowly. No standard errors, replications or confidence bands are reported for the simulation-based moments, ρ estimates or spectra. Yet claims about frequency-specific over- or under-statement (e.g. the share of consumption variance at business-cycle frequencies) rely on visual comparison. Some figure notes call the spectra 'parametric estimates', while the text calls them nonparametric.
Many conclusions come from single simulated paths of highly persistent series, so some differences could be sampling noise, and the paper gives no way to judge this.
Severity: 4.6; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000022 / version 2

Originator: Econometrician; stance: NARROW
The Sudden Stops evidence about local methods rests on first-order DynareOBC without integration over future uncertainty. The paper acknowledges that this ignores risk effects by construction, so the large gaps in SIP, EP, constraint frequency and precautionary savings are largely mechanical. The second-order or uncertainty-integrating variant is reported only in footnote 31 as giving 'results that deviate sharply', with no results shown. The DEIR variant sets bdss equal to the global mean NFA, and IRFs start from different states (GLB at ergodic means, DynareOBC at deterministic steady states). The abstract's and conclusion's general statements about local methods in the SS model should be restricted to this configuration or accompanied by the stronger variant.
The tested approximate method leaves out risk by design. Its poor performance on risk-related outcomes is partly expected and does not show how local methods do in better configurations.
Severity: 4.2; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000023 / version 1

Originator: Econometrician; stance: MAINTAIN
The computation-time and accuracy comparisons are not on an equal footing. The timings come from single runs with different implementations (e.g. analytic RSS, Dynare vs Matlab FiPIt). Grid sizes and tolerances are not equalized for accuracy. No local method is tuned to a comparable accuracy target. Max Euler errors are evaluated on the global grid, including at the debt limit ϕ. The local methods do not impose ϕ, so they are penalized there by construction, as the paper itself says for the RBC model's NFA differences. The abstract's statement that the global method is 'easy to implement and faster' in the endowment model and 'comparable' elsewhere depends on these choices. Reported ratios (e.g. 5.9s vs 8.5-9.9s) are small in absolute terms.
The speed and accuracy rankings depend on implementation details and on where errors are measured, so the claim that the global method is as fast or faster is less firm than it seems.
Severity: 4.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000024 / version 1

Originator: Econometrician; stance: MAINTAIN
The generality of the recommendations (favor global methods, 1OA is the best local option, 'urge caution') exceeds the evidence. All results come from one Mexico-based calibration, a handful of one-at-a-time parameter changes, and DEIR as the only stationarity device for the main local comparison. The analytic characterization of hb (eq. 9) and E[b] (eq. 10) holds only for log utility and i.i.d. income, but it is used to interpret the σ=2, AR(1) results. The claim that 2OA≈RSS fails only if steady states differ by at least 40 percentage points is derived in that special case. In the paper's own RBC baseline the steady-state gap is large (36 vs -76 percent of GDP) and 2OA and RSS differ markedly. Other stationarity devices and other calibrations are not tested.
The strong general advice is based on one country's calibration and on formulas derived for a simplified case.
Severity: 4.8; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000025 / version 2

Originator: Econometrician; stance: NARROW
The 'targeted' calibration matches only the first-order autocorrelation of NFA, and the text asserts this 'gives the local methods the best chance' to match the global solution. Alternatives, such as targeting mean NFA or using the average NFA as the centre, are mentioned only in footnotes 6 and 20. Footnote 20 reports ρnx of 0.74 and 0.88 against 0.543 for mean targeting. The 'best chance' claim is therefore not demonstrated against alternative targets in the main text.
The claim that matching persistence is the best way to calibrate the local methods is not tested against other targets in the main text.
Severity: 2.0; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000026 / version 1

Originator: Econometrician; stance: MAINTAIN
Several reported numbers and descriptions are inconsistent. The text says targeted ψ matches ρb=0.996 'in Table 5', but Table 5 reports 0.977, and 0.996 is the RBC value. The text quotes the GLB ρnx as rising to 0.85 in Sec. 2.5 and as 0.77 in the Introduction, while Table 4 gives 0.768. Targeted ψ appears as 0.0468 and 0.0469. Table 5 lists ρ(y, b/y)=5.593 for the targeted 2OA, an impossible correlation. The Sudden Stops accuracy statistic is described as 'in log base 10' but reported as '1.292 percent'. The Table 4 panel iii label ('match baseline GLB ρb') conflicts with the text. The Figure 4/7/8 notes say 'parametric' while the text says nonparametric. These do not change the conclusions but reduce confidence in the tables' accuracy.
Some numbers in the text and tables do not match each other or are clearly mistyped.
Severity: 2.4; confidence: 7.8
Late: False; later valid response opportunities: 4

### I000027 / version 1

Originator: Theorist; stance: MAINTAIN
The diagnosis of the local-method mean-NFA 'error' omits an ill-conditioning and validity problem. With ψ=0.001, ρb≈0.999, so in eq. (10) E[b]-bdss = σz² hσzσz / (2(1-hb)) divides a second-order drift by 1-hb≈0.001–0.005, an amplification of roughly 200–1000. The resulting local means lie far outside the neighbourhood where a second-order expansion around bdss is valid. In the RBC baseline, 2OA gives E(b/y)=+0.73 and RSS +2.56 against bdss=-0.758, i.e. 150–330 pp of GDP from the expansion centre. In Table 6, partial RSS E(b/y) moves from -0.45 to +0.94 as σzR rises to 2.5%, while GLB moves about 3 pp. Shocks have standard deviation about 0.03. Neglected cubic and higher terms, and Jensen terms in the exponential DEIR and the interest-rate process, are then first-order for the mean. Hence sign flips and ranking reversals (2OA over- vs RSS under-estimating NFA) mostly reflect where a nearly non-stationary linear recursion drifts, not a measure of how well local methods quantify precautionary savings. The paper does not check that simulated local paths remain in a region with small Euler residuals, nor present local means as conditioning-sensitive.
With the usual tiny ψ, the local approximation lets average NFA wander very far from the point it was built around. Its average is then driven by tiny terms magnified about a thousand-fold, so the big 'errors' in mean NFA reflect an approximation used outside its range as much as a failure to capture precaution.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000028 / version 2

Originator: CS_Expert; stance: NARROW
In the Sudden Stops comparison, Table 9 shows σ(y)=0.039 (GLB) against 0.032 for both DynareOBC variants, and ρ(y)=0.825 against 0.752 and 0.754. Table 8 (RBC) shows local and global values close. The manuscript neither explains the gap nor reports a check that the simulated exogenous processes (TFP, interest rate, price) reproduce their target standard deviations and autocorrelations in either solution. Candidate causes are not separated: (a) discretization of shocks in GLB; (b) feedback of frequent binding in the local solutions onto real allocations; (c) simulation length, seed and finite-sample bias for a near-unit-root state. Without this, part of the Section 4 differences in persistence, impulse responses and periodograms cannot be attributed cleanly to the constraint approximation.
The global and approximate Sudden Stops runs show different output volatility and persistence, and the paper does not say why. It could come from the shocks, from the constraint binding so often in the approximate runs, or from simulation settings, so the gap cannot be cleanly blamed on the solution method.
Severity: 3.5; confidence: 4.0
Late: True; later valid response opportunities: 0

### I000029 / version 1

Originator: CS_Expert; stance: MAINTAIN
The 'Global with NDL' benchmark in Table 6 is used as the comparator for the full-RSS conclusion, but its numerical validity is not documented. Under the NDL, the global solution places mean b/y at -10.8 (-4.0 for sigma_zR = 2.5%), with sigma(c)/sigma(y) of about 9.7. By the manuscript's own formula, NDL = -min(e^z y_bar - A)/r, with A = 0.282, r = 0.059 and sigma_z = 0.0327. The NDL is then of order -11 times mean income, depending on the lowest income node. The ergodic mean is therefore within a few percent of the boundary, where consumption approaches zero and marginal utility c^-2 is singular. The grid's lower bound, node count, interpolation of c^-sigma near the boundary, the 5-point Tauchen-Hussey minimum node (which sets the NDL), and Euler errors are not reported for this case. A truncated or poorly interpolated grid at the boundary can shift the ergodic mean and the volatility of consumption. The statement that full RSS is 'closer to the GLB solution with the NDL' and 'performs poorly in general' at approximating NFA relies on this unverified benchmark. The economy it describes (agents sitting at the debt limit with near-zero consumption) is also far from the calibrated one.
The 'no debt limit' global benchmark puts the economy almost at its extreme borrowing edge, where the math is delicate. The paper shows no checks that this benchmark was computed accurately, yet it is used to judge the risky-steady-state method.
Severity: 3.5; confidence: 4.2
Late: False; later valid response opportunities: 2

## Availability and diagnostics


## Usage

Calls: 14; attempts: 18

Total tokens: 2330640

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
