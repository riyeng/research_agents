# Referee Report

**Manuscript:** "Variance Risk Premium Components and International Stock Return Predictability" (Londono and Xu, IFDP 1247, April 2019)

---

## 1. Summary

The paper splits the U.S. variance risk premium (VP) into downside and upside components (DVP, UVP) and makes three claims.

**Measurement and stylized facts (Section 3).**
- The risk-neutral components are corridor implied variances from S&P 500 puts and calls (Eq. 3).
- The physical components are in-sample linear forecasts of realized semivariances from 15-minute data (Eqs. 4–5). Seven forecasting specifications are compared in Table 1.
- DVP is large and positive (mean ≈13.65 monthly %²), countercyclical and persistent (AR(1) ≈ 0.78). It comoves with total VP (ρ = 0.95).
- UVP is small but positive on average (≈0.64), transitory (AR(1) ≈ 0.22) and weakly procyclical. It has large negative spikes in crises.

**International predictability (Section 4).**
- The sample covers 22 countries' USD excess returns, 1991–2018.
- Allowing separate DVP and UVP coefficients beats a total-VP "null" model by AIC/BIC/adjusted R² (Table 5).
- DVP's coefficients are hump-shaped, peaking at 4–6 months; UVP's peak at one month and decline.
- These patterns survive adding the U.S. term spread and dividend yield (Tables 7–8).

**Interpretation (Section 5).**
- An international affine model with gamma-distributed shocks to consumption uncertainty and risk aversion motivates a GMM projection of DVP and UVP on filtered state variables (θp, θn, qp, qn).
- DVP loads mostly on right-tail risk aversion (qp, ~41% of variance). UVP loads negatively and nonlinearly on downside economic uncertainty (θn).
- Matching the cross-country predictive coefficients suggests DVP transmits via financial development (credit-to-GDP) and UVP via trade openness (trade-to-GDP).

**Overall assessment.** The question is interesting and the empirical exercise is extensive. However, I have serious concerns about:
- the comparability of the risk-neutral and physical semivariance definitions;
- the robustness of the UVP facts to the choice of physical-expectation model;
- statistical inference in the predictability tests, especially the pooled regressions;
- the gap between the theoretical model and the reduced-form estimation used to "interpret" DVP and UVP.

The transmission-channel conclusions in Section 5.3.3 currently rest on statistics that appear numerically unstable and come without standard errors. I recommend a **major revision**.

---

## 2. Importance, originality, and relation to the literature

**Strengths**
- Asymmetry in the pricing of variance risk matters for understanding equity premia.
- A U.S.-investor perspective on international transmission is a reasonable and policy-relevant angle for a Federal Reserve IFDP and for international finance journals.
- The systematic comparison of semivariance forecasting models (Table 1) is a useful, if modest, contribution.

**Concerns about novelty**
- Kilic and Shaliastovich (2018) and Feunou, Jahan-Parvar and Okou (2017) already document the decomposition, its time-series properties, and U.S. return predictability by the components.
- Held, Kapraun, Omachel and Thimme (2018), cited in Section 2, study up- and downside variance premia "in global equity markets."
- The claim that "the international predictability of the VP components is, to the best of our knowledge, new to the literature" (Section 2) therefore needs precise qualification. Please state exactly how your exercise differs from Held et al. (2018), e.g., U.S. versus local predictors, USD versus local-currency returns, or horizons.
- The main finding that differs from Kilic–Shaliastovich and Feunou et al. is that UVP is positive on average. This deserves a careful reconciliation, which I argue below is likely driven by measurement choices.

---

## 3. Measurement of DVP and UVP

### 3.1 Mismatch between risk-neutral and physical objects (central concern)

Equation (2) defines the components through the sign of the **monthly** return relative to r_ref = 0. In practice, the three ingredients measure different things:
- **Risk-neutral side (Eq. 3).** This uses the Andersen–Bondarenko corridor variance from options with strikes below or above S_t. Corridor implied variance measures expected quadratic variation accrued **while the price path is below (above) the initial level**.
- **Physical side (Eq. 4).** This uses Barndorff-Nielsen et al. realized semivariance, which sums squared **intraday returns that are negative (positive)**, irrespective of where the price sits relative to S_t.
- **Eq. (2) itself.** This conditions on the monthly return, a third object.

These are not the same random variable. Two consequences follow:
- For a diffusion, realized semivariances split roughly evenly. The data agree: E_t(rv^D) ≈ 11.0 versus E_t(rv^U) ≈ 10.6 in Table 2.
- With a leverage effect, corridor variance below S_t exceeds corridor variance above S_t even under P. Thus part of the "ivD/iv = 68.7%" asymmetry, and hence part of the large DVP and small UVP, could be mechanical rather than a premium.

I ask the authors to do one of the following:
- construct the physical counterpart that matches the option-implied object, i.e., realized corridor variance accrued while S_τ < S_t versus S_τ > S_t within the month; or
- formally justify the equivalence, as Kilic–Shaliastovich do under specific assumptions, and state the conditions under which it holds.

Showing the stylized facts under a matched definition is, in my view, essential.

### 3.2 Formulas and notation

Eq. (3) appears garbled: the parentheses do not close, and a stray "2" appears as an exponent or factor. Please state the exact discretization used, including:
- the strike range and how it is truncated;
- the interpolation and extrapolation method;
- how the one-month maturity is obtained from available expirations.

Please also confirm whether ivD + ivU equals the standard model-free implied variance used for total VP. Table 2 gives a mean total of 35.7, against a realized total of about 21.7.

### 3.3 Choice of the physical-expectation model

Several features of Table 1 need explanation.

- **BIC values are not comparable across columns.** BIC drops from ≈106,000–108,000 in columns (1)–(2) to ≈70,000 in columns (3)–(7). This suggests different samples or numbers of observations, apparently daily data with overlapping monthly targets.
- **Adjusted R² moves the wrong way.** For the downside it falls from 0.45 in (5) to 0.35 in (6) when regressors are added, which also points to different samples.
- **The model choice is inconsistent.** The chosen downside model (7) has adjusted R² 0.38, below (5)'s 0.45. The chosen upside model (6) has a lower adjusted R² than (5) (0.47 vs. 0.54) and essentially the same BIC as (7). Please harmonize samples and use a consistent selection criterion, preferably out-of-sample forecast loss such as QLIKE or MSE on a hold-out period.
- **The "chosen" UVP in Table 3 does not appear to be model (6).** In Panel C, "Chosen" correlates 1.00 with model (5) and only 0.79 with model (6). For DVP, "Chosen" correlates 1.00 with (4) and (6) and 0.99 with (7). Please verify which series are used downstream.
- **The forecasts use the full sample.** Expected semivariances are in-sample fits, which introduces look-ahead bias into a predictor later used in return forecasting regressions. Real-time (recursive or rolling) estimates should be used, at least as a robustness check.
- **HAC standard errors with overlapping daily observations** need the lag choice reported.

### 3.4 UVP's properties are highly model-dependent

Table 2 shows that UVP's minimum ranges from −138.25 (martingale) to −28.53 (model 5), and its SD from 9.86 to 2.48. Two implications follow:
- The headline features of UVP, namely negative crisis spikes, extreme kurtosis (≈50 in Table 11), and transitory dynamics, appear to be driven largely by how E^P(rv^U) is modeled.
- A negative UVP spike occurs whenever lagged realized upside variance is high relative to implied upside variance. This happens mechanically right after high-volatility months with large up-days, e.g., October–November 2008.

The interpretation that investors "reveal preferences for being exposed to upside variance risk" (Sections 1, 3.2.3, 5.3.2) is therefore hard to distinguish from P-forecast error. I would like to see:
- the stylized facts and predictability results for every UVP measure, not only the chosen one;
- a discussion of how much of the UVP variation is the P-forecast component versus the Q component.

### 3.5 Minor measurement points

- The text says the UVP minimum of −40.84 is "almost 13 times its standard deviation." With SD 3.78, it is about 10.8.
- Correlation p-values with NBER dummies and IP growth for persistent series (DVP AR(1) = 0.78) should account for serial correlation, e.g., by HAC or block bootstrap.
- The text says DVP and UVP are "statistically uncorrelated" (Table 3: 0.11) but also that UVP's negative spikes "coincide with" DVP's positive spikes. The relation is clearly state-dependent; a tail-dependence measure or crisis-subsample correlation would be more informative.

---

## 4. Empirical strategy for predictability

### 4.1 Inference with overlapping returns and persistent predictors

All tests rely on Newey–West standard errors with overlapping h-month returns, T = 324, and persistent regressors (DVP, DY). Bollerslev, Marrone, Xu and Zhou (2014), cited by the authors, emphasize that such inference can be badly sized. Please add:
- Hodrick (1992)-type standard errors or a bootstrap under the null of no predictability that preserves predictor persistence;
- a discussion of Stambaugh bias for DY, and for DVP as well.

### 4.2 Pooled regressions

The cross-sectional dimension adds little independent information, because all regressors are common U.S. time series and country returns are highly correlated. Two observations point to a problem:
- Table 8's pooled NW standard errors are roughly an order of magnitude smaller than Table 6's. For example, at h = 1 the SE on vpD is 0.0089 versus 0.0720, and on vpU 0.0208 versus 0.2081.
- F-statistics in the hundreds are implausible given country-level R² of 1–5%.

This strongly suggests that standard errors in Table 8 do not account for cross-sectional correlation. Driscoll–Kraay or two-way clustered errors (time and country) are required.

### 4.3 "Model (1) significantly outperforms the null"

The comparison in Table 5 has three problems:
- AIC, BIC and adjusted R² comparisons are not significance tests. The natural test is a Wald test of H₀: b_D = b_U for each country and horizon, with appropriate standard errors.
- The "100% outperform" rows are not consistent with the table. At h = 12, Canada (2790.50 vs. 2790.50; R² 3.59% vs. 3.59%), France, U.K., U.S. and Switzerland show ties, as does Hong Kong's BIC at h = 3. Identical adjusted R² after adding a regressor is itself surprising and worth checking numerically.
- The gains are often tiny: hundredths of AIC points and adjusted-R² improvements of a few basis points at h ≥ 6. The text ("significantly outperforms... for all countries and all horizons") overstates them.

### 4.4 Influential observations and the UVP short-horizon result

UVP has kurtosis around 50, and its largest values cluster in a handful of months (1997, 2008, 2011, 2015). The one-month UVP coefficient is the paper's most novel empirical finding. It is likely driven by a few leverage points, for example a deeply negative UVP in late 2008 followed by negative returns. Please report:
- results excluding 2008–2009, or winsorized UVP;
- leave-one-crisis-out estimates;
- influence diagnostics.

### 4.5 Missing controls and alternative explanations

Because UVP's negative spikes are largely driven by lagged realized volatility (Section 3.4), its predictive power may reflect the well-known relation between realized variance and subsequent returns. Please control for:
- lagged realized variance and semivariances, and implied variance (VIX²);
- a total VP built from the same P-model;
- credit spreads;
- local-country predictors, e.g., local DY or local VP as in Londono (2015);
- a global VP as in Bollerslev et al. (2014).

### 4.6 Currency denomination

Returns are in USD, so the predictability mixes local equity premia with currency premia. The authors note this (Section 4.2) but set it aside. Given that Londono and Zhou (2017) find VP predicts currencies, this matters for the transmission interpretation. Please decompose USD returns into local-currency excess returns and FX returns, and show which component DVP and UVP predict.

### 4.7 Out-of-sample evidence

Given small R², look-ahead in the predictor construction (Section 3.3), and specification search across seven P-models, out-of-sample R² (Campbell–Thompson) and Clark–West tests would materially strengthen the predictability claims.

### 4.8 Smaller points

- Table 6, h = 1: the DVP coefficient is negative (−0.1055). The "hump" description is fine, but this should be acknowledged.
- "The predictability patterns of both DVP and UVP remain statistically indifferent" (Section 4.2) needs a formal test of coefficient equality across models (1) and (3).
- The variance decomposition used (VARC = b·cov(fitted, x)/var(fitted)) can be negative. It is not an R² share in the usual sense, which the text should note.

---

## 5. Theoretical model and its link to estimation

### 5.1 The model does not deliver DVP and UVP

Eq. (33) gives total VP as a sum over the shocks' contributions. The paper then writes "≡ DVP + UVP" without deriving model-implied DVP and UVP, defined as Q-minus-P variance conditional on negative or positive returns. The variance contributions of downside and upside **shocks** are not the same objects as the empirical **semivariance-based** components. Deriving the model's semivariance premia, even approximately or by simulation, would be needed to claim the model "rationalizes" the components.

### 5.2 The GMM in Section 5.3.2 is a reduced-form projection

In Eqs. (35)–(38), DVP and UVP are each free linear combinations of four filtered state variables. The loadings are time-varying through z_t = u²_θ,t. This departs from the model in three ways:
- In the affine solution, loadings are constant functions of deep parameters (ξ₂, m₂, Σ). The time variation through z_t is ad hoc.
- The model implies sign restrictions, e.g., [(1 − m₂σ)^(−2) − 1] > 0 for shocks with positive kernel loadings. These are not imposed. Several estimated signs are hard to reconcile with them, e.g., the negative constant DVP loading on θp.
- Model parameters such as m₂ and ξ₂ are not estimated, so "through the lens of our model" statements are not disciplined by the model.

I suggest one of two routes:
- reframe Section 5.3.2 honestly as a reduced-form decomposition; or
- estimate the structural model with its cross-equation restrictions.

### 5.3 Possible circularity in the risk-aversion proxy

q_t is taken from Bekaert, Engstrom and Xu (2017), described as exploiting "a wide information set of asset and risk variables." If that information set includes option-implied or realized equity variance, then explaining DVP with qp is partly mechanical. That would also bear on BEX's own "risk aversion explains almost 90% of VP" result cited in Section 2. Please:
- list the inputs to q_t;
- show robustness using a risk-aversion proxy constructed without variance-related inputs.

### 5.4 Fit and identification of the GMM

- **Fit is modest.** The correlation of fitted and empirical DVP is 0.56, and 0.47 for total VP. Matching unconditional moments with large bootstrap SEs, e.g., UVP kurtosis 50.3 with SE 43.9 or skewness with SE 4.1, is a weak test.
- **The J-test is uninformative.** With 90 moment conditions, 16 parameters and T ≈ 324, the optimal weighting matrix is poorly estimated and the J-test has notoriously low power. A J p-value of 0.965 should not be read as validation. Report results with an identity or diagonal weighting matrix and a reduced instrument set.
- **The estimates look ill-conditioned.**
  - The UVP time-varying loadings are −9009.5 (SE 34.1) on θn and −561.8 on θp.
  - The VARC components are +106% (θn), −81% (θp) and +74% (qn).
  - Large offsetting contributions with tiny standard errors are a classic sign of near-collinearity among θ·z_t interaction terms.
- **qn has almost no variation.** Table 10 gives ρ = 0.9999 and an insignificant δ = 0.0044, and Figure 12 shows a range of roughly 605–625. Yet it accounts for 74% of UVP variance.
- **Generated regressors.** The state variables come from first-stage filters estimated on different samples (IP from 1947; q from BEX, apparently from 1986; VP from 1990). GMM standard errors should account for this, e.g., by bootstrapping the full multi-step procedure.
- **Abstract and text versus Table 12.**
  - The abstract and text say DVP is "mostly driven" by qp. In Table 12, qp accounts for about 41%, θp about 33% and θn about 19% (net). "Largest single contributor" is more accurate.
  - The text reports the time-varying qp coefficient as 159.573; the table gives 159.673.

### 5.5 Section 5.3.3: predictive-coefficient matching and integration channels

This is the weakest part of the paper.

- **The fitted ERPs are under-identified relative to the data.** For each horizon, 16 parameters are fit to 45 targets. The country-level predictive coefficients are themselves imprecisely estimated, with most country UVP and DVP coefficients insignificant at h ≥ 6 in Table 7. Cross-country heterogeneity is projected on only two time-invariant characteristics.
- **The jackknife statistics are numerically unstable.** Relative changes in Table 15 reach values like 133.37 and −152.91 (B1, h = 10) and 72.20 (C1, h = 1). A deletion causing a −499% change (−4.99 for qp at 4–6 months) means the remaining components roughly cancel. Ratios with near-zero denominators, averaged across horizons, are not reliable measures of importance.
- **The channel comparisons carry no measure of uncertainty.** The key comparisons in Table 16 (9.66 vs. 1.94; 1.29 vs. 0.71) have no standard errors, so the claim that "DVP transmits through financial integration, UVP through real integration" is not supported statistically.
  - A transparent alternative is to interact DVP and UVP directly with the country characteristics in the panel predictive regressions, with proper standard errors.
  - Another is a second-stage cross-country regression of estimated b_{i,h} on characteristics.
- **Measurement of the characteristics.**
  - Credit-to-GDP measures domestic financial depth, not financial integration. Trade-to-GDP measures openness. Please justify these proxies or use de facto integration measures such as cross-border holdings, Chinn–Ito, or capital flows.
  - State the measurement period: are the characteristics time-averaged?
  - Sources are inconsistent: World Bank in the text versus DataStream in the Table 13 note.
- **Labeling inconsistencies.**
  - The Table 15 caption describes panels as "same trade-to-GDP level as the U.S.," but the panels show ±1 SD.
  - The Figure 16 caption appears to swap the financial and real labels relative to the panel titles.
  - In Table 16 and the text, "(−1,0) and (0,1)" should presumably read (0,−1).
- **The structural parameters are never used.** The integration coefficients α¹ᵢ, α²ᵢ and B^US in Section 5.1.2 are not estimated. The v-loadings in Eqs. (41)–(44) are not linked to them, so the international model is used only as loose motivation.
- **Interpretation of the term structure.** Interpreting the short-horizon negative ERP loading on θn as evidence on "the term structure of the cyclicality of the equity risk premium" goes well beyond what an unconstrained curve-fitting exercise can support.

---

## 6. Do the results support the conclusions?

**Reasonably supported (conditional on fixing inference):**
- DVP is large, positive, persistent and countercyclical, and carries most of the total VP's predictive content at 4–12 months.

**Less well supported:**
- **UVP's distinct behavior.** Its sign, spikes and one-month predictability may largely reflect the physical-forecast model, the definitional mismatch (Section 3.1 above), and a few crisis observations.
- **The economic interpretation.** "DVP is driven by upside risk aversion; UVP by downside economic uncertainty" rests on a reduced-form projection with possible circularity and ill-conditioned estimates.

**Not yet supported:**
- The transmission-channel conclusions.

---

## 7. Presentation

- The paper effectively contains two papers: a measurement and predictability paper, and a structural interpretation paper. The second is considerably less convincing. Consider tightening Section 5 substantially, or moving the integration-channel analysis to a more transparent regression framework.
- Notation for uncertainty switches between c_n/c_p (model) and θ_n/θ_p (estimation); please unify. In Table 9, "δθp" appears twice (the second should be δθn); in Table 10, "δqp" appears twice.
- The text says the "***" markers in Tables 11 and 13–14 indicate the estimate lies "within the 90% CI," while elsewhere stars denote significance. This dual use is confusing.
- Typos and errors:
  - "General Methods of Moments"
  - "crisi"
  - "realizationsgiven"
  - "variabels" (Figure 17)
  - "New Zeland"
  - "Merton et al. (1973)"
  - "Assuming heteroskedastic shocks do not change" (footnote 5)
- Several figures (Figures 3–10) would benefit from a few summary panels or the pooled results, with the country-by-country plots moved to an appendix.

---

## 8. Requested revisions, in order of priority

1. Align the risk-neutral and physical semivariance definitions (corridor versus signed-increment) and re-establish the stylized facts.
2. Use real-time physical forecasts and a coherent selection criterion with comparable samples. Report all key results across P-models, especially for UVP, and resolve the "chosen model" inconsistency in Table 3.
3. Fix inference:
   - Hodrick or bootstrap standard errors for country regressions;
   - Driscoll–Kraay or two-way clustering for pooled regressions;
   - formal Wald tests of b_D = b_U.
4. Robustness of UVP's short-horizon predictability: exclude crisis episodes, winsorize, control for lagged realized and implied variance, and add out-of-sample tests.
5. Separate local-currency equity premia from FX components.
6. Either derive model-implied DVP and UVP and impose model restrictions, or present Section 5.3.2 as a reduced-form decomposition. Address the possible circularity of the BEX risk-aversion index, the near-constancy of qn, and multicollinearity in the interaction terms. Bootstrap the full multi-step procedure.
7. Replace the jackknife ratio analysis with direct, inference-based tests of the integration channels, and justify the integration proxies.

The topic is worthwhile and the data work is substantial. If the measurement and inference issues are resolved and the interpretive claims are calibrated to what the estimation can identify, the paper could make a solid contribution.