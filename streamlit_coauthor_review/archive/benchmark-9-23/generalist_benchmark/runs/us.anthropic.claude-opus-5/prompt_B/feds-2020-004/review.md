# Referee Report

**Manuscript:** "Confidence, financial literacy and investment in risky assets: Evidence from the Survey of Consumer Finances" (FEDS 2020-004)

**Recommendation:** Major revision (as a working paper / for submission to a field journal such as *Journal of Economic Psychology*, *Journal of Economic Behavior & Organization*, or a consumer-finance outlet). The paper is not, in its current form, competitive at a general-interest or top finance journal, primarily because the contribution is descriptive and the identification limitations are acknowledged but not mitigated.

---

## 1. Summary of the paper

The paper asks whether (i) objective financial literacy, (ii) confidence in one's own financial knowledge, and (iii) confidence in the future performance of the U.S. economy are associated with household participation in, and portfolio shares of, equity and bond holdings.

The authors use the 2016 wave of the Survey of Consumer Finances (N = 6,248), the first SCF wave to include the three standard "Big Three" literacy questions (Lusardi–Mitchell) plus a 0–10 self-assessment of personal-finance knowledge and a question on expected five-year performance of the U.S. economy. Two margins are modeled: (a) a linear probability model for ownership of equity (broadly defined, including retirement accounts and 529s) and of bonds/debt securities; and (b) OLS and RIF-based unconditional quantile regressions (Firpo, Fortin and Lemieux, 2009) for the share of total financial assets in each category, conditional on ownership. All estimates use SCF multiple imputation (Rubin's rules) and 999 replicate-weight bootstraps.

Main findings: objective literacy is positively and robustly associated with participation in both equity (≈6 pp per correct answer, Table 2a) and bonds (≈1.4 pp, Table 2b); self-confidence adds a small but statistically significant increment for equity participation (≈0.5 pp per scale point) but not bonds; confidence in the economy is weakly positive for equity participation and *negative* for bond participation but positive for the conditional bond share. On the intensive margin, conditional-mean relationships largely vanish (Tables 3a/3b), but UQRs reveal a hump: literacy raises the 25th–50th percentiles of the equity share and *lowers* the 90th percentile (Table 4a), which the authors interpret as "mean-reverting" allocation behavior.

---

## 2. Importance and originality

**Strengths.** The empirical exercise is worth doing. The 2016 SCF is a genuinely valuable and underexploited source for this question: unlike the DNB Household Survey, the Chinese surveys, or web panels used in the prior literature, the SCF pairs literacy and self-assessed-knowledge items with a *high-quality, fully imputed, comprehensive* balance sheet and a self-reported risk-tolerance measure. Being able to condition on risk tolerance, net non-financial wealth, business ownership, and inheritance receipt simultaneously is a real advantage over most of the cited papers. The claim to be the first to use the SCF literacy module for portfolio choice appears plausible.

**Weaknesses.** The originality is essentially "new data, known question." The paper documents conditional correlations that are, with the exception of the UQR pattern, closely consistent with van Rooij–Lusardi–Alessie (2011), Xia et al. (2014), Allgood–Walstad (2016), and Bannier–Schwarz (2018). The three novel elements advertised in the introduction are each somewhat thin:

- *Confidence in the economy* is a new control, but its conceptual link to portfolio choice is weak (the authors concede on p. 6 that it is "secondary" to the participation decision), the measure is a three-point ordinal variable, and the results are internally inconsistent (negative for bond participation, positive for the bond share). It is hard to know what to make of this.
- *The U.S. institutional argument* ("individual decision-making might be even more important in the US context," p. 3) is asserted rather than exploited. Nothing in the design leverages U.S.-specific institutions.
- *The intensive-margin/UQR analysis* is the most distinctive piece, but it rests on a fragile foundation (see §5 below), particularly for bonds where N = 769.

I would encourage the authors to be more modest and more precise about the marginal contribution in the introduction, and to reorganize the paper around what is genuinely new: the extensive-vs-intensive margin contrast and the distributional heterogeneity.

---

## 3. Relationship to the literature

The literature review (§2) is competent and the hypotheses are clearly stated, but it is a list of findings rather than a conceptual framework, despite the section title.

Specific concerns:

1. **No model, and the "conceptual framework" does not generate the tested predictions.** §4 asserts that the empirical strategy is "motivated by standard theories of household portfolios (see Guiso et al., 2002)," but there is no statement of what a participation-cost or information-cost model predicts about *confidence* as distinct from *literacy*. This matters: the central novel claim is that confidence matters "on top of" measured skill. Absent a framework, one cannot distinguish among at least four interpretations: (a) self-assessed knowledge proxies for *unmeasured* financial competence (the three literacy questions are extremely coarse), (b) self-assessed knowledge captures perceived, not actual, participation costs, (c) confidence reflects experience with markets (reverse causality: owning stocks teaches you about finance and makes you feel knowledgeable), or (d) confidence proxies for optimism/trust. Interpretation (a) and (c) are, in my view, at least as plausible as the paper's preferred behavioral reading, and (c) is essentially unaddressed.

2. **Overconfidence is invoked but not really measured.** Figure 2 labels the lower-right region "overconfident," and §5.3 constructs a 2×2 above/below-median classification. But the standard critique applies: the difference between a 0–10 self-rating and a 0–3 quiz score is not a measure of overconfidence; it is a measure of the residual from a regression of one noisy variable on another noisier variable with an arbitrary normalization. The discretized version in Table E.1a inherits this problem and adds threshold arbitrariness. Notably, in Table E.1a column (2), the "over-confident" dummy is *insignificant* (0.008, s.e. 0.012) while both "sound-confident" and "under-confident" are large and positive (0.071 and 0.062) — i.e., the estimated pattern is driven by *measured literacy*, not by any confidence gap, and the labeling is misleading. The text's claim (p. 15) that "discretized measures of confidence matter on top of the actual measured literacy" is not supported by that table. Please reconsider or drop this exercise.

3. **Missing relevant literature.** Trust (Guiso, Sapienza, Zingales 2008) is cited but not measured; given the confidence-in-the-economy variable, this deserves more engagement. The literature on stock-market *expectations* in the SCF-adjacent surveys (e.g., subjective return expectations and participation) is not discussed, nor is the literature on the endogeneity of literacy to portfolio participation. Also relevant and absent: work on measurement error in literacy indices and its consequences for coefficient comparisons.

---

## 4. Data and measurement

**Strengths.** Appropriate use of SCF multiple imputation and replicate weights (Appendix D); the choice of net *non-financial* (real-estate) wealth as a control to avoid mechanical simultaneity with the financial-asset outcome (footnote 6) is sensible and well explained; the IHS transformation is justified; Appendix A/B documentation of variables and question wordings is helpful.

**Concerns.**

1. **The "bonds" category is heterogeneous and the outcome is very rare.** Appendix A lumps together U.S. savings bonds, corporate bonds, municipal bonds, mortgage-backed securities, negotiable CDs, T-bills, and zero-coupon bonds. Savings bonds are a near-riskless, small-balance, often gift-related holding; MBS and corporate bonds are quite different animals. Yet the paper repeatedly describes bonds as "risky assets" and "sophisticated financial instruments." With only 10% ownership and a conditional mean share of 9% (Table 1), and with savings bonds likely the modal holding, the bond results may be driven almost entirely by savings-bond ownership. Two requests: (i) report the composition of the bond category (share of bond-holders holding each instrument, and value shares), and (ii) re-estimate excluding savings bonds. This is essential for interpreting the bond findings, including the puzzling positive coefficient on "presence of children under 18" (Table 2b, 0.032***), which smells strongly of savings bonds given as gifts to children.

2. **The equity measure conflates active and passive exposure.** Equity includes IRA/Keogh and thrift-type retirement accounts invested in stocks and 529s. For many households, equity exposure inside a DC plan reflects employer default options, auto-enrollment, and target-date defaults, not a deliberate portfolio choice. This is a first-order issue for the *interpretation* of literacy and confidence effects, and it may explain why the intensive-margin results are weak: the conditional share is heavily determined by plan menus and defaults. Please (i) report separately the extensive- and intensive-margin results for *direct* stockholding, for stock mutual funds held outside retirement accounts, and for retirement-account equity; and (ii) discuss how defaults could bias the literacy/confidence coefficients (plausibly downward for participation among the low-literate who are auto-enrolled, which would *strengthen* your literacy result — worth saying).

3. **Summary statistics inconsistencies.** The abstract/text (p. 3) states mean confidence of 7.35 while Table 1 reports 7.27; the text says "around 78%" answer the interest and inflation questions correctly while Table 1 gives 0.77 and 0.78; the text says "only about 50%… can correctly answer all three" but Table 1 reports only the mean score (2.18) — please add the share with 3/3. These are small but should be fixed.

4. **Respondent vs. household.** The literacy, confidence, and risk items are asked of the SCF respondent, while outcomes are at the PEU level. Footnote 3 explains the choice, and it is defensible, but the mismatch is substantive for couples: the portfolio may reflect the *other* partner's literacy. At minimum, report whether results differ for single-person PEUs, where respondent and decision-maker coincide. The confidence question wording explicitly includes "(and your husband/wife/partner)," which makes it a *joint* self-assessment while the literacy quiz is individual — an asymmetry that should be flagged.

5. **Risk tolerance.** "Above-average risk tolerance" (21% of the sample) is a coarse binarization of the four-category SCF question. Given that risk aversion is the key confound for the confidence measure, please use the full four-category variable (or all dummies) rather than a single binary indicator. Also note that the SCF risk question is framed around financial investments, so it may partly *absorb* the true effect of confidence — worth discussing.

6. **Sample.** N = 6,248 appears to be the number of unique PEUs; with five implicates the estimation dataset has 31,240 rows. Please state clearly how the replicate-weight bootstrap interacts with the imputation replicates and confirm that the degrees of freedom/variance formula in Appendix D is what is implemented (the formula given, $V = W + (6/5)B$, corresponds to $m=5$; it is correct, but the paper should note it is the $m=5$ special case of $W+(1+1/m)B$).

---

## 5. Empirical strategy, identification, and inference

**Identification.** The authors are commendably candid in §5.4 that they cannot address endogeneity and that results are "conditional correlations or predictive effects." I appreciate the honesty. However, candor does not fully substitute for effort, and the writing elsewhere is not consistent with this caveat. The abstract and text repeatedly use causal language: "confidence in own financial skills *additionally increases* the probability of holding risky assets" (abstract); "both financial literacy and confidence in own financial knowledge positively *affect* the extensive-margin decision" (p. 3); "the *impact* of confidence in the economy" (p. 13); "Financial literacy therefore *dampens* risk appetite" (p. 17); "financial literacy has a positive and significant *effect* on the 25th percentile" (p. 17). Please make the language uniformly associational, or do more to defend a causal reading.

Substantively, the reverse-causality problem is severe and specific here: households who own stocks learn about diversification and inflation (the quiz content) and rate themselves as more knowledgeable. Two things would help even without instruments:
- Use a *pre-determined* proxy such as parental education (which the authors say they rejected as an instrument, footnote 11) as a *control* rather than an instrument, and show how the literacy/confidence coefficients move. If they are stable, that is informative.
- Consider whether the SCF has any plausibly exogenous variation (e.g., state-level high-school financial-education mandates matched to birth cohort and state of residence, if available in the internal data). If not available, say so explicitly.
- At minimum, present a bounding or sensitivity analysis (e.g., Oster-style coefficient-stability bounds) to give the reader a sense of how much selection on unobservables would be needed to overturn the confidence result, which is economically small (0.005 per scale point; a two-standard-deviation increase in confidence, ~4.4 points, raises equity participation by ~2 pp against a base of 52%).

**Specification.**
1. **The "seven specifications" in Tables 2–3 are nearly uninformative and consume enormous space.** Columns (1)–(7) cycle the three regressors in and out; the coefficients are essentially identical across columns (e.g., literacy is 0.060/0.059/0.060/0.059 in Table 2a), which is unsurprising given the low correlation between literacy and confidence ($\rho=0.173$). Collapse these to one or two columns and use the freed space for the substantively important robustness checks requested above.

2. **Functional form of the key regressors.** Literacy enters as a linear count 0–3 and confidence as a linear 0–10 scale. Both should be entered as sets of dummies to check linearity, especially since Figures 3–6 suggest non-monotonicities at the low end of the confidence scale.

3. **Conditional-on-participation intensive margin: selection.** Tables 3 and 4 condition on ownership, so they are subject to selection on precisely the variables of interest. Since literacy and confidence *shift participation*, the conditional-share estimates are not interpretable as allocation effects. A Heckman-type or, better, a unconditional analysis (e.g., modeling the share unconditionally, with zeros, or reporting marginal effects from a two-part/fractional model) is needed. At a minimum, please report the unconditional share regressions alongside the conditional ones and discuss how selection could generate the observed pattern of "strong extensive margin, null intensive margin." As it stands, the paper's headline contrast ("relationships break down on the intensive margin") may be an artifact of selection.

4. **The RIF/UQR interpretation is incorrect as written.** UQR gives the effect of a marginal shift in the distribution of $X$ on the *unconditional* quantile of $Y$ — it does *not* identify effects "for households generally holding riskier assets" or "within the comparably risk-tolerant households" (pp. 13, 17). Those statements describe *conditional* quantile regression at best, and even then only under rank-invariance assumptions. The sentence "for those with comparably risky portfolios, higher financial literacy and confidence is associated with mean-reverting allocation behavior" (p. 13) is not supported by the estimator used. Either re-interpret Table 4 correctly (a small increase in average literacy in the population compresses the upper tail of the equity-share distribution), or switch to conditional quantile regression if the intended object is a within-group statement. This is the most important technical correction I would require.

5. **Multiple testing and the credibility of the UQR results.** Table 4a reports 5 quantiles × 3 focal regressors = 15 tests; Table 4b another 15. The one "striking" result — the sign flip on literacy at p90 (−0.027, s.e. 0.011) — is significant at 5% but not after any correction for multiplicity, and the paper builds a substantive interpretation ("financial literacy dampens risk appetite") on it. Table 4b, with N = 769, has standard errors at p90 that are enormous (e.g., literacy 0.022 with s.e. 0.042; confidence-in-economy 0.057 with s.e. 0.044), so the "confidence in the economy matters for bonds" conclusion rests on p50 and p75 only. I would ask the authors to (i) plot the RIF coefficients with confidence bands across a fine grid of quantiles (this is standard and far more persuasive than five point estimates), (ii) report joint tests of equality of coefficients across quantiles, and (iii) tone down the discussion accordingly.

6. **Inference details.** Please state exactly how bootstrap replicate weights are combined with multiple imputation (Rubin's rules across implicates of bootstrap-based variances, or bootstrap of the MI point estimate?). Also note that the LPM with a 10% base rate (bonds) can produce many out-of-range fitted values; the Probit robustness check is mentioned (footnote 7) but "available upon request" is not acceptable — please include it in an appendix.

7. **Internal inconsistency to resolve.** Confidence in the economy is *negative* for bond participation (−0.008**, Table 2b) yet *positive* for the conditional bond share (+0.022**, Table 3b) and for p50/p75 (Table 4b). The paper never confronts this. If the sign flip is real it needs an explanation; if it is a composition/selection artifact, that supports my concern in point 3.

8. **Conclusion statements not supported by the tables.** Three examples: (i) the conclusion (p. 17) states "the share of total financial assets held in risky assets *still rises with financial literacy* but no longer with confidence," but Table 3a shows the literacy coefficient on the equity share is 0.007 with s.e. 0.007–0.008 — insignificant; (ii) the conclusion says literacy has "a negative effect on the 75th," but Table 4a shows the negative coefficient at p90 (p75 is 0.013, s.e. 0.010, insignificant); (iii) the conclusion states "the effects are likely decreasing somewhat over the distribution of net wealth," but no heterogeneity-by-net-wealth analysis appears anywhere in the paper, and the abstract's claim that relevance "varies considerably with the distribution of wealth as well as across several socio-economic dimensions such as age, education and race" is not substantiated by any reported table (Table 4 is a distribution of the *outcome share*, not of wealth; no age/education/race interactions are reported except gender). These are not minor wording issues — the abstract and conclusion promise analyses the paper does not contain. They must be either added or removed.

---

## 6. Do the results support the conclusions?

Partially. The extensive-margin literacy result is robust across specifications and economically meaningful (6 pp per correct answer; a 0-to-3 move corresponds to ~18 pp, comparable to the college-graduate coefficient of 0.29 and larger than risk tolerance, 0.10). This is a solid, useful finding.

The confidence result is statistically significant but economically small and, in my view, not cleanly separable from measurement error in literacy (self-rating proxying for the unmeasured part of competence). The paper should confront this directly — for instance by showing that self-rating still matters conditional on a *richer* competence proxy (education interacted with literacy items, the individual literacy dummies rather than the count, and/or whether the respondent reports using financial advisers, shopping for investments, etc., which the SCF records).

The confidence-in-the-economy results are too fragile and internally inconsistent to support the claim in the abstract and conclusion. The intensive-margin and distributional conclusions are overstated relative to the estimates and, as noted, rest on a mis-stated interpretation of the UQR estimator.

The policy claims (pp. 4, 17: financial-education initiatives could "foster stock-market participation") do not follow from correlational evidence and should be substantially softened or dropped.

---

## 7. Robustness, alternative explanations, external validity

**Additional checks I would want:**
- Split-sample or interaction analysis by wealth quintile (promised in the abstract).
- Results excluding retirement-account equity (see §4.2).
- Results excluding savings bonds (see §4.1).
- Full four-category risk tolerance; full dummy sets for literacy and confidence.
- Probit/fractional-logit in an appendix, not "upon request."
- Sensitivity to the treatment of households with zero or negative total financial assets (how are shares defined then? Table 1 shows min = 0, max = 1, so presumably these are dropped or winsorized — please state).
- Since the SCF has repeated cross-sections, is any of this replicable in 2019? (The 2019 wave was released in September 2020 and includes the same items; the paper is dated January 2020, so this is a suggestion for the revision rather than a criticism.) Replication in a second wave would materially strengthen the paper.

**Alternative explanations that deserve discussion:** reverse causality from participation to both literacy and self-rated knowledge; defaults/employer plan design; unobserved cognitive ability (the SCF has no cognitive measure, unlike SHARE/HRS — this should be acknowledged as a limitation, and the relation to Christelis, Jappelli and Padula 2010 revisited in that light); trust; and time preference/planning horizon (the SCF's saving-horizon question is available and should be a control).

**External validity.** The 2016 wave is a single point in time following a long bull market; expectations about the economy in 2016 may be idiosyncratic. Please note this.

---

## 8. Clarity, organization, presentation

The paper is readable and the structure is conventional and clear. However, presentation problems are numerous and would need fixing before publication in any venue.

1. **Equations are badly mangled in the PDF.** Equations (1)–(3) on pp. 10 and the notation in §4 and Appendix C are interleaved with broken text (e.g., "wh𝑃𝑃e𝑃𝑃re( 𝐷𝐷_𝑒𝑒𝑒𝑒 𝑒𝑒is𝑒𝑒 𝑒𝑒𝑒𝑒th;e𝐷𝐷…"). The same problem affects p. 8 where the correlation coefficient $\rho=0.173$ is dropped into the middle of a sentence. This must be corrected.
2. **Tables 2–3 are far too long** for the information they convey (seven near-identical columns). Consolidate; move full covariate lists to an appendix.
3. **Figures.** The figures are described but not reproducible from the text: Figures 3–6 plot "residualized" shares without stating the residualization regression, the binning, or whether weights are used. Please specify. Also, Figure 2's linear fit with $\rho = 0.173$ is described as "positive, albeit imprecisely measured" — with N = 6,248 a correlation of 0.173 is *precisely* measured and simply *weak*. Fix this wording.
4. **Table 1** should report weighted shares for the participation indicators alongside unweighted N, and should add the share with 3/3 literacy and a breakdown of the bond category.
5. **Language and typos.** "financial literacy and confidence in one owns financial knowledge" (p. 16); "Thomspon and Suarez" (p. 12) should be Thompson and Suarez; "Levine and Zervos, 1988" in text vs. 1998 in references; "Schwarz and Bannier (2018)" in §5.3 vs. "Bannier and Schwarz (2018)" elsewhere — standardize; "Fortin et al., 2009" in Appendix C should be Firpo, Fortin and Lemieux (2009); "Confidence in own financial knowledge" is labeled "Confidence1" in Appendix A but "Confidence in own financial knowledge" in tables — fine, but be consistent; several sentences need grammatical repair ("there is significantly fewer studies," "Despite of this limitation," "another powerful determinants"). "Fin. literacy (interest) correct" is 0.77 in Table 1 but the text says 78% for both interest and inflation.
6. **Appendix E table titles** say "alternative confidence measures" but the panels are participation and share for equity/bonds; clarify.
7. The 2×2 "diagram" referenced on p. 14 appears to be missing from the document.

---

## 9. Summary of principal requests

**Essential:**
1. Correct the interpretation of the UQR/RIF estimates (§5, point 4); remove within-household-type language.
2. Reconcile the abstract and conclusion with the actual results: remove or substantiate the claims about heterogeneity by wealth, age, education and race; correct the statements about literacy and the equity share and about p75 vs p90 (§5, point 8).
3. Decompose the bond category (savings bonds vs. marketable debt) and re-estimate.
4. Separate retirement-account equity from taxable/direct equity, and discuss defaults.
5. Address selection in the conditional-share regressions; report unconditional share specifications.
6. Make all causal language associational, and add at least a coefficient-stability/bounding exercise.
7. Fix the mangled equations and the internal numerical inconsistencies.

**Strongly recommended:**
8. Drop or substantially revise the "overconfidence" 2×2 exercise; the results in Table E.1a do not support the text.
9. Use the full four-category risk-tolerance variable; enter literacy and confidence non-parametrically.
10. Plot RIF coefficients across a fine quantile grid with bands; report joint tests; acknowledge multiplicity.
11. Consolidate Tables 2–3; move the Probit results into the paper.
12. Soften policy conclusions.

---

## 10. Overall assessment

This is a careful, honest, and technically competent empirical paper that exploits a valuable new data source. The extensive-margin findings on objective financial literacy are credible and worth reporting, and the contrast between the extensive and intensive margins is an interesting organizing idea. The paper's main weaknesses are (i) an overreach between what the estimates show and what the abstract, text, and conclusion claim; (ii) a misinterpretation of the unconditional quantile regression estimates on which a central substantive conclusion rests; (iii) insufficient attention to what is actually inside the two outcome categories (savings bonds; default-driven retirement-account equity), which bears directly on interpretation; and (iv) a novel "confidence" contribution that is economically small and not distinguished from measurement error in the literacy index or from reverse causality. Addressing items 1–7 above would, in my judgment, yield a solid and publishable contribution to the household-finance literature, albeit a descriptive one.