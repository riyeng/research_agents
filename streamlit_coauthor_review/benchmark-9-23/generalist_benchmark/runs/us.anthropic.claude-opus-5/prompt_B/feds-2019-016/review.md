# Referee Report

**Manuscript:** "The Limits of p-Hacking: a Thought Experiment" (FEDS 2019-016)
**Author:** Andrew Y. Chen

---

## 1. Summary of the Paper

The paper asks whether pure p-hacking (selective publication of noise) can account for the ~300 cross-sectional return "factors" documented in the finance literature. The author specifies a deliberately extreme null model: all factor t-statistics are i.i.d. standard normal (i.e., all true expected-return spreads are zero), and publication occurs with probability $p(t_i)$, modeled as an 8-step staircase over the bins $[1,2), [2,3), \dots, [8,\infty)$. The step probabilities are recovered by exactly matching the observed histogram of published t-stats (Equations (3)–(5)), using (i) the 156 replicated long–short portfolios of Chen and Zimmermann (2018) and (ii) simulated draws from the fitted model of Harvey, Liu, and Zhu (2016, Table 5, row 1).

Because the model is exactly identified, it fits by construction (Figure 1). The paper's substantive point is the *implication*: to reproduce the observed fat right tail (≈15% of published t-stats exceed 6.0, versus ≈$10^{-5}$% under a truncated standard normal — Table 1), the fitted publication probabilities must span roughly $10^{-14}$ (bin 1–2) to $\approx 1$ (bin >8). Integrating $p(t)$ against the standard normal density yields an unconditional publication probability of $6.5\times10^{-15}$ (CZ) or $1.2\times10^{-14}$ (HLZ) — Equations (7)–(8). Table 2 then translates this into the "thought experiment": 10,000 economists producing one factor per hour would need ~278 million years to publish 100 factors; even 1 million economists generating 40 factors per second each would need 19 years. The author concludes that pure p-hacking is not a viable explanation of the factor zoo, and reads this as supportive of the view that publication bias in this literature is modest.

---

## 2. Overall Assessment

This is a short, clever, and readable note built on a genuinely useful observation: the *shape* of the published t-stat distribution — in particular, its extremely fat right tail relative to any thin-tailed null — imposes a hard quantitative discipline on how much of the zoo selection can plausibly explain. The Mehra–Prescott framing is apt and the writing is engaging.

However, as it currently stands, the paper's headline argument rests on a knife-edge modeling choice that the paper does not adequately defend, and the strong conclusions ("disproving the theory by contradiction," p. 2) are not supported by the evidence presented. Specifically:

1. The "absurd" conclusion is driven almost entirely by the assumption that *unconditional* t-stats are exactly $N(0,1)$ — i.e., that the *only* source of dispersion in noise t-stats is sampling error with unit variance. Essentially any realistic departure (overlapping/correlated strategies, heteroskedasticity across strategies, fat-tailed returns, in-sample variance underestimation, dependence on sample length and portfolio construction, or *mixtures* over research designs) fattens the null's tail by orders of magnitude and can collapse the $10^{14}$ number dramatically. The paper's defense of $N(0,1)$ (Section 2.1) addresses cross-predictor correlation but not the far more important issue of the *scale* and *tail thickness* of the null.
2. The paper is set up as a refutation of a strawman. No paper in the cited literature (Harvey–Liu–Zhu, Chordia–Goyal–Saretto, Hou–Xue–Zhang, Linnainmaa–Roberts) claims that *100%* of factors are pure noise. HLZ explicitly estimate a mixture with a nontrivial fraction of true signals. Refuting the 100% version therefore does not, as the paper claims (p. 2), "support the idea that publication bias in the cross-section of stock returns is relatively minor."
3. There is no formal statistical inference anywhere: the model is exactly identified, no standard errors are reported, and the key $10^{14}$ magnitude has no uncertainty band despite being estimated from bin frequencies with as few as 4 observations (e.g., 2.6% of 156 ≈ 4 portfolios in the 6–7 bin).

I think there is a publishable and useful paper here, but it requires a substantially more careful and more honest treatment of the null distribution, a reframing away from "disproof," and some quantification of uncertainty and sensitivity. Below I develop these points.

---

## 3. Importance and Originality

**Strengths.** The question — how much of the cross-sectional predictability literature is an artifact of selection — is first-order for empirical asset pricing and has attracted enormous attention. The specific angle here (using the *shape* of the published distribution to bound the required amount of search) is, to my knowledge, original within this literature and is a genuinely illuminating way to think about the problem. It is the kind of simple back-of-envelope discipline that is often more persuasive than elaborate estimation.

**Concerns.** The contribution is narrow in two senses. First, as noted, the target hypothesis (all factors are noise) is not actually held by the papers cited as opponents, so the "who is right" framing oversells. Second, the analysis is essentially a single calculation with one free modeling choice; the paper would be much stronger if it delivered a *bound* — e.g., "under the most generous plausible null, at most X% of the zoo can be p-hacked noise" — rather than a rhetorical reductio.

---

## 4. Relation to the Literature

The relevant papers are cited, and the framing in the Introduction (pp. 1–2) is accurate as far as it goes. Several gaps:

- **Mischaracterization of the opposing view.** On p. 2 the author lists HLZ, Chordia et al., Hou et al., and Linnainmaa–Roberts as papers that "argue that publication bias is dominant." HLZ's own estimated model — which the author *uses* to generate one of his two datasets — includes a mixture with true non-zero means. Indeed, the fact that the author must simulate from HLZ's *fitted mixture* to obtain target moments, and then interpret those moments through a *pure-noise* lens, is close to a logical inconsistency: the HLZ moments were generated by a model in which many factors are true. This deserves explicit discussion. At minimum, the author should note that HLZ's own estimates imply a large fraction of true factors, and that the paper is therefore not in conflict with HLZ's model, only with a caricature of it.
- **The multiple-testing/selection literature outside finance.** The paper's $p(t)$ staircase is a standard "publication selection" / weight-function model (Hedges-type selection models; and in economics the Andrews–Kasy (2019) selective-publication estimator, which is essentially the same object). The paper would be strengthened by connecting to that literature, which has also emphasized that the fitted selection function is only identified relative to an assumed null/latent distribution — precisely the vulnerability here.
- **Missing complementary evidence.** The most persuasive evidence against "all noise" is out-of-sample: McLean–Pontiff (2016) and Chen–Zimmermann (2018) show substantial post-publication and post-sample returns. These are cited, but the paper does not integrate them. A reader may reasonably conclude that the out-of-sample evidence is far more informative than the $10^{14}$ calculation, which would reduce the marginal contribution of this note.

---

## 5. The Conceptual/Theoretical Argument

### 5.1 The null distribution is doing all the work

This is my central concern. The result hinges on $\Phi(6)\approx 10^{-9}$. But the object $t_i \sim N(0,1)$ is not a harmless normalization; it embeds two distinct claims:

(a) The *population* mean return is zero for every strategy considered (the null itself).
(b) The *sampling* distribution of the t-stat is exactly standard normal for every strategy.

Claim (b) is the problem. In practice the set of candidate strategies is heterogeneous along dimensions that inflate the cross-sectional dispersion of noise t-stats:

- **Sample length and overlap.** Strategies are tested over different (often long, often overlapping) samples. If a researcher runs the same noise strategy on 1926–2016 and a colleague runs it on 1963–2016, the t-stats are highly correlated; the effective number of independent draws is much smaller than the nominal number, but, more importantly, the cross-sectional distribution of *reported* t-stats is a mixture across designs.
- **Mis-specified standard errors.** The cross-sectional literature is replete with overlapping returns, persistent characteristics, in-sample-estimated betas/factor loadings, and (in the pre-Newey-West era) i.i.d. standard errors. Any systematic downward bias in reported standard errors scales up t-stats multiplicatively. A scale factor of even 1.5 turns $t=6$ into $t=4$ under the null, and $\Phi(-4)/\Phi(-6) \approx 3\times 10^{4}$ — a four-order-of-magnitude reduction in the "years to publish."
- **Heterogeneity in the variance of reported t-stats across research designs.** More generally, if the null is $t_i \sim N(0,\sigma^2)$ with $\sigma$ itself random across studies (a scale mixture), the resulting distribution has much fatter tails. With, say, $\sigma \sim$ some distribution with support up to 2, tail probabilities at 6 rise by many orders of magnitude.
- **Non-normal returns.** The CLT defense (p. 3) is reasonable for a single well-behaved long–short quintile portfolio with 300+ monthly observations, but many "factors" in the HLZ list are not of this form, and some involve highly skewed or heavy-tailed returns, small-cap microcaps, or event-time samples.

The paper devotes two paragraphs (p. 3) to defending *independence* and one to defending *normality*. But independence is largely irrelevant to the calculation — Equation (3) depends only on the marginal distribution, and the "years to publish" number in Table 2 depends only on the marginal too (independence matters only for how one interprets "number of independent tests"). Meanwhile the *scale/tail* of the marginal, which is decisive, is defended only by the CLT appeal and a single reference to a B/M-sorted portfolio in Chen–Zimmermann (2018).

**Recommendation.** The author should (i) explicitly derive how the "years to publish" figure scales with the assumed null, and (ii) present a sensitivity table. A natural exercise: replace (1) with $t_i \sim N(0,\sigma^2)$ and report the implied unconditional publication probability and "years to publish" for $\sigma \in \{1, 1.25, 1.5, 2, 3\}$; and/or use a t-distribution with low degrees of freedom, or a scale mixture. I suspect the reader will discover that the conclusion is highly non-robust, and that a much more careful statement is needed — something like: "pure p-hacking requires either an implausible amount of search *or* a null distribution with far more dispersion than sampling error in a well-specified test can generate; the latter possibility is itself informative because it says the zoo is driven by specification error rather than multiple testing."

That would be a *more* interesting paper, not a weaker one.

### 5.2 The "thought experiment" arithmetic conflates two things

Equation (6) and Table 2 count *draws of t-stats* as the unit of search. But the $\hat p_i$ are identified only up to the normalization $\sum_i \hat p_i = 1$ (footnote 3). That is, the *level* of $p(t)$ — and hence the implied number of unpublished tests — is not identified by the histogram alone; only the *ratios* $p_i/p_j$ are. The paper imposes $\max_i p_i \approx 1$ implicitly through $\sum \hat p_i = 1$, which is an arbitrary scale choice. As written, the normalization $\sum_i \hat p_i = 1$ is peculiar: it forces the eight probabilities to sum to one even though they are probabilities of *different, non-exclusive* events (publishing conditional on being in bin $i$), and there is no reason they should sum to anything in particular. The natural normalization is $p_8 = 1$ (the largest t-stats are always published), which is close to what the estimates deliver, but this should be stated as an explicit identifying assumption, and the sensitivity of the "years to publish" to it should be shown. If instead $p_8 = 0.1$ — plausible, since even huge t-stats sometimes fail to be published for reasons unrelated to statistics — every number in Table 2 rises by a factor of 10, which *strengthens* the paper; conversely, the whole exercise makes clear that the bound is about *relative* selection intensity, and the level is assumption-driven.

Please state the normalization and its role explicitly. Currently footnote 3 buries a substantive identifying restriction.

### 5.3 The model of research production is too mechanical

Table 2 treats p-hacking as i.i.d. draws from a fixed noise distribution — "10,000 economists generate 1 factor every minute." But real p-hacking is *not* i.i.d. search over independent strategies; it is (i) sequential and adaptive within a strategy (choosing samples, weighting schemes, breakpoints, control variables, winsorization rules, subperiods), and (ii) heavily correlated across researchers. Adaptive within-strategy search over $M$ specifications yields a *maximum* t-stat whose distribution has a much fatter tail than a single draw, and the effective inflation grows roughly like $\sqrt{2\log M}$ in the tail — so a researcher exploring 1,000 specifications of one idea routinely generates $t\approx 3.3$ under the null *without* any of the astronomical search implied by Table 2. The paper's framework cannot capture this because $p(t)$ and the null are separate and search is a Poisson arrival of independent draws.

The author should discuss this. It does not overturn the paper's point (specification search still struggles to produce $t=8$ routinely), but it substantially weakens the rhetorical force of "15 million years." A version of the argument that is robust to adaptive search would be considerably more convincing.

### 5.4 The conclusion drawn is stronger than the argument supports

Two overreaches:

- p. 2: "disproving the theory by contradiction." A calibration that yields implausible magnitudes under one maintained auxiliary assumption is not a proof by contradiction. Please soften.
- p. 2: the result "supports the idea that publication bias ... is relatively minor." This does not follow. Rejecting "100% noise" is fully consistent with, say, 40% of published factors being false discoveries — which most people would call substantial publication bias. Logically, the paper bounds the *share* of the zoo attributable to pure selection only if it is extended to a mixture model. The obvious extension is: let a fraction $\pi_0$ of factors be null and $1-\pi_0$ have true means drawn from some distribution, and ask how large $\pi_0$ can be before the implied search becomes absurd. That calculation would deliver a real quantitative contribution and would connect directly to HLZ, to Chen (2018), and to Andrews–Kasy-type estimators. I would consider this close to essential for publication in a good journal.

---

## 6. Data and Measurement

**Strengths.** Using two datasets is good practice, and the Chen–Zimmermann replications are publicly available, which is commendable for replicability.

**Concerns.**

1. **The HLZ "data" are simulated from HLZ's fitted model, not the actual t-stats.** This is acknowledged (p. 5) but understated. The HLZ model is a mixture with true effects; simulating from it and then interpreting the output as if all effects were null is internally awkward (see §4). Moreover, the HLZ model was fitted to t-stats that were themselves *published*, so the simulated draws inherit HLZ's own assumptions about the selection process. At minimum, the author should report results from the *actual* HLZ reported t-stats where available (many are listed in HLZ's appendix tables), or acknowledge clearly that this "dataset" is a model output, not data.
2. **Small cell counts.** In the CZ replications, the bins 6–7 and 7–8 contain 2.6% and 4.5% of 156 observations, i.e., roughly 4 and 7 portfolios. The $>8$ bin contains 16. The entire result is driven by these ~20 observations, whose sampling variability is large and whose t-stats are most likely to reflect idiosyncrasies of construction (extreme microcap tilts, very long samples, etc.). The paper should (a) report cell counts as counts, not only percentages, in Table 1, and (b) show what happens if the top-bin portfolios are excluded or winsorized.
3. **Selection of the CZ sample.** The 156 replications are of *published* predictors that Chen–Zimmermann could replicate. Replicability is itself correlated with true signal strength; unreplicable published predictors (which the pure-p-hacking theory would predict to be numerous) are excluded. This is a form of survivorship that biases the tail *upward*, which biases the paper's conclusion in its favored direction. Please discuss.
4. **Definitional heterogeneity.** HLZ's 316 "factors" include time-series factors and variables that "broadly explain return patterns" (p. 5), whose t-stats are not comparable to long–short portfolio t-stats and may be computed from very different sample lengths and specifications. Pooling them into one histogram and treating them as draws from a common $N(0,1)$ is hard to defend. This is a concrete instance of the mixture-scale problem in §5.1.
5. **Equal-weighted quintile portfolios.** The CZ replications are equal-weighted, which mechanically inflates t-stats relative to value-weighting via microcap exposure. If value-weighted t-stats have a thinner right tail, the required selection would be less extreme. Reporting the value-weighted analogue would be a valuable robustness check and speaks to whether the fat tail is an economic phenomenon or an artifact of portfolio construction.

---

## 7. Empirical Strategy, Identification, Inference

- **No inference.** The paper reports point estimates of eight probabilities and a single unconditional publication probability with no uncertainty. Given the tiny cell counts in the right tail (§6.2), the sampling variability of $\hat p_1$ — and hence of Equation (6) — is enormous. A simple parametric bootstrap over multinomial cell counts would produce a confidence interval for "years to publish." I expect that interval is wide over many orders of magnitude; the paper's rhetorical strategy ("it takes 15 million years") survives only if the *lower* end remains implausible. That needs to be shown, not asserted.
- **Exact identification is acknowledged but not addressed.** The author correctly notes (p. 5) that exact identification precludes goodness-of-fit testing, and that the model is instead disciplined by the thought experiment. Fine — but then it is misleading to present Figure 1 as showing that "the model fits either dataset very well" (Abstract; p. 1) and to write "The p-hacking story is powerful: The model fits either dataset very well." That fit is vacuous by construction, and the paper says so on p. 6 ("very good by construction"). The Abstract and Introduction should not advertise a fit that carries zero information.
- **Bin choice.** The claim that "other edges lead to similar results" (p. 5) should be substantiated with at least one alternative reported in a table or footnote. Because the exercise is tail-driven, the choice to have a single open-ended $>8$ bin matters: within that bin, the model assigns the whole mass at probability $\approx 1$, and the implied $\int p(t)\phi(t)dt$ depends on where the mass actually sits. Finer bins above 8 (e.g., 8–10, 10–12, >12) should be reported, since the CZ data contain t-stats out to at least 14 (Figure 1 axis).
- **Table 2 arithmetic.** Please state the formula used so readers can verify. Also, rows 1–2 of Table 2 appear to state "277,524,922 years" and "4,625,415 years," while the Abstract and Introduction quote "15 million years" for 316 factors; the reader must reverse-engineer which row and which factor count generate the headline number. Make the mapping explicit. Relatedly, the text says "1 factor every minute" (Abstract, p. 1–2) which corresponds to 60 per economist-hour, i.e., row 2 (4.6 million years for 100 factors), and 316 factors would be ~14.6 million years — this is consistent, but it should be stated in the table caption rather than left to inference.
- **Units in Table 2.** The column header "Factors per Year (Millions)" appears to be misplaced relative to the numbers shown (e.g., 10,000 economists × 1 factor/hour × 2,920 hours = 29.2 million factors/year, so "29" in millions is right, but the header placement in the transcribed table is confusing). Please clean up.

---

## 8. Do the Results Support the Conclusions?

Partially. The narrow claim — "a model in which *all* published t-stats are $N(0,1)$ noise, selected by a monotone $p(t)$, requires an implausible number of unpublished tests" — is supported *conditional on* the $N(0,1)$ assumption and the normalization. The broader claims in the Abstract and Conclusion ("p-hacking alone cannot explain the factor zoo"; publication bias is "relatively minor"; "the stock return data does display cross-sectional variation in expected returns") go beyond what is demonstrated:

- "p-hacking alone cannot explain the zoo" is defensible if and only if the null is correctly scaled. Show robustness.
- "publication bias is relatively minor" requires the mixture extension (§5.4).
- "the stock return data does display cross-sectional variation in expected returns" (p. 9) is a strong economic claim that cannot be established by a calibration of a selection model on published t-stats alone; the out-of-sample evidence in McLean–Pontiff and Chen–Zimmermann is what supports it.

---

## 9. Robustness, Alternative Explanations, External Validity

Alternative explanations for a fat right tail in published t-stats that the paper should consider and, where possible, rule out:

1. **Specification search / p-hacking with mis-specified standard errors** (i.e., the effective null has $\sigma>1$) — the most important one (§5.1).
2. **Adaptive, within-idea search** rather than i.i.d. draws (§5.3).
3. **Reporting of the *best* of several related t-stats within a paper** — the recorded t-stat is a maximum over a handful of correlated specifications, which shifts the distribution right without requiring astronomical search.
4. **Heterogeneous sample lengths.** A true but modest effect observed over 90 years produces a much larger t-stat than the same effect over 30 years; conversely, noise strategies on very long samples still have $\sigma=1$, but the *mixture* across horizons with different effect sizes matters for the mixture version of the model.
5. **True effects.** The paper's own conclusion. But note that this is not an "alternative explanation" to be ruled out — it is the maintained alternative, and the paper should quantify how much true signal is needed.

External validity: the exercise is specific to cross-sectional equity factors and to the two datasets used; the logic generalizes, but the numbers do not. That is fine if stated.

---

## 10. Clarity, Organization, Presentation

The paper is clearly written, admirably brief, and the Mencken epigraph and Mehra–Prescott analogy are effective. Specific suggestions:

- The Abstract overstates ("disproving the theory," "p-hacking alone cannot explain"). Calibrate to what is shown.
- Section 2.1's defense of the null should be reorganized to lead with the *scale/tail* issue (which matters) rather than independence (which does not, for the main calculation). As noted, the text asserts independence twice in Section 2.1 (the paragraph beginning "Some readers may object" and again at the end: "Equation (1) also assumes that performance is uncorrelated across predictors"). Consolidate.
- Table 1: add raw counts alongside percentages; add a row for a $N(0,\sigma^2)$ or $t_\nu$ null for comparison; clarify that the "standard normal truncated at 2.0" row's first cell is "-" by construction.
- Table 2: state the formula; clarify column headers and units; flag which row corresponds to the Abstract's headline; consider reporting "years to publish 316 factors" to match the Abstract.
- Figure 1: label the two panels (a)/(b); the right-axis log scale spanning $10^{-16}$ to $10^0$ is the paper's key visual and deserves a sentence in the caption explaining that the level is normalization-dependent.
- Reference list needs cleaning: Harvey and Liu (2013) appears in the bibliography but I do not see it cited in the text; several entries are working papers without venue or year detail; "mmillion" typo in Chordia, Goyal, and Saretto; Stambaugh–Yuan is listed as 2016 in text but the RFS volume information reads 30.4 (2016) — please verify.
- Minor: "compared a t-distribution" (p. 2) → "compared to"; footnote 3's derivation should be displayed in the text given its substantive role.
- Consistency: the Abstract says "300 factors" and "15 million years"; the Introduction says 316 factors and 15 million years; Table 2 is denominated in 100 factors. Harmonize.

---

## 11. Recommendation

**Major revision.** The core idea is worth publishing, but in its current form the paper's conclusions are not robust to the single assumption that matters most, and the rhetorical framing (disproof of a hypothesis no one holds) undersells what could be a genuinely quantitative contribution.

### Priority list for revision

1. **Sensitivity of the headline number to the null.** Present a table of implied publication probability and "years to publish" for $t_i \sim N(0,\sigma^2)$, $\sigma \in \{1,1.25,1.5,2,3\}$, and for a $t_\nu$ or scale-mixture null. State clearly which nulls do and do not rescue the pure-p-hacking story, and argue on economic/econometric grounds which are plausible.
2. **Move from reductio to a bound.** Extend to a mixture: fraction $\pi_0$ null, remainder with true effects; solve for the largest $\pi_0$ consistent with a "reasonable" amount of search (e.g., $10^4$ tests per published factor). Report that number. This converts a rhetorical point into a quantitative one and makes the comparison to HLZ, Chen (2018), and Chen–Zimmermann direct.
3. **Make the normalization explicit** ($\sum_i \hat p_i = 1$ vs. $p_{\max}=1$) and show how Table 2 depends on it.
4. **Add inference.** Bootstrap the multinomial cell counts; report a confidence band for Equation (6) and for the years-to-publish figures.
5. **Data:** use actual HLZ t-stats rather than simulated draws from HLZ's fitted model (or clearly reframe); report counts and finer tail bins; report a value-weighted version of the CZ replications; discuss replication-based survivorship.
6. **Discuss adaptive specification search** as a mechanism outside the i.i.d.-draw framework, and its implications for the plausibility of the Table 2 magnitudes.
7. **Tone down** the Abstract, Introduction (p. 2), and Conclusion; in particular, drop "disproving the theory by contradiction" and the inference that publication bias is "relatively minor" unless (2) is implemented.

I would be glad to look at a revised version.