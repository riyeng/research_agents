# Referee Report

**Manuscript:** "Evaluating the conditionality of judgmental forecasts" (Berge, Chang, and Sinha; FEDS 2019-002)

## 1. Summary

The paper asks whether judgmental macroeconomic forecasts are internally coherent with respect to their interest-rate projections. It proposes two diagnostic criteria:

- **Absorption (eq. 1).** Revisions to a conditioning variable (an interest rate) should covary with revisions to other forecast elements.
- **Fidelity (eq. 2).** Revisions to the conditioning variable should not predict subsequent forecast errors of other variables.

The authors apply these criteria to three consensus forecasts over 1984–2011: the Greenbook, Blue Chip, and the SPF. The forecast variables are real GDP growth, CPI inflation, and unemployment. The conditioning variables are the federal funds rate, the 3-month Treasury bill, and the 10-year Treasury yield.

The empirical work has three parts:

- RMSE comparisons with one-sided Diebold–Mariano tests (Table 2).
- Regressions of forecast revisions on the lagged realized FOMC rate change (eq. 3, Table 3).
- Absorption regressions (Tables 4–6) and fidelity regressions (Tables 7–9). Each controls for an NBER recession dummy; the fidelity regressions also control for the ex-post forecast error of the conditioning rate.

The main conclusions are:

- Macroeconomic and interest-rate forecasts revise together.
- Interest-rate revisions generally do not predict macroeconomic forecast errors.
- The forecasts therefore "appear to efficiently incorporate" interest-rate projections.
- There is some evidence of inefficiency in the Greenbook's unemployment forecasts.
- There is more evidence of inefficiency across interest rates, especially for the 10-year yield in the private-sector forecasts.

## 2. Overall assessment

The question is relevant to monetary policy. Policymakers use conditional forecasts, the Greenbook was for long periods conditioned on a policy assumption rather than a forecast of policy, and the literature has treated this issue only partially (Faust & Wright 2008; Clark & McCracken 2014). The regressions are simple, transparent, and easy to replicate. Assembling comparable Greenbook, Blue Chip, and SPF revisions is useful.

However, the manuscript does not yet deliver what its title and abstract promise: a framework for evaluating *conditionality*. My concerns fall under five headings:

- **(a)** Neither criterion is linked to a formal definition of a conditional forecast. Absorption is uninformative about conditioning. Fidelity is a standard Nordhaus/Mincer–Zarnowitz-type efficiency test with a particular regressor.
- **(b)** The fidelity specification, especially the control for the ex-post interest-rate error, is not derived. Under plausible conditions it is misspecified.
- **(c)** Several empirical design choices, including controls, timing, and regime changes in the Greenbook's policy assumption, make the estimates hard to interpret.
- **(d)** The headline conclusion of "no strong evidence of systematic biases" is not well supported. Power is low, there is no multiple-testing or joint-testing discipline, and several sizeable, significant rejections in Tables 8–9 are downplayed.
- **(e)** The paper is very brief. Key details are missing on sampling, revision definitions, and HAC bandwidths, and several motivating claims, notably on Romer & Romer, are never followed up.

My recommendation is a **major revision**. The paper needs a formal framework and a substantially more careful empirical implementation before it can support its conclusions.

## 3. Major comments

### 3.1 The conceptual framework needs a model of what "conditional" means

Section 2 defines the two criteria verbally and via two moment conditions, but never writes down a data-generating process or a definition of a conditional forecast. This matters because conditioning can mean at least three different things:

- **(i)** An unconditional forecast in which the forecaster's own best guess of rates is one element.
- **(ii)** A forecast conditional on an *assumed* path that the forecaster may not believe. This is the Greenbook's flat or random-walk funds-rate assumption for much of the sample (Reifschneider et al. 1997, cited on p. 1 and p. 7).
- **(iii)** A forecast conditional on market-implied paths.

The null hypotheses, and the correct controls, differ across these cases.

To illustrate, suppose \(y_{x,t+h} = a + b\,y_{f,t+h} + u_{t+h}\) and the forecaster conditions on an assumed path \(\hat y_{f}\). Then \(e_x = b\,e_f + \varepsilon\), and fidelity amounts to \(\varepsilon \perp \Delta \hat y_f\). In that stylized case, including \(e_f\) as a regressor (as in Tables 7–9) is appropriate. But the paper should derive this rather than assert it, and the stylized case already exposes problems discussed in 3.3.

Under case (i), if forecasts are efficient, any time-\(t\) information, including \(\Delta\hat y_f\), is orthogonal to \(e_x\). Fidelity then collapses to a standard efficiency test. The authors acknowledge this ("special cases of the Nordhaus (1987) tests," p. 2). A rejection then cannot be attributed to *conditioning* rather than generic inefficiency, and a non-rejection is not evidence of "faithful conditioning." The paper needs to explain what is distinctive about fidelity relative to existing efficiency tests and what alternative hypothesis it has power against.

I would encourage the authors to:

- state explicitly the class of models under which each null holds;
- state what alternatives (e.g., under-reaction of macro forecasts to rate revisions, or inconsistent pass-through) produce rejections;
- show in a simple simulation that the tests have power against those alternatives and correct size under the null.

### 3.2 Absorption is not informative about conditioning

The absorption null (eq. 1), \(E(\Delta \hat y_x \Delta \hat y_f \mid Z)=0\), will be rejected whenever common macroeconomic news moves both forecasts, whether or not the forecaster conditions on rates in any meaningful sense. The authors concede that "the relationship need not be causal" (p. 3) and that "the inference that one can draw from a rejection (or lack of rejection) of the absorption null is limited" (p. 4).

But then the criterion adds little, and the interpretation in Section 4 goes beyond it. For example, p. 7 reads the negative long-horizon GDP coefficients as "consistent with the empirical regularity that monetary policy changes act on the real economy with a lag." The positive short-horizon coefficients more plausibly reflect news about demand that raises both expected growth and expected rates. The pattern in Tables 4–6 is equally consistent with the forecaster simply updating on a common factor.

To make absorption informative, the authors could:

- isolate exogenous variation in the conditioning variable, for example by using high-frequency policy surprises (federal funds futures–based measures) in place of, or as instruments for, revisions to rate projections;
- benchmark the estimated elasticities against model-implied responses to a policy shock, such as a VAR or a large-scale model of the type the staff uses. That would turn absorption into a test of whether the *magnitude* of co-revision is consistent with a model of monetary transmission.

Also, eq. (1) as written is a conditional cross-moment, which is generally nonzero even under independence if means are nonzero. The regressions actually estimate a partial covariance/slope. The notation should match the estimator.

### 3.3 Specification of the fidelity regressions

**Only the same-horizon conditioning variable is used.** Tables 7–9 regress \(e_{x,t+h|t}\) on \(\Delta\hat y_{f,t+h|t}\) and \(e_{f,t+h|t}\). But the macro outcome at \(t+h\) depends on the whole path of rates between \(t\) and \(t+h\), and the paper itself stresses transmission lags. A properly conditioned forecast should satisfy orthogonality with respect to revisions at all horizons. The correct control is the vector of rate-path deviations, not only the one at \(t+h\). With only the \(t+h\) element:

- revisions at other horizons sit in the error term;
- these are highly correlated with the included revision;
- β therefore captures a mix of effects.

I suggest including the full revised path, or a low-dimensional summary such as level and slope, and testing jointly.

**The ex-post interest-rate error is endogenous.** Actual rates respond to macro shocks through the policy reaction function, so \(e_f\) is correlated with the macro innovation ε. When \(\Delta \hat y_f\) is itself correlated with \(e_f\), the bias in the coefficient on \(e_f\) contaminates β. This is precisely the Greenbook case, where an assumed flat path generates predictable rate errors. Non-rejection or rejection of β = 0 cannot then be cleanly interpreted. The authors should:

- discuss this issue explicitly;
- report the coefficient on \(e_f\), which is currently suppressed;
- show results without this control;
- consider restricting its coefficient using a model-based value.

**The NBER control uses information unavailable at the forecast date.** The fidelity regressions condition on \(\text{NBER}_{t+h}\), which is dated ex post. Efficiency does not imply orthogonality conditional on future realized states. If rate revisions predict future recessions, which is plausible, this control absorbs part of the very predictability the test is meant to detect. Results with \(\text{NBER}_t\) or without the control should be reported.

There is also an inconsistency in timing: eq. (3) uses \(\text{NBER}_t\), while Tables 4–9 use \(\text{NBER}_{t+h}\).

### 3.4 Greenbook policy assumptions changed over the sample

The paper notes that "for large portions of the sample" the Greenbook was conditioned on a flat or random-walk funds rate (pp. 1, 6–7). Yet all estimates pool 1984–2011.

- If the assumption changed, for instance toward a staff-projected path in later years, then the meaning of a "revision to the funds-rate projection" differs across regimes. Both absorption and fidelity should be estimated separately by regime. This is arguably the most interesting exercise the framework allows: did moving from an assumption to a projection change fidelity?
- The 2009–2011 zero-lower-bound period, when funds-rate revisions are near zero by construction, should be treated separately or excluded.
- Under a flat-rate assumption, the Greenbook "funds rate forecast" is not a forecast. Computing its RMSE and running DM tests against Blue Chip (Table 2), and then inferring that any informational advantage "is not future monetary policy" (p. 6), is conceptually problematic. The 0.30 current-quarter Greenbook funds-rate RMSE versus 0.15 for the 3-month bill in Table 2 is suggestive of exactly this.

### 3.5 Equation (3) and Table 3: controls and interpretation

**Conditioning on the other survey's revision.** This control mechanically affects the comparison across forecasters, which is the main purpose of the exercise.

- For the Greenbook, the regression controls for the Blue Chip revision. That revision itself responds to the FOMC action, so β measures the Greenbook's response *relative to* what is already reflected in Blue Chip.
- For the private forecasters, the regression controls for the Greenbook revision. The Greenbook was confidential, so private forecasters could not observe it. It serves only as a news proxy, and a different one.
- The conclusion that "Greenbook forecasts … react differently" (p. 6) may therefore partly reflect the asymmetric control set.

Please report results without the cross-survey control, and with a symmetric news proxy (e.g., data surprises).

**Realized FOMC changes are largely anticipated.** \(\Delta FFR_{t-1}\) is mostly expected, and the Greenbook is prepared *before* the meeting by staff who know the policy options. Only the surprise component should induce revisions. Using futures-based surprise measures would sharpen the interpretation.

**Notational inconsistency.** The text writes the lagged term as a revision (\(\gamma_2 \Delta\hat y^j_{t+h-1|t-1}\)). The Table 3 note writes it as a level (\(\gamma_2 \hat y^j_{t+h-1|t-1}\)). Please clarify which was estimated. Including the lagged level of the forecast would change the interpretation considerably.

**The note on timing needs elaboration.** Footnote 7's handling of cumulating FOMC actions and revisions between SPF dates should be described more fully.

### 3.6 Timing, overlap, and inference

The three surveys sample at different frequencies: about 8 per year for the Greenbook, 12 for Blue Chip, and 4 for the SPF. The Table 2 counts (224, 336, 112) confirm that multiple forecasts of the same target quarter enter the regressions. This raises several issues:

- **Definition of revisions.** It is unclear how \(\Delta\hat y_{t+h|t} = \hat y_{t+h|t}-\hat y_{t+h|t-1}\) is defined when \(t\) indexes meetings or months rather than quarters. Is the target quarter held fixed? When a new quarter starts, is the horizon re-indexed? Horizon "h" means different things across surveys. A precise data appendix is needed.
- **Serial correlation and effective sample size.** Forecast errors for the same target from successive vintages are highly dependent, and errors overlap across horizons. The Newey–West bandwidth is not reported. With strong overlap and small effective samples (especially for the SPF 10-year yield from 1992), standard HAC inference can be badly sized. Please report bandwidths. Consider bandwidths of at least h+1 quarters' worth of observations, fixed-b or other small-sample-robust inference, and a block bootstrap.
- **Comparability across surveys.** Differences in timing relative to data releases and FOMC meetings, which the authors acknowledge on p. 5, are central to cross-survey comparisons. A common-timing subsample, such as the Blue Chip survey closest to each SPF or Greenbook date, would help.

### 3.7 The conclusion understates the evidence against fidelity, and power is not assessed

The abstract and conclusion state there is "no strong evidence of systematic biases." Tables 7–9 contain many rejections, some large and concentrated in coherent patterns:

- **Table 8, SPF 10-year error on 3-month revisions.** All five horizons are significant at 5% (−0.07 to −0.57).
- **Table 9, 3-month and funds-rate errors on 10-year revisions.**
  - Blue Chip funds rate: 0.59, 0.84, 1.00 at h = 2–4.
  - SPF 3-month: 0.25, 0.47, 0.72 at h = 2–4.
  - Greenbook: 0.67 and 0.60 at h = 4.
  - These magnitudes are economically large.
- **Table 8, funds-rate errors on 3-month revisions.** Significant for both the Greenbook and Blue Chip at short horizons (≈0.4 at h = 0).
- **Table 9, Blue Chip GDP at h = 4.** −1.51 (s.e. 0.49).
- **Unemployment.** All coefficients are negative across surveys at longer horizons in Tables 7–9.

These patterns suggest that rate-to-rate coherence, especially between short and long rates, is a genuine weakness of the forecasts. The paper's own framework flags this, and it deserves more than the brief speculative discussion on pp. 8–9.

The macro-variable non-rejections need to be read against very large standard errors: roughly 0.4–0.6 for GDP and 0.3–0.7 for CPI per percentage-point revision. The tests cannot rule out economically meaningful inefficiencies. I recommend:

- reporting confidence intervals and discussing what magnitudes are ruled out;
- conducting joint tests across horizons, and across variables within a survey, for example Wald tests or multivariate approaches in the spirit of Sinclair et al. (2017) and Komunjer & Owyang (2012), which the paper cites;
- addressing multiple testing explicitly. There are roughly 200 coefficients in Tables 7–9, so isolated 10% rejections are expected by chance. Conversely, clustered rejections, as in Table 9's interest-rate rows, deserve emphasis.

**The magnitude on p. 8 appears inconsistent with the tables.** With a coefficient of about −0.23 (Table 7, h = 4) or −0.25 (Table 8), a 25 bp revision implies the unemployment forecast is about 6 bp too high, not "2–3 basis points." Please check the calculation or clarify the units.

### 3.8 Consensus versus individual forecasts

All private-sector results use consensus means. Averaging across forecasters who condition differently can generate or mask apparent inefficiency; Coibion & Gorodnichenko (2015), cited in the paper, show how consensus and individual tests can diverge. The SPF microdata are available. Panel versions of the absorption and fidelity tests would:

- strengthen the results;
- allow the authors to assess heterogeneity in how forecasters condition on rates;
- speak to the paper's motivation about which rate is the relevant conditioning variable.

### 3.9 Unfulfilled motivation

**Romer & Romer.** The introduction states that the framework "can speak to whether this informational advantage exists or not" (p. 2). The only related discussion is an inference from RMSEs of short-rate projections (p. 6), which is problematic for the reasons in 3.4. Either develop a test, for example whether Greenbook fidelity differs from private fidelity in ways implied by private information, or drop the claim.

**Which conditioning rate matters.** The introduction motivates the question of which interest rate is the relevant conditioning variable (p. 2), but the results never compare across the three rates to answer it. One could ask which rate's revisions best explain macro revisions conditional on the others, or run a horse race in a single regression including all three rate revisions. As it stands, the three rates enter in separate regressions despite near-collinearity of the funds rate and the 3-month bill (Tables 4–5 show near one-for-one co-movement). This makes the separate estimates hard to compare.

**The Greenbook accuracy puzzle.** The opening "puzzle"—that the Greenbook performs well despite a flat-rate assumption—is not revisited. A regime-split analysis (3.4) could address it directly.

## 4. Minor comments

1. **p. 4–5.** "10-year Treasury bill yield" should be Treasury note or bond yield. "as measured the consumer price index" is missing "by".
2. **Footnote 7.** "we control for on the revision" contains a typo.
3. **Significance wording (Table 2 and Tables 3–9).** "10 percent (∗) and 5 percent (∗∗) confidence interval / confidence level" should refer to significance levels.
4. **Table 2.**
   - The one-sided DM test only tests whether private forecasts are inferior. Please also report the reverse test, or two-sided tests, since the text claims parity.
   - Specify the HAC bandwidth.
   - Clarify that DM comparisons use a common sample of target dates; sample sizes differ across surveys.
5. **Footnote 4.** Please state which vintage is used for CPI (NSA versus SA, and whether seasonal-factor revisions matter) and for the unemployment rate (annual seasonal revisions are not always negligible). Please also report robustness to the advance or third GDP release.
6. **Footnote 5.** Full-sample results "available upon request" should be in an appendix, given the authors' own emphasis on sample sensitivity.
7. **Footnote 3.** Clarify the Greenbook sample end (the five-year lag) and the transition to the Tealbook in 2010.
8. **Controls vector \(Z\).** Section 2 says \(Z\) will be "described in detail later," but in practice it contains only the NBER dummy (and \(e_f\) for fidelity). Please justify the choice and report the coefficients on the controls.
9. **Asymmetry test (p. 8).** The positive-versus-negative revision regressions are described but not shown. Please include them in an appendix.
10. **Table 1.** Greenbook funds-rate data begin in 1981, Blue Chip in 1982m10. Please confirm that the 1984–2011 samples in Tables 4–9 are common across variables within each table.
11. **Interpretation of Table 4's 10-year elasticity.** The finding that the Greenbook 10-year elasticity to funds-rate revisions is much smaller (~0.3 versus ~0.75 for Blue Chip) is interesting. It could reflect the Greenbook's conditioning practice for long rates, such as rules linking long rates to the assumed policy path. A description of how the staff constructed financial assumptions would aid interpretation.
12. **References.**
    - Romer & Romer (2000) pages should be 429–457.
    - Sinclair, Stekler & Carnow (2017) volume/page information appears inconsistent; please check.
    - Clements, Joutz & Stekler (2007) and Dovern & Weisser (2011) list page ranges in the issue field.
    - Diebold & Mariano (1995) is listed but not cited in the text, only in the Table 2 note.
13. **Exposition.** The paper would benefit from a short section describing how each survey states its interest-rate assumptions to respondents or staff. For example, does Blue Chip ask for forecasts of rates, and does the Greenbook treat rates as assumptions or projections?

## 5. Conclusion

The paper raises a worthwhile question and offers easy-to-implement diagnostics. In its current form, however:

- the "framework" is two moment conditions without a model linking them to conditionality;
- the empirical specifications include controls that are hard to justify and may bias the key coefficient;
- the Greenbook's changing conditioning regime is not exploited;
- inference does not adequately account for overlap, low power, and multiplicity;
- the headline conclusion understates substantial evidence of incoherence among interest-rate projections.

A revised version should:

- formalize the tests and their power;
- use the full revised rate path;
- address endogeneity of the ex-post rate error and the look-ahead NBER control;
- split the sample by Greenbook regime;
- conduct joint tests;
- exploit individual SPF data;
- recalibrate the conclusions to what the evidence supports.

With these changes, the paper could make a useful contribution to the forecast-evaluation literature.