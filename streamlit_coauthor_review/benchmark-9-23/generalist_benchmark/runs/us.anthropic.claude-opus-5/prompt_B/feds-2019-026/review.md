# Referee Report

**Manuscript:** "Assessing Macroeconomic Tail Risk" (FEDS 2019-026)
**Authors:** Francesca Loria, Christian Matthes, Donghai Zhang

---

## 1. Summary of the Paper

The paper asks how identified macroeconomic shocks affect *macroeconomic tail risk*, defined following Adrian, Boyarchenko and Giannone (ABG, 2019) as low percentiles of the predictive distribution of four-quarter-ahead real GDP growth. The methodology is a two-step procedure. In step one (Section 2.1), the authors replicate ABG's quantile regression of average GDP growth over the next four quarters on a constant, current GDP growth, and the Chicago Fed NFCI, and construct the fitted values $q_{\tau,t}$ as time series of "risk" at each quantile $\tau$. In step two (Section 2.2), these fitted quantiles are used as *dependent variables* in Jordà (2005) local projections on six shock measures: Romer–Romer and Antolín-Díaz–Rubio-Ramírez monetary shocks, the Gilchrist–Zakrajšek excess bond premium (identified via timing restrictions in the LP itself), and three technology shocks (Galí long-run restriction, Fernald utilization-adjusted TFP growth, Barsky–Sims news). The estimated IRFs of four quantiles are then used to trace out shifts in a fitted skewed-$t$ predictive density (Section 2.3 / Figure 3).

The headline finding is that contractionary shocks of all types move the 10th percentile by more than the median or the 90th percentile, i.e., they "disproportionately increase downside risk." Section 4.4 argues that the transmission runs through the NFCI conditioning variable rather than through current GDP growth.

---

## 2. Overall Assessment

The paper addresses a question of genuine policy interest, is clearly written in places, and the illustrative Section 3 is a nice pedagogical touch. However, in its current form the paper has a fundamental identification/interpretation problem that, in my judgment, undermines the central claim. The exercise is, at its core, an exercise in projecting shocks onto a **linear function of two observable variables**. Once this is recognized, nearly all of the reported "findings" are mechanical consequences of the first-stage quantile regression coefficients, and the paper's substantive content is much thinner than advertised. I elaborate below. I would recommend **major revision** at best, and I am skeptical that the current framing can be salvaged without a substantially different empirical design or a much more honest reframing of what is learned.

---

## 3. Major Concerns

### 3.1 The results are largely mechanical, not empirical findings

This is my central concern. The first-stage object is
$$q_{\tau,t} = \hat\beta_{\tau,0} + \hat\beta_{\tau,g}\, g_t + \hat\beta_{\tau,n}\, \text{NFCI}_t,$$
a *linear combination of two observables*. Because the second stage (eq. 2.3) is also linear, the impulse response of $q_{\tau}$ to any shock is, up to the LP control set,
$$\beta_{\tau,s} = \hat\beta_{\tau,g}\cdot \mathrm{IRF}^{g}_{s} + \hat\beta_{\tau,n}\cdot \mathrm{IRF}^{\text{NFCI}}_{s}.$$
Therefore:

- The statement that the 10th percentile "responds more" than the median or 90th percentile is **guaranteed** whenever $|\hat\beta_{10,n}| > |\hat\beta_{50,n}| > |\hat\beta_{90,n}|$ — which is precisely ABG's well-known first-stage result (NFCI loads heavily on the left tail and weakly on the right tail). It is not a new finding about shocks; it is ABG's finding re-expressed.
- Consequently, the claim on p. 1 and in the abstract that the disproportionate effect holds "independently of what shock we look at" is not evidence of a robust economic regularity. Any shock that tightens the NFCI will mechanically compress the right tail less than the left. The paper has essentially one degree of freedom per shock (the IRF of NFCI, plus the IRF of GDP growth), not a rich distributional response.
- Section 4.4 "Inspecting the Economic Mechanism" is therefore not an inspection of a mechanism — it is an algebraic identity. The observation that "the impulse responses of the 10th quantile ... inherit the (inverse) pattern of the response of financial conditions" (p. 12, footnote 8) is exactly what the first-stage weights imply. The conclusion that "financial conditions are the key channel" (p. 13) is not established by the data; it follows from the choice of conditioning variables.

**What I would want to see.** If the authors wish to make claims about *shock-specific* distributional effects, they need a design in which the shape of the predictive distribution can respond to shocks in ways not pinned down by two observables. Options include: (i) include the shock (and its lags) directly in the quantile regression, as Linnemann–Winkler (2016) do, so that $\beta_\tau$ can vary with the shock; (ii) estimate quantile local projections of $y_{t+h}$ directly on the shock and controls (i.e., quantile-LP), which is the natural object if one wants "the effect of a shock on the $\tau$-th quantile of future growth"; (iii) allow state dependence (e.g., interact the shock with NFCI) so that the distributional response is not mechanically proportional. The authors dismiss (i) on p. 4 on the grounds that Linnemann–Winkler "can not distinguish between the two horizons $h$ and $s$." This is a weak justification — it is a modelling choice, not an econometric flaw, and it does not address the mechanical-ness problem.

### 3.2 A generated-regressand problem is ignored

The dependent variable $q_{\tau,t+s}$ is an estimated object: it depends on $\hat\beta_\tau$ from a full-sample quantile regression. The reported standard errors (Newey–West on eq. 2.3) treat $q_{\tau,t+s}$ as data. This is incorrect and the direction of the bias is not obvious a priori: the first-stage sampling uncertainty is common across $t$, so it induces a non-vanishing component of uncertainty in $\hat\beta_{\tau,s}$ (essentially a scaling uncertainty). Because the entire point of the paper is to compare $\beta_{10,s}$ with $\beta_{50,s}$ and $\beta_{90,s}$, and because those comparisons are driven by the first-stage coefficients, the first-stage uncertainty is *first-order* for the paper's claim. At minimum the authors should bootstrap the two stages jointly and report bands for the *difference* $\beta_{10,s}-\beta_{50,s}$. As it stands, the paper never formally tests its own headline claim: nowhere is there a test that the 10th-percentile response differs significantly from the median response. Figures 2, 5 and 6 show bands for one quantile at a time, which does not answer the question.

### 3.3 In-sample fitted values, look-ahead information, and the "risk" interpretation

$q_{\tau,t}$ is constructed using $\hat\beta_\tau$ estimated on the full sample, so the "risk measure" at date $t$ embeds information from dates after $t$. This is acceptable for a descriptive exercise but is uncomfortable when the object is labelled the perceived risk faced by a policymaker at $t$. Relatedly, footnote 4 (p. 3) notes that the authors date the fitted value at $t$ whereas ABG date it at $t+h$; this is a sensible convention but the authors should verify it is implemented consistently in the LP controls (lagged quantiles) and in Figure 7.

### 3.4 Sample-period heterogeneity and comparability across shocks

The six shocks have different samples (1973Q1–2007Q4 for RR; 1973Q1–2015Q4 for EBP; 1975Q1–2007Q3 for Galí/news; 1974Q1–2015Q3 for JF-TFP). The NFCI is available from 1971, but the quantile regression in step one is presumably estimated on the full available sample while the LPs use these sub-samples. Because the paper's claim is about a *common pattern across shocks*, the differing samples matter: the Galí and Barsky–Sims shocks exclude the Great Recession, whereas EBP and JF-TFP include it. Given how much the ABG results are driven by 2008–09, I would want to see (a) a common sample exercise, and (b) results excluding 2008–2010, to show the pattern is not a Great-Recession artifact.

### 3.5 Shock measures used as if exogenous, with no first-stage diagnostics

The RR and AR series, the Fernald TFP growth rate, and the two VAR-identified shocks are inserted directly into (2.3). Several issues:

- **RR shocks** are well known to be serially correlated and predictable; the paper includes lags of the shock as controls (p. 5), which helps, but no evidence is given on whether the resulting IRFs are sensible (e.g., does GDP fall? does the price level respond?). It would build credibility to show conventional IRFs (GDP, prices, FFR) alongside the quantile IRFs, especially given the RR "price puzzle" literature.
- **Fernald utilization-adjusted TFP growth** is a *series*, not a shock; treating its growth rate as an exogenous innovation is a strong assumption (it is autocorrelated and is itself an estimated residual with measurement error). The paper acknowledges nothing here.
- **Generated-regressor problem in reverse:** the Galí and Barsky–Sims shocks are estimated VAR residuals from separate VARs; their sampling error is ignored in the LP inference.
- The paper says $\hat\beta$ can be "interpreted as responses to one standard deviation shocks" (p. 9). Please state the standard deviation in each case and, more importantly, the units of the response (percentage points of annualized four-quarter growth). Magnitudes matter a great deal for the policy conclusion in Section 5 and are never discussed. For example, the RR monetary panel in Figure 2 shows a peak 10th-percentile response of roughly 1 percentage point — is that large or small relative to the average level of the 10th percentile (roughly $-$2% in ABG)?

### 3.6 Weak evidence and overreach in the conclusions

- For the AR monetary shock (Figure 2, top middle; Figure 5) the responses appear small and the bands wide; it is not clear the 10th-percentile response is statistically distinguishable from zero, let alone from the median response.
- The credit-shock interpretation on p. 10 — "policymakers counteract financial shocks, but ... it takes around a year for these measures to take effect" — is pure speculation offered without any supporting evidence (no policy-rate response is shown, no counterfactual). Either substantiate it or drop it.
- The JF-TFP results are described as broadly supportive, yet the text concedes (p. 10) that at horizons beyond three years the 10th-percentile response "becomes negative." Figure 2's bottom-right panel shows responses of order $\pm0.05$–$0.1$, i.e., essentially flat. Claiming this shock supports the headline result is generous.
- Section 5's policy statement — "there is reason to be especially wary of the consequences of contractionary policy shocks" — does not follow. Monetary policy shocks are, by construction, the *non-systematic* component of policy; a finding that they raise tail risk says little about optimal policy, and nothing about whether systematic tightening raises tail risk. This inference needs to be either substantially qualified or removed.
- The claim in Section 4.4 that "upside risk reacts substantially less to economic shocks than downside risk" is again mechanical (§3.1) and, more importantly, the paper presents it as corroborating ABG when it is in fact inherited from ABG's estimates.

### 3.7 The linearity of the framework sits awkwardly with the research question

The paper repeatedly invokes symmetry: "the response to a negative shock would be the mirror image" (pp. 8, 10). But the whole motivation for studying tail risk is that the economy is *not* well described by a linear, symmetric model. Since (2.3) is linear in the shock, the paper cannot speak to asymmetric effects of positive versus negative shocks, nor to state dependence (e.g., are tail effects larger when financial conditions are already tight?). These are arguably the most interesting questions in this space and would substantially raise the paper's contribution. At minimum, the authors should estimate (2.3) allowing separate coefficients on positive and negative shocks, and interactions with the initial level of NFCI.

---

## 4. Relationship to the Literature

The paper's positioning is too narrow. Beyond ABG and Linnemann–Winkler, the paper does not engage with:

- the literature on quantile/distributional local projections and on estimating conditional densities of macro outcomes;
- the growth-at-risk literature and its critiques (e.g., on out-of-sample performance of NFCI-based quantile forecasts);
- the large literature on asymmetric and state-dependent effects of monetary policy and financial shocks, which is directly relevant to the claim that contractionary shocks matter disproportionately;
- work on uncertainty/volatility shocks and on second-moment effects of identified shocks, which is close in spirit.

I do not ask the authors to cite any specific work I have not verified, but the current reference list (16 items, nearly all methodological) is thin for a paper making claims about tail risk transmission. The discussion of Plagborg-Møller and Wolf (2019) in footnote 2 is fine, but the paper's repeated appeals to "flexibility" (p. 2) as a virtue do not substitute for engaging with alternatives.

---

## 5. Data and Measurement

- Appendix A is serviceable but incomplete. Please report the estimation sample of the *quantile regression* (step one), the number of observations for each LP, the standard deviation of each shock, and the Newey–West bandwidth/lag truncation rule.
- NFCI is aggregated from weekly to quarterly averages (Appendix A); ABG use quarterly averages as well, but please confirm that the NFCI vintage/revision issue is immaterial (the NFCI is revised).
- Monthly monetary shocks are aggregated by *summing* within the quarter (p. 5, Appendix A). For RR this is standard; for the AR shocks (structural VAR innovations) summing is defensible but should be justified, and results using quarterly averages reported.
- The first-stage quantile regression uses only two regressors. Appendix C adds the LP controls to the quantile regression, but this changes the dependent variable across shocks, making cross-shock comparison impossible — the authors acknowledge this (p. 19) but do not resolve it. A cleaner robustness check would be a *common*, richer conditioning set (e.g., term spread, EBP, unemployment) used for all shocks.

---

## 6. Presentation

The paper is short and readable, but presentation needs work.

1. **Figures are seriously under-labelled.** Figure 2 and all appendix figures lack axis labels (units on the $y$-axis, "quarters" on the $x$-axis). Figure 3 (Difference in Fitted t-Distributions) has no panel titles in the version I read, no axes, and no legend explaining what the surfaces/lines represent; the note on p. 11 is not sufficient. The sentence "whenever a line is visible it means that posterior mass at that quantile of the original distribution has decreased" (p. 9) is confusing — "posterior mass" is the wrong term (there is no posterior here), and it is unclear what "a line is visible" means operationally. Figure 3 is central to the paper and currently uninterpretable.
2. **Figure 1** would be clearer with a common $y$-axis within rows and with an explicit statement of the parameter values used in each experiment.
3. The prose has a number of grammatical slips: p. 2, "Section (2) presents econometric methodology" (missing "the"); p. 4, "there are two distinct notions" is preceded by "Note that that"; p. 6, "The excess bond premium can transformed"; p. 6, "we ask how this measure of risk reacts" mixes tenses. Reference list has incomplete entries (Barnichon and Brownlees 2016 lists only "(11726)"; Favara et al. 2016 lists "(2016-10-06)"; Fernald 2012 and Plagborg-Møller–Wolf 2019 have no outlet or working-paper number).
4. The abstract and introduction promise a "flexible framework"; the body delivers a two-step linear procedure. I would recommend toning down the flexibility claims and instead being explicit and upfront about the mapping in §3.1 above — readers will find it, and it is better for the authors to own it.
5. Equation (2.1): the indicator functions should use $\beta_\tau$ inside, not $\beta$; as written the notation is inconsistent. Also, the standard check-function formulation is cleaner.
6. Section 3's phrase "increase in the shape parameter of our distribution, which is distributed according to a Gamma distribution" is awkward — the *variable*, not the distribution, is Gamma-distributed.

---

## 7. Constructive Suggestions (priority order)

1. **Confront §3.1 head-on.** Either (a) reframe the paper's contribution as "mapping identified shocks into the ABG growth-at-risk framework, where the transmission is by construction through NFCI and current growth," and drop claims to have discovered a mechanism; or (b) adopt a design in which distributional responses are not pinned down by two observables — my strong preference is direct **quantile local projections** of $y_{t+h}$ on the shock and controls, for $\tau \in \{0.10, 0.50, 0.90\}$ and $h = 0,\dots,20$. This delivers exactly the object the title promises and is no harder to implement.
2. **Joint inference.** Bootstrap both stages; report bands for $\beta_{10,s}-\beta_{50,s}$ and $\beta_{90,s}-\beta_{50,s}$, and formally test the headline claim.
3. **Common sample and Great Recession sensitivity.**
4. **Asymmetry and state dependence.** Separate positive/negative shocks; interact shocks with the initial NFCI level. These would turn a mechanical result into a genuine contribution.
5. **Validate the shocks.** Show conventional IRFs (GDP, prices, FFR, NFCI) for each shock so readers can judge whether the identification is delivering plausible dynamics in this sample.
6. **Report magnitudes and units** throughout, and relate them to the unconditional level and dispersion of the estimated quantiles.
7. **Fix Figure 3** and all figure labelling.

---

## 8. Genuine Strengths

- The research question is important and timely, and connecting identified structural shocks to the growth-at-risk framework is a natural and useful next step after ABG.
- Section 3 is a well-conceived pedagogical device; the discussion of how a "positive" shock that spreads the distribution implies a "negative" shock that compresses it (p. 8) is helpful and rarely spelled out.
- The distinction between the forecast horizon $h$ in the quantile regression and the projection horizon $s$ (p. 4) is a genuinely useful clarification, and the contrast with Linnemann–Winkler is well taken even if the justification for the authors' choice is incomplete.
- Using multiple shock measures per shock class (two monetary, three technology) is good practice.
- The EBP one-step identification via timing restrictions in the LP (p. 6, following Barnichon–Brownlees) is neatly done.

---

## 9. Recommendation

**Major revision.** The question is worth asking and the authors are clearly capable, but as written the paper's central empirical claim is close to an algebraic restatement of the first-stage quantile regression, the inference ignores first-stage uncertainty, and the headline comparison across quantiles is never formally tested. Addressing items 1–3 in §7 is, in my view, necessary before the paper can support the conclusions stated in the abstract and Section 5.