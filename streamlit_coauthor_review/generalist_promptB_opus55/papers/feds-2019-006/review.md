# Referee Report

**Manuscript:** "Robust Inference in First-Price Auctions: Experimental Findings as Identifying Restrictions" (Grundl and Zhu, FEDS 2019-006)

---

## 1. Summary

The paper studies identification in symmetric IPV first-price auctions without committing to a particular model of bidding. It replaces the usual assumption that bidders play the risk-neutral Bayesian Nash equilibrium (RNBNE) with two weak restrictions:

- **Rationality:** each bid is at most the bidder's value.
- **Overbidding:** each bid is at least a benchmark. Two benchmarks are considered:
  - the RNBNE strategy σ_n, motivated by the laboratory "overbidding puzzle"; and
  - the risk-neutral best response to the observed bid distribution (RNBR) ρ_n, motivated by its link to Guerre, Perrigne and Vuong (2000, "GPV").

The main results are as follows.

1. **Pointwise bounds on the valuation quantile function.**
   - The lower bound is the bid quantile.
   - Under RNBNE overbidding, the upper bound is v̄_n, defined by an infinite-dimensional program (eq. 3) or an equivalent one-dimensional program (Prop. 2). It is finite for α<1 but diverges as α→1 (Prop. 1).
   - Under RNBR overbidding, the upper bound is the GPV pseudo-value ṽ_n (Prop. 5).
2. **Bounds on the seller's profit as a function of the reserve price.** These require additional structure on counterfactual bidding (Assumptions 2 and 3). A notable result (Prop. 6) is that, under RNBR overbidding and Assumption 3, GPV's RNBNE counterfactual profit is a sharp upper bound. This makes the GPV reserve price a "max-max" choice.
3. **Tightening with variation in n.** The bounds can be tightened under exogenous participation (EP) or stochastically increasing valuations (SIV), without restricting how behavior changes with n.
4. **Heterogeneous bid functions.** The valuation bounds and the profit lower bounds survive heterogeneity in bid functions across bidders (Prop. 11).
5. **Estimation and evidence.** The paper proposes sieve/LP estimators with a consistency result (Prop. 12), numerical illustrations under CRRA, and an application to the Dyer, Kagel and Levin (1989, "DKL") laboratory data. In those data, the bounds contain the true (uniform) valuation distribution, and the RNBR bounds are much tighter than the RNBNE bounds.

The central conceptual contribution is to use stylized experimental findings directly as identifying restrictions, in the spirit of Haile and Tamer (2003). The most practically useful result is the reinterpretation of GPV estimates as sharp upper bounds under RNBR overbidding.

## 2. Overall Assessment

The question is important. The paper takes seriously a decades-old empirical regularity that structural work on first-price auctions mostly ignores. The approach is natural and the exposition of the main ideas is generally clear. Several results are elegant and useful:

- the characterization in Prop. 2;
- the uniform boundedness of the profit bound despite v̄_n diverging;
- the equivalence in the proof of Prop. 4, where RNBR overbidding under symmetry is equivalent to s′ ≥ (n−1)(t−s)f/F;
- the "GPV as upper bound" interpretation (Props. 5–6);
- robustness of the valuation bounds to heterogeneous strategies.

My main reservations concern four areas:

- **(a)** the empirical basis and external validity of the identifying restrictions, especially RNBR overbidding, which rests on a single dataset in which it is violated by roughly 28% of bids for n=6;
- **(b)** the gap between the "model-free" framing and the substantial structure needed for counterfactual profits (Assumptions 2–3), together with the unproven profit upper bounds under heterogeneity, the case most relevant empirically;
- **(c)** several sharpness claims and the reserve-price conclusions, at least one of which appears inconsistent with the theory as stated;
- **(d)** the absence of inference, which matters because the paper draws policy-like conclusions from estimated bounds.

I believe these are addressable. The paper could make a solid contribution after a substantial revision.

## 3. Major Comments

### 3.1 Empirical support for, and external validity of, the identifying restrictions

**The restrictions are imposed universally but hold only on average in the data.** The identifying restriction is s_{n,i}(t) ≥ σ_n(t) (or ρ_n(t)) for every bidder and every valuation. The paper's own evidence (Section 2) shows this fails for a nontrivial share of bids:

- 8.7% (n=3) and 25.6% (n=6) of bids fall below RNBNE;
- 8.2% and 28.2% fall below RNBR.

Section 6 shows that, in this one dataset, the estimated bounds still contain the truth. But this is not a robustness result. It is unclear how much violation the bounds can tolerate, or why they survived here. A plausible explanation is that violations are concentrated among low-valuation bidders, where the quantile constraints in Prop. 2 bind least for interior α. I would encourage the authors to:

- characterize which violations matter. For example, Prop. 2 shows that only constraints on [α,1] bound v̄_n(α), so violations at low values affect only the low quantiles;
- consider a relaxed restriction, such as overbidding holding for a fraction 1−κ of bidders, or a first-order stochastic dominance version, and show how the bounds widen with κ;
- report the magnitude, not just the frequency, of violations.

**RNBR overbidding rests on one dataset.** The paper ultimately favors RNBR (end of Section 1, Section 6), yet the evidence for it comes from DKL alone. The 91.8%/71.8% figures also depend on a kernel estimate of g_n. The bandwidth, the boundary treatment, and any sampling uncertainty are not reported. The same data are then used to "validate" the bounds, so the validation is not out-of-sample. Applying the RNBR check to other experimental datasets would substantially strengthen the paper, and the paper itself argues this is a new and useful way of looking at experimental data. Kagel and Levin (1993) is already cited.

**RNBR overbidding is a restriction on slopes, so it can fail where bid functions flatten.** Under symmetry, the proof of Prop. 4 shows that RNBR overbidding is equivalent to s′_n(t) ≥ (n−1)(t−s_n(t))f_n(t)/F_n(t). Footnote 12 shows that concave bid functions can violate it at high values. If laboratory bid functions tend to flatten at the top, RNBR may fail exactly in the upper quantiles that drive reserve-price counterfactuals. This deserves explicit discussion.

**Lab-to-field transfer.** The case for transferring the restrictions from the laboratory to the field is argued only briefly (Section 1). The cited field evidence of overbidding is largely model-based estimates of risk aversion. Field bidders are typically experienced firms and face unobserved auction heterogeneity, entry, possible asymmetries, and often procurement formats. Please discuss:

- how the restrictions translate to procurement (low-bid) auctions;
- how the bounds should be applied conditional on unobserved heterogeneity, which is currently mentioned only in footnote 14;
- whether preference-based explanations such as joy of winning or spite are compatible with "rationality" (b ≤ v). The relevant notion of "value" becomes ambiguous when winning itself carries utility.

### 3.2 "Model-free" framing versus the structure needed for counterfactuals

**The abstract and introduction overstate robustness.** They stress that the bounds are "consistent with RNBNE and all models of overbidding." This is accurate for the valuation bounds. The profit upper bounds, however, require Assumption 2 (or the stronger Assumption 3). These assumptions impose:

- a specific ODE structure for counterfactual bid functions;
- monotonicity of λ_n;
- a belief distortion H_n(t) that does not depend on the reserve price;
- in Assumption 2(3), overbidding relative to RNBNE under every reserve price, which has no direct experimental support.

The level-k model is excluded, and it is unclear whether quantal response equilibrium or impulse-balance-type models are covered. The proof of Prop. 3 also implicitly uses the fact that H_n does not depend on r, which should be stated as part of the assumption.

**Claims about model coverage rely on an unpublished companion note.** The statements that "most models" satisfy Assumption 2 or 3, and that Assumption 3 implies RNBR overbidding, are attributed to the companion note (Grundl and Zhu, 2019, mimeo). These results carry significant weight. They should be included, at least in summary form with proofs, in an appendix.

**Profit upper bounds under heterogeneity are only conjectured.** Assumptions 2 and 3 are symmetric-strategy ODEs. Under heterogeneous strategies (Section 3.4), the profit upper bounds are only conjectured, supported by one numerical example (Figure 6). Yet the paper's motivation (Section 2) stresses that the DKL data display substantial heterogeneity. Consequently, the reserve-price conclusions in Section 6, which depend on the upper profit bounds, are not covered by the theory for the application at hand. Either a proof or a clearly stated limitation in the abstract and conclusion is needed.

### 3.3 Sharpness claims

**Prop. 7 (and Prop. 9).** The proof of the lower-bound sharpness in Prop. 7 is a single sentence: "cannot rule out … truthful bidding at least for some n." Under EP, the candidate lower bound max_m b_m(α) must itself be consistent with the constraints for all other m simultaneously:

- under RNBNE overbidding, β_m(·, max_k b_k) ≤ b_m for every m;
- under RNBR overbidding, ṽ_m ≥ max_k b_k.

Neither is automatic. Moreover, the maximizing m can change with α, so attaining the bound pointwise may require different models at different α. Please provide a complete proof, or weaken the claim to validity.

**Testable implications.** Relatedly, under EP the identified set can be empty, for example if min_m ṽ_m(α) < max_m b_m(α) for some α. This is a testable implication of the joint restrictions and deserves explicit discussion, including what the researcher should do if the set is empty. With a single n, the RNBNE-overbidding model is never refutable, since β_n(·,b_n) ≤ b_n always holds. This point is also worth making.

**Joint versus pointwise sharpness.** Sharpness is pointwise in α (and in r). The bounds on derived objects are therefore generally not sharp:

- the profit function, built by plugging in v̄_n;
- the set of potentially optimal reserve prices (Section 4.3), built by comparing π̄(r₁) with π(r₂) across possibly different models.

The reserve-price set is thus an outer set rather than the sharp identified set {r : r maximizes π under some admissible model}. Please clarify this distinction and, if feasible, discuss computing the sharp set.

**Prop. 3 and the case r < c.** The lower-bound argument in Prop. 3 replaces participants with v ≥ r but b < r by non-participants. This is conservative only if their counterfactual payments exceed c, which is guaranteed when r ≥ c. For r < c, excluding them can raise profit, so the bound may be invalid. The upper bound (7) has the analogous issue. A restriction to r ≥ c would resolve this, and it is natural since the optimal reserve is at least c.

### 3.4 The reserve-price conclusions in Section 6

**The claim of an exactly identified reserve price for n=6 appears inconsistent with Prop. 6.** For n=6, the paper states that "all reserve prices above 0 can be ruled out" and that the optimal reserve "can be determined exactly" (Figure 9(b)). Prop. 6 shows that the RNBR upper bound is the RNBNE profit under ṽ_n. Under RNBNE with any continuous valuation distribution and c=0, standard revenue-equivalence arguments give

dπ/dr = −n φ(r) F(r)^{n−1} f(r),

where φ is the virtual valuation. This derivative is strictly positive for small r>0, because φ(r)<0 near 0. Hence π̃_n(r) > π̃_n(0) = π_n(0) for all sufficiently small r>0. The same local argument appears to apply to the EP version, since the gain is of order r^n and the loss from the truncation at ṽ^{EP} is of higher order. So some positive reserve prices cannot be ruled out.

What Figure 9(b) more likely reflects is that, with n=6, the gain from a reserve is tiny and numerically invisible. Even under RNBNE with U[0,30], the revenue gain from the optimal reserve is small. The conclusion should therefore be rephrased: the set of potentially optimal reserves is concentrated near zero, and the gains from any reserve are economically negligible. The general statement that weakening identifying restrictions "does not come at the expense of … less precise policy recommendations" should also be tempered. Please double-check the computation.

**Maxmin is mechanically uninformative without variation in n.** The lower profit bound corresponds to truthful bidding, under which a reserve can only exclude bidders. The maxmin reserve is therefore mechanically r = c unless the lower bound is tightened through variation in n. The decision-theoretic discussion (Sections 4.3 and 6) should acknowledge this. It also suggests a natural extension in the paper's own spirit: use experimental evidence to bound *maximal* overbidding, for example ruling out bids within some margin of value. This would tighten the lower bounds, which are currently attained only in the limit of infinite risk aversion.

### 3.5 Estimation and inference

**Only consistency is established.** Inference is deferred (footnote 19), yet the paper draws substantive conclusions from point estimates of bounds: reserve ranges [0,16.6] and "exactly 0". At minimum, confidence bands for the bounds and for the reserve-price set are needed, or a bootstrap with a clear justification. Several features complicate inference:

- the bounds are sup/inf over functional constraints;
- the EP/SIV bounds are max/min over n, which raises the familiar finite-sample bias of intersection bounds, as in Haile and Tamer (2003) and the subsequent intersection-bounds literature;
- the GPV-based upper bound depends on a kernel density with known boundary problems.

**The consistency proof has gaps.**

- It asserts that q ↦ sup_{q∈Θ_R(b)} q(α) is continuous in b under the sup norm. This is not obvious when constraints bind, and it needs a proof.
- The claim that the supremum over Θ̃ equals that over Θ relies on the construction (14), which uses the population b_n. Please verify the argument for b̂^c_n.
- Consistency of v̄ is only on [0,1−ε], while the profit bounds integrate over the upper tail. A short argument for why the profit bounds are nonetheless consistent would help.

**Data dependence.** The DKL data contain repeated bids by the same subjects across rounds, and contingent bids for n=3 and n=6 at the same valuation. Bids are therefore not i.i.d. within n and are dependent across n. Please describe the panel structure (number of subjects and rounds) and discuss implications for estimation and inference. The contingent-bid design should also be explained, including why the known-n RNBNE σ_n = (n−1)t/n is the relevant benchmark. Note too that EP holds by design here, so the application does not speak to robustness to EP violations.

### 3.6 Heterogeneity result (Prop. 11)

The proof is terse but, as I understand it, correct. It works through a first-order stochastic dominance argument: if every bidder bids in [σ_n(v), v], the pooled bid distribution lies between the distributions of σ_n(V) and V, and monotonicity of σ_n and ρ_n delivers the quantile bounds. Stating this argument explicitly would make the result more transparent.

Under heterogeneity, ρ_n is defined relative to the pooled G_n. This implicitly assumes types are drawn independently and are unknown to rivals, which should be stated. Finally, the statement after Prop. 11 that "Proposition 11 does assume that the bidding strategies have some general form" seems to say the opposite of what is intended. I believe "does not" is meant.

## 4. Minor Comments

1. **Notation.**
   - The lower bounds (underlined v, π) and the true objects are typographically hard to distinguish. In Prop. 3, π_n(r) is written with v_n^{-1}(r), which would require the unknown v_n; the proof indicates b_n is intended.
   - In (10), "∀x ∈ [0,1]" should be "∀t".
   - Prop. 12(2) repeats "π̂̄_n(r) → π̄_n(r)" twice.
2. **Prop. 10** assumes Assumption 2, whereas the corresponding single-n result (Prop. 6) requires Assumption 3. Please reconcile.
3. **Eq. (8) and Lemma 3** use H_n > 1, while Assumption 3 states H_n ≥ 1.
4. **CRRA convention.** The convention ("coefficient approaches 1" gives truthful bidding; coefficient 0.8 in the simulations) should be stated explicitly via the utility function.
5. **Proof of Prop. 4(1)** asserts uniqueness of the solution to the functional fixed-point equation without proof or citation.
   - The text refers to "the second part" when giving a counterexample for the remark preceding Prop. 4.
   - Part (3) uses sₙ′ > σₙ′ on (t₂,t₁] "by the first-order conditions", which needs a line of justification.
6. **Proof of Prop. 3.** The contradiction step is stated in reverse: the argument should be that s(ỹ,r) < s(ỹ,0) implies ∂s(ỹ,r)/∂t ≥ ∂s(ỹ,0)/∂t under monotone λ_n.
7. **Lemma 1.** Its proof cites an unpublished mimeo (Gimenes and Guerre, 2016) for a standard fact: the RNBNE bid at quantile α is the expected maximum of n−1 rival values below q(α). A one-line derivation would suffice. Θ also allows weakly increasing q, while the bid-function construction s = b∘q^{-1} requires strict monotonicity.
8. **Footnote 9.** The limit claim "lim_{r→∞} π̄_n(r) ≤ c + n b_n(1)" is not explained.
9. **Figures.**
   - In Figure 3, the text says both the lower bound and the RNBR upper bound are black.
   - Figures 5 and 9 lack axis labels, and the legends do not distinguish upper from lower bounds.
   - Captions should state which curve is which bound, since colors may not survive printing.
10. **Section 4.2.** "Intuitively, observing that bidders in auctions with n=7 bid more aggressively does allow us to tighten…" should read "does not."
11. **Typos.** Examples include "RBNR", "conincide", "inequalith", "musht", "Valutions", "for in the structural literature", "density subset" (dense), "supreme" (supremum), and "N_2" in footnote 18.
12. **Truth benchmark in Section 6.** It would be informative to plot both the population U[0,30] quantile and the empirical quantile of realized values, since the latter is the relevant finite-sample truth.
13. **Prop. 1(2).** Since the RNBNE upper bound diverges, the RNBNE-based bounds are largely uninformative in the upper tail (Figure 7 reaches 50 against a support of 30). The text could be more candid that the practical value of the approach rests mainly on the RNBR restriction and on variation in n.

## 5. Recommendation

**Major revision.**

The idea is valuable and several results are clean and useful. A revision should:

- provide a broader and more careful empirical foundation for the restrictions, especially RNBR, including robustness to partial violations;
- align the framing with the structure required for counterfactuals, and either prove the profit upper bounds under heterogeneity or clearly delimit the claims;
- repair or qualify the sharpness claims (Props. 7 and 9, the reserve-price set) and the r < c case;
- re-examine the n=6 reserve-price conclusion in light of Prop. 6;
- add at least basic inference.

With these changes, the paper would make a credible case that experimental regularities can serve directly as identifying restrictions in structural auction work.