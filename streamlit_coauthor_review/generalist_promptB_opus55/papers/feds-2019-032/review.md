# Referee Report

**Manuscript:** "Some International Evidence for Keynesian Economics Without the Phillips Curve" by Roger E.A. Farmer and Giovanni Nicolò (FEDS 2019-032)

---

## 1. Summary of the Paper

The paper extends Farmer and Nicolò (2018, *JEDC*), which compared the "Farmer Monetary" (FM) model with a three-equation New Keynesian (NK) model on U.S. data. The two models share:

- a generalized dynamic IS curve with a lagged real-rate term (Eq. 1), and
- a Taylor rule with smoothing (Eq. 2).

They differ in their third equation. The NK model uses a New Keynesian Phillips curve (Eq. 3.a). The FM model uses a "belief function" under which expected nominal GDP growth adjusts adaptively (Eq. 3.b), with γ = 1 imposed in the reported estimates.

The FM model has a continuum of steady states ("static indeterminacy"), so its reduced form is a VECM rather than a VAR.

The authors estimate both models by Bayesian methods on U.S., U.K. and Canadian data (log real GDP, CPI inflation, 3-month Treasury yields). They use:

- a full sample (1961Q1–2007Q4) and two sub-samples split around the 1979 Volcker break;
- for the NK model, both determinate and indeterminate regions;
- an "unconstrained" version in which all parameters are country-specific, and a "constrained" version in which private-sector parameters are common across countries.

Indeterminacy is handled with the Bianchi–Nicolò (2017) method, treating the inflation forecast error as a new fundamental with free correlations with the structural shocks. Models are compared with log marginal data densities (MDDs) computed by Geweke's modified harmonic mean.

The headline findings are:

1. The constrained FM model has the highest MDD in all three samples (Tables 3.A–3.C).
2. Constraining private-sector parameters to be common improves the MDD in most cases.
3. From (2), the authors conclude that cross-country macroeconomic differences reflect differences in shocks and monetary policy rather than private-sector behaviour.

---

## 2. Overall Assessment

The paper addresses an interesting question. It also advances a provocative alternative to the NK paradigm, in which beliefs serve as a fundamental and demand has permanent real effects. Moving from one country to three and imposing cross-country restrictions is a sensible way to discipline the comparison. The Bianchi–Nicolò approach to estimating models with arbitrary degrees of indeterminacy is a genuine methodological asset, and the paper is concise.

However, in its current form the paper does not yet support its two main conclusions. My concerns fall under five headings:

- **(a) Unfair benchmark.** The comparison pits the FM model against a stripped-down NK benchmark whose most important feature, a stationary output gap around a deterministic linear trend, is likely the main source of the MDD gap. The comparison is therefore at least as much about trend specification as about "Phillips curve vs. belief function."
- **(b) Data and measurement.** There are measurement and data-consistency problems, including what appear to be year-over-year inflation series for the U.K. and Canada.
- **(c) Validity of MDD comparisons.** Using the data to calibrate parameters, imposing γ = 1 after a specification search, and the treatment of prior truncation all raise questions about whether the MDD comparisons are valid.
- **(d) Unsupported cross-country claim.** The claim about the sources of cross-country differences is not tested directly, because the policy and shock parameters are never constrained.
- **(e) Internal inconsistencies.** Several numerical statements in the text do not match the tables.

The contribution relative to Farmer and Nicolò (2018) is also incremental: Section III largely reproduces the earlier paper. In my view the paper needs a major revision before it could be considered for publication in a general-interest or leading field journal.

---

## 3. Major Comments

### 3.1 The NK benchmark and what the MDD comparison actually tests

The FM model implies an I(1) output gap that is cointegrated with inflation and the interest rate. The NK model implies a stationary gap around the deterministic trend in Eq. (9), and stationary inflation and interest rates around a constant steady state (Eq. 4).

Over 1961–2007 in these three countries, inflation and nominal rates are highly persistent, and log GDP deviates from a single linear trend for long periods (e.g., productivity slowdowns, U.K. deindustrialization, Canada's early-1990s recession). Any model that permits unit-root behaviour will therefore enjoy a large likelihood advantage over one that does not. This is true regardless of whether the Phillips curve is "right."

To attribute the MDD gap to the belief function rather than to the stationarity restriction, the authors should compare the FM model with NK specifications that also generate non-stationarity or near-non-stationarity. Natural candidates include:

- an NK model with a unit-root technology process, with output growth (or GDP with a stochastic trend) as the observable;
- an NK model with a drifting inflation target in the policy rule, as in the literature on time-varying inflation targets (e.g., Ireland 2007; Cogley and Sbordone 2008), which generates highly persistent inflation and interest rates;
- a hybrid NK Phillips curve with indexation or lagged inflation, the standard device for matching inflation persistence.

Without such comparisons, the 30–140 log-point gaps may largely reflect the fact that the NK benchmark is a straw man on the trend dimension. A useful diagnostic would decompose the likelihood gap by observable, or by period, to show where the FM model wins.

Relatedly, the estimated supply shock process is suspicious. In Table 4.B, σs ≈ 0.056 with ρs ≈ 0.95. This implies an unconditional standard deviation of zs of roughly 0.18, i.e., about 18% of output. In the FM model, zs enters only through the Taylor rule term μ(yt − zs,t), so it functions essentially as a slow-moving "perceived potential output" shock. It may be absorbing the misspecification of the deterministic trend.

The authors should:

- report σs and ρs for the NK estimates;
- discuss the economic interpretation of a shock of this magnitude;
- show how results change when the trend is modeled stochastically.

### 3.2 Data consistency and measurement

**Inflation series.** Appendix A lists U.K. and Canadian CPI as OECD series CPALTT01GBQ659N and CPALTT01CAQ659N. In the OECD MEI naming convention on FRED, the "659N" suffix denotes the growth rate over the same period of the previous year, i.e., year-over-year inflation. The U.S. series (CPIAUCSL) is an index level, presumably transformed into quarterly inflation.

If my reading is correct, two problems follow:

- **Inconsistent definitions across countries.** Inflation would be measured differently for the U.S. than for the U.K. and Canada.
- **Artificial persistence and mistimed dynamics.** Year-over-year inflation is a four-quarter moving average. It induces MA(3)-type serial correlation and timing that is inconsistent with the model's quarterly inflation variable and with the definition of η2,t = πt − Et−1[πt]. This alone could affect both the cross-country parameter comparisons and the relative fit of the two models.

The authors should clarify the transformations and units for every series. Ideally they should use quarter-on-quarter annualized (or quarterly) inflation computed from price indices for all three countries.

**Interest rate.** The text repeatedly refers to Rt as "the federal funds rate" (Sections III.A, III.D, Table 4.B discussion), but the data are 3-month Treasury bill yields. The terminology should be corrected, and the choice justified for the U.K. and Canada.

**Units.** It is unclear whether πt and Rt are quarterly or annualized rates. This matters for interpreting a, ρ, λ, μ and r̄. For example, ρ = 0.026 is described as "in line with previous studies," but it implies roughly a 10% annual time-preference rate if quarterly. Likewise, the prior β ~ Beta(0.97, 0.01) is low for a quarterly model. Please state the units and reconcile them with the priors.

**Unemployment.** The introduction and Section III.D discuss unemployment repeatedly, but no unemployment data are used. The model's labour-market interpretation is therefore untested here.

### 3.3 Validity of the marginal data density comparisons

Several features of the estimation make the MDDs either not fully comparable across models or not proper marginal likelihoods.

1. **Calibrating cy from the same data.** The intercepts cy are set by country-specific OLS on the same data (Tables 1, 5, 7), while gy is estimated. The OLS intercept is jointly determined with the OLS slope, so fixing one and estimating the other is internally inconsistent. Using the data to fix parameters also inflates the MDD.
   - Is cy also calibrated, to the same values, in the NK model, where it is identified?
   - If cy is non-identified in the FM model, its value should not affect the likelihood. Footnote 10 instead says calibration "substantially improved convergence," which suggests some dependence that should be explained.

2. **Pre-testing on γ.** γ = 1 is imposed because "the data strongly favour" it. The MDD reported for the FM model is therefore conditional on a specification search. Please report the MDD with γ estimated under a proper prior.

3. **Determinacy and indeterminacy regions.**
   - For the NK model, how are the determinacy and indeterminacy regions imposed? If priors are truncated, they must be renormalized, as in Lubik and Schorfheide (2004), for MDDs to be comparable.
   - For the FM model, priors are chosen to "place the FM-model in the indeterminacy region," based on "exploratory estimates" with a "likelihood ... of zero" for determinacy. This should be formalized: report the posterior probability of determinacy under a prior covering both regions, as is done for the NK model.

4. **Numerical accuracy.** The modified harmonic mean can be unstable. Please report numerical standard errors, results across multiple chains, and ideally an alternative estimator (e.g., Sims–Waggoner–Zha or bridge sampling). This is especially important for the pre-Volcker comparison, where the FM advantage is only about 5 log points (2087.8 vs. 2082.7).

5. **Common priors.** Please confirm that the shared parameters use identical priors in both models, so that differences in MDD are not driven by prior differences.

### 3.4 The claim that cross-country differences reflect shocks and policy

The conclusion that "all of the cross country differences ... can be attributed to differences in shocks and to the way that their respective central banks responded" (Section VI) is not established by the analysis.

- **Only one restriction is tested.** Constraining private-sector parameters improves the MDD, which suggests these parameters are not needed to fit the data. But the complementary restrictions are never tested: common policy rules, or common shock processes. Both are needed to show that policy and shocks are each required to explain the differences.
- **Overlapping intervals are not tests.** The authors infer cross-country policy differences from non-overlapping 90% intervals. This is not a formal comparison. Estimating models with common Taylor-rule parameters, and with common shock parameters, and reporting MDDs would address the question directly.
- **Counterfactuals are missing.** Exercises that swap policy rules or shock histories across countries would make the claim concrete and economically meaningful.
- **Misstatement about shock persistence.** On p. 16, the authors state that the autocorrelation parameters are "estimated precisely enough in each case to reject the hypothesis that these parameters are the same across countries." Table 4.B contradicts this:
  - ρd: U.S. 0.71 [0.65, 0.77]; U.K. 0.70 [0.63, 0.79]; Canada 0.80 [0.75, 0.85] — all overlapping.
  - ρs: 0.95, 0.93, 0.94 — heavily overlapping.

  The statement should be corrected.
- **Bayesian language.** Phrases such as "we could not reject the restrictions" (p. 13) and "statistically different" (p. 15) are frequentist language applied to Bayesian evidence. They should be rephrased in terms of posterior odds.

A further concern is that the three countries appear to be modeled as independent closed economies linked only through common parameters. This ignores:

- cross-country correlation of shocks, notably common oil shocks and the strong U.S.–Canada linkage;
- exchange-rate regimes (Bretton Woods to 1971–73; Canada's fixed rate in the 1960s; the U.K.'s ERM membership in 1990–92);
- imported inflation.

For small open economies like Canada and the U.K., a closed-economy Taylor rule and IS curve may be badly misspecified. The pooling then rests on a strong assumption. At a minimum, the authors should discuss this. Better, they should allow correlated innovations across countries, or show that residual cross-country correlation is small.

### 3.5 Sample splits

The sub-sample break is U.S.-specific (the Volcker appointment and the 1979–82 monetary-targeting episode), yet it is applied to the U.K. and Canada. Those countries had different regime histories:

- **U.K.:** monetary targeting under the Medium Term Financial Strategy from 1980, ERM membership, inflation targeting from 1992, and Bank of England operational independence in 1997.
- **Canada:** monetary targeting from 1975 to 1982, and inflation targeting from 1991.

Similar regime breaks also make a single Taylor rule over 1983–2007 questionable for these two countries. The authors should justify the common break or use country-specific breaks.

There are also two internal problems:

- The authors exclude 1979Q3–1982Q3 from the sub-samples because a Taylor rule is "inconsistent" with that period, yet the full sample includes it.
- The post-Volcker sample starts in 1982Q4 according to Section II but in 1983Q1 according to Appendix B2.

### 3.6 Determinacy analysis

The analytic determinacy conditions (Eqs. 6–8) are derived for ρR = 0 and η = 0. The estimates, however, have η ≈ 0.92 and ρR between 0.62 and 0.97. The statement on pp. 15–16 that "the FM version of the Taylor Principle is violated for all three countries" therefore cannot rest on Eq. (8), and Eq. (8) also assumes λ = μ, which is not satisfied by the estimates.

Please report the posterior probability of indeterminacy for the estimated models, computed numerically from the eigenvalues at each posterior draw.

In addition, the absolute-value signs in Eqs. (6) and (7) appear garbled in the manuscript. Footnote 7 notes that the condition in the earlier paper was mis-stated; given this, a careful statement of the conditions, with derivations in an appendix, is warranted.

### 3.7 Testable implications of the belief function and identification

With γ = 1, Eq. (3.b) implies Et[xt+1] = xt: under the model, nominal GDP growth is a martingale. This is a sharp, testable restriction. The authors could:

- check its predictive implications directly in the data, or compare them with survey expectations;
- report impulse responses and variance decompositions that show how the belief function generates the observed co-movements;
- report posterior predictive checks of the cointegrating relationships emphasized in the conclusions.

Currently, the claim in Section VI that static indeterminacy "allows the FM-model to mimic the co-integrating properties" is asserted but not shown.

More broadly, it is unclear what disciplines the belief function beyond fit. Because it is described as "adaptive" but embedded in a rational expectations solution with a free sunspot and free correlations, the authors should explain:

- what restrictions the FM model places on the data that a VECM does not;
- why the belief function should be treated as invariant to policy, which is a crucial issue for the policy conclusions drawn in Section VI.

### 3.8 Prior sensitivity and parameter interpretation

- **η.** The prior Beta(0.9, 0.05) is tight around 0.9, and the posterior is 0.92. The statement that "the data strongly prefer our generalized version of the IS curve" is therefore not supported by the posterior alone. Please report the MDD with η = 0 imposed, or a diffuse prior on η.
- **a.** The prior Gamma(3.5, 0.5) is fairly tight, and the posterior (5.80, interval [5.22, 6.55]) lies well in its right tail. Because indeterminacy in the FM model requires a large a relative to λ and μ, the prior on a is doing substantive work. A prior-sensitivity analysis is needed.
- **Interpretation of a.** a is described as "relative risk aversion" and said to be "in line with previous studies." In the IS curve, a is the inverse intertemporal elasticity of substitution, applied to the output gap. Please provide references and reconcile the interpretation.
- **r̄.** The prior is Uniform[0, 0.1]. Several posteriors pile up at the lower bound (lower interval bound 0.001) or near the upper bound (U.S. post-Volcker 0.084). This suggests the prior bounds bind and that r̄ is poorly identified. A wider support or a reparameterization in terms of the implied steady state would help.
- **Trend growth.** Some estimated trend growth rates appear low. For example, the post-Volcker gy is 0.004 per quarter for the U.K. and Canada (about 1.6% annualized; Table 8.B). Please compare these with realized average growth in each sample. If they differ materially, the "output gap" drifts systematically, which bears on how both the gap and gy should be interpreted.

---

## 4. Minor Comments

1. **Numerical inconsistencies in Section V.**
   - The text says the FM model beats the best NK alternative "by 32 log points for the full sample." Tables 3.A and 3.B give 5466.5 − 5403.7 = 62.8. The abstract's "more than 30 log points" should be checked as well.
   - The text says "in three of the model comparisons that we report in Table 3.A, the constrained model outperforms the unconstrained model by more than 15 log points." The differences are 18.5, 13.1 and 34.9, so only two exceed 15.
2. **Typo in Table 8.B.** The U.S. 90% interval for r̄ is [0.060, 0.010]; the upper bound is below the lower bound.
3. **Unconstrained MDD.** Please state how the unconstrained MDD is computed: joint estimation, or the sum of three separate country estimations?
4. **Correlation notation.** The parameters ρx,η2 are described as covariances but bounded on [−1, 1]; they appear to be correlations. Several posteriors approach the boundary (e.g., ρs,η2 upper bound 0.98–0.99). Please discuss.
5. **Prior for σs.** Section IV justifies the prior mean of σs = 0.1 by citing higher pre-Volcker supply-shock variance, yet the same prior is used for the post-Volcker and full samples. Please clarify.
6. **Sign convention for the output gap.** Section III.A defines the output gap as "the difference between the estimated trend and the logarithm of real GDP," which is the opposite sign to Eq. (9). Please make these consistent.
7. **Motivation vs. sample.** The introduction motivates the paper with recent low unemployment and absent inflation, but the sample ends in 2007. A post-2008 extension, perhaps using shadow rates or excluding the zero-lower-bound period, would strengthen the policy relevance.
8. **Unclear sentence.** "By modeling beliefs about future nominal income growth as a new fundamental we resolve both dynamic and static indeterminacy" (Section III.B) is hard to reconcile with the subsequent need to select an additional sunspot (η2) for dynamic indeterminacy. Please clarify which indeterminacy the belief function resolves and which the sunspot resolves.
9. **Reproduced material.** Section III repeats Farmer and Nicolò (2018) at length. It could be condensed, with space devoted instead to the new cross-country analysis, impulse responses and robustness.
10. **Figures.** Figures 1–3 would benefit from shaded sub-sample boundaries and from plots of the estimated output gaps under both models.
11. **Inflation units.** Please confirm whether inflation is CPI-based for all countries and whether the series are seasonally adjusted.

---

## 5. Recommendation

**Major revision.** The research agenda is original and worth pursuing, and the econometric toolkit is appropriate. However, the evidence presented does not yet isolate the role of the belief function versus the Phillips curve. The cross-country conclusion is not formally tested. There are data-definition and internal-consistency issues that must be resolved.

The most important revisions are:

1. Benchmark against NK models that allow stochastic trends and drifting inflation targets.
2. Harmonize the data definitions, especially inflation, and state units clearly.
3. Ensure that MDDs are computed on a comparable and valid basis.
4. Directly test common-policy and common-shock restrictions, and supplement them with counterfactuals.
5. Verify indeterminacy numerically at the estimated parameters.