# Referee Report

**Manuscript:** "Approximately Right?: Global v. Local Methods for Open-Economy Models with Incomplete Markets" (FEDS 2020-006)
**Authors:** Oliver de Groot, C. Bora Durdu, Enrique G. Mendoza

---

## 1. Summary of the paper

The paper asks how well widely used *local* (perturbation-based) solution methods approximate *global* (nonlinear, fixed-point) solutions of small-open-economy (SOE) models with incomplete asset markets. The authors document (Tables 1–2) that the literature and eight central-bank/policy models overwhelmingly rely on first-order approximations combined with a "stationarity-inducing" device — most commonly Schmitt-Grohé and Uribe's (2003) debt-elastic interest rate (DEIR) function with a deliberately "inessential" elasticity parameter ψ ≈ 0.001.

Three canonical models are solved: (i) an endowment economy (Section 2), (ii) an RBC model with working capital and adjustment costs à la Mendoza (2010) (Section 3), and (iii) a Sudden Stops (SS) model with an occasionally binding collateral constraint (Section 4). Local solutions use first-order (1OA), second-order (2OA), risky steady state (RSS, full and "partial"), and DynareOBC (Holden 2016a); the global benchmark is the FiPIt fixed-point-iteration algorithm of Mendoza and Villalvazo (2019). Comparisons are made in the time domain (long-run moments, IRFs), the frequency domain (nonparametric periodograms), and — for the SS model — in terms of shadow interest premia, equity premia, Sharpe ratios, and macro responses conditional on a binding constraint.

Main findings:

1. NFA is a near-unit-root process in all three models under both approaches, and *small* differences in ρ_b translate into *large* differences in the autocorrelation of net exports (an analytic point, eq. 7) and in the mean of NFA (i.e., measured precautionary saving).
2. Local methods badly mis-measure precautionary saving. 1OA imposes certainty equivalence by construction; 2OA and RSS can over- or under-shoot depending on the model and calibration.
3. 1OA, 2OA and partial RSS deliver nearly identical second and higher moments, IRFs and spectra, because (a) the quadratic/cross terms in the 2OA NFA rule are numerically negligible and (b) b^dss and b^rss are close unless they differ by ≥40 pp of GDP. Hence 1OA is the preferred local method if first moments are not the object of interest.
4. "Targeted" calibrations (ψ set so the local ρ_b matches the global ρ_b) improve second moments but require solving the global model first, imply much larger ψ (0.0045–0.047, i.e., a 4.5–25× larger interest elasticity), and effectively eliminate precautionary saving by making deviations of b from b^dss very costly. An elegant analytic result (eq. 10 plus the SGU quadratic-cost equivalence) rationalizes this.
5. In the SS model, first-order DynareOBC ignores the *risk* of hitting the constraint: it understates the shadow premium (0.13–0.8% vs. 2.6%), the equity premium (0.1–0.64% vs. 2.2%), the Sharpe ratio (0.04–0.25 vs. 1.16), and the macro contraction when the constraint binds; with an unconstrained steady state it produces *counterfactual* Sudden Stops (consumption and investment above average, trade balance below average when μ>0).
6. Computationally FiPIt is faster than local methods in the endowment model, slower in the RBC model, and of comparable speed to DynareOBC in the SS model; Euler-equation errors are always much smaller globally.

---

## 2. Importance and originality of the question

The question is genuinely important and the paper is timely. The mapping in Tables 1–2 is, to my knowledge, the most systematic documentation available of *how* the profession actually closes incomplete-markets SOE models, and the finding that policy institutions almost uniformly use 1OA+DEIR gives the exercise real-world bite. The paper's central insight — that ψ is not an innocuous "stationarity device" but effectively *pins down the autocorrelation of NFA*, and hence (through eq. 7) the autocorrelation of net exports and (through eq. 10) the amount of precautionary saving — is a genuinely useful, and I think under-appreciated, contribution. Equation (9) and Figure 1 turn what is often treated as a numerical nuisance into a transparent economic statement.

The contribution is methodological rather than substantive, and the individual ingredients are not new (Schmitt-Grohé and Uribe 2003 already noted the near-equivalence of stationarity devices; Rabitsch et al. 2015 and Dou et al. 2019 compared local and global methods in related settings). But the systematic, multi-model, multi-domain comparison — and especially the analytic characterization of ψ's role and the DynareOBC/SS comparison — is new and valuable.

---

## 3. Relation to the literature

The positioning relative to Taylor–Uhlig (1990), Rabitsch–Stepanchuk–Tsyrennikov (2015), Dou et al. (2019) and Holden (2016b) (pp. 7–8) is clear and the differentiation is credible. Two comments:

- **The contradiction with Holden (2016b) deserves more than one sentence.** On p. 8 the authors note that Holden found DynareOBC close to the global solution in an endowment model with a constant debt limit, while they find sharp discrepancies in the SS model, and attribute the difference to two endogenous states and a price-dependent constraint. This is plausible but untested. Since the authors already have the endowment-model machinery and a DynareOBC implementation for it (Figure 9, Appendix C.5.1), it would be straightforward and highly informative to *replicate Holden's setting* and then add features one at a time (price-dependent collateral, second endogenous state, working capital in the constraint) to isolate what drives the divergence. Without this, a reader cannot tell whether the negative verdict on DynareOBC is about the algorithm or about the specific model.
- **Related literatures are missing.** There is a large accuracy-comparison literature (e.g., the Judd–Maliar–Maliar–Valero line on accuracy measures, the projection/Smolyak literature) and a growing literature on higher-order and pruned perturbation for models with risk premia. The paper cites Andreasen–Fernández-Villaverde–Rubio-Ramírez (2018) only in a footnote (fn. 9) and Fernández-Villaverde et al. (2011) in passing. Given that the headline recommendation is "prefer global unless the curse of dimensionality binds," the paper should engage with modern *global* methods designed to mitigate that curse, since these change the terms of the trade-off the paper is adjudicating.
- **Aiyagari's Natural Debt Limit** is attributed on p. 9 both to the Inada condition and to Aiyagari (1994); the reference list also omits several works cited in Tables 1–2. The bibliography needs a careful pass (e.g., Mendoza and Smith is cited in the text as both 2005 and 2006; Aguiar–Gopinath appears as 2006 in the Introduction and 2007 in the references).

---

## 4. Validity of the conceptual argument

The conceptual core is sound and, in places, elegant.

**Strengths.**
- Equation (7) linking ρ_nx to ρ_b is a clean and useful result that makes the "near-unit-root amplification" argument precise.
- Equation (9), giving h_b(ψ, b*) in closed form under log utility and i.i.d. income, with the ψ=0 limit delivering roots {R, 1} (non-stationarity) and ψ>0 delivering a stable root, is a nice analytic complement to the SGU numerical result.
- The quadratic-cost reinterpretation of DEIR (p. 21) and the decomposition of the implied cost into "variable" and "fixed" components to explain why precautionary saving vanishes as ψ rises is intuitively convincing and, combined with eq. (10), gives the paper its most valuable theoretical payoff.
- The discussion of why βR<1 is a *general-equilibrium implication* rather than an arbitrary assumption (pp. 3, 10) is correct and well made.

**Concerns.**
1. **The "risk" channel in DynareOBC is asserted rather than decomposed.** Section 4.1 argues persuasively that first-order DynareOBC ignores the risk of hitting/leaving the constraint, and that this kills RP_t and (via eq. 22) raises q_t and hence borrowing capacity. But the paper never quantifies the decomposition. Table 10 shows RP ≈ 0.1% in the global solution against an overall EP gap of 2.2% vs. 0.6%, so *by the paper's own numbers* the missing risk premium accounts for a small fraction of the EP gap; the bulk comes from the understated SIP (i.e., understated multiplier). The text does acknowledge this ("this accounts for a small fraction of the differences in EP," p. 47), but the narrative in the abstract, introduction and conclusion emphasizes "risk effects" as the main culprit. This is a genuine internal tension. The paper should either (i) show that the understated μ is itself *caused* by the missing risk channel (plausible, via precautionary saving shifting the ergodic distribution away from the constraint — but note that this cuts the *other* way: more precautionary saving should make the constraint bind *less*, not more), or (ii) reframe the mechanism more carefully. As written, the explanation for why DynareOBC has the constraint binding 52–71% of the time but with tiny multipliers, while the global solution has it binding 2.6% of the time with large multipliers, is not fully worked out.
2. **Is ρ_b the right target?** The "targeted calibration" strategy is motivated by "approximating closely the autocorrelation of the equilibrium law of motion of NFA gives the local methods the best chance to match the global solution" (p. 14) and footnote 6 says targeting the autocorrelation beat targeting mean NFA. But the paper then shows that this target *destroys* the first moment (footnote 20 reports that targeting E[b/y] instead badly misses ρ_nx). This is an important trade-off and deserves to be foregrounded rather than relegated to footnotes: with one free parameter one cannot match two moments, and the paper's negative verdict on local methods is partly a statement about this under-identification. A short subsection formalizing the trade-off (e.g., the frontier in (ψ, b^dss) space, since b^dss is *also* a free parameter that the authors fix exogenously) would strengthen the argument considerably. Indeed, why not calibrate ψ *and* b^dss jointly to match both E[b/y] and ρ_b? This is the natural two-parameter analogue of the authors' own global calibration strategy (which uses β and φ to match two moments), and its omission is a real gap.
3. **The comparison is not fully apples-to-apples.** The global solutions use an ad-hoc debt limit φ and β calibrated jointly to match E[b/y] and σ(c)/σ(y) (pp. 13, 29), whereas the local solutions have *no* debt limit and a β pinned by 1/R. The "full RSS" solution then fails dramatically (E[b/y] = −11.2, Table 5) partly *because* it lacks φ, as the authors note (p. 19). But this means part of the measured discrepancy is attributable to differences in model specification, not solution method. The authors do report a global solution with the NDL instead of φ in Table 6, which helps, but the main tables do not. I would like to see the endowment and RBC comparisons repeated with the *same* model (same β, same debt limit) solved both ways, with the DEIR turned off and βR<1 — precisely the "DynareOBC-βR<1" logic the authors use in Section 4 and correctly identify as the preferable comparison there ("Dynare-βR<1 uses the exact same calibration as the GLB solution," p. 42). Applying that same logic to the endowment and RBC sections would make the core comparison much cleaner.

---

## 5. Data and measurement

There is no new data. Calibration targets are standard and appropriately sourced (Uribe–Yue 2006 for the interest rate; Lane–Milesi-Ferretti 2006 for NFA/GDP; Mexican data 1965–2005 for consumption volatility; Mendoza 2010 for the RBC/SS parameters). Two points:

- The Mexican NFA/GDP average of −44% is reported for 1985–2004 while the consumption moment is for 1965–2005 (p. 13). Minor, but sample consistency should be noted or harmonized.
- The paper treats the *targets* as fixed and asks which method matches the *global model's* moments, not the data's. That is the right design for a methods paper, but it does raise the question of external relevance: if a researcher's aim is to match data moments, and both methods can be calibrated to hit the same data targets, how much does the choice of method matter for *inference about the data*? The paper gestures at this (e.g., p. 18: "in order for the local methods to yield an accurate approximation to the model's true value of ρ_nx to contrast with the data...") but never runs the obvious experiment: calibrate each method to match the same set of *data* moments and then compare the implied structural parameters and counterfactuals. That experiment would make the paper far more useful to applied researchers, because it speaks directly to whether local methods lead to biased *parameter estimates* and *policy conclusions*, which is what practitioners actually care about.

---

## 6. Numerical strategy, accuracy and inference

**Strengths.**
- Multiple accuracy diagnostics: maximum absolute Euler-equation errors, and mean/max percent differences in decision rules for b, k, c over the ergodic support (Tables 5, 8). This is good practice.
- The robustness check solving the endowment model by value function iteration (fn. 4, Appendix D.1) and with Uzawa/Epstein endogenous discounting (fn. 5) is reassuring.
- Explicit hardware/software reporting and the caveat that FiPIt is not guaranteed to converge (fn. 4).
- The frequency-domain comparison is a genuinely novel dimension in this literature and yields findings (local methods over-weight low frequencies for b and nx and under-weight high frequencies for c) that are *not* obvious from the moment tables.

**Concerns.**
1. **No standard errors anywhere.** Simulated moments in Tables 5, 6, 8, 9 are reported to three decimals with no indication of simulation uncertainty. This matters most for the SS model: Table 9 reports 100,000-period simulations for DynareOBC vs. exact ergodic computation for FiPIt, and footnote 34 explicitly acknowledges finite-sample bias in autocorrelation estimators for near-unit-root processes. Comparing an *exact* ergodic moment to a *simulated* moment and attributing the gap to the solution method conflates two sources of error. The authors should (i) report Monte Carlo standard errors across simulation replications, and (ii) compute the *global* solution's moments by simulation of the same length and with the same shock sequence, so that the comparison isolates the method. This is done for the accuracy metric (the consumption-path comparison, p. 43) but not for the moments.
2. **Euler-equation errors are reported for local solutions on the global grid** (Table 5 note), which is the right idea, but the units are unclear (are these in consumption-equivalent terms? log10? relative?). Table 9 reports "Max. Abs. b Euler eq. error" of 2.62E-04 for FiPIt in the SS model versus 9.6E-05 in the endowment model — some guidance on what magnitude is economically negligible would help. Reporting errors in consumption-equivalent units (as is standard) would make them interpretable.
3. **Discretization.** The endowment model uses a 5-point Tauchen–Hussey chain; the RBC and SS models use *two-point* symmetric chains with the "Simple Persistence Rule" for three shocks (8 states), with the restriction ρ_A = ρ_R imposed (p. 29). Two-point shock approximations are coarse. Since much of the paper's argument concerns precautionary saving and tail events (the constraint binds 2.6% of the time in the global SS solution — i.e., in the far left tail), the coarseness of the shock grid is a first-order concern for the *global* benchmark itself, which is the presumed "truth." I would want to see the key SS results (especially Prob(μ>0), the quintile distribution of μ, and the financial premia in Table 10) recomputed with a finer shock discretization (e.g., 3- or 5-point chains per shock, or a Tauchen discretization of the VAR) before accepting the magnitude of the DynareOBC failure. The same applies to the bond grid (80 nodes in the RBC model, 30 for capital) — grid-refinement robustness should be documented.
4. **Where does "truth" come from?** The paper treats FiPIt as the benchmark, but FiPIt is itself approximate (discretized shocks, discretized states, interpolation, a convergence criterion that is never stated, and no contraction-mapping guarantee). The VFI check in Appendix D.1 is for the endowment model only. For the two-state RBC and SS models — where the stakes are highest — there is no independent verification. A cross-check against a different global method (time iteration, endogenous grids, or a projection method) for the SS model would substantially raise confidence.
5. **DynareOBC implementation choices.** The results hinge on T (path length ≥ 60), simulation length (100,000), and first-order-without-integration. Footnote 31 reports that second-order-with-integration produced results that "deviate sharply" from both FiPIt *and* first-order DynareOBC — including negative serial autocorrelation of investment and near-zero autocorrelation of NFA. That is a striking statement that deserves to be in the main text with the actual numbers, not a footnote, because a reader will reasonably ask whether the second-order-with-integration variant is the *fair* comparison (it is the variant designed to capture precautionary saving, which is the paper's central criticism) and whether its poor behavior reflects a genuine failure or an implementation/tuning problem. As it stands, the paper criticizes DynareOBC for ignoring risk while dismissing the version that does not ignore risk in a footnote. This is the single most important gap in Section 4.
6. **Sensitivity to T and simulation length** should be reported systematically (Appendix D Table 4 apparently has some of this — 150,000 periods, alternative κ — but the main text should summarize it).

---

## 7. Do the results support the conclusions?

Mostly yes, with qualifications.

**Well supported:**
- 1OA ≈ 2OA ≈ partial RSS for second and higher moments, IRFs and spectra. This is supported analytically (eq. 9, negligible h_bb, h_yy, h_by), numerically (Tables 4, 5, 8) and graphically (Figures 3, 5–8), and the conditions under which it fails (large b^dss − b^rss gap, as in the RBC baseline) are correctly identified. The recommendation that 1OA is the preferred local method conditional on using a local method is well established.
- Local methods mis-measure the *level* of NFA/precautionary saving. Figure 2 and eq. (10) make this convincingly.
- The ρ_b → ρ_nx amplification mechanism.
- ψ ≈ 0.001 is *not* innocuous for the autocorrelation of net exports. This is a clean, actionable result.

**Less well supported:**
- **"These findings favor global methods."** The speed comparisons are equivocal by the authors' own account (FiPIt faster for the endowment model, slower for RBC, comparable for SS), and the curse of dimensionality is acknowledged as binding. The paper's models have at most two endogenous states; the policy models in Table 2 have dozens. The conclusion therefore does not follow for the class of models the paper motivates itself with in Tables 1–2. A more defensible framing: the paper shows that when a global solution is *feasible*, it should be preferred, and it quantifies what is lost when it is not — which is valuable but narrower than the current claim.
- **The abstract's claim that "the global method is easy to implement and faster than local methods."** This holds only for the endowment model. The abstract overstates.
- **The DynareOBC verdict** is weakened by (a) the un-replicated contradiction with Holden (2016b), (b) the footnoted dismissal of the second-order-with-integration variant, and (c) the coarse shock discretization in the benchmark.
- **Table 10, Panel c (DynareOBC-DEIR) is anomalous enough to warrant a diagnostic.** A method that has the constraint binding 71% of the time, with multipliers of order 10^−15 in the first four quintiles (log10 μ ≈ −15), and that delivers *positive* consumption and investment deviations when μ>0, looks less like a bad approximation than like a numerically degenerate configuration in which the constraint is "binding" only in the sense of being satisfied with equality at essentially zero multiplier. The authors should investigate whether these are true binding events or numerical artifacts of the mixed-integer program's tolerance, and report the constraint slack alongside μ.

---

## 8. Robustness, alternative explanations, external validity

Robustness is reasonably thorough within the chosen design (Section 3.3 and Appendix D vary shock volatilities, CRRA, corr(ε_A, ε_R), β; Table 6 adds interest-rate shocks; Appendix D.1 checks VFI and Uzawa/Epstein preferences). The findings appear robust to these perturbations.

Remaining issues:

- **Alternative stationarity devices are not examined.** The paper's entire local-methods critique runs through DEIR. Schmitt-Grohé and Uribe (2003) offered three devices, and Table 1 shows endogenous discounting (ED) is used in ~8 papers and by the Bank of England and the IMF. Since endogenous discounting (Uzawa/Epstein) delivers a well-defined *stochastic* steady state and therefore has some claim to capturing precautionary saving in a way DEIR cannot, and since the authors already solve the endowment model globally with those preferences (fn. 5), it is a notable omission not to run at least the endowment-model local comparison under ED. Without it, the paper's conclusions are conclusions about DEIR, not about local methods per se — and the title and abstract should say so if the analysis is not extended.
- **Only one data calibration (Mexico).** Emerging-economy calibrations have high shock volatility and a high interest rate; the near-unit-root property of NFA and hence the amplification mechanism may be quantitatively less severe for advanced-economy calibrations, and the policy models in Table 2 are overwhelmingly advanced-economy models. A brief advanced-economy calibration would speak directly to the paper's motivating audience.
- **External validity to large models.** As noted above, the extrapolation from 1–2 endogenous states to policy-scale DSGE models is not established and should be softened.

---

## 9. Clarity, organization and presentation

The paper is generally well written and the structure (endowment → RBC → SS) is logical and pedagogically effective. Tables 1 and 2 are excellent and will be widely cited. The analytic results in Section 2 are a highlight.

However, presentation needs substantial work before publication:

1. **Length and repetition.** At 75 pages with 11 figures, 10 tables and extensive appendices, the paper is long, and the summary paragraphs at the end of each section repeat material already stated in the Introduction and repeated again in the Conclusions. The Introduction alone runs ~7 pages and previews nearly every number in the paper. I would cut the Introduction by half and compress the end-of-section summaries.
2. **Figure 1 is unreadable.** The annotations are garbled in the manuscript I received (a mix of overlapping formulas and text boxes), axis labels are inconsistent, and the three curves for b* ∈ {0, −0.41, −0.51} are described in the note but not clearly distinguished in the plot. Since this figure carries the paper's key analytic message, it must be redrawn cleanly.
3. **Table 10 is rotated 90° and rendered in reversed/garbled text** in the version I received, making the paper's central SS results essentially unreadable. This must be fixed.
4. **Figure 9 lacks axis labels, panel titles and legends** in the version provided; the note in the text (p. 38) does the work that the figure should do. Given that this figure is the paper's only illustration of *how* DynareOBC works, it should be self-contained.
5. **Figure 4, 7, 8, 11 notes say "parametric estimates of spectral density functions"** while the text (p. 22) says the periodograms are *nonparametric* (Bartlett window, smoothing parameter 100). These must be reconciled. Also, the y-axes are on log scales with no units; state whether the vertical axis is the spectrum of levels, logs, or HP-filtered data, and how the series were detrended before the spectral estimation (this matters a great deal for near-unit-root series).
6. **Table 5's σ(·) definition** ("coefficient of variation for variables in levels and standard deviation for variables in ratios") makes rows non-comparable; e.g., σ(b)/σ(y) = 62.3 for 2OA baseline is hard to interpret. Some of these numbers are extreme (σ(b)/σ(y) = 1327.8 in Table 6) and presumably reflect a near-zero mean in the denominator of a coefficient of variation. These should be flagged and, ideally, replaced by a stable normalization.
7. **Typos and inconsistencies:** "20A" for "2OA" throughout (pp. 5, 19, 22, 25, 35); "Hugget" for "Huggett"; "underesestimates" (p. 18); "Courdacier" vs. "Coeurdacier" (p. 23); "Scmitt-Grohe" (p. 12); "5.593" where "0.593" is clearly intended (Table 5, ρ(y,b/y) for 2OA targeted); "Durdu et. al" (p. 2); the discount factor for local solutions is given as 1/(1+r) = 0.944 in Table 3 while the text says 0.9211 for the RBC (p. 29, Table 7) — consistent but worth a unifying note. The title page shows "Title: Unknown," presumably an artifact.
8. **Equation (2) and eq. (5)**: the interpolation step in FiPIt is described in words but the convergence criterion and the updating weight in the convex combination are never given. Please report them.
9. **Section 4.1's description of DynareOBC** would be clearer with an explicit statement of the mixed-integer linear program being solved, or at least a precise reference to the relevant equations in Holden (2016a).

---

## 10. Recommendation

The paper addresses a question of real practical importance, contains genuinely useful analytic results (eqs. 7, 9, 10 and the quadratic-cost reinterpretation of DEIR), and its documentation of practice (Tables 1–2) is a service to the profession. Its core positive finding — that 1OA, 2OA and RSS are near-equivalent for second and higher moments, and that the "inessential" ψ silently pins down ρ_b and hence ρ_nx and precautionary saving — is well established and will change how careful researchers think about closing these models.

But the paper is not yet ready. The four most important issues are:

**(A) Make the local-vs-global comparison specification-neutral.** Run the endowment and RBC comparisons with identical models (same β, same debt limit, βR<1, no DEIR) so that measured discrepancies are attributable to the *method* rather than to auxiliary assumptions. The authors already recognize this logic in Section 4 ("Dynare-βR<1 uses the exact same calibration as the GLB solution").

**(B) Confront the second-order-with-integration DynareOBC variant in the main text.** Footnote 31 dismisses the one variant of the method that is designed to capture the risk channel the paper criticizes DynareOBC for omitting. This must be reported with numbers and diagnosed. Relatedly, replicate Holden's (2016b) endowment setting to identify what drives the divergence in conclusions.

**(C) Establish the reliability of the global benchmark.** Refine the shock discretization (two-point chains are too coarse for a paper whose central object is tail behavior and a constraint that binds 2.6% of the time), document grid-refinement robustness, report the convergence criterion, and cross-validate the SS solution against a second global method.

**(D) Put simulation uncertainty on the table.** Compare simulated moments to simulated moments (same length, same shocks) with Monte Carlo standard errors, rather than exact ergodic moments to 100,000-period simulations.

Secondary but valuable: (E) calibrate ψ *and* b^dss jointly to match both E[b/y] and ρ_b, which is the natural two-parameter analogue of the authors' own global calibration and would considerably sharpen the "can local methods be fixed?" question; (F) extend at least one comparison to endogenous discounting, since the paper's conclusions are currently conclusions about DEIR; (G) soften the claims about speed and about extrapolation to large models; (H) a thorough presentational pass, especially on Figure 1, Figure 9 and Table 10, which are currently illegible.

I would characterize this as a **major revision**. The analytical contribution is solid and the exercise is worth doing; the empirical/numerical execution needs to be tightened so that the strong negative verdict on local methods — and especially on DynareOBC — is attributable to the methods rather than to specification differences, discretization coarseness, or implementation choices.