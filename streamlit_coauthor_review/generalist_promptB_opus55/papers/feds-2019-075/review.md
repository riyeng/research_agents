# Referee Report on "In Search of Lost Time Aggregation" (Crawley, FEDS 2019-075)

## Summary

The paper revisits Working's (1960) observation that annually aggregating a process whose increments are serially uncorrelated at a higher frequency induces positive first-order autocorrelation in the annual first differences. It argues that the covariance-structure literature on income and consumption dynamics has ignored this, and uses Blundell, Pistaferri and Preston (2008, BPP) as the leading application.

The author embeds BPP's income and consumption processes in continuous time, with two assumptions:

- **Income:** permanent shocks arrive uniformly through the year, and observed annual income is the integral of the income flow (eq. 3, 6).
- **Consumption:** it is a random walk measured as an end-of-year snapshot (eq. 4–5, 7).

Under this model, BPP's identifying ratio for permanent insurance, φ, remains valid (eq. 8). The transitory ratio, ψ, is biased, with an expression given in eq. 9; for example, it equals −0.6 under the PIH when the permanent and transitory variances are equal.

Re-estimating BPP's minimum-distance system on the same PSID data with the time-aggregated moments (Appendices A1, A3) changes the results substantially:

- ψ rises from 0.05 to 0.24 (Table 1).
- φ falls from 0.65 to 0.34.
- Analogous changes appear across BPP's other specifications (Tables A1–A3).

The paper concludes that this "resolves the dissonance" between BPP and the natural-experiment MPC literature.

## Overall Assessment

The paper makes a simple, correct, and potentially important point. BPP-type estimators are used very widely, and the observation that within-year timing of shocks interacts with annual measurement has been insufficiently appreciated. The replication of BPP's baseline appears successful: φ = 0.6456 and ψ = 0.0501 in the MA(1) column match the published estimates. The continuous-time moments in Appendix A1 are elegant and, as far as I could check, correct.

However, the paper is currently a short note, and its central quantitative claims rest on strong and admittedly untested timing assumptions. I also found several algebraic inconsistencies in the persistence appendix. In addition, the economic interpretation of the headline number, ψ = 0.24, as an MPC comparable to natural-experiment estimates is not justified within the paper's own model.

The paper also does not explain why φ and the permanent-shock variances change so dramatically, even though its own eq. (8) implies that φ is identified identically under both models. I believe the paper can become a useful contribution, but it needs substantial further work. Details follow.

---

## Major Comments

### 1. Make the source of the change in ψ transparent, and explain the change in φ and σ²_P

It would help readers greatly to see the identification in a stationary, no-persistence version of both models. Using the paper's own Appendix A1 moments, define:

- V = Var(Δy_T)
- A₁ = Cov(Δy_T, Δy_{T+1})
- C₀ = Cov(Δc_T, Δy_T)
- C₁ = Cov(Δc_T, Δy_{T+1})

| | BPP (no persistence) | Time-aggregated model |
|---|---|---|
| σ²_P | V + 2A₁ | V + 2A₁ (identical) |
| σ²_Q | −A₁ | σ²_P/6 − A₁ |
| φσ²_P | C₀ + C₁ | C₀ + C₁ (identical) |
| ψσ²_Q | −C₁ | (C₀ − C₁)/2 |

**The increase in ψ is mechanical.** Half of the contemporaneous permanent covariance, φσ²_P/2, is reassigned to the transitory channel: ψ_TA = (φσ²_P/2 − C₁)/(σ²_P/6 − A₁). A back-of-the-envelope calculation with BPP-sized variances reproduces the direction and rough magnitude of the change in ψ. Presenting this decomposition would make the result far more transparent. It would also make clear that the result depends entirely on how the permanent shock's contribution splits between C₀ and C₁, which in turn depends on the timing assumptions (Comment 2).

**The large changes in φ and σ²_P are unexplained.** The same algebra implies that, in the stationary exactly-identified case, σ²_P and φ should be essentially unchanged by time aggregation. This is consistent with the paper's own eq. (8). Yet Table A1 shows:

- the σ²_P,T estimates roughly doubling (e.g., 0.0103 → 0.0247 for 1979–81; 0.0185 → 0.0531 for 1989);
- the σ²_Q,T estimates falling, whereas the algebra above suggests they should rise by roughly σ²_P/6;
- φ halving.

Even relative to BPP's no-persistence column (φ = 0.47), φ falls to 0.34. Something else must be driving these changes: time-varying variances and end-point pooling, the treatment of lag-2 income moments (which the "None" TA model sets to zero), the diagonal weighting, or model misfit. The author should:

- (a) report variance estimates for BPP-None alongside TA-None, rather than only comparing TA-None with BPP-MA(1) as in Table A1;
- (b) report the fit of key moments and an overidentification statistic for each model;
- (c) show which moments drive the change in φ.

The fall in φ is arguably as consequential as the rise in ψ. It implies much more insurance of permanent shocks, with implications for the Kaplan–Violante comparison the paper cites approvingly. Yet it receives only one speculative sentence ("This misspecification perhaps explains...").

Some estimates also look erratic, suggesting weak identification of the year-specific permanent variances under the new model:

- the negative σ²_P for no-college in 1988 (−0.0069);
- college-sample swings such as 0.0025 in 1985 and 0.0597 in 1986.

### 2. The results hinge on two timing assumptions that are neither tested nor varied

**(a) Within-year timing of income shocks.** The uniform-arrival assumption (footnote 6) is defended only as "more reasonable" than all shocks arriving on January 1. Many permanent changes, such as annual raises, contract renewals and promotions at review cycles, may cluster at particular times of year. The bias is a continuous function of the timing distribution, so the author should:

- parameterize it, for example as a mixture with mass π at the start of the year and uniform arrival otherwise, and show how ψ and φ vary with π;
- bring evidence from higher-frequency data on the seasonality of earnings changes, such as monthly survey panels or payroll/administrative records, to calibrate it.

**(b) Timing of consumption measurement.** This is the more serious issue. ψ is identified from C₀ and C₁, so any shift in when consumption is measured relative to the income year mechanically changes the estimate. The author acknowledges this (footnote 9; Appendix A4: "the timing of the 'typical' week can have a large effect on the results") but reports no estimates under alternative assumptions. At minimum, the paper should report full MD estimates under:

- (i) the end-of-year snapshot (current baseline);
- (ii) the calendar-year average (Appendix A4);
- (iii) a snapshot at the interview date, around March of T+1. Here consumption would also respond to early-year-T+1 shocks, adding a positive component to C₁ and lowering ψ.

These timing assumptions also have testable implications that could help discriminate among them. For example, using the Appendix A4 setup, the calendar-average model implies Cov(Δc_T, Δy_{T−1}) = φσ²_P/6 + ψσ²_Q/2 > 0, whereas the snapshot model implies zero. Similar restrictions apply to Cov(Δc_T, Δc_{T+1}). The author should report these lagged moments from the data and use them to test, or jointly estimate, the timing structure. Without this, the headline 0.24 is one point in a set of plausible estimates whose range the reader cannot gauge.

### 3. Interpretation of ψ = 0.24 as an MPC, and the claim of "resolving the dissonance"

The claim in the abstract and conclusion that the paper "resolves the dissonance" is overstated, for three reasons.

- **Internal inconsistency of the model.** In the paper's model (eq. 4), a transitory windfall of size 1 raises the consumption flow by ψ per year permanently. With ψ = 0.24, cumulative spending exceeds the windfall after roughly four years. The author acknowledges that this violates the lifetime budget constraint (Section III). But this means the structural parameter being estimated is not well defined as an economic object. The bias correction is also derived from a model the author agrees is misspecified in precisely the dimension of interest.

- **Units.** BPP's ψ is an elasticity of log nondurable consumption with respect to the log transitory shock. A dollar MPC requires scaling by C/Y. For imputed nondurables relative to net family income, this scaling is substantially below one. Natural-experiment estimates are typically dollar MPCs over a quarter or a few months, sometimes for broader consumption categories. The paper should convert ψ into an MPC at a comparable horizon and consumption concept before claiming consistency.

- **A better-specified alternative.** A natural extension is to let consumption respond to transitory income with a decaying profile (high initial MPC, then reversion) and derive the time-aggregated moments for that model. Such a response would generate negative autocovariance in Δc. BPP attribute this to consumption measurement error (σ²_u), so the separation of ψ from measurement error becomes a further identification issue to address. I would regard this extension, or at least a careful discussion of it, as necessary for the "resolution" claim. The paper defers this to Crawley and Kuchler (2018), but the claim is made here.

### 4. Validation by simulation

The most convincing evidence that the correction moves estimates toward the truth would come from simulation, in the spirit of Kaplan and Violante (2010), which the paper cites. The exercise would be to:

1. simulate a standard incomplete-markets model at monthly or quarterly frequency, with income shocks distributed within the year;
2. aggregate to PSID-style annual income and a consumption measure with a specified timing;
3. compare the BPP estimator with the time-aggregated estimator against the model's true transitory and permanent consumption responses.

Running this under misspecified timing assumptions (e.g., true shocks clustered in January while the estimator assumes uniform arrival) would also reveal how costly errors in the timing assumption are. This would substantially strengthen the paper.

### 5. Alternative explanations observationally similar to time aggregation

The key moment pattern is a positive contribution to Cov(Δc_T, Δy_{T+1}) from shocks that consumption has already incorporated but annual income has only partially absorbed. Advance information also produces this pattern: households learn in year T about income changes that materialize in T+1. The two mechanisms appear hard to separate with annual data, and the author should discuss whether any moments distinguish them.

Similarly, BPP's transitory variance includes income measurement error. This is i.i.d. at the annual level, is not time aggregated, and elicits no consumption response. The "None" TA model's transitory component is observationally equivalent to such error. The paper should discuss how the presence of measurement error affects both the magnitude of the time-aggregation correction and the interpretation of ψ.

### 6. Correctness of the persistence moments (Appendix A3)

I checked several of the persistence moments and found apparent errors. Some can be detected simply by requiring the τ → 0 limit to collapse to Appendix A1, or by requiring that the transitory consumption–income covariances sum to zero when the shock is fully received within two years.

- **Linear decay, Cov(Δy_T, Δy_{T+1}).** The final term "−(1/15)σ²_Q,T−1" does not vanish as τ → 0, so the expression does not nest the no-persistence case. Working through the weights suggests it should be −(1/15)τσ²_Q,T−1.
- **Uniform model, Cov(Δy_T, Δy_{T+1}).** The same "−(1/15)σ²_Q,T−1" term appears, apparently copied from the linear-decay case. By my calculation, the uniform-flow weights imply −(1/6)τσ²_Q,T−1.
- **Linear decay, Cov(Δc_T, Δy_{T+2}).** This is reported as −(1/5)ψτσ²_Q. However, integrating the displayed integrand ((s−(T−τ))/τ)² gives τ/3, not τ/5. The value τ/3 is also required for C₀ + C₁ + C₂ = 0, given the reported C₀ = ψ(1 − τ/3)σ²_Q and C₁ = −ψ(1 − 2τ/3)σ²_Q. By contrast, the uniform model's three expressions do sum to zero.

The author should state whether these are typographical errors or whether they also appear in the estimation code. If the latter, the "Uniform" and "Linear Decay" columns of Table 1 need to be recomputed. The near-identity of these columns with the "None" column is currently offered as evidence of robustness. The estimated τ should also be reported; it is described as "to be estimated" but never shown. So should the assumption that consumption responds at the arrival of a persistent transitory shock rather than as income flows in.

### 7. The continuous-time-as-limit argument (Appendix A2)

Appendix A2 is meant to justify applying a level-based continuous-time model to log annual income. It derives the limit only for Var(Δy) and asserts that the other moments follow "in a similar way." I also have a concern about the final limiting step. The term ((m+1)/6)·E[(θ/Σθ)²]σ²_P vanishes only if the expected squared within-year share of transitory income is o(1/m). This holds when Θ is deterministic, since the share is then exactly 1/m. It appears to fail for the examples the appendix itself offers:

- for a gamma process, sub-period shares are Dirichlet and E[share²] is of order 1/m;
- for Poisson jumps, a single sub-period receives an O(1) share with probability O(1/m).

If so, lumpy transitory income produces an additional term in the limiting variance. The author should verify this step and either restrict the conditions or derive the correction. The appendix also contains typos that impede verification, e.g., θ_{t,m} = Θ_t − Θ_{1−1/m} should presumably be Θ_t − Θ_{t−1/m}.

### 8. Scope and contribution relative to the literature

The paper's framing claims that "a recent literature" has overlooked time aggregation and that "the techniques can be applied to a broad swath of the literature." To support this, the author should:

- (a) discuss more concretely which strands of the income-process and consumption-insurance literature are affected and in which direction;
- (b) note that later PSID waves are biennial, which raises the stakes;
- (c) discuss, in the income-only literature, the observational near-equivalence of time-aggregated permanent shocks and a reparameterized i.i.d. transitory component (see the table in Comment 1). This means income-only moments cannot identify within-year timing, a point of independent interest.

The relationship to Commault (2017) deserves more than a footnote, since both papers target the same puzzle. The "new techniques" amount to deriving model moments under an explicit timing structure. That is valuable but should be described more modestly.

---

## Minor Comments

1. **Standard errors.** The paper states that BPP's diagonally weighted MD procedure is followed but does not describe how standard errors are computed (analytical vs. bootstrap), whether they account for the estimated τ, or the sample sizes. Please report observations, the moment count, and the overidentification test for each column.
2. **Table 1 formatting.** The "Persistence Type" header is hard to parse. Label the columns clearly as BPP-None, BPP-MA(1), TA-None, TA-Uniform and TA-Linear, and add the variance parameters and τ.
3. **Heterogeneity results.** The tables in Appendix A5 contain interesting results that deserve discussion in the main text, for example low-wealth ψ rising to 0.49, or 0.62 for total consumption, and φ ≈ 1.06 for total consumption in the low-wealth sample. Do they align with natural-experiment heterogeneity by liquidity?
4. **Discrete approximations.** Footnote 7's quarterly autocorrelation of 0.23 is correct, since (m²−1)/(2(2m²+1)) = 0.227 for m = 4. It would be useful to show estimates under a quarterly discrete model to confirm the claim that results "would be similar."
5. **Section II.A.** Because the simplified BPP model omits the MA(1) term, eq. (2) is the no-persistence version. Note this explicitly, since BPP's preferred specification differs.
6. **Typos.**
   - "Dynmics" (p. 2)
   - "proceedure" (multiple places)
   - "walk though" (Appendix A3)
   - "transitory income arrive" (Appendix A2)
   - "dQ_sQ_s" for dQ_sdQ_s (Appendix A3)
   - "Var∆c" missing parentheses (Appendix A1)
   - the use of φ_T and ψ_T in Appendix A1 without prior definition of time-varying coefficients
7. **Replication materials.** Please provide code and data so the moment derivations and estimates can be verified.

---

## Recommendation

**Major revision.** The core insight is correct, relevant, and worth publishing in some form. However, the paper does not yet establish that the corrected estimates are more credible than BPP's original ones, or that the timing assumptions they depend on are reasonable. The required revisions are:

- a transparent decomposition of what drives the changes in ψ and, especially, φ and σ²_P;
- estimates under alternative income- and consumption-timing assumptions, together with tests of these assumptions using lagged moments;
- correction of the Appendix A3 moments and verification of the A2 limit;
- simulation evidence that the corrected estimator recovers true responses;
- a substantially more careful mapping from ψ to natural-experiment MPCs, or a softening of the "resolves the dissonance" claim.