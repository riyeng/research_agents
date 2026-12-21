# Referee Report

**Manuscript:** "Approximately Right?: Global v. Local Methods for Open-Economy Models with Incomplete Markets" (de Groot, Durdu and Mendoza, FEDS 2020-006)

---

## 1. Summary

The paper asks how well commonly used local solution methods approximate the equilibrium dynamics of small-open-economy models with incomplete markets. These methods are:

- first-order approximation (1OA);
- second-order approximation (2OA);
- the risky steady state (RSS, in "full" and "partial" variants);
- first-order DynareOBC.

The benchmark is a global solution obtained with the fixed-point iteration (FiPIt) algorithm. Three models are studied:

- an endowment economy;
- an RBC model with working capital, adjustment costs and three shocks, following Mendoza (2010);
- the Mendoza (2010) Sudden Stops (SS) model with an occasionally binding collateral constraint.

The global benchmark imposes βR < 1 together with an ad-hoc debt limit. Local methods, except full RSS and DynareOBC-βR<1, impose stationarity through a debt-elastic interest rate (DEIR), using either the "inessential" ψ = 0.001 or a ψ "targeted" to match the global NFA autocorrelation.

The main claims are:

1. Because NFA is near-unit-root, small errors in its autocorrelation produce large errors in the autocorrelation of net exports (eq. 7, Table 4).
2. Local methods mis-measure precautionary savings. Under baseline ψ, 2OA overstates and RSS understates mean NFA. Targeted ψ nearly eliminates precautionary savings, through an adjustment-cost interpretation of DEIR (eq. 10, Figure 2).
3. 1OA, 2OA and partial RSS deliver nearly identical second moments, impulse responses and spectra, because they share h_b and have negligible quadratic terms (eq. 9, Figure 1).
4. Moments of output and investment are robust because of near-Fisherian separation.
5. First-order DynareOBC substantially understates financial premia and Sudden-Stop responses and misstates the frequency of binding (Tables 9–10).
6. FiPIt is competitive in speed and more accurate.

The paper concludes in favor of global methods whenever dimensionality permits, and in favor of 1OA among local methods.

The question is practically important, the documentation of practice in Tables 1–2 is useful, and several insights deserve to be better known:

- the near-unit-root amplification into net-export persistence;
- the observation that "targeting" ψ effectively imposes an asset-holding cost that eliminates precautionary saving;
- the similarity of 1OA/2OA/RSS beyond first moments.

However, I have serious concerns about the design of the comparison, which in my view conflates *approximation error* with *differences in model specification and calibration*. I also have concerns about the reliability of several reported numbers, and a number of internal inconsistencies would need to be resolved before the conclusions can be accepted. My recommendation is a **major revision**.

---

## 2. Major comments

### 2.1 The comparison conflates approximation error with differences in the model being solved

This is the central issue. The title and abstract frame the exercise as measuring how "approximately right" local methods are. Yet in most of the comparisons, the global and local methods solve different economies:

- **Global (endowment, RBC):** βR < 1, an ad-hoc borrowing limit φ that is calibrated jointly with β to match mean NFA and consumption volatility, and a discrete Markov chain for shocks.
- **Local (baseline and targeted):** βR = 1, a DEIR premium, no borrowing limit, Gaussian AR(1) shocks, and a deterministic steady state set *at the global model's debt limit* (b_dss = φ = −0.51).

Differences in Tables 4–8 therefore combine at least four distinct sources:

- (a) approximation error proper;
- (b) the stationarity device (DEIR vs. βR<1);
- (c) the presence of an occasionally binding debt limit in one model but not the other;
- (d) different shock processes. For example, the RBC global solution uses two-point Simple-Persistence chains with bounded support, while the local solutions use continuous Gaussian innovations. This matters for precautionary savings, which depend on higher moments.

The paper's own results show that (b)–(c) are first-order. In Table 6, the full RSS with βR<1 (no ad-hoc limit) yields E(b/y) = −11.21, while the *global solution of the same economy*, i.e., with the natural debt limit, yields −10.78. When the two methods solve essentially the same model, the RSS approximation of mean NFA is quite close. The text instead characterizes full RSS as performing "poorly" because the debt levels are "unreasonable." That is a statement about the calibration of the model, not about the accuracy of the approximation.

I would ask the authors to restructure the exercise into two clean decompositions:

1. **Pure approximation error.**
   - Solve the *DEIR model itself* globally, e.g., with FiPIt, which should handle a bond-price function of b′ without difficulty, and compare it with its 1OA/2OA/RSS approximations.
   - Similarly, compare the βR<1 model without the ad-hoc limit, globally solved, with full RSS.
   - Use identical shock processes: either discretize for both, or feed the local simulations the same Markov chain realizations.
2. **Specification error.** Compare the global DEIR economy with the global βR<1 + debt-limit economy. This isolates how much the stationarity-inducing device, rather than the approximation, drives the results.

Without this decomposition, statements such as "local methods do poorly at quantifying precautionary savings" are not identified. Much of what is attributed to local methods may simply reflect that DEIR with ψ>0 is a different model with an implicit asset-holding cost, which the authors themselves emphasize in Section 2.5(b).

Note also that, for the endowment model, DynareOBC can impose the ad-hoc debt limit (Figure 9 does exactly this). A DynareOBC solution of the endowment economy *with* φ would be a much fairer local comparator for Section 2 than DEIR without any limit.

### 2.2 The choice of the local approximation point and targeting rule biases the comparison

In the baseline, the local deterministic steady state is placed at b_dss = −0.51, i.e., exactly at the global model's borrowing limit. The rationale (p. 14) is that the global *deterministic* steady state converges to φ. That logic is internal to the βR<1 model, however, and has no counterpart in the DEIR economy, where b_dss is a free parameter.

A practitioner using DEIR would naturally set b_dss to match the data or the global mean. Footnote 6 says this alternative was tried but "targeting the autocorrelation produces a closer match." These results should be reported, ideally alongside a joint targeting of the mean and the autocorrelation through b_dss and ψ. Footnote 20 shows only that targeting the mean via ψ alone fails.

The finding that "targeted ψ eliminates precautionary savings" is close to tautological when b_dss is held at −0.51. Under DEIR the mean is anchored near b_dss by construction, and the relevant question is whether a researcher who calibrates (b_dss, ψ) jointly can reproduce the global moments.

### 2.3 Reliability of reported moments for near-unit-root processes

Several reported local-solution statistics look like symptoms of simulation instability or insufficient sample length, rather than properties of the approximated equilibrium:

- **Table 5:** σ(b)/σ(y) = 62.3 (2OA) and 40.1 (RSS), versus 7.5 for GLB.
- **Table 6:** σ(b)/σ(y) jumps to 1327.8 (partial RSS, σ_zR = 1.5%) and then back to 94.6, and the 2OA figures behave similarly (313 → 47). Such non-monotonicity strongly suggests explosive or nearly explosive sample paths.
- **Table 8:** RSS mean NFA/GDP is +2.56, while b_rss is reported as 0.36. A long-run mean nearly 220 percentage points of GDP above the approximation point is hard to reconcile with a first-order decision rule centered at b_rss.

The paper does not state:

- whether 2OA simulations are pruned (Kim, Kim, Schaumburg and Sims 2008; Andreasen, Fernández-Villaverde and Rubio-Ramírez 2018, which the paper cites only in footnote 9). Unpruned second-order simulations with h_b ≈ 0.999 are known to be prone to explosive paths;
- the simulation length, burn-in and number of replications for the endowment and RBC local moments. Only 4,500 periods are mentioned for periodograms, and 100,000 for DynareOBC;
- whether the GLB moments are computed from the exact ergodic distribution, which the text suggests, while the local moments come from simulations.

Footnote 34 acknowledges that, for near-unit-root processes, finite-sample moments are biased and converge slowly. This applies with even greater force to ρ = 0.999. The authors should:

- compute local unconditional moments analytically where possible (for 1OA and pruned 2OA, closed-form moments are available);
- otherwise report Monte Carlo standard errors across replications;
- state explicitly the pruning and simulation protocol.

Many headline numbers, including the 2OA "overestimation" of precautionary savings, may change.

### 2.4 Analytical results: scope and correctness of equation (7)

Equation (7) assumes that NFA is an AR(1) with i.i.d. innovations. With q = 1/1.059, it reproduces Table 4 at ρ_z = 0:

- GLB ρ_b = 0.827 gives ρ_nx ≈ −0.08 (reported −0.088);
- 2OA ρ_b = 0.995 gives ≈ 0.24 (reported 0.238).

At the calibrated ρ_z = 0.597, however, plugging GLB ρ_b = 0.977 into (7) gives ρ_nx ≈ 0.05 by my calculation, whereas Table 5 reports 0.543. With persistent income, the NFA process is no longer AR(1) with white-noise innovations: b inherits the AR structure of income and is closer to ARMA/AR(2). Equation (7) is then not the relevant mapping.

The qualitative point, that near unit roots amplify small autocorrelation differences into large differences in ρ_nx, is plausible. Still, the text (pp. 14, 17–18) uses (7) to interpret the calibrated case, and the intro states that (7) holds "as shown in Section 2." Please:

- generalize (7) to an NFA process driven by AR(1) income, which is straightforward from the linear decision rule;
- or restrict its use explicitly to the i.i.d. case.

Similarly, equations (9)–(10) are derived under log utility and i.i.d. shocks, while the quantitative work uses σ = 2 and ρ_z = 0.597. Footnote 16 asserts that the implications "still hold quantitatively," but this should be demonstrated, for example by overlaying numerical h_b(ψ) for the calibrated model on Figure 1.

### 2.5 Interpretation of DEIR elasticities, and inconsistent numbers

The elasticity bookkeeping, which underpins the claims that targeted ψ is "much larger than in the literature," is internally inconsistent:

- With η_r ≡ −ψ b_dss and b_dss = −0.51, ψ = 0.001 implies η_r = +0.00051, not −0.0051 as stated in footnote 15. The sign is also inconsistent with the RBC definition η_r ≈ ψ b_dss / y_dss (p. 29), which gives positive values.
- The intro (p. 6) reports targeted ψ values of 0.0063 and 0.0045 for the RBC model and elasticity increases "by factors of 4.5 to 25." Table 7 and Section 3.2 report 0.0109 and 0.008, and the endowment ratio is 0.0469/0.001 ≈ 47. These figures appear to come from an earlier draft.
- Targeted ψ is given as both 0.0468 and 0.0469.

More substantively, the paper argues that ψ ≥ 0.047 is "too costly" relative to the literature. Yet footnote 15 shows η_r = 0.0196 for Garcia-Cicco et al.'s estimated ψ = 2.8, and Tables 1–2 report estimated ψ up to 2.8 and calibrated values in the 0.01–0.1 range. The targeted elasticity (≈0.024 in magnitude) is therefore not far outside estimated values. The claim that the targeted calibration is unrealistic should be tempered or more carefully argued.

### 2.6 Accuracy and speed metrics

**Euler equation errors.** It is not stated which Euler equation the local solutions' errors are evaluated against: their own (with DEIR) or the global model's (with βR<1 and φ). If the latter, the metric measures specification difference, not accuracy. Please also:

- report errors in the standard unit-free form (log10 of consumption-equivalent errors, Judd 1992) over the ergodic set;
- report a Den Haan–Marcet-type test if possible.

The RBC 2OA bond-Euler error (1.33E-07) is essentially equal to GLB's (1.17E-07), which is inconsistent with the claim (pp. 7, 49) that local methods "yield much larger Euler equation errors" in all cases.

**Decision-rule differences.** These are computed against the global rule of a different model and inherit the problem in 2.1. In Table 8, the 2OA and RSS baseline columns report identical entries (e.g., 0.089 (0.546)), although the text stresses that the baseline RSS and 2OA RBC solutions differ substantially. Please verify.

**Speed.** I find the speed comparisons not very informative and the conclusions drawn from them fragile:

- A first- or second-order solution of a one-state endowment model should take milliseconds. The 8.5–9.9 seconds reported almost certainly reflect Dynare preprocessing and compilation overhead, and perhaps simulation, rather than solution time.
- GLB times depend on grid size and tolerance, and on parallelization (a 20-core cluster with the parallel toolbox is used, p. 57).
- The RBC text (p. 33) says local methods take "2/3rds of the time … instead of 1/4th for the endowment model," which contradicts Table 5, where local methods are 44–68% *slower*.

If speed is retained as a selling point, I would suggest reporting an accuracy–time frontier, varying grid size for FiPIt and order or simulation length for the local methods, and separating fixed overhead from solution time. Otherwise, I would de-emphasize speed in the abstract and conclusions.

### 2.7 The Sudden Stops comparison

The SS section is the most novel part of the paper, but several issues limit its persuasiveness.

**(a) Frequency of binding and Table 10.** DynareOBC-DEIR has a non-binding deterministic steady state with positive NFA (0.015) and a mean of 0.206, yet it reports the constraint binding 71% of the time. In Panel c of Table 10, quintiles 1–4 have log10 µ ≈ −15, i.e., machine precision, with SIP = 0.00. These are almost certainly numerical zeros, not binding states. The same concern applies, less severely, to the first three quintiles of Panel b.

The comparison of conditional means across solutions therefore conditions on very different, and partly spurious, events: 2.6% of observations for GLB versus 52–71% for DynareOBC. Comparing "macro responses when µ>0" across such different selections is not apples-to-apples. I recommend:

- applying a common tolerance threshold for "binding";
- comparing responses along *identical simulated shock histories*, which the authors already do for the accuracy check following Holden (2016b);
- or conducting event studies conditioned on the same shock sequences or on Sudden-Stop definitions applied to output and the current account.

**(b) Internal inconsistency in Table 10, Panel a.** The within-quintile "mean" log10 µ lies outside the quintile bounds in several rows:

- the second quintile spans (−6.563, −6.320], but its mean is −8.635;
- the fifth spans (−5.843, −3.374], but its mean is −7.920.

Please clarify what this column reports, or correct it. The rough magnitudes also merit a check. With u′ ≈ 10^−4.69 (p. 46), µ ≈ 10^−9.3 implies µ/u′ ≈ 2.5×10^−5, far below the 0.32% SIP reported for the first quintile, unless u′ is much lower in those states. A short reconciliation would help.

**(c) Sharpe ratio.** The GLB "ex-post Sharpe ratio" is computed on the distribution conditional on µ>0 (Table 10 note). This is not a standard Sharpe ratio. Its comparability with the DynareOBC version, which is computed ex post from simulations, is unclear.

**(d) DynareOBC configuration.** The paper evaluates only first-order DynareOBC without integration over future uncertainty, which ignores risk by construction. Footnote 31 reports that the second-order, uncertainty-integrating version produced "results that deviate sharply" from both GLB and first-order DynareOBC, including near-zero NFA autocorrelation and negatively autocorrelated investment. This looks like a failed implementation rather than an informative result, and it deserves investigation, for example by checking convergence and horizon settings, or by contacting the toolkit author. Otherwise, the conclusions about DynareOBC should be explicitly restricted to its first-order perfect-foresight version. That this version misses precautionary savings and risk premia is known a priori.

A comparison with OccBin, which is equivalent at first order per footnote 31, adds nothing. A risk-adjusted local alternative, however, would make the section more informative: for example, approximating around the risky steady state with OBC, or a second-order OBC.

**(e) Software logistics.** Footnote 36 on Dynare and OS compatibility is anecdotal and does not belong in a methods comparison.

### 2.8 Impulse responses are not constructed comparably

GLB impulse responses are forecast functions of the Markov chain from E[b] (and E[k]), with the shock set to a chain realization. Local impulse responses are linear responses from the deterministic or risky steady state. With a two-state chain (RBC/SS), the "one-standard-deviation shock" and its subsequent persistence follow the chain's transition matrix, not the AR(1) impulse.

Differences in Figures 3, 5, 6 and 10 therefore partly reflect different initial conditions and shock dynamics. Generalized impulse responses computed from the same initial state, with the same shock path for all methods, would isolate method differences.

### 2.9 The recommendation in favor of 1OA is in tension with the paper's main message

The paper's central concern is precautionary savings, a first-moment object, yet it recommends 1OA, which sets precautionary savings to zero by construction, "if first moments are not central." The recommendation is logically fine but trivially conditional. The paper should be clearer about which research questions each method is suited for, perhaps via a summary table. More importantly, the claimed equivalence of 1OA/2OA/RSS beyond first moments fails in the baseline RBC model and with interest-rate shocks (Table 6). The abstract's statement that "first-order solutions are preferable because results are very similar to second-order methods" should be qualified accordingly.

### 2.10 Framing of βR < 1 as "implied by general equilibrium"

The argument (pp. 3, 10) that βR < 1 is not an assumption but an implication of world general equilibrium holds in symmetric multi-country Bewley economies (Mendoza et al. 2009). For a small open economy facing a world rate set by agents with different preferences, risk or financial development, βR < 1 for the SOE is a calibration choice. The paper itself calibrates β to match moments. I suggest softening this claim.

Relatedly, the role of the ad-hoc limit φ deserves more discussion. The global mean (−0.413) lies only about 10 pp above φ = −0.51, so a substantial share of the "precautionary savings" in the benchmark reflects proximity to an occasionally binding ad-hoc constraint calibrated to fit consumption volatility. It is not only a consequence of market incompleteness.

---

## 3. Additional substantive comments

1. **Calibration typos affecting reproducibility.**
   - p. 24: σ²_εR = σ²_zR/(1 − ρ²_zR) should be σ²_zR(1 − ρ²_zR), consistent with the σ_z formula on the same page.
   - p. 30: σ_uA,uR = −0.0047 is inconsistent with the stated variances (1.03E-04 and 2.44E-04); it implies a correlation of about −30. The value implied by ρ = −0.669 is roughly −1.06E-04.
   - p. 30: ε^R_1 = ε^R_2 = 0.0196 should presumably be ε^R_1 = −ε^R_2.
   - σ_εA is given as 0.013, while the chain realization is 0.0134.
   - p. 27: the adjustment-cost function is written as a/2·(Δk/k), but the dividend expression on p. 45 implies a squared term.
2. **Inconsistencies between Table 5 and Table 6** for full RSS at σ_zR = 0:
   - σ(c)/σ(y) is 1.161 in Table 5 but 12.484 in Table 6;
   - σ(b)/σ(y) is 1.706 vs. 19.067.
   In Table 6, "Global with NDL" at σ_zR = 0 reports σ(c)/σ(y) = 9.747 and σ(b)/σ(y) = 1.682, which look transposed.
3. **Table 5:** ρ(y, b/y) = 5.593 for targeted 2OA is not a valid correlation.
4. **Text vs. tables.**
   - p. 18: GLB ρ_nx is said to rise "to 0.85," but Table 4 gives 0.768.
   - p. 18: 2OA ρ_nx is said to range "from 0.3," but Table 4 gives 0.238.
   - Mendoza and Smith are cited as both 2005 and 2006, and Aguiar–Gopinath as both 2006 and 2007.
5. **Spectral analysis.**
   - The text describes nonparametric Bartlett-window periodograms (lag 100, 4,500 observations), but the notes to Figures 4, 7 and 8 say "parametric estimates."
   - The x-axis is labeled as period, yet described as frequency.
   - Given that the processes are AR(1)-like, the spectral evidence adds limited information beyond the autocorrelations. Reporting the variance share in low-, business-cycle and high-frequency bands, with sampling uncertainty, would be more informative than visual comparison of log-scale periodograms.
6. **Near-Fisherian separation.** The finding that investment and output moments are robust is valuable and deserves more prominence, since it delineates where local methods are safe. It would help to quantify how this result changes as the equity premium rises, for example in the SS model or with higher risk aversion.
7. **RBC brss vs. mean.** Please explain why baseline RSS mean NFA (2.56) lies so far from b_rss (0.36). See 2.3.
8. **DynareOBC accuracy metric** (p. 43): "maximum differences in log base 10 are 1.292 percent" is unclear. Please specify units and sign.
9. **Global solution accuracy.** Grid sizes are given for the RBC/SS models (30 × 80), but not for the endowment model. A grid-refinement check for the GLB benchmark itself would be reassuring, since it is treated as "exact." Reported RBC capital Euler errors of order 1E-16 suggest the errors are evaluated only at grid nodes, where they are zero by construction. Off-grid evaluation is standard.

---

## 4. Relation to the literature

The paper situates itself relative to Taylor and Uhlig (1990), Rabitsch et al. (2015), Dou et al. (2019) and Holden (2016b). It would benefit from engaging with:

- the broader comparison literature on solution methods, e.g., Aruoba, Fernández-Villaverde and Rubio-Ramírez (2006, JEDC);
- the handbook treatment of accuracy evaluation in Fernández-Villaverde, Rubio-Ramírez and Schorfheide (2016);
- pruning (Kim et al. 2008), which bears directly on the 2OA results;
- Christiano and Fisher (2000) on occasionally binding constraints.

The discussion of Holden (2016b), who finds DynareOBC close to the global solution in a simpler model, would be more useful if the authors pinpointed *which* feature drives the divergence in their setting: the price-dependent collateral, the second state variable, or the near-unit-root NFA. This could be done by sequentially adding features, starting with Holden's endowment setting with the paper's calibration.

Tables 1–2 are useful, but the selection rule (the top-50 Google Scholar citations of SGU 2003, plus papers cited in the manuscript) is idiosyncratic. Please also mark the "(s)/(c)/(e)" legend consistently: the note defines (c) as "estimated" and (e) as "calibrated," which seems reversed relative to the text.

---

## 5. Presentation

- The paper is long and repetitive. Results from the endowment section are restated several times, in the intro, the section summaries and the conclusion. A tighter structure would help: one summary table of "what local method X gets right or wrong, by object," and shorter section summaries.
- Figure 1 is illegible in the submitted version (the legend is garbled). Figure 9 lacks axis labels and a legend, and its panel references in the text are inconsistent: (b) and (d) are both described as showing the debt limit.
- The paper has many typos: "20A" for "2OA," "Scmitt-Grohe," "Courdacier," "Hugget," "biding," "even tough," "precuationary," "underesestimates," "uconditional," among others.
- The appendices (A, B.3, C.3–C.5, D) are referenced extensively for derivations and robustness, but they are not included in the materials I received. I could therefore not verify the derivations of equations (7), (9) and (10), the RSS implementation, or the robustness results cited on pp. 33–34 and 43.

---

## 6. Assessment and recommendation

**Strengths.**
- The question is important and practically relevant.
- The survey of practice is a nice contribution.
- The analytical insight into how ψ effectively pins down NFA persistence (eq. 9), and the adjustment-cost interpretation of targeted ψ, are illuminating.
- The near-unit-root amplification argument is pedagogically valuable.
- Extending method comparisons to an occasionally binding, price-dependent collateral constraint is novel.

**Weaknesses.**
- The main conclusions are not yet supported. The design does not separate approximation error from differences in model specification, calibration and shock processes.
- Several key local-solution moments look numerically unstable.
- The SS comparison conditions on non-comparable, partly spurious "binding" events.
- There are numerous internal inconsistencies in reported numbers.

**What a revision should do.**
1. Decompose the global–local gap into approximation and specification components, using the same model and shock processes.
2. Document pruning and simulation protocols, and report standard errors or analytical moments.
3. Fix or generalize eq. (7).
4. Redo the SS comparison along common shock histories with a tolerance threshold for binding.
5. Reconcile all numerical inconsistencies.
6. Moderate the speed and accuracy claims.

If these are addressed and the main messages survive, the paper would make a useful contribution to the international-macro methods literature.

**Recommendation:** Major revision.