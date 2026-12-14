# exp-12 review: COMPLETE

Run: 20261107_022604_600e588736
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A useful, well-documented Stata implementation of an existing IV estimator for the correlated random coefficients model, with clear exposition and a reproducible example. Methodological novelty is low but appropriate for a software paper, and insight is medium. The illustration overstates its conclusions. The 'significantly lower than 2SLS' claim cannot hold at the headline setting given the paper's own SEs, and the heterogeneity pattern is over-read. The continuous-treatment control function is applied to integer schooling without justification. Required local invertibility and relevance diagnostics are absent, and inference (bootstrap validity, smoothing bias, rank-grid sensitivity) is unvalidated by any simulation. All of this is repairable within the existing design (repair level 2), so the recommendation is to resubmit.

## Rationale

Scope and evidence base. The supplied manuscript text ends at the first bootstrap call in Section 5. I could check several claims directly against it:
- 2SLS gives 0.1333 (SE 0.0493) and ivcrc gives 0.0808 at h=.05, described as 'significantly lower' before any ivcrc SE is shown.
- The text says the controls 'show' that there is no curse of dimensionality.
- exp76 is written as grade76 − age76 − 6.
- The h→∞ limit is given as K(0).
- R is described as uniform 'when X is continuous'.
- Eq. (3) is given for scalar X and Z.
Later outputs (the bootstrap SEs of .0188 and .0296, the bandwidth, ranks and trimming sweeps, and the quartile estimates) appear only in reviewer citations. Those citations agree in detail across all three reviewers, and I rely on them. They are not independently visible to me.

Contribution. All three PRE assessments and all three POST assessments agree on the strongest credible contribution. It is a clear, reproducible Stata implementation of the Masten–Torgovitsky IV estimator for the linear correlated random coefficients (CRC) model. Supporting features are the derived-endogenous option, flexible averaging sets, bootstrap inference and a varying-coefficient special case. The exposition is sound: the 2SLS weighting in eq. (3), the control-function argument (4), the bias–variance tradeoff in h, and the link between CRC and varying-coefficient models. No reviewer found an error in the formal core beyond small slips. Debate availability shows that both rounds completed successfully for all three personas, and no issue was retracted.

Soundness. The current concerns that carry the decision are the following.

(1) I000012, merged in substance with I000001 and I000020. The claim that ivcrc is 'significantly lower' than 2SLS, and that this 'supports Card', is unsupported. The bound uses only the reported SEs: Var(d) ≥ (SE_2SLS − SE_ivcrc)². At h=.05 this gives |z| ≤ about 1.72 for any correlation between the estimators. I checked this arithmetic, which three personas reached independently. Even a significant gap could not be attributed to heterogeneity weighting. The two estimators rest on non-nested assumptions, the 2SLS weights are never estimated, and eq. (3) does not describe a 2SLS with three endogenous regressors and many controls. Earlier arguments that relied on overlapping CIs or a naive z (A000001, A000003, A000006, A000008) addressed historical versions. Their reasoning was absorbed into the strengthened current version.

(2) I000009, I000017 and I000003. The control function and the uniform-R formula (10) are justified for continuous X with a strictly monotone first stage. The headline illustration uses integer schooling, and the abstract advertises 'multivalued treatments'. A000002 adds a mechanism: a linear-in-Z quantile regression is misspecified for a step-function conditional quantile, so within-window identifying variation is partly an artefact of the first step. It follows that the grid estimate and the sample-average estimate agreeing (.0731 vs .0736) does not validate anything. I000017 rightly notes that (6) itself does not require uniform R.

(3) I000004, I000010 and I000018. The paper says that local invertibility and instrument relevance must hold, and that failing regions must be excluded. It then averages over [0,1] with no local diagnostics. Each local fit has about 27 regressors on a few hundred effective observations, and age contributes to local identification through exp76. The ivcrc SE is 1.7–2.6 times smaller than the 2SLS SE, which is unexplained for a more flexible estimator. Two narrowings occurred: I000004 now correctly includes age76 and agesq76 among the identifying instruments and drops the weak-instrument framing.

(4) I000005, I000015, I000019 and I000025. The bootstrap is justified only by citation. Intervals ignore smoothing bias, there is no bandwidth rule, and there is no coverage evidence. The bandwidth sweep is confounded with rank-grid resolution: moving from ranks(50) to ranks(200) at h=.025 shifts the estimate about as much as the whole h sweep, yet the text calls this insensitivity. The directional claim that bias runs toward OLS (A000004) was conceded by its author (A000009) and challenged (A000010). The current I000005 asserts no direction.

(5) I000002 and I000013. The quartile pattern is non-monotone and imprecise, and R is a conditional rank rather than a schooling level. The text over-reads it.

Secondary current concerns:
- (B,V)⊥Z must hold for all controls (I000011, I000021).
- The curse-of-dimensionality wording overstates the result (I000007).
- Boundary behaviour and the change of estimand under trimming (I000023, I000024).
- The rationale for avoiding 2SLS is framed as weaker assumptions rather than different ones (I000014).
- Typos: exp76, the K(0) limit, and the (8)/(9) cross-reference (I000008, I000016).
- Runtime reporting (I000022), an extension.
- Monte Carlo evidence (I000006), future work.
I000026 was raised late in POST: eq. (3) needs Cov(B0,Z)=0. It is untested in debate but is a small, checkable rephrasal.

None of these concerns undermines the existence, documentation or basic correctness of the software. Together they mean the illustration's substantive conclusions and the implied reliability of the reported precision are not established.

Novelty. Methodological novelty is LOW: this is an implementation of previously credited identification and asymptotics, with useful command features and a clean CRC/varying-coefficient observation. Theoretical novelty is NONE, empirical novelty LOW (a re-used Card/Kling extract, imprecise new facts) and policy novelty NONE. All three reviewers agree. For a software paper, low methodological novelty is expected and is not by itself disqualifying.

Insight. MEDIUM. The exposition helps applied readers understand why 2SLS is hard to interpret under heterogeneity and how rank conditioning restores exogeneity. It is limited because the restrictiveness of the monotone scalar-V and full-independence assumptions is deferred elsewhere, and because the application's interpretation overreaches.

Repair scope. Level 2, unanimous. Inference claims need re-calibration or a paired bootstrap. The discrete-treatment problem needs an explicit treatment plus a check. Local diagnostics, a joint h/ranks sweep and a small Monte Carlo are needed. All of this is within the current data and design.

Verdict. Several items are wording fixes, but the discrete-treatment validity of the flagship example, the absent local diagnostics and the unvalidated inference are more than minor. The paper remains the same paper after repair. RESUBMIT, consistent with all three independent POST judgments.

## Author letter

Dear authors,

Thank you for a clearly written and useful software paper. The ivcrc command, its documentation and the reproducible returns-to-schooling workflow are a real service to applied researchers. All reviewers found the exposition of eq. (3), the control-function argument and the CRC/varying-coefficient connection coherent and helpful. The concerns below are about how the illustration is interpreted and how the command's behaviour is verified. They are not about the value of the software.

The most important points are these.

1. Section 5 calls the ivcrc estimate (8.08%) 'significantly lower' than 2SLS (13.33%), and says this 'supports Card's (2001) reasoning'. Using only your reported SEs (2SLS .0493; ivcrc .0188 at h=.05), the variance of the difference is at least (.0493 − .0188)². So |z| is at most about 1.7 whatever the correlation between the estimators. Please either report a paired bootstrap of the difference or remove the claim. Even with such a test, a gap cannot be attributed to 2SLS weighting. The estimators rest on non-nested assumptions, the 2SLS weights are not estimated, and eq. (3) is derived for scalar X and Z with no covariates. Please also state the Cov(B0,Z)=0 condition behind (3).

2. The control function and the uniform-rank formula (10) are justified for continuous X with a strictly monotone first stage. Your illustration uses integer years of schooling, and the abstract advertises multivalued treatments. Please explain what the conditional rank identifies with mass points, and whether (10) remains valid. Please also add a check, such as a simulated discrete-X design, a randomized or mid-rank variant, or coarsened schooling. Agreement between the grid and sample-average estimates does not validate (10), because both use the same estimated rank.

3. Section 2.3 says that local invertibility and instrument relevance must hold, and that failing regions must be excluded. The application averages over [0,1] with about 27 regressors per local fit. Please report effective sample sizes, condition numbers or minimum eigenvalues, the share of near-singular windows, and the quantile-specific first-stage coefficients on col4, age76 and agesq76. Please also discuss which instrument drives local identification, given that exp76 depends on age. Please explain why the ivcrc SE is so much smaller than the 2SLS SE.

4. Inference relies on a cited bootstrap result that does not obviously cover generated ranks, a fixed bandwidth and trimming. Please discuss smoothing bias and give bandwidth guidance. Please vary h and ranks jointly: the ranks(50) to ranks(200) change at h=.025 is about as large as the whole bandwidth sweep, yet the text calls the results insensitive. A small Monte Carlo with known E[B1], a discrete treatment, a binary instrument and many controls, reporting bias and bootstrap coverage, would greatly strengthen a software paper.

5. Please rewrite the quartile discussion. The estimates are non-monotone and imprecise, no equality test is reported, and R is a rank conditional on Z, not a schooling level.

Smaller points:
- State that (B,V)⊥Z covers the included controls.
- Temper the curse-of-dimensionality claim, since dimension is handled by linear quantile regression and a linear index.
- Present the scalar monotone-V restriction as a different substantive assumption, not a weaker one.
- Describe trimming as a change of estimand, not as removing 'outliers in the education distribution', and discuss boundary behaviour of the local-constant estimator.
- Fix exp76 (it should be age76 − grade76 − 6), the K(0) limit (which ignores the h^{-1} factor), the (8)/(9) cross-reference and the SE ratio.
- Report runtimes, software versions, and whether the first step is re-estimated in each bootstrap draw.

We look forward to a revised version.

## Revision path

1) Either report a paired or joint bootstrap test of the ivcrc–2SLS difference or delete 'significantly lower'. Reframe 'supports Card' as at most suggestive. Note the non-nested assumptions, the unestimated 2SLS weights, the scalar-X/Z scope of eq. (3), and its Cov(B0,Z)=0 condition.
2) Add an explicit treatment of discrete schooling: the meaning of R with mass points and the validity of (10). Add a robustness check (a simulated discrete-X design, randomized or mid-rank, or coarsened treatment). Stop presenting grid versus sample-average agreement as validation.
3) Report local diagnostics across r: effective sample size, conditioning, the share of singular windows, and quantile-specific first-stage coefficients on col4, age76 and agesq76. Identify the source of local identification and restrict the averaging set where relevance fails. Explain the SE gap relative to 2SLS.
4) Report a bandwidth sweep below .025 that varies ranks jointly (holding grid points per window fixed). Report the number of distinct R̂ values and the endpoint mass. Discuss smoothing and boundary bias and give bandwidth or undersmoothing guidance. Describe trimming as a change of estimand.
5) Add a small Monte Carlo with known E[B1], a discrete treatment, a binary instrument and many controls, reporting bias and bootstrap coverage.
6) Rewrite the heterogeneity discussion as 'consistent with' heterogeneity, add an equality test, and relabel R as a conditional rank.
7) State that (B,V)⊥Z covers the controls and the age instruments, and that the first step is a linear quantile regression. Temper the dimensionality claim and the framing of 2SLS assumptions.
8) Fix exp76, the K(0) limit, the (8)/(9) cross-reference and the SE-ratio wording. Add runtime, version and bootstrap first-step details.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
As a software description of an existing identified estimator, the paper is clear and potentially useful. The main weaknesses are in the econometric reading of the illustrative evidence and the missing validation. The claim of a 'significant' difference from 2SLS, support for Card's weighting explanation, and a heterogeneity pattern are not backed by the reported numbers: the CIs overlap heavily and the quartile estimates are non-monotone and individually insignificant. The control-function validity conditions (continuous X, strict monotonicity, uniform rank, full independence of Z, correctly specified linear quantile first stage) are strained by the integer-valued schooling variable and a binary instrument. The paper does not discuss this tension or provide diagnostics. The inference does not account for smoothing bias, and there is no simulation evidence for the command's performance. These issues are repairable without changing the paper's nature.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The identification and asymptotic results are explicitly attributed to earlier work. Novel elements are limited to the implementation: the pre-rearrangement rank estimator, a bootstrap wrapper, a grid-based averaging option, and treating a varying-coefficient estimator as a special case. |
| empirical | LOW | The application re-uses the Card (1993)/Kling (2001) NLSYM extract as a demonstration. The new facts (an 8% average return, quartile-specific returns) are imprecise and not the paper's main aim. |
| theoretical | NONE | No new theoretical result is presented. The paper only restates the control-function argument and the link to varying-coefficient models. |
| policy | NONE | No policy-relevant finding or counterfactual is developed. Returns to schooling are used only as a vehicle to show the command. |

Insight: MEDIUM — The exposition clearly explains why 2SLS is hard to interpret under selection on gains, and why homogeneity of the first stage is an asymmetric fix. It also explains how conditional ranks act as control variables and how the CRC model maps into varying-coefficient regression. The exposition is useful but bounded. The application's interpretive claims about Card's explanation and heterogeneity are not supported by the evidence shown.
Repair scope: 2 — The framework and software can stay. The application needs reframing: testing or retracting the 'significantly lower' and 'supports Card' claims, and correcting the heterogeneity reading. The paper also needs additional work within the current design: support/relevance diagnostics, a Monte Carlo validation of the command, and guidance on bandwidth and inference.
Revision path: 1) Report a formal test or bootstrap CI for the difference between the ivcrc and 2SLS estimates, or drop 'significantly lower'. 2) State that the two estimators rest on non-nested assumptions, so the gap cannot be attributed to weighting. 3) Correct the heterogeneity discussion: the rank is the conditional rank given Z (not the schooling level), and the quartile estimates are non-monotone and individually insignificant. 4) Address the discrete-X issue for schooling: explain what R means with mass points, discuss the uniformity claim, and ideally add a robustness check with a coarser or jittered treatment. 5) Add diagnostics for the local design matrix (condition numbers, effective sample sizes, first-stage strength by rank region) and report them in the application. 6) Add a small Monte Carlo (known E[B1], discrete and binary instruments) showing bias, SE, and bootstrap coverage across bandwidths. 7) Discuss bandwidth selection and the bias neglected by the bootstrap CIs, and state which bandwidth was chosen ex ante. 8) Temper the curse-of-dimensionality claim and fix the exp76 formula and the equation cross-reference.

### Theorist: OK

Verdict: RESUBMIT
This is a software-description paper whose formal content restates prior identification results, and that content is internally coherent. I checked eq. (3), the conditional-regression argument (4), the control-function validity under (B,V) independent of Z, and the varying-coefficient mapping E(U|R,X)=0, and found no error in them. The problems lie in the application and its framing. The control-function construction assumes a strictly increasing h(z,.) and a uniform rank for continuous X, yet the illustration uses integer years of schooling. The paper itself says the local design matrix must be invertible and that regions where instrument relevance fails must be excluded, but it reports no diagnostics. The 'significantly lower than 2SLS' and quartile-heterogeneity statements go beyond the reported intervals. The independence of Z1 and the linear first stage are understated. These call for revision of claims and added analysis, not abandonment of the contribution.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimator, its identification and its asymptotic theory are attributed to Masten and Torgovitsky (2014, 2016). The new content is a Stata implementation: a unified command that also nests the varying-coefficient estimator, a derived-endogenous-variable option, and a grid versus sample-average option for the averaging step. The CRC-as-varying-coefficient link (Section 3) is a short, clean observation, but the extension to generated regressors comes from the earlier papers. |
| empirical | LOW | The application re-uses the Card (1993) NLSYM extract, which is a widely used dataset. It is meant to demonstrate syntax, so it supplies no new identification and only illustrative empirical facts. |
| theoretical | NONE | The manuscript has no new theorem or model. It restates the identification argument (4) and shows the CRC-to-varying-coefficient mapping (Section 3), but the proofs and theory are in prior papers. |
| policy | NONE | No policy counterfactual or policy-relevant parameter is developed. The returns-to-schooling application is a demonstration only. |

Insight: MEDIUM — The paper clearly explains why 2SLS under heterogeneous effects has weights that can be negative (eq. 3), how a control function restores conditional exogeneity, and why the bandwidth trades bias against variance. It also shows that the CRC is a varying-coefficient model and explains derived versus basic endogenous variables. The illumination is bounded because the restrictiveness of the control-function assumption and the empirical interpretation are treated thinly.
Repair scope: 2 — The formal core is a faithful restatement of earlier results and is not in doubt. The repairs are to the demonstration and its framing. They need diagnostics for local design invertibility and instrument relevance, either a treatment of the discrete schooling variable or a continuous-treatment example, formal comparison tests with 2SLS, and narrower interpretive claims. Some of this requires new computation or a different illustration, but not a new paper.
Revision path: (1) Address the discreteness of years of schooling: either justify the control-function construction and the uniform-rank formula (10) for discrete X, or use a continuous endogenous regressor or a modified rank construction. (2) Report diagnostics showing that the local design matrix is invertible and the instrument is relevant across r (local first stages, condition numbers, effective sample sizes), and restrict the averaging set accordingly. (3) State plainly that (B,V) independent of Z includes the controls Z1, and that the first-stage quantile regressions are linear. Temper the 'no curse of dimensionality' claim. (4) Replace 'significantly lower' with a formal test of the difference from 2SLS, or soften it. Temper the quartile heterogeneity narrative, and ideally test the heterogeneity formally. (5) Discuss the monotone scalar-V restriction (8) as a restriction alongside Wooldridge-type homogeneity. Justify the bootstrap and the fixed bandwidth, and report bandwidth sensitivity honestly. (6) Fix the exp76 definition, the K(0) statement and the equation cross-reference.

### CS_Expert: OK

Verdict: RESUBMIT
The software and exposition are coherent and appear usable. The weaknesses are verification and calibration. The application applies a continuous-X control function to an integer schooling variable. It runs 27-plus-regressor local regressions on roughly 100–150 effective observations per window, with no conditioning diagnostics. Inference rests on a bootstrap that is cited rather than validated. No simulation shows the code recovers a known estimand. Several substantive claims (a 'significant' difference from 2SLS, support for Card, heterogeneity across quartiles) are not backed by the reported CIs. These are repairable without changing the paper's nature.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimator and its theory come from Masten–Torgovitsky (2014, 2016). The contribution here is implementation: syntax, derived-endogenous handling, an averaging grid, and the varcoef special case. Software is useful, but the paper adds little new method. |
| empirical | LOW | The application re-estimates returns to schooling on the standard Card (1993) extract. It is illustrative only, and the heterogeneity findings are imprecise. |
| theoretical | NONE | There are no new theoretical results. The paper restates earlier identification and asymptotic results and notes the varying-coefficient connection. |
| policy | LOW | The paper motivates the returns-to-schooling question but draws no policy conclusion. The practical value is a tool that lets applied researchers avoid the 2SLS weighting problem. |

Insight: MEDIUM — The exposition explains why 2SLS is hard to interpret under random coefficients (eq. 3). It also shows how conditioning on a rank turns the problem into local OLS, and why the CRC is a varying-coefficient model with the rank as effect modifier. The application's interpretation is partly overstated, which limits the illumination.
Repair scope: 1 — Repairs are mostly local. They involve diagnostics on local design-matrix conditioning, a small Monte Carlo check, runtime reporting, and recalibrating the application's statements. Some caveats about discrete X also need to be added.
Revision path: (1) Address the discrete schooling variable: state the continuity and strict-monotonicity requirement for the conditional-rank control function, explain how ivcrc behaves with mass points, and report a robustness check or caveat. (2) Report local design-matrix diagnostics for the application, namely effective sample sizes, the number of regressors, minimum eigenvalues or condition numbers, and the share of r values with singular or near-singular local matrices. Either substantiate or drop the curse-of-dimensionality statement. (3) Add a small Monte Carlo that recovers E[B1] under a known CRC design, and checks bootstrap coverage and the sensitivity of the generated-rank step. (4) Report runtimes and scaling in n, the number of ranks and the number of bootstrap reps. (5) Add a bandwidth range below 0.025 and consider more bootstrap reps. (6) Replace 'significantly lower', 'supports Card', and 'higher returns for lower schooling' with statements backed by formal tests or CIs that actually support them. (7) State the conditional-independence assumptions for the included controls, i.e. Z1 independent of B given R.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
This is a software-description paper for an identified estimator, and its formal content is coherent. The credible contribution is a usable implementation with a clear exposition. The empirical-design problems concern the illustration and the unverified claims about the command's behaviour. The supported conclusion is narrower than the text states. First, the 'significantly lower than 2SLS' claim lacks a test, and the paper's own SEs imply |z| is at most about 1.7 at the headline setting whatever the covariance. Even a significant gap could not be attributed to weighting, because the estimators are non-nested and eq. (3) is not derived for the multi-regressor, covariate-heavy application. Second, the quartile pattern is non-monotone and imprecise. Third, the continuous-treatment control function is applied to integer schooling without discussion. Fourth, local invertibility and instrument relevance are never diagnosed even though the paper says they must be, and the SE advantage over 2SLS is unexplained. Fifth, inference ignores smoothing bias and has no coverage evidence. The bandwidth sweep is confounded with rank-grid resolution (ranks 50 to 200 shifts the estimate about as much as the whole bandwidth sweep). All of this is repairable within the same paper, so RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The identification and asymptotic results are credited to earlier work. The new content is implementation: a unified Stata command, a derived-endogenous option, grid versus sample averaging, and a varcoef special case. The CRC-as-varying-coefficient mapping is a clean observation but not a new result. |
| empirical | LOW | The application re-uses the Card/Kling NLSYM extract to demonstrate syntax. The new facts, an 8% average return and quartile returns, are imprecise, and the instrument's validity is taken for granted. |
| theoretical | NONE | No new theorem or model is presented. Eqs. (3)–(6) and the Section 3 mapping restate or briefly rederive results from the cited papers. |
| policy | NONE | No policy counterfactual or policy-relevant parameter is developed. Returns to schooling serve only as a demonstration. |

Insight: MEDIUM — The paper clearly explains why 2SLS under random coefficients has weights that can be negative (eq. 3), how conditioning on a rank restores local exogeneity, and how the bandwidth trades bias against variance. It also explains why the CRC model is a varying-coefficient model. The illumination is bounded because the paper does not discuss the restrictiveness of (8) and the independence of all Z, and its interpretation of the application overreaches.
Repair scope: 2 — The software and framework stand. The application claims need re-calibration (the 'significantly lower' and 'supports Card' claims, and the heterogeneity narrative). The paper also needs work within the current design: a discrete-treatment caveat or check, local-design and relevance diagnostics, bandwidth and rank-grid sensitivity, and a small Monte Carlo. None of this requires a different paper.
Revision path: 1) Report a paired or joint bootstrap test of the ivcrc–2SLS difference, or drop 'significantly lower'. The reported SEs imply |z| is at most about 1.7 at h=.05 under any estimator correlation. State that the two estimators rest on non-nested assumptions. Do not call the 'supports Card' claim established unless the 2SLS weights are estimated, noting that eq. (3) is for scalar X and Z without covariates. 2) Rewrite the heterogeneity discussion: the quartile estimates are non-monotone and individually insignificant, R is a conditional rank given Z, and an equality test across groups is needed. 3) Address the discreteness of schooling: explain what R means with mass points, whether (10) is valid, and add a coarsened-treatment or randomized-rank check. 4) State that (B,V)⊥Z covers the controls and the age instruments, and that the first-step quantile regressions are linear. 5) Report local diagnostics (effective sample size, condition numbers, share of singular windows, quantile-specific first-stage coefficients on the excluded instruments). Say which instruments drive local identification, noting that age76 is also excluded. 6) Separate bandwidth from rank-grid resolution by varying h and ranks jointly, and offer undersmoothing or a bias-correction recommendation. 7) Add a small Monte Carlo with known E[B1], discrete X and a binary instrument, reporting bias and bootstrap coverage. 8) Discuss boundary behaviour and the change of estimand under trimming. 9) Temper the curse-of-dimensionality claim and fix the exp76 formula, the K(0) statement, the (8)/(9) cross-reference and the SE ratio.

### Theorist: OK

Verdict: RESUBMIT
I checked the formal content (eq. 3, the conditional-regression identification (4), the control-function validity under (B,V) ⊥ Z, and the varying-coefficient mapping) and found it internally coherent apart from small slips. The contribution is a useful, documented implementation of an already-identified estimator. The weaknesses lie in the application and in verification. The strongest, now sharpened, point is that the 'significantly lower than 2SLS' claim is unsupported. Using the reported SEs, the bound |z| ≤ about 1.7 holds at the headline bandwidth whatever the covariance, and the weighting interpretation rests on an estimand (3) that is never estimated and is derived for a simpler setting than the one used. The discrete-schooling issue is material for the control-function construction and the grid check. It also contaminates the identifying variation in the local fits, because a linear quantile regression is misspecified for a step-function quantile function. The absence of local relevance and conditioning diagnostics, together with an unexplained SE advantage over 2SLS, leaves the reported precision uncorroborated. The debate also qualified some of my earlier points. The monotone bandwidth drift toward OLS is confounded with rank-grid coarseness, since ranks(200) at h=.025 gives .0783, close to the h=.075 value of .0779. The trimming shift changes the estimand and cannot be read as boundary bias. These are calibration limits, not defeaters. None of these problems, including the sharpened 'significantly lower' point, touches the existence or basic correctness of the software. They call for revision of claims, diagnostics and validation, so the right verdict is RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The identification, estimator and asymptotic theory are credited to Masten–Torgovitsky (2014, 2016). The new content is implementation: derived-endogenous handling, a grid versus sample-average averaging option, a bootstrap wrapper, and the varcoef special case. The CRC-as-varying-coefficient observation (Section 3) is a clean, short link, not a new method. |
| empirical | LOW | The application re-uses the Card/Kling NLSYM extract as a syntax demonstration. The reported facts (8.08% average, quartile returns) are imprecise, and the instrument's validity is taken for granted. They add little new empirical knowledge. |
| theoretical | NONE | No new theorem or model appears. Eqs. (3)–(10) and the short Section 3 derivation restate earlier results. |
| policy | NONE | No policy counterfactual or policy parameter is developed. Returns to schooling serve only as a demonstration. |

Insight: MEDIUM — The exposition explains clearly why 2SLS under heterogeneous effects has weights that can be negative (eq. 3). It explains how conditioning on a rank restores exogeneity, why the bandwidth trades bias against variance, and why the CRC is a varying-coefficient model with the rank as effect modifier. The illumination is bounded. The restrictiveness of the scalar-V monotone first stage is deferred to other papers. The application's interpretation (Card's weighting explanation, quartile heterogeneity) is not supported by the reported numbers.
Repair scope: 2 — The formal core is a faithful restatement and is not in doubt. Repair is concentrated in the application and its framing. Claims about 'significantly lower' and 'supports Card' must be tested or withdrawn, and the heterogeneity reading corrected. The discrete-schooling issue must be addressed, with a caveat or a robustness check. Local-fit and relevance diagnostics, a bandwidth sweep that varies the rank grid jointly, and a small Monte Carlo are also needed. This is substantial work within the existing data and design, but it does not make the paper a different paper.
Revision path: 1) Replace 'significantly lower' and 'supports Card' with a joint (paired) bootstrap of the ivcrc–2SLS difference, or drop them. The reported SEs alone imply |z| ≤ about 1.7 at h=.05 for any estimator correlation. State that the two estimators rest on non-nested assumptions, so a gap cannot be attributed to 2SLS weighting without estimating those weights. Note that eq. (3) is for scalar X and Z without covariates, whereas the application has three endogenous regressors, three excluded instruments and about 24 controls. 2) Address integer-valued schooling. Say what the conditional rank means with mass points and that uniformity behind (10) fails. Show robustness, for example with jittered or coarsened schooling or a simulated discrete-X design, and do not present the grid-versus-sample-average agreement as validation. 3) Report local diagnostics across r: effective sample sizes, condition numbers or minimum eigenvalues, the share of singular windows, and quantile-specific first-stage coefficients on col4, age76 and agesq76. Say which instrument drives local identification, given that exp76 is a function of age76 and grade76. Restrict the averaging set where relevance fails. 4) Report a bandwidth sweep that goes below .025 and varies the rank grid jointly, so that smoothing and grid resolution are separated. Report the number of distinct R̂ values and the mass at 0 and 1. Discuss smoothing bias, undersmoothing or local-linear boundary correction, and say that trimming changes the estimand. 5) State that (B,V) ⊥ Z includes the controls Z1 and that the first stage is linear quantile regression. Temper the curse-of-dimensionality claim. Present the scalar monotone-V restriction as a substantive alternative to Wooldridge-type homogeneity. 6) Add a small Monte Carlo with known E[B1], a discrete treatment and a binary instrument, reporting bias and bootstrap coverage. 7) Rewrite the quartile discussion as 'consistent with, but not evidence for' heterogeneity, and add a joint test or drop the claim. 8) Fix exp76, the K(0) limit, the (8)/(9) cross-reference and the eq. (3) conditions.

### CS_Expert: OK

Verdict: RESUBMIT
This is a software and exposition paper whose formal content restates earlier results coherently. I found no error in eq. (3), the control-function argument or the varying-coefficient mapping. The weaknesses are verification and calibration. The application applies a continuous-X, strictly monotone, uniform-rank construction to integer schooling without discussion. It runs local regressions with about 27 regressors on windows of roughly 100–150 effective observations and reports no conditioning diagnostics. The bandwidth and rank-grid sweeps are confounded: moving ranks from 50 to 200 at h=.025 shifts the estimate (.0870 to .0783) by about as much as the whole bandwidth sweep, yet the text calls the results insensitive. The 'significantly lower than 2SLS' statement cannot hold at the headline setting: with SE(2SLS)=.0493 and SE(ivcrc)=.0188, the difference of .0525 has |z| of at most about 1.7 even if the two estimators are perfectly correlated. The Card-weights interpretation also lacks any estimate of the 2SLS weights. No simulation shows that the code or bootstrap works. These problems are repairable without changing what the paper is, and they do not undermine the usefulness of the command, so I recommend resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimator, its identification and its asymptotics are credited to earlier work by Masten and Torgovitsky. The new content is a Stata implementation: syntax, a derived-endogenous option, a grid-versus-sample averaging option, saved local coefficients and a varcoef special case. The remark that the CRC model is a varying-coefficient model with the rank as effect modifier is clean and useful, but short. The paper offers no new estimator or inference procedure. |
| empirical | LOW | The application re-uses the well-known Card/Kling NLSYM extract as a demonstration of syntax and options. The resulting facts (an average return of about 8 percent, with imprecise quartile-specific returns) are neither the paper's aim nor well supported. |
| theoretical | NONE | No new theorem, model or proof is presented. Equation (3), the control-function argument (4) and the varying-coefficient mapping restate or briefly derive known results. |
| policy | NONE | No policy counterfactual or policy-relevant parameter is developed. Returns to schooling serve only as a vehicle to show the command. |

Insight: MEDIUM — The exposition clearly explains why 2SLS under heterogeneous effects is a weighted average with possibly negative weights (eq. 3). It also shows that conditioning on a rank restores conditional exogeneity, so the estimator reduces to local OLS. Finally it ties this to varying-coefficient regression. These links help applied readers. The illumination is bounded because the restrictiveness of the monotone-scalar-V control function is passed to other papers. The application's interpretation (Card's weighting story, heterogeneity across quartiles) goes beyond what the reported inference supports.
Repair scope: 2 — The software description and framework can stay. Repair is substantial but within the current data and design. It needs local design-matrix diagnostics and instrument-relevance diagnostics across r, a joint bootstrap of the ivcrc–2SLS difference (or removal of 'significantly lower'), bandwidth and rank-grid sweeps that vary the two jointly, and an explicit treatment of discrete schooling. A small Monte Carlo with a known CRC design is also needed. The interpretive claims about Card's explanation and quartile heterogeneity must be narrowed. None of this changes the nature of the paper.
Revision path: 1) Remove or test 'significantly lower than 2SLS': bootstrap the ivcrc–2SLS difference jointly. The reported SEs alone cannot support significance at the headline h=.05 under any correlation. Say plainly that the two estimators rest on non-nested assumptions and that the 2SLS weights, derived for scalar X and Z in eq. (3), are not estimated here. 2) Address discrete schooling: state what R means with mass points, note that the uniformity behind (10) fails, and add a robustness check (for example a randomized or mid-rank variant, coarsened treatment, or a simulated discrete-X design). 3) Report local diagnostics for the application: effective sample sizes, condition numbers or minimum eigenvalues, the share of near-singular windows, the quantile-specific first-stage coefficients on col4, age76 and agesq76, and which instrument drives local identification given that exp76 is a function of age and grade. 4) Vary h and ranks jointly (hold rank-grid points per window fixed, go below h=.025), report the number of distinct R-hat values and the mass at 0 and 1, and discuss boundary bias, undersmoothing or a local-linear option. Present trimming as a change of estimand, not as dropping 'outliers'. 5) Add a Monte Carlo that checks recovery of E[B1] and bootstrap coverage for discrete treatments, binary instruments and many covariates. 6) Narrow the quartile heterogeneity narrative, since the estimates are non-monotone and individually insignificant, and add a joint test. State the (B,V) independent of Z requirement for the included controls Z1 and temper the 'no curse of dimensionality' claim. 7) Report runtimes, scaling and whether the first step is re-estimated in each bootstrap replication. Fix the exp76 formula, the K(0) statement and the (8)/(9) cross-reference.

## Current issue record

### I000001 / version 2

Originator: Econometrician; stance: MAINTAIN
The text states that the ivcrc estimate (8.08%) is 'significantly lower' than the 2SLS estimate (13.33%) and that this 'supports Card's (2001) reasoning'. No test of the difference is reported. The reported SEs show the claim cannot hold at the headline setting under any correlation between the estimators. Let d = .1333 − .0808 = .0525, with SE_2SLS = .0493 and SE_ivcrc = .0188 (h=.05). Then SE(d) ≥ |SE_2SLS − SE_ivcrc| = .0305, so |z| ≤ about 1.7. At h=.025 (SE .0296, d=.0463), reaching |z|=1.96 would require an estimator correlation above about .94, which is implausible for estimators resting on different assumptions. Overlapping CIs are not themselves the evidence. The defect is that the claim is made without a joint test, and the reported SEs do not support it. Separately, the two estimators rest on non-nested assumptions (full independence of Z, a monotone first stage, a correctly specified linear quantile regression versus linear-IV exclusion), as the paper itself notes. A gap therefore cannot be attributed to heterogeneity weighting. Eq. (3) is derived for scalar X and Z without covariates, whereas the application has three endogenous regressors, three excluded instruments and about 24 controls. The 2SLS weights are never estimated, so the claim that 2SLS overweights high-return individuals is conjecture.
The paper says the new estimate is significantly lower than the standard IV estimate. Using only the paper's own standard errors, the gap cannot be shown to be significant at the main setting, whatever the correlation between the two estimators. The paper also never shows that the gap comes from the weighting explanation it endorses.
Severity: 5.0; confidence: 8.0
Late: True; later valid response opportunities: 0

### I000002 / version 1

Originator: Econometrician; stance: MAINTAIN
The heterogeneity discussion over-reads imprecise estimates. The conclusion is that 'individuals with lower schooling have higher returns', and that the quartile pattern 'supports this explanation'. The lower-half estimate has p=.051. The quartile estimates are .065, .142, .026 and .079, which is non-monotone, with every SE at least .05 and every CI covering the full-sample average. Q1 is below the overall mean, which contradicts the stated pattern. Separately, R is the rank of schooling conditional on Z, not the unconditional education level. R-subsets therefore index latent position given covariates and the instrument, not 'lower half of the education distribution'. With integer schooling, ranks involve ties, so the subset definition is further blurred.
The quartile results do not show a clear pattern. They go up and down and are all statistically indistinguishable from each other. They also describe groups defined by a rank adjusted for covariates, not simply people with less schooling.
Severity: 4.8; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
Validity of the conditional rank as a control function relies on a continuous X with h_j strictly increasing in V_j. R is then uniform, which justifies (10). The application uses integer years of schooling (grade76) and a binary excluded instrument (col4). The rank is then not a smooth uniform variable, and strict-monotone first-stage identification does not hold in the stated form. The paper gives no discussion of what R identifies with mass points. It also requires full independence (B,V) ⊥⊥ Z, including for age76 and agesq76 used as excluded instruments, and a correctly specified linear quantile regression in 25+ covariates for F_{X|Z}. No specification checks are reported (for example, nonlinear quantile specifications or tests of the independence implications). Misspecification of the rank step would invalidate the 'average causal effect' interpretation.
The method assumes schooling is a smooth continuous variable and that the instrument, including age, is fully independent of unobserved traits. The data have whole-year schooling and a yes/no instrument. The paper does not address whether the method still works, or test its first-step model.
Severity: 6.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000004 / version 2

Originator: Econometrician; stance: NARROW
The estimator needs E[WW'|R=r] to be invertible and instrument relevance at each r in the averaging set. The paper says regions where relevance fails must be excluded. The application averages over [0,1] with W containing a constant, grade76, exp76, expsq76 and about 24 controls. At h=.025 each local fit has on the order of 100–150 effective observations. Local variation in grade76 comes from col4, age76 and agesq76. Because exp76 is a function of grade76 and age76, age plays a role in local identification, and its exogeneity with respect to the random coefficients is not discussed. No diagnostic is shown for effective sample size, condition numbers, share of near-singular windows, or local first-stage strength. The ivcrc SE (.019–.030) is 1.7–2.6 times smaller than the 2SLS SE (.049), despite a more flexible model and the same excluded instruments. The paper does not explain this. It could reflect smoothing, near-singular fits, or genuine rank variation within windows.
Each local regression fits many coefficients on a small number of observations. The paper says these regressions must be well-behaved but never shows that they are, and it does not explain why its standard errors are so much smaller than standard IV.
Severity: 5.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000005 / version 2

Originator: Econometrician; stance: NARROW
Inference is presented without accounting for smoothing bias and with only informal justification. The bootstrap is asserted valid by citation, while the paper says the asymptotic variance does not facilitate direct estimation. The generated rank regressor, fixed bandwidth and trimming are not covered by the cited result. Intervals are normal-based, from 100 replications, and are centred on estimates computed at a user-chosen bandwidth (default .05). No data-driven bandwidth rule, undersmoothing guidance, bias correction, or coverage evidence is given. The reported bandwidth sweep (.0870, .0808, .0779) is confounded with rank-grid resolution, since moving ranks from 50 to 200 at h=.025 gives .0783. Hence it cannot be used to judge whether bias is small, and the direction of any smoothing bias is not established.
The confidence intervals ignore bias from the smoothing choice. The paper gives no rule for choosing the smoothing level and no evidence that the intervals cover the truth at the stated rate.
Severity: 4.2; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
For a software paper, there is no simulation evidence that the command recovers E[B1] in a known CRC data-generating process. There is also no check of its finite-sample bias, SE, or bootstrap coverage with discrete treatments, binary instruments, many covariates, or different bandwidths. The only validation is a single empirical example with no known truth.
The paper shows the command running on real data but never checks on simulated data that it gives the right answer.
Severity: 3.8; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
The statement that including the sociodemographic controls 'shows that the semiparametric estimator... does not suffer from the curse of dimensionality' is overstated. Controls enter the first-stage rank only through a linear quantile regression and enter the outcome only through the linear random-coefficient index. The kernel smoothing is on the scalar R. Dimension is avoided through parametric restrictions, not shown to be harmless.
The method avoids high dimension by assuming controls enter in a simple linear way, not because it is free of the problem. The text claims more than it shows.
Severity: 2.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
There are minor internal inconsistencies. Potential experience is written as exp76 = grade76 − age76 − 6, but it should be age76 − grade76 − 6. The robustness text cites 'the integral in (8)' for rank approximation, but the relevant equation is (9). The text describes the standard-error gap as 'roughly 1.5 times smaller' for a ratio of about 1.7, and speaks of 'the average' in places where subset averages are meant.
There are a few small errors in a formula, an equation reference, and a ratio. They are easy to fix.
Severity: 1.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Theorist; stance: MAINTAIN
The control function R = F_{X|Z}(X|Z) is justified under X_j = h_j(Z,V_j) with h_j(z,.) strictly increasing, and the simplification (10) relies on R being uniform 'when X is continuous'. The application uses years of completed schooling (grade76), which is an integer-valued variable. A strictly increasing h in a continuous V cannot generate a discrete X. For discrete X the rank F(X|Z) has atoms, is not uniform, and does not identify a point in V. Conditioning on R=r then does not deliver W independent of B given R in the stated sense, and the denominator λ(R) in (10) is wrong. The manuscript never addresses this, yet it reports (10)-based numerical integration as a 'check' and presents the estimate as the average causal effect of an additional year. The abstract also advertises 'multivalued treatments'. The near-equality of the grid estimate (0.0731) and the sample-average estimate (0.0736) does not validate (10) here, because both rely on the same rank construction.
The method assumes the treatment is smooth enough that its rank is a clean uniform number, but schooling is measured in whole years. The paper does not explain why the method still works.
Severity: 6.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: Theorist; stance: MAINTAIN
Section 2 states that identification requires E[WW'|R=r] to be invertible for every r in the averaging set, and that regions where instrument relevance fails 'must be excluded'. The application nonetheless averages over R=[0,1] with a single binary instrument (col4), whose first-stage effect on mean schooling is about 0.37 years, while the schooling variable is discrete. No diagnostic is reported on local first stages, local conditioning of the design matrix, or effective sample sizes by r. The manuscript also does not show which source of variation identifies the local coefficients: col4, or age76 and agesq76, which also serve as excluded instruments while experience, a function of age, enters W. Without such evidence the full-support average of 8.08% may rest on regions where the local regression is near-singular or driven by weak variation. This is a general concern, and the reported estimates cannot rule it out. The bandwidth moves the estimate from 0.087 to 0.078 and the rank grid moves it by about 0.009, which is consistent with such instability.
The method only works where the instrument genuinely moves schooling at each part of the distribution. The paper says this must be checked, but the example never checks it.
Severity: 5.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Theorist; stance: MAINTAIN
The control-function validity argument requires (B,V) independent of Z, where Z includes the included exogenous covariates Z1. That means the whole random coefficient vector, including the schooling return and the intercept, must be independent of the 25 sociodemographic controls given R. This is much stronger than conditional-on-covariates exogeneity and is hard to reconcile with the introduction's motivation that family background is something to 'control for'. If B is dependent with Z1, the key property W independent of B given R fails. In addition, the first-step conditional quantiles are estimated by linear quantile regression, which is a parametric specification of the first stage. Misspecification would contaminate R directly. The manuscript's statement that the controls show the estimator 'does not suffer from the curse of dimensionality' overlooks that the dimension is handled by these parametric and independence restrictions, not by nonparametric flexibility.
The method treats the control variables as completely independent of the unobserved returns to schooling and assumes a simple linear first stage. The paper presents this as costless flexibility, but those are real assumptions.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000012 / version 2

Originator: Theorist; stance: MAINTAIN
The text says the ivcrc estimate (8.08%) is 'significantly lower' than the 2SLS estimate (13.33%) and that this 'supports Card's reasoning'. No test of the difference is reported. The reported SEs show the claim cannot hold at the headline setting under any correlation between the estimators. Let d = .1333 − .0808 = .0525, with SE_2SLS = .0493 and SE_ivcrc = .0188 at h=.05. Then SE(d) ≥ |SE_2SLS − SE_ivcrc| = about .0305, so |z| ≤ about 1.7. At h=.025 (SE .0296, d=.0463), significance at 5% would need an estimator correlation above about .94. Under the opposite extreme, ivcrc treated as efficient so that Var(d)=V_2SLS−V_ivcrc, z is about 1.15. Overlapping CIs and a naive z of about 1 are not themselves the evidence, because the estimators share data and are positively correlated. The defect is that the claim is made without a joint test and the reported SEs do not support it. Separately, a difference test could not attribute any gap to heterogeneity weighting. The estimators rest on non-nested assumptions (full independence of Z, correct linear quantile first stage, versus linear-IV exclusion). Eq. (3) is derived for scalar X and Z without covariates, whereas the application has three endogenous regressors, three excluded instruments and about 24 controls. The 2SLS weights are never estimated, so the claim that 2SLS overweights high-return individuals is conjecture. The ivcrc SE being much smaller than the 2SLS SE is also unexplained for a more flexible estimator (see I000018).
The paper says the new estimate is significantly lower than the standard IV estimate. Using only the paper's own standard errors, that cannot be shown at the main setting, whatever the correlation between the two estimators. The paper also never shows that the gap comes from the weighting explanation it endorses.
Severity: 5.0; confidence: 8.0
Late: True; later valid response opportunities: 0

### I000013 / version 1

Originator: Theorist; stance: MAINTAIN
The heterogeneity narrative says the quartile estimates 'support' the explanation that lower-schooling individuals have higher returns, and that the second quartile has returns comparable to 2SLS. The reported quartile estimates are 0.065 (SE 0.062), 0.142 (SE 0.101), 0.026 (SE 0.066) and 0.079 (SE 0.051). They are non-monotone, all with wide overlapping intervals, and none is individually significant. The lower-half estimate has p=0.051. No test of equality across quartiles or of the lower half against the upper half is provided. The ranks R also index conditional rank given instruments and controls, not unconditional schooling levels, so 'lower schooling' is not exactly what is being compared. The evidence supports at most 'the data are consistent with some heterogeneity'.
The group-by-group estimates jump around and are very imprecise, so they do not show that people with less schooling have higher returns.
Severity: 4.0; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Theorist; stance: MAINTAIN
The motivation presents 2SLS homogeneity assumptions as 'uncomfortably asymmetric' and the CRC model as arbitrarily allowing dependence between X and (B0,B1). Identification, however, requires (8): a scalar V, strictly monotone in each j, with (B,V) independent of Z. This is itself a restriction on first-stage heterogeneity (a rank-invariance/monotonicity-type condition across instrument values), and it is not testable in general. The manuscript defers its 'interpretation and restrictiveness' to Masten and Torgovitsky (2016). The reader is thus told the CRC approach avoids the asymmetry criticism, without learning that it imposes a different, equally substantive condition on how Z affects X and how unobservables enter the first stage.
The paper implies the new estimator relies on weaker assumptions than standard IV. It actually relies on different ones, which are not explained here.
Severity: 4.0; confidence: 4.5
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Theorist; stance: MAINTAIN
Inference is thinly justified. Bootstrap validity is asserted ('should be valid') by citation to a general semiparametric reference, without verifying conditions for a kernel estimator with generated rank regressors, and the application uses a fixed bandwidth and 100 replications. The reported intervals ignore smoothing bias even though the estimate drifts with h (0.087, 0.081, 0.078 for h=.025, .05, .075). No data-driven bandwidth choice or bias treatment is offered, and the default h=0.05 is not motivated. The 'ranks' grid of 1/50 (the default) is of the same order as h=0.025, so rank discretisation interacts with the smoothing. The change from ranks(50) to ranks(200) at h=0.025 (0.087 to 0.078) is called 'not very sensitive' although it equals the whole bandwidth-induced variation described as the notable decline.
The confidence intervals depend on an assumed-but-unproven bootstrap and a bandwidth chosen without a rule. The paper calls the results robust although the point estimate moves with those choices.
Severity: 3.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000016 / version 2

Originator: Theorist; stance: MAINTAIN
There are small technical and typographical errors. (i) Experience is defined as exp76 = grade76 − age76 − 6, but potential experience requires age76 − grade76 − 6. (ii) The text says kernel weights k_i^h(r) = h^{-1}K((R_i − r)/h) tend to K(0) as h → ∞. They actually tend to zero as h^{-1}K(0), and only the relative weights become equal. (iii) The ranks discussion refers to 'the integral in (8)', but the integral is in (9).
A few formulas and cross-references are slightly wrong and should be corrected.
Severity: 2.0; confidence: 8.5
Late: True; later valid response opportunities: 0

### I000017 / version 1

Originator: CS_Expert; stance: MAINTAIN
The control function R = F_{X|Z}(X|Z) is justified for continuous X with strictly increasing h_j(z,·), and R is described as uniform when X is continuous (Sec. 2.3). The application uses grade76, an integer schooling variable with large mass points, as the single basic endogenous variable. For discrete X the conditional rank is not uniform, the monotone-in-V structure fails, and ties make the plug-in rank from linear quantile regression plus pre-rearrangement (eq. 9) a coarse, non-unique construct. The grid-integration formula (10), which assumes a uniform R, is then invalid. The paper reports the grid and sample-average results as 'nearly identical' (0.0731 vs 0.0736) without noting that the uniformity assumption behind (10) is violated. No discussion, diagnostic or robustness check addresses discreteness.
The method assumes the treatment is continuous, but years of schooling come in whole-number steps with big pile-ups. The paper never says whether the estimator is still valid.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000018 / version 2

Originator: CS_Expert; stance: MAINTAIN
In the application, eq. (5) is run at each r with W containing a constant, grade76, exp76, expsq76 and about 24 control dummies and covariates. All carry fully local, unrestricted coefficients. With n = 3,010 and h = 0.025, each local fit uses on the order of 100–150 effective observations. Many categorical dummies (famed1–8, reg1–8) are likely to be sparse or constant in a window.

Given the linear first-stage quantile model, X is within a window almost a linear function of Z. Identification of the grade coefficient then rests on the remaining within-window variation in the excluded instruments col4, age76 and agesq76. Because exp76 = age76 − grade76 − 6 is in W, variation in grade76 holding exp76 fixed is one-for-one with age76. Local identification therefore draws on age as well as college proximity. The paper does not show which source dominates, and it never discusses the exogeneity of age with respect to the random coefficients. The col4 first-stage shift (0.37 years against a root-MSE of 2.26) describes the global first stage, not the local one.

The paper reports no effective sample sizes, condition numbers, count of singular windows, or handling of rank-deficient local fits. The statement that the controls show the estimator 'does not suffer from the curse of dimensionality' is asserted, not demonstrated. Only the smoothing dimension is one, while the local parameter count is large.

The ivcrc bootstrap SE (0.019–0.030) is roughly 1.7–2.6 times smaller than the 2SLS SE (0.049). Both estimators use the same excluded instruments and ivcrc relaxes homogeneity, so the gap is unexplained. It could reflect numerical near-collinearity, smoothing, or identification from rank variation within the window.
The local regressions fit dozens of coefficients on only about a hundred observations. The variation that identifies the schooling effect comes from college proximity and from age, and the paper does not show how much of each. It shows no checks that these fits are stable, yet it claims dimensionality is not a problem and reports small standard errors.
Severity: 5.3; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000019 / version 1

Originator: CS_Expert; stance: MAINTAIN
The paper offers no evidence that the command's inference works. The bootstrap is justified only by citation to a general result for non-smooth criteria (Chen, Linton, van Keilegom). That result does not obviously cover a two-step procedure with generated regressors from quantile regression and rearrangement, kernel smoothing at a fixed bandwidth, and trimming. Confidence intervals are normal-based from 100 replications. Bias from the fixed bandwidth is not addressed, even though the bandwidth sweep shows a monotone trend in the point estimate (0.0870, 0.0808, 0.0779 for h = .025, .05, .075). There is no Monte Carlo that checks that the code recovers E[B1] under a known CRC design, or that checks coverage. Nor is there any test of the first-step rank approximation (ranks(50) gives a rank grid with spacing 0.02, comparable to h=0.025).
The paper never tests that the software gives the right answer or that its error bars are reliable on data where the truth is known.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000020 / version 2

Originator: CS_Expert; stance: NARROW
Several interpretive statements in Section 5 go beyond the reported inference. (i) The ivcrc estimate (.0808) is called 'significantly lower' than 2SLS (.1333) with no test of the difference. The reported SEs show this cannot be established at the headline setting under any correlation between the estimators. With d=.0525 and SE_2SLS=.0493, SE_ivcrc=.0188 (h=.05), SE(d) is at least .0305, so |z| is at most about 1.7. At h=.025 (SE .0296, d=.0463), significance at 5% would need an estimator correlation above about .94. (ii) The claim that this 'supports Card's reasoning' that 2SLS overweights high-return individuals is conjecture: the 2SLS weights are never estimated, eq. (3) is derived for scalar X and Z without covariates (the application has three endogenous regressors, three excluded instruments and about 24 controls), and the estimators rest on non-nested assumptions. (iii) The lower-half estimate (.104, p=.051, CI including 0) is read as 'lower schooling have higher returns'. The quartile estimates (.065, .142, .026, .079) are non-monotone, every CI includes zero, no equality test across quartiles is given, and the second quartile is called 'comparable to the linear IV estimate' with an SE of .10. (iv) 'A bit wider' than OLS understates a roughly fivefold SE ratio (.0188 vs .0039).
The text draws firmer conclusions about the gap with standard IV and about which schooling groups gain most than the paper's own standard errors allow. The 'significantly lower' claim cannot hold at the main setting however the two estimators are correlated.
Severity: 4.0; confidence: 7.5
Late: True; later valid response opportunities: 0

### I000021 / version 1

Originator: CS_Expert; stance: MAINTAIN
The method requires W ⊥ B | R, including the included exogenous controls Z1 (Sec. 2.2). Via the control-function result this needs (B,V) ⊥ Z for all of Z. In the application this means that race, parental education, family structure and region are independent of the individual's random wage coefficients (including the return to schooling) conditional on the rank. This is a strong assumption and is not stated or discussed. The sociodemographic controls are plausibly correlated with unobserved returns, so treating them as 'controls' in the CRC sense may be incompatible with the identification argument. The paper explicitly sets aside only the validity of the college-proximity instrument.
The method silently assumes the control variables (race, parents' education, region) are unrelated to how much each person gains from schooling. That assumption is not discussed.
Severity: 3.5; confidence: 4.8
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: CS_Expert; stance: MAINTAIN
The paper says the bootstrap is 'computationally intensive' and 'time-consuming', yet gives no runtimes, memory use, or scaling. The estimator evaluates a local regression at each Ri over all n observations, for roughly O(n² k²) work, and repeats this per bandwidth and per bootstrap draw. It does not state the Stata version, the ivcrc version, or whether the bootstrap re-estimates the first-step quantile regressions each draw, nor how sparse or singular local fits are handled computationally. With only 100 reps, replicability of SEs rests on a single seed.
Users are not told how long the command takes or how it scales to larger datasets.
Severity: 2.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000023 / version 2

Originator: Econometrician; stance: NARROW
The estimator is local-constant, and the default averaging set is [0,1], which includes r within h of 0 and 1 where the kernel window is truncated and pointwise bias is O(h). The paper does not discuss boundary behaviour or boundary-corrected alternatives such as local-linear, which it mentions in Section 3. It also describes trimming to [.05,.95] as protection against 'outliers in the education distribution'. But R is a conditional rank given Z, so its tails are not tails of the schooling distribution, and these are where instrument relevance is most likely to be weak. The shift from .0783 to .0736 under trimming should not be read as boundary bias, because the trimmed average targets E[B1|R in [.05,.95]], a different parameter when β(r) varies. The paper does not distinguish a change of target from a change of bias and offers no trimming guidance.
The smoothing method behaves less well at the ends of the rank range, and the default setting averages over those ends. The paper describes trimming them as dropping outliers in schooling, which mislabels what the ends represent. Trimming also changes who is being averaged over.
Severity: 2.8; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000024 / version 2

Originator: Theorist; stance: MAINTAIN
The estimator is local-constant (Nadaraya–Watson type, eq. 5) in R̂, and the default averaging set is [0,1]. For r within h of 0 or 1 the kernel window is truncated and the pointwise bias is O(h), not O(h²). The boundary region has mass of order h, so its contribution to the full-support average is of the same order as the interior smoothing bias. It does not dominate the average. The paper does not discuss boundary bias or boundary-corrected alternatives such as a local-linear fit or reflection. It describes trimming to [.05,.95] as guarding against 'outliers in the education distribution'. R is the rank of schooling conditional on Z, so the tails of R are not tails of the schooling distribution, and they are where instrument relevance and local invertibility are most likely to be weak. The reported shift from .0783 to .0736 on trimming should not be read as boundary bias. The trimmed average targets E[B1|R in [.05,.95]], a different parameter when β(r) varies. The paper does not distinguish a change of target from a change of bias, and offers no trimming guidance.
The smoothing method behaves worse at the very ends of the rank range, and the default setting averages over those ends. The paper describes trimming them as dropping unusual schooling levels, which is not what those ends are. Trimming also changes who is being averaged over, so the change in the estimate does not by itself show bias.
Severity: 2.8; confidence: 4.0
Late: True; later valid response opportunities: 0

### I000025 / version 1

Originator: CS_Expert; stance: MAINTAIN
The estimated rank is constructed by approximating the integral in (9) on a finite grid of quantile levels. Table 1 describes the grid as (1/N,…,1−1/N) with N = ranks, default 50. R̂_i is therefore a count of grid levels, and it takes only about N distinct values (spacing about .02 for ranks(50)). This has three consequences that the application does not address.

(i) With h = .025 and ranks(50), a kernel window around any r contains only about 2–3 distinct R̂ support points. The effective smoothing is then set partly by the rank-grid resolution, so the .025/.05/.075 bandwidth comparison confounds h with grid spacing. Moving ranks from 50 to 200 at fixed h = .025 changes the estimate from .0870 to .0783, which is about as large as the whole bandwidth sweep (.0870 to .0779). The text calls this insensitivity.

(ii) R̂ can pile up at 0 and 1, where the fitted linear conditional quantile lies entirely on one side of X_i. The default average over [0,1] includes these boundary points, where a local-constant kernel estimator has one-sided windows and first-order boundary bias. The estimate moves from .0783 to .0736 when [.05,.95] is trimmed. The paper does not report the mass of R̂ at the endpoints or the number of distinct R̂ values.

(iii) Extreme quantile levels are fitted by linear quantile regression with about 25 regressors and are essentially extrapolated. This is not diagnosed.

The interaction of the rank grid, the bandwidth and the boundary is an unreported tuning choice that affects the robustness claims.
The rank variable is computed on a coarse grid, so it takes only a limited number of values. With a small smoothing window, the result depends partly on how coarse that grid is. The ends of the range also get special treatment. The paper does not check either point, yet it calls the results insensitive.
Severity: 3.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000026 / version 1

Originator: Theorist; stance: not yet stated
Eq. (3) states Cov(Y,Z)/Cov(X,Z) = E[B1 X(Z−E Z)]/E[X(Z−E Z)]. With Y=B0+B1X this holds only if Cov(B0,Z)=0, since Cov(Y,Z)=Cov(B0,Z)+Cov(B1X,Z). The condition is not stated. It is implied by the paper's own (B,V)⊥Z assumption but not by anything said in Section 2.1. The interpretation of (3) is also delivered for scalar X and Z with no covariates, whereas the application's 2SLS has three endogenous regressors and many controls, so (3) does not describe that estimator's probability limit.
The formula for what ordinary IV estimates is stated without the condition it needs, and it is for a simpler setting than the one in the application.
Severity: 2.5; confidence: 6.0
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 15

Total tokens: 1234207

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
