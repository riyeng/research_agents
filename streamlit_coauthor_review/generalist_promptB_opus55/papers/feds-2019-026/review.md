# Referee Report on "Assessing Macroeconomic Tail Risk" (Loria, Matthes, and Zhang, FEDS 2019-026)

## Summary

The paper asks how identified macroeconomic shocks move the conditional distribution of future U.S. real GDP growth, and in particular its left tail. The approach has three steps.

1. **Conditional quantiles.** Following Adrian, Boyarchenko and Giannone (2019, "ABG"), the authors estimate quantile regressions of average GDP growth over the next four quarters on a constant, the NFCI, and current GDP growth (eq. 2.1). The fitted values q_{τ,t} (eq. 2.2) are interpreted as "risk" at date t.
2. **Local projections.** These fitted quantiles are used as dependent variables in Jordà-style local projections on externally identified shocks (eq. 2.3). The shocks are:
   - Romer–Romer and Antolín-Díaz/Rubio-Ramírez monetary shocks;
   - a Gilchrist–Zakrajšek excess bond premium (EBP) shock identified by timing restrictions;
   - three technology shocks: Galí long-run, Fernald utilization-adjusted TFP growth, and Barsky–Sims news.
3. **Distributions.** The impulse responses of the 5th/25th/75th/95th quantiles are used to shift an average distribution, and a skewed-t is re-fitted at each horizon (Figure 3).

The headline findings are:

- contractionary shocks lower the 10th percentile more than the median and 90th percentile, i.e., they "disproportionately increase downside risk… independently of what shock we look at";
- the upper tail moves less than the lower tail;
- the channel is financial conditions, because the 10th-percentile responses mirror the NFCI responses (Figure 4).

The question is important to policymakers, and connecting the growth-at-risk literature to structural shocks is a sensible and timely idea. The paper is short, clearly motivated, and the intuition section (Section 3, Figure 1) is a useful pedagogical device. My main concern is that, as constructed, the empirical design largely mechanically determines the key findings. The paper's distinct contribution beyond (i) ABG's first-stage coefficients and (ii) standard impulse responses of the NFCI and GDP to shocks is therefore limited. There are also several identification and inference issues. I detail these below.

---

## Major Comments

### 1. The cross-quantile pattern and the "mechanism" are largely mechanical consequences of the first stage

The dependent variable in eq. (2.3) is q_{τ,t} = β̂_{0,τ} + β̂_{1,τ}·NFCI_t + β̂_{2,τ}·y_t, with τ-specific but time-invariant coefficients. Local projections are linear in the dependent variable. If the right-hand side were the same across τ, the impulse response would satisfy exactly:

β_{τ,s} = β̂_{1,τ}·IRF_s(NFCI) + β̂_{2,τ}·IRF_s(y).

Two implications follow.

**(a) The "disproportionate" response follows from ABG.** ABG's well-known finding is that the NFCI loading is strongly negative at low quantiles and close to zero at high quantiles, while the GDP loading is fairly flat across quantiles. Given this, *any* shock that tightens the NFCI will lower q_{10} more than q_{50} and q_{90}. Any shock that loosens it does the reverse. The result that this holds "independently of what shock we look at" is therefore essentially the statement that all these shocks move the NFCI in the expected direction. This is a much weaker and less novel claim than the abstract suggests. The asymmetry between downside and upside risk (end of Section 4.4) is likewise inherited from the first-stage coefficients rather than discovered in the second stage.

**(b) The mechanism analysis in Section 4.4 is close to tautological.** By construction, the only way a shock can move the conditional quantiles is through NFCI_t and y_t. If y loads roughly equally across quantiles, only the NFCI can generate differential movements across quantiles. Observing that the 10th-percentile response "inherits the (inverse) pattern of the response of financial conditions" therefore cannot be evidence that financial conditions are *the* channel through which shocks affect tail risk. The model rules out other channels a priori. The conclusion that "financial conditions are the key channel" (Introduction, Conclusion) is not supported as a finding.

The exact decomposition holds only approximately, because the controls (lagged q_τ) differ across τ. The authors should nevertheless:

- report the first-stage coefficients over their sample;
- show the decomposition explicitly;
- quantify how much of each β_{τ,s} is accounted for by β̂_{1,τ}·IRF(NFCI) versus β̂_{2,τ}·IRF(y).

I expect the decomposition to be near-exact. If so, the paper should be reframed. Alternatively, and more convincingly, the design should be changed so that the second stage can reveal something the first stage does not impose (see Comment 2).

Appendix C (adding local-projection controls to the quantile regression) is a step in the right direction. However, it does not address the logic above: the quantiles remain linear combinations of variables chosen by the researcher with fixed loadings.

### 2. Why not estimate the conditional quantiles of future GDP growth given the shock directly?

A more direct approach would run quantile local projections of the form

Q_τ(y_{t+s+h} | shock_t, controls_t) = a_{τ,s} + b_{τ,s}·shock_t + c_{τ,s}'controls_t.

The left-hand side would be h-quarter-average GDP growth starting at t+s. This keeps *both* horizons, h (how forward-looking the risk measure is) and s (the projection horizon). It also lets the data determine whether the shock moves the tails differently, without routing everything through NFCI and current GDP.

The paper's argument against the Linnemann–Winkler approach (Section 2.2) is that it cannot distinguish h and s. That is not obviously correct: one can index the dependent variable by both. The authors' other argument is "it is useful to use the same quantile measure for all shocks," which is a matter of convenience. At a minimum, the authors should:

- implement the direct quantile local projection as a robustness check;
- discuss explicitly how the two estimands differ.

The paper's estimand is E[q_{τ,t+s} | shock_t] − E[q_{τ,t+s} | no shock], i.e., the average response of a model-implied conditional quantile. This is not the response of the τ-th quantile of future GDP growth to the shock. The two coincide only under strong conditions, for example if the first-stage model is correctly specified and the shock affects the future distribution only through NFCI_t and y_t. This distinction deserves a careful discussion, because it determines what "tail risk responds to shocks" means.

Relatedly, I could not find a description of how the "average distribution" in Figure 3 is constructed. Possibilities include a skewed-t fit to the time-averaged fitted quantiles, or the average of fitted densities. Averages of quantiles are not quantiles of averaged distributions, so the construction matters for interpretation.

### 3. Linearity in the shock: symmetry is assumed, not found

Because eq. (2.3) is linear in shock_t, the response to a contractionary shock is by construction the mirror image of the response to an expansionary shock. Section 4.3 acknowledges this ("the response to a negative shock would be the mirror image"). Statements such as "contractionary shocks disproportionately increase downside risk" are therefore not separate findings.

A model of tail risk is arguably where sign and state asymmetries matter most. For example, monetary tightening may matter more for the left tail when financial conditions are already tight. Several extensions would make the paper substantially more informative:

- estimating separate responses to positive and negative shocks;
- allowing responses to depend on the initial state (e.g., high vs. low NFCI, or recession vs. expansion);
- relaxing the linear-in-NFCI first stage, e.g., with quantile-specific nonlinearity in NFCI.

### 4. Inference

**(a) Generated dependent variable.** The dependent variable is generated, yet the confidence bands (Newey–West) ignore first-stage estimation uncertainty in β̂_τ. With roughly 140 quarterly observations and tail quantiles, this uncertainty is non-trivial. A bootstrap that re-estimates both stages jointly (e.g., a block bootstrap over the full procedure) is needed.

**(b) The key comparison is never formally tested.** The central claim is about *differences* across quantiles: that q_{10} responds more than q_{50}/q_{90}. Yet Figure 2 shows bands only for the median, and Figure 5 shows bands only for the 10th percentile. The authors should report impulse responses and confidence bands for:

- q_{10} − q_{50};
- q_{90} − q_{10};

or for a downside-skewness measure. These should account for the correlation across quantile equations. Without such inference, "disproportionately" is not established.

**(c) The claim of uniformity across shocks seems overstated.** Visually:

- the AR monetary and JF-TFP responses are small in magnitude (axes on the order of ±0.1–0.2);
- the paper itself notes that the 10th-percentile response to the JF-TFP shock turns negative beyond three years.

The statement that the pattern holds "independently of what shock we look at" should be qualified, or supported by formal tests.

**(d) Further inference issues.**

- **Normalization.** Please state how the shocks are normalized to one standard deviation, particularly for the RR shock, which is summed within quarters.
- **Lag selection.** Please discuss the sensitivity of the results to the number of lags.
- **Bias at long horizons.** Local projections with persistent dependent variables can have finite-sample bias at long horizons, which deserves comment.

### 5. Identification of the individual shocks

**EBP shock.** The description in Section 2.3 appears internally inconsistent.

- The text says the EBP "affects interest rates contemporaneously but has no impact on prices and economic activity within a quarter."
- The controls listed are the *contemporaneous* federal funds rate and *lags* of the EBP, CPI, and GDP.

Controlling for the contemporaneous FFR orders the FFR *before* the EBP, which means the EBP shock does not affect the FFR within the quarter. This is the opposite of the stated assumption. Conversely, to impose that the EBP shock has no contemporaneous effect on prices and output, contemporaneous CPI and GDP should be included as controls. Please clarify the exact timing assumptions and specification.

There is also a deeper problem: the NFCI contains credit-spread and risk-premium measures that co-move strongly with the EBP contemporaneously. With q_{τ,t} a function of NFCI_t, the impact response of the quantiles to an "EBP shock" is close to a regression of the NFCI on one of its own components. This makes the EBP result, and the claim that financial conditions are the channel, close to circular. The authors should:

- report the contemporaneous correlation between the EBP and the NFCI;
- consider identification schemes that do not rely on contemporaneous timing between two financial indicators.

**JF-TFP.** The growth rate of utilization-adjusted TFP is not a structural shock. It is serially correlated and partly predictable, and including lags of the "shock" and of productivity growth only partially addresses this. Please justify treating it as exogenous, or replace it with, for example, the innovation from a forecasting regression.

**Galí shock.** Long-run restrictions with differenced hours are known to be sensitive to the hours specification (levels vs. differences) and to low-frequency movements. A brief robustness check or discussion would help.

**RR shock.** The sample (1973Q1–2007Q4) includes the pre-1983 period, during which RR shocks are known to be large and influential. Results should be shown for post-1983 subsamples. In addition, the RR first stage regresses the *change in the intended* funds rate on Greenbook forecasts, not the target level as stated.

**Differing samples.** Sample periods differ across shocks: 1973–2007 for monetary, 1973–2015 for EBP, 1975–2007 and 1974–2015 for technology. Cross-shock comparisons are therefore confounded by sample composition, notably the inclusion or exclusion of the Great Recession. Please either harmonize the samples or show results on a common sample.

**First-stage sample.** It is unclear whether the first-stage quantile regression is estimated on the ABG sample or on each shock's sample. Please specify.

### 6. Measurement of "tail risk"

The paper defines tail risk as the *level* of the 10th percentile. That level moves one-for-one with the location of the distribution. A shock that shifts the whole distribution down "increases tail risk" in this sense, even with no change in shape. The paper's own Section 3 makes clear that the informative object is the movement of q_{10} *relative* to other quantiles.

I recommend reporting shape-based measures as primary outcomes, for example:

- the downside spread q_{50} − q_{10};
- ABG's expected shortfall or relative entropy measures;
- the skewness parameter α of the fitted skewed-t.

This would also make Figure 3 easier to interpret, since it currently plots density differences that conflate location and shape.

### 7. Interpretation and speculative claims

- **EBP crossing.** The interpretation that the crossing of the 10th and 90th percentile responses to the EBP shock after one year reflects lagged policy responses (Section 4.2) is speculative. It is also testable: show the FFR response to the EBP shock. Alternatively, the pattern may simply reflect mean reversion of the NFCI combined with the first-stage loadings.
- **Policy implications.** The Conclusion states that "there is reason to be especially wary of the consequences of contractionary policy shocks." Given the identical, linear treatment of all shocks and the mechanical channel discussed above, this policy implication needs considerable qualification. It also conflates policy *shocks* (unanticipated deviations) with systematic policy.
- **Predictive validity of the first stage.** The interpretation of q_{10} as "risk" presumes that the ABG specification is a good conditional-quantile model. A brief check would strengthen the paper, for example out-of-sample quantile scores of the first stage over the shock samples, or evidence that NFCI adds predictive content for the lower quantile in these subsamples. I note that the predictive content of financial conditions for lower quantiles has been debated.

### 8. Positioning relative to the literature

The paper states that the effect of shocks on tail risk "has been studied substantially less" and that the paper "fills this gap." The literature review is very brief. The paper should engage more with:

- quantile-regression and quantile-VAR approaches to growth-at-risk and its term structure;
- nonlinear and state-dependent local projections;
- structural models with occasionally binding financial constraints, which generate the asymmetries the paper discusses.

The point of departure from ABG would be clearer if the authors stated precisely what their second stage adds beyond combining ABG's coefficients with standard impulse responses of the NFCI and GDP.

---

## Minor Comments

1. **Figure 3 is missing** from the version I received (only the caption appears). The text also refers to "posterior mass," which is inappropriate in a frequentist exercise. Please describe precisely what is plotted, including units and the baseline distribution.
2. **Confidence bands.** "90% significance level" should read "90% confidence bands" (Figure 2 and Appendix notes).
3. **Fitting the skewed-t.** Please clarify how the four quantiles are used to "exactly match" four parameters. Discuss whether a solution always exists and is unique, and whether quantile crossing ever occurs after shifting by the impulse responses.
4. **Footnote 4.** The dating convention (assigning the forecast of y_{t+h} to date t) is reasonable but should be stated in the main text, since it governs the interpretation of s = 0.
5. **Units.** Please state units on all figures (percentage points of annualized four-quarter GDP growth per one-standard-deviation shock). Please also report the standard deviation of each shock series.
6. **Controls for technology shocks.** Clarify whether the lagged quantiles are also included for the technology shocks. Section 2.3 lists only lags of the shock, GDP per capita growth, and productivity growth.
7. **NFCI aggregation.** The NFCI is constructed from weekly data and is not seasonally adjusted (Appendix A). Discuss whether quarterly averaging introduces any timing issues relative to the shocks.
8. **Figure 7 and footnote 8.** Footnote 8 refers to a GDP-growth impulse-response figure in Appendix B. Figure 7 is labeled as the response of average GDP growth y_{t+h}. Please clarify whether this is the conditioning variable y_t or the future outcome, and reconcile the text.
9. **Typos and wording.**
   - "The excess bond premium can transformed…";
   - "by the estimating the sequence";
   - "Note that that";
   - "make 'bad' outcomes more tolerable" (consider "less severe");
   - the disclaimer refers to "the author" for a three-author paper;
   - "Section (2)" should be "Section 2".
10. **Section 3.** The intuition section is helpful but could be shortened. Please describe the Gamma example explicitly (which parameter changes, and by how much).

---

## Assessment and Recommendation

The paper addresses a policy-relevant question with a transparent and easily replicable design. The idea of linking growth-at-risk measures to identified shocks is valuable. However, as currently implemented:

- the main cross-quantile result and the "financial conditions channel" are largely implied by the first-stage specification inherited from ABG together with the sign of the NFCI responses;
- symmetry across contractionary and expansionary shocks is imposed rather than estimated;
- inference ignores first-stage uncertainty and does not test the key cross-quantile differences;
- the identification of some shocks (EBP, JF-TFP) is either inconsistently described or questionable.

A substantially revised version would make a more convincing contribution if it did the following:

- estimated quantile responses directly (quantile local projections) or otherwise allowed the second stage to reveal features not imposed by the first;
- tested cross-quantile differences with inference that accounts for the generated dependent variable;
- allowed for sign and state asymmetries;
- clarified the shock identification;
- harmonized the samples.

**Recommendation: Major revision.** In its current form the contribution is too incremental, and the main claims are not adequately distinguished from mechanical implications of the design.