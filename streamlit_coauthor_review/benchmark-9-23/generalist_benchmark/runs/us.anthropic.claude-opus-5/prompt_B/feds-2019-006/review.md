# Referee Report

**Manuscript:** "Robust Inference in First-Price Auctions: Experimental Findings as Identifying Restrictions" (FEDS 2019-006)

**Recommendation:** Major revision (the paper has a genuinely good idea and several solid results, but the identification analysis is incomplete in important places, the "experimental findings as restrictions" framing is oversold relative to what is delivered, and the empirical/estimation side is underdeveloped — notably the complete absence of inference).

---

## 1. Summary

The paper asks how to conduct structural inference on first-price auctions without committing to a particular behavioral model of the well-documented "overbidding puzzle." Rather than choosing among competing point-identified models (risk aversion, regret, level-*k*, ambiguity aversion), the authors use overbidding itself as the identifying restriction, in the spirit of Haile and Tamer (2003).

Two restrictions are considered. The first (RNBNE overbidding) is that each bidder bids weakly above the risk-neutral symmetric Bayes–Nash equilibrium bid and weakly below her valuation ("rationality," Definitions 1–2). The second (RNBR overbidding) is that each bidder bids weakly above the risk-neutral best response to the observed bid distribution (Definition 3). Under each restriction the authors partially identify the valuation quantile function: the observed bid quantile $b_n(\alpha)$ is a sharp lower bound in both cases; the upper bound under RNBR is exactly the GPV (2000) "inverse bid" estimate $\tilde v_n(\alpha)$ (Proposition 5), while under RNBNE the upper bound $\bar v_n(\alpha)$ solves an infinite-dimensional program (3), shown to be equivalent to a one-dimensional problem (Proposition 2) and to satisfy $\bar v_n(\alpha)<b_n(1)/(1-\alpha)$ with divergence as $\alpha\to1$ (Proposition 1).

The bounds on valuations are then converted into bounds on the seller's profit as a function of a reserve price, under Assumptions 2 and 3, which restrict counterfactual bidding to solve a differential equation nesting most known overbidding models. A notable result (Proposition 6) is that under RNBR overbidding plus Assumption 3 the standard GPV profit function is a *sharp upper bound* on counterfactual profit, so that the GPV-optimal reserve price is a "max-max" reserve price. Section 3.3 shows how exogenous participation (EP) or stochastically increasing valuations (SIV) tighten bounds; Section 3.4 shows most results survive heterogeneous bid functions. Section 2 and Section 6 use Dyer, Kagel, and Levin (1989) contingent-bid data ($n=3,6$; 414 bids each) to document that RNBR overbidding is about as prevalent as RNBNE overbidding (91.8% vs. 91.3% for $n=3$; 71.8% vs. 74.4% for $n=6$) and to verify that the bounds contain the known uniform $[0,30]$ valuation distribution.

---

## 2. Importance and originality of the question

The central question — how to do credible counterfactual policy analysis in first-price auctions given that the workhorse behavioral assumption is contradicted by two decades of laboratory evidence — is important and, in my view, under-studied. The literature's reaction to overbidding has been to proliferate point-identified alternatives; a partial-identification approach that is agnostic across them is a natural and valuable complement. Two contributions strike me as genuinely novel and worth publishing:

1. **The reinterpretation of GPV as a sharp upper bound** (Propositions 5, 6, and the max-max interpretation on p. 17). This is a clean, memorable, and immediately usable result: applied researchers need not change their code, only their interpretation. It is the strongest selling point of the paper and, in my view, is currently undersold relative to the more elaborate RNBNE machinery.
2. **The observation that the direction of overbidding that matters for structural work (relative to RNBR) is not the one the experimental literature has measured** (relative to RNBNE), together with Section 2's demonstration that they diverge conceptually under heterogeneity but coincide empirically in DKL. This is a genuinely useful methodological point about the experiment–structure interface.

The broader framing — "experimental findings as identifying restrictions" — is rhetorically appealing but, as delivered, thin. What is actually imposed is a *behavioral inequality* (bid between RNBNE/RNBR and valuation) that happens to be consistent with lab evidence. This is closer to Haile–Tamer's approach of imposing weak rationality restrictions than to a novel transfer of experimental *quantitative* content. The paper acknowledges kinship with Haile–Tamer (p. 4) but I would ask the authors to be more careful in the abstract and conclusion about what is new: nothing in the identification uses an experimental estimate, only the *sign* of a discrepancy that lab work has documented. A more ambitious and more faithful version of the stated agenda would, e.g., use experimental bounds on the *magnitude* of overbidding (say, a lower bound on the bid/RNBNE ratio estimated in the lab) to tighten field-data bounds. The authors might consider this as an extension, or else soften the framing.

---

## 3. Relationship to the literature

Coverage of the experimental literature (pp. 4–5, footnote 4) and of point-identification results for specific overbidding models is thorough and fair. The positioning relative to Haile and Tamer (2003) and Aradillas-Lopez and Tamer (2008) is apt: the observation that level-*k* rationalizability bounds valuations only from above motivates well why an additional restriction is needed.

Gaps and requests:

- **Gimenes and Guerre (2016)** is used as the essential technical input for Lemma 1 (equation (2)) yet is cited only in passing as "mimeo." Since the entire RNBNE upper-bound construction rests on the quantile-space characterization of the RNBNE bid, the paper should state that result explicitly (as a displayed lemma with its own derivation or a precise reference) rather than delegating it.
- **Grundl and Zhu (2019), "A Note on Overbidding Models," mimeo**, is load-bearing: it is the sole support for the claims that (i) Assumption 3 is sufficient for RNBR overbidding (p. 16), (ii) risk aversion, loser regret, loss aversion, and CEU all satisfy Assumption 3, and (iii) RNBNE and RNBR overbidding "go hand in hand in most models" (p. 3). A referee cannot verify any of this. These results must be either reproduced in an appendix or the companion paper must be made available; as it stands, the key claim that the RNBR restriction is model-relevant is unverifiable. I flag this as a substantive limitation of my evaluation.
- The relationship to the **robust mechanism design / max-min reserve price** literature is mentioned only via Aryal and Kim (2013). Given that the paper's policy payoff is a set of candidate reserve prices, a fuller discussion of decision criteria (minimax regret as well as max-min and max-max) would be appropriate.
- Nothing is said about **misspecification-robust** alternatives such as imposing a *parametric class* of overbidding models and taking the union of identified sets. How do the resulting bounds compare?

---

## 4. Validity of the conceptual argument

The logic of the two key bounds is correct and the proofs I checked are, on the whole, sound. Specific comments:

**(a) The lower bound is "sharp" only in a weak sense.** The claim (p. 9; Proposition 1; Proposition 3) is that $b_n(\alpha)$ is sharp because CRRA bidding approaches truthful bidding as the coefficient $\to 1$. This is a *limiting* argument: truthful bidding is not itself attainable in any of the models (and is not a best response). So $b_n(\cdot)$ is the infimum of the identified set but is not attained. This should be stated precisely; as written, "sharp" is used loosely and in a way that matters for the profit bounds, since $\underline\pi_n(r)$ is derived from a scenario the model class excludes. Relatedly, the practical consequence is severe: *the lower bound on valuations is completely uninformative about the distribution of surplus and about any counterfactual that depends on valuations exceeding bids.* The paper should be explicit that the restrictions deliver informative content essentially only from above.

**(b) The divergence of $\bar v_n(\alpha)$ as $\alpha\to 1$** (Proposition 1(1),(2)) is correct and the intuition given on pp. 10–11 is clear and helpful. But its implications are not confronted. The upper bound on valuations is unbounded near the top of the distribution, which means: no bound on the mean valuation, no bound on total surplus, no bound on efficiency, and (as footnote 9 partly addresses) bounds on profit that are finite only because of the reserve-price structure. I would like to see a frank statement in Section 3.1 that under RNBNE overbidding alone the upper tail is essentially unrestricted, and a discussion of what additional weak restrictions (e.g., bounded support known to the analyst, or a bound on $v_n(1)$) would restore informativeness. This matters because the RNBNE restriction is precisely the one motivated by the experimental literature; the "experimental findings" restriction is the *weaker and less useful* of the two, while the useful one (RNBR) is, by the authors' own admission (p. 7), *not* something the experimental literature has established.

**(c) The relation between the two restrictions is muddled in the framing.** Proposition 4(3) shows RNBR overbidding $\Rightarrow$ RNBNE overbidding under symmetry, so the RNBR restriction is strictly stronger; under heterogeneity neither implies the other (Appendix B counterexample, which I checked and which is correct and instructive). The paper's stated preference for RNBR ("Overall, we favor the RNBR restriction," p. 3) is then a preference for a *stronger, non-experimentally-grounded* assumption that happens to yield tighter bounds and reproduce GPV. That is a defensible position but it cuts against the paper's own title and framing. Please confront this tension directly.

**(d) Assumptions 2 and 3 do a great deal of work and are not adequately justified.** The profit bounds — the paper's policy payoff — rest entirely on these. Assumption 2(2) posits
$$\partial s_n(t,r)/\partial t = (n-1)\lambda_n(t-s_n(t,r))H_n(t)f_n(t)/F_n(t)$$
with $\lambda_n$ positive and weakly increasing and $H_n>0$; Assumption 3 strengthens to $H_n\ge1$, $\lambda_n'\ge1$, $\lambda_n(0)=0$. Several issues:

- The functional form is asserted to be satisfied by "most first-price auction models" but the verification is in the unavailable companion paper. The level-*k* model is explicitly excluded (p. 12), which is awkward given that level-*k* is one of the leading candidate explanations and is cited in the introduction (An 2017, Gillen 2009). So the profit bounds are *not* robust across all models of overbidding, contradicting the abstract's claim that the bounds "are consistent with RNBNE and all models of overbidding." The abstract should be corrected: only the *valuation* bounds have that property.
- Crucially, $\lambda_n$ and $H_n$ are assumed *invariant to $r$*. This is what makes the argument in (5) work (the slope under $r>0$ is bounded by the slope under $r=0$). But a reserve price changes the strategic environment: under regret models, ambiguity, or non-equilibrium beliefs, the mapping from valuations to bids plausibly changes shape when a reserve price truncates the effective distribution of rivals' bids. This is an invariance/exclusion assumption of exactly the kind that partial-identification papers are supposed to scrutinize. Please state it as such and discuss its content and plausibility at length, ideally with at least one worked example of a model in which it fails and the bounds are violated.
- Assumption 3's requirement $\lambda_n'\ge1$ and $H_n\ge1$ is a *normalization-sensitive* condition (why 1? because RNBNE corresponds to $\lambda_n(x)=x$, $H_n=1$). This should be made explicit rather than left for the reader to infer.

**(e) Proposition 11 and heterogeneity.** The claim that the *upper* profit bounds survive heterogeneity is left as a conjecture supported only by the numerical examples of Figure 6. This is a real gap: heterogeneity is the paper's advertised advantage over point-identified alternatives (p. 3, "This is an important advantage"), yet precisely the object needed for policy (the upper profit bound) is not established under heterogeneity. Either prove it (perhaps under the natural condition that each bidder's $\lambda_{n,i},H_{n,i}$ satisfies Assumption 3, in which case a pointwise version of Lemma 3 may suffice), or state the limitation much more prominently.

**(f) Assumption 1(1) and non-monotone strategies.** Footnote 8 asserts, without proof, that bounds remain valid under non-monotone strategies. Given the experimental evidence of considerable bid dispersion, monotonicity of individual strategies is a strong assumption; the footnote's claim should be substantiated. Similarly, $s_n(0)=0$ is imposed; with heterogeneous bidders and observed bids sometimes below RNBNE at low valuations (Figure 1(a)), the behavior near the bottom matters for the lower support normalization $v_n(0)=0$, which is imposed "without loss of generality" (p. 8) but is in fact a substantive assumption when combined with rationality.

---

## 5. Data and measurement

The DKL (1989) data are appropriate for the paper's *validation* exercise: valuations are known (uniform on $[0,30]$), contingent bids are observed for the same valuation at $n=3$ and $n=6$, so EP holds by construction. This is a nice and honest use of experimental data as a testing ground for bounds whose assumptions are known to be violated for some observations.

Limitations to address:

- **Sample size and dependence.** 414 bids per $n$, and these come from repeated rounds by a small number of MBA subjects (the number of subjects is never reported). Bids from the same subject across rounds are clearly dependent; the bid "distribution" being estimated mixes across-subject heterogeneity and within-subject learning/dynamics. The paper's i.i.d. framework does not accommodate this. At minimum, report the number of subjects and rounds, and discuss the implications for the empirical distribution $\hat G_n$.
- **Training rounds are discarded** with no description of the criterion, and Section 2's overbidding percentages are presumably sensitive to this. Please report percentages including early rounds and by round block.
- **The "$n$" in the contingent-bid design is not the same object as $n$ in field applications.** In DKL subjects submit bids contingent on $n$; the SIV/EP machinery is therefore trivially satisfied but the exercise does not test the more difficult scenario (endogenous participation) that motivates Assumption 5.
- **Measurement of $\tilde v_n$ requires $\hat g_n$.** The kernel density estimate is mentioned in Section 5 but no bandwidth, kernel, or boundary-correction details are given, and the GPV inverse is notoriously sensitive to these — especially in the upper tail, which is exactly where the upper bound and hence the reserve-price bound are determined. Figures 7 and 9 are therefore not reproducible. Please report all tuning choices and show sensitivity.

---

## 6. Estimation and inference

This is the weakest part of the manuscript.

- **There is no inference whatsoever.** Proposition 12 establishes almost-sure uniform consistency on $[0,1-\epsilon]$ for $\hat{\bar v}_n$ and pointwise consistency for the profit bounds, and footnote 19 dismisses confidence sets with "In the interest of space, we do not pursue it in this paper," referring to Hsieh, Shi, and Shum (2018). For a paper whose deliverable is an *interval* estimate of a policy parameter, and whose empirical section claims (Section 6, Figure 9(b)) that "all reserve prices above 0 can be ruled out" for $n=6$, this is not acceptable. Every substantive empirical conclusion in Section 6 — the validity of the bounds, the width of the identified sets, the exclusion of positive reserve prices — is a statement about population objects being reported without any measure of sampling uncertainty. With 414 observations and an upper bound driven by a tail density estimate, the sampling error is likely first-order. A referee cannot evaluate whether the bounds "are valid" in the data (Sections 1, 6) when validity is assessed by eyeballing point estimates.

  I would insist on at least: (i) bootstrap or subsampling confidence bands for $\hat b_n$, $\hat{\tilde v}_n$, $\hat{\bar v}_n$, and the profit bounds; (ii) a confidence set for the set of potentially optimal reserve prices. Given the linear-programming structure of (13), the Hsieh–Shi–Shum machinery or the Kaido–Molinari–Stoye/Chernozhukov–Hong–Tamer toolkits should be applicable; alternatively, the RNBR bounds reduce to functionals of GPV objects for which existing distribution theory is available.

- **Rates and the non-standard features are not addressed.** The RNBNE upper bound is the value of a linear program in an infinite-dimensional space, evaluated at an estimated constraint function. Consistency is established but no rate is given, and Proposition 12 explicitly fails at $\alpha=1$ (consistent with the divergence in Proposition 1). Since the reserve-price bounds depend on the behavior of $\bar v_n$ near 1 through $\bar v_n^{-1}(r)$ for large $r$, the exclusion of a neighborhood of 1 from the consistency result is not innocuous. Please discuss.

- **The estimator $\hat{\bar v}_n$ uses the linearly interpolated $\hat b^c_n$** (footnote 18) precisely because the step function admits no continuous rationalizing $q$ near 0. This is a sensible fix but it is an ad hoc regularization whose effect on the bound is not studied. How sensitive is $\hat{\bar v}_n$ to the interpolation scheme, and to $K$ and $J$ in (13)?

- **Proposition 12's proof** (Appendix A.3) relies on continuity of $\sup_{q\in\Theta_R(b_n)}q(\alpha)$ in $b_n$ under the sup norm. This is asserted ("For every $\alpha\in[0,1)$, $\sup_{q\in\Theta_R(b_n)}q(\alpha)$ is continuous in $b_n$ under the sup norm") without proof. Given Proposition 1's demonstration that the bound blows up as $\alpha\to1$, continuity in $b_n$ is not obvious and needs an argument (presumably the one-dimensional reformulation (4) plus a maximum-theorem argument would do it, but it should be written out).

- Assumption 1(2) (strict monotonicity of the GPV inverse) is imposed on the *population* $G_n$ but the estimated inverse need not be monotone; no monotonization is discussed.

---

## 7. Do the results support the conclusions?

Largely yes for the identification propositions, with the caveats above (sharpness of lower bounds; unverifiable companion-paper claims; the conjectural status of heterogeneity results for upper profit bounds). Several stated conclusions overreach:

1. **Abstract:** "These bounds are consistent with RNBNE and all models of overbidding." False for the profit bounds, which require Assumptions 2/3 and explicitly exclude level-*k*. Please restrict the claim.
2. **p. 3, "the estimates obtained under the standard approach … can be reinterpreted as a sharp upper bound of the bidders' valuations and the seller's profit."** The profit statement requires Assumption 3, not just RNBR overbidding. This qualification is missing from the abstract and introduction.
3. **Section 6, "The graphs show that the bounds are valid even though the identifying assumptions are violated for some bidders."** This is one validation exercise, in one dataset, with no standard errors, and with a known uniform valuation distribution well inside the bounds simply because the bounds are wide. It is suggestive, not a demonstration of robustness to violations. Consider a Monte Carlo in which a known fraction $\pi$ of bidders violate overbidding by a known amount, tracing out how large $\pi$ and the violation magnitude can be before the bounds fail to cover. That would be a genuine robustness result and would be far more persuasive than Figure 7.
4. **Section 6/Figure 9(b), "For $n=6$ a reserve price of 0 is optimal."** This is presented as exact determination of the optimal reserve price from weak restrictions ("an instance where weakening the identifying restrictions does not come at the expense of … less precise policy recommendations," p. 36). But with a uniform $[0,30]$ distribution and zero seller value, the theoretically optimal reserve price is $15$, independent of $n$ — so the claim that $r=0$ is optimal for $n=6$ and that all $r>0$ can be *ruled out* appears to be at odds with the truth in this very dataset. Either I am misreading the exercise, or the bounds on the *optimal reserve price* fail here even though the bounds on $\pi_n(\cdot)$ and $v_n(\cdot)$ hold. This needs to be resolved explicitly in the text: what is the true optimal reserve price in DKL, is it inside the reported reserve-price bounds for $n=3$ ($[0,16.6]$, which contains 15) and for $n=6$ (the singleton $\{0\}$, which does not)? If the latter is a failure, it is an important and instructive one and should be reported as such rather than presented as a success. Note also that the analogous issue arises in Figure 5(b), where the authors themselves observe that the GPV reserve price "lies outside the reserve price bounds" under overbidding — the paper treats this as the bounds being informative, but the reader needs to be convinced that it is not the bounds being invalid.

Point 4 is, in my view, the single most important item for revision.

---

## 8. Robustness, alternative explanations, external validity

- **External validity.** The entire motivation is lab evidence with induced values; the target is field auctions. Two concerns are underplayed. First, the lab evidence is for *private* values with known uniform distributions; field settings with unobserved heterogeneity and affiliated or common-value components may generate apparent overbidding for entirely different reasons, and the restriction "bid $\ge$ RNBNE bid computed under IPV" then has no clear behavioral content. Second, the paper's own footnote 14 concedes that EP requires conditioning on all bidder-observed heterogeneity including unobserved heterogeneity — precisely what the field data will not permit. The tightening results in Section 3.3, which do most of the work in making the bounds informative (compare Figure 4(a) with 4(c)), are therefore the most fragile part of the exercise in the intended application. A discussion of bounds under unobserved auction heterogeneity, or at least a candid statement that the informative version of the method requires assumptions that are hard to defend in the field, is needed.
- **Alternative explanation for "overbidding" in the data:** joy of winning / spite / other-regarding preferences imply bids possibly *above* valuations, violating rationality. The paper notes (p. 7) that no bids exceed valuations in DKL, but DKL is one experiment; the literature (including the survey references the authors cite) contains instances of bids above value. What happens to the bounds if rationality fails for a fraction of bidders? Since rationality generates the *lower* bound and hence the lower profit bound, and the lower profit bound determines which reserve prices can be excluded, this is directly consequential.
- **The bounds' informativeness should be quantified.** Right now it is assessed only visually. Report interval widths (e.g., for the mean of $v$ where defined, for quantiles, for $\pi_n(r)$ at a few $r$, for the reserve-price set) in tables, across specifications (RNBNE/RNBR $\times$ no variation/SIV/EP), so readers can judge whether the robustness is worth the loss of precision.

---

## 9. Clarity, organization, presentation

The paper is generally readable and the intuitions offered (notably pp. 10–11 on why $\bar v_n$ diverges, and p. 17 on why RNBNE leaves the most room for bid increases) are genuinely illuminating. Organization is sensible. However there are many presentational problems:

**Figures.**
- Figures 3, 4, 6, 7, 8 have no axis labels in several panels and, critically, **no legends distinguishing upper from lower bounds** — the legend reads only "True / RNBNE / RNBR," so the reader must guess which of the several plotted curves is $\bar v$, $\underline v$, $\tilde v$, $b_n$. In Figure 3(a) the text says the lower bound is "in black" and the RNBR upper bound is also "in black" (p. 25). This is unusable. Please relabel every curve.
- Figure 5 has no axis tick labels or scales at all, yet the text quotes numerical reserve-price ranges ([0.03, 0.29] and [0, 0.23]) read off it.
- Figure 9's horizontal pink line and the stated max-max value of 14.1 cannot be verified from the plot as drawn.

**Tables.** There are none. All quantitative results are conveyed in prose or figures. At minimum, add a table of the overbidding frequencies in Section 2 (by $n$, by round block, by valuation quartile), and a table of estimated bound widths in Section 6.

**Notation and exposition.**
- $\underline v_n$ is introduced on p. 9 in prose ("vn (·) = bn (·) is a valid lower bound") before being formally named; in the manuscript as rendered, the underbar is frequently lost, making sentences like "$v_n(\cdot)\ge b_n(\cdot)$ … Therefore, $v_n(\cdot)=b_n(\cdot)$ is a valid lower bound" read as contradictions. Please check the typesetting of all decorated symbols.
- $\mathcal N$ in Assumptions 4–5 is "a finite set of integers" but is used both as the set of observed auction sizes and in $\max_{m\in\mathcal N: m\le n}$; clarify.
- $H_n(\cdot)$ is a function of $t$ in Assumptions 2–3 and of $\alpha$ in (8); the overloading should be resolved.
- Equation (4): "$\beta_n(t,q_{\alpha,x})\le b_n(t)$" — but $q_{\alpha,x}$ was defined with subscripts in the order $(\alpha,x)$ in one place and $(x,\alpha)$ in the surrounding text ("$\beta_n(\cdot,q_{x,\alpha})$"). Fix.
- Footnote 9's display contains "inequalith"; Assumption 1(2) discussion has "RBNR"; p. 14 "importance of RNBR for in the structural literature"; p. 22 "Unlike in previous sections, Proposition 11 does assume that the bidding strategies have some general form" — I believe this should be "does *not* assume," which reverses the meaning of a substantive sentence. Several other typos throughout. A careful proofread is needed.
- Proposition 8 and 10 both state "In addition, Assumption 2 holds" — but Proposition 10 concerns RNBR overbidding, where the paper's stronger Assumption 3 was used to derive $\tilde\pi_n$. Which is intended?

**Proofs.** Appendix A is terse in places where it should not be (the continuity claim in A.3, discussed above; the "by Lemma 2" step in Proposition 8). Proposition 2's proof introduces $q_{\alpha,\epsilon,\delta}$ in (14) using "$x$" in the third branch where "$\bar v^a_n(\alpha)$" is presumably meant. Several inequalities in that proof (e.g., the chain culminating in "$<0$") would benefit from explicit statements of which term dominates.

---

## 10. Summary of principal requests

1. Resolve the apparent inconsistency in Section 6 between the reported reserve-price bounds and the true optimal reserve price ($r^*=15$) in the DKL environment, especially for $n=6$ (Figure 9(b)). Report the truth in every figure where a policy bound is claimed.
2. Provide inference: confidence bands for the bounds and a confidence set for the optimal-reserve-price set. Report all bandwidth/tuning choices for $\hat g_n$ and sensitivity thereto.
3. Reproduce (in an appendix) the results of Grundl and Zhu (2019) that are needed for Assumptions 2/3 to be interpretable, or restate the paper's claims so as not to depend on unavailable work. Correct the abstract's "all models of overbidding" claim for the profit bounds and note the level-*k* exclusion.
4. Discuss at length the invariance of $\lambda_n$ and $H_n$ to $r$ in Assumptions 2–3, which is the substantive exclusion restriction behind all counterfactual results.
5. Establish or clearly flag as unproved the upper profit bounds under heterogeneous bidding (currently a conjecture supported only by Figure 6).
6. Add a Monte Carlo in which a known fraction of bidders violates the overbidding and/or rationality restrictions, to characterize when coverage fails.
7. Be precise about "sharpness" of lower bounds (limits not attained) and about the uninformativeness of the upper bound in the right tail under RNBNE; discuss which economic objects are therefore not bounded (mean value, total surplus, efficiency).
8. Reconcile the paper's framing ("experimental findings as identifying restrictions") with its own preference for RNBR overbidding, which the experimental literature has not established.
9. Thorough revision of figures (labels, legends, scales), addition of tables, and a careful proofread.

Despite the length of this list, I want to emphasize that the core ideas — the GPV-as-sharp-upper-bound result, the max-max reserve-price interpretation, and the robustness to unobserved heterogeneity in bid functions — are valuable and, once the identification limits are stated accurately and inference is supplied, would make a useful contribution to the structural auction literature.