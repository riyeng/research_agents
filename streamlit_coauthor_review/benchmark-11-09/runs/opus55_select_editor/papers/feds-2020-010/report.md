# exp-12 review: COMPLETE

Run: 20261107_015610_0908570ae5
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

The paper's core contribution is sound and useful. It gives a closed-form, simulation-validated expression showing that LP point estimates in short, persistent samples are biased by a weighted sum of the entire impulse response, so that LPs are 'not local'. The weaknesses lie in the claims built on that result. The bias correction is applied in a controls-based application for which it was not derived, and the controls algebra in the appendix contains sign and inverse errors. The correction is evaluated only by its mean, with no variance or MSE evidence. The recommendation to prefer VARs is untested. The headline prevalence and 'iid' framing need scoping to high persistence and estimated intercepts. All reviewers judge these repairable within the current project, at repair scope 2.

## Rationale

All three reviewers (Econometrician, Theorist, Historian) completed both debate rounds and returned POST assessments. All three independently reached RESUBMIT with repair scope 2. No issue was retracted.

SOUNDNESS OF THE CORE. The central contribution holds up. In the no-controls design with an observed iid shock and a persistent AR outcome, eq. (6) writes LP bias at horizon h as minus a triangular-weighted sum of the whole impulse response. Fig. 4(a) shows the formula is nearly exact against Monte Carlo means. Reviewers re-derived eq. (6) from the footnote-7 moments. Two reviewers also showed that the omitted second-order ratio terms cancel at leading order for iid shocks (I000009, I000017, both narrowed to wording or rigor points). The paper does not state this, but it explains the good fit. The non-locality interpretation and the panel-invariance result (eq. 12) follow transparently. The block-bootstrap Monte Carlo finding is shown, though its explanation is not tested.

SOUNDNESS OF WHAT IS BUILT ON THE CORE. The current problems are concentrated in claims layered on top of eq. (6).

(a) Application with controls. The abstract's empirical headline says 'the bias correction can be large', but this rests on Sec. 6. That section uses LPs with four lags of four variables, while the correction (I−M_{T,H})^{-1} was derived and simulated only for LPs without controls (Figs. 5–6 captions). I000001, I000011 and I000021 are flagged as duplicates by all three reviewers. Supporting arguments A000002 and A000004 make a structural point: with controls, Appendix A routes the shock coefficient's bias through Ψ_h and through the control-coefficient paths. A map acting on θ alone cannot represent that. Fig. 4(b) already shows the first-order expression overstating the bias with controls. Sec. 6 does not say how the correction was computed and shows no bands. No reviewer contested this cluster.

(b) Appendix A algebra. I000012 and I000023 report sign errors in (19), (24) and (25), and a Ψ_h versus Ψ_h^{-1} slip in (26). Two reviewers re-derived these independently (A000001, A000006). As printed, (26) does not nest (6), contrary to the text. The errors are probably typographical, but the appendix is the only analytic support for the controls case. Severity is limited for the core result and larger for the application.

(c) Mean-only evaluation of the correction. I000020 was narrowed after debate. The original challenge A000003 addressed the earlier version, so it is historical. Together with I000002, I000010 and I000015, the current proposition is not that the 'on average' claim is false. It is that no variance, RMSE or sensitivity to H is reported, even though the correction is a fixed linear map that rescales both signal and noise. Truncation at an ad hoc H likely drives the residual bias, and the spectral-radius and H-growth claims are unproven. The reviewers' illustrative numbers (row sums of M around 0.25–0.45; LP slope s.d. of roughly 1–1.4 in the paper's DGP) are their own calculations, not manuscript results. They show the MSE ranking is genuinely open, not that it goes against the correction.

(d) VAR recommendation. I000003, I000014 and I000022 are duplicates. The advice that researchers 'may prefer' VARs with 'well-understood, effective' bias correction is not tested on any DGP in the paper. The DGPs are correctly specified AR models, which favour VARs. The hedge 'may' limits severity but does not supply evidence.

(e) Scope and framing. I000004, I000013 and I000019 note that the survey records only T, while the bias is demonstrated mainly at ρ=0.99 in levels. 'Severely biased in sample sizes commonly found' therefore needs to be made conditional on high outcome persistence. I000027, supported by A000013 and A000014, argues that in the no-controls iid design the bias arises entirely from estimating the intercept, a Kendall/Nickell-type mechanism. On that reading, 'even if the right-hand-side variable is iid' needs the qualifier 'once an intercept or entity effect is estimated'. The paper should also benchmark against intercept-free or known-mean alternatives where these apply. Footnote 7 visibly attributes the bias terms to sample-mean cross-products, which supports this. The exact-unbiasedness argument for the intercept-free estimator is reviewer-derived and should be checked by the authors, not taken as established. The paper does cite Kendall and Nickell, which tempers the novelty complaint.

(f) Generalization claims. The panel 'results generalize' claim, the IV extension and the dependence of panel invariance on intercept structure are scoping points (I000007, I000016 narrowed, I000006, I000024). The IV result is formula-only, with no weak-instrument analysis. Remaining framing items are lower severity: the survey's selection and its 'increasingly' trend claims (I000005, I000030), the treatment of Kilian–Kim (I000025), the untested bootstrap explanation (I000008, I000026, I000018), the 'toward zero' wording (I000029), and the growth-cumulation documentation (I000028). The A000010 challenge was to an older version of I000028, which the originator then narrowed. I000031, on the Nickell attribution, was raised late and was not debated. It is a plausible minor attribution point and is not adjudicated here.

NOVELTY. The reviewers agree on medium theoretical novelty. Eq. (6) is a clean closed form and a bounded adaptation of Kendall-type algebra. They agree on medium empirical novelty: a survey of sample lengths plus Monte Carlo bias magnitudes are useful facts, limited by the survey design. They agree on low methodological novelty: a truncated linear inversion that is partial by the authors' own account. On policy novelty they split. One reviewer rated it medium, valuing the practitioner warning. Two rated it low, because the prescriptive advice (prefer VARs; apply the correction) is untested.

INSIGHT. All three rate insight medium. The non-locality framing explains three things: why controls help less at long horizons, why adding entities does not help, and why a block bootstrap underestimates the bias. Insight is held back because the paper does not isolate the intercept-estimation mechanism and does not relate the size of the bias to sampling dispersion.

REPAIR SCOPE. Level 2, unanimously. Several repairs are needed: a correct and simulated controls-case correction matched to Sec. 6; bias, variance and MSE results with H-sensitivity from existing draws; either a VAR comparator or a softened recommendation; scoping of the headline, panel and IV claims; and fixed appendix algebra. None requires new identification or a different paper.

VERDICT. The core bias result is sound and useful, so REJECT is not warranted. The empirical headline and the correction's practical recommendation are not yet supported, so ACCEPT is not warranted either. RESUBMIT.

## Author letter

Dear authors,

Thank you for a clear and useful paper. All three reviewers found the central result credible and valuable. Equation (6) expresses finite-sample LP bias at horizon h as a triangular-weighted sum of the whole impulse response, and it matches your Monte Carlo means closely in the no-controls design (Fig. 4a). The 'LPs are not local' interpretation and the panel-invariance result follow transparently and are memorable. Reviewers also appreciated that you state candidly that your correction is partial.

The revision needed concerns what is built on that core. In order of importance:

1. Correction in the controls-based application. Sec. 6 uses four lags of four variables as controls, but the correction (I−M_{T,H})^{-1} was derived and simulated only for LPs without controls. Your own Appendix A shows the with-controls expectation involves Ψ_h and the full coefficient vector. Reviewers argue this structure cannot be captured by a map acting only on the shock-coefficient path. Please derive the with-controls correction for the shock coefficient and validate it by Monte Carlo in a design resembling Sec. 6. Please also state exactly what was computed in Sec. 6, including whether correction precedes cumulation of the growth responses. Show uncertainty bands and sensitivity to H. Without this, the 'correction can be large' finding cannot be read as bias removal.

2. Appendix A algebra. Two reviewers independently re-derived (19)–(26) from your definitions. They find that (19), (24) and (25) need minus signs and that (26) should involve Ψ_h^{-1}. As printed, (26) with Ψ=I does not nest (6). Please correct this, and confirm that the corrected version underlies Fig. 4(b).

3. Bias–variance evidence. The figures support 'closer on average'. Practitioners also need to know whether θ̂_BC is more accurate in a given sample. Please report standard deviations and RMSE of θ̂_LS and θ̂_BC across horizons, and their sensitivity to H, using your existing Monte Carlo draws. Please also give a proof or reference for the spectral-radius claim and the H-growth claim, or remove them. Relatedly, reporting dispersion would let readers judge how 'severe' the mean bias is relative to sampling noise.

4. VAR recommendation. The paper advises that researchers may prefer VARs with bias correction, but it estimates no VAR. Your DGPs are correctly specified AR models, which favour VARs. Either compare LP, bias-corrected LP and (bias-corrected) VAR or AR impulse responses on the same DGPs, ideally including a misspecified one, or soften the recommendation substantially.

5. Mechanism and headline scope. Footnote 7 shows that the bias terms come from sample-mean cross-products. Reviewers argue that in the iid-shock, no-controls design the bias therefore stems from estimating the intercept for a persistent outcome, and that an intercept-free estimator may be unbiased there. Please state this mechanism explicitly and check that claim. Where applicable, benchmark against intercept-free or known-mean estimation. Qualify 'even if the right-hand-side variable is iid' accordingly. Likewise, make 'severely biased in sample sizes commonly found' conditional on high outcome persistence. Your survey records only T, your simulations are mainly at ρ=0.99 in levels, and your application uses growth rates. Moving ρ-sensitivity results into the main text, and recording the persistence or transformation of outcomes in the survey, would help.

6. Supporting extensions. Scope the panel result to independent, balanced panels with per-entity intercepts, and note how a pooled intercept or cross-sectional correlation would change it. Describe the link to Nickell (1981) as an analogy if that is what it is. Add IV simulations, including weak instruments, or restrict the IV claim to the algebraic result under your stated assumptions. Test the block-bootstrap explanation, for example by varying block length or using a residual or parametric bootstrap, or present it as conjecture.

7. Smaller points. Show the leading-order cancellation of the omitted O(T^{-1}) ratio-expansion terms rather than saying the formula 'performs well'. Document the survey's selection limits and either support or remove the 'increasingly' and causal statements about observed shocks and panels. Describe consistently what Kilian and Kim (2011) report on point-estimate bias. Refine 'biased toward zero' to reflect that eq. (6) does not bound the bias by |θ_h|.

We believe these revisions can be made within the current project, and we look forward to a revised version.

## Revision path

(1) Derive the with-controls bias correction for the shock coefficient from corrected Appendix A algebra: minus signs in (19), (24) and (25), and Ψ_h^{-1} in (26). Simulate it in a multi-variable, multi-lag design. Re-run Sec. 6 with the matching correction, state the order of correction and cumulation, and add bands and H-sensitivity. (2) From the existing Monte Carlo draws, report the standard deviation and RMSE of θ̂_LS and θ̂_BC by horizon and their sensitivity to H. Prove or drop the spectral-radius and H-growth claims. (3) Add VAR/AR comparators (bias-corrected and uncorrected) on the same DGPs, including a misspecified DGP, or soften the VAR recommendation. (4) State the intercept-estimation mechanism and benchmark against intercept-free or known-mean estimation where applicable. Qualify the 'even if iid' and 'commonly found' headlines as conditional on estimated intercepts and high persistence. Bring the ρ-sensitivity results into the main text. (5) Scope the panel result to per-entity intercepts and independent units, add IV simulations with weak instruments or restrict the IV claim, and test or soften the bootstrap explanation. (6) Make local fixes: show the omitted-term cancellation, document survey limits and the trend claims, characterize Kilian–Kim consistently, clarify the Nickell analogy, and refine the 'toward zero' wording.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The central descriptive claim (LP point estimates are biased toward zero in short samples with highly persistent stationary data) is credibly supported by simulations and a matching analytic approximation. The paper's added-value claims are less secure. The bias correction is only evaluated in means and only without controls, yet it is used in the controls-based application. The recommendation to prefer VARs is not supported by any comparison. The 'commonly found' framing is calibrated to a near-unit-root DGP not tied to the persistence of surveyed applications. The IV extension is derived only under restrictive assumptions and never simulated. These problems can be repaired within the same paper using the existing design plus additional simulations and derivations.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The bias expression adapts the Kendall/Shaman–Stine style first-order expansion to the LP ratio estimator, and the correction is a truncated linear-system inversion that the authors show is only partial. The specific cross-horizon representation is a useful, bounded extension rather than a new estimation or inference method. |
| empirical | MEDIUM | The survey of 71 LP applications documents the time-series length actually used, and the Monte Carlos quantify the bias under iid observed shocks, with controls, and in panels. The facts are useful, but the survey is informal, the simulations rely on standard tools, and the design does not tie persistence to the surveyed applications. |
| theoretical | LOW | The theory consists of a first-order Taylor approximation of the expected ratio of sample moments, with no formal error bounds, no uniformity in persistence, and no limit theory for the correction. |
| policy | MEDIUM | The finding is relevant guidance for applied macro practice: be wary of LP point estimates at moderate horizons in short samples. The accompanying advice to prefer VARs is not supported by any comparison in the paper, which limits the policy value. |

Insight: MEDIUM — The observation that LP bias at horizon h is a weighted average of the whole true impulse response, so LPs are 'not local' in small samples, is illuminating. It also explains why controls help less at long horizons and why the panel dimension does not help. The paper does not isolate the underlying mechanism, which is the finite-sample estimation of the intercept or mean of a persistent series. The role of persistence relative to T is also left implicit.
Repair scope: 2 — The core finding appears sound, but the paper needs substantial additional work inside the current design. It needs MSE and variance reporting for the correction, a correction and simulation for the controls case, a VAR/bias-corrected-VAR comparison (including under misspecification), IV simulations, and a clearer link between persistence, T and the surveyed applications. No new identification strategy is required.
Revision path: (1) Derive and evaluate the bias correction for LPs with controls (using Ψ_h in Appendix A), and apply to the application only a correction that matches the estimated specification. (2) Report bias, variance, RMSE and ideally coverage for LP, bias-corrected LP and bias-corrected VAR/AR-based impulse responses on the same DGPs, including at least one misspecified DGP, and either support or drop the 'prefer VARs' recommendation. (3) Show sensitivity of the correction to H and to noise in long-horizon plug-in estimates, and add uncertainty bands to the application. (4) Clarify the mechanism (intercept/mean estimation with persistent data), vary persistence and transformations (levels versus growth rates, unit-root cases), and calibrate claims about 'commonly found' samples to the persistence of surveyed series. (5) Add Monte Carlo evidence for the IV case and address the non-existence of moments for just-identified IV. (6) Document survey selection limits. (7) Either test the explanation for block-bootstrap failure or soften it.

### Theorist: OK

Verdict: RESUBMIT
The central analytic result, the closed-form bias of no-controls LP OLS with an iid observed shock, is correct as far as I can verify and is informative. Its extension to the settings that matter for the paper's practical claims is weak. The controls appendix has sign and inverse inconsistencies, and the application does not validate its correction. The IV and panel results are formula-only or restricted to independent homogeneous units. The bias correction is partial, truncated and evaluated only on means. The policy recommendation toward VARs and the framing of 'severe' bias are not supported by comparisons or by bias-versus-variance evidence. These are repairable within the same project, so I recommend resubmission rather than rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The Kendall-style ratio expansion and the linear correction (I−M)^{-1}θ_LS are simple and only partially effective. The correction is truncated at an ad hoc H, is not derived for the controls case used in the application, and has no variance analysis. Block-bootstrap bias correction is shown to fail, but the mechanism is not isolated. |
| empirical | MEDIUM | The survey of 71 LP papers documents sample lengths (median T≈95) and the prevalence of panel LPs, which is a new descriptive fact. The Monte Carlo evidence is on simple DGPs. The sample is crude, and the survey is not linked to the persistence of the LP dependent variables. |
| theoretical | MEDIUM | Eq. (6) is a clean, new-to-LP expression showing bias as a weighted sum of the whole impulse response. It yields interpretable implications (non-locality, shrinkage toward zero, panel invariance). It is a bounded extension of known autocorrelation-bias algebra, and the controls generalization is not correctly or fully worked out. |
| policy | LOW | The paper offers a warning to applied users and a recommendation to prefer bias-corrected VARs. That recommendation is not supported by any comparison, and the application is illustrative only, with no uncertainty bands. |

Insight: MEDIUM — The finding that the bias at h is a weighted average of the IRF at all horizons, and hence that finite-sample LPs are 'not local', gives real intuition. It also explains why the cross-section does not help and why controls help less at long horizons. The deeper source of the bias, which is estimation of the intercept/sample means of a persistent series, is not isolated. The bootstrap explanation is asserted rather than demonstrated.
Repair scope: 2 — The core derivation stands. Repair requires substantial work within the existing design. This includes correcting and completing the controls derivation and re-validating the application. It also needs a real treatment of the correction's truncation and variance, MSE-based and VAR-comparison simulations, and simulations or restricted claims for IV and panel settings. It does not require a different paper.
Revision path: (1) Fix the sign and inverse errors in Appendix A, state exactly which correction is used with controls, and test it by Monte Carlo (including the 4-lag, multi-variable setup of Sec. 6). (2) Analyze the correction's truncation at H, its sensitivity to H, its invertibility and variance, and report RMSE or sampling distributions alongside mean bias. (3) Either simulate a correctly and misspecified VAR with Kilian-type correction against LPs, or soften the VAR recommendation. (4) Add IV simulations with persistent endogenous regressors and weaker instruments, and panel simulations with cross-sectional correlation, time effects and heterogeneity, or restrict those claims. (5) Calibrate the DGP persistence and variable transformation to the surveyed applications and describe the survey's selection. (6) Clarify why the first-order approximation is accurate and diagnose the bootstrap failure experimentally.

### Historian: OK

Verdict: RESUBMIT
The central message—that LP estimates are materially biased toward zero at plausible small T and high persistence, and that the bias is cross-horizon dependent—is supported by the paper's own simulations and a transparent derivation. The contribution is incremental over Kendall/Nickell-type results and over Kilian–Kim, but it is useful. The paper overreaches in several places. It generalizes from a ρ = 0.99 calibration and a T-only survey to 'sample sizes commonly found'. It recommends VARs without simulating them. It evaluates the bias correction only by its mean. It applies a no-controls correction to a controls specification. It extends to IV with algebra only. Its appendix signs conflict with the main text. These are repairable within the same paper, so RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The bias expression is derived by a first-order Taylor/ratio-of-expectations argument that the authors say is similar to Kendall (1954) and Shaman–Stine (1988). The correction inverts a linear map built from that expression. It is a useful, easily applied adaptation, but it is incremental, truncated at an arbitrarily chosen H, and only partly effective in the authors' own simulations. |
| empirical | MEDIUM | The paper documents the sample-size distribution of applied LP work (median T ≈ 95) and shows through simulation that LP bias is large at those sizes, in panels and with controls. These are new, usable facts that are not trivial. The survey's selection and its coverage of what drives bias (persistence, controls, horizon) are limited. |
| theoretical | MEDIUM | The finding that finite-sample LP bias at horizon h is a (scaled) weighted sum of impulse responses at all other horizons, and so LPs are not 'local' in small samples, is a clean conceptual point. The panel and IV extensions are mostly mechanical corollaries, and the formal status of the approximation is thin. |
| policy | LOW | The practical implication is a caution to applied users and a suggestion to prefer bias-corrected VARs. The suggestion is not tested here, and the empirical illustration is a single monetary-policy example without uncertainty bands. |

Insight: MEDIUM — The paper explains why the bias arises: sample covariances of a persistent series are biased in proportion to autocovariances at other lags. This yields the non-locality insight and explains why controls help at short horizons but not long ones, and why panel width does not help. The explanation of bootstrap failure and the broad claim about the empirical literature are less well supported.
Repair scope: 2 — The core result is plausible and supported by simulation. Repair is substantial but stays within the current design. It requires reporting dispersion/MSE for the correction, a VAR comparator, IV simulations, a correction consistent with the application's control set, a better-grounded persistence/representativeness argument, corrected appendix algebra, and literature engagement. No new core model is needed.
Revision path: (1) Report the full sampling distribution (variance, MSE, coverage-relevant moments) of the bias-corrected estimator and compare with the VAR-based estimators (including Kilian-type correction) on the same DGPs, or drop the VAR recommendation. (2) State the formal status of the Taylor approximation: the order claims, when the omitted covariance terms cancel, and the near-unit-root regime. (3) Use the with-controls correction of Appendix A in Section 6, or show that the no-controls M is adequate for that specification. Add uncertainty bands and sensitivity to H. (4) Fix the sign inconsistencies between eqs. (6) and (19)/(24)–(26). (5) Add IV simulations, including weak instruments, if the IV claim is retained. (6) Calibrate the headline claim to persistence, controls and horizon. Document the survey's selection, and explain how the surveyed variables compare to the ρ = 0.9–0.99 designs. (7) Report what Kilian–Kim and other listed LP-small-sample papers (e.g., those in Appendix C) found, and test the block-bootstrap explanation with alternative block lengths or a parametric bootstrap.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The central descriptive and analytic claim holds up on my checks. In the no-controls design with iid observed shocks, LP estimates are biased toward zero at persistent, short-sample settings. Eq. (6) reproduces the sample-mean cross-product bias, the omitted second-order terms cancel to leading order, and simulations confirm the fit. The weaknesses are in what the paper builds on that result. The correction is derived and simulated only without controls, yet it is used in the controls-based application, and the controls algebra in Appendix A is inconsistent. The correction is judged only by means, with an ad hoc truncation and no variance or MSE evidence. The VAR recommendation, the IV result and the 'commonly found' framing are not backed by direct evidence. The panel invariance and the 'even with iid shocks' headline are scoped less carefully than the design allows. These are repairable within the same project, so the right outcome is RESUBMIT, not REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The correction (I−M_{T,H})^{-1}θ̂_LS is a fixed, data-independent linear map applied to LS estimates. It is truncated at an ad hoc H and is partial in the authors' own simulations. It is not derived or validated for the controls case, and it has no variance or MSE analysis. The ratio-of-expectations device is the Kendall/Shaman–Stine technique. This is a bounded, practical device, not a new estimation or inference method. |
| empirical | MEDIUM | The survey of 71 LP applications documents sample lengths (median T≈95). The Monte Carlos quantify large downward bias at those T for persistent AR processes, with and without controls and in panels. These are useful new facts from standard tools. Their reach is limited because the survey is non-random, records only T, and is not tied to the persistence of surveyed outcomes. |
| theoretical | MEDIUM | Eq. (6) is a closed-form first-order expression showing LP bias at horizon h as a triangular-weighted sum of the whole impulse response. It supports the 'not local' point and the panel invariance result, and it matches simulations closely in the no-controls design. It is a bounded adaptation of known Kendall-type algebra. Remainder control is absent, and the controls generalization in Appendix A is internally inconsistent. |
| policy | MEDIUM | The warning that LP point estimates at moderate horizons can be materially biased in short, persistent samples is relevant to applied macro practice. The accompanying advice to prefer VARs is untested here, and the application lacks bands and a matched correction. This limits the policy value. |

Insight: MEDIUM — The paper explains why the bias arises, and the explanation is clear and usable. Sample cross-moments of a persistent outcome are biased in proportion to autocovariances at other lags, so LP bias at h depends on the response at all horizons. This accounts for the weak role of controls at long horizons, for panel invariance, and for why bootstrap-based correction is ineffective. The paper does not identify estimation of the intercept or entity mean as the sole source of the bias in its own design, which would sharpen the message. It also does not separate the stationary-persistent mechanism from what applies to growth-rate outcomes.
Repair scope: 2 — The core bias result holds up on my checks. The repairs are substantial but fit within the current design. They are a correct and simulated controls-case correction, a variance/MSE and H-sensitivity analysis, a VAR comparator or a softened recommendation, IV and panel scoping, and calibration of the 'commonly found' claim. No new identification strategy is needed.
Revision path: (1) Fix the Appendix A signs and the Ψ_h versus Ψ_h^{-1} error, and derive the with-controls bias for the shock coefficient. This coefficient depends on the control-coefficient paths, because Ψ_h is non-diagonal when x_t contains lags of y. Simulate the corrected estimator in a multi-lag, multi-variable design, and state exactly what correction is used in Sec. 6 and whether correction precedes or follows cumulation of growth responses. (2) Report variance, RMSE and the H-sensitivity of LS and bias-corrected LP from the existing Monte Carlo draws. Add uncertainty bands in the application. (3) State that in the iid-shock, no-controls design the bias comes from estimating the intercept. Benchmark against an intercept-free or known-mean estimator and against shock lead/lag augmentation. (4) Either simulate bias-corrected VAR/AR impulse responses against LP on the same DGPs, including a misspecified one, or drop the VAR recommendation. (5) Calibrate persistence and transformation to the surveyed applications, with ρ and growth-rate cases in the main text. Qualify the 'commonly found' and 'increasingly' claims, and document the survey's selection limits. (6) Add IV simulations with weak instruments, scope the panel invariance claim to per-entity intercepts and independent units, and test or soften the block-bootstrap explanation. (7) Show the cancellation of the O(T^{-1}) ratio-expansion terms, and qualify the order statements near a unit root.

### Theorist: OK

Verdict: RESUBMIT
The central contribution holds. With persistent data and short samples, no-controls LP point estimates are biased by a weighted sum of the whole impulse response. I verified that eq. (6) follows from the stated moments, and that the neglected second-order ratio terms cancel for iid shocks, which explains the close fit in Fig. 4(a). Problems remain in the claims built on top of it. The controls appendix has verified sign and inverse errors (a minus is needed in (19), (24) and (25), and Ψ_h^{-1} in (26)), and the no-controls correction is applied to a controls specification in Sec. 6 without derivation or validation. The correction is assessed only in means, with ad hoc truncation, and the 'severe bias' framing is not compared to sampling dispersion. The VAR recommendation is untested, and the prevalence claim does not link surveyed persistence to the ρ=0.99 design. The IV and generalization claims are formula-only. These are repairable within the same project, so RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The correction (I−M_{T,H})^{-1}θ̂_LS is a deterministic linear inversion of the first-order bias map. It is truncated at an ad hoc H, partial by the authors' own admission, and derived only for the no-controls case. The Kendall-style ratio expansion is acknowledged to be standard. The block-bootstrap comparison is a modest diagnostic and its explanation is untested. |
| empirical | MEDIUM | The 71-paper survey of T (median about 95) and the Monte Carlo bias magnitudes at ρ=0.99, with and without controls and in panels, are useful new facts built with standard tools. The survey is informal. It records only T, so it is not tied to the persistence of the surveyed outcomes. |
| theoretical | MEDIUM | Eq. (6) is a clean closed form. Bias at horizon h is a triangular-weighted sum of the entire impulse response, so LPs are 'not local' in small samples. It also explains the panel invariance. I checked that the omitted second-order terms (variance of the denominator and its covariance with the numerator) cancel for iid shocks, which justifies the fit in Fig. 4(a). The result is a bounded adaptation of known autocorrelation-bias algebra. The controls generalization is misprinted, and the IV and panel cases are corollaries. |
| policy | LOW | The warning to applied users about short samples and persistent outcomes is useful. The prescriptive content is weakly supported. The VAR recommendation is untested, the correction is validated only in means, and the application has no bands and uses a correction not derived for its specification. |

Insight: MEDIUM — The cross-horizon weighting explains why LPs are not local, why controls help less at long horizons, and why more entities do not help. The deeper mechanism is left implicit. In the iid, no-controls design the entire bias comes from the estimated intercept (sample-mean cross-products). An intercept-free estimator is exactly unbiased under symmetric shocks, so the 'even if iid' framing hides that the bias is about demeaning a persistent outcome. The paper also never compares bias to sampling dispersion. In its own DGP, y has variance of about 100 and the LP slope has a standard deviation of roughly 1–1.4 at T=50–100. That is comparable to or larger than the mean bias plotted, so the practical meaning of 'severe' is not established (my calculation, not a paper result).
Repair scope: 2 — The core result survives. Repair is substantial but within the current design: correct and verify the controls derivation and simulate it, report variance/RMSE and sensitivity to H for the correction, and compare with VAR and simple intercept-free or lead/lag alternatives. It also requires scoping the panel and IV claims and tying the persistence calibration to the survey. No new identification strategy or different paper is needed.
Revision path: (1) Fix Appendix A. It needs a minus sign in (19), (24) and (25), and Ψ_h^{-1} in (26). Then state exactly which correction is used with controls, derive it, and Monte-Carlo it in the four-variable, four-lag design of Sec. 6. (2) Report bias, standard deviation and RMSE for LP and bias-corrected LP across horizons, with sensitivity to H, to show whether the correction improves accuracy and not only the mean. Prove or drop the spectral-radius and H-growth claims. (3) Say explicitly that the bias comes from estimating the intercept or entity effects with a persistent outcome. Benchmark against known-mean or intercept-free estimation and shock leads/lags, and show how the panel invariance depends on per-entity versus pooled intercepts. (4) Either simulate bias-corrected VAR/AR against LP on the same DGPs, including a misspecified one, or soften the VAR recommendation. (5) Link the persistence and transformation in the simulations to the surveyed applications, document survey selection, and soften the trend and causal claims the survey did not measure. (6) Add IV simulations (including weak instruments) or restrict the IV claim. In Sec. 6, state the order of correction and cumulation, add uncertainty bands, and reconcile the roughly 1 pp shift with eq. (6). (7) Test the block-bootstrap explanation with alternative block lengths or a parametric bootstrap, or soften it. Clarify Kilian–Kim's reported results.

### Historian: OK

Verdict: RESUBMIT
The core finding is credible and useful. In the no-controls iid-shock design, LP point estimates are biased toward a weighted average of the impulse response in short samples with persistent data, and a closed-form expression matches the simulations. The paper's added claims are less well supported. The correction is judged only on means, and is applied in a controls application where its derivation does not hold and the appendix algebra is inconsistent. The VAR advice is untested. The IV and panel extensions are formula-only or restricted. The 'commonly found' and trend framing exceeds what the survey measured. The positioning against Kilian–Kim and the Kendall/Nickell lineage is under-documented. These are repairable within the same project, so RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The bias expression adapts a Kendall/Shaman–Stine ratio-of-expectations expansion to the LP estimator. The correction (I−M_{T,H})^{-1}θ̂_LS is a truncated linear inversion that the authors show is only partial. The debate also showed that the same bias in the no-controls iid design comes from estimating an intercept, and that cheaper comparators (intercept-free or known-mean estimation) are not benchmarked. That leaves the method a bounded, easily applied adaptation, not a new estimation or inference method. |
| empirical | MEDIUM | The survey of 71 LP applications (median T≈95) and the Monte Carlos at T=50–200 give usable facts on how large LP point-estimate bias is in persistent short samples. This holds with iid observed shocks, with controls, and in panels. The survey is informal and records only T. The simulations are mostly at ρ=0.99, so the 'commonly found' framing and the trend claims are weaker than the underlying facts. |
| theoretical | MEDIUM | Eq. (6) writes finite-sample LP bias at horizon h as a triangular-weighted sum of the whole impulse response. This gives a clear non-locality result and explains the panel invariance. It is a bounded extension of known autocovariance-bias algebra. The formal status of the approximation is thin, and the controls generalization in Appendix A has sign and inverse errors that the debate confirmed. |
| policy | LOW | The practical warning to applied users is useful. The recommendation to prefer bias-corrected VARs rests on cited work, not on any comparison in the paper. The single application has no uncertainty bands and applies a no-controls correction to a controls specification. |

Insight: MEDIUM — The non-locality result is a memorable explanation of why LP bias spreads across horizons. It also accounts for why controls help less at long horizons and why adding entities does not help. The mechanism, estimating an intercept or mean for a persistent series, is not isolated. The bootstrap-failure story is asserted without a test. The reach to 'commonly found' samples and to current practice is not documented.
Repair scope: 2 — The central bias result stands. The paper needs substantial work inside its current design. This includes fixing and validating the controls derivation, reporting variance and MSE with sensitivity to H, a VAR comparator or a softened recommendation, IV simulations or restricted claims, a persistence-calibrated survey link, and a more accurate account of prior work and mechanism. No new identification strategy or different paper is needed.
Revision path: (1) Correct the Appendix A signs and the Ψ_h versus Ψ_h^{-1} slip. Derive and simulate the with-controls correction, and use a matching correction in Sec. 6 with uncertainty bands and H-sensitivity. State whether correction precedes cumulation of growth responses. (2) Report variance, RMSE and H-sensitivity of θ̂_BC and θ̂_LS from the existing Monte Carlo draws, and tone the claim down to 'closer on average' unless MSE supports more. (3) Either simulate LP, corrected LP and bias-corrected VAR on the same DGPs, including a misspecified one, or soften the VAR recommendation. State what the Kilian (1998) result shows in the ρ≈0.99, T=50–100 regime. (4) Document what Kilian–Kim (2011) report on sample sizes, DGPs and point-estimate bias, and reconcile the introduction's description with the Sec. 3.4 'similar results' statement. Say plainly that the bias arises from estimating an intercept for a persistent outcome, in the Kendall/Nickell lineage, and benchmark against intercept-free or known-mean alternatives. (5) Tie 'commonly found' to the persistence and transformation of surveyed outcomes, or scope the claim to high persistence. Remove or support the 'increasingly' and causal statements about observed shocks and panels. (6) Add IV simulations with weaker instruments, or restrict the IV claim to the algebraic result. (7) Test the bootstrap explanation with block-length variation or a residual bootstrap, or soften it.

## Current issue record

### I000001 / version 1

Originator: Econometrician; stance: MAINTAIN
The bias correction θ̂_BC=(I−M_{T,H})^{-1}θ̂_LS is derived (eqs. 7–9) and simulated (Figs. 5–6, captioned 'LPs without controls') only for the no-controls LP with an iid regressor. The empirical application (Sec. 6) applies the same correction to LPs with four lags of output growth, inflation, the funds rate and the shock as controls. Appendix A shows that with controls the expected estimator contains an additional factor Ψ_h (a weighted average of forecasting coefficients for x_t) that equals 1 only in the iid/no-controls case. Fig. 4(b) also shows the first-order approximation overstating the finite-sample mean with controls. Applying the no-controls matrix to a controls-based LP is therefore not justified by the paper's own derivation, and the 'large' correction in the application cannot be interpreted as bias removal.
The bias fix was built and tested for a simple regression with no control variables, but the real-data example uses many controls, where the paper's own appendix says the formula is different.
Severity: 6.0; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000002 / version 2

Originator: Econometrician; stance: MAINTAIN
The bias correction θ̂_BC=(I−M_{T,H})^{-1}θ̂_LS is evaluated only through Monte Carlo means. M_{T,H} is a known, data-independent matrix, so the mean of θ̂_BC is a linear transform of E[θ̂_LS]. The incompleteness in Figs. 5–6 therefore comes from truncation at an ad hoc H (20/25/50 for T=50/100/200), which drops the tail weights θ_{h+j} for h+j>H that are large when ρ=0.99, and from the first-order approximation error. It does not come from estimating θ. What is never assessed is dispersion: (I−M)^{-1} propagates sampling noise from long-horizon LPs, each based on T−h observations, to short horizons, and no variance, RMSE or sensitivity to H is reported. The authors concede that H 'clearly has an influence' and that there is no theory for choosing it. In the application (H=50, T≈160) the reported shift is driven by imprecise coefficients 'beyond the horizons shown', with no confidence bands. The application therefore cannot distinguish bias removal from added estimation noise, and the preference for the corrected estimator lacks bias–variance support.
The fix is shown to be right on average, but not to be more accurate in any one sample. It leans on noisy long-horizon estimates and an arbitrary cutoff, and the paper never checks whether it adds more noise than it removes.
Severity: 5.0; confidence: 6.3
Late: False; later valid response opportunities: 2

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
The paper concludes that researchers 'may prefer methods, such as VARs' with effective bias correction, but it never estimates impulse responses from a VAR or an AR model on the same DGPs. In the simulated AR(1)/AR(2) DGPs the VAR is correctly specified (including the lag order), which is the setting most favourable to VARs. Finite-sample bias of VAR-based responses with ρ=0.99 and T=50–100 is also non-trivial, and bias corrections of the Kilian type are imperfect near a unit root. The relevant comparison requires bias and variance/MSE for LP, bias-corrected LP and (bias-corrected) VAR, including under misspecification, since robustness to misspecification is the stated rationale for LPs. The advice to prefer VARs is therefore unsupported by the evidence presented.
The paper tells readers to use VARs instead, but never tests VARs against local projections in its own simulations.
Severity: 6.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
The headline claim is that LPs 'can be severely biased' in samples commonly found in applied work. This is shown for stationary, correctly specified AR DGPs with ρ=0.99 (a half-life of roughly 69 periods), with milder persistence only in appendix figures. The survey records T but not horizon length, persistence of the left-hand-side variable or its transformation. Many surveyed applications use growth rates, differences or panel outcomes that need not be nearly this persistent. The bias also arises from estimating an intercept (the sample mean of a persistent series) alongside an iid regressor. The paper does not isolate this mechanism, and the formula is not evaluated for unit-root, trending or differenced outcomes. The relevant quantity is persistence relative to T and h rather than T alone, so the link from 'median T≈95' to 'severe bias in commonly found samples' is an extrapolation. The results should be framed as conditional on high persistence of the outcome.
The bias is large for a very persistent series in a short sample, but the paper doesn't show how persistent the series in the surveyed studies actually are, so 'common' is overstated.
Severity: 5.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The literature survey uses the 100 'most relevant' Google Scholar citations of Jordà (2005), a ranking that weights citation counts and source and is neither random nor reproducible, and 71 papers are retained. T is summarised inconsistently (mean T when available, otherwise maximum T; whole-panel T used in some cases). The set includes non-macro or event-study applications. The authors argue the T measure is conservative, but no sensitivity (for example to dropping panels or using a median T) is shown. The statement that 'about half' use T<100 and that fewer than 6% use T≥300 is therefore a rough description of an unrepresentative sample.
The survey of how long the data are in LP papers relies on a non-random, loosely measured sample, so its numbers are only rough guides.
Severity: 3.0; confidence: 5.8
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The IV result (eqs. 13–15) is a first-order expansion of a ratio of sample covariances under restrictive assumptions (x_t=ε_t, z_t independent over time, no controls). It has no simulation evidence, and it claims the bias is 'identical to (6)'. For just-identified IV the exact finite-sample mean generally does not exist, and with a weak instrument the denominator cov-hat(z,ε) can be near zero, so a Taylor expansion of the expectation around the ratio of means is not justified. The claim that LP-IV 'can also be biased' in the same way and to the same degree is therefore only suggestive. Instrument strength is never a parameter of the analysis.
The claim that instrumental-variable local projections have the same bias is only a formula under simplified conditions, with no simulation and no discussion of weak instruments.
Severity: 4.0; confidence: 5.8
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
The panel result that I has 'absolutely no effect' on the bias is shown for independent entities with identical ρ, balanced panels, entity fixed effects and T=100 only, and it follows from averaging identical-in-expectation entity-level statistics. The authors assert that 'results generalize' to correlated cross-sections and, implicitly, to richer panel specifications (common intercepts, time effects, heterogeneity), but offer no derivation or simulation. Dependence of the bias on whether the intercept is estimated per entity versus pooled is not discussed. The claim should be scoped to the design analysed.
Adding more cross-sectional units doesn't help in the simple panel set-up studied, but the paper says this holds more generally without showing it.
Severity: 3.0; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
Section 3.4 claims the block bootstrap performs poorly because it 'destroys the autocorrelation across blocks' and hence underestimates the bias, and the introduction says this 'sheds light' on Kilian and Kim (2011). The only evidence is that the bootstrap-corrected means in Figs. 7–8 are close to the uncorrected ones. No bootstrap-implied bias is computed, block length is copied from another study without sensitivity, and a dynamics-preserving parametric or residual bootstrap is not considered. The link to eq. (6) is verbal rather than formal.
The explanation for why the bootstrap fixes little is plausible but is not tested.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: Econometrician; stance: MAINTAIN
The text says the omitted ratio-expansion terms are O(T^-1), the same order as the retained bias, and justifies dropping them only by 'in practice, equation (6) performs well'. In the iid-shock, no-controls design these terms actually cancel at leading order: the denominator-variance term and the numerator–denominator covariance term are both proportional to θ_h(κ−1)/T with opposite signs. This explains the close fit in Fig. 4(a). The paper does not show it, and the cancellation need not hold with controls (Fig. 4b fit deteriorates) or non-iid regressors. For ρ near 1 the bias is not O(1/T) in any useful sense, since the constants depend on Σ|θ_j|, which exceeds T. The order statements should be qualified or the cancellation shown.
The formula works because certain neglected terms cancel in the simple case, but the paper just says it works well. A short derivation would explain why, and show where it may stop holding.
Severity: 2.0; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000010 / version 1

Originator: Theorist; stance: MAINTAIN
The bias-corrected estimator θ_BC=(I−M_{T,H})^{-1}θ_LS closes the linear system at an arbitrary horizon H, so the corrected response at h≤H treats θ_{k}=0 for k>H. The paper's own motivation is highly persistent processes (ρ=0.99) in which responses beyond H are large and the bias weights decay only linearly. The truncation therefore omits a first-order part of the bias, which helps explain why the correction is incomplete. H is chosen ad hoc (20/25/50 for T=50/100/200, up to 40% of T), with no sensitivity analysis. The claims that the maximum eigenvalue of M is below one for any H<T−1 and that the correction is consistent when H grows slower than T are asserted without proof. Plugging in the noisy, biased θ_LS and applying (I−M)^{-1} propagates and may amplify long-horizon sampling error to short horizons. Only Monte Carlo means are reported, with no variance, RMSE or distribution.
The proposed fix ignores responses beyond a cutoff that is chosen arbitrarily, even though those distant responses matter most for persistent series. The authors also never show whether the fix adds noise.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Theorist; stance: MAINTAIN
The empirical application (Sec. 6) uses LPs with four lags of four variables as controls and a non-iid regressor set. The correction M_{T,H} was derived only for the no-controls, iid-shock case, and its use here is not specified. The controls generalization requires the matrix Ψ_h, which is never computed or simulated. Figure 4 shows that with controls the approximation already overstates the finite-sample bias, which implies over-correction. The application reports a 'large' correction (about 1 pp for output) with no confidence bands and no evidence that the corrected path is closer to truth in a comparable DGP. The correction is driven by estimated responses at horizons up to H=50 with T≈160, which are very imprecise.
The real-data example applies a correction that was worked out for a simpler case and is not shown to work in the richer setting. The claim that the correction is large therefore does not show that it is correct.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: Theorist; stance: MAINTAIN
Appendix A has internal sign and algebra inconsistencies. Eq. (19) writes a plus sign for the sample-mean term, but the sample variance subtracts it, and the next step (20) uses a minus. Eqs. (24)-(25) define Ψ_h and the normalized covariance with plus signs, whereas (20) and (22) imply minus signs. Eq. (26) then yields E[β̂]≈Ψ_h(β_h + (1/(T−h−1))Σ(...)) and is said to 'nest' (6), but with Ψ=I it gives a positive correction, contradicting the negative sign in (6). Eq. (23) shows an inverse of the bracket, but (26) multiplies by Ψ_h instead of Ψ_h^{-1}. Summation limits vary between T−h and T−h−1. The notation in (17) squares a vector and uses y_t rather than y_{t+h}. The controls case is described as 'easily generalizable', but as written it is not correct.
The appendix formulas for the case with control variables contradict the main-text formula and each other, so the claim that the main result carries over to controls is not currently verified.
Severity: 4.0; confidence: 9.0
Late: False; later valid response opportunities: 4

### I000013 / version 1

Originator: Theorist; stance: MAINTAIN
The headline that LPs are severely biased 'in sample sizes commonly found' combines two things that are not linked. One is a survey of T. The other is a Monte Carlo with a levels AR process at ρ=0.99 (with smaller-ρ checks only in the appendix). The survey does not record the dependent-variable transformation (levels vs growth vs long differences), persistence, horizon, controls, frequency (annual vs quarterly vs monthly), or whether time effects are used. Persistence per period differs sharply across these, and bias scales with the sum of the IRF over the sample window. The survey itself is the top-100 Google Scholar 'relevance' ranking, which is not representative, and T is summarized inconsistently (mean T or maximum T). The theory assumes strict covariance stationarity, while the motivating persistence is near-unit-root. Appendix results at ρ=0.95 and 0.90 are shown only as figures, with no numerical summary of how fast the bias declines with persistence.
The paper shows that LPs are biased for a near-unit-root series in short samples and that many studies use short samples. It does not show that those studies are using series of that persistence in that form, so how common the problem is remains unclear.
Severity: 5.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Theorist; stance: MAINTAIN
The paper concludes that VARs, with 'well-understood, effective methods for bias correction', may be preferable, but it presents no simulations of VAR-based impulse responses (corrected or not) against LPs. The DGPs are exactly AR(1)/AR(2), so a correctly specified VAR has an obvious advantage. The usual argument for LPs is robustness to misspecification, which is not examined. The VAR/AR estimators also suffer Kendall-type bias near ρ=0.99, and Kilian-type corrections are imperfect near unit roots. Similarly, the claim that the bias grows with persistence and is only partly offset by controls is judged by mean bias alone.
The advice to switch to VARs is not tested. The simulated data come from a model where the VAR is by construction correct, so the comparison would be tilted anyway.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Theorist; stance: MAINTAIN
Severity is judged by the Monte Carlo mean of θ̂ versus θ. No dispersion, RMSE, or coverage is shown, and inference is explicitly excluded. For persistent series in short samples, LP sampling variance at medium horizons can be large relative to the mean bias. Whether the bias is 'severe' for applied conclusions, and whether bias correction improves overall accuracy, therefore cannot be judged. The statement that bias in estimates implies biased standard errors is asserted without evidence.
The paper only shows how far the average estimate is off. Practitioners need to know how that compares to normal estimation noise, and whether the correction improves actual accuracy.
Severity: 4.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000016 / version 2

Originator: Theorist; stance: NARROW
The panel result (12) is derived for balanced, cross-sectionally independent entities with common dynamics and per-entity intercepts, and simulated only at T=100. Its invariance to I follows from entity-specific demeaning. With a pooled intercept the bias would shrink as I grows. The statements that results 'generalize' to correlated entities, richer panel specifications and 'general autocovariance structures' are asserted without derivation or simulation. The IV result (15) is a formula under x_t=ε_t and serially independent z_t, with no simulation. A ratio expansion is unjustified under weak instruments, and the just-identified ratio has no finite mean. The claims should be scoped to the designs analysed, with the dependence on intercept structure stated.
The panel and instrumental-variable claims hold in the simple setups studied, but the paper states they hold more generally without showing it, and the panel result depends on how the intercepts are set up.
Severity: 3.5; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000017 / version 2

Originator: Theorist; stance: NARROW
The text says the ratio expansion omits O(T^-1) terms of the same order as the retained bias and justifies this only by 'in practice, equation (6) performs well'. For iid shocks the two omitted terms (the variance of the denominator and the numerator–denominator covariance) cancel at leading order for any kurtosis, which explains the close fit in Fig. 4(a). The paper neither shows nor states this. The cancellation does not obviously hold with controls (the fit deteriorates in Fig. 4(b)), with non-iid regressors, or in the IV ratio. Near ρ=0.99 the constants depend on Σ|θ_j|, so the order language needs qualification.
The formula works because certain neglected terms cancel in the simple case. The paper should say so and be clear that this may not carry over to richer settings.
Severity: 2.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000018 / version 1

Originator: Theorist; stance: MAINTAIN
The bias in (6) arises from the sample-mean/intercept terms in the covariance and variance. The cross-term (1/n²)ΣεΣy is large when y is persistent. This is the same source as Kendall's autocorrelation bias. The paper does not isolate this as the mechanism, and so does not discuss obvious implications, such as whether estimating α_h versus known means, long-difference LPs, or leads/lags of the shock change the bias. The 'LPs are not local' interpretation is stated as a property of LPs, but any OLS regression with an intercept on a persistent outcome has this feature. The block-bootstrap explanation ('destroys autocorrelation across blocks') is asserted with 'Given equation (6) this is not surprising', yet eq. (6) is never applied to the bootstrap. No experiment varies block length or compares with a residual/parametric bootstrap, and the joint resampling of (y, ε) is not described.
The paper shows a formula but does not clearly identify the underlying reason, and its explanation for why bootstrap bias correction fails is plausible but untested.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: Historian; stance: MAINTAIN
The headline that LPs 'can be severely biased in sample sizes commonly found' in the literature links two things that were never measured together. The survey records only T (with inconsistent mean/maximum conventions for panels). The Monte Carlo is calibrated almost entirely at ρ = 0.99 (with ρ = 0.95/0.90 only in appendix figures). Bias magnitude depends on persistence, whether controls are included, and horizon, which the survey does not record. The authors' own application uses output growth and inflation, and many surveyed LPs likely use growth rates or differences. The statement that persistence is 'generally the case when researchers are interested in impulse responses' is asserted, not documented. The 100 papers are the 'most relevant' by Google Scholar, a ranking that includes citation counts and is not a representative sample.
The paper shows bias is large for a very persistent series at T around 100, and shows many papers have T around 100. It never shows that those papers' variables are as persistent as the simulations assume, so 'commonly severe' is not established.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000020 / version 2

Originator: Historian; stance: NARROW
The bias-corrected estimator θ̂_BC=(I−M_{T,H})^{-1}θ̂_LS is evaluated only through Monte Carlo means. The stated claim is about means ('closer … on average'), and the Monte Carlo supports that. The practical case for the correction needs a bias–variance comparison that is not reported. M_{T,H} depends only on (T,H), so θ̂_BC is a fixed linear map of θ̂_LS. It rescales the signal and the sampling noise by the same factor, and positively correlated neighbouring-horizon errors can be amplified. No standard deviation, RMSE or sensitivity to H is given, although the Monte Carlo draws exist, so it is unknown whether MSE improves. The residual bias in Figs. 5–6 likely reflects truncation at an ad hoc H (20/25/50), which drops large θ_k for k>H when ρ=0.99. The claims that the spectral radius of M is below one for any H<T−1 and that H must grow slower than T are asserted without proof, and the authors say there is no theory for choosing H.
The correction moves the average estimate closer to the truth, which the paper shows. It does not show whether any single estimate becomes more accurate or just noisier, and that is what a user of the correction needs to know.
Severity: 4.5; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000021 / version 1

Originator: Historian; stance: MAINTAIN
The empirical application includes four lags of controls (including the federal funds rate and the policy innovation), but the bias correction used in Section 6 is the no-controls matrix M_{T,H} of eqs. (7)–(9). The paper itself shows that with controls the approximation is 'somewhat above' the finite-sample truth (Fig. 4b) and that the with-controls expression has a different structure (Ψ_h in Appendix A). The reported corrections (about 15 bp for inflation, nearly 1 pp for output) are therefore not derived from the correct bias expression. They also depend on H = 50 and on poorly estimated long-horizon coefficients, with no confidence bands. The paper acknowledges the dependence on H 'by design'.
The real-data example corrects a regression that has control variables using a formula the paper derived for regressions without them, and it gives no uncertainty bands, so the claim that the correction is 'large' is not well supported.
Severity: 5.0; confidence: 6.8
Late: False; later valid response opportunities: 4

### I000022 / version 1

Originator: Historian; stance: MAINTAIN
The conclusion that researchers 'may prefer' VARs because they have 'well-understood, effective methods for bias correction' is not backed by any VAR simulation in the paper. The cited equivalence of LP and VAR population impulse responses (Plagborg-Møller and Wolf) does not imply equivalent small-sample bias, and VAR estimators are themselves biased in highly persistent (ρ = 0.99) short samples. The paper never reports VAR estimates, bias-corrected or not, on its own DGPs with an observed shock, so the comparative claim is unsupported.
The paper says VARs may be a better choice but never tests them on the same problem.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000023 / version 1

Originator: Historian; stance: MAINTAIN
The formal status of the first-order approximation is unclear. The text says all omitted Taylor terms are O(T^{-1}), while the bias itself is described as O(T^{-1}) times a sum of impulse-response terms. It also says the approximation omits O(T^{-1}) variance and covariance terms where Kendall's omits O(T^{-2}). It is not shown why the omitted terms are negligible relative to the bias retained, so near a unit root, where Σθ grows with T, the order argument gives no guarantee. Accuracy is supported only numerically, for Gaussian AR(1)/AR(2) with θ known, and is visibly worse with controls. Appendix A also has sign inconsistencies. Eq. (19) adds the second term although (20) subtracts it, and eqs. (24)–(26) enter the cross-horizon sums with a '+' sign whereas eq. (6) has '−'. Eq. (26) is nevertheless said to 'nest' eq. (6).
The key formula is accurate in the paper's simulations, but the argument for why it should be accurate is incomplete, and the appendix algebra contradicts the main text on signs.
Severity: 4.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000024 / version 1

Originator: Historian; stance: MAINTAIN
The IV extension is shown only algebraically, by repeating the ratio-of-expectations approximation with xt = ε_t iid and z_t iid and independent over time. No IV simulation is provided. The ratio of two sample covariances is a poor candidate for a first-order approximation when the denominator cov(z, ε) is weakly identified, since the omitted variance/covariance terms are then not small. The claim that results 'generalize' to richer instrument structures is asserted. The panel result (12) likewise assumes independent, identically structured entities and a balanced panel.
The claim that the bias carries over to instrumental-variable LPs is supported by a formula only, in a very simple setup where the approximation may fail in the cases that matter most.
Severity: 4.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000025 / version 2

Originator: Historian; stance: MAINTAIN
The research-gap framing is thinly anchored in the prior LP small-sample literature. The claim that application to short time series 'does not seem to have been anticipated in the early literature' rests on Jordà's own Monte Carlo sample sizes. Kilian–Kim (2011) is described in the introduction as concerned with confidence-interval coverage with shocks identified inside the LP. Sec. 3.4 then cites it as a precedent for the finding that block-bootstrap bias correction does little ('Similar to results reported by Kilian and Kim (2011)') and says the paper 'sheds light on why' it performs poorly. The manuscript never states what Kilian–Kim report on point-estimate bias, which sample sizes or DGPs they used, or whether they documented downward LP bias at small T. The status of eq. (6) as new, asserted 'to the best of our knowledge', and the claim that early work did not anticipate short samples both depend on this. Other LP methodology papers listed in Appendix C are not engaged in the main text, and the manuscript does not say whether any bears on small-sample bias.
The paper may overstate how much earlier work missed this problem. It describes the closest earlier small-sample LP study (Kilian–Kim) in two inconsistent ways and never says what that study found about bias.
Severity: 3.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000026 / version 1

Originator: Historian; stance: MAINTAIN
The explanation of why the block bootstrap fails (it 'destroys autocorrelation across blocks' and therefore underestimates the bias) is offered as a consequence of eq. (6) but is not tested. The same block length as Kilian–Kim is used, with no variation in block length, no residual or parametric (AR-fitted) bootstrap, and no demonstration linking the missing bias to the cross-horizon terms. The conclusion that the paper 'sheds light on why the bootstrap ... performs poorly' is therefore conjectural.
The paper offers a plausible reason the bootstrap does not fix the bias, but it does not check that reason with any experiment.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000027 / version 1

Originator: Econometrician; stance: MAINTAIN
In the paper's own no-controls, iid-shock design, the whole bias in eq. (6) comes from demeaning by the estimated intercept. Footnote 7 shows it directly: the bias terms are the cross-products of sample means, ε̄·ȳ_{t+h}, in the numerator, while the uncentred moment E[ε_t y_{t+h}]=θ_hσ² contributes none. The omitted second-order ratio terms (Var of the denominator and Cov of numerator and denominator) are both proportional to θ_h(κ−1)/T and cancel to leading order. Moreover, with symmetric iid ε and the independent noise ν, an intercept-free estimator Σε_t y_{t+h}/Σε_t² is exactly unbiased. Each term ε_tε_s (s≠t) and ε_t·(independent noise) has mean zero by sign symmetry with the denominator unchanged, and Σ_t E[ε_t²/D]=1 by exchangeability. The headline that LPs are severely biased 'even if the right-hand-side variable is iid' should therefore read: biased once a free intercept (or entity effect) is estimated for a very persistent outcome, a Nickell/Kendall mechanism rather than something intrinsic to LPs with iid shocks. The paper does not state this. It also does not benchmark its correction against the obvious cheaper alternatives in this design: omit the intercept when the shock has known mean zero, or add leads and lags of the observed shock as regressors to remove the non-strict-exogeneity component. These alternatives need not carry over to the panel, controls or growth-rate applications, but they are the natural comparators for the proposed correction.
In the paper's simple setup, the bias comes from estimating the average level of a very persistent series, not from local projections as such. If the shock has a known mean of zero, leaving out the intercept removes the bias, and the paper never compares its fix with simple alternatives like this.
Severity: 5.0; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000028 / version 2

Originator: Theorist; stance: NARROW
Sec. 6 runs LPs on output growth (y_{t+h}, not y_{t+h}−y_{t−1}) and cumulates the responses. The reported shift of about 1 pp is in the cumulated response. The paper does not state whether M_{T,H} is applied to the growth-LP coefficients before cumulation, nor does it show that the size of the shift is consistent with eq. (6) for this outcome. The correction relies on noisy estimated coefficients up to H=50 with T≈160, and no bands are shown. Because correction and cumulation are linear, the procedure can be coherent, but its transparency and interpretation are not established.
The real-data example corrects growth rates and then adds them up. The paper does not say in what order, or check that a shift of about 1 percentage point is what its own formula would imply.
Severity: 3.5; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000029 / version 1

Originator: Theorist; stance: MAINTAIN
The introduction states that if LP estimators across horizons share a sign (e.g. hump-shaped responses), least squares is biased toward zero at every horizon. Eq. (6) gives bias = −(weighted sum of θ_{h±j}) with weights summing to a sizeable fraction of the response mass. Same signs imply a negative bias for positive responses, but the magnitude is not bounded by θ_h. For horizons where θ_h is small relative to neighbouring or longer-horizon responses (early horizons of a hump-shaped response, or near sign changes), the bias can exceed θ_h in size and flip the sign of E[θ̂_h]. 'Toward zero' is therefore guaranteed only if θ_h is large relative to the weighted average of the other horizons. In general the statement should read 'downward in absolute value relative to a weighted average of the response', not shrinkage toward zero.
The paper says that when all responses share a sign, the estimates are pulled toward zero. Its own formula allows the pull to be strong enough to overshoot zero, for example at early horizons of a hump-shaped response.
Severity: 2.5; confidence: 4.0
Late: False; later valid response opportunities: 2

### I000030 / version 1

Originator: Historian; stance: MAINTAIN
Section 2 and the Introduction make several descriptive claims about the LP literature that the survey, as described, never measured. These include: (i) most surveyed papers 'use the increasingly popular strategy of using observed shocks'; (ii) observed shocks are 'difficult and costly' to construct 'and so the time series typically have short length'; (iii) LPs 'have become increasingly prevalent when researchers have a cross section'; and (iv) the LP setting has shifted 'over the past 15 years' away from Jordà (2005). The survey records only T, and the panel share (about two-thirds) in aggregate. It gives no tabulation by publication year, no coding of whether shocks are observed versus identified within the LP, and no cross-tabulation of T with shock type. The 'increasingly' and causal 'and so' statements are therefore asserted rather than shown. They carry the gap claim that Jordà's setting differs from current practice and that the iid-observed-shock design is the relevant one.
The paper says LP studies increasingly use observed shocks and panels, and that short samples result from costly shock construction. Its survey only recorded sample length, so these trend and cause claims are not backed by the data it collected.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000031 / version 1

Originator: Historian; stance: not yet stated
The panel section invokes Nickell (1981) as the source for the finding that the bias does not depend on the number of entities ('see Nickell (1981)'). Nickell's bias concerns a lagged dependent variable regressor with entity effects and fixed T. The paper's panel LP has an iid observed shock as the regressor, and the bias comes from entity-demeaning an outcome that is persistent. Eq. (12) shows invariance by averaging identical entity-level bias terms. The connection to Nickell is therefore an analogy through the shared fixed-T demeaning mechanism, not an application of his result. The text does not say so, and the invariance is specific to per-entity intercepts.
The paper cites a famous panel-bias paper for its panel result, but that earlier result is about a different regression. The link is by analogy and should be described that way.
Severity: 2.5; confidence: 4.5
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 16

Total tokens: 1483462

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
