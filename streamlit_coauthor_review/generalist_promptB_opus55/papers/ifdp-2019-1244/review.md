# Referee Report

**Manuscript:** "The Global Factor in Neutral Policy Rates: Some Implications for Exchange Rates, Monetary Policy, and Policy Coordination" (R. Clarida, IFDP No. 1244, April 2019)

No target journal was specified. I calibrate the report to a field journal in international macroeconomics or monetary economics. I also note where the paper's origin as a policy-conference contribution (BIS Annual Research Conference) bears on what can reasonably be expected.

---

## 1. Summary

The paper asks what follows for exchange rates and international monetary policy when neutral real policy rates (r*) share a global component.

**Section II (pp. 3–6)** reviews the evidence through four figures:
- Holston–Laubach–Williams (HLW, 2017) r* estimates for the US, UK, euro area, and Canada.
- A comparison of US HLW r* with the 1y4y TIPS forward, and of UK r* with the 1y5y linker forward.
- The US r* plotted against a weighted index of the other three, with weights taken from the cointegrating vector the author attributes to HLW. The difference is labeled the "VECM equilibrium error."

**Section III (pp. 7–14)** builds an asymmetric two-country Galí–Monacelli/Clarida (2014) model with three features:
- Log utility and Cobb–Douglas aggregation, so that Cole–Obstfeld balanced trade holds.
- A foreign country that always operates at its flexible-price allocation with a constant price level.
- Home productivity equal to a global factor times a stationary country-specific factor.

Two results follow:
- Home r* equals expected global plus expected country-specific productivity growth.
- The log nominal exchange rate decomposes into the domestic price level, the output gap, and the expected present value of future r* differentials (eq. 3).

Under discretionary optimal policy, the policy rate follows a forward-looking Taylor rule with time-varying r* (eq. 4). Country-specific r* shocks move the exchange rate; global r* shocks do not. The section also reports the paper's empirical headline: the trade-weighted dollar has a 0.70 correlation with the HLW VECM error lagged 12 quarters (Figs. 5–6).

**Section IV (pp. 14–21)**, presented as the main contribution, uses the symmetric CGG (2002) model with σ > 1 and b = ½. It shows three things:
- An analogous exchange-rate decomposition (eq. 10).
- That each country's r* depends on both countries' productivity and output gaps even when productivity is independent across countries (eqs. 11–13, 16–18).
- That Nash policy is again a domestic Taylor-type rule, while the cooperative rule must respond to foreign inflation (second eq. 16).

The author argues informally that binding cooperation would carry communication and credibility costs. Coordination, defined as sharing information on unobservable r* and its drivers, could yield "substantial" gains.

**Overall assessment.** The paper is clearly motivated, policy relevant, and written by an author with deep command of this model class. It makes some useful expositional points:
- The exchange-rate decomposition gives an intuitive way to think about r* shocks.
- The distinction between *cooperation* and *coordination* is helpful for policy audiences.
- Showing that a global factor in r* can arise endogenously from spillovers is useful.

As a research contribution, however, the paper falls short in three respects:
- The theoretical results are largely restatements of known CGG (2002) and Clarida (2014) results.
- The decomposition is less general and less structural than the text suggests.
- The empirical regularity highlighted in the abstract rests on a single correlation between two highly persistent series, with an ex post chosen lag and no inference. The lead–lag pattern is not what the model predicts.

The claims about the costs of cooperation and the gains from coordination are asserted rather than demonstrated. I recommend a major revision; detailed comments follow.

---

## 2. Importance and originality

The question is important. The post-GFC decline in r* and its apparent co-movement across advanced economies is one of the central facts of recent macroeconomics. How it maps into exchange rates and the case for international policy cooperation is of first-order interest to central banks.

The originality claims need sharpening.

**(a) Novelty of the decomposition.** The introduction (p. 3) calls the exchange-rate decomposition "novel." In Section III, however, it follows in a few lines from three ingredients:
- e_t = s_t + p_t,
- s_t = a_t + x_t,
- and a_t = −E_t Σ Δa_{t+i}.

Given Clarida (2014), CGG (2002), and Clarida–Waldman (2008), the author should state precisely what is new relative to those papers and to the NBER WP 23562 version. A parallel question applies to Galí's (2017) mimeo on forward guidance and exchange rates, which appears in the reference list but is not discussed in the text.

**(b) Novelty of Section IV.** Section IV is described as "the main contribution" (p. 3), but most of its content is drawn from CGG (2002), as the text acknowledges ("see CGG (2002); Clarida (2014) for all derivations," p. 17). The genuinely new elements appear to be two:
- The observation that spillovers generate a common r* component even with independent productivity.
- The verbal argument on cooperation versus coordination.

The paper should foreground and develop these rather than re-derive known results.

**(c) The empirical regularity.** This is the most original element, but it is the least developed (see Section 5 below).

---

## 3. Relationship to the literature

**Exchange rates and interest-rate differentials.** The paper does not engage with the empirical literature relating exchange-rate levels to expected paths of interest-rate differentials. The work of Engel (e.g., his 2016 *AER* paper on exchange rates, interest rates, and the risk premium) is a natural benchmark. It documents that the level relationship implied by UIP-based present-value decompositions faces significant empirical puzzles. Any claim that the dollar "reflects" expected r* differentials should be positioned against that evidence and against the Meese–Rogoff tradition.

**Alternative drivers of the global r* factor.** The literature on global safe-asset demand, demographics, and savings gluts is mentioned only in passing in the conclusion (p. 21). The paper's mechanism, mean-reverting relative productivity, is one of several candidates. Readers need to know whether the exchange-rate implications survive under the others (see Section 4b below).

**Spillovers, the ZLB, and the global financial cycle.** The spillover and cooperation literature could be engaged more fully. Cook and Devereux (2013), on burden-sharing in a world liquidity trap, is in the reference list but never cited in the text. It bears directly on whether global r* shocks "require no exchange rate adjustment." The literature on dominant-currency pricing and the global financial cycle is also relevant to whether a Taylor-rule Nash equilibrium is a good approximation of the world in which the dollar is priced.

**Reference-list problems.** Several entries are not cited in the text: Cook–Devereux, Ferrari–Kearns–Schrimpf, Galí (2008, 2017), Kydland–Prescott, Woodford (2010), and Obstfeld–Rogoff (1997). Conversely, some in-text citations do not match the list:
- "Obstfeld and Rogoff (2002)" in the text versus 2000 in the list.
- "Hamilton et al. (2015)" versus 2016.
- "Rachel and Smith (2015)" versus "Lukasz, R. and T. Smith."
- "Krugman Obstfeld Melitz (9th edition)" versus a 2011 entry.
- "Rappoport and Rechlin" versus Reichlin.
- Two "Taylor (1993)" entries that are not disambiguated.

---

## 4. Theoretical and conceptual argument

### (a) The decomposition is an accounting restatement, not a causal channel

In Section III the r* differential equals E_t Δa_{t+1}. Under stationarity, the present value of future differentials equals −a_t. Equation (3) is therefore just e_t = p_t + x_t + a_t rewritten.

The economic content is that high current relative productivity implies a weak terms of trade (to clear the market for the extra home goods) *and* low future r* (because productivity is expected to mean-revert). The r* path and the exchange rate are joint consequences of the same state variable; neither causes the other.

This is acknowledged implicitly in point 5 (p. 13: "E_t Σ r*_{H,t} = a_t," which should presumably carry a minus sign). However, the abstract and introduction phrase the result as if expected r* declines *cause* depreciation. I would ask the author to make this explicit. This matters for the policy reading: it is not the case that a central bank lowering its r* estimate should expect depreciation.

### (b) Generality: "holds in any equilibrium regardless of how the rest of the model is closed" (p. 10)

This claim refers only to the monetary-policy closure. The mapping from r* differentials to the terms of trade depends on two features of the shock structure:
- productivity is the only real shock;
- σ = 1, so r* = E_t Δȳ_{t+1}.

Suppose instead r* moves because of preference or discount-factor shocks, or because of safe-asset demand, which the conclusion lists as important. Then r* differentials no longer map one-for-one into relative productivity. The sign of the exchange-rate response to an expected r* decline could change. Since the empirical motivation is the post-GFC decline in r*, which most of the cited literature does not attribute primarily to mean-reverting relative productivity, this restriction is consequential.

I suggest the author add a second r* driver, such as a discount-factor shock, and show what survives.

### (c) Asymmetric setup in Section III

The foreign country is assumed to operate always at flexible-price output with a constant price level. This is described as "without loss of generality" (p. 7), but it is not. It removes foreign cost-push shocks and foreign policy choice, and it makes the "no gains from cooperation" result (point 2, p. 12) close to tautological, since foreign policy is fixed. Please either justify the WLOG claim or present the symmetric σ = 1 case. The latter would also make Section III a proper special case of Section IV, which the paper asserts on p. 17.

### (d) Global shocks and the ZLB

The proposition that global r* shocks "require no exchange rate adjustment because passing through r* shocks to policy rates 'does all the work'" (abstract; point 6, p. 13) holds by construction. Two features deliver it:
- the global factor enters both countries' output multiplicatively with unit loading;
- both central banks pass it through fully.

Two extensions seem essential given the paper's motivation.
- **Heterogeneous loadings.** The HLW cointegrating weights used in Fig. 4 (if not unity) suggest countries load differently on the common factor. With heterogeneous loadings, global shocks move relative r* and therefore the exchange rate.
- **The effective lower bound.** If one central bank is constrained by the ELB, which was the relevant situation for much of the sample shown, it cannot pass through a global r* decline. The exchange rate must then adjust, with "currency war" overtones that point 7 (p. 13) dismisses.

At minimum, these caveats belong in the main text. Ideally the ELB case would be worked out.

### (e) Definition of r* in Section IV

In eqs. (7)–(8), home r* is defined as the rate that clears the home goods market at flexible-price output *conditional on actual foreign output*. Hence it depends on E_t Δx^F_{t+1}, which is an endogenous outcome of foreign cost-push shocks and foreign policy.

The headline result of Section IV is that "even if there is no global component to productivity there will … be a global component to the neutral real interest rate" (p. 19). This partly reflects that definitional choice rather than a deep general-equilibrium property. Two clarifications would help:
- Discuss how this r* relates to the global flexible-price ("first-best") natural rate, under which both countries are at potential.
- Show which part of the cross-country dependence survives under that alternative definition.

This bears directly on the empirical comparison with HLW, whose r* is a trend concept rather than a conditional short-run rate.

### (f) Optimal policy algebra and parameters

Please make the following explicit:
- Whether α and λ in Section IV are the composite, openness-adjusted parameters from CGG (2002), and how they depend on σ. The statement that "πt = (1−βρ + λ²/α)⁻¹ut" carries over unchanged (p. 19) should be justified.
- Why the cooperative rule is described as "time inconsistent" (p. 20) when both Nash and cooperative equilibria are computed under discretion.
- The numerical example. The coefficients in eqs. (16)–(18) cannot be verified from the version I received, partly because of rendering problems. Please supply the full derivation, perhaps in an appendix, and check that the relative-output expression in (17) is consistent with (16).

### (g) Unit root and stationarity assumptions

Section III states that the global factor a^F "may itself possess a unit root" (p. 8). The conclusion says "we have assumed that productivity levels in each are stationary" and that results "go through … if home and foreign productivity are cointegrated" (p. 21). These statements should be reconciled. The cointegration claim should be demonstrated, since the present-value term must converge.

### (h) The cooperation/coordination argument

The cost of cooperation that the author emphasizes is that rules reacting to foreign inflation would erode credibility and complicate communication. It is plausible and well articulated (pp. 15–16), but it is not modeled.

The claimed gains from coordination, through information sharing about unobserved r* drivers (p. 20), are likewise asserted. Yet the abstract states that these gains "could be substantial."

A tractable extension would substantiate this. Each central bank could observe a noisy signal of its own productivity growth. One could then compare welfare with and without signal pooling under the Nash rules, and benchmark this against the (modest) gains from cooperation. Without such a step, the abstract's quantitative language should be softened.

---

## 5. Data, measurement, and empirical evidence

The empirical claim is featured in the abstract: a 0.7 correlation between the trade-weighted dollar and the 12-quarter lag of the HLW equilibrium error. I have serious reservations about it.

**(a) Persistence and spurious correlation.** Both the dollar index and the HLW r* estimates are highly persistent; HLW treat r* as nonstationary. A simple level correlation between two such series is uninformative without inference that accounts for persistence. Please report:
- the sample period and frequency;
- unit-root and stationarity properties;
- HAC or bootstrap confidence intervals, or a test robust to near-unit-root regressors;
- results in first or long differences.

**(b) Lag selection.** The 12-quarter lag appears to be chosen ex post. Please report the full cross-correlogram at leads and lags, with confidence bands, and correct for searching over lags.

**(c) Inconsistency with the model.** In the model the exchange rate is a forward-looking asset price that jumps on news about future r* differentials. The model therefore predicts a *contemporaneous* relationship between e_t and the *expected present value* of r* differentials. It does not predict that lagged r* differentials lead the exchange rate by three years.

A 12-quarter lead would imply predictable exchange-rate movements, which is hard to reconcile with the model. Candidate explanations include:
- filtering artefacts;
- reverse causality (dollar movements affecting US output and hence HLW's estimated trend growth g);
- common low-frequency drivers.

The author should discuss these explicitly rather than present the lead as support for eq. (3).

**(d) Vintage, and one-sided versus two-sided estimates.** Please state whether the HLW series are one-sided (filtered) or two-sided (smoothed) estimates, and which vintage is used. Fig. 1 refers to "as of July 2016"; the vintage of the series in Figs. 4–6 is not stated. Smoothed estimates incorporate future data and can mechanically induce lead–lag patterns. If smoothed estimates are used, the "lead" may reflect look-ahead information. Real-time, one-sided estimates would be the appropriate test.

**(e) Mapping theory to data.** Equation (3) concerns the nominal exchange rate *net of the price level and output gap*, against the present value of r* differentials. The empirical exercise departs from this in four ways:
- It uses the raw nominal dollar index, rather than the real exchange rate or the nominal rate net of relative prices.
- It omits the business-cycle term.
- It uses the current r* differential rather than its expected present value. Under persistent r* these differ, and a forecasting model for r* is needed.
- It uses a trend r* concept (HLW), whereas the model's r* is a short-run flexible-price rate. The conclusion acknowledges this point (p. 22).

There is a further mismatch on weights. The VECM error weights the UK, euro area, and Canada by cointegrating coefficients. The trade-weighted dollar puts large weight on currencies outside this set, such as the Chinese renminbi, Mexican peso, and Japanese yen. A natural fix is a bilateral analysis (USD/EUR, USD/GBP, USD/CAD), each against the corresponding bilateral HLW r* differential. Also specify which dollar index is used (broad or major currencies).

**(f) Sign conventions.** In the model, e is the home-currency price of foreign currency, so a higher e is a depreciation. The trade-weighted dollar index rises when the dollar appreciates. A positive correlation is therefore consistent with the model only if the equilibrium error is defined as US minus foreign r*. Please state this explicitly, along with the sign of eq. (3). The rendered equation appears to require a minus sign on the present-value term, consistent with point 5.

**(g) The cointegrating vector.** The VECM coefficients are attributed to HLW (2017). Please report them, together with the cointegration test statistics and the estimation sample. State whether they are close to one, since this matters for point 4(d) above.

**(h) Figures 2–3.** The comparisons of HLW r* with market forwards are informal. They also use different horizons (1y4y for the US, 1y5y for the UK) without explanation. Market forwards embed term and liquidity premia, which in the TIPS and linker markets are known to be time-varying. Correlations, sample periods, and some discussion of premia would help; otherwise the "noteworthy alignment" is in the eye of the beholder.

**(i) Figure presentation.** The figures lack date axes, sample periods, and source notes. Fig. 4 is titled "Equilibrium Error" but plots the two component series rather than the error. The error itself appears, on a different scale, only in Figs. 5–6.

---

## 6. Do the results support the conclusions?

**Theoretical claims.** The decomposition and the Taylor-rule representation of optimal policy are supported within the model. Their interpretation is overstated, as are their generality and the role of r* as a driver rather than a correlate.

**The claim that global r* shocks need no exchange-rate adjustment.** This holds only under symmetric loadings and unconstrained policy in both countries. These conditions arguably failed for much of the period motivating the paper.

**The claim that a global r* component arises even with independent productivity.** This is supported, conditional on the definition of r* in Section IV.

**The claim that the empirical evidence supports the model.** The correlation evidence is not yet persuasive, and its lead–lag structure sits uneasily with the forward-looking model.

**The claims that cooperation is costly and coordination gains "could be substantial."** These are conjectures, not results. The abstract and conclusion should present them as such or the paper should add analysis supporting them.

---

## 7. Robustness, alternative explanations, external validity

1. **Additional r* drivers.** Add discount-factor or safe-asset-demand shocks and show whether eq. (3) and its sign survive.
2. **Pricing.** Consider local-currency or dominant-currency pricing, acknowledged on p. 21 as a limitation. Under dollar pricing, the exchange-rate response to relative r* shocks and the case for cooperation change materially, which is relevant to the US-dollar application.
3. **Preferences and trade.** Relax the Cole–Obstfeld conditions (b ≠ ½ with σ ≠ 1, or non-unit trade elasticities). Doing so introduces current-account dynamics and wealth effects, which bear directly on point 4 (p. 13, "not beggar-thy-neighbor").
4. **Commitment versus discretion.** The unit root in the nominal exchange rate is attributed to discretion (p. 14). Under commitment, or with price-level targeting, the price level and hence the nominal exchange rate would be stationary. A brief discussion would clarify which results depend on discretion.
5. **Emerging markets.** The introduction refers to applicability "even including a number of emerging economies" (p. 15), but no analysis covers economies with capital-flow sensitivity or fear of floating.

---

## 8. Clarity and presentation

The prose is generally clear and the policy intuition is well conveyed. Several presentational issues should be addressed:

- **Equations.** Many equations are illegible in the circulated version, notably (2)–(5) and (6)–(18). This may be a conversion problem, but readers cannot verify key results. Please supply clean typesetting and an appendix with derivations.
- **Numbering.** Equation (16) is used twice: for the numerical flexible-price solution (p. 19) and for the cooperative rule (p. 20). The reference to "inputs to equation (16)" on p. 21 is therefore ambiguous. The system in (4) and the bad-news-good-news expression in (5) appear to be the same equation.
- **Notation.** Notation changes mid-paper: r*_{H} appears in point 5, summation indices switch between i = 0 and i = 1, and the subscript in Fig. 4 reads "HW_r*_US." The sign of the present-value term in (3) should be made unambiguous.
- **Typos.** Examples include "country specific stocks" (p. 7), "normalize the non-supply of labor" (p. 7), "Philipps," "Cobb-Douglass," "Equilibiurm," "spill overs," "absence policy cooperation," "as policy coordination" (p. 16), and "Rappoport and Rechlin" (p. 22).
- **Structure.** The abstract and introduction promise more than Sections III–IV deliver, especially "substantial" coordination gains and the "novel" decomposition. Rebalancing the paper would help: a shorter review of known results, a fuller treatment of the new elements, and an empirical section with proper inference.

---

## 9. Recommendation and priorities

**Recommendation: major revision.**

The most important requested changes, in order:

1. **Empirics.** Recast the empirical evidence with:
   - real-time HLW vintages;
   - bilateral exchange rates matched to bilateral r* differentials;
   - the model-consistent present-value object and controls;
   - inference robust to persistence;
   - a full cross-correlogram, plus a reconciliation of the 12-quarter lead with the forward-looking model.
2. **Interpretation of eq. (3).** Clarify that it is an equilibrium restatement driven by relative productivity. Show whether it survives non-productivity r* shocks.
3. **Model assumptions.** Replace the asymmetric Section III setup, or justify its "WLOG" claim. Address heterogeneous loadings on the global factor and the ELB in the "global shocks need no exchange-rate adjustment" proposition.
4. **Section IV r*.** Discuss the definitional basis of r* in Section IV and the role of foreign output gaps.
5. **Coordination gains.** Substantiate them, for instance with a simple signal-extraction extension that quantifies the value of information pooling, or temper the language in the abstract and conclusion.
6. **Presentation.** Provide legible equations, an appendix with derivations, corrected numbering, and a cleaned reference list.

With these changes, the paper could make a useful contribution that bridges the policy discussion of global r* with open-economy New Keynesian theory and exchange-rate evidence.