# Referee Report

**Manuscript:** "Evaluating the conditionality of judgmental forecasts" (FEDS 2019-002)
**Authors:** T. J. Berge, A. C. Chang, N. R. Sinha

---

## 1. Summary of the paper

The paper asks whether widely used judgmental macroeconomic forecasts — the Federal Reserve staff's Greenbook, Blue Chip Economic Indicators, and the Survey of Professional Forecasters (SPF) — are internally coherent *as conditional forecasts*. The authors' organizing idea (Section 2) is that a conditional forecast should display two properties. First, when the forecast of the conditioning variable (an interest rate) is revised, the forecasts of other variables should also be revised: the authors call this "absorption," and operationalize it as a test of $E(\Delta \hat y_{x,t+h|t}\,\Delta \hat y_{f,t+h|t}\,|\,Z_t)=0$ (equation 1). Second, revisions in the conditioning variable should not predict subsequent forecast errors in the other variables: "fidelity," equation (2). Fidelity is a particular case of a Nordhaus (1987)-style weak-efficiency test in which the predictor is the revision of a *different* series.

Empirically, the authors regress (i) forecast revisions on federal funds rate / three-month bill / ten-year yield revisions (Tables 4–6) and (ii) forecast errors on those same revisions, controlling for an NBER recession dummy and the ex-post error in the conditioning rate (Tables 7–9). A preliminary exercise (Table 3) regresses revisions on the most recent realized FOMC funds-rate change. Sample: 1984–2011.

Main findings: absorption is comfortably satisfied — macro forecasts move with interest rate projections in signs consistent with conventional macro intuition, and typically more strongly at longer horizons; fidelity is largely not rejected, with scattered exceptions (Greenbook unemployment-rate errors at h=3,4; Greenbook 3-month yield errors; long-rate errors of the private surveys). The authors conclude that forecasters "properly incorporate" interest rate revisions.

---

## 2. Overall assessment

This is a clearly written, honest, and modest short paper that assembles a useful set of stylized facts about the joint revision behavior of three prominent forecasts. The research question — how conditionality should be *tested* rather than assumed — is a good one, and the empirical tables are of independent descriptive interest.

My central concern is that the paper's conceptual contribution is thinner than the framing suggests, and that as currently formulated the two "conditions" do not do the work the authors claim for them. In particular, the fidelity condition as implemented is a standard weak-efficiency test that is silent on conditionality per se; the absorption condition is essentially a descriptive covariance, as the authors themselves concede ("the inference that one can draw from a rejection (or lack of rejection) of the absorption null is limited," p. 4); and the paper's headline negative result (no strong evidence of bias) is obtained with tests whose power is never assessed and which appear, on the evidence of the tables, to be quite low. In addition there is a serious inference problem: the paper runs several hundred hypothesis tests, reports nominal 10% and 5% significance, and then interprets the pattern of stars — without any multiplicity adjustment, and with overlapping-horizon data whose serial dependence is handled only by unspecified Newey–West bandwidths.

My recommendation is **major revision** for a general-interest field journal (e.g., *International Journal of Forecasting*, *Journal of Forecasting*, or *Journal of Macroeconomics*); as written the paper is unlikely to be competitive at a top-five or top field journal (*JBES*, *JAE*, *Journal of Econometrics*) without substantially sharpening the theoretical contribution or the identification.

---

## 3. Importance and originality of the question

**Strengths.** The observation on p. 1 that the Greenbook forecast performed as well as private-sector forecasts *despite* being conditioned on a flat funds rate path is a genuine puzzle, and framing it as a question about the internal coherence of conditioning is attractive. The authors are also right that the literature on conditional forecast evaluation (Faust & Wright 2008; Clark & McCracken 2014) typically assumes that the relevant conditioning variable is the funds rate, and that this need not be so — the point on p. 2 that Fed staff may not wish to forecast FOMC actions, and that the macro-relevant rate may be a longer yield, is well made and under-exploited.

**Concerns.**

1. **The paper never states clearly what economic question the answer informs.** Suppose fidelity fails. What does the reader learn that they did not learn from a standard Nordhaus/Coibion–Gorodnichenko regression? The paper asserts on p. 4 that "improper conditioning on the financial variable results in predictable forecast errors of macroeconomic variables" — true, but so does *any* failure of weak efficiency, including one that has nothing to do with conditioning (e.g., sticky information about the real economy that happens to be correlated with interest rate news). The converse is even more problematic: fidelity can *hold* while a forecast is badly conditioned, and can *fail* while the forecast is properly conditioned but the conditioning path is itself misspecified relative to realizations. This last point is exactly Faust–Wright's: for a genuinely conditional forecast, $e_{x,t+h|t}$ mechanically contains a term reflecting the discrepancy between the assumed and realized interest rate path, and that discrepancy is correlated with the revision. The authors partially recognize this by including $(y_{f,t+h}-\hat y_{f,t+h|t})$ as a control (p. 8, Tables 7–9), but a linear control is valid only under strong assumptions (linear-Gaussian transmission, constant multipliers). This needs to be derived, not asserted.

2. **"Absorption" appears not to be a testable restriction of any model.** Nothing in forecast rationality implies that $\text{Cov}(\Delta\hat y_x, \Delta\hat y_f)\neq 0$. If a forecaster believes monetary policy is neutral at horizon $h$, zero covariance is fully rational. Conversely, a large covariance is consistent with both rational conditioning and a forecaster mechanically imposing a favorite model. The authors should either (a) derive the sign/magnitude restrictions implied by a particular class of models and test those, or (b) drop the language of hypothesis testing for absorption and present Tables 4–6 frankly as descriptive elasticities.

3. **Relation to the state-dependence/multivariate literature.** The paper cites Komunjer & Owyang (2012), Caunedo et al. (2013), and Sinclair, Stekler & Carnow (2017) in footnote 2, but treats them only as "multivariate rationality" alternatives. Sinclair et al. in particular conduct joint tests across elements of the Greenbook vector, which is closer to this paper than the text acknowledges. The paper would be strengthened by a paragraph explaining precisely what the proposed conditions add relative to (i) a joint multivariate efficiency test and (ii) a Faust–Wright conditional-efficiency test. At present the differentiation from Clements (2012)'s "attentiveness" is stated (p. 4) but the differentiation from the conditional-forecast literature is not.

---

## 4. The conceptual/theoretical argument

The framework occupies barely two pages and contains no model. I would ask the authors to supply a minimal structural benchmark, e.g.:

- Let the forecaster's information set and model imply $\hat y_{x,t+h|t} = g(\Omega_t, \{\hat y_{f,t+s|t}\}_{s=0}^{H})$, with $\partial g/\partial \hat y_{f}$ the "multiplier." Then derive what absorption and fidelity regressions estimate. This would clarify (i) whether the absorption coefficient $\beta$ in Tables 4–6 has an interpretation as a policy multiplier (the text flirts with this — "consistent with the empirical regularity that monetary policy changes act on the real economy with a lag," p. 7 — without earning it); (ii) under what conditions the fidelity regression with the ex-post rate error as control identifies a failure of conditioning rather than a failure of the unconditional forecast; (iii) whether the *whole path* of rate revisions, rather than the single horizon-matched revision $\Delta\hat y_{f,t+h|t}$, is the right regressor.

Point (iii) is, in my view, the single most important specification issue. Macroeconomic outcomes at $t+h$ depend on the entire *path* of rates from $t$ to $t+h$, not on the rate at $t+h$ alone. Equations (1)–(2) and all regressions match horizon $h$ of the macro variable to horizon $h$ of the rate. This is a strong and almost certainly incorrect restriction. Natural alternatives: use the cumulative/average revision $\frac{1}{h+1}\sum_{s=0}^{h}\Delta\hat y_{f,t+s|t}$, or the revision to a level-equivalent long rate, or include the full vector of path revisions and test joint significance. Given the very high collinearity across horizons this will also affect inference. I would like to see the fidelity results under a path-based regressor; it is quite possible the negative results are an artifact of using the wrong regressor.

A further conceptual omission: the paper never distinguishes revisions to the conditioning assumption that are *exogenous* (e.g., a change in the Greenbook's policy assumption) from revisions that are *endogenous responses* to macro news (e.g., the staff revises down growth, hence revises down the funds rate path). Under the second, a positive correlation between funds-rate revisions and growth revisions is pure simultaneity, not absorption. Tables 4–6 almost certainly mix the two. This is a first-order identification problem: the absorption coefficients have no clean interpretation, and the fidelity regressions may suffer from a form of endogeneity that biases $\beta$ (if news about $y_x$ drives $\Delta\hat y_f$ and the news is imperfectly incorporated, $\beta\neq 0$ even with perfect conditioning on rates). Instrumenting rate revisions with, e.g., high-frequency monetary policy surprises in the inter-forecast window, or with intermeeting changes in market-implied paths, would be a meaningful improvement. Table 3's use of realized FOMC actions gestures in this direction but is not developed into an instrumental-variables strategy.

---

## 5. Data and measurement

**Strengths.** The data assembly is careful: Greenbook from the Philadelphia Fed real-time dataset augmented with Faust & Wright (2009) financial assumptions (fn. 3); attention to the second-release vintage for real GDP and to the negligible revisions in unemployment and CPI (fn. 4); explicit acknowledgement of timing misalignment across surveys (p. 5) and of the fact that the SPF does not forecast the funds rate.

**Concerns.**

1. **Timing misalignment is acknowledged but not addressed.** Greenbooks are produced ~2x/quarter before FOMC meetings; Blue Chip surveys early each month; the SPF mid-quarter. Revisions therefore span different information windows across surveys, and the comparison of coefficient magnitudes across panels in Tables 3–9 is not apples-to-apples. At minimum, the authors should report how they align surveys, and preferably present a robustness exercise restricting Blue Chip to the survey closest to each Greenbook date (and similarly for the SPF), so that revisions cover comparable windows. Footnote 7 says revisions are "measured from the survey directly following each FOMC announcement" for Table 3 but this alignment is not described for Tables 4–9.

2. **Horizon definition.** It is not clear whether $h$ is measured from the quarter containing the forecast date, and how Greenbook forecasts made in month 1 vs. month 3 of a quarter are treated (the current-quarter forecast in month 3 has far more information than in month 1). Since the paper pools these, the "$h=0$" results in particular mix very different information sets. Please clarify and consider separating by intra-quarter timing.

3. **Greenbook conditioning assumption is never used directly.** The paper's motivation is that the Greenbook was conditioned on a flat/random-walk funds rate path (pp. 1, 7). But the funds rate series used is presumably the staff's financial assumption, which *is* the conditioning object. Regressing macro revisions on revisions to the staff's own assumption is therefore a different exercise from regressing them on revisions to a *forecast*. The paper should discuss this asymmetry explicitly: for the Greenbook the interest rate path is an input; for Blue Chip/SPF it is an output of the respondents' models. That asymmetry is arguably the most interesting feature of the data and it is underexploited — indeed it undermines the direct comparability of Greenbook and private-sector coefficients that the paper relies on throughout Section 4.

4. **ZLB period.** The sample ends 2011 and includes 2009–2011, when the funds rate and 3-month bill were essentially pinned at zero and revisions were near-zero by construction. Including these observations mechanically shrinks the variance of the regressor and distorts both absorption and fidelity estimates. Please report results excluding 2009–2011 (or post-2008) as a robustness check. Similarly, the 1984 start date is described as "arbitrary" (p. 5); given Rossi & Sekhposyan (2016)'s findings on instabilities, a subsample split (e.g., pre/post-1994, when the FOMC began announcing decisions) would be informative and is cheap to produce.

5. **Table 1 vs. Table 2 sample sizes.** Table 1 gives availability windows, Table 2 gives N. But e.g. Greenbook CPI availability starts 1979m10 while the SPF CPI starts 1981Q3 and the SPF 10-year starts 1992Q1. The Diebold–Mariano comparisons in Table 2 then compare forecasts over different samples; footnote 6 flags this for the 10-year but the general issue recurs. Please state, for each pairwise comparison, whether the samples are equalized.

---

## 6. Empirical strategy, estimation, and inference

This is where the paper needs the most work.

1. **Multiple testing.** By my count the paper reports on the order of 500+ coefficient tests (Tables 3–9: roughly 6 variables × 5 horizons × 3 surveys × 4 tables, plus Table 3). With nominal size 10%, we expect ~50 spurious rejections. The paper's interpretive strategy — reading individual stars and characterizing patterns ("statistically significant at the 10 percent level for longer horizons," p. 8) — is untenable at this scale. The authors should (a) report joint tests across horizons (a Wald test that $\beta_h=0$ for all $h$, allowing for the obvious cross-horizon correlation), and (b) apply an FDR or Bonferroni–Holm adjustment for the family of tests within each table. Given how marginal most of the significant fidelity coefficients are (mostly one star), I suspect very few survive. That would strengthen rather than weaken the paper's stated conclusion — but the conclusion should be reached by a defensible route.

2. **Overlapping horizons and HAC choice.** For $h>0$ the errors $e_{t+h|t}$ are serially correlated by construction, with MA($h$)-type dependence plus dependence induced by the semiannual/monthly forecast frequency. The tables say only "Newey-West standard errors." Please state the bandwidth/lag selection rule and show sensitivity. With ~200–330 observations and heavy overlap, Newey–West can be badly size-distorted; consider fixed-$b$ critical values, or the Hodrick/reverse-regression correction, or a wild bootstrap. Also, forecast-error regressions of this kind with a generated regressor and overlapping errors can have substantially distorted size; a small Monte Carlo calibrated to the data would be persuasive.

3. **Generated regressors / measurement error.** $\Delta\hat y_{f,t+h|t}$ for the *consensus* is a mean across respondents; for Blue Chip it is a mean across ~50 forecasters whose composition changes. Consensus revisions therefore contain sampling noise, which attenuates $\beta$ toward zero in both absorption and fidelity regressions. Since the paper's headline result is a *failure to reject* zero in the fidelity regressions, attenuation bias works directly in favor of the paper's conclusion. This must be addressed — at minimum discussed, better instrumented or bounded.

4. **Power.** The conclusion is a non-rejection. The paper never asks whether the tests could detect an economically meaningful violation. Look at Table 7, real GDP: Greenbook point estimates range from −0.47 to +0.18 with standard errors of 0.27–0.47. A 100bp funds-rate revision associated with a 40bp GDP-growth forecast error would be economically large and completely undetectable here. Please report confidence intervals and, ideally, a calibrated power analysis (e.g., what magnitude of $\beta$ would be detected with 80% power?). Without this, "we do not find strong evidence of systematic biases" (abstract) is uninformative — it may simply mean the data are uninformative.

5. **Control variables.** The NBER recession dummy is dated $t+h$ in Tables 4–9 (i.e., contemporaneous with the realization) but $t$ in equation (3) and in equations (1)–(2). Dating a control at $t+h$ uses information not in the forecaster's information set at $t$; in a rationality regression this is not innocuous, because the dummy is correlated with the forecast error. This contaminates the interpretation of $\beta$ as a test of efficiency relative to time-$t$ information. Please justify or use $NBER_t$ (and explain the discrepancy with the equations in Section 2).

6. **Equation (3) specification.** Including $\Delta\hat y^{-j}_{i,t+h|t}$ — the *other* forecaster's contemporaneous revision — as a control (p. 6, fn. 7) makes $\beta$ hard to interpret: if both forecasters respond to the same FOMC action, the control absorbs much of the common response and $\beta$ measures only the idiosyncratic differential response. The stark cross-survey difference the paper emphasizes ("Greenbook forecasts, however, react differently," p. 6; macro variables "largely unrevised") may be an artifact of this control. Please report Table 3 without $\Delta\hat y^{-j}$, and with it, and discuss.

7. **Sign of the Greenbook unemployment coefficient in Table 3.** Greenbook unemployment revisions are *positive* (0.05–0.09, insignificant) in response to a funds-rate increase, while Blue Chip's are negative and significant (−0.13 to −0.18). Yet in Table 4 the Greenbook unemployment coefficient on funds-rate *revisions* is strongly negative (−0.15 to −0.20). These two sets of results point in opposite directions and are never reconciled. This is exactly where the exogenous/endogenous distinction (Section 4 above) bites, and where the paper's most interesting content lies. Please discuss.

8. **Clark–McCracken/Faust–Wright inference.** The authors cite these papers for the conceptual point but do not use their inference results, which are explicitly about testing conditional forecasts. If their tests are not applicable, say why.

---

## 7. Do the results support the conclusions?

Partly.

- The absorption results (Tables 4–6) do support the claim that revisions co-move in intuitively sensible ways, and the cross-survey contrast in the elasticity of long-rate to short-rate projections (Greenbook ~0.30–0.38; Blue Chip ~0.55–0.80; SPF ~0.53–0.70) is a clean and interesting finding. The claim on p. 7 that "the responses of the macroeconomic variables to any interest rate revisions are broadly the same across the three surveys" is a reasonable reading of Tables 4–6.

- The fidelity results are read too charitably. The paper says fidelity is "generally not rejected" (p. 8). But Table 8 shows the SPF's 10-year yield errors are predicted by 3-month revisions at *every* horizon at 5% (−0.07 to −0.57), Table 9 shows the Blue Chip funds-rate and 3-month errors are predicted by 10-year revisions at 5% at most horizons with large coefficients (up to 1.00), and Greenbook funds-rate errors are predicted by 3-month revisions at 4 of 5 horizons (Table 8). These are systematic, monotone-in-horizon, and economically large. The abstract's claim that "the interest rate projections in these forecasts appear to be efficiently incorporated into forecasts of other economic variables" therefore holds for *macro* variables but is clearly false for the *term-structure* elements of the forecasts. The paper should say so plainly, and the discussion of expectations-hypothesis/term-premium interpretations (pp. 8–9) — currently speculative and confined to two sentences — should be developed. As it stands the interpretation offered ("difficulties faced by a central bank when communicating its expected path of policy"; "different interpretations... of the secular decline in long-term interest rates") is plausible but entirely untested.

- The Romer & Romer (2000) angle promised in the introduction ("our framework can speak to whether this informational advantage exists or not," p. 2) is not delivered. What the paper shows (p. 6) is only that Greenbook funds-rate RMSEs are not superior, from which it infers that any informational advantage is "not future monetary policy." That inference does not use the absorption/fidelity framework at all, and RMSE comparisons of rate forecasts are a very indirect route to the Romer–Romer claim (which concerns the Fed's information about the economy revealed through policy). Either develop this or drop the claim.

---

## 8. Robustness, alternative explanations, external validity

The paper contains essentially no robustness analysis beyond an unreported auxiliary check on asymmetric (positive vs. negative) revisions (p. 8) and an offer of full-sample results "available from the authors upon request" (fn. 5). For a paper whose contribution is methodological and whose conclusion is a non-rejection, this is insufficient. I would want to see, at minimum:

(a) full sample and subsample (pre-1994 / 1994–2007 / excluding ZLB) results;
(b) path-based rather than horizon-matched rate revisions (Section 4 above);
(c) alternative HAC/bootstrap inference;
(d) alternative real-time GDP vintages (e.g., first release, latest vintage) — given the well-known sensitivity of Greenbook GDP evaluations to vintage choice;
(e) results with and without the "other forecaster's revision" control;
(f) individual-level SPF results as a complement to the consensus, which would speak directly to the attenuation-bias concern and to whether the consensus masks heterogeneity;
(g) joint tests and multiplicity-adjusted p-values;
(h) the asymmetry check actually reported in a table.

On external validity: the sample is one country and (for the Greenbook) one institution over one monetary regime. The tools are portable, and the paper could usefully demonstrate portability with a second application (e.g., a central bank that publishes both market-based and constant-rate conditioned forecasts, which would provide a quasi-experimental contrast).

---

## 9. Clarity, organization, presentation

The prose is clean and the paper is short and readable; the concepts are explained with commendable directness. Specific issues:

1. **No figures.** Given that the substance is a large set of horizon-varying coefficients, coefficient plots with confidence bands (one panel per variable, three lines per survey) would communicate the results far better than seven dense tables. I strongly recommend converting Tables 4–9 to figures with the tables relegated to an appendix.

2. **Only $\beta$ is reported.** Tables 3–9 show a single coefficient with no $R^2$, no other coefficients, no N. Readers cannot assess fit, the role of the controls, or whether samples are consistent across cells. Please add $R^2$ and N to every cell or panel, and report the control coefficients (at least $\gamma_2$ in the fidelity regressions, which is central to the interpretation) in an appendix.

3. **Notation inconsistencies.** Equation (3) writes $\gamma_2\Delta\hat y^j_{i,t+h-1|t-1}$ in the text but the Table 3 note writes $\gamma_2 \hat y^j_{t+h-1|t-1}$ (no $\Delta$). Section 2 defines the residual in (3) as $e_{i,t+h|t}$, which collides with the forecast-error notation used for the fidelity regressions; use $u$ throughout. The NBER dummy is subscripted $t$ in (1)–(3) and $t+h$ in Tables 4–9.

4. **Reference/citation errors.** "the 10-year Treasury *bill* yield" (p. 5) should be bond/note. Reifschneider & Tulip (2007) is cited on p. 3 but the 1997 paper is the relevant one for the flat-path discussion in some places; please check. Diebold & Mariano (1995) appears in the reference list and is used in Table 2 but is never cited in the text. Romer & Romer (2000) page range "429–547" looks wrong. Sinclair, Stekler & Carnow (2017) is listed as *IJF* vol. 31 with pages 157–164 — please verify (vol. 31 is 2015). Clements, Joutz & Stekler (2007) volume/pages are formatted as "22(121-136)."

5. **Table 2 asterisk convention.** The note says asterisks indicate private forecasts are "outperformed by the Greenbook." But in the Greenbook block asterisks also appear absent — fine — while for the SPF the 10-year has a lower RMSE (.18 vs .33 at h=0) and no asterisk, which is consistent, but footnote 6 then says the SPF has a "smaller RMSE" without noting whether the difference is significant on a matched sample. Please clarify and, where samples differ, compute DM tests on the common sample.

6. **Section 3 title** ("Revisiting economic forecasts") and **Section 4 title** are close to identical in content; consider "Data and preliminary evidence" / "Results."

7. The claim on p. 5 that "revisions to the unemployment rate and CPI are negligible" is true for the unemployment rate but CPI *is* subject to seasonal-factor revisions and, historically, to methodological changes. A sentence justifying this would help.

---

## 10. Summary of principal requests

**Essential:**
1. Provide a minimal model that derives absorption and fidelity as testable restrictions, and states what a rejection does and does not imply about conditionality (versus generic weak-efficiency failure). Clarify the relationship to Faust–Wright/Clark–McCracken.
2. Address the endogeneity of interest rate revisions (news-driven vs. assumption-driven). At minimum discuss; preferably instrument (e.g., with intermeeting policy surprises).
3. Use path-based, not horizon-matched, interest rate revisions, or justify the horizon-matched choice.
4. Correct inference: joint tests across horizons, multiplicity adjustment, documented HAC bandwidth with sensitivity/bootstrap.
5. Report power (or at least confidence intervals) for the non-rejections that constitute the paper's headline result.
6. Revise the abstract/conclusion to acknowledge the systematic fidelity failures in the *term-structure* elements of all three forecasts.
7. Add the robustness exercises listed in Section 8, in the paper rather than "upon request."

**Desirable:**
8. Exploit the Greenbook/private-sector asymmetry (assumption vs. forecast) as a substantive result rather than treating the three surveys symmetrically.
9. Reconcile the conflicting Greenbook unemployment results in Tables 3 and 4.
10. Convert the main results to coefficient figures; add $R^2$ and N to tables; fix notation and reference errors.
11. Either develop or drop the Romer–Romer informational-advantage claim.

---

## 11. Closing

I want to emphasize that the underlying idea — that conditionality is a testable property of a forecast, not an assumption — is worth pursuing, and the descriptive facts in Tables 4–6 are useful contributions in their own right. The paper's weaknesses are fixable, but fixing them requires more than cosmetic revision: the conceptual framework needs a model, the identification needs an argument, and the inference needs to be redone at the level of families of hypotheses rather than individual stars. I would be glad to see a revised version.