# Referee Report

**Manuscript:** "Short-term Planning, Monetary Policy, and Macroeconomic Persistence" (Gust, Herbst, and López-Salido; FEDS 2020-003)

---

## 1. Summary

The paper takes the finite-horizon (FH) planning framework of Woodford (2018) to U.S. data on per-capita output growth, GDP-deflator inflation, and the federal funds rate (1966Q1–2007Q4).

**Setup.** In the model:
- Agents make state-contingent plans over a horizon of *j* periods, where *j* is geometrically distributed with parameter ρ.
- Continuation values beyond the horizon are coarse.
- The intercepts of the marginal value functions are updated by constant-gain learning (γ for households, γ̃ for firms).
- The log-linearized equilibrium splits into two blocks:
  - a forward-looking "cycle" block with discounting ρ (eq. 15);
  - a backward-looking "trend" block driven by past cyclical outcomes (eq. 19).

**Extensions to Woodford (2018).** The authors:
- allow the policy-rule intercept to respond differently to trends (φ̄π, φ̄y);
- derive a modified Taylor principle (eq. 20) and closed-form trend matrices;
- estimate several variants by SMC.

**Comparison set.** The variants are compared on log marginal data density (MDD) against:
- a canonical three-equation NK model;
- an NK model with exogenous AR(1) trends;
- a hybrid NK model with habits and indexation;
- the Angeletos–Lian (2018) / Gabaix (2018) reduced form;
- representative-agent FH models with common horizon *k*.

**Main findings.**
- ρ ≈ 0.5, so roughly half of agents plan only within the current quarter.
- γ ≈ 0.1, so updating is slow.
- Policy responds roughly twice as strongly to trend inflation as to cyclical inflation.
- FH-φ̄ (log MDD −714.6) beats Forward (−753.6), Hybrid (−734.8), and Angeletos–Lian (−729.2), and nearly matches Exog. Trends (−712.5).
- The model's trend inflation resembles survey-based long-run expectations.
- A representative-agent FH model with *k* = 1 fits best of all (−710.6).

**Overall assessment.** This is, to my knowledge, the first full-information estimation of the Woodford FH model. That is a useful and timely contribution to the behavioral-macro literature, which has relied largely on calibration. The paper is clearly motivated, and the trend–cycle decomposition is an attractive feature.

However, I have concerns in four areas:
1. how much of the model's persistence is genuinely endogenous;
2. whether the benchmarks are competitive;
3. the attribution of the fit gain to finite horizons as opposed to adaptive learning or a flexible policy intercept;
4. several internal inconsistencies in reported numbers.

I view the paper as promising but in need of a major revision.

---

## 2. Major Comments

### 2.1 How much persistence is endogenous?

The paper's central claim (abstract; Introduction; Section 3.2) is that the FH model generates persistence endogenously, without habits or indexation. The estimates in Table 3 qualify this claim considerably.

**Shock persistence remains high.** In the FH models, the exogenous processes remain extremely persistent:
- ρξ = 0.97–0.98;
- ρi\* = 0.97.

In the Forward model, by contrast, ρi\* = 0.71. Relative to the canonical model, persistence appears to have been *reallocated* from the supply shock (0.99 → 0.53) to the monetary shock (0.71 → 0.97), rather than eliminated.

**Policy shocks drive the trend narrative.** The shock decomposition (Section 5.6, Fig. 9) attributes the early-1970s rise in trend inflation and the 1980s disinflation largely to persistent non-systematic policy shocks. Fig. 8 shows i\*ₜ is positive or negative for runs of a decade. A highly persistent i\* is observationally close to a drifting inflation target or intercept, which is precisely the kind of exogenous trend the paper argues it avoids (Introduction, p. 2).

**Requested analyses.** To substantiate the claim, I suggest:

- **(a) Restricted persistence.** Re-estimate with exogenous persistence restricted (e.g., i.i.d. or moderately persistent shocks, or a common tight prior on ρξ, ρi\*). Report the MDD and implied autocorrelations.
- **(b) Spectral decomposition.** Report the model-implied spectral density or low-frequency variance decomposition, splitting the contribution of shock persistence from the learning mechanism (e.g., set γ → 0 holding shocks fixed).
- **(c) Persistence of the trend block.** Report the eigenvalues of Λ + (1−ρ)γQ at the posterior mean. With γ ≈ 0.11, the half-life implied by the (1−γ) component alone is only about six quarters. It is not obvious that the trend block itself delivers the very low-frequency movement shown in Fig. 5.

### 2.2 Competitiveness of the benchmarks

The headline ranking depends on how competitive the alternatives are. Several benchmarks look under-specified or poorly estimated.

**Forward and Hybrid NK.**
- Neither has interest-rate smoothing or a time-varying intercept. Both are standard in the RE models "commonly used in empirical applications."
- Footnote 12 states that a lagged-rate rule fits worse *for the FH model*. The FH-φ̄ rule nonetheless has a time-varying intercept that responds to slow-moving π̄ₜ. That intercept may itself be a major source of fit.
- A fair comparison would give the RE models comparable flexibility, e.g., interest smoothing and/or a drifting inflation-target shock.
- Note that the gain from FH-baseline to FH-φ̄ (~11 log points) is driven entirely by the policy rule. This suggests the rule specification matters a great deal.

**Hybrid NK posterior.**
- The indexation parameter is essentially zero: *a* = 0.98, so indexation 1−*a* = 0.02.
- κ = 0.00.
- Effective draws are very low (Table A-7: N_eff = 35 for σξ, 82 for ρξ, 87 for ν), suggesting the sampler may not have converged.
- Equation (34) also appears to omit σ.
- Please check this estimation carefully before using it to rank models.

**Exog. Trends.**
- The trend prior is described as "informative" (fn. 18), yet the posterior trend-inflation persistence is only ρ_π̄ = 0.78 (90% band 0.58–0.95). That is hardly a trend.
- κ is again estimated at 0.00, so the Phillips curve is essentially shut down.
- The paper also does not state precisely how the exogenous trends enter equations (4)–(6) with ρ = 1.
- Characterizing this model as "substantially more flexible" is therefore not convincing. Its MDD is also likely sensitive to the informative trend prior.
- A better-specified RE trend benchmark would strengthen the comparison: for instance, a random-walk inflation target entering the policy rule, as in the drifting-target literature (e.g., Ireland, 2007; Cogley, Primiceri, and Sargent, 2010).

**Missing benchmark: adaptive learning.** The key mechanism is constant-gain learning about a long-run object. The most natural competitor is therefore an infinite-horizon NK model with constant-gain adaptive learning (in the spirit of Milani, 2007; Slobodyan and Wouters, 2012; Eusepi and Preston, 2011). Comparing against Angeletos–Lian, whose variables are deviations from a fixed steady state, confounds two features:
- finite horizons, which drive ρ-discounting;
- learning-driven trends.

The paper itself notes (Section 6) that the FH advantage "reflects the endogenous persistence ... through slow moving trends." A model with learning but ρ = 1 is needed to isolate the contribution of finite horizons per se.

### 2.3 Identification and interpretation of ρ

**Sensitivity of ρ.** The estimate of ρ is not robust across specifications:
- 0.50 (FH-baseline);
- 0.46 (FH-φ̄);
- 0.69 (FH-γ̃).

It also interacts with γ and σ. Please report the joint posterior of (ρ, σ, κ), not only (ρ, γ) as in Fig. 2.

**The estimated σ is very high.** σ ≈ 3.6–3.7 is an intertemporal elasticity well above the prior mean of 2 and conventional values (σ is also mislabeled on p. 4 as "the inverse of relative risk aversion" — that is fine for CRRA, but worth flagging given the magnitude). It appears that ρ < 1 dampens the interest sensitivity of demand and a large σ offsets it. If so, the economic content of "ρ ≈ 0.5" for forward guidance depends heavily on this offset.

**The heterogeneity result undercuts the headline interpretation.** Table 4 shows that:
- a representative-agent model with *k* = 1 fits best of all models (−710.57), better even than Exog. Trends;
- *k* = 0 fits worse.

The abstract's interpretation — "about 50 percent ... planning horizons that include only the current quarter" — relies on the geometric distribution. The authors acknowledge (Section 5.7) that this distribution is rigid. Given that the best-fitting model is the representative-agent one:
- it should feature more prominently;
- its equations should be written out;
- its parameter estimates should be reported;
- the abstract's quantitative statements about horizon distributions should be softened.

A more flexible horizon distribution (e.g., a two-point mixture, or separate ρ for households and firms) would be informative.

**Dependence on maintained assumptions.** The paper says (Section 3.1) that the model's restrictions "preclude confounding of trend and cycle." This is true, but identification of the trend–cycle split rests entirely on maintained structural restrictions with only three observables. Two additions would help:
- a discussion of what features of the data pin down ρ separately from γ and the shock persistences;
- a prior–posterior sensitivity exercise.

### 2.4 The policy rule and the Taylor principle

**Inconsistency in Section 2.3.** The text states that when φ̄ = φ "the intercept is a constant." In fact īₜ = φπ π̄ₜ + φy ȳₜ remains time-varying; it is the rule *in levels* that reduces to eq. (3). Please correct this.

**Cyclical inflation response below one.** The estimated cyclical inflation coefficient is ≈ 0.94–1.07, while φ̄π ≈ 2.09. The modified Taylor principle (20) holds because ρ < 1. This deserves discussion:
- Taken literally, the result says the Fed responded less than one-for-one to cyclical inflation over 1966–2007.
- Many readers will contrast this with the regime-change literature.

**Single policy regime.** A single policy rule over 1966–2007 is a strong assumption. The FH mechanism plus a persistent policy shock may be substituting for a regime change around 1979–82. Fig. 3 shows the FH advantage emerging precisely from 1979. Subsample estimates are needed, for example:
- pre-1979 vs. post-1984;
- post-1984 alone.

### 2.5 External validation

**Survey comparison.** The comparison with survey-based long-run inflation expectations (Fig. 5, bottom panel) is a nice idea, but it is underdeveloped.
- The panel starts in 1984, although the FRB/US series (PTR) is constructed back to the 1960s (fn. 19). The 1970s rise is the most informative episode for the mechanism and should be shown.
- Please report quantitative fit statistics (correlation, RMSE).
- Consider either using the survey series as an observable or treating it explicitly as an out-of-sample test.

**Conceptual mapping.** It is not obvious that π̄ₜ equals agents' long-horizon inflation *forecast* within the FH model:
- agents with horizon *j* forecast using the model within their horizon;
- beyond that horizon, their expectations are embedded in a value-function intercept.

Please clarify what survey object π̄ₜ should correspond to.

**CBO output gap.** The comparison (Fig. 7) states that the CBO gap was below potential "for most of the 1990–2007 period." Please verify this against the vintage used. Current CBO estimates show positive gaps in the late 1990s and mid-2000s.

### 2.6 Mechanism behind the shock decomposition

Section 5.6 states that by the mid-1970s "the predominant force pushing up trend inflation is weakness in aggregate demand." This is counterintuitive and needs to be explained with impulse responses of trend variables to a demand shock.

From eq. (9), vᵉˢᵗ = yₜ − ξₜ + σπₜ. A negative ξ shock can therefore *raise* the household value-function intercept if output falls by less than ξ. Is this the operative channel? If so, it is a substantive and testable implication of the model and should be highlighted rather than left implicit.

**Supply shock scaling.** The supply-shock standard deviations are very large:
- σy\* ≈ 6 in FH-baseline and FH-φ̄;
- σy\* ≈ 17 in FH-γ̃.

These lie in the far tail of the prior (Appendix C). This presumably reflects κ ≈ 0.01–0.04 scaling y\* into inflation. A cost-push parameterization would make the magnitudes interpretable and might improve sampler behavior.

### 2.7 Numerical inconsistencies

Several reported numbers do not match the tables. These matter because they are used in the paper's headline claims.

**Posterior odds (Section 5.2).**
- The FH-φ̄ vs. Forward log-MDD gap is 39.0, not "about 20 to 30 log points." The FH-model gaps range from 27.9 to 39.0.
- The implied posterior odds are e³⁹ ≈ 9×10¹⁶, not "eight trillion."

**Forward-guidance arithmetic (Section 5.1).**
- With βρ ≈ 0.4975, the sum (1 − (βρ)⁹)/(1 − βρ) ≈ 2, not 1. The attenuation is therefore about 4.5×, not 9×.
- Nine terms correspond to the current quarter plus eight future quarters, not "eight consecutive quarters."
- This calculation also ignores the trend response, which the paper elsewhere stresses.

**Policy response in the Forward model (Section 5.1).** The text says the inflation response is "about 1.5 in the canonical model." Table 3 reports 2.14 for Forward and 1.57 for Exog. Trends.

**Representative-agent fit (Section 5.7).** The text says the MDD is "slightly lower" for the *k* = 1 model. It is higher (−710.57 vs. −714.59), as the subsequent clause correctly implies.

**Hump shape.** Section 3.2 emphasizes hump-shaped output responses. In the estimated model (Fig. 4), output's decline "after one year [is] on par with the initial fall," i.e., not clearly hump-shaped. In addition:
- the policy-rate response is small and changes sign within the plotted band;
- the inflation units (quarterly vs. annualized) are not stated.

Please reconcile the calibrated and estimated dynamics and compare them explicitly with VAR evidence.

---

## 3. Additional Comments

1. **Data choices.**
   - **Population series.** CNP16OV has well-known level breaks from population-control adjustments. These matter for per-capita growth; please smooth the series or discuss its effect.
   - **Absence of measurement error.** With three shocks and three observables, the absence of measurement error makes the model exactly singular-free but potentially fragile. Report robustness to adding measurement error.
   - **Sample end.** The sample ends in 2007, while the paper is motivated by the forward-guidance puzzle. At minimum, discuss how the model would handle the ZLB period. Ideally, provide some evidence on post-2008 forward-guidance episodes.

2. **Priors.**
   - The κ prior (Gamma, mean 0.05, s.d. 0.10) places substantial mass near zero. Several models hit κ ≈ 0.00. Please show prior sensitivity.
   - The Exog. Trends prior is informative and may drive its MDD (see 2.2).
   - MDD comparisons are known to be prior-sensitive, so a sensitivity table would strengthen the conclusions.

3. **Cycle–trend recursion.** The result that the cycle is independent of φ̄ and of beliefs about trends (Section 3.1) is striking and deserves more economic discussion, especially its implication for long-run forward guidance. As I understand it, in this model announcements about long-run policy affect outcomes only through the trend-learning channel.

4. **Common horizon across sectors.** Households and firms share a common ρ (ωⱼ = ω̃ⱼ). Given that γ and γ̃ are allowed to differ, it is natural to test separate horizons as well.

5. **Expanding-sample MDD (Fig. 3).** This plot is informative. Analogous plots for FH-φ̄ vs. Exog. Trends and vs. Hybrid NK would show where each model wins.

---

## 4. Presentation and Typos

- **Notation.**
  - α denotes both the Calvo parameter and ν/(1−ν) in eq. (34).
  - ρ is reused in the Angeletos–Lian equations.
  - Footnote 9 defines ỹ to include −ξ, while eq. (15) defines x̃ = (ỹ − ξ, π̃)′. Please unify the definitions.
- **Equation typos.**
  - Eq. (21) should use φ̄π and φ̄y.
  - Appendix A.1: "δ = 1 + σ(φy + κσπ)" presumably means κφπ.
  - Appendix A.2: "φ pi".
  - Section 4.1: "φγ" should be φy.
- **Section 2.3.** The sentence beginning "we allow for the possibility that monetary policy responds more aggressively..." is garbled and should be rewritten.
- **Figure 1.** The note labels both Forward and Small Gain as green; the text says Small Gain is orange. Footnote 13 should state γ̃.
- **Figure 8.** The panel order (ξ, i\*, y\*) does not match the text's reference to the "middle panel" for supply.
- **Section 5.5.** The sentence "monetary policy was tightening in the years leading up to the Great Recession but remained relatively accommodative" is self-contradictory.
- **Table entries.** Report more digits where entries round to 0.00 (κ in several models). Minor discrepancies in MDD standard deviations between Tables 3 and 5 (e.g., 0.08 vs. 0.09; 0.17 vs. 0.18) should be reconciled.
- **Table 1.** Clarify the Inverse Gamma parameterization; "Par(1) = 1, Par(2) = 4" is listed under a header that refers to mean and s.d. for the other distributions.
- **Minor typos.** "flexibilty," "seperated," "distribituion," "Macroeconmic."

---

## 5. Recommendation

**Major revision.** The paper makes a worthwhile empirical contribution by estimating the Woodford FH model and documenting its strong fit relative to standard small-scale NK models. To support its central claims, the revision needs to:

- (i) quantify how much persistence is endogenous versus inherited from near-unit-root shocks;
- (ii) compare against stronger and properly estimated benchmarks, notably RE models with drifting targets or interest smoothing and NK models with adaptive learning but infinite horizons;
- (iii) reconcile the heterogeneous-horizon interpretation with the superior fit of the representative-agent *k* = 1 model;
- (iv) correct the numerical inconsistencies listed in Section 2.7.

With these additions, the paper would make a convincing case that finite-horizon planning, rather than learning or policy-rule flexibility alone, is what the aggregate data favor.