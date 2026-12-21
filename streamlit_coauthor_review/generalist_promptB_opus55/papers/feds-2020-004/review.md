# Referee Report

**Manuscript:** "Confidence, financial literacy and investment in risky assets: Evidence from the Survey of Consumer Finances" (Cupák, Fessler, Hsu, Paradowski; FEDS 2020-004)

---

## 1. Summary

The paper uses the 2016 wave of the Survey of Consumer Finances (N = 6,248) to study how three variables relate to household holdings of equities and bonds:

- **Objective financial literacy:** the Lusardi–Mitchell "Big Three" score.
- **Self-assessed financial knowledge:** a 0–10 scale, labelled "confidence in own financial knowledge."
- **Expectations about U.S. economic performance over the next five years:** labelled "confidence in the economy."

The empirical design follows a two-step portfolio logic:

- **Extensive margin:** linear probability models of participation (Tables 2a/2b).
- **Intensive margin:** OLS of the conditional portfolio share (Tables 3a/3b).
- **Distributional analysis:** RIF unconditional quantile regressions of the conditional shares (Tables 4a/4b).

Extensions use a four-way over/under-confidence classification (Tables E.1a/b) and gender interactions (Tables E.2a/b).

The main findings are:

- Objective literacy is positively associated with equity participation (≈6 pp per correct answer) and bond participation (≈1.4 pp).
- Self-assessed knowledge is positively associated with equity participation conditional on literacy (≈0.5 pp per scale point).
- The relationships largely disappear for conditional portfolio shares. The exception is that economic expectations are positively associated with the conditional bond share.

The authors interpret the results as conditional correlations (Section 5.4) but draw policy conclusions about fostering stock-market participation.

The question is relevant, and the SCF's combination of a full balance sheet with literacy, self-assessment, risk-tolerance, and expectations measures is a genuine asset. However, in its current form the paper has three broad problems:

- Substantial inconsistencies between the text (abstract, introduction, conclusion) and the reported estimates.
- Important measurement problems that undermine the interpretation of "confidence."
- A thin identification and interpretation strategy, especially for the intensive margin and the UQR results.

I outline these below, ordered roughly by importance.

---

## 2. Importance, originality, and positioning in the literature

**Strengths.** The SCF is the reference dataset for U.S. household balance sheets. Linking it to the newly added 2016 literacy and self-assessment questions is a natural and useful exercise. Jointly including literacy, self-assessed knowledge, and macro expectations is a reasonable extension of Bannier and Schwarz (2018), Xia et al. (2014), and Allgood and Walstad (2016).

**Concerns.**

1. **Limited marginal contribution relative to Allgood and Walstad (2016).**
   - That paper already shows, with U.S. data, that perceived knowledge matters beyond measured literacy for investment behavior. The claim "first to utilize the SCF" (p. 2) is a data-source novelty rather than a substantive one.
   - The paper needs to state clearly what the SCF allows that prior U.S. data did not. Examples include:
     - precise portfolio shares;
     - the ability to condition on detailed wealth components;
     - the 999 replicate weights and oversample of wealthy households;
     - the possibility of examining the top of the wealth distribution.
   - It should then exploit those advantages. At present, the wealthy-household oversample, arguably the SCF's most distinctive feature, is not used analytically.

2. **Misframing as a contribution to the "equity premium puzzle" (p. 3).** The paper is about the stock-market *participation* puzzle (Haliassos and Bertaut, 1995), not the equity premium puzzle, which concerns asset prices and aggregate risk aversion. This framing should be corrected.

3. **Under-engagement with relevant literatures.**
   - **Subjective expectations of equity returns and stock market participation.** The work of Dominitz and Manski on equity return expectations, and the related Dutch panel work by Hurd, van Rooij and Winter, is closely related to the "confidence in the economy" variable. The paper cites only Dominitz and Manski (2004) on consumer confidence.
   - **Experience effects.** Malmendier and Nagel's work on how lived macroeconomic experiences shape risk-taking is directly relevant to the interpretation of macro expectations and age effects.
   - **Overconfidence and trading.** Grinblatt and Keloharju's work on overconfidence and trading is a natural complement to Barber and Odean.
   - **Literacy measurement.** The literature on measurement error in literacy scores and on using "do not know" responses as a confidence/uncertainty indicator (e.g., van Rooij et al., 2011, which is already cited) should be discussed explicitly.
   - **Participation frictions.** The literature on participation costs and on employer-sponsored retirement plans and defaults is a central confounder for indirect equity holdings in the U.S.

---

## 3. Inconsistencies between claims and results

This is the most immediate problem and must be fixed before the paper can be evaluated on its merits. Several headline statements are not supported by, or are contradicted by, the paper's own tables.

1. **Abstract:** "confidence in own financial skills additionally increases the probability of holding risky assets and bonds."
   - Table 2b shows a coefficient on self-assessed knowledge of −0.000 to −0.001 (SE 0.001) for bond participation in every specification.
   - Section 5.2 itself states that "only the impact of objective financial literacy is positive and precisely measured" for bonds.
   - The positive descriptive relation in Figure 4 therefore disappears once standard covariates are included. This is substantively important: it indicates that the descriptive confidence–bond relation is driven by socio-economic composition.

2. **Abstract:** "The relevance of financial literacy as well as confidence varies considerably with the distribution of wealth as well as across several socio-economic dimensions such as age, education and race."
   - No heterogeneity analysis by wealth, age, education, or race is reported. The only heterogeneity analysis is by gender (Tables E.2a/b).
   - Similarly, the conclusion (p. 17) states that "results from robustness checks and extensions suggest that the effects are likely decreasing somewhat over the distribution of net wealth." No such check appears in the manuscript.
   - Either these analyses should be added, or the claims removed.

3. **Conclusion (p. 17):** "Conditional on actually holding risky assets, the share … still rises with financial literacy."
   - Table 3a reports 0.007 (SE 0.007–0.008), which is not significant.
   - This also contradicts Section 5.2, which reports "little to no relationship."

4. **Conclusion on UQR (p. 17):** literacy has "a negative effect on the 75th" percentile.
   - Table 4a shows p75 = 0.013 (insignificant) and p90 = −0.027**.
   - The conclusion also omits the largest and most precise estimate, p50 = 0.037***.

5. **Section 5.2 (p. 13):** "those with higher literacy and higher confidence actually hold a little less of their financial wealth in stocks" at the 90th percentile.
   - The self-confidence coefficient at p90 is −0.000 (SE 0.004).
   - Conversely, the only significant confidence coefficient in Table 4a, −0.006*** at p10, is not discussed.

6. **Introduction (p. 3–4):** the intensive-margin effect of confidence in the economy is "positive and statistically significant, especially in the case of bonds."
   - For equity shares it is insignificant (Table 3a), so "especially" understates the asymmetry. The effect exists only for bonds.

7. **Negative effect of economic expectations on bond participation is ignored.**
   - Table 2b shows −0.008** for confidence in the economy across all specifications. This is never mentioned, even though it runs against the stated hypothesis (Section 2.2) that optimistic households invest more in these assets.
   - Combined with the positive effect on the conditional bond share (Table 3b, 0.022**), this pattern needs discussion.

8. **Range of significant UQR quantiles for bonds.**
   - The text (p. 13) says the economy effect is significant "between the 50th and 75th percentile."
   - Table 4b shows significance also at p10 (0.003**).

9. **Minor numerical inconsistencies.**
   - The introduction reports a mean self-rating of 7.35; Table 1 reports 7.27.
   - The introduction says ~78% answer interest and inflation correctly; Table 1 shows 0.77 and 0.78.
   - The share answering all three questions correctly (~50%) is not reported in any table.

10. **Tables E.1a/E.1b do not support the stated conclusion** that "discretized measures of confidence matter on top of the actual measured literacy."
    - In Table E.1a, column 2, the "over-confident" dummy (high self-rating, low literacy) is 0.007 and insignificant relative to the low/low reference group.
    - "Sound-confident" (0.071) and "under-confident" (0.062) are nearly identical.
    - Holding measured literacy fixed, high self-assessment therefore adds roughly 0–1 pp. This pattern suggests that *measured literacy*, not confidence, drives the participation gap.
    - Moreover, the categories are defined on measured literacy and the continuous literacy score is also included. The dummy coefficients are therefore not cleanly interpretable, as the fall in the literacy coefficient from 0.059 to 0.031 shows.
    - I recommend a full 2×2 (or finer) cross-classification without the continuous score, with tests of the relevant contrasts, e.g., sound- vs. under-confident.

11. **Table E.1b, columns 3–4, seems to come from a different specification or sample than Table 3b.** The estimates on the same covariates and the same N (769) differ sharply:

    | Covariate | Table 3b | Table E.1b |
    |---|---|---|
    | Risk tolerance | 0.003 | 0.087*** |
    | Business ownership | 0.036** | 0.002 |
    | Age | −0.008*** | 0.007** |
    | Hispanic | −0.073*** (SE 0.019) | −0.064 (SE 0.101) |
    | Constant | 0.317 | −0.316 |

    Replacing the confidence measure should not change these magnitudes and signs this much. Please verify the code and the dependent variable.

---

## 4. Conceptual issues and measurement

### 4.1 What does the "confidence" variable measure?

The central interpretive claim is that self-assessed knowledge captures *confidence* "above the actual skills." This is not separately identified from measurement error in literacy.

- The three-question score is a very coarse, noisy proxy for financial knowledge.
- Self-assessed knowledge is plausibly correlated with true knowledge. It will therefore load positively in a regression that controls only for the noisy score, even if confidence per se plays no role.
- The low correlation of 0.173 is consistent with both interpretations. (It is also described on p. 8 as "imprecisely measured," which conflates a weak correlation with an imprecise one.)

I would encourage the authors to address this directly. Options include:

- Exploiting "Do not know" responses, which the SCF offers (Appendix B), as a separate indicator of low confidence or uncertainty, as in the literacy literature.
- Treating the score as measured with error, e.g., via an errors-in-variables or latent-variable approach.
- At minimum, discussing that the confidence coefficient is an upper bound on any "pure confidence" effect.

Readers also need to know how "Do not know" and "Refuse" answers are coded in the literacy score.

### 4.2 Unit mismatch

The self-assessment question refers to "you (and your husband/wife/partner)," i.e., the couple, while the literacy questions refer to the respondent. For couples, this mismatch mechanically creates a component of "confidence" orthogonal to the respondent's literacy, reflecting the spouse's knowledge.

This matters for interpretation, particularly in the gender analysis. Please report results separately for single-person and couple households, or discuss the issue.

### 4.3 Confidence in the economy

- **Wording mismatch.** The survey question compares the next five years with *the past five years* (p. 8). Appendix A and the introduction describe it as "compared to today" or the survey year. These are different constructs: a respondent who thinks 2011–16 was poor may expect "better" without being optimistic in levels.
- **Coding.** The variable is coded 1–3 and entered linearly. Categorical dummies would be more appropriate.
- **Timing.** The 2016 SCF was fielded during a presidential election year, so responses may partly reflect partisan affiliation. This is worth discussing.
- **Overreach.** The statement on p. 14 that the variable captures confidence in "the performance of the financial markets" goes beyond what the question measures. Section 2.2 itself acknowledges this.

### 4.4 Dependent variables

- **Direct vs. indirect bonds.** As described in Appendix A, the equity measure includes indirect holdings (mutual funds, IRAs, thrift accounts, managed assets). The bond measure appears to include only directly held securities.
  - If bond funds and bond allocations within retirement accounts are excluded, the two outcomes are not comparable.
  - The low bond participation rate (10%) partly reflects this definition.
  - Please clarify, and ideally construct a symmetric bond measure.
- **Allocation of mixed accounts.** How are combination funds, IRAs/thrift accounts with split allocations, and 529 plans allocated to equity? The SCF records whether retirement accounts are "mostly stocks," "split," etc.; the allocation rule should be stated. Counting all 529 balances as equity seems inappropriate.
- **"Risky" bonds.** U.S. savings bonds, T-bills, and negotiable CDs are not "risky assets" in the usual sense. Yet the title and abstract call equity *and* bonds "risky financial assets." The paper also refers to "secured" financial assets (pp. 3, 24, 26), which is a misnomer.
  - The conceptual rationale for analyzing bonds, and the hypotheses for them, should be developed separately.
  - The optimistic-expectations hypothesis in Section 2.2 is not obviously applicable to safe bonds and may even predict the opposite sign, as found for participation.

### 4.5 Controls

- **Financial wealth.** Excluding financial wealth "to avoid endogeneity due to simultaneity" (fn. 6) leaves a major determinant of participation uncontrolled.
  - Participation costs make the level of financial resources central.
  - Net real estate wealth is also an endogenous portfolio choice and is zero for renters.
  - I recommend reporting robustness with total net worth (or lagged or permanent-income proxies) and with income quantile dummies, and showing how the literacy/confidence coefficients move.
- **Retirement plan access.** Access to an employer-sponsored DC plan (and auto-enrollment, where observable) is a first-order driver of indirect equity ownership in the U.S. It is likely correlated with literacy and confidence through job characteristics. This variable should be included or its omission discussed.
- **Risk tolerance.**
  - Risk tolerance enters as a single "above-average" dummy (21% of households), but the SCF contains a 0–10 willingness-to-take-risk scale. Self-assessed financial knowledge and self-assessed risk tolerance are likely correlated (both reflect self-perception), so coarsening the risk control may inflate the confidence coefficient. Use the full scale.
  - The interpretation on p. 12, that the null effect on bonds shows households are "consistent" in assessing risk aversion, is not convincing given the heterogeneous safety of the bond category.
- **Documentation inconsistencies.**
  - Appendix A lists "Num_children" (number of children), but the tables use a presence dummy.
  - "Employed for wage" is defined to include the self-employed, which conflicts with the label.
  - The education shares (49% "college graduate") suggest "college" includes some college; please clarify.
  - "Disposable income" net of taxes requires explanation of how taxes are computed, since the SCF records pre-tax income.
  - Appendix A references "Appendix B" for control variables, but Appendix B contains the literacy questions.

---

## 5. Empirical strategy, identification, and inference

1. **Causality and language.** Section 5.4 appropriately cautions against causal interpretation. However, the rest of the paper repeatedly uses causal language ("impacts," "affect," "determinants," "dampens risk appetite") and draws policy conclusions. Reverse causality is particularly plausible here:
   - **Literacy and confidence.** Holding equities, or having a 401(k), can raise financial knowledge and self-assessed knowledge through learning-by-doing and exposure to plan information.
   - **Economic expectations.** Households that held equities during the 2011–2016 bull market may have formed more optimistic assessments.

   I suggest:
   - consistent use of associational language;
   - a coefficient-stability or selection-on-observables bounding analysis (e.g., Oster-type bounds), showing how coefficients move as controls are added;
   - discussion of the direction of likely bias, separately for literacy and confidence.

   The claim that the literacy effect "would very likely strengthen" after addressing endogeneity (p. 16) is asserted rather than argued.

2. **Economic magnitudes.** The confidence coefficient for equity participation is 0.005 per scale point. A one-SD increase (2.19 points) implies about 1.1 pp on a 52% base. This is modest relative to:
   - literacy: ≈5 pp per SD of the score;
   - risk tolerance: ≈10 pp;
   - college education: ≈29 pp.

   The paper should report standardized effects and temper the headline claim that confidence is "yet another powerful determinant" (p. 17).

3. **Intensive margin and selection.**
   - The conditional share regressions are estimated on endogenously selected samples (3,770 and 769). Literacy and confidence change *who* participates, so the conditional coefficients mix behavioral and compositional effects.
   - At minimum, discuss this. Better, report a selection model with a credible exclusion restriction (if one exists) or a joint model of the unconditional share.
   - Shares are bounded in [0,1] with mass points (equity shares reach 1). A fractional response model would be a natural robustness check.

4. **Interpretation of UQR results.**
   - The RIF-UQR coefficients describe how a marginal shift in the distribution of a covariate affects a quantile of the *unconditional* (here: participant) share distribution.
   - They do not describe behavior of "households generally holding riskier assets — given their set of covariates" (p. 13), which is a conditional-quantile interpretation. The phrase "mean-reverting allocation behavior" is not appropriate for cross-sectional estimates.
   - With a discrete literacy score (0–3), the interpretation of a "marginal shift" should be spelled out.
   - Implementation details are missing: the kernel and bandwidth for the density estimate f_Y(q_τ), and whether survey weights are used.
   - For bond shares, the distribution is highly concentrated near zero (mean 0.09) with a thin right tail. Density estimation at upper quantiles is fragile, as the very large p90 standard errors in Table 4b (e.g., 0.471 on the constant) indicate. I would de-emphasize the bond UQR results or show their sensitivity to bandwidth.

5. **Functional form of confidence.** Figures 3–6 plot outcomes by confidence level, but the regressions impose linearity on the 0–10 scale. A specification with categories (e.g., 0–4, 5–6, 7–8, 9–10) would reveal whether effects are concentrated at the top, which matters for the overconfidence interpretation.

6. **Weights and inference.**
   - Please state explicitly whether point estimates use the SCF analysis weights.
   - Clarify the bootstrap procedure, i.e., whether the replicate weights are used with the SCF multiplicity factors.
   - The Rubin variance formula in Appendix D is correctly stated.
   - Given the many specifications and quantiles, and the reliance on 10%-level results (e.g., gender interactions), some caution about multiple testing is warranted.

7. **Specification presentation.** The seven nested columns in Tables 2–3 produce virtually identical estimates. They could be condensed (e.g., columns 1, 2, 3, 7) to free space for the additional robustness analyses suggested above.

---

## 6. Do the results support the conclusions?

**Partially supported.**

- Objective literacy is robustly associated with equity and (direct) bond participation.
- Self-assessed knowledge has a small, statistically significant association with equity participation conditional on observed literacy.

**Not supported, or contradicted, by the presented evidence.**

- Self-assessed knowledge predicts bond holding.
- Literacy raises conditional equity shares.
- Effects vary with wealth, age, education, or race.
- Confidence (as opposed to measured literacy) drives the over/under-confidence results.
- Optimistic economic expectations raise investment in "risky assets" in general. The bond participation effect is *negative*.

**Policy implications.** The suggestion that the results inform policies to foster participation (pp. 4, 17) needs more care. If self-assessed confidence, independent of knowledge, raises participation, policies boosting confidence without knowledge could raise exposure among households prone to costly mistakes. This is the very concern raised by the Barber–Odean literature cited in Section 2.2. Welfare is not studied, so any policy discussion should be conditional and cautious.

---

## 7. Presentation and clarity

- **Missing diagram.** The four-category confidence classification is said to be "visualized in the following diagram" (p. 14), but no diagram appears. The thresholds for "above-average" are also not given; with a mean literacy score of 2.18, this presumably means all three questions correct.
- **Figures cannot be fully evaluated.** Figures 1–6 are referenced but their content cannot be fully assessed from the text. Some descriptions, such as "lower right area" for overconfident respondents, depend on axis orientation that should be stated in the notes. Figures 3b–6b should explain how residualization was done.
- **Reference and citation errors.**
  - Levine and Zervos is dated 1988 in the text and 1998 in the references.
  - "Thomspon" should be "Thompson."
  - Bannier and Schwarz (2018) is cited as "Schwarz and Bannier (2018)" in Section 5.3, and the reference entry contains "Milena Schwarz, M."
  - Appendix C cites "Fortin et al. (2009)," which is not in the reference list (the paper is Firpo, Fortin and Lemieux, 2009).
  - Appendix C refers to "the unconditional distribution of X" where Y is meant, and the displayed integral is garbled.
- **Hypotheses.** The hypotheses in Section 2 would benefit from being stated formally and separately for equities and bonds, with predicted signs. Results should then be confronted with each hypothesis.
- **Editing.** Numerous typos and grammatical issues need attention (e.g., "personnel financial outcomes," "out of the as well as," "one owns," "Despite of"). The abstract should be rewritten to match the evidence.

---

## 8. Recommendation and summary of requested revisions

The paper addresses a relevant question with high-quality data, and the core extensive-margin finding for literacy is credible and consistent with prior work. However, the manuscript currently overstates and in places misreports its own results. The interpretation of "confidence" is not separated from measurement error in literacy, and the intensive-margin and UQR analyses are not interpreted correctly. I would consider the paper for a field journal only after a **major revision**. The priority items are:

1. **Reconcile all text claims with the tables.** In particular, revise the abstract and conclusion, remove the unsupported heterogeneity claims or add the analyses, discuss the negative bond-participation coefficient on economic expectations, and re-examine Table E.1b.
2. **Address the confidence-versus-measurement-error issue.** Use "Do not know" responses, latent-variable or errors-in-variables approaches, and finer confidence categories.
3. **Clarify and harmonize outcome definitions.** Cover direct versus indirect bonds and the allocation rules for mixed accounts, and reconsider labelling bonds as "risky."
4. **Strengthen the control set.** Add a financial-resource or total-wealth control, DC-plan access, the full risk-tolerance scale, and a single- versus couple-household split.
5. **Address selection on the intensive margin** and use a share model appropriate for bounded outcomes.
6. **Correct the interpretation of the RIF-UQR estimates** and report implementation details and sensitivity.
7. **Report standardized effects, adopt consistent associational language, and add a coefficient-stability or bounding exercise.**
8. **Reframe the contribution** relative to Allgood and Walstad (2016) and the participation (not equity premium) puzzle, engage with the expectations and experience-effects literatures, and exploit the SCF's distinctive features, notably the coverage of wealthy households.