# Referee Report

**Manuscript:** "Consumption Heterogeneity: Micro Drivers and Macro Implications" (FEDS 2020-005)
**Authors:** Edmund Crawley and Andreas Kuchler

---

## 1. Summary of the Paper

The paper has two goals. First, it proposes a modification of the Blundell–Pistaferri–Preston (2008, henceforth BPP) covariance-restriction approach to estimating the sensitivity of consumption to permanent and transitory income shocks. Two departures from BPP are central: (i) the income and consumption processes are written in continuous time and then explicitly time-aggregated to annual frequency, following Working (1960) and Crawley (2019); and (ii) rather than assuming a random walk in consumption, the authors allow a fully flexible ("generic") consumption impulse response to a transitory shock that is restricted only to die out within two years. Identification comes from variances of $N$-year income growth and covariances of $N$-year income and expenditure growth for $N=3,4,5$ (equations 3 and 5), estimated by diagonally weighted minimum distance.

Second, the method is applied to Danish administrative registry data (2003–2015; 7.66 million household-year observations), with expenditure imputed from the budget identity à la Browning and Leth-Petersen (2003). The authors estimate a population-average marginal propensity to expend (MPX) out of transitory income of 0.50 and out of permanent income of 0.72 (vs. 0.12 and 0.81 when BPP's original method is applied to the same data — appendix E). They document a monotone negative relation between liquid wealth and MPX (Figure VI), a non-monotone relation with net worth (Figure VII), and a declining MPX in unhedged interest rate exposure (URE), net nominal position (NNP), and income (Figure VIII). Finally, they compute Auclert's (2019) five sufficient statistics (Table V): $M = 0.52$, $\mathcal{E}_Y = -0.03$, $\mathcal{E}_P = -0.75$, $\mathcal{E}_R = -0.26$, $S = 0.49$, using national-accounts data to allocate residual URE/NNP exposures across sectors so that aggregate exposures net to zero. They conclude that the interest-rate exposure channel of monetary policy is roughly five times larger than the intertemporal substitution channel.

---

## 2. Overall Assessment

This is a careful, well-motivated, and useful paper. The combination of (a) a methodological point that is genuinely important and under-appreciated (time aggregation), (b) a dataset of exceptional quality and size, and (c) a direct link to a well-known theoretical decomposition (Auclert 2019) makes for a valuable contribution. Section 3.1 and Figure I in particular are an unusually effective piece of exposition: the simple regressions of $N$-year consumption growth on $N$-year income growth, benchmarked against complete markets, Solow, and buffer-stock predictions, convey the identifying logic transparently and already deliver much of the paper's punchline about liquid-wealth heterogeneity.

That said, I have substantial reservations about several links in the chain, particularly (i) the interpretation of the estimated $\psi$ as an MPC/MPX-like object, (ii) whether the imputation-based expenditure measure can bear the weight placed on it given that income enters both sides of the key covariance, and (iii) the mapping from the estimated statistics to the quantitative monetary-policy conclusion. My sense is that the paper is publishable in a good field journal or (with strengthening) a general-interest journal, but the identification and measurement concerns below need to be addressed more forthrightly, and some of the headline claims need softening.

---

## 3. Importance and Originality

The research question — how MPCs vary across the dimensions that determine monetary-policy redistribution — is clearly first-order given the HANK literature (Kaplan, Moll, and Violante 2018; Auclert 2019). The paper's originality lies less in posing the question than in the methodological fix and the data. On the methodological side, the observation that time aggregation invalidates the Kaplan–Violante (2010) result that BPP's period-0 transitory coefficient is robust to downstream consumption dynamics (footnote 4, and appendix E) is a genuinely valuable contribution. Appendix E is, in my view, one of the most important parts of the paper: applying BPP to the Danish data yields $\psi = 0.12$; adding time aggregation alone yields $\psi = 1.50$ and $\phi = 1.18$ — transparently absurd values that demonstrate the random-walk assumption cannot be maintained. This deserves more prominence than an appendix.

However, the originality of the *empirical* findings should be calibrated more honestly. The negative liquid-wealth/MPC gradient, the wealthy-hand-to-mouth taxonomy, and the finding that negative-URE households have higher MPCs are all previously documented (Violante, Kaplan, and Weidner 2014; Fagereng, Holm, and Natvik 2016; Gelman 2016; Cloyne, Ferreira, and Surico 2019). The contribution is precision and completeness, not sign discovery. The abstract's framing ("we find that households that stand to lose from an interest rate hike are significantly more responsive") could be read as claiming more novelty than is warranted.

---

## 4. Theoretical / Conceptual Argument

### 4.1 What is $\psi$?

My most serious conceptual concern is the interpretation of the paper's central parameter. Section 3.3 defines
$$\psi = \frac{\text{Cov}(\tilde c, \tilde y)}{\text{Var}(\tilde y)}$$
where $\tilde y$ and $\tilde c$ are within-year *totals* of transitory income and of consumption arising from transitory impulses (equations 4 and 6). The authors are commendably candid that this is "approximately a six-month MPX" only if transitory shocks have no persistence, and that otherwise the object is "if income is higher by one unit this year due to transitory factors, then consumption this year will be expected to be higher by $\psi$ units" (p. 14).

This candor is welcome, but the paper does not then live by it. Throughout Sections 5–7, $\psi$ is treated as if it were an MPC/MPX comparable to (a) the natural-experiment estimates in Table I and (b) the MPC objects in Auclert's (2019) formulas. These are not the same. Specifically:

- **The comparison horizon is ambiguous and shock-dependent.** If $f(t)$ has some persistence (appendix B suggests it does — see the discussion of $\text{Var}(\Delta y)$ lying below the no-persistence benchmark), then $\psi$ mixes the response to income received early in year $t$ with the response to income received late in year $t$, and also includes the mean-reverting portion of income received in year $t$ from shocks that arrived in year $t-1$. The statement on p. 22 that "these households... spend over 80% of income shocks in the year that it arrives" is not something the estimator delivers cleanly.
- **Auclert's $\mathcal{E}_R$ requires a specific object.** In Auclert's derivation, the relevant MPC is the response of date-0 consumption to a date-0 windfall in a discrete-time model whose period length is the period over which the interest-rate innovation is realized. Substituting $\psi$ — a within-year covariance ratio averaged over arrival times — into equation (8) involves an approximation whose error is not quantified. Given that the paper's headline number ($\mathcal{E}_R = -0.26$) is then compared to $\sigma S \approx 0.05$, a factor-of-five claim rests on this approximation being good to well within a factor of five. I would like to see a simulation exercise: take a calibrated model (e.g., the Carroll et al. 2017 model already used in Figure I), compute the *true* Auclert statistics from the model's policy functions, then apply the paper's estimator to time-aggregated simulated data, and compare. Appendix F does something in this spirit for the persistence bias but does not address the mapping from $\psi$ to the Auclert object.

### 4.2 The two-year restriction and identification

The claim that the method is "robust to many forms of misspecification" (p. 2) is overstated given what is actually shown. Appendix F concedes that a slower-than-two-year decay biases $\psi$ downward, and the exponential-decay simulation shows the bias is non-trivial precisely for *low* true MPCs (the region relevant for the top liquid-wealth quintile and the top URE deciles). This matters directly: the paper's monetary-policy conclusion depends on the *gradient* of MPX across URE deciles, and a bias that is larger in absolute terms for the low-MPX groups will *widen* the estimated gradient and *inflate* $|\mathcal{E}_R|$. The text notes the bias "is small, especially for all but the most liquid households" (footnote 17) but does not translate this into a bound on $\mathcal{E}_R$. Please do so.

Table F.1 is useful but less reassuring than claimed. The claim that "results are not changed dramatically even when $N=1,2$" conflicts with the paper's own logic: $N=1,2$ are excluded precisely because the two-year assumption is violated there, so agreement between $N=1,2$ and $N=3,5$ is as consistent with both being biased by similar amounts as with neither being biased. More importantly, the range of variation in Table F.1 (0.58 to 0.68) is not negligible relative to the differences the paper emphasizes across URE deciles.

### 4.3 The RIP/HIP discussion (Appendix H)

Appendix H is honest but ultimately unsatisfying. The defence — that the near-linearity of $\text{Var}(\Delta^N y)$ in $N$ around $N=3,4,5$ means the method is "somewhat robust" — requires the assumption that the consumption response to a persistent-growth component equals the response to a random-walk innovation. Guvenen (2007) is cited in support, but this is precisely the assumption a HANK modeler would want to interrogate, since learning about one's own growth profile is not the same as a permanent shock. Given that $\phi$ is one of two headline parameters and enters nothing in the Auclert calculation, I would suggest either (a) running the estimator on simulated HIP data to bound the bias, or (b) demoting the permanent-MPX results to a secondary role and being explicit that the identification of $\phi$ is more fragile than that of $\psi$.

---

## 5. Data and Measurement

### 5.1 Strengths

The data are excellent for this purpose: population coverage, third-party-reported income and wealth, low attrition by construction, and — crucially for Section 6 — loan-level information on mortgage interest-rate reset dates. The ability to reconcile household URE/NNP with the financial accounts so that aggregate exposures net to zero (Table IV, appendix D) is a genuine improvement over Auclert's (2019) lump-sum-rebate assumption and over Fagereng, Holm, and Natvik (2016).

### 5.2 The imputation problem is more serious than the paper allows

Section 7.1.2 argues that measurement error in imputed expenditure is innocuous provided it is uncorrelated with *labor income growth*. This is the right condition, but the paper's discussion does not establish that it holds, and there are mechanical reasons for concern.

Expenditure is constructed as $\bar C_t = \bar Y_t - P_t - \Delta NW_t$, where $\bar Y_t$ includes labor income. Therefore any error in measuring $\Delta NW_t$ enters $\bar C_t$ directly, and — more subtly — the *definition* of $\bar C$ places $\bar Y$ on both sides of the key covariance $\text{Cov}(\Delta^N \bar c, \Delta^N \bar y)$. Concretely:

- **Off-balance-sheet saving.** The paper acknowledges (p. 34) that off-balance-sheet saving is counted as expenditure, so "our estimate of the MPX would increase one-to-one for each percentage point of saving out of income shocks performed off balance sheet." This is exactly a bias that is correlated with income growth by construction: if a household receiving a positive income shock saves any of it in a vehicle not observed by the register (cash, foreign accounts, home improvements, jewelry, durable non-car goods that are recorded as expenditure but are actually savings-like), $\psi$ is biased up. The dismissal — that this would matter only for "the super wealthy 0.1%" — is unpersuasive. Cash holdings are not observed (appendix D notes that banknotes and coins are not in the microdata), and cash is precisely a vehicle low-liquid-wealth households might use. The paper's headline finding of MPX $\approx 0.8$ for the lowest liquid-wealth quintile is the estimate most vulnerable to this. Is there any way to bound cash holdings, e.g., using ATM/transaction data or the aggregate currency residual in appendix D?
- **Housing-transaction exclusion is not innocuous.** Households are dropped for five-year windows containing a housing transaction, which is the binding selection criterion (p. 20) and roughly halves the sample. Housing transactions are plausibly *correlated with income shocks*: a large positive permanent shock induces a move. This is a selection-on-the-outcome problem, not just a loss of power. Since trading up is a large expenditure that the paper cannot see, the sample-selection induced bias on $\phi$ could be substantial and is not addressed. Similarly, home improvements — a major durable expenditure that would be counted as consumption in the imputation while being saving in economic terms — are not discussed.
- **Equity returns.** The naive assumption that stock-holding households earn the Danish market return (p. 18) is acknowledged to produce error. The robustness check in appendix J (dropping households with >$10,000 in stocks) is reassuring for the liquid-wealth and URE gradients, but I could not find a version of Table V (the sufficient statistics) computed on that subsample. Since the top URE/NNP deciles are exactly the stock-holding households and their low MPX drives $\mathcal{E}_R$ and $\mathcal{E}_P$, please report the sufficient statistics under this restriction.
- **Negative imputed expenditure.** 3% of household-years have negative imputed expenditure and are dropped. As appendix J notes, this trimming is one-sided and biases mean expenditure up; the figure shows this matters most for wealthier households. Again, the implication for Table V should be reported, not just for the wealth/URE gradients.
- **Cross-validation.** Figure V (from Abildgren et al. 2018) shows aggregate agreement with national accounts, which is necessary but far from sufficient — aggregate agreement is consistent with large, systematically signed household-level error. The paper appeals to Baker, Kueng, Pagel, and Meyer (2018) for the claim that the income–imputation-error relation is "economically small" in German data; since that is the single most load-bearing external validation in the paper, it would be worth quantifying what "small" means there and whether the magnitude is small relative to $\psi = 0.5$.

### 5.3 Residualization and the definition of "unexpected"

Income shocks are the residuals from a regression on age, year, education, marital status, homeowner status, children, and interactions (Section 4.1). Two points:

1. Homeowner status is included as a control. Since homeownership is an outcome correlated with wealth and with the MPX groupings, including it in the residualizing regression may absorb variation in a way that interacts with the sample splits. A brief robustness check without it would help.
2. The 1% trims on both the level and the change of income are applied *before* estimation, and Section 5 concedes that "the estimates of income variance we obtain are highly sensitive to our treatment of outliers, but our MPX estimates do not change" (p. 22, footnote 33). Given that $\psi$ is a ratio of a covariance to a variance, invariance of the ratio to trimming while its components move a lot is worth documenting explicitly in the main text, not just asserted with a pointer to an appendix.

---

## 6. Empirical Strategy, Estimation, and Inference

### 6.1 Overidentification

Footnote 18 reports that the Sargan–Hansen J-test strongly rejects, dismissed as "not surprising given the sample size." This is too quick. With 96 moments and 4 parameters, a strong rejection means the model is measurably misspecified; the question is *how* and whether the misspecification matters for the parameters of interest. The authors have the tools to diagnose this: report the fitted-vs-empirical moments (analogous to Figure H.1, which is very informative) for a few representative groups, and identify which moments the model fails to match. If the model systematically under- or over-fits the $N=5$ covariances, for instance, that speaks directly to the RIP/HIP and two-year-persistence concerns.

### 6.2 Standard errors and inference

The confidence intervals in Figures VI–IX and the standard errors in Table V are reported but the inference procedure is not described. Are these bootstrapped? Analytic DWMD standard errors? Do they account for (a) the overlapping nature of the 3-, 4-, and 5-year growth windows within a household, (b) clustering at the household level, and (c) aggregate/time effects, which are likely to induce cross-household correlation in residuals even after year dummies (year dummies remove the mean but not the covariance structure)? Point (c) is important: with aggregate shocks, the effective number of independent observations for the *permanent*-shock moments may be far smaller than 7.7 million, and the standard errors in Table V (0.01–0.03) would be understated. This is the standard Moulton/aggregate-shock problem and deserves a paragraph.

### 6.3 Construction of the sufficient statistics

Table III defines $M$, $\mathcal{E}_Y$, $\mathcal{E}_P$, $\mathcal{E}_R$, $S$. Two issues:

1. **The standard errors in Table V presumably reflect only sampling error in the estimated MPXs**, treating the out-of-sample MPX assumptions (Table IV) and the URE/NNP allocations as known. Since the paper states (p. 30) that the financial-sector MPX assumption is "the most quantitatively important" choice, the reported standard errors substantially understate the uncertainty in $\mathcal{E}_R$ and $\mathcal{E}_P$. Please report a sensitivity table: how do $\mathcal{E}_R$ and $\mathcal{E}_P$ vary as the financial-sector/pension/corporate MPX ranges over, say, 0 to 0.3? Table IV suggests that raising the financial-sector MPX from 0.1 toward 0.2 would move the $\mathcal{E}_R$ component from +0.05 to +0.10, i.e., materially shrink $|\mathcal{E}_R|$. This is arguably the single most important robustness exercise in the paper and it is absent.
2. **The claim that the out-of-sample assumptions are "conservative"** (pp. 29–30) is asserted repeatedly but only loosely argued. For the financial sector the direction is clear (a higher MPX out of bank-intermediated wealth shrinks $|\mathcal{E}_R|$, so 0.1 is conservative). But for the young, with negative exposures, the text says choosing a low MPX is conservative — yet 0.5 is set "in line with the rest of the population," and the young in the data likely have *higher* MPXs (Figure B.2 suggests MPX declines with age). If the young's true MPX exceeds 0.5, then the assumption *understates* $|\mathcal{E}_R|$, which is indeed conservative — but the text's reasoning is hard to follow. Please restate the sign of each assumption's effect on $\mathcal{E}_R$ explicitly in Table IV.
3. **Assuming zero within-bin heterogeneity** is described as conservative. That depends on the covariance between MPX and exposure *within* bin. For the "old" bin, which contains both wealthy retirees (positive URE, low MPX) and indebted near-retirees (negative URE, high MPX), a positive covariance would mean the assumption understates $|\mathcal{E}_R|$; a negative one the reverse. A sentence justifying the sign would help.

### 6.4 Does the conclusion follow?

The abstract and Section 6.4 assert that $\mathcal{E}_R = -0.26$ makes the interest-rate exposure channel "substantially larger than the intertemporal substitution channel that is at the core of representative agent New Keynesian models." Two caveats:

- The comparison uses $\sigma = 0.1$ from Best et al. (2019), which is at the very low end of the literature. Havranek's (2015) meta-study (cited by the authors) gives 0.3–0.4 from micro studies. With $\sigma = 0.4$ and $S = 0.49$, the substitution channel is $0.20$, comparable to $0.26$, not five times smaller. The paper should present the comparison as a range, and note that the "five times" figure depends on adopting the single lowest available estimate of $\sigma$.
- Footnote 46 correctly notes that the decomposition does not permit comparison with the aggregate income channel because $dY/Y$ is not modeled. Since $M = 0.52$ is large and the general-equilibrium income response to monetary policy is the dominant channel in Kaplan, Moll, and Violante (2018), the reader may over-read the paper's claim as "interest-rate exposure is the main channel." A sentence clarifying that $\mathcal{E}_R$ is a *partial* channel, and that the aggregate income channel is likely larger still, would guard against this.
- Finally, the Auclert decomposition itself is a static, one-period-shock approximation with no policy lags, no investment, and constant $\sigma$ and $\gamma$ across households. The paper acknowledges this ("while the dynamics here are clearly stylized," p. 27) but the conclusion is stated with more confidence than the framework supports.

---

## 7. Robustness, Alternative Explanations, External Validity

### 7.1 Robustness

The appendices are substantial and the authors have clearly thought hard about many threats (persistence, RIP/HIP, time-varying risk, durables, sample definitions, logs vs. levels). Appendix G's use of the car registry to build a nondurable proxy is clever and worth more prominence. The finding that the nondurable MPC is ~10% lower than the total MPX for low-liquid-wealth households but falls from 0.25 to 0.17 for the top quintile is genuinely informative, and — as the authors note — implies an upward bias in the estimated MPX *gradient* that would inflate $|\mathcal{E}_R|$. The paper says this bias "will cause the heterogeneous channels of monetary policy to appear smaller than they actually are" (p. 57) — I believe this has the sign backwards, since the bias is concentrated in the *low*-MPX (high-liquid-wealth, positive-URE) group and thus *flattens*... actually, biasing the top-quintile MPX *upward* flattens the gradient and shrinks $|\mathcal{E}_R|$. The authors should recheck and state the sign carefully; as written I could not follow the logic.

### 7.2 The elephant in the room: are the MPXs too high?

The paper is admirably honest that "the magnitude of MPCs, especially for households with the most liquid assets, is difficult to reconcile with theory" (p. 2) and that "the current generation of heterogeneous agent models struggle to fit the high sensitivity to income that we observe" (p. 36). But this raises the alternative interpretation that the estimator is picking up something other than a causal MPC. Two candidates deserve explicit treatment:

1. **Anticipated income variation / measurement of the information set.** The residualization removes only observables. If a substantial fraction of what the estimator labels "transitory shocks" is in fact anticipated (bonuses, seasonal work, known contract endings), then consumption co-moves with income for reasons unrelated to liquidity constraints, and $\psi$ overstates the response to *news*. This is a well-known critique of the covariance-restriction approach and is not discussed. The fact that the data look "closest to the Solow model" in Figure I — i.e., near rule-of-thumb behavior at all horizons — is arguably as consistent with anticipated income variation as with hand-to-mouth behavior.
2. **Mechanical income-in-both-variables correlation.** As noted in §5.2, $\bar C$ is constructed with $\bar Y$ on the right-hand side. Any error in $\Delta NW$ that is *negatively* correlated with income growth (e.g., unobserved saving vehicles, as above) mechanically inflates $\psi$ toward 1. It is worth asking what $\psi$ the estimator would deliver under a null of *complete markets* with realistic measurement error in $\Delta NW$: if the answer is much above zero, the estimator is not cleanly informative.

A validation exercise would be extremely valuable here. Denmark has no lottery register comparable to Norway's, but there may be plausible quasi-experiments in the Danish data (tax refund timing, the 2009 tax reform, the 2013 early release of frozen pension contributions — the "SP" payouts — if those are in the register). Comparing an event-study MPC to the covariance-based $\psi$ for the same households would be the single most convincing addition to the paper. If such an experiment is unavailable, the authors should say so and be more circumspent about the level of $\psi$ while retaining confidence in the cross-sectional pattern.

### 7.3 External validity

The paper is appropriately cautious in footnote 37 about the Danish mortgage market: with ~40% variable-rate mortgages and household debt-to-income roughly twice the U.S. level, $|\mathcal{E}_R|$ in Denmark should exceed the U.S. value nearly mechanically. This caveat is important enough to belong in the abstract and conclusion, not a footnote, since readers will otherwise take -0.26 as a general number. Relatedly, the very high level of Danish social insurance (noted on p. 22 as a reason permanent variance exceeds transitory variance, in contrast to U.S. estimates) means the income process — and thus the mapping from shocks to consumption — differs materially from the U.S. benchmark that HANK models are typically calibrated to.

---

## 8. Clarity, Organization, and Presentation

The paper is generally well written and the intuition sections are strong. Specific issues:

1. **Table I is essentially unreadable** — the text appears rotated/mirrored in the rendering I received, and column headings do not align with entries. This must be fixed. Several axis labels in Figures VI–IX and appendix figures ("$\phi$ Permanent MPX", "$\psi$ Transitory MPX") are similarly garbled.
2. **Appendix E should be promoted to the main text**, probably as a subsection of Section 3.4 or Section 5. The contrast between $\psi = 0.12$ (BPP), $\psi = 1.50$ (BPP + time aggregation), and $\psi = 0.50$ (this paper) is the clearest demonstration of the paper's methodological contribution and currently sits buried.
3. **MPC vs. MPX usage is inconsistent.** The abstract, introduction, and conclusion use "MPC" while the body carefully uses "MPX." Since the distinction matters for the durables discussion (Section 7.2) and for comparability to Table I, please be consistent throughout and state in the abstract that the object is expenditure inclusive of durables.
4. **Section 6.2 / Table III** would benefit from a brief statement of the assumptions under which the Auclert decomposition is exact vs. approximate, so the reader can judge how much to load onto equation (7).
5. **Typos and small errors:** "persistence of less than two years" (p. 7) vs. "no more than two years" elsewhere — standardize. Footnote 3: "increases from to 0.05" (stray "from"). Section 7.1 opening: "Var$(\Delta^N \bar y)$ requires *no* measurement error in income" — strictly, it requires no measurement error, or a known error variance; consider softening. p. 30: "will hold during a banking crisis" appears to be intended as "will *not* hold." p. 57: the sign of the durables bias on the heterogeneous channels (see §7.1 above). Section 5, p. 22: "these households may be more accurately modeled as saving in an illiquid asset... following a rule of thumb (say, 20% of income)" — this is an interesting conjecture but is presented without support; either develop or flag as speculation.
6. **Figure I** would be improved by stating the sample sizes for the two quintile lines and clarifying whether the confidence intervals account for the overlapping-window dependence.
7. **Numbers in the text should match tables.** The abstract says consumption growth decreases by "a 1/4 percentage point"; Section 6.4 says 26 basis points; Table V reports -0.26 (0.03). Fine, but please be consistent about whether the units are percentage points of consumption growth per percentage point of the real rate.

---

## 9. Summary of Principal Recommendations

**Essential:**
1. Quantify the mapping from $\psi$ to the MPC object required by Auclert's decomposition, ideally via simulation from a calibrated model (Section 3.3, Section 6.2).
2. Report sensitivity of $\mathcal{E}_R$ and $\mathcal{E}_P$ to the out-of-sample MPX assumptions in Table IV, especially the financial-sector MPX, and incorporate this uncertainty into the reported standard errors or present a range.
3. Address the mechanical link between imputed expenditure and income more seriously: bound the off-balance-sheet-saving bias, address the correlation between housing transactions and income shocks (sample selection), and report Table V under the no-stockholders and include-negative-expenditure samples.
4. Describe the inference procedure and address clustering/aggregate shocks; reconsider whether the Table V standard errors are credible.
5. Present the intertemporal-substitution comparison as a range over plausible $\sigma$, not only $\sigma = 0.1$.
6. Diagnose the J-test rejection by reporting fitted vs. empirical moments.

**Highly desirable:**
7. A quasi-experimental validation of $\psi$ within the Danish data, if any is feasible.
8. Discuss anticipated income variation as an alternative explanation for high $\psi$.
9. Promote Appendix E to the main text; promote the Danish-institutional external-validity caveat from footnote 37 to the abstract/conclusion.
10. Bound the two-year-persistence bias in terms of its effect on $\mathcal{E}_R$, not just on $\psi$ level.

**Presentation:**
11. Fix Table I and the garbled figure labels; harmonize MPC/MPX usage; fix the typos listed in §8.

---

I want to close by emphasizing that these are the comments of a sympathetic reader. The paper identifies a real problem with a widely used method, fixes it in a sensible way, and brings outstanding data to bear on a question the profession cares about. The empirical patterns in Figures VI–VIII are, if they survive scrutiny, exactly the kind of evidence needed to discipline HANK models. My concerns are about the precision of the claims rather than their direction, and I expect a revision that addresses points 1–6 would make for a considerably stronger paper.