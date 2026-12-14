# exp-12 review: COMPLETE

Run: 20261107_022604_1651bb1ce8
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

The paper credibly documents new, useful facts: U.S. downside and upside variance premia behave differently and carry distinct horizon-specific information for 22 countries' USD returns. As written, however, it does not support the claimed significance and universality of the gains from decomposition. The pooled standard errors are internally inconsistent and implausibly small. The AIC/BIC comparison appears unpenalized. The incremental-power test addresses the reverse question. The structural model's attribution of DVP to risk aversion and UVP to downside uncertainty, and the financial-versus-real transmission result, rest on unrestricted, weakly identified projections whose headline shares depend on classification. Empirical novelty is medium, methodological and theoretical novelty are low, and policy novelty is none; insight is medium. Most repairs are feasible with existing data. The structural half needs either restricted re-estimation or honest recasting as description. Verdict: resubmit.

## Rationale

All three reviewers' POST assessments succeeded and all recommend RESUBMIT. Repair scope was rated 2 by two reviewers and 3 by one. No issue was retracted. I000017 and I000027 were narrowed in POST and I000001 was revised in POST. Those latest versions were not themselves debated, but their content came from round-1 and round-2 arguments that peers did debate. Several of the sharpest checks rely on table values quoted in the ledger, because the manuscript supplied here is truncated before Section 4.2. One check also uses a pooled N that a reviewer estimated rather than one the paper states. I note these limits instead of treating the points as settled.

Strongest credible contribution. The empirical half is clear and checkable. It builds U.S. DVP and UVP from OTM option-implied semivariances and intraday realized semivariances. It compares seven physical-forecast specifications. It then documents that DVP is large, persistent and countercyclical, while UVP is small, transitory and spiky, with negative spikes that tend to coincide with large positive DVP spikes in crises. Across 22 countries' USD returns and 12 horizons, DVP shows a hump-shaped predictive profile peaking at 4–6 months and UVP is strongest at the shortest horizons. Every reviewer's best-case statement places the contribution here. The structural model is best read as a reduced-form, suggestive projection.

Soundness, reduced-form layer. Four concerns are well supported and largely undisputed.
(i) Pooled inference (I000001, I000023, the SE part of I000016). The panel is balanced and all countries share the same U.S. regressors, so pooled OLS equals the average of the country regressions. The ledger reports that Table 6 coefficients equal the Table 14 country means to four decimals. Pooled SEs should therefore not fall far below the country-level SEs. Instead, the same DVP h=1 coefficient carries SEs of 0.0720, 0.0463 and 0.0089 across Tables 6, 14 and 8. Table 8's implied t-statistics (about 1,300 for the term spread) exceed the OLS ceiling implied by R²≈1.65%, even under a generous N, which points to a computation or scaling error. The F tests rest on these SEs.
(ii) Table 5 model comparison (I000032, together with I000002, I000015 and I000024). In each cell the BIC–AIC gap is the same for the null and for M1, and AIC, BIC and adjusted R² tie exactly at h=12 for several countries. Both patterns suggest the extra parameter was not penalized. If so, '100% outperforms' is largely mechanical for nested models. No formal test of bD=bU and no out-of-sample evidence is reported. Reviewers agree that adjusted-R² gains at short horizons appear real, so the claim is overstated rather than absent. An undocumented likelihood convention cannot be ruled out; the authors can resolve this directly.
(iii) Incremental-power test (I000033). The only formal test of the 'additional to dividend yield and term spread' claim tests the reverse null.
(iv) Construction and robustness, which are supporting but material. The Q side partitions by terminal-return sign and the P side by intraday-return sign (I000004, I000014, I000022); the visible Eqs. (2)–(4) confirm this, and Eq. (3) prints a squared integral. Physical forecasts are fit and selected on the full sample (I000005, I000021); the visible text calls them the 'best in-sample forecast'. Table 1 BIC and adjusted-R² orderings and the Table 3 'Chosen' rows cannot be reconciled (I000031, I000036). The h=1 UVP result has no crisis or outlier check (I000003, I000026; moderate confidence after the units clarification), and month-end timing is undocumented (I000037; low confidence). Return units are unstated (I000038, I000039), and two reviewers initially misread magnitudes because of it.

Soundness, structural layer. Reviewers converge that the 'economic sources' and 'transmission' headlines are not identified as stated.
- Eq. (33) gives total VP only, labelled '≡ DVP + UVP'. The return-sign DVP/UVP split is never derived from the model.
- The GMM uses free loadings plus a z_t = u²_θ interaction that the model does not contain. The model's sign and cross-equation restrictions are neither imposed nor tested, and some constant loadings contradict the stated kernel-sign logic (I000006, I000012).
- qn is essentially constant, so it acts as an intercept, and its interaction with z_t proxies z_t itself. The VARC shares are of fitted variance, which correlates only 0.56 with empirical DVP, and they lie outside [0,100] (I000007, I000013, I000027, I000028).
- On Table 12's own figures, the risk-aversion states (qp+qn) carry about 81% of fitted UVP variance. The abstract's '41% vs only 7%' contrast and 'UVP driven by downside uncertainty' therefore depend on classification (I000035).
- In the horizon-by-horizon ERP-loading step, country coefficients are affine in two standardized characteristics. Only about seven combinations of 12–16 loadings are informative, and the reported fit covers only means and a free U.S. ERP level. The deletion attributions are therefore not unique, and the relative-change ratios are ill-conditioned (I000009, I000017, I000029, I000034). One reviewer withdrew an earlier parameter-counting objection in favour of this rank argument.
- The financial-versus-real transmission result rests on two time-invariant proxies for 22 countries with no inference (I000010, I000018, I000030).
- The BEX risk-aversion circularity concern (I000008, I000019) is conditional and low-to-moderate confidence, because the manuscript does not list q_t's inputs.

Novelty. Reviewers agree on empirical novelty MEDIUM: distinct international horizon profiles for DVP and UVP are new, but their strength is uncertain until inference is repaired. Methodological novelty is LOW (a HAR extension to semivariances and ad hoc GMM and deletion steps). Theoretical novelty is LOW (an explicitly reduced-form extension in which the DVP/UVP mapping is not derived). Policy novelty is NONE.

Insight. Reviewers agree on MEDIUM. Separating price-of-risk from amount-of-risk tails and contrasting persistent DVP with spiky UVP is illuminating. The structural narrative is partly post hoc.

Repair scope. Reviewers disagree, with two at level 2 and one at 3. The empirical repairs fit within current data. The structural half needs either restricted re-estimation with an identification analysis or an explicit recasting as descriptive projection. The second option keeps the work at the lower scope; the first edges toward new core evidence.

Verdict. The descriptive facts and the direction of the predictability patterns plausibly survive, but the paper's headline significance, model-comparison and attribution claims are not currently supported. That calls for major revision of the same paper, so RESUBMIT.

## Author letter

Dear authors,

Thank you for a clearly organized paper. The decomposition of the U.S. variance premium into downside and upside parts, the comparison of seven physical-semivariance forecasts, and the contrast between a persistent, countercyclical DVP and a transitory, spiky UVP are useful. The finding of distinct international horizon profiles (a DVP hump at 4–6 months and UVP strongest at one month) is the paper's most credible and novel contribution. The reviewers and I believe it can be established convincingly. In its current form, however, several headline claims are not supported by the reported evidence. We ask for a major revision.

Most pressing are inference and model comparison.
1. Because the panel is balanced and every country uses the same U.S. regressors, your pooled regression equals the average of the country regressions. Your Table 6 coefficients appear to equal the Table 14 country means. The same coefficient nevertheless carries very different standard errors across Tables 6, 14 and 8. The Table 8 standard errors imply t-statistics far larger than an R² near 1.65% permits. Please document the Newey–West lag, any clustering and the pooled N. Recompute with inference robust to common regressors and overlapping returns, for example Driscoll–Kraay, time clustering or a bootstrap.
2. In Table 5, the BIC–AIC gap appears identical for the null and the DVP/UVP model, and several h=12 cells tie exactly. This suggests the extra parameter was not penalized. Please state parameter counts, recompute, and add formal tests of bD=bU plus out-of-sample comparisons. We also suggest a benchmark that includes implied and realized variance separately, to show the gain comes from asymmetry rather than added flexibility.
3. The Table 8 F test addresses whether the controls add to DVP/UVP. Your claim requires a test of DVP/UVP against a controls-only model.

On construction and robustness:
- Discuss and, ideally, quantify the mismatch between the terminal-return-sign partition on the option side and the intraday-sign partition on the realized side.
- Estimate the physical forecasts recursively and show the results are robust across the Table 1 specifications.
- Reconcile the Table 1 BIC and adjusted-R² orderings and the Table 3 'Chosen' rows.
- Add crisis-exclusion, winsorization and skip-a-day checks for the h=1 UVP result.
- State the units of the dependent variable.

For the structural part, we ask that you either derive how DVP and UVP map to shock-specific model terms and impose the implied restrictions, or present the exercise openly as a descriptive projection. In either case:
- report variance shares relative to the empirical series;
- handle the near-constant qn and its interaction with z_t;
- group the risk-aversion states when contrasting the 41% and 7% figures, since on Table 12 they jointly account for about 81% of fitted UVP variance.

The horizon-by-horizon loading exercise appears under-identified given that country coefficients are affine in two characteristics. Please provide a rank analysis, country-level fit and uncertainty bands, and replace the ratio-based deletion statistic. Temper the transmission-channel claims unless you can provide inference for them.

Finally, please fix the equation, caption and source inconsistencies noted in the reports.

We look forward to a revised version.

## Revision path

1. Pooled inference: document the NW lag, clustering and pooled N. Recompute SEs with Driscoll–Kraay, time clustering or a bootstrap that respects common regressors and overlapping returns. Reconcile the Table 6, 8 and 14 SEs and re-run the F tests.
2. Model comparison: recompute Table 5 with stated parameter counts and correct penalties. Add Wald tests of bD=bU, per country and jointly. Add an out-of-sample evaluation and a two-regressor benchmark (implied and realized variance separately). Revise 'significantly outperforms for all countries and horizons' accordingly.
3. Incremental power: replace the M4-vs-M2 test with M4 against a controls-only model.
4. Construction and robustness:
   - Address the Q/P partition mismatch.
   - Use expanding-window physical forecasts.
   - Report predictability under the alternative Table 1 specifications.
   - Reconcile Tables 1, 2, 3 and 11.
   - Run crisis-exclusion, winsorization, sub-sample and skip-day checks for h=1 UVP.
   - State return and VP units, option-processing filters and the sample used at each step.
5. Structural attribution: derive the DVP/UVP mapping from the model and impose its sign and cross-equation restrictions, or recast the section as a descriptive projection.
   - Add a free intercept and treat qn and the qn×z_t term explicitly.
   - Report Cov(component, empirical)/Var(empirical) shares.
   - Correct the abstract's 41%/7% and 'downside-uncertainty' framing.
   - Correct GMM SEs for generated regressors and disclose the inputs to q_t.
6. ERP loadings and transmission: give a rank and identification analysis. Report country-by-country fit and a cross-sectional R², with bootstrap bands for the loadings and deletion effects. Use a deletion metric that is stable near zero. Test the Table 16 differences, justify the proxies, address USD versus local-currency pricing, and frame the transmission results as suggestive unless the tests support more.
7. Fix Eq. (3), the Figure 16 and Table 15 captions, the Table 9 labels, the credit-data source, and the text–table mismatches.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The reduced-form findings are interesting and the paper is well organized. The main empirical facts are DVP's countercyclical persistence, UVP's transitory negative spikes, and the horizon heterogeneity of predictive power. However, the econometric support for the stronger claims is uneven. Pooled inference appears to ignore cross-country dependence, and the model-comparison claim is stated without tests and is contradicted by ties in the tables. Predictive power of UVP is plausibly driven by a few extreme observations, and the measurement of DVP/UVP and the forecast model selection leave open questions. The structural attribution is the weakest part. The 'model-implied' VPs are ad hoc linear projections on estimated state variables, and the model's own restrictions are neither imposed nor tested. A very high J-test p-value and moment 'matches' within wide bootstrap bands provide little discipline. Variance shares are reported for fitted rather than actual variation and are overstated in the abstract. The jackknife and integration-channel results lack uncertainty quantification and use unstable relative-change statistics. These problems warrant substantial repair but do not invalidate the empirical core, so a resubmission is appropriate.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The tools are standard: HAR-type regressions for semivariances, predictive regressions, and a GMM projection of VP on estimated state variables. The extension of HAR to semivariances is modest. The GMM and 'jackknife deletion' exercises are ad hoc and do not constitute a new method. |
| empirical | MEDIUM | The paper provides new international predictability evidence for DVP and UVP across 22 countries, with distinct horizon profiles. It also supplies a new physical-semivariance forecasting comparison. The reported UVP mean sign differs from some earlier work. The advance is bounded because the evidence is in-sample and the inference is questionable. |
| theoretical | LOW | The model extends existing habit/gamma-shock frameworks with asymmetric tails in risk aversion and partial international integration. The extension is incremental. The mapping from shock-sign asymmetry to the return-sign DVP/UVP decomposition is not derived, and the estimated loadings are not tied to the model's restrictions. |
| policy | NONE | The paper makes no policy analysis or policy-relevant counterfactual. The only gestures toward policy relevance are statements about transmission of U.S. risk variables, which are not developed into implications. |

Insight: MEDIUM — The paper offers a coherent story about asymmetric hedging demand. DVP reflects tail-risk compensation tied to risk aversion, while UVP turns negative in crises. The paper links this to horizon profiles in predictability. The synthesis is useful, but the attribution rests on loose reduced-form mappings and the narrative is partly post hoc.
Repair scope: 2 — Inference must be redone with cross-sectionally robust methods. Model comparison tests, outlier-robustness and alternative-measure checks, and out-of-sample evidence are needed. The structural section needs reframing or restructuring: impose the model's restrictions, correct the 'variation explained' language, and add uncertainty to the transmission analysis. All of this is feasible with the existing data and the same basic paper.
Revision path: (1) Recompute pooled predictive-regression inference with standard errors robust to cross-country dependence and overlapping horizons, such as Driscoll-Kraay or time-clustered errors with bootstrap or wild-bootstrap checks for persistent regressors. Reconcile the very different SEs in Tables 6 and 8, and replace the F-test inference. (2) Add formal tests of bD=bU (Wald/joint across countries and horizons) and out-of-sample performance, and correct the 'all countries, all horizons' claim given the ties in Table 5. (3) Show that predictability survives alternative VP constructions (Martingale and other Table 1 specifications), real-time or expanding-window semivariance forecasts, and exclusion of or winsorizing for crisis spikes (e.g., 2008-09). Discuss the terminal-sign versus intraday-sign mismatch between the Q and P semivariances. (4) For the structural part, derive which model terms constitute DVP and UVP, impose or test the implied sign and zero restrictions, and report corrected variance shares as a fraction of actual DVP/UVP variance, not of fitted variance. Address collinearity, the near-constant qn, the fixed θp, and generated-regressor error. Clarify any dependence of the Bekaert-Engstrom-Xu risk-aversion series on option or VP data. (5) For international transmission, provide standard errors or bootstrap bands for the loading and deletion exercises, replace unstable relative-change metrics, and justify or temper the use of credit/GDP and trade/GDP as integration measures. (6) Fix the equation, caption and table inconsistencies noted.

### Theorist: OK

Verdict: RESUBMIT
The empirical documentation of asymmetric VP components and their differential international predictability is a worthwhile, mostly credible contribution. The structural part, which supplies the 'explain' half of the paper, does not support the strength of the claims. The model's closed-form implies sign restrictions and cross-equation links between DVP and UVP that are neither imposed nor satisfied. The GMM loadings are weakly identified because near-constant state variables act as free intercepts. The match to data relies on flexible, imprecisely targeted moments. Separately, the measurement of DVP/UVP mixes terminal-sign and intraday-sign objects, and pooled inference appears unreliable. These problems are repairable within the same paper by re-estimating with restrictions and recasting the claims, so I recommend resubmission rather than rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The work extends HAR-type forecasting to realized semivariances and uses an affine gamma-shock model with a GMM moment-matching exercise. These are incremental combinations of existing tools. The time-varying-loading GMM and the 'delete-one-channel' attribution are ad hoc rather than new econometric methodology. |
| empirical | MEDIUM | The paper documents international predictability of U.S. DVP and UVP across 22 countries and a short-horizon UVP predictive profile, which the authors describe as new. It also documents a wide comparison of physical semivariance forecasts. The novelty is real but bounded by the inference and measurement concerns raised below. |
| theoretical | LOW | The model extends Bekaert-Engstrom-Xu-type habit/risk-aversion dynamics with tail-specific risk-aversion shocks and a partial-integration structure. It is explicitly reduced-form. The mapping from shocks to DVP and UVP is not derived, and the estimation does not impose the model's cross-equation restrictions, so little distinct theoretical content is delivered. |
| policy | NONE | The paper makes no policy claims or implications beyond the risk-transmission narrative. |

Insight: MEDIUM — The idea that investors price left-tail and right-tail variance differently over the cycle is a clear organizing lens. It is linked to risk aversion (amount of price of risk) versus uncertainty (amount of risk) and to heterogeneous international exposure. However, the key explanations are partly verbal and post hoc. The negative-UVP story relies on call-buying pressure outside the model, and the 'negative ERP loading on downside uncertainty at short horizons' is a restatement of fitted signs rather than an independent insight.
Repair scope: 2 — The empirical backbone can stay. Needed are a consistent definition of the risk-neutral and physical semivariance objects, out-of-sample or robust construction, cross-sectionally robust inference, and proper tests against richer benchmarks. The structural section needs substantial rework within the same data. This means deriving or restricting DVP/UVP loadings from the model, imposing sign and cross-equation restrictions, and addressing the collinear state variables. Alternatively, the model claims must be recast as descriptive projections.
Revision path: (1) Reconcile the DVP/UVP definitions: use a physical semivariance conditioned on the same event (monthly terminal sign) as the option-implied component, or show robustness; correct Eq. (3); build physical expectations with rolling or out-of-sample estimation. (2) Add benchmarks that include implied and realized variance separately, to show that the gain comes from asymmetry rather than extra regressors; report formal tests for nested comparisons and correct the 'outperforms in all cases' claim. (3) Use inference robust to cross-country dependence (clustered/Driscoll-Kraay or wild bootstrap, Hodrick-type) and check outlier robustness; explain or fix the Table 8 standard errors. (4) For the model, derive how return-sign-based DVP/UVP map to shock-specific terms, impose the implied sign and cross-equation restrictions, include a free intercept, address the near-constant θp and qn, and report the identification and power of the J test. (5) Address the circularity of the risk-aversion index and the generated-regressor problem. (6) For the term-structure and integration claims, add uncertainty measures, use a normalization that is not near zero, and justify the link between credit/trade-to-GDP and the model's integration coefficients. Otherwise tone down the structural claims.

### Data_Scientist: OK

Verdict: RESUBMIT
The core facts about DVP and UVP, and the finding that splitting VP changes international return predictability, are potentially valuable and the project is well-structured. The evidence as presented is weakened, however, by several data and measurement problems. These include in-sample estimation and model selection of the physical expectations, a mismatch between the terminal-price partition used for implied variances and the intraday-sign partition used for realized semivariances, and unreliable pooled inference. The model-comparison claims are overstated, and the structural attribution rests on near-saturated fitting, latent state variables that are partly circular or degenerate, and undocumented sample and data-source choices. These issues put the strength of the empirical claims and especially the economic interpretation in doubt, but they are repairable without changing the paper's identity.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper extends HAR-type forecasting to realized semivariances and uses standard model-free implied semivariances. Its GMM and loading-matching procedures are tailored applications of existing affine and gamma-shock tools. The innovations are modest. |
| empirical | MEDIUM | The paper documents the international predictability of DVP and UVP across 22 countries and horizons, a new cut relative to the cited domestic work. It also reports a distinct short-horizon UVP pattern. The value is bounded by in-sample construction and inference problems. |
| theoretical | MEDIUM | The model adds asymmetric gamma shocks to risk aversion and uncertainty and a partial-integration structure, and delivers closed-form DVP/UVP. It builds closely on cited prior frameworks and is explicitly reduced-form. The attribution of economic sources depends on flexible, freely estimated loadings. |
| policy | LOW | The paper has no explicit policy analysis. The only policy-adjacent content is the transmission of US risk variables via financial versus real integration, and that rests on weak cross-country inference. |

Insight: MEDIUM — The up/down split gives a useful lens on asymmetric hedging demands. The link between negative UVP spikes, crisis episodes and downside uncertainty is intuitive and tied to specific episodes. The structural attribution, however, is largely narrative and depends on flexible fitted loadings, so the illumination is bounded.
Repair scope: 2 — Repairs are substantial but feasible within the existing data and model: out-of-sample or recursive estimation of the physical expectations, harmonized Q/P partitions, correct dependent-data inference, robustness checks, and re-examination of the structural-identification claims. The paper stays essentially the same.
Revision path: (1) Re-estimate the physical semivariance forecasts recursively or with an expanding window and report out-of-sample predictive performance of DVP/UVP versus VP. (2) Reconcile the Q and P partitions in Eq. (2)–(4), or show that the results are invariant to the definition. (3) Recompute pooled standard errors and F tests with cross-sectional and overlap-robust methods (clustered by month, or bootstrap) and explain the Table 8 vs Table 6 discrepancy. (4) Replace 'significantly outperforms' with formal tests against nested and alternative two-predictor benchmarks, and correct the Table 7 vs Table 5 R² statements. (5) Add outlier and influence robustness, and controls for lagged returns and realized variance. (6) Document the option data processing, sample alignment across steps, and the BIC sample bases. (7) Address the circularity and degeneracy of the risk-aversion states (qn nearly constant, θp fixed). Report standard errors and a sensitivity analysis for the GMM attribution and the loading-matching exercise. Provide inference and fix the data-source and caption inconsistencies for the integration-channel results.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The reduced-form core remains credible in direction: DVP and UVP behave differently, and their predictive profiles differ across horizons and countries. Several quantitative supports for the headline claims are, however, demonstrably unreliable from the printed tables. (a) The pooled Table 8 SEs imply t-statistics (about 1,300 for tsprd) that exceed what any OLS regression with this R² and sample size can deliver. The same coefficient has different SEs in different tables. (b) The AIC/BIC differences in Table 5 show the same BIC-AIC gap for the null and the larger model, implying the extra parameter is not penalized. This undermines the '100% outperforms' claim, a result the paper calls core. (c) The only formal incremental-power test is mis-targeted. (d) The structural half is a flexibly parameterized projection. The model's own restrictions are neither imposed nor tested, and the variance-share headlines are shares of fitted variance. The loading-fit exercise is under-identified, with at most about seven effective numbers per horizon against 12-16 parameters, so the deletion attributions and the integration-channel conclusions are not credible without major rework. These problems are repairable with the existing data and design, and the central empirical contribution may survive, so a resubmission is appropriate rather than rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper applies standard tools: HAR-type forecasts extended to realized semivariances, pooled and country-level predictive regressions, and a GMM projection of VP components on filtered gamma-shock states. The 'delete-one-channel' attribution is ad hoc. The debate also showed that it is weakly identified, since country coefficients are affine in two characteristics. This adds little methodological novelty. |
| empirical | MEDIUM | Documenting that U.S. DVP and UVP have distinct time-series behaviour and distinct international predictability profiles is new, and the 22-country, 12-horizon coverage is useful. The advance is bounded because the inference is unreliable and the model-comparison evidence is mechanically flattering. The table-level SE and AIC/BIC anomalies are visible in the printed numbers. |
| theoretical | LOW | The model adds tail-specific gamma shocks to risk aversion and a partial-integration structure on top of existing frameworks. It is explicitly reduced-form. Eq. (33) gives total VP only, the DVP/UVP mapping is not derived, and the estimated loadings are neither restricted by nor tested against the model. |
| policy | NONE | No policy analysis or counterfactual is offered. The integration-channel discussion is an interpretation of coefficient patterns, with no developed implications. |

Insight: MEDIUM — Splitting the premium into tails and linking negative UVP spikes to crisis episodes and DVP to risk aversion is a clear organizing idea. The horizon-profile story is intuitive. The explanatory step is weaker than presented. The paper's own Table 12 gives qn about 74% of UVP variance, so the 'risk aversion drives DVP, uncertainty drives UVP' contrast depends on classification. Several of the attributions are by-products of weakly identified fits.
Repair scope: 2 — Repairs are substantial but feasible within the existing data. They include rebuilding the pooled inference, reconciling or recomputing the SEs in Tables 6, 8 and 14, and recomputing Table 5 with correct complexity penalties and formal nested tests. They also include a correctly targeted incremental-power test, outlier/crisis robustness, and a restated or re-identified structural section with uncertainty bands. The reduced-form facts will probably survive in some form, so this is the same paper after heavy revision.
Revision path: (1) Document and recompute all pooled standard errors. State the Newey-West lag, the clustering and the pooled N. Use time-clustered, Driscoll-Kraay or bootstrap inference. Recognize that pooled OLS with identical regressors is a regression of the average return, and reconcile the SEs in Tables 6, 8 and 14. Re-run the F tests and cross-check coefficient t-statistics against the R²-implied ceiling. (2) Recompute Table 5 with the correct parameter counts. Report adjusted R² cell by cell and add formal tests of bD=bU (Wald, jointly across countries and horizons), with out-of-sample evidence. Soften 'significantly outperforms for all countries and horizons'. (3) Replace the Table 8 M4-vs-M2 test with M4 versus a controls-only model. (4) Show robustness of DVP/UVP predictability to crisis months, winsorizing, alternative physical-forecast specifications and expanding-window estimation. Add a skip-day check at h=1. State the units of the dependent variable. (5) For the structural part, derive how DVP and UVP map to model terms. Report variance shares relative to empirical DVP/UVP, using Cov(component, empirical)/Var(empirical). Treat qn, which is nearly constant, and the qn×z_t interaction explicitly. Drop or justify the 'only 7%' risk-aversion claim given qn's large share. (6) For the loading-fit exercise, show the rank and identification structure. Report country-level residuals, a cross-sectional R² and bootstrap bands for the loadings and deletion effects. Replace the relative-change statistic with one that is stable near zero. Test the integration-channel differences. (7) Fix the Table 3 'Chosen' rows, Table 1 BIC comparability, Eq. (3), captions and source inconsistencies.

### Theorist: OK

Verdict: RESUBMIT
The reduced-form contribution is real and potentially useful. DVP and UVP behave differently, and their predictive horizon profiles differ across 22 countries. The debate has weakened the support for most stronger claims. The pooled SE pattern is internally inconsistent. The identity that pooled OLS equals the average of country OLS, together with the t-statistic ceiling, suggests a computation or scaling problem rather than only ignored dependence. The Table 5 AIC/BIC gaps appear to charge both models the same complexity, so the '100% outperform' claim is unreliable. The formal test in Table 8 addresses the reverse question. On the structural side, the model never derives DVP and UVP. The fitted loadings do not respect the model's sign logic. The qn state is essentially constant and acts as an intercept, and its interaction proxies for z_t. The fitted-variance shares are unstable, and the abstract's 41% versus 7% contrast hides about 81% of UVP variance assigned to the two risk-aversion states. The horizon-by-horizon fit carries almost no evidence, because model-implied country coefficients are affine in two characteristics and only means and the U.S. ERP are reported. These problems are repairable within the same paper, though the structural half needs new restricted estimation and identification work. That points to resubmission, not rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The methods are standard: HAR-type regressions extended to semivariances, predictive regressions, a GMM projection onto filtered states, and a delete-one-state exercise. The HAR extension is modest. The GMM and 'jackknife' steps are ad hoc and, per the debate, weakly identified. They are not a new method. |
| empirical | MEDIUM | The paper documents distinct DVP and UVP horizon profiles for USD returns in 22 countries: a hump-shaped DVP pattern peaking around 4–6 months and a UVP pattern peaking at h=1. It also compares seven physical-semivariance forecast specifications. These are new facts. The debate leaves the pooled standard errors, the Table 5 model-comparison criteria, the UVP outlier sensitivity and the dating conventions unresolved, so the advance is bounded and its strength is uncertain. |
| theoretical | LOW | The model adds tail-specific gamma shocks to risk aversion and partial integration to an existing affine habit framework. It is explicitly reduced form. Eq. (33) gives only total VP, with no derivation of the return-sign DVP/UVP split. The estimation does not impose the model's sign or cross-equation restrictions. The paper therefore delivers little model-specific theory beyond its framing. |
| policy | NONE | The paper has no policy analysis or counterfactual. The transmission discussion is interpretive and statistically unquantified. |

Insight: MEDIUM — The paper offers a useful lens: left- and right-tail variance risk are priced differently over the cycle, which separates risk aversion (the price of risk) from uncertainty (the amount of risk). The empirical contrast between a persistent DVP and a transitory, spiky UVP, and the horizon profiles, are genuinely illuminating. The debate shows the structural attributions are weakly identified: UVP's risk-aversion states carry about 81% of fitted variance against the advertised 7%, the qn×z interaction proxies for z, and the loading fit is uninformative. Illumination therefore comes mainly from the reduced-form facts, and the economic narrative is partly post hoc.
Repair scope: 3 — The empirical half needs substantial work within the existing data: recomputed cross-sectionally robust pooled inference, a reconciliation of the Table 6/8/14 standard errors, correctly penalized and formally tested model comparisons, outlier and out-of-sample checks, and documentation. The structural half needs new core work: deriving the DVP/UVP mapping from the model, imposing its sign and cross-equation restrictions, and re-estimating with identified loadings and uncertainty bands. The rank-deficiency and near-constant-state problems mean the current attribution and transmission results cannot be patched by rewording. The paper's identity is preserved, but the required evidence is new.
Revision path: (1) Document and recompute the pooled predictive-regression inference. Use time-clustered, Driscoll-Kraay or bootstrap inference that respects overlapping returns and common regressors. Explain why the SE on the same coefficient is 0.0720, 0.0463 and 0.0089 in Tables 6, 14 and 8, and why Table 8 implies t-statistics far above the iid ceiling. State the units of the dependent variable. (2) Rebuild Table 5 with explicitly stated parameter counts and correct AIC/BIC penalties, plus formal Wald tests of bD=bU under HAC. Add richer benchmarks (implied and realized variance separately) and an out-of-sample evaluation. Replace the Table 8 F test with a test of the claim, M4 against a controls-only model. (3) Test UVP for crisis and outlier dependence and for month-end timing alignment. Reconcile the Q-side terminal-sign and P-side intraday-sign partitions or show invariance. Fix the Table 1 and Table 3 inconsistencies and the full-sample forecast selection. (4) For the structural part, derive how DVP and UVP map to shock-specific terms. Impose the implied sign and zero restrictions, or openly recast the exercise as a descriptive projection. Add free intercepts, address the near-constant qn and its interaction with z_t, and the filtered θp. Report variance shares relative to empirical DVP/UVP and group states by type (risk aversion versus uncertainty). Correct the abstract's '7%' contrast. (5) For ERP loadings and integration channels, report a rank and identification analysis. Report cross-country fit (country-level residuals, cross-sectional R²) and bands for v and the deletion statistics. Replace the ill-conditioned relative-change ratios. Justify the mapping from credit/GDP and trade/GDP to the α's, and address local-currency versus USD returns. (6) Resolve the remaining caption, label and source errors.

### Data_Scientist: OK

Verdict: RESUBMIT
The empirical core is a plausible and potentially useful set of facts: DVP and UVP behave differently, and the country-level horizon profiles differ. However, several data-construction and inference problems are verifiable from the paper's own tables. The pooled standard errors cannot all be right (Table 6, Table 8 and Table 14 disagree, and Table 8's implied t-statistics exceed any ceiling consistent with its R²). The AIC/BIC comparison in Table 5 appears not to penalize the extra parameter. Table 1's BIC and adjusted R² orderings and the Table 3 'Chosen' rows are internally irreconcilable. Return units, option processing and sample alignment are undocumented. The structural half rests on shares of fitted rather than actual variance, near-constant states, offsetting loadings, and a horizon-by-horizon fit that is weakly identified and reports only means. These damage the strength of the pooled significance and model-comparison claims and the whole 'economic sources' and 'transmission' layer, but not the existence of the country-level patterns. The needed repairs are substantial yet stay within the existing data and the same paper, so resubmission rather than rejection is appropriate.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The tools are standard: HAR-type regressions extended to semivariances, predictive regressions, moment-matching GMM on filtered state variables, and a delete-one attribution exercise. The semivariance HAR extension is a modest ingredient. The GMM and deletion steps are ad hoc applications whose identification is questionable (the loadings enter the data through only a few combinations). |
| empirical | MEDIUM | The paper documents the international predictability of U.S. downside and upside variance premia across 22 countries and 12 horizons. It reports distinct horizon profiles (a DVP hump, UVP strongest at h=1) and compares seven physical semivariance forecasts. The country-level profiles are new descriptive facts. The pooled inference, construction choices and in-sample design limit how much of this can be relied on. |
| theoretical | LOW | The model adds asymmetric gamma shocks in risk aversion and uncertainty and a partial-integration structure on top of existing habit and gamma-shock frameworks. It is explicitly reduced-form. The model-implied variance premium is derived only in total, and the DVP/UVP mapping is not derived. The estimation does not impose the model's restrictions. |
| policy | NONE | No policy analysis or counterfactual is offered. The transmission-channel remarks are interpretive and rest on a 22-country cross-section of two proxies. |

Insight: MEDIUM — Splitting VP into downside and upside parts and linking co-occurring DVP spikes and UVP drops to crisis episodes is a useful lens on asymmetric hedging demand. The short-horizon-UVP versus mid-horizon-DVP contrast is a clear, checkable organizing fact. The structural attribution is much less illuminating. The shares are of the fitted series, are unstable, and are driven by near-constant states and offsetting loadings. The UVP story leans on a verbal call-buying-pressure argument that sits outside the model.
Repair scope: 2 — The reduced-form core can stay. It needs recomputed pooled inference (the Table 6 and Table 8 standard errors are mutually inconsistent), a penalized or formal nested-model comparison, outlier and timing robustness, out-of-sample or recursive physical expectations, and documentation of data construction and units. The structural half needs reframing or substantial re-estimation: variance shares relative to empirical series, an identification analysis for the ERP loadings, and uncertainty bands. All of this is feasible with existing data and a similar paper.
Revision path: (1) Document and recompute all pooled standard errors. State the Newey-West lag, the clustering and the pooled N. Note that pooled OLS with identical regressors equals the average of country regressions, so use time-clustered, Driscoll-Kraay or bootstrap inference. Reconcile the Table 6, Table 8 and Table 14 standard errors: the Table 8 t-statistics (about 1,300 for tsprd) exceed any bound implied by a 1.65% R². (2) Rebuild Table 5 with penalized criteria using stated parameter counts and an explicit likelihood convention. Report formal Wald/F tests of bD=bU and a test of DVP/UVP against a controls-only benchmark (the Table 8 F test addresses the reverse question). Add out-of-sample comparisons and benchmarks that include implied and realized variance separately. (3) Re-estimate the physical semivariance forecasts recursively and show the predictability results are robust to the choice among the Table 1 specifications. Reconcile the Table 1 BIC and adjusted R² orderings, the Table 3 'Chosen' rows, and the Table 2 and Table 11 means. (4) Run outlier, crisis-exclusion and sub-sample checks, plus a skip-a-day or lagged-predictor check for h=1, to establish that the UVP result is not driven by a few months or by timing asynchrony. (5) State the units of the dependent variable and of VP. Describe the option-data filters, strike truncation, interpolation, sample alignment and the GMM sample. (6) Restate the structural results. Report variance shares relative to the empirical DVP/UVP (Cov(component, empirical series)/Var), not the fitted series. Group the two risk-aversion states when contrasting the 41% and 7% figures. Address collinearity, the near-constant qn and its interaction with z_t, and the generated-regressor problem. Provide a rank and identification analysis of the horizon-by-horizon loadings. Show country-by-country fit, not only means. Use well-conditioned deletion metrics with bootstrap bands. Temper the transmission-channel claims or provide inference for the Table 16 differences. (7) Fix the caption, label and equation inconsistencies (Eq. 3 squared integral, the Figure 16 channel swap, the credit-data source).

## Current issue record

### I000001 / version 2

Originator: Econometrician; stance: MAINTAIN
Pooled inference in Tables 6, 8 and 14 is internally inconsistent and not credible. (i) All countries share the same U.S. regressors and the model has a common intercept and slope, so pooled OLS equals the average of the 22 country OLS estimates. The manuscript's own tables agree: Table 6 coefficients equal Table 14 'Mean of b' at every horizon (e.g. -0.1055 and 1.7893 at h=1). Pooling is therefore a regression of the average return on one set of predictors, with effective T about 324. Cross-sectional dependence and overlapping returns should make SEs at least as large as country-level SEs (Table 7: about 0.3-0.5 for DVP and 0.7-1.3 for UVP at h=1), not smaller. (ii) The same DVP h=1 coefficient has SE 0.0720 (Table 6), 0.0463 (Table 14) and 0.0089 (Table 8, which adds regressors but only raises R² from about 0.9% to 1.65%). U.S.-only SEs in Table 13 are 0.194 (DVP) and 0.712 (UVP). A tenfold SE drop cannot be explained by the small R² gain. (iii) For OLS, t² ≤ R²/(1-R²)·(N-k). With R²≈1.65% and N≈7,100 (the N is my estimate, not stated), |t| should not exceed about 11. Table 8 reports tsprd -4.18 with SE 0.0032 (t≈1,300) and DY 66.65 with SE 0.854 (t≈78). Overlap-robust SEs would have to be about 100 times smaller than iid SEs, which is not plausible. So there is a computation or scaling error, or an undocumented procedure, not merely ignored dependence. (iv) The F statistics of 56-333 with p=0% rest on these SEs. (v) The NW lag, the clustering and the pooled N are not documented, and small-sample bias for persistent regressors with overlapping returns is not addressed.
The pooled regressions effectively reduce to one series, since all countries use the same U.S. predictors. The reported standard errors are tiny, differ across tables for the same coefficient, and imply test statistics that are mathematically impossible for the reported fit. The pooled significance and the F tests cannot be trusted until the calculation is documented and redone.
Severity: 7.0; confidence: 8.5
Late: True; later valid response opportunities: 0

### I000002 / version 1

Originator: Econometrician; stance: MAINTAIN
The central claim that decomposing VP 'significantly' improves predictability 'for all countries and all horizons' is backed only by AIC/BIC/adjusted-R² comparisons in Table 5 and has no formal test of H0: bD=bU, either per country or jointly. The table also contradicts the 100% claim: several comparisons are exact ties (e.g., Canada, France and U.S. at h=12 have identical AIC values and identical adjusted R², such as 3.59% vs 3.59% for Canada), yet the 'outperforms' rows report 100%. Many differences at h=3 to 12 are tiny (a fraction of an AIC point), and all comparisons are in-sample. There is no out-of-sample evidence.
The paper says splitting the premium always improves forecasts, but it never runs a proper test, and the tables show some exact ties and many trivial improvements. The evidence is also only in-sample.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
The UVP predictability result, notably its h=1 peak and 'decreasing' pattern, may be driven by a handful of crisis months. UVP is extremely non-normal, with a minimum of -40.84 (about 13 SDs), skewness around -4.8 and kurtosis around 50 (Table 11), and its negative spikes coincide with DVP spikes (Lehman, Greece). Foreign dollar returns at h=1 then reflect crisis rebounds. No outlier-robust estimation, winsorization, crisis-sample exclusion, or sub-sample stability analysis is reported. The Table 3 correlation between DVP and UVP across models is also fragile, ranging from -0.03 to 0.41 depending on specification.
A few extreme crisis months could be producing the short-horizon forecasting power of the upside premium. The paper does not check whether the result survives removing them.
Severity: 5.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
The Q-side downside/upside variances are defined by the sign of the terminal one-month return (put-implied vs call-implied pricing relative to S_t, Eq. 2-3), while the P-side expectations use realized semivariances based on the sign of intraday (5/15-min) returns (Eq. 4). These are different objects: the monthly-return-conditional second moment is not the sum of squared negative intraday returns. DVP and UVP therefore embed a systematic definitional wedge in each tail (the sum is comparable but the split is not), which can affect the sign and size of average UVP and the interpretation of 'downside/upside variance risk.' The paper does not discuss this or quantify it. Eq. (3) as printed also has the integral squared, which is dimensionally inconsistent with the Andersen-Bondarenko formulas.
The market-implied part and the realized part are split by different rules (month-end gain/loss versus each tiny intraday move). So the 'downside' and 'upside' premiums may partly reflect an accounting mismatch, not just investor attitudes toward each tail.
Severity: 4.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The physical semivariance forecasts are estimated in-sample over the full sample (Eq. 5, Table 1), and the 'chosen' specifications differ for DVP (column 7) and UVP (column 6), selected via adjusted R² and BIC on the same data later used for return predictability. Return-predictability results are not reported for the alternative VP measures (e.g., the Martingale or HAR columns), so it is unknown whether the DVP/UVP patterns depend on a data-mined forecast specification. Table 1 BICs are also not comparable across columns (about 106,000 to 108,000 for columns 1-2 versus about 70,000 for columns 3-7), indicating different samples. The selected UVP model has insignificant individual predictors and a lower adjusted R² than column (5), and the average UVP is only borderline significant and sensitive to the specification (10% for columns 1 and 4).
The premium measures are built with forecasting models chosen and fit on the full dataset, and the predictability tests use only the chosen version. It is not shown that the conclusions hold if a different reasonable forecasting model were used.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The structural 'identification' of economic sources is a reduced-form projection that is not disciplined by the model. The model-implied VP (Eq. 33) has loadings fixed by structural parameters. Instead, Eqs. 35-38 let each of DVP and UVP load freely, with constants plus a z_t=u²_θ interaction, on four estimated state variables, giving 16 free parameters. The z_t dependence is not derived from the model. The model's own mapping implies specific sign and zero restrictions, since UVP should be associated with upside-shock states (cp, qn) and DVP with downside states (cn, qp). The estimated UVP loads mainly on θn, the downside uncertainty state, which the model assigns to DVP, and this is rationalized by an ad hoc option-buying-pressure story. The paper also never derives how the shock-sign split in Eq. 33 corresponds to the return-sign split used to measure DVP/UVP. Moment 'matches' are judged by whether the model value lies in a 90% band, with very wide bootstrap SEs (skewness SE 4.1, kurtosis SE 43.9). Hansen's J=53.4 (p=0.965) with 90 moments and 16 parameters suggests low power or heavy overfitting rather than strong validation. The correlations with data are 0.56 (DVP) and weak for UVP.
The 'model' effectively runs a flexible regression of each premium on four constructed series and then calls the fit validation. The model's own predictions about which shocks drive which premium are not tested, and the UVP result actually runs against them.
Severity: 7.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000007 / version 2

Originator: Econometrician; stance: MAINTAIN
The headline attribution numbers misdescribe what the variance shares measure. The abstract and introduction say risk aversion 'explains around 41% of the total variation in DVP' and only 7% for UVP. The VARC shares in Table 12 sum to 100% within each series, so they are shares of the fitted (model-implied) variance, not of the variance of the empirical DVP or UVP. The model-implied series correlates only 0.56 with the empirical DVP (and the UVP match is admitted to be weak), so the share of actual DVP variation attributable to qp is materially below 41% and cannot be read off Table 12. The decomposition also shows signs of severe collinearity: UVP shares of 106.16% (θn time-varying), -81.10% (θp) and 73.98% (qn) with huge offsetting loadings, and DVP shares including -14.56% and -0.89%. The state variables are generated regressors with no adjustment for filter estimation error. The risk-aversion tail state qn is nearly degenerate (ρ=0.9999, insignificant shock parameters, range about 605-625 in Figure 12).
The '41% of the variation' claim measures a share of the model's fitted series, which only partly tracks the real series. The decomposition also swings between large positive and negative contributions, so the ranking of drivers is unreliable.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
The risk-aversion state variable q_t is taken from Bekaert, Engstrom and Xu (2017), where it is estimated from a wide set of asset and risk variables. The manuscript itself says that this risk aversion 'explains almost 90% of U.S. VP.' If option-implied or VP-related variables enter the estimation of q_t, the finding that the risk-aversion tail variable qp 'explains' DVP is partly mechanical. The paper does not state which variables enter q_t or address this potential circularity. It also does not show that qp/qn are separately identified from the gamma-shock structure imposed on a single estimated series.
The risk-aversion series used to 'explain' the variance premium was itself built from market data that probably include volatility-related information. The link between risk aversion and DVP may therefore be partly built in.
Severity: 5.5; confidence: 4.0
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: Econometrician; stance: MAINTAIN
The horizon-by-horizon ERP-loading exercise (Tables 13-15) provides little evidential discipline and no quantified uncertainty. (i) The reported fit in Tables 13-14 concerns the U.S. ERP, which is a free level matched to four decimals (for example 9.3108 against 9.3108), and the cross-country means of b_D and b_U. With standardized characteristics, the means are pinned by the intercept loadings, so these matches carry little information. The cross-country dispersion that identifies the x_i loadings is never compared with data. (ii) Loadings are refit separately at every horizon, with no cross-horizon discipline. (iii) The jackknife statistic is a relative change in a coefficient, and it explodes when the baseline is near zero or negative, as with the h=1 DVP coefficient and UVP at h=9-12. Table 15 Panel B1 shows 27.82, 133.37 and −152.91, and Panel C1 shows 72.20. Averaging such ratios across horizons is not meaningful, and 'more negative means more important' fails with negative denominators. (iv) No standard errors, bootstrap bands or sensitivity to alternative minimizers accompany the loadings, the deletion changes or the Table 16 differences. The conclusions about which state variable drives the DVP hump or UVP decay, and about the sign of the uncertainty loading at short horizons, rest on this procedure.
The fit reported for the 'explain the forecasting pattern' step mostly shows that averages and one U.S. number can be matched, which is easy. The 'which driver matters most' ratios blow up when the base number is near zero, and no uncertainty bands are given.
Severity: 6.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000010 / version 1

Originator: Econometrician; stance: MAINTAIN
The conclusion that DVP transmits through financial integration and UVP through real integration rests on loadings varying with only two standardized, time-invariant country characteristics (credit-to-GDP and trade-to-GDP) across 22 countries. Neither variable measures exposure to the U.S., since credit/GDP indicates domestic financial development and trade/GDP total openness. Differences in Table 16 are small and unquantified (e.g., 1.29 vs 0.71 for UVP; 9.66 vs 1.94 for DVP) and are produced by the same deletion statistic. Many individual country predictive coefficients are statistically insignificant, so cross-country variation is largely noise. The two-characteristic design does not separate financial from real channels from other country attributes. The 'transmission mechanism' claims in the abstract should be tempered.
The integration result compares just 22 countries using two rough indicators that are not really measures of links to the U.S. economy, with no uncertainty bands. It can only be suggestive.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Econometrician; stance: MAINTAIN
Several reporting inconsistencies hinder verification. In Figure 16, the caption assigns the financial channel to the trade-to-GDP ratio and the real channel to credit-to-GDP, the reverse of the text. The Table 15 caption describes panels B and C with countries calibrated to the U.S. levels, whereas the table body uses ±1 SD. The Table 7 note describes 'panel-data Newey-West' errors for a country-level model. In Table 9 the second 'δθp' should be δθn. The text reports 159.573 for a Table 12 coefficient that is shown as 159.673. Table 13's caption gives the credit data source as DataStream, but the text says World Bank. Eq. (3) as printed squares the integral.
There are a number of labelling and numbering mistakes that make the results harder to check and should be fixed.
Severity: 2.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: Theorist; stance: MAINTAIN
The model never derives the empirical DVP/UVP objects. Equation (33) gives only total VP, a sum over shocks of loading² × shape × [(1−m)^−2 − 1], and then labels it '≡ DVP + UVP'. The empirical DVP/UVP in Eq. (2) condition on the sign of the monthly return, while the model terms are indexed by shocks, so the mapping is unspecified. The GMM (35)-(36) then ignores the model's cross-equation and sign restrictions. It allows free, separate loadings w^D and w^U on all four state variables, plus loadings that are linear in z_t = u_θ², which is not in the model, where loadings are constants. The model implies that the sign of each term is the sign of the kernel loading m_j, independent of the state. The estimates violate this. The constant DVP loading on qn is +0.168, although the text says the qn shock has a negative kernel loading. The constant UVP loading on qp is −0.037, although the text says the qp shock has a positive kernel loading. The summed loading on qn is positive. UVP loads massively negatively on θn (the downside-uncertainty shape), whose shock has a positive kernel loading and should add positive VP. The negative-UVP story is rationalized with an outside, verbal call-buying-pressure argument. The structural claim that the model 'identifies the economic sources' of DVP and UVP is therefore a statistical projection onto four regressors, not a test of the model.
The model is used to explain DVP and UVP, but it was never actually set up to produce those two separate objects. The fitted loadings partly contradict the model's own sign rules, so the 'economic sources' story is a regression story, not a model result.
Severity: 7.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000013 / version 2

Originator: Theorist; stance: MAINTAIN
The GMM loadings are weakly identified, and the fit evidence has little power. (i) Eqs. (35)–(36) have no free intercept. qn is essentially constant (about 605–625, ρ≈0.9999, insignificant shock parameters), so w_{qn,0}·qn_t acts as a free intercept. The DVP constant loading of +0.168 on qn implies a contribution of about +103 against a mean DVP of 13.65. This offset, and the sign of the qn loading, carry no economic content. The interaction w_{qn,1}·qn_t·z_t is approximately (w_{qn,1}×612)·z_t. It is a loading on u²_θ itself, not on a model state variable. (θp has a fixed mean of 500 and ρ=0.998, and is a near-unit-root rather than constant series. It is also a poorly identified source.) (ii) The VARC shares lie outside [0,100] and are unstable (106.16%, −81.10%, 73.98%). The SEs on constants (0.003–0.004) look small for persistent regressors. (iii) The model matches 10 unconditional moments with 16 free parameters, with wide bootstrap SEs (kurtosis 50.3, SE 43.9). The model-implied DVP has a correlation of 0.56 with the data (R²≈0.31), the UVP match is admitted to be weak, and Hansen's J (53.4 on 74 df, p=0.965) is unusually low, which points to low power or overfitting. (iv) The '41% of the variation in DVP' is a share of model-implied variance, not of total DVP variance.
One of the four explanatory variables (qn) barely moves, so it works like a constant. Its interaction with the shock variable stands in for that shock variable itself. The fitted weights then offset each other wildly. The fit test is too forgiving to show that the model explains DVP and UVP. The '41%' is a share of what the model explains, not of DVP overall.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000014 / version 1

Originator: Theorist; stance: MAINTAIN
The DVP/UVP construction subtracts non-matching objects. Eq. (2) and Section 1 define the components by the sign of the one-month return (terminal price below or above the current price). The risk-neutral side follows that logic using puts and calls. The physical side uses realized semivariances (Eq. 4) that sum squared intraday 5/15-minute returns by their own sign, which is path-based and not conditioned on the terminal monthly return. The two sides measure different payoffs. This can mechanically produce part of the DVP/UVP asymmetry in means (13.6 vs 0.6; implied downside share 68.7% against roughly 50/50 realized semivariances) and the spiking pattern. The sign of average UVP also depends on the specification: the martingale version reaches −138 and the literature finds negative means. In addition, Eq. (3) as printed squares the integral, which is dimensionally inconsistent with a variance, so the implementation needs verification. The physical expectation is an in-sample fit with full-sample coefficients. The chosen DVP specification (7) has a lower adjusted R² (0.38) than spec (5) (0.45) and an insignificant negative coefficient on ivD (−0.43). Specifications are compared by BIC across columns with different sample sizes (≈107,979 vs ≈70,000). These choices affect DVP/UVP levels and signs, and so the interpretation of DVP and UVP as 'compensation for downside/upside variance risk'.
The option-based side of DVP/UVP splits outcomes by whether the month ends up or down, but the realized side splits tiny intraday moves by their own sign. Subtracting them compares two different things, which could create some of the DVP/UVP differences. The forecast model for the realized side was also picked and fitted using the full sample.
Severity: 6.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Theorist; stance: MAINTAIN
The headline claim that 'decomposing VP into DVP and UVP significantly improves predictability' is not isolated from the effect of adding a second free regressor. The comparison is of a one-parameter null against its unrestricted nested counterpart, using in-sample AIC/BIC/adjusted R² with overlapping h-month returns and no formal tests. The paper's own tables contradict 'outperforms for all countries and all horizons': several entries are identical, such as Canada, France, U.K. and U.S. at h=12 (AIC 2790.50 vs 2790.50, etc.) and Hong Kong BIC at h=3, and the adjusted R² is unchanged for several (Canada h=12 3.59%/3.59%, U.S. h=12 1.12%/1.12%). Many gains at h≥6 are only a few tenths of an AIC point. There is no benchmark that allows total VP plus implied variance, or implied plus realized variance, as separate regressors. Without it, the gain cannot be attributed to 'asymmetry in equity risk premiums', since DVP and UVP combine implied and fitted-realized semivariances that carry information in their own right. The gain at h=1 (e.g., Ireland R² from 0.07% to 2.53%) arises from UVP alone and is the result most exposed to outliers (see the next issue).
Adding a second predictor almost always fits better in sample. The paper does not show that the improvement comes from the up/down split rather than from simply having more information or parameters, and some of its own tables show no improvement.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000016 / version 2

Originator: Theorist; stance: MAINTAIN
Pooled inference looks unreliable, and the UVP short-horizon result is untested for outlier sensitivity. All 22 USD equity returns share one set of U.S. regressors, so pooled OLS equals the average of the country regressions, i.e. a regression of the average return on the predictors. Pooled SEs should therefore not be an order of magnitude below country-level SEs. Yet Table 8's SEs are far smaller: DVP at h=1 is 0.0089, versus 0.0720 in Table 6 (a model with fewer regressors) and 0.0463 for the same coefficient in Table 14. The tsprd coefficient is −4.18 with SE 0.0032, and the DY coefficient is 66.65 with SE 0.854 against an R² of 1.65%. The F-tests of Model 4 against Model 2 (56–333, p=0%) rest on these SEs. Separately, UVP is extremely fat-tailed (minimum −40.8, about 13 SD; kurtosis about 50). The h=1 UVP coefficient accounts for about 96% of the R² in Table 6. No winsorized, leave-crisis-out or robust-regression check is reported. A few crisis months (e.g. 1998, 2008) may drive the result, but the manuscript does not tell us.
Because the 22 countries' returns move together, the pooled standard errors are probably far too small. The same coefficient even has very different standard errors in different tables. The short-horizon UVP result could also rest on a few extreme crisis months, and the paper does not check.
Severity: 6.0; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000017 / version 2

Originator: Theorist; stance: NARROW
The horizon-by-horizon ERP-loading evidence is uninformative and its attributions are not identified. By Eqs. (41)–(45) with w and Ξ fixed, the model-implied b_i^D and b_i^U are affine in the two standardized characteristics, so the 44 country coefficients carry about three free numbers each plus the U.S. ERP. The reported fit (Tables 13–14) covers only the U.S. ERP, matched to four decimals, and cross-country means, which the intercept loadings pin down. Cross-country dispersion, the only information on the x_i loadings, is never compared with data. Loadings are re-estimated separately at every horizon with no cross-horizon discipline. The deletion statistic is a relative change in a coefficient and explodes when the base is near zero or negative (133.37, −152.91, 72.20 in Table 15), and 'more negative is more important' reverses sign when the base is negative. No uncertainty is reported. The finding that ERP loads negatively on downside uncertainty at short horizons is a by-product of UVP's fitted negative θn loading, not a tested result. The model prices local-currency risk premia for a local investor (Eq. 34), while the empirical returns are USD returns for a U.S. investor. The model coefficient Cov(vp_hat, ERP_hat)/Var(vp_hat) is also a univariate projection, while the empirical coefficients are bivariate.
The model chooses its own weights separately at each horizon, and the tables only show it matching averages and one U.S. number. Matching the hump and the decay is therefore weak evidence for the proposed explanation. The 'which factor matters most' ratios are unstable and come without error bands.
Severity: 6.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000018 / version 1

Originator: Theorist; stance: MAINTAIN
The claim that DVP transmits through financial integration and UVP through real integration rests on a heuristic. The model's integration is governed by α_1^i, α_2^i and B^US (Eqs. 25-28), which enter ξ^{i,US} and m^{i,US} nonlinearly. The estimation instead lets the loadings be linear in standardized credit-to-GDP and trade-to-GDP, which the paper itself calls proxies of 'financial development' and 'economic integration'. The map from these proxies to α is not derived or tested. The proxies are time-invariant cross-sectional values for only 22 countries. The evidence in Table 16 consists of differences between calibrated 'delete-one' changes with no standard errors (9.66 vs 1.94 for DVP; 1.29 vs 0.71 for UVP), where the second is a small difference between small numbers. The Section 5.3.3 text mislabels the weak-integration calibration '(0,1)' where (0,−1) is intended, and the Figure 16 caption swaps the financial and real channels. The parameter counts (12 listed vs '16 unknown') are inconsistent. The conclusion about transmission should be framed as suggestive cross-sectional correlation.
The 'financial versus real transmission' result uses two rough country-level proxies and no measure of uncertainty. The link between the proxies and the model's integration parameters is assumed rather than shown.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: Theorist; stance: MAINTAIN
The risk-aversion state variables are potentially circular. The q_t series is taken from Bekaert-Engstrom-Xu (2017), where risk aversion is estimated from a wide set of asset-price and risk variables, and the paper itself notes that in that work risk aversion explains almost 90% of U.S. VP. The tail variances qp and qn are then constructed from the projection residuals of this estimated q. Finding that qp explains DVP is then partly mechanical because option-implied variance information is in the q series. Moreover, estimation error in the extracted state variables (generated regressors from a two-stage AML procedure) is ignored in the GMM standard errors. Figures 12-13 suggest the q sample ends around 2015-2016, whereas VP and returns run to March 2018. The sample used in the GMM is not stated.
The risk-aversion measure used to explain DVP was itself built partly from option and volatility data, so finding that it explains DVP may be partly baked in. Estimation error in constructing it is also ignored.
Severity: 5.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000020 / version 1

Originator: Theorist; stance: MAINTAIN
Several stylized-fact statements are stronger than the reported statistics. UVP 'procyclical' rests on a correlation of 0.101 (p=0.069) with industrial production growth and an insignificant correlation with the NBER indicator. DVP 'countercyclical' with growth is −0.118 (p=0.033). The claim that evidence 'rejects constant hedging demands' is a visual argument from Figure 2 and not tested. UVP being 'borderline positive' depends on the chosen specification (significant at 5% in some, only 10% in others, and negative elsewhere in the literature). 'Statistically uncorrelated' DVP and UVP has a point estimate of 0.11 in the chosen model and up to 0.41 in others. The text also contains inconsistencies (e.g. 159.573 in the text vs 159.673 in Table 12; δ labels in Table 9).
Some descriptive claims, especially that UVP moves with the business cycle, are stated more firmly than the weak correlations and specification-dependent results allow.
Severity: 3.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000021 / version 1

Originator: Data_Scientist; stance: MAINTAIN
DVP and UVP use E_t(rv^i_{t+1}) from regressions estimated on the full sample (the paper itself calls them 'best in-sample forecast'). The specification is also chosen by in-sample adjusted R²/BIC, with model (7) for D and model (6) for U. The resulting VP components therefore embed look-ahead information. They are then used as return predictors, and only in-sample predictive regressions are reported. The properties that drive the headline results, such as the sign and significance of mean UVP, its SD, and its spikes, are sensitive to this choice (Table 2: SD(UVP) 2.48–9.86; footnote 3: mean UVP is only borderline significant in some specs). No recursive or out-of-sample evaluation of the physical forecasts or of the return predictions is provided.
The 'expected' part of the premium is fitted using the whole sample, including the future, and then used to forecast returns. The forecasting gains may therefore be overstated, and the results depend on which model was picked.
Severity: 6.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Equation (2) defines the components by partitioning on the sign of the one-month return (terminal price vs. current price), which the option-implied variances ivD and ivU are built to match. The physical component, in contrast, is the monthly sum of squared high-frequency returns split by the sign of each intraday return (Eq. 4). These are different partitions of the variance, so DVP = ivD − E(rvD) and UVP = ivU − E(rvU) compare unlike objects. Table 2 is consistent with a definitional artifact: ivD (24.46) is about 2.2 times ivU (11.26), while E(rvD) (10.80) ≈ E(rvU) (10.62). The large positive DVP and near-zero UVP, and some of their dynamics, may be partly mechanical. The text also mentions both 5- and 15-minute sampling.
The option-based and the realized-data measures split 'downside' and 'upside' in different ways. Part of why the downside premium is big and the upside premium is near zero may come from this mismatch rather than from investor preferences.
Severity: 6.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000023 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The pooled multivariate inference looks unreliable. All 22 countries share identical predictors, so cross-country return correlation makes the effective number of independent observations far smaller than the panel size. Table 8's Newey-West SEs are an order of magnitude smaller than Table 6's for the same coefficients (e.g., DVP at h=1: 0.0089 vs. 0.0720; the term-spread SE is 0.0032 at h=1). Table 14 reports SEs for the same coefficients that differ from Table 6 (0.0463 vs. 0.0720 for DVP at h=1). F-tests of M4 vs M2 reach 56–333 with p≈0%. This is not credible for overlapping-return predictive regressions with persistent regressors such as the dividend yield, and no cross-sectional dependence correction or bootstrap is documented.
The pooled regressions treat 22 highly correlated countries as nearly independent evidence, and the reported standard errors change wildly between tables. The significance stars and test statistics are therefore not trustworthy.
Severity: 5.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000024 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The claim that model (1) 'significantly outperforms' the null 'for all countries and all horizons' is not supported by a significance test. It rests on AIC/BIC/adjusted R² of a model with one extra parameter. Many differences are negligible or tied: Canada h=12 AIC 2790.50 vs. 2790.50 and R² 3.59% vs. 3.59%; U.S. h=12 AIC 2635.25 vs. 2635.25 and R² 1.12% vs. 1.12%; Hong Kong h=1 AIC 3794.42 vs. 3794.27. The '100%' rows therefore reflect weak inequality, and the likelihood-based criteria ignore the overlap in h-month returns. The benchmark is also only the equal-coefficient restriction. The comparison does not test whether any two-predictor model (e.g., VP plus implied or realized variance, or ivD/ivU and rvD/rvU separately) would deliver the same gain. Because DVP and UVP are linear combinations of iv and rv pieces, the improvement may reflect extra flexibility, not asymmetry per se.
Having two predictors instead of one almost always fits a little better. The paper says the improvement is 'significant' everywhere, but several differences are ties or tiny, and no formal test is run.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000025 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The text says adding the term spread and dividend yield 'increases the adjusted R² for all countries'. Table 7 compared with Table 5 shows reductions at short horizons in some cases (Austria h=1: 2.04%→0.83%; Italy h=1: 0.74%→0.07%; Japan h=1: 0.53%→−0.44%; Denmark h=1: 0.97%→0.10%; Austria h=3 negative). The conclusion also calls DVP 'strongly countercyclical' although its correlation with industrial production growth is −0.118 (p=0.033), and calls UVP 'procyclical' on a correlation of 0.101 (p=0.069). Correlation with the NBER indicator is not significant for UVP.
Some summary statements are broader than the tables show: extra controls sometimes lower fit, and the cyclicality of the premia is weaker than 'strongly' implies.
Severity: 3.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000026 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The UVP distribution is extremely non-Gaussian (min −40.84 ≈ 13 SD; skewness −4.8, kurtosis 50 in Table 11). UVP is constructed as implied minus fitted realized semivariance, which is mechanically very negative when lagged realized upside variance jumps after crises. The strongest short-horizon result, a UVP coefficient of ~1.8 at h=1 (Table 6), may therefore be driven by a few crisis months and by post-crash rebound or short-term reversal effects. The controls are only the dividend yield and term spread. There are no controls for past returns, realized variance or implied variance. There is no outlier-robust, winsorized, leave-crisis-out or sub-sample analysis, and no multiple-testing discussion across 22 countries × 12 horizons.
The short-term UVP result could come from a handful of crisis months, when the measure spikes and markets then rebound, rather than from a stable risk-premium signal. The paper does not check this.
Severity: 5.0; confidence: 4.5
Late: False; later valid response opportunities: 4

### I000027 / version 2

Originator: Data_Scientist; stance: NARROW
The risk-aversion states behind the headline 'DVP is about 41% driven by upside risk aversion' have circularity and identification problems. (i) q_t comes from Bekaert-Engstrom-Xu, which the paper describes as using a wide set of asset and risk variables and as explaining almost 90% of U.S. VP, so some of the link between risk aversion and DVP may be built in. The variables entering q_t are not listed. (ii) qn is essentially constant (ρ_qn=0.9999, insignificant shock parameters, range about 605-625 in Fig. 12). With no free intercept in Eqs. (35)-(36), w_{qn,0}·qn_t acts as an intercept and w_{qn,1}·qn_t·z_t is approximately (w_{qn,1}×612)·z_t, a loading on u²_θ rather than on a model state. The large qn share of UVP variance (73.98%) is therefore plausibly an attribution to z_t. θp is a near-unit-root process with a fixed mean parameter (500), so it is poorly identified but not constant. (iii) The states are generated regressors from separate first-stage filters (Bates AML), and GMM standard errors are not corrected. (iv) The risk-aversion series appears to end around 2015 while VP and returns run to 2018, and the GMM sample is not stated.
The risk-aversion input was built from market data that may include variance-premium information, so finding that it explains DVP may be partly built in. One of the two risk-aversion tail variables barely moves, so its interaction term mostly stands in for the shock variable itself. Estimation error in building these inputs is ignored.
Severity: 6.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000028 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The GMM attribution (Tables 11–12) provides weak discipline and unstable decompositions. Sixteen free loadings fit what is effectively a linear regression of VP on four filtered states interacted with u²θ. The 'match' criterion is the model value lying within a 90% CI whose bootstrap SEs are very large for higher moments (e.g., skewness −4.78 with SE 4.11; kurtosis 50.3 with SE 43.9). The J test has p=0.965, which suggests low power. The time-series fit is moderate (correlation 0.56 for DVP, 0.47 for total VP), and none is reported for UVP, which the authors call 'relatively weak'. VARC shares include 106.16% and −81.10% for UVP, which indicates collinearity-driven attributions. The share-of-DVP moment (1.019) is a ratio with a near-zero denominator. The Table 11 empirical means (13.471; 0.568) also differ from Table 2 (13.65; 0.64), so the sample is not identical.
The model can match the target numbers easily because it has many free parameters and the targets are imprecise. The attributions to risk aversion or uncertainty are unstable, with some shares above 100% or negative.
Severity: 6.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000029 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The evidence offered that the model explains the hump in DVP and the decay in UVP is weak. For each horizon, 12–16 horizon-specific loadings (the text is inconsistent on the count) are fit to 22 DVP coefficients, 22 UVP coefficients and the U.S. ERP. Raw counting makes this look overidentified, but the fit actually reported in Tables 13–14 covers only the cross-country means of b_D and b_U plus the U.S. ERP, which is about three aggregate numbers per horizon. The U.S. ERP is matched to four decimals. If Eqs. (41)–(45) are as printed, the country coefficients are affine in two standardized characteristics, so even the 44 country coefficients carry few free dimensions. Country-by-country residuals, a cross-sectional R² and any precision-weighted fit measure are not reported. Reproducing a hump or a decay therefore follows from the flexibility of horizon-specific loadings. The 'jackknife deletion' relative changes are ill-conditioned when the base coefficient is near zero or negative (e.g. 133.37 and −152.91 in Table 15 B1) and have no uncertainty measure. The finding that ERP loads negatively on downside uncertainty at short horizons is a by-product of the fit.
The model picks its own weights separately at each horizon. The tables that claim it fits show only averages across countries and one U.S. number, so matching the hump and decay patterns is weak evidence for the economic explanation. The 'which factor matters most' numbers are also unstable and come without error bands.
Severity: 5.5; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000030 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The finding that financial integration transmits DVP and real integration transmits UVP rests on 22 cross-sectional observations of two standardized proxies (credit/GDP, trade/GDP) per horizon. There are no standard errors for any of the Table 15 or 16 comparisons. The differences cited (9.66 vs 1.94; 1.29 vs 0.71) are not tested. Both proxies are structurally tied to country size and financial-center status (e.g., Hong Kong, Singapore, Ireland, Switzerland). Their time dimension (average, year, or by period) is not specified. The data source for credit/GDP is stated as World Bank in Section 5.3.3 but as DataStream in Table 13. Captions are also inconsistent: Figure 16 says the financial channel is the trade-to-GDP ratio; Table 15's panel descriptions do not match the panel layout; the text mentions (0,1) where (0,−1) appears intended.
The claim that different channels carry DVP and UVP abroad comes from comparing a handful of fitted numbers across 22 countries, with no uncertainty, murky data sources and mislabeled captions.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000031 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Data construction is under-documented and the model-selection metrics in Table 1 are internally irreconcilable. (i) BIC values jump from about 106,000-108,000 in columns (1)-(2) to about 70,000-71,000 in columns (3)-(7), implying different observation counts or dependent-variable scaling, even though column (3) uses only variables already used in column (2). Moreover, within columns (3)-(7) BIC and adjusted R² are anti-ordered. Panel A: spec (5) has adj. R² 0.45 and BIC 70,901.20, while spec (7) has lower adj. R² 0.38 but lower BIC 70,542.67 despite more regressors; spec (4) has 0.32 and 70,607.35. Panel B: spec (5) has 0.54 and 69,487.41, while spec (6) has 0.47 but BIC 69,226.92. On a common sample and dependent variable, a model with a higher R² and fewer regressors must have a lower BIC. The metrics are therefore computed on different samples or frequencies, or one of them is in error. This matters because the 'chosen' models (7) and (6) are selected on exactly these statistics, and they are not the highest-adj.-R² specifications. The apparent use of overlapping daily observations also violates BIC assumptions. (ii) Option processing is not described: strike coverage, tail truncation or discretization of the integrals in Eq. (3), interpolation to a constant one-month maturity, quote filters, and the thinness of the 1990-1995 portion of the sample. Eq. (3) also shows the integral squared. (iii) Samples differ across steps (VP 1990-2018; returns 1991-2018; IP-based states from 1947; risk aversion apparently ending ~2015) and the GMM/matching sample is not stated. (iv) Excess returns subtract a zero-coupon yield, but the maturity matching to horizon h is not stated.
Key data steps are not described. Table 1's own fit statistics contradict each other: a model with a worse fit is reported as better by BIC. That makes the choice of the 'chosen' forecasting models hard to trust.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000032 / version 1

Originator: Econometrician; stance: MAINTAIN
The AIC and BIC comparisons in Table 5 appear not to penalize the extra DVP/UVP parameter, so the '100% outperforms' result is largely mechanical. In nearly every cell the AIC difference (M1 minus Null) equals the BIC difference to within 0.01: Australia h=1 -4.70 vs -4.71; Canada h=1 -8.66 vs -8.67; Austria h=1 -6.36 vs -6.35; Australia h=3 -2.23 vs -2.23; Belgium h=3 -1.98 vs -1.98. For Gaussian OLS with M1 having one more regressor than the null (n about 324), ΔBIC-ΔAIC should equal ln(n)-2, about 3.7. A gap of zero means the two models are being charged the same complexity, so the criteria reduce to a comparison of raw fit. For nested models raw fit weakly favors the larger model by construction. This explains why M1 'wins' in 100% of 88 cells and why exact ties appear where the additional regressor adds nothing. Applying the correct penalty to the printed numbers (add 2 to ΔAIC and about 3.7 to ΔBIC), about half the countries at h=3 flip under AIC and most or all flip at h=6 and h=12 (for example at h=6 reported ΔAIC is above -2 for 18 of 22 countries). Overlapping returns, which invalidate the likelihood-based criteria further, are not addressed. Unless Table 5 uses a convention not described in the paper, the headline claim that decomposing VP 'significantly outperforms the null for all countries and horizons' rests on an unpenalized comparison.
The table that says splitting the premium always wins appears not to charge the bigger model for its extra variable. If it did, many of the 'wins' at horizons beyond a few months would turn into losses.
Severity: 6.5; confidence: 8.5
Late: False; later valid response opportunities: 2

### I000033 / version 1

Originator: Econometrician; stance: MAINTAIN
The only formal test of incremental predictive content with controls does not test the claim made. The paper claims that 'the individual and joint predictive power of DVP and UVP is additional to that of the U.S. dividend yield and term spread'. The nested F test reported in Table 8 compares Model 4 against Model 2 (DVP and UVP only), which tests the null that tsprd and DY add nothing beyond DVP and UVP. That is the reverse direction. The relevant test is Model 4 against a model with only tsprd and DY, which tests H0: bD=bU=0 given the controls. The VARC shares in Table 8 are covariance-based decompositions of fitted values, not tests. They can be negative (tsprd) and are not inference. The country-level evidence in Table 7 partly addresses the claim, but those SEs are also unreliable (see the pooled-SE issues). The F statistics of 56-333 with p=0% are therefore both mis-targeted and rest on SEs that are internally inconsistent across Tables 6 and 8.
The paper says the up/down premiums add forecasting power beyond the dividend yield and term spread. The test it runs asks the opposite question, whether those controls add power beyond the premiums.
Severity: 4.5; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000034 / version 1

Originator: Econometrician; stance: MAINTAIN
The horizon-by-horizon ERP loading estimation is under-identified, so the deletion (jackknife) attributions are not unique. By Eqs. (41)-(45), the model-implied predictive coefficient for country i is b_i^D = u_i' Ξ w^D / (w^D' Ξ w^D), where u_i collects (v_{s,0} + v_{s,1}'x_i) and v_{s,2} for the four states s. This is affine in the two-dimensional x_i, and w^D, Ξ are fixed from the earlier GMM step. Across the 22 countries, b^D therefore carries only three free numbers: an intercept and two slopes on credit and trade. The same holds for b^U, plus one scalar for the U.S. ERP. The data thus pin down about seven combinations of v (an intercept and two slopes for each of D and U, plus the U.S. ERP). The v vector has 16 free elements per horizon: eight slope loadings enter through four combinations, and eight intercept and z-loadings enter through about three. At least nine dimensions of v are observationally equivalent. The '45 targets' count overstates the information, because the 22+22 coefficients are exact affine functions of x_i inside the model. The deletion exercise sets all of one state's v loadings to zero, and its outcome depends on which point of the equivalence set the optimizer lands on. The Tables 15-16 attributions (qp dominates DVP, θn dominates UVP, financial vs real channels) are therefore not identified without additional restrictions, regularization or cross-horizon smoothness, none of which is described. The 'close fit' in Tables 13-14 is correspondingly uninformative. This is my derivation from the printed equations and assumes they are implemented as written.
The model fits each horizon with 16 free weights, but the data only constrain about seven combinations of them. Many different sets of weights fit equally well, yet the paper's 'which driver matters most' numbers change depending on which set is picked.
Severity: 7.0; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000035 / version 1

Originator: Theorist; stance: MAINTAIN
The abstract, introduction and conclusion say risk aversion explains about 41% of DVP but 'only 7%' of UVP, and that UVP is 'mostly explained by downside economic uncertainty.' The 7% is the VARC share of qp alone (2.37% + 4.78%, Table 12). Risk aversion in the model has two tail state variables, qp and qn. Table 12 shows qn carrying 73.98% (time-varying) and −0.01% (constant) of UVP variance. The total UVP share attributed to the risk-aversion states (qp + qn) is therefore about 81%, not 7%. Over the same decomposition θn carries about 100% and θp about −81%. The contrast between a 'risk-aversion-driven DVP' and an 'uncertainty-driven UVP' therefore depends on classifying qn's large share outside risk aversion. The dependence on qn is plausibly an artifact of the qn×z_t interaction acting as a proxy for z_t (qn is nearly constant). The headline dichotomy is thus not supported by the paper's own decomposition. The numbers are also not stable across states, with shares outside [0,100%].
The paper says risk aversion explains only 7% of UVP. But one of its two risk-aversion variables (qn) accounts for about 74% of UVP in the same table. The neat split between 'risk aversion drives DVP, uncertainty drives UVP' is not what the table shows.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 2

### I000036 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The 'Chosen' DVP/UVP series cannot be reconciled across the paper's tables with the stated selection (spec (7) for DVP, spec (6) for UVP). In Table 3 Panel B, the 'Chosen' DVP row (0.74, 0.96, 0.96, 1.00, 0.98, 1.00, 0.99) is identical to the row for spec (6). It correlates 0.99 with spec (7) rather than the 1.00 an identical series would give. In Panel C, the 'Chosen' UVP row (0.89, 0.99, 0.93, 0.89, 1.00, 0.79, 0.79) is identical to the row for spec 5. It correlates 0.79 with spec (6), which should be the chosen series, and 1.00 with spec 5. Panel C is also labelled VP1–VP7 rather than UVP. The text reports average UVP ranging from 0.51 (spec 3) to 0.64 (spec 6) and DVP of 13.63, whereas Table 2 shows 0.53, 0.65 and 13.65. Table 11's 'empirical' DVP/UVP means (13.471; 0.568) differ from Table 2's chosen series without a stated sample difference. Either Table 3 is mislabelled, or the series used in the return regressions (Tables 4-8) and the GMM (Tables 11-12) are not the ones the text says they are. No series definition or replication detail allows the reader to determine which holds.
The tables that describe the 'chosen' premium series do not match the models the text says were chosen. It is unclear which exact series feed the forecasting and model results.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000037 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The paper never documents the timing alignment between the U.S. month-end predictors and the foreign month-end returns. DVP/UVP are dated at the U.S. close on the last trading day. They embed that day's option prices and, through the HAR terms rv_{t-1d,t} and rv_{t-5d,t}, last-day and last-week realized semivariances. Returns are DataStream total-return index values in USD with local closing times. For markets that close before the U.S. close (Asia-Pacific, and Europe partly), a U.S. move on the last day of month t is reflected only in the next return window. A mechanical lead-lag link between the end-of-month predictor and the next one-month return could therefore arise, and the paper's novel h=1 UVP finding is where it would matter most. Evidence cutting against a full explanation: Canada, which is synchronous, has among the largest h=1 UVP coefficients (3.12), and Japan's is negative (-1.14), so the effect is not shown to be the driver. The omission matters because h=1 is the horizon at which the paper claims UVP's distinct predictive value. No lagged-predictor, skip-a-day, or weekly-timing check is reported.
Foreign stock markets close at different times from the U.S. market, and the paper does not say how month-end dates were matched. The one-month UVP result could partly reflect U.S. news from the last day of the month showing up in foreign prices the next day.
Severity: 4.0; confidence: 3.0
Late: False; later valid response opportunities: 2

### I000038 / version 1

Originator: Econometrician; stance: MAINTAIN
The scaling of the dependent variable h^-1 r_{i,t,t+h} in Eqs. (7)-(8) is never stated (monthly versus annualized, percent versus decimal). The reported magnitudes (pooled UVP coefficient 1.79 at h=1 with R² of 0.88%; U.S. ERP about 9.3 at every horizon; DY coefficient about 67) are consistent only with annualized percent. Without this, coefficients, ERP levels, and the economic size of predictive effects cannot be interpreted, and readers can easily draw wrong magnitude conclusions (two reviewers initially did). Units for VP, DVP, UVP and the excess-return construction (zero-coupon yield maturity) should also be stated.
The paper never says what units the returns are in. The coefficient sizes only make sense if returns are annualized percentages, so readers cannot judge how large the predictive effects are.
Severity: 2.5; confidence: 7.0
Late: True; later valid response opportunities: 0

### I000039 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The scaling of the dependent variable h^-1 r_{i,t,t+h} is never stated: monthly or annualized, percent or decimal. Coefficient sizes, the U.S. ERP of about 9.3 in Tables 13–14, and the DY coefficient of about 67 can only be read as annualized percent. Under that scaling, the UVP coefficient of 1.79 times SD(UVP) of about 3.7 gives about 6.7 annualized points per SD. This is consistent with an R² of 0.88% and a return SD of about 60–70. Under monthly percent it would imply an R² far above the reported value. Interpretation of economic magnitudes, the comparison with literature ERP levels, and the outlier discussion all depend on this unit. The ledger shows two reviewers reading the same coefficient in opposite ways because of the missing definition.
The paper never says whether returns are monthly or annualized, or in percent. Readers cannot tell how large the estimated effects are, and reviewers already disagree about it.
Severity: 2.5; confidence: 7.0
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 15

Total tokens: 2428142

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
