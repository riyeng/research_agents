# Referee Report

**Manuscript:** "When do low-frequency measures really measure transaction costs?"
**Authors:** Mohammad R. Jahan-Parvar and Filip Zikes (FEDS 2019-051)

---

## 1. Summary of the Paper

The paper asks whether widely used low-frequency (daily-data-based) proxies for transaction costs — Roll (1984), Hasbrouck's (2009) Gibbs estimator, Corwin–Schultz (2012), and Abdi–Ranaldo (2017) — actually measure effective spreads when applied to liquid assets. The central claim is that they do not: because these estimators must impose non-negativity via censoring or truncation (or, in the Bayesian case, a one-sided prior), they inherit a positive bias that is an increasing function of the volatility of the efficient price. When the true spread is small relative to daily volatility (low "signal-to-noise ratio," SNR), the bias dominates, and the measures behave largely as noisy volatility proxies rather than as spread proxies.

The argument proceeds in three steps. First, a simulation study (Section 3, Tables 1–3, Figures 1–3) documents large biases, poor RMSE, and strong dependence on volatility, with an explicit analytical intuition from the truncated/censored normal moments in equations (15)–(17). Second, the authors take the measures to data: S&P 1500 stocks 2003–2017 (241,236 stock-months) benchmarked against TAQ NBBO effective spreads, and five EBS currency pairs 2008–2015 benchmarked against EBS effective spreads. Regressions of the low-frequency measures on the true spread and 5-minute realized volatility (Tables 7, 9, 11, 13, 15, 17, 18) show that RV is highly significant and that adding RV often more than doubles the R². Third, two simulation-based asset pricing exercises (Tables 19–20) show that substituting low-frequency measures for the true spread in the Acharya–Pedersen (2005) liquidity-adjusted CAPM, or in an Ang–Hodrick–Xing–Zhang (2006)-style model with aggregate volatility and liquidity factors, generates sizable biases in betas and prices of risk — including sign reversals and apparent pricing of liquidity risk when the true price is zero.

The main policy recommendation: for liquid assets use high-frequency data; if one must use daily data, use the *consistent* (censor-after-averaging, "M") version of Corwin–Schultz with at least a year of data.

---

## 2. Overall Assessment

This is a careful, well-motivated, and genuinely useful paper. The core insight — that imposing non-negativity on a noisy estimator of a small positive quantity generates a volatility-dependent bias, and that this mechanically manufactures the very correlation with true spreads that the prior literature interpreted as validation — is simple, correct, and important. The paper's most valuable contribution is methodological hygiene: it shows that the standard validation exercise in this literature (univariate correlation with a high-frequency benchmark) is uninformative because the omitted variable (volatility) is correlated with both the proxy and the benchmark. That point is convincing and, to my knowledge, new.

The paper is also commendably honest and constructive: it does not simply demolish, but characterizes the domain of applicability (high SNR, long windows, censor-after-averaging estimators), and it reports a specific, checkable correction to Karnaukh, Ranaldo, and Söderlind (2015) (Section 4.2.2, footnote 4) regarding units.

That said, several issues need to be addressed before the paper is publishable in a top journal. The most significant are: (i) the conceptual framing of the "bias" is imprecise in places and conflates several distinct problems; (ii) the omitted-variable critique of the prior literature, while correct, is stated more strongly than the evidence supports; (iii) the asset-pricing implications are entirely simulation-based, with a calibration that does much of the work and no empirical counterpart; (iv) the benchmark itself (TAQ/EBS effective spread) is treated as error-free, which is not innocuous; and (v) the paper is substantially over-tabulated and under-written in its middle sections.

I would classify this as a **major revision** candidate at a good finance or financial-econometrics journal (e.g., *Journal of Financial Markets*, *Journal of Empirical Finance*, *Journal of Financial Econometrics*, or with substantial strengthening, *Review of Asset Pricing Studies*).

---

## 3. Importance and Originality

**Strengths.** The question matters. Low-frequency spread proxies are used in hundreds of papers — in commonality-in-liquidity studies, anomaly net-of-cost evaluation, international finance, and historical asset pricing. If they are largely volatility in disguise for liquid assets, a lot of published inference is suspect. The paper's identification of the *mechanism* (non-negativity imposition) is clean and generalizes: it applies to any such estimator, including ones not studied here.

**Concerns.**

(a) *Novelty relative to what is already known.* The authors acknowledge (p. 6) that Hasbrouck (2009) himself warned his measure needs a lot of data and would not work well for very liquid assets. Corwin and Schultz (2012) also discuss the negative-spread problem. The truncated-normal algebra in (15)–(17) is textbook (the authors cite Greene 2017). The genuinely new contributions are therefore narrower than the framing suggests: (i) the *systematic* mapping of bias to the spread/volatility ratio across four estimator families; (ii) the omitted-variable-bias reinterpretation of the prior validation literature; (iii) the asset-pricing consequences. I would recommend the introduction be rewritten to make these three claims precisely, rather than the broader "these measures don't work" framing, which invites the response "we knew that."

(b) *"Bias" versus "inconsistency" versus "wrong target."* The paper uses "bias" to cover three logically distinct things: (1) finite-sample bias that vanishes as T→∞ (the "M" measures); (2) asymptotic bias that does not (the "D" and "P" measures); and (3) the fact that the bias is a *function of an omitted state variable*, so that the proxy's dynamics are driven by that variable. These have different implications. Problem (2) is fatal but well understood as a censoring artifact. Problem (3) is the paper's real contribution and deserves to be separated out cleanly. Currently, Section 3.2 and the Conclusion blur them (e.g., the Conclusion says the measures "are biased and inconsistent," which is true of D and P but not of CS_M/AR_M/Hasbrouck).

(c) A deeper conceptual point worth confronting. Corwin–Schultz and Abdi–Ranaldo explicitly recommend the D/P variants *because* they correlate better with true spreads. The authors' response — "they correlate for the wrong reason, they load on volatility" (p. 17) — is correct as a statement about the estimator's statistical properties. But a defender could say: if the object of interest is a *ranking* of assets by liquidity, and if true spreads and volatility are positively related in equilibrium (as microstructure theory predicts and the data confirm, e.g., ρ(ES,RV) ≈ 0.43–0.54 in Tables 6 and 8), then a proxy that loads on volatility may still rank assets correctly. The paper needs to engage this head-on. The right answer is presumably that (i) the *loading* is wrong so levels are useless (which the paper shows well), and (ii) any application in which volatility enters separately — precisely the asset pricing tests in Section 5 — will be contaminated. But the paper never states the conditions under which the D/P measures are nonetheless adequate, which weakens the constructive contribution.

---

## 4. Relationship to the Literature

The literature review (pp. 4–6) is competent and appropriately situates the paper. The analogies to Farre-Mensa and Ljungqvist (2016) and Spiegel and Zhang (2013) are apt and well chosen.

**Gaps and requests:**

1. **Excluded measures.** The paper drops Lesmond-Ogden-Trzcinka zero-returns, effective tick, and FHT (p. 4–5) on the grounds that CS and AR outperform them and that zero returns essentially never occur in the sample. The first reason is weak — the comparison was made on the *wrong metric* (correlation with true spreads), which is exactly the metric this paper argues is misleading. It is entirely possible that effective tick, which exploits price clustering rather than return variance, has a *different* and possibly smaller volatility-dependence. Including effective tick would strengthen the paper considerably, because it would let the authors distinguish "all daily proxies are volatility" from "variance-based daily proxies are volatility." As it stands, the paper's title promises more than it delivers.

2. **Related contemporaneous/prior work on censoring in Roll-type estimators.** There is prior discussion of the negative-covariance problem in the Roll measure and of alternatives to censoring. The paper should discuss why censoring (rather than, e.g., reporting signed estimates, or using a non-negativity-free transformation) is the right benchmark, and whether an *uncensored* version of each measure used as a regressor would be better behaved. This is a natural robustness exercise the paper omits: report the uncensored Roll covariance and the uncensored mean of $\delta_t$ and $S_t$ and show how they correlate with true spreads and volatility. If the uncensored versions are unbiased but noisy, that is a much more useful message ("use the uncensored estimator and accept negative values, or shrink") than "use high-frequency data."

3. **Karnaukh et al. (2015) discrepancy.** The claim in footnote 4 that KRS report percent while labeling basis points is a serious allegation about a published *RFS* paper. It is stated in one sentence with no supporting exhibit. Given its importance, the authors should either (a) provide an appendix exhibit replicating the KRS numbers side by side, or (b) soften the claim to "our replication suggests a units discrepancy; we cannot rule out differences in sample construction." At minimum, the authors should confirm they have contacted the KRS authors.

---

## 5. Theoretical/Conceptual Argument

The framework (Section 2.1, equations (1)–(2)) is the standard Roll setup and is fine as an expositional device. Equations (15)–(17) provide the correct intuition.

**Issues:**

(a) **Equation (17) appears to contain an error.** The right-hand side is written as $[\Phi(\mu/\omega)]^{-1}[\Phi(\mu/\omega)\mu + \phi(\mu/\omega)\omega,]$ — note the stray comma inside the bracket. More substantively, the expectation on the left, $E\left(\frac{1}{\sum I\{x_t\ge 0\}}\sum x_t I\{x_t\ge0\}\right)$, is the expectation of a *ratio* of random variables and is not exactly equal to the truncated mean $E[x|x\ge0]$; the stated equality holds only approximately (or for the conditional expectation given the number of positive observations). This should be stated precisely, with the approximation acknowledged. Similarly, the equality in (15) requires $\bar{x}$ normal, which holds under the stated iid-normal assumption but should be flagged as not holding for the actual summands.

(b) **No analytical result for the actual estimators.** The paper states (p. 12) that closed-form results are unavailable and proceeds by simulation. That is acceptable, but it leaves the reader with a purely numerical characterization. A tractable intermediate result would greatly strengthen the paper: for the AR estimator, $\delta_t = 4(p_t-\eta_t)(p_t-\eta_{t+1})$, one can compute $E[\delta_t]$ and $\text{Var}[\delta_t]$ under the model (the latter is a function of $\sigma$), and then apply a delta-method/Taylor expansion to $E[\sqrt{\max(\delta_t,0)}]$ or to the censored mean. Even a first-order approximation of the form "bias $\approx c\sigma/\sqrt{T}$ for $s/\sigma$ small" would give the reader an interpretable magnitude and a rule of thumb. Similarly, the claim on p. 11 that the bias "cannot be diminished by using more data" applies only to D/P; for the M measures the paper should give the rate at which the bias vanishes.

(c) **The Hasbrouck measure's behavior (Figure 1, bottom panel) is left unexplained.** The paper reports that with the tighter prior, the dependence on volatility flips sign with $s$, and that "as volatility increases, the posterior increasingly resembles the prior." This is plausible but not demonstrated. Since the Gibbs sampler's behavior is driven by the interaction of the likelihood curvature with the half-normal prior, a short analytic or numerical decomposition (e.g., showing the posterior mean as a function of the sample covariance for different $\sigma$) would be informative. As written, this subsection is descriptive rather than explanatory.

(d) **"Signal-to-noise ratio" is a misnomer.** The paper uses SNR for $E[s]/E[\sigma_{daily}]$. This is a ratio of the parameter of interest to the state variable, not a signal-to-noise ratio in any conventional sense (the relevant noise for the estimator scales as $\sigma/\sqrt{T}$ or $\sigma/\sqrt{nT}$ depending on the estimator). Given that the paper's whole message is about the interaction of $s$, $\sigma$, and $T$, using a term that suppresses $T$ is confusing. I suggest "spread-to-volatility ratio" and explicit statements of how the relevant estimation noise scales with $T$ and $n$.

---

## 6. Data and Measurement

**Strengths.** The data work is serious. The use of Holden–Jacobsen (2014) NBBO construction, the explicit filter list (pp. 18–19), the exclusion of May 2010, the handling of splits and large distributions, the CRSP/TAQ day-count matching requirement, and the winsorization at 99.9% are all appropriate and clearly documented. The EBS data are high quality and rarely available. Tables 4 and 5 are informative and well constructed.

**Concerns:**

(a) **The benchmark is treated as truth.** The TAQ dollar-volume-weighted effective spread is itself an estimate of trading costs, with known issues: it depends on trade-quote matching, it is volume-weighted (so it measures the cost of the *average dollar traded*, not the cost facing a marginal trader), it ignores price impact and hidden liquidity, and it is mechanically affected by the same intraday volatility that drives the regressor RV. Critically, if the measured TAQ spread contains measurement error correlated with RV, then the coefficient $\beta_{ES}$ in the bivariate regressions is attenuated and $\beta_{RV}$ inflated — which is exactly the paper's finding. The authors should:
 - discuss classical/non-classical measurement error in ES and its consequences for the bivariate regression;
 - report an instrumental-variables or split-sample (e.g., odd/even days) exercise, in which ES computed on one subsample instruments for ES computed on the other, to purge attenuation bias;
 - report the quoted spread as an alternative benchmark (it is already in Table 4) since it is less mechanically tied to realized trading.

 Without this, a skeptical reader can attribute part of the result to attenuation. I regard this as the single most important missing robustness check.

(b) **The EBS effective spread.** The authors are commendably transparent about the 100ms quote snapshots and the multi-location latency problem (footnote 3, Appendix C). Appendix C's two alternatives are useful. However, the fact that $q_{i,t}(p_{i,t}-m_{i,t})$ can be *negative* for individual trades is a red flag: it means the benchmark can be substantially mismeasured. Table 27 shows $\widehat{ES}$ and $\widetilde{ES}$ are 27% and 53% larger than $ES$ respectively, and — importantly — that $\rho(\cdot,RV)$ rises from 0.56 to 0.67 across these variants. This means the *benchmark's own* correlation with volatility is sensitive to construction choices, which is directly relevant to the paper's central regression. This should be discussed in the main text, not buried.

(c) **Realized volatility as a measure of $\sigma$.** RV is computed from mid-quotes, which is good for avoiding bid-ask bounce. The 5- vs 30-minute robustness (Appendix B) is welcome. But two further issues: (i) the theoretical object in the estimators' bias is the volatility of the *daily* efficient price innovation including overnight moves; the paper adds squared overnight returns for the monthly RV (p. 19) but it is unclear whether this is done consistently across the daily-level statistics in Table 4 and whether the CS overnight adjustment interacts with this; (ii) RV itself is estimated with error, so $\beta_{RV}$ is attenuated — meaning the paper's estimates of volatility-dependence are, if anything, conservative. The authors should say so explicitly, since it strengthens their case.

(d) **Sample selection.** The S&P 1500 restriction is defended (p. 17) and I accept it, but it should be flagged more prominently as a *limitation on the scope of the conclusions*: the paper cannot speak to the micro-cap universe where most applications of low-frequency proxies actually occur (e.g., international, historical, or corporate bond work). The Conclusion's claim that the measures "are useful for illiquid assets" is therefore an untested conjecture, not a finding. It should be labeled as such.

(e) **FX low-frequency measures use different daily data sources for different estimators** (p. 25): CS from Thomson Reuters quote-based highs/lows, Roll/Hasbrouck/AR from EBS transaction data. This makes the FX comparison across estimator families non-comparable. At minimum, report CS computed from the EBS highs/lows as well, so that all five families are on the same footing.

---

## 7. Empirical Strategy, Identification, and Inference

**The core regression (18) and its empirical counterparts (Tables 7–18).**

The specification $\hat{s}_t = \alpha + \beta_s s_t + \beta_\sigma \sigma_t + u_t$ is a sensible and transparent way to make the point. The benchmarks ($\beta_s \approx 1$, $\beta_\sigma \approx 0$, high R²) are clearly stated and the results are stark: e.g., for CS_D the pooled R² goes from 0.26 to 0.66 on adding RV, with $\beta_{ES}$ falling from 2.08 to 0.66 (Table 7, Panel A). The within/cross-sectional decomposition (Panels B and C) is a good idea. Driscoll–Kraay and Newey–West standard errors are appropriate choices.

**Concerns:**

1. **Functional form.** The paper's own simulations (Figures 1–3, and (15)–(17)) show the bias is a *nonlinear* function of both $s$ and $\sigma$, and in particular that the *slope* $\partial E[\hat s]/\partial s$ depends on $\sigma$. The estimating equation is linear and additively separable and therefore misspecified relative to the paper's own theory. Two fixes: (a) include an $ES \times RV$ interaction, which the theory predicts should be negative; (b) run the regression in logs, since all three variables are strongly right-skewed (see the percentiles in Tables 6 and 8) and the theory in equations (15)–(17) is homogeneous of degree one in $(\mu,\omega)$, making logs natural. Log specifications would also make the coefficients interpretable as elasticities and permit a clean test of the theoretical prediction that $\hat{s}$ is asymptotically proportional to $\sigma$ (elasticity 1) when $s/\sigma \to 0$. I would expect this to sharpen the results substantially.

2. **The regressions cannot separate "the proxy is contaminated by volatility" from "the benchmark is mismeasured with error correlated with volatility."** See 6(a). This is an identification issue, not just a robustness issue, and the paper does not currently acknowledge it.

3. **Inference in the cross-sectional (Panel C) regressions.** The "pooled mean-time" estimates with Newey–West t-statistics on the time series of 170 monthly cross-sectional coefficients is standard Fama–MacBeth practice, and the t-statistics are enormous (e.g., $t(\beta_{RV})=27.9$ in Table 7). But (i) no lag choice for Newey–West is reported; (ii) the first-stage cross-sectional regressions pool ~1,400 stocks with strong industry/size clustering, and the resulting coefficients are highly persistent, so the effective number of independent observations is far below 170. Given the paper's t-statistics, the qualitative conclusions would survive any reasonable correction, but the reporting should be tightened.

4. **The within-estimator (Panel B) does not remove time effects.** Since both RV and ES have huge common time-series components (2008–09!), the within results partly reflect a single aggregate episode. Please report specifications with time fixed effects, and with stock *and* time fixed effects, to show the result is not driven by the financial crisis. Relatedly, a split-sample by period (pre-crisis, crisis, post-crisis) would be informative.

5. **Economic magnitudes are never translated.** The paper reports $\beta_{RV}$ coefficients (e.g., 0.48 for CS_P in Table 7) but never tells the reader what this means: a one-standard-deviation increase in monthly RV moves CS_P by how many basis points, relative to the average true spread of 12.4 bps? Given the paper's audience, this translation is essential and cheap to provide.

6. **No formal test of the paper's key claim about the prior literature.** The claim is that prior papers' high correlations are driven by the common volatility factor. The natural test is to compute $\text{corr}(\hat s, ES)$ and the *partial* correlation $\text{corr}(\hat s, ES \mid RV)$ and report both side by side with a formal test of the difference. The ingredients are in Tables 6–9 but the comparison is never made explicitly. Doing so would give the paper a single, quotable headline number.

7. **Table 1 and Tables 2–3 are not cleanly separated.** Table 1 reports bias/RMSE for fixed $(s,\sigma)$; Tables 2–3 report correlations and regressions for random $(s,\sigma)$. The design of the latter — spread and volatility constant *within* month but random *across* months — is reasonable and clearly described, but the assumption that both are *iid lognormal across* months is strong and inconsistent with the well-documented persistence of both. Since persistence in $\sigma$ affects the sampling distribution of monthly RV and the time-series correlations, a simulation with AR(1) or HAR dynamics in $\log\sigma_t$ and $\log s_t$ is needed to make the simulation results comparable to the empirical Panel B/C results. This matters because the paper's central claim about *time-series* dynamics (p. 16, "it is primarily volatility that drives the dynamics") is calibrated in a world with no dynamics.

---

## 8. Asset Pricing Implications (Section 5)

This is the weakest part of the paper, and paradoxically the part with the most attention-grabbing numbers (a price of liquidity risk of −10% p.a. when the truth is zero; Table 20).

**Problems:**

1. **Entirely simulated, with no empirical counterpart.** The paper has a rich empirical dataset (S&P 1500, 2003–2017, with both true and proxy spreads) and could actually *estimate* the Acharya–Pedersen model twice — once with TAQ spreads and once with each proxy — and report how the betas and $\lambda_m$ differ. This is the natural and far more persuasive exercise, and its absence is conspicuous. I strongly urge the authors to add it. The simulation would then serve as the mechanism, and the empirics as the demonstration.

2. **Calibration does a great deal of the work, and is not stress-tested.** In Section 5.1, the authors set $E[s^m]=10$ bps, $E[\sigma^m_{daily}]=1\%$, $\rho(s,\sigma)=0.5$, $\sigma_i^2 = 0.25\beta_i^2 E[(\sigma^m)^2]$, $\text{sd}(u^i)=0.5$, 26 stocks, 360 months. Several of these are consequential: (i) 26 stocks is a tiny cross-section for the second-stage regression, and the resulting $\lambda_m$ will be extremely imprecise — yet the paper reports only *means* across replications, never standard deviations or the fraction of replications in which the sign of $\lambda_m$ is "wrong." Given the paper's rhetoric about "spurious inference," the distribution of the estimator across replications is precisely what matters. **Please report simulation standard deviations and rejection frequencies for all entries in Tables 19, 20, 22, 23.**
 (ii) The factor structure in (27), $s^i_t = \beta_i s^m_t u^i_t$, mechanically ties liquidity betas to market betas, so $\beta^{(1)}$ and $\beta^{(2)}$ are collinear by construction; the reported biases in $\beta^{(2)},\beta^{(3)},\beta^{(4)}$ then partly reflect this design choice rather than the proxy's properties. This should be discussed.
 (iii) The stated $E[s]/E[\sigma_{daily}]=10\%$ is *higher* than what the paper finds in the data for the S&P 1500 (5.9%, Table 4), so the simulation is, if anything, conservative — but the authors should say so and also report a 5% case.

3. **Section 5.2's calibration is opaque.** The liquidity factor is defined as $l_t = 10\sqrt{T}s^m_t$ "in order to make the liquidity and volatility factors of the same order of magnitude" (p. 31). This rescaling is arbitrary and directly determines the magnitude of $\lambda_s$ (since $\beta^l_i$ is held at fixed values −2 to 2 while the factor is rescaled). The headline "−10% per annum" is therefore not a unit-free statement; it depends on the chosen normalization. The authors must either (a) report $\lambda_s$ in units that are invariant to factor scaling (e.g., as a Sharpe ratio or as the return spread between extreme $\beta^l$ portfolios), or (b) show that the qualitative conclusions are invariant to the scaling constant. As written, I do not know how to interpret the numbers.

4. **A typographical/reference problem.** Throughout Section 5.2 the text refers to "equations (28) and (32)" where (29) is presumably meant (e.g., "Consistent with equations (28) and (32)" on p. 31, and "reproduces equations (28) and (32)"). Equation (32) *is* the intraday market return equation, so this is circular. Please check all cross-references in Section 5.2.

5. **Table 20 contains an apparent inconsistency.** Comparing Panel A ("Daily realized volatility") and Panel B ("Daily realized range"), several entries are *identical* but appear in different columns. E.g., in Panel A "Volatility risk priced," $\lambda_s$ for CS_M is 2.54 and for CS_P is −4.60; in Panel B, CS_M is −4.60 and CS_P is −1.61. Similarly in Panel A "Liquidity risk priced," CS_M = −11.1, CS_P = −4.18; Panel B has CS_M = −4.18, CS_P = −8.11. The recurrence of the same numbers (−4.60, −4.18, −11.1, 1.11, 0.72) in permuted positions strongly suggests a column-misalignment error in constructing the table (the same pattern appears in Table 23). This must be checked and corrected; as printed, the table is not interpretable. Note also that CS_D appears in Table 20 but the header row lists "CS_M, CS_D, CS_P" while Table 19 lists "CS_M, CS_D, CS_P" — but Table 20's header omits HL and includes HT, whereas Table 19 includes HL and omits HT. Please harmonize which Hasbrouck variant is used where, and explain why.

6. **The volatility proxy in Section 5.2 is daily-data-based** (monthly RV from daily closes, or Parkinson range). This is a sensible design choice — it mimics what applied researchers do — but it introduces a *second* source of error (a noisy volatility factor) that is confounded with the first (a contaminated liquidity factor). The paper should report a version with the true $\sigma^m_t$ to isolate the contribution of the liquidity proxy alone.

---

## 9. Do the Results Support the Conclusions?

Largely yes, with important qualifications.

**Well supported:**
- The D/P variants of CS and AR are severely upward biased and their variation is dominated by volatility for liquid assets. (Tables 1–3, 6–9, 18.)
- The bias in D/P variants does not shrink with sample length; the M variants' does. (Compare Tables 6/7 with 8/9.) This is a clean, theoretically predicted, and empirically confirmed result — arguably the paper's most solid finding.
- The cross-sectional pattern by size (DJIA 30 vs. S&P 600, Tables 10–17) matches the theory: measures perform better where the spread/volatility ratio is higher.
- The correction to KRS's reported magnitudes, if verified, is an important service.

**Not adequately supported:**
- **"It is primarily volatility that drives the dynamics of these liquidity proxies"** (abstract). For the D/P measures, yes. For CS_M at the annual frequency, the evidence points the other way: in Table 9 Panel C, $\beta_{RV}$ for CS_M is 0.00 (t = 0.06) and the R² barely moves from 0.41 to 0.41. The abstract's blanket claim should be qualified.
- **"Standard asset pricing tests may produce sizable biases and spurious inferences"** (abstract). This is a simulation result under one calibration with 26 (or 125) synthetic assets, no reported sampling variability, and an arbitrary factor normalization. The word "may" is doing heavy lifting. The claim needs either the empirical exercise described in 8(1) or substantial softening.
- **"They are useful for illiquid assets, where trading costs are relatively large in comparison to volatility"** (Conclusion). This is asserted, not shown. The paper studies only liquid assets. The simulation Panel C ($s = 3\%$, SNR = 150%) is the closest evidence, and even there the D/P measures retain nontrivial volatility dependence (correlations 0.10–0.38, Table 2 Panel C). The conclusion should be phrased as a conjecture with the Panel C caveat.
- **The recommendation to use CS_M with ≥1 year of data.** This is sensible but under-supported. For the DJIA 30 at annual frequency (Table 12), CS_M averages 11.0 bps against a true spread of 4.32 bps — a 155% bias, which the authors themselves note (p. 23). So even the recommended estimator fails badly for the most liquid assets. The recommendation should be conditioned on a stated threshold for $s/\sigma$, ideally derived from the simulations (e.g., "CS_M with T ≥ 251 delivers bias below X% when $s/\sigma_{daily} > Y$"). Providing such a rule of thumb would make the paper far more useful to practitioners and is well within reach given the existing simulation grid.

---

## 10. Robustness, Alternative Explanations, External Validity

**Already done well:** 5- vs 30-minute RV (Appendix B); $\rho = 0.5$ vs 0.75 (Appendix A); alternative EBS spread definitions (Appendix C); size subsamples; monthly vs annual windows.

**Missing / requested:**

1. Measurement error in the benchmark (IV or split-sample) — most important.
2. Log specification and ES×RV interaction.
3. Time fixed effects; crisis vs non-crisis subsamples.
4. Uncensored versions of the estimators as a diagnostic.
5. Persistent (AR) $s_t$ and $\sigma_t$ in the simulations.
6. Effective-tick or another non-variance-based proxy, to test whether the critique is about *all* daily proxies or only variance-based ones.
7. Simulation standard errors / rejection frequencies in Tables 19–20, 22–23.
8. Alternative benchmark: quoted spread, and a price-impact measure (e.g., Amihud computed from high-frequency data), since some applications care about price impact rather than the quoted/effective spread.
9. An empirical (not simulated) Acharya–Pedersen and AHXZ exercise.
10. The Hasbrouck measure is run with $\alpha=\beta=10^{-12}$ and two values of $\sigma_s$. Since the prior is doing so much work (Figure 1, bottom panel), a broader prior sensitivity analysis is warranted, including a prior centered at a plausible spread level rather than at zero.

**External validity.** The paper's scope is S&P 1500 equities and five EBS currency pairs — i.e., among the most liquid assets in the world. The paper is appropriately explicit that this is where the problem bites. But the *implication* for the literature is asymmetric: most published applications of these proxies are to assets *outside* this universe (international small caps, historical data, corporate bonds). The paper's historical argument (Jones 2002's 60 bps for DJIA 30; Bessembinder 1994's 5–8 bps for FX) is suggestive but indirect: it shows the *level* of spreads was low, not that the spread/volatility *ratio* was low, because the paper never reports historical volatility. Jones's sample period includes the 1930s and 1987, when daily volatility was very high — which would *lower* the ratio and strengthen the argument — but also long tranquil stretches. Please compute and report the historical $s/\sigma$ ratio directly, using Jones's spread series (if available) and CRSP daily volatility. This would convert an assertion into evidence and materially strengthen a key claim in the introduction and conclusion.

---

## 11. Clarity, Organization, Presentation

**Strengths.** The introduction is well written and states the three findings crisply. Section 2 is a model of concise exposition. The intuition in Section 3.2 is well pitched. Figures 1–3 are effective and well designed (the left/right panel structure showing sensitivity to $\sigma$ and to $s$ is exactly right).

**Weaknesses.**

1. **Table overload.** The paper has 28 tables, of which Tables 6–17 (twelve tables) report descriptive statistics and regressions for four overlapping samples × two frequencies. The marginal information content is low and the reader loses the thread. I recommend:
 - Consolidate Tables 6/8/10/12/14/16 (descriptives) into a single table reporting the mean and the mean bias for each measure by (sample × frequency), with the full detail moved to an appendix.
 - Consolidate the regression tables into one main table reporting, for each measure, the pair (R² without RV, R² with RV) and $\beta_{RV}$, across (S&P 1500, DJIA 30, S&P 600) × (monthly, annual) × (pooled, within, FM). This is the paper's key evidence and it should be visible on one page.
 - Consider a figure: plot $\Delta R^2$ (from adding RV) against the sample's spread/volatility ratio, pooling all measures and subsamples. That single figure would communicate the paper's message more forcefully than twelve tables.

2. **Section 4.1.2 is a table narration.** Roughly five pages walk the reader through numbers that are already in the tables. Please compress to the economically meaningful comparisons and state the takeaways as numbered findings.

3. **Typos and errors to fix.**
 - Abstract/intro: "measures of transaction are essential" (p. 4) → "transaction costs."
 - Equation (3): the sum runs $t=3$ to $T$ but is divided by $T-2$; verify indexing consistency with the stated return sequence $\{r_2,\dots,r_T\}$ (which has $T-1$ elements, giving $T-2$ products).
 - Equation (10)/(14): the indicator is written $I_{S_t\ge0}$ in the text but $I\{S_t \ge 0\}$ in the equation; harmonize.
 - Equation (11)/(12): the text says "satisfies $E(\delta_t)=s^2$, Thus" — comma should be a period.
 - Section 2.5: AR is presented as satisfying $E(\delta_t)=s^2$; note that $ARP$ in (14) takes $\sqrt{\delta_t}$ pointwise while $ARM$ in (12) takes the square root of the average — this distinction (Jensen) is a *third* source of bias beyond censoring/truncation and deserves explicit comment, since it explains why $ARD$/$ARP$ are worse than $CSD$/$CSP$ even though both truncate.
 - Section 5.2: cross-references to "(28) and (32)" appear to be wrong (see 8(4)).
 - Section 3.2: "Truncation before censoring (CS_P)" (p. 13) — should be "truncation before averaging."
 - Table 4 caption says "averages over stock-days"; Table 5 caption also says "over stock-days" for FX rates — should be "currency-days."
 - Table 20 header lists HT but Table 19 lists HL; Table 20/23 appear to have misaligned columns (see 8(5)).
 - Table 18, Panel A: "ρ(ES,·)" for HL is 0.39 and for HT 0.38, but Panel A's header row lists ES and RV as the first two columns, so the correlation of ES with itself (0.56) is placed under RV. Please clarify the layout.
 - Page 4: "Bessembinder (1994) reports that the average bid-ask spread ... was between 5 and 8 basis points on average" — "average ... on average" is redundant.
 - Page 25: "The average daily realized volatility ranges from 45 bps for EUR/CHF and 85 bps for EUR/JPY" → "from ... to ...".
 - Table 1: the $s$ column is in percent (0.05, 0.1, ..., 3.0) while the text discusses "10 bps"; units should be stated in the caption ("$s$ in percent").
 - Several tables report "Std" for pooled distributions in some panels and not others; harmonize.

4. **Notation.** $\sigma$ is used for daily efficient-price volatility, $\sigma_s$ for the Hasbrouck prior standard deviation, $\sigma_i$ for idiosyncratic volatility, and $\sigma^m_t$ for monthly market volatility. This is confusing, especially in Section 5 where $\sigma^m_t$ is monthly but the calibration is stated in daily terms. Please introduce a clear notation table.

5. **The title** promises an answer ("*when* do low-frequency measures really measure transaction costs?") that the paper delivers only qualitatively. A concrete, quantified answer — a threshold on $s/\sigma$ and $T$ — would justify the title and greatly increase the paper's practical value.

---

## 12. Summary of Principal Recommendations

**Essential:**
1. Address measurement error in the high-frequency benchmark (IV / split-sample); acknowledge that attenuation could generate part of the result.
2. Re-specify the key regression in logs and with an ES×RV interaction, consistent with the paper's own theory.
3. Add an *empirical* (not simulated) version of the Section 5 asset pricing exercises using the S&P 1500 sample.
4. Report simulation standard deviations / rejection frequencies in Tables 19, 20, 22, 23; resolve the apparent column-misalignment in Tables 20 and 23; clarify the factor-scaling normalization in Section 5.2.
5. Quantify the paper's central recommendation: provide a rule of thumb linking $(s/\sigma, T)$ to acceptable bias, so the title's question is actually answered.
6. Consolidate Tables 6–17 and add a summary figure of $\Delta R^2$ versus spread/volatility ratio.

**Important:**
7. Sharpen the distinction between finite-sample bias, asymptotic bias, and volatility-dependence; revise the abstract and conclusion accordingly (CS_M at annual frequency is a counterexample to the blanket claim).
8. Add effective tick (or another non-variance-based proxy) to test the generality of the critique.
9. Add time fixed effects and crisis/non-crisis subsamples.
10. Allow persistence in simulated $s_t$ and $\sigma_t$.
11. Provide direct evidence on the historical spread/volatility ratio (rather than only the spread level) to support the claims about the 20th century.
12. Substantiate or soften the Karnaukh–Ranaldo–Söderlind units claim with an explicit replication exhibit.
13. Report CS measures computed from EBS highs/lows so the FX comparison is internally consistent.

**Minor:** the typographical and notational items in Section 11.3–11.4 above.

---

## 13. Concluding Remark

The core idea of this paper is right and worth publishing: a proxy whose bias is proportional to volatility will appear to "work" in any validation exercise that omits volatility, and the resulting contamination is dangerous precisely in the asset pricing applications where liquidity and volatility risks are meant to be separated. The paper establishes this convincingly for the truncated/censored-before-averaging variants that the prior literature recommends, and it does so with good data and clean simulations. What the paper lacks is (i) an identification-aware treatment of its own benchmark, (ii) an empirical demonstration of the asset pricing consequences it currently only simulates, and (iii) a quantitative answer to the question in its title. Addressing these would turn a good paper into an important one.