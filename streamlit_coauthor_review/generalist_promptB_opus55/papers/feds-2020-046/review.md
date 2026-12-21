# Referee Report

**Manuscript:** "ivcrc: An Instrumental Variables Estimator for the Correlated Random Coefficients Model" (Benson, Masten, and Torgovitsky, FEDS 2020-046)

**Calibration note:** No target journal is specified. The manuscript is a software article, closest in form to a *Stata Journal* contribution. I therefore evaluate it on two dimensions:
- whether the command is correctly and usefully documented;
- whether the methodological exposition and empirical illustration guide applied users toward appropriate use.

I do not evaluate it as a paper claiming new econometric theory.

---

## 1. Summary

The paper introduces `ivcrc`, a Stata command implementing the Masten and Torgovitsky (2014, 2016) estimator for the linear correlated random coefficients (CRC) model, Y = W′B, where the coefficient on the endogenous treatment may be arbitrarily dependent on the treatment.

The estimator has three steps:
- **First step.** A control function R is constructed as the conditional rank of each basic endogenous variable given all exogenous variables, R_j = F_{X_j|Z}(X_j|Z). This is estimated by linear quantile regression on a grid of quantiles, followed by inversion via the Chernozhukov–Fernández-Val–Galichon "pre-rearrangement" operator (eq. 9).
- **Second step.** Local-constant (Nadaraya–Watson) kernel-weighted OLS of Y on W is computed at each value of R (eq. 5).
- **Averaging.** The local coefficient estimates are averaged over a user-chosen set of ranks, either by a sample average (eq. 6) or by numerical integration exploiting uniformity of R (eq. 10).

Inference is by nonparametric bootstrap. The command also nests a local-constant varying coefficient estimator (`varcoef`). Derived endogenous variables, such as experience and experience squared, are handled through `dendog`.

The illustration uses Card's (1993) NLSYM extract with college proximity (plus age and age squared) as instruments. It reports an average return to schooling of about 8.1% (bootstrap SE 0.019). This compares with 7.25% for OLS and 13.3% for 2SLS. The authors interpret the gap as consistent with Card's (2001) heterogeneity explanation, and they explore sensitivity to bandwidth, kernel, quantile grid, trimming, and subsets of R.

**Overall assessment.** Making a semiparametric CRC estimator available in Stata is a genuine service. The exposition of the CRC model and its relation to 2SLS (Section 2.1) and to varying coefficient models (Section 3) is clear and pedagogically valuable. My main concerns are with the empirical illustration, since applied users will often copy it. There are two problems:
- It applies the method in a setting (discrete schooling, binary instrument) where the paper's own maintained assumptions appear not to hold, without discussing this.
- It interprets the output in ways that are misleading in several places.

There are also gaps in documentation (bandwidth choice, multivariate kernels, local relevance diagnostics) and in evidence on the finite-sample behavior of the default settings and bootstrap. I believe all of these can be addressed in a revision.

---

## 2. Importance and originality

The question of how to estimate interpretable averages of heterogeneous effects with multivalued or continuous endogenous treatments is important. The standard `ivregress` estimand (eq. 3) is a weighted average with possibly negative weights.

- **Contribution.** The software contribution is original in the Stata ecosystem. The methodological content is drawn from the authors' prior work, as the paper acknowledges.
- **Varying coefficient nesting.** This is a nice design choice. Note 3 cites Rios-Avila (2019), but the paper does not explain how `ivcrc, varcoef()` compares with existing user-written varying coefficient commands in functionality or estimator (local constant vs. local linear). Such a comparison would help users choose.

---

## 3. Relationship to the literature

The literature review is adequate for a software paper. Two additions would help users.

1. **Parametric control function benchmark.** The classical control function approach for the CRC model (Garen, 1984, cited only for eq. 3; and the related Wooldridge papers cited) adds a first-stage residual and its interaction with X. It is implementable with built-in Stata commands. It is the natural intermediate benchmark between `ivregress` and `ivcrc`. Reporting it in Section 5 would show users how much of the difference from 2SLS comes from allowing heterogeneity per se, versus from the nonparametric dependence on R.

2. **Discrete treatments.** The literature on identification with discrete endogenous variables under rank-type control functions deserves acknowledgement. It is directly relevant to the illustration (see 4.1 below). The authors know this literature better than I do; I simply note that the paper is silent on it.

---

## 4. Conceptual and econometric issues

### 4.1 The leading illustration uses a discrete treatment, but the method is developed for continuous X

Section 2.3 builds the control function from eq. (8), X_j = h_j(Z, V_j) with h_j(z,·) strictly increasing. Section 2.3 also states that R is uniformly distributed "when X is continuous," which underlies eq. (10) and the grid-integration option.

Years of schooling (`grade76`) is integer-valued, with large mass points at 12 and 16. With a discrete X, several consequences follow:
- (a) X cannot be a strictly increasing function of a continuously distributed V. Consequently, F_{X|Z}(X|Z) is not a sufficient statistic for V, and X ⊥ B | R generally fails. With discrete X one generally obtains interval information on V rather than point information.
- (b) R is not uniform, so the justification for eq. (10) and the grid method used on pp. 19–20 does not apply.
- (c) Linear quantile regression of an integer outcome, combined with the rearrangement in eq. (9), produces a smoothed rank. Its ties and discreteness are masked rather than handled.

The paper does not discuss any of this. At minimum, the authors should:
- state explicitly what is and is not justified when the basic endogenous variable is discrete;
- if a justification exists (e.g., jittering, an approximation argument, or a partial identification interpretation), state it;
- if not, warn users and ideally choose an illustration with a continuous treatment. The authors' own Chay–Greenstone application, mentioned on p. 3, may be a natural candidate.

The fact that the "nearly identical" sample-average and grid estimates (pp. 19–20) agree is not evidence that uniformity holds.

### 4.2 Local instrument relevance with a binary instrument

Section 2.3 (last paragraph) correctly notes that E[WW′|R=r] must be invertible. It also notes that regions where relevance fails must be excluded from the averaging set. In the illustration, however:

- **Weak local variation from `col4`.** The key excluded instrument is binary and shifts mean schooling by only 0.37 years. With an integer-valued X, at many quantiles Q_{X|Z}(r | col4=0, ·) and Q_{X|Z}(r | col4=1, ·) will be the same integer. Local relevance from `col4` may therefore be weak or absent over large ranges of r.
- **Possible dependence on age.** Under linear quantile regression, conditional on R=r the local variation in `grade76` is generated by `col4`, `age76`, and `agesq76`. These must also identify the experience and experience-squared coefficients. The local regression is therefore essentially exactly identified, and the schooling coefficient may be driven substantially by age/cohort variation rather than college proximity.
- **Unchecked defaults.** The default `average(0(0)1)` averages over the full [0,1] interval, including boundaries, with no check of the local design matrix.

I would ask for:
- (i) a display of first-stage quantile regression coefficients on `col4` (and on age terms) across quantiles;
- (ii) a diagnostic, possibly built into the command, reporting the minimum eigenvalue or condition number of the local design matrix across r, or flagging ranks where it is near-singular;
- (iii) estimates using `col4` as the only excluded instrument for schooling, if feasible, to show where identification comes from.

### 4.3 Strength of the exogeneity conditions on included controls

The condition W ⊥ B | R, together with (B, V) ⊥ Z, requires full statistical independence between the random coefficients and *all* included covariates. These include race, parental education, family structure, and region.

This is considerably stronger than the uncorrelatedness of controls with U required by 2SLS. For example, it requires the return to schooling to be independent of race and parental education conditional on the rank.

Yet Section 5 (p. 13) says the inclusion of 25+ controls "shows that the semiparametric estimator implemented by this model does not suffer from the curse of dimensionality." This framing should be revised. The estimator avoids the curse of dimensionality because of strong restrictions:
- linearity of the first-stage quantile function in Z;
- linearity of the outcome in W;
- full independence of Z from (B, V).

The procedure itself does not achieve this. Users should be told what they are assuming when they add controls.

### 4.4 Interpretation of R

Several passages describe subsets of R as subsets of "the education distribution":
- "outliers in the education distribution" (p. 18);
- "individuals in the lower half of the education distribution" (p. 20);
- "each quartile of the education distribution" (p. 20);
- "vary across the education distribution" (p. 21–22).

R is the rank of X *conditional on Z*, i.e., an index of unobserved propensity for schooling given instruments and covariates. It is not position in the marginal distribution of schooling. A person with R near 0 may have 16 years of schooling if their Z predicts very high schooling. This distinction is central to the economic interpretation, and the illustration currently invites the wrong reading. Please correct the language and state that β(r) is the average effect for individuals with a given unobserved schooling propensity.

### 4.5 Bootstrap validity and bias

Section 2.3 asserts the bootstrap "should be valid," citing Chen, Linton, and van Keilegom (2003). Several issues need attention:

- **No formal justification.** The estimator combines a quantile-process first step, a kernel-smoothed second step with generated regressors, and averaging. Bootstrap validity for this composite is plausible but is neither shown nor referenced precisely. Is it established in Masten and Torgovitsky (2014)? If so, say so; if not, say that it is conjectured.
- **Bias not captured.** Even if √n-consistency of the averaged estimator holds, the bootstrap does not account for smoothing bias. This matters with local-constant regression at the boundaries of [0,1], where Nadaraya–Watson has first-order boundary bias. The authors should discuss this. They should also consider offering a local linear option, which Section 3 notes Cleveland et al. (1991) proposed.
- **Reps and interval type.** All reported intervals use 100 replications and appear to be normal-based (coefficient ± 1.96 × SE; e.g., 0.0808 ± 1.96 × 0.0188 reproduces [0.0439, 0.1177]). One hundred replications are inadequate for interval estimation. The illustration should use more replications and report percentile or bias-corrected intervals, which `estat bootstrap` supports, as Table 1 notes.
- **Clustering.** The paper should advise on clustering. In this application, the instrument varies at the county level.

### 4.6 Bandwidth selection

The default bandwidth of 0.05 on the rank scale is not justified, and no data-driven selector is offered.

- **Thin local samples.** With h = 0.025 and an Epanechnikov kernel, each local regression uses roughly 5% of 3,010 observations (~150) with 27+ regressors. That is thin.
- **What is needed.** Users need at minimum guidance (e.g., cross-validation over r, or a rule of thumb tied to n and dim(W)). Ideally the command would provide an implemented selector, or at least report the effective number of observations per local regression.
- **Scale for `varcoef`.** For `varcoef`, the bandwidth is on the scale of the user's S variables. Users should be told whether S is standardized.

### 4.7 Multivariate kernel and multiple endogenous variables

Neither Section 2 nor Section 4 explains how the kernel weights are constructed when R (or S under `varcoef`) is multidimensional. Is it a product kernel, and with a common bandwidth across dimensions? Table 1 suggests a single bandwidth.

The interaction between `average()` lists and multiple endogenous variables (p. 12) is also somewhat hard to follow. A worked example with dx = 2 would help.

---

## 5. Do the results support the conclusions?

### 5.1 Comparison with 2SLS (p. 15)

The text says the ivcrc estimate of 8.08% is "significantly lower" than 2SLS (13.33%). No test is performed, and the intervals overlap substantially: [0.044, 0.118] vs. [0.037, 0.230]. Please remove "significantly" or provide a formal test, e.g., a bootstrap of the difference using the same resamples.

The paper also says the result "supports Card's (2001) reasoning." This is too strong for three reasons:
- The two estimators rest on non-nested assumptions (as acknowledged on p. 16).
- The difference could reflect failure of the rank/monotonicity structure, misspecification of the linear quantile first stage, or the discreteness issue in 4.1.
- The ivcrc estimate is close to OLS. This could alternatively indicate that the control function adds little, e.g., because local identifying variation from `col4` is weak (4.2).

A more convincing illustration would compute the implied 2SLS weights from eq. (3), or the relationship between β̂(r) and the first-stage strength at r. This would show directly that 2SLS overweights high-return individuals.

### 5.2 Sensitivity to the quantile grid (pp. 17–18)

Moving from `ranks(50)` to `ranks(200)` at h = 0.025 changes the estimate from 0.0870 to 0.0783, about 10% of the estimate. Describing this as "not very sensitive" is debatable. It is also notable that the authors then carry forward `ranks(200)`, apparently treating it as "more accurate," while describing the default as adequate.

Please give guidance on how to choose this tuning parameter. Consider whether the default should be finer. Also note the cross-reference on p. 18 ("the integral in (8)") should be (9).

### 5.3 Heterogeneity across R (pp. 20–22)

The statement that "individuals with lower schooling have higher returns to schooling" (p. 20) rests on an estimate with p = 0.051. The quartile results (0.065, 0.142, 0.026, 0.079) are:
- non-monotone;
- all individually insignificant;
- accompanied by confidence intervals spanning roughly 0.2–0.4 in width.

They do not "reveal a pattern that supports this explanation." Beyond the mislabelling in 4.4, the paper should:
- report a test of equality across subsets (available from the bootstrap draws);
- show a figure of β̂(r) over r with pointwise bands, which `savecoef` makes possible. This would be far more informative than quartile averages and would showcase the command.

### 5.4 Minor numerical claim

On p. 17, the ratio of 2SLS to ivcrc standard errors is 0.0493/0.0296 ≈ 1.67, not "roughly 1.5."

---

## 6. Robustness, alternative explanations, external validity

- **Monte Carlo evidence.** A small simulation using a continuous treatment and data-generating processes with and without selection on gains would let users see bias and bootstrap coverage under default settings, as a function of bandwidth, n, and dim(W). This is standard for software articles proposing a new estimator and is currently absent.
- **First-stage misspecification.** The validity of R relies on linear quantile regression being correctly specified for every quantile. Two improvements would help:
  - offering flexibility, such as distribution regression, which also handles discrete X more naturally; or allowing user-supplied interactions and polynomials, with explicit guidance;
  - showing sensitivity to first-stage specification in the illustration.
- **Instrument validity.** The authors appropriately take `col4` validity as given (p. 14). Note, however, that the CRC estimator requires full independence (B, V) ⊥ Z, which is stronger than the mean-independence usually defended for this instrument.
- **Computation.** Please report run times for the bootstrap examples. Users need this to plan applications, and the paper emphasizes that bootstrapping is computationally intensive.

---

## 7. Clarity, organization, presentation

The paper is generally well written and organized. Sections 2.1–2.2 are an excellent concise introduction to the CRC model for applied readers. Specific suggestions:

- **Sign error (p. 13).** Experience is defined as "exp76 = grade76 − age76 − 6"; this should be age76 − grade76 − 6.
- **Cross-reference (p. 18).** "(8)" should be "(9)."
- **Command output.** Section 5 output is truncated ("..."). Consider a compact summary table collecting OLS, 2SLS, parametric control function, and the ivcrc variants. Leaving full logs to the online materials would aid readability.
- **Table 1.** Several entries should be expanded:
  - `noconstant`: what does it imply for the local regressions?
  - `generate()`: why is it ignored under bootstrap?
  - `userank()`: what properties must a user-supplied rank satisfy for eq. (10) to be used?
- **Footnote 2.** The claim that saturated models "are rarely used in practice" is somewhat sweeping. Consider softening it.
- **Section 2.2.** The phrase "As h → ∞, k_i^h(r) → K(0)" should note this holds up to the h⁻¹ normalization, which cancels in eq. (5).
- **Terminology.** The term "semiparametric" is used for the estimator without specifying which components are parametric. These are linearity in W, linear first-stage quantiles, and the nonparametric dependence on R. A sentence making this explicit would help users understand what they are assuming.

---

## 8. Summary of requested revisions

**Essential**
1. Address the discreteness of the treatment in the illustration (4.1): justify, qualify, or replace the example.
2. Correct the interpretation of R throughout Section 5 (4.4).
3. Remove "significantly lower" or add a formal test, and temper claims of support for Card (2001) (5.1).
4. Temper heterogeneity claims and add a figure of β̂(r) with confidence bands and a joint test (5.3).
5. Clarify the strength of the independence assumption on included controls, and revise the curse-of-dimensionality claim (4.3).
6. Clarify the status of bootstrap validity, use more replications, report percentile-type intervals, and discuss boundary and smoothing bias (4.5).

**Strongly recommended**

7. Add local relevance and design-matrix diagnostics, and show first-stage quantile coefficients (4.2).
8. Provide bandwidth guidance or a selector, and document multivariate kernel construction (4.6, 4.7).
9. Add a parametric control-function benchmark and a small Monte Carlo (Sections 3 and 6).
10. Consider adding a local linear option and a more flexible first stage.

**Minor**

11. Fix the experience sign error, the equation cross-reference, the SE ratio, and the Table 1 documentation gaps (Section 7).

With these revisions, the paper would be a valuable and responsible contribution that helps applied researchers move beyond `ivregress` when treatment effects are heterogeneous.