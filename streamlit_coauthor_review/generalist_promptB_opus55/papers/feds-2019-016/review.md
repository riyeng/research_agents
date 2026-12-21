# Referee Report

**Manuscript:** "The Limits of p-Hacking: a Thought Experiment" (Andrew Y. Chen, FEDS 2019-016)

---

## 1. Summary

The paper asks whether the "factor zoo" (the 300+ cross-sectional return predictors documented in the literature) could be explained entirely by p-hacking. To answer it, the author writes down a model in which:

- every factor has a true mean of zero, so all t-stats are i.i.d. N(0,1) (Eq. 1);
- publication is selective according to a step-function publication probability p(t) (Eq. 2).

The step heights are recovered by exactly-identified method of moments from the histogram of published t-stats (Eqs. 3–5). Two data sources are used: Chen and Zimmermann's (2018) 156 replicated long-short portfolios, and a sample simulated from the parameter estimates in Harvey, Liu, and Zhu (2016), Table 5.

Because roughly 15% of published t-stats exceed 6 and 5–10% exceed 8, the fitted selection function must be extremely steep. It puts a probability of about 10⁻¹⁴ on t ∈ (1,2] and about 0.9998 on t > 8. The implied unconditional probability of publishing a random draw is about 10⁻¹⁴ (Eqs. 7–8).

Section 3.2 converts this into "researcher-years." Even 10,000 economists producing one factor per minute would need about 15 million years to generate the HLZ sample. The paper concludes that "p-hacking alone cannot explain the factor zoo" and that publication bias in this literature is "relatively minor."

The paper is short and clearly written, and the underlying intuition is useful: under a Gaussian null, very large t-stats are essentially impossible to manufacture by repeated independent draws. The reductio is valid for the hypothesis it targets. My main concerns are three:

1. That hypothesis (every published factor is pure N(0,1) noise) is narrower than the positions the paper argues against.
2. The quantitative result is driven almost entirely by the extreme upper tail, under distributional assumptions that are most fragile there.
3. The stated conclusion, that publication bias is "relatively minor," does not follow from the analysis.

There are also several numerical inconsistencies between the text and Table 2.

---

## 2. Importance and Originality

The question of how much of the cross-sectional anomaly literature reflects data mining is important. It has first-order implications for asset pricing theory, for multiple-testing hurdles (HLZ's t > 3 proposal), and for practitioners. A transparent, back-of-the-envelope bound on what pure selection can achieve is a worthwhile contribution, and the Mehra–Prescott-style framing (Section 3.2) is an effective rhetorical device.

The originality is more limited than claimed.

- **The statistical insight is well known.** Under a Gaussian null, a t-stat of 8 has probability on the order of 10⁻¹⁵, so manufacturing it by brute-force search is infeasible. I suspect few participants in this debate would dispute that t-stats of 8 for, say, momentum or value are not pure noise.
- **The step-function selection model has precedents.** It is essentially the selection model long used in the meta-analysis and publication-bias literature (e.g., Hedges-type step selection functions; more recently Andrews and Kasy's identification of publication bias). The paper should acknowledge this lineage.
- **"Unique in its rigorous analysis" overstates the novelty.** The claim (end of Section 1) also sits uneasily with the fact that HLZ themselves estimate an explicit structural model of selection plus a mixture of true and null factors. That model is the one the author uses to simulate the HLZ data.

---

## 3. Major Comments

### 3.1 The hypothesis being refuted is a strawman relative to the cited literature

The paper tests the hypothesis that *all* factors have zero mean (Eq. 1, "all factors are false"). It then concludes in Section 1 that the thought experiment "supports the idea that publication bias in the cross-section of stock returns is relatively minor," contrasting this with HLZ, Chordia–Goyal–Saretto, Hou–Xue–Zhang, and Linnainmaa–Roberts. None of these papers, as far as I understand them, argues that 100% of published factors are pure noise.

- **HLZ.** Their Table 5 model, the very one used to generate the "HLZ data," is a mixture of null and non-null factors with an estimated fraction of true effects.
- **The broader concern.** The debate is mainly about factors with t-stats in the 2–4 range, and about the false discovery rate among marginal factors.

The paper's result is logically consistent with a world in which, say, 50% of published factors are false and all of the false ones have t-stats between 2 and 3. Rejecting "100% null" says almost nothing about whether publication bias is minor or dominant. The conclusion should be reworded to match what is shown. Better still, the analysis should be extended (see 3.5) to bound the *fraction* of factors p-hacking could plausibly account for.

### 3.2 The entire result is a single-tail-bin calculation

Under the normalization Σp̂ᵢ = 1, Eqs. (4)–(6) imply:

- the probability of publishing a random t-stat equals 1/κ, with κ = Σⱼ fⱼ/ΔΦⱼ;
- κ is dominated by the top bin, f₈/[1 − Φ(8)] ≈ 0.10/6×10⁻¹⁶;
- so the headline number is, to a very close approximation, P(Z > 8)/f₈ ≈ 6×10⁻¹⁵.

The histogram fit, the eight estimated probabilities, and Figure 1 add little beyond this one ratio. Equivalently, the existence of even a single published t-stat of about 8 already requires roughly 10¹⁵ draws per published factor under the null.

I would encourage the author to say this explicitly. It is clarifying, not damaging, but it changes how readers should interpret the result. The conclusion is not about the shape of the published distribution. It is about whether the most extreme published t-stats can be generated under a Gaussian null with independent draws. This makes points 3.3–3.4 central, because they concern precisely the region of the distribution on which everything rests.

Relatedly, the claim that "other edges lead to similar results" (Section 2.2) understates the sensitivity. The top bin runs from 8 to ∞, and the normal puts almost all its mass in that bin just above 8. The model therefore cannot match published t-stats of 10–14, which are visible in Figure 1. Finer upper bins would make the implied numbers astronomically larger, not similar. This is in the direction of the paper's conclusion, but it shows that the specific numbers are artifacts of bin choice. The text should report sensitivity honestly.

### 3.3 The N(0,1) null is least credible exactly where it matters

The normality justification in Section 2.1 rests on the CLT for the mean of hundreds of monthly returns and on a single check for B/M portfolios. The CLT delivers approximate normality in the center of the distribution. It gives no guarantee about tail probabilities on the order of 10⁻¹⁵, and that is precisely what the paper needs. Several realistic features would fatten the null distribution of reported t-stats by many orders of magnitude at t ≈ 6–8:

- **Misestimated standard errors.** Many t-stats in the HLZ collection are not simple long-short time-series means. They come from pooled panel regressions, Fama–MacBeth regressions, or other designs where standard errors may ignore cross-sectional or serial correlation. If reported t-stats are distributed N(0, c²) with c > 1, the needed number of draws collapses. A useful exercise is to compute the "break-even" c at which the required search becomes feasible, say 10⁴–10⁶ tests per published factor. I suspect the answer is c on the order of 1.5–2, which is not implausible for some of the methods in the HLZ sample.
- **Heavy tails, volatility clustering, and microcaps.** Equal-weighted quintile portfolios (the CZ replication design) are heavily influenced by microcaps, and these portfolios can display tail behavior that the CLT approximation does not capture at extreme quantiles.
- **Look-ahead and survivorship biases.** These shift the mean of the null distribution rather than its variance.

The paper should report results under a family of fatter-tailed or variance-inflated nulls, for example t with low degrees of freedom, N(0, c²), or a bootstrap or placebo null built from actual return data. The headline should be framed as conditional on these assumptions.

### 3.4 The model excludes forms of data mining that efficiently produce large t-stats

Eq. (1) treats each "trial" as one independent draw from N(0,1), so the only lever for p-hacking is the number of discrete trials. Data mining in practice also involves **in-sample optimization over continuous parameters**, such as:

- composite signals with weights fitted in sample;
- choices of breakpoints, holding periods, and lags;
- interactions between characteristics;
- filters and sample windows.

Optimizing over k free parameters produces a test statistic whose null distribution is closer to √χ²ₖ than to a single standard normal. For moderate k, a t-stat of 6–8 then requires a handful of specifications, not 10¹⁴.

A second omission concerns the null itself. Eq. (1) assumes zero means. Yet a "false" factor in the zoo debate is often one that merely repackages known priced factors such as size, value, or momentum. Such a factor has a genuinely nonzero mean and a large t-stat, but provides no new information. The "spurious" or "redundant" factor critique (relevant to Hou–Xue–Zhang and others) is therefore not captured by a zero-mean null at all.

The paper's defense of independence and low correlation (Section 2.1, average pairwise correlation 0.03, 8% valuation-related, 6% momentum-related) addresses correlation *among published* predictors. It does not address the dependence or optimization structure of the *unpublished search process*, which is what governs the null distribution of the maximum. This distinction should be made, and the scope of "p-hacking" as modeled should be stated clearly in the abstract and introduction.

### 3.5 Suggested extension: what *can* p-hacking explain?

The paper would be much more informative, and more balanced, if it asked a complementary question. Suppose p-hacking accounts only for published t-stats below some threshold T*, for example T* = 3, 4, or 5, and the rest are true. How many tests per published factor would that require, and what share of the zoo would it represent?

Back-of-the-envelope:

- P(Z > 2) ≈ 2.3%, so a t-stat in (2,3] requires on the order of tens of draws. That is entirely plausible.
- Under the paper's Table 1, roughly 25–30% of published t-stats fall in that range.

Plotting the implied search intensity against T* (or against the fraction of factors attributed to p-hacking) would directly bound the false discovery share that is "logistically feasible." That is the policy-relevant quantity. It would also bring the paper into direct contact with HLZ's mixture model and Chen (2018). A natural formal version allows a mixture of null and non-null t-stats. It reports the maximum null fraction consistent with the data, subject to a cap on total tests and on max p(t) ≤ 1.

### 3.6 Identification and normalization of the selection function

The published histogram identifies the pᵢ only up to scale. Footnote 3 states "noting that Σᵢ p̂ᵢ = 1," but this is a normalization the author imposes, not an implication of the model.

- **The normalization is consequential but conservative.** The scale directly determines the "probability of publishing a random t-stat" (Eq. 6) and hence every number in Table 2. Since p₈ ≈ 1 under this normalization, it is approximately equivalent to setting max pᵢ = 1. That makes the computed search intensity a *lower bound*.
- **This works in the paper's favor and should be stated explicitly.** In the current text the reader cannot tell whether the level is identified.

Related presentation points:

- Eq. (5) as printed appears to multiply fⱼ by ΔΦⱼ rather than divide, while footnote 3 divides. Please check the typesetting.
- Eq. (2) sets p(t) = 0 for t < 1, including all negative t. Under the null a researcher can flip the sign of a signal, so selection operates on |t|. This changes results only by a factor of about 2, but the model should be stated in terms of |t| or the point noted.

### 3.7 Data concerns

**CZ replications are not published t-stats.** They are the authors' own replications under a common design: equal-weighted quintile long-short portfolios over a common sample. Their distribution differs from the CZ hand-collected published t-stats in Table 1. For example, 15.4% of replications lie in (1,2], versus 6.4% of hand-collected values.

- The selection model is meant to describe *published* statistics, so the hand-collected series is arguably the right target, despite its smaller N = 77.
- If replications are used, the paper should clarify whether the replication samples include post-publication periods.

**The HLZ data are simulated from a model, not observed.** The paper uses HLZ's Table 5 parameter estimates.

- That model already embeds a mixture of true and null factors and HLZ's own assumptions about truncation, so the "data" partly inherit the structure being tested.
- The paper should report:
  - how many draws were simulated;
  - how truncation was handled;
  - how the simulated histogram compares with whatever summary statistics HLZ report directly.
- The bin (1,2] containing 1.2% is notable, given that HLZ's model, as I understand it, conditions on significance.

**Inference is absent.**

- **For the headline.** Given 3.2, sampling uncertainty in the histogram barely matters for it, since any nonzero mass above 8 suffices.
- **For the bins.** Bootstrap intervals for the p̂ᵢ would still be informative, especially for the sparsely populated bins (e.g., 2.6% of 156 ≈ 4 observations in (6,7]).

### 3.8 Numerical inconsistencies between text and Table 2

Section 3.2 states that it focuses on the HLZ probability (1.23e-14), but several numbers in the text correspond to the CZ probability (6.49e-15):

| Scenario in text | Number in text | Table 2 (HLZ) | Value implied by CZ probability |
|---|---|---|---|
| 10,000 economists, 1 factor per hour, 100 factors | 528 million years | 277,524,922 years | ≈ 528 million |
| 10,000 economists, 10 per second | 15,000 years | 7,709 years | ≈ 14,600 |
| 1 million economists, 10 per second | 145 years | 77 years | ≈ 146 |
| 1 million economists, 40 per second | 19 years | 19 years | (matches HLZ) |

The abstract's 15 million years for 316 factors is consistent with Table 2 (4.6 million × 3.16). The introduction's "100 trillion to 1" ratio corresponds to roughly 81 trillion (HLZ) or 154 trillion (CZ).

None of this changes the qualitative message, but it must be corrected. Ideally, Table 2 should report both datasets side by side.

---

## 4. Do the Results Support the Conclusions?

**Partially.** The analysis supports a narrow claim. Under a Gaussian, independent-draw, zero-mean null, the most extreme published t-stats cannot plausibly arise from selective publication.

It does not support the broader claims in the introduction and conclusion:

- that "publication bias in the cross-section of stock returns is relatively minor";
- that "the stock return data does display cross-sectional variation in expected returns," in the sense of the zoo being largely genuine.

The first requires bounding the null *fraction*, especially among marginal factors (3.5). The second is already implied for a handful of high-t factors but says nothing about the hundreds of factors with t-stats in the 2–4 range. I recommend reframing the contribution as: "p-hacking can explain at most the lower part of the published t-stat distribution; here is how much." That would be both defensible and more useful.

---

## 5. Presentation

- **Organization.** The paper is admirably concise and easy to follow, and Figure 1 is clear.
- **Tone.** The paper repeatedly uses "absurd," "ridiculous," and "infinitesimal," and opens with the Mencken epigraph implying the competing view is "wrong." This reads as more polemical than the analysis warrants, particularly given 3.1. A more measured tone would serve the paper better with readers who hold the opposing view.
- **Table 1.** The "standard normal truncated at 2.0" row does not match the untruncated N(0,1) with e₁ = 1 used in estimation. Please align the comparison row with the model, or explain the difference.
- **Table 2.** The header column "Factors per Year (Millions)" should be labeled more clearly. The table should state which probability (HLZ or CZ) underlies each column.
- **Minor typos.** "compared a t-distribution" → "compared to a"; "the larger the probability" → "the larger probability"; "publically" → "publicly"; "mmillion" in the Chordia et al. reference.

---

## 6. Recommendation

**Major revision.** The core calculation is correct and the intuition is valuable, but the paper currently overstates what it shows. A revised version should:

1. **Reframe the conclusion.** State the target as "100% pure-noise p-hacking" rather than publication bias generally.
2. **Show sensitivity of the null.** Report results under fat-tailed and variance-inflated nulls, including a break-even inflation factor (3.3).
3. **Address excluded mechanisms.** Discuss, or ideally model, in-sample continuous optimization and redundant nonzero-mean factors (3.4).
4. **Bound what p-hacking can explain.** Add the threshold or mixture extension that bounds the share of the zoo p-hacking can feasibly explain (3.5).
5. **Be explicit about the scale normalization** and its conservative direction (3.6).
6. **Clarify the data.** Explain the HLZ simulation and the use of replicated rather than published t-stats (3.7).
7. **Fix the numerical inconsistencies** in Section 3.2 and Table 2 (3.8).

With these changes, the paper could make a crisp, credible contribution as a short note on the logistical limits of data mining in the cross-section.