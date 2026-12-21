# Referee Report

**Manuscript:** "Financial Stability Committees and Basel III Macroprudential Capital Buffers" (Edge and Liang, FEDS 2020-016, draft of January 8, 2020)

No target journal was specified. I have calibrated this report to the standard of a good field journal in banking, financial stability, or central banking.

---

## 1. Summary

The paper asks whether the governance structure for macroprudential policy affects implementation of the two main Basel III macroprudential capital tools: the countercyclical capital buffer (CCyB) and G-SIB/D-SIB surcharges.

**Data and measures.** The authors use a hand-collected dataset on 58 countries, building on Edge and Liang (2019). It covers:
- financial stability committees (FSCs);
- the agency with legal authority to set the CCyB;
- advisory roles of FSCs and central banks;
- microprudential structure.

FSCs are grouped by hierarchical cluster analysis on four binary features: formal establishment, a designated chair, voting, and "good tools." This yields a "strongest" cluster of 13 and a "weakest" cluster of 13.

**Methods.**
- **CCyB:** a random-effects logit on a 2015–2019 country-year panel (54 countries, 270 observations). The dependent variable is CCyB > 0.
- **SIB surcharges:** a cross-sectional logit (52 countries). The dependent variable is whether the minimum applicable surcharge is ≥ 1% of RWA.
- **Capital conservation buffer:** an unreported analysis of early adoption.

**Main findings.**
- Countries with "strongest" FSCs are more likely to have activated the CCyB (21% vs. 7% for the weakest cluster at means).
- FSCs with more member agencies are associated with lower activation probabilities.
- Activation is much more likely (≈45–50%) when the FSC or the ministry of finance/government sets the CCyB, compared with ≈13–18% when the central bank or prudential regulator does.
- FSC strength has no effect on SIB surcharges or on early CCoB adoption.

**Interpretation.** The authors interpret the results through the functional-versus-symbolic delegation debate (Alesina–Tabellini; Lombardi–Moschella). They conclude that the strongest and smallest FSCs are consistent with functional delegation, while most FSCs reflect symbolic delegation.

---

## 2. Overall Assessment

**Strengths**
- The question is important and policy-relevant. The post-crisis proliferation of FSCs (12 to 47 in the sample, Figure 1) is a major institutional change whose consequences are almost unstudied.
- The governance dataset is a genuine public good. The detailed coding of CCyB authority and advisory roles (Table 1B, Table 2, Appendix B) is valuable in itself.
- The contrast between a discretionary, recurring decision (CCyB) and a rule-based, one-off decision (SIB surcharge) is a thoughtful design idea. In principle it offers a within-paper placebo.

**Main concern**
In its current form, the empirical evidence cannot bear the weight of the conclusions. Four problems drive this:
- **Effective sample.** The variation is essentially cross-sectional, with 14 activating countries, most of them European.
- **Model fit to the data.** The dependent variable is an absorbing state, which the pooled random-effects logit treats as repeated independent decisions.
- **Endogeneity.** The key governance classification is partly defined by CCyB-specific roles and is plausibly endogenous to the intention to use the CCyB.
- **Reported quantities.** Coefficient magnitudes and the predicted probabilities in Table 5 raise questions about what was actually estimated.

The mapping from estimates to the delegation hypotheses is also loose. I see the paper as a promising descriptive contribution that needs substantial re-analysis and more modest framing. My recommendation is **major revision**.

---

## 3. Major Comments

### 3.1 The effective sample is a small cross-section; the panel adds little identifying variation

All governance variables G_i are time-invariant. Identification of their effects therefore comes entirely from cross-country variation.
- Only 14 countries have ever activated the CCyB (Table 2).
- The "FSC or MF sets CCyB" category contains six countries (UK, France, Denmark, Norway, Poland, Switzerland per Appendix B), of which four activated.
- The headline 45–50% probability for this group is essentially a statement about four to six countries.
- The sensitivity of FSC strongest to dropping only the UK and France (Table 4A, col. 6: coefficient falls from 8.05 to 4.65, t = 1.63) illustrates the fragility.

Treating 270 country-years as the sample overstates the information content. I would ask the authors to:
- report the number of country-years with CCyB > 0 and their distribution across governance categories (a simple cross-tabulation of activation by governance cell would be very informative);
- present a leave-one-country-out analysis for all activating countries, not just the UK and France;
- consider penalized-likelihood (Firth) logit or exact/permutation inference, given the small number of events and possible quasi-separation;
- show results with a much more parsimonious control set.

### 3.2 The dependent variable is an absorbing state, not a repeated decision

The authors note that, apart from the UK's Brexit-related episode, no country lowered the CCyB during the sample (Section 5). Once activated, Decision CCyB therefore remains 1 for all subsequent years. The pooled RE logit treats these persistent ones as repeated outcomes, which mechanically overweights early adopters. This matters especially for Norway, Sweden, and Hong Kong, which are coded as 1 from the start of the panel.

There is also a left-censoring problem. Table 2 lists first raises in 2013 (Norway) and 2014 (Sweden), yet the panel begins in 2015 and the text says three economies used the CCyB in 2015. The 2015 observations for these countries are not decisions conditional on 2014 data. The dating in Table 2 also conflicts with the text (Czechia is listed as 2015, so four countries in 2015). Please reconcile announcement versus effective dates.

The natural model is a **discrete-time hazard (duration) model of first activation**, in which countries exit the risk set after activating. A complementary specification is a model of the CCyB level or of the number of increases. Either would also make the "decision" timing language in Section 5 accurate. The same reasoning suggests that the very large random-effect variance implied by the coefficient magnitudes (see 3.3) is absorbing state persistence rather than unobserved heterogeneity in propensity.

### 3.3 Coefficient magnitudes and Table 5 probabilities need explanation

**Coefficient magnitudes.** The coefficients in Tables 4A/4B are implausibly large on any natural scale:
- credit growth ≈ 40–56;
- CPI inflation up to 133;
- crisis fiscal cost ≈ 35–57;
- FSC exists ≈ 11;
- constants around −15 to −22.

Table 3 reports credit growth (mean 1.27, s.d. 7.5) and fiscal cost (mean 3.6, s.d. 8.1) in percent. If the regressions use these units, a one-s.d. change in credit growth moves the log-odds by hundreds. If decimals are used instead, the shift is still about 6 log-odd units. A logit coefficient of 8 on a dummy (FSC strongest) implies an odds ratio near 3,000. By contrast, the 2019 cross-section (Table 6) gives FSC strongest = 1.44 and a credit growth(t−1) coefficient near zero.

These patterns suggest either (i) a very large estimated random-effect variance, so conditional coefficients are far from population-averaged ones, or (ii) near-separation. The authors should:
- report σ_u (or ρ);
- state the units of all regressors in the regressions;
- clarify whether probabilities in Table 5 are conditional on u_i = 0 or integrated over the random-effect distribution;
- report average marginal effects with standard errors.

**Internal consistency of Table 5.** In equation (5), credit growth enters additively with a common coefficient and no governance interaction. A given one-s.d. increase in credit growth should therefore shift the linear index by the same amount in every governance cell. Implied log-odds shifts from Table 5 instead vary widely:
- about 1.3 for "strongest at means" (0.21 → 0.50);
- about 0.5 for "weakest, five agencies" (0.03 → 0.05);
- about 1.5 for "neither, five agencies" (0.03 → 0.12);
- about 0.4 for "neither, at means" (0.15 → 0.21).

Two cells start from the same baseline probability (0.03) yet yield different post-shock probabilities (0.05 vs. 0.12). No monotone single-index transformation can produce that. Either the probabilities come from specifications other than those described (e.g., with unreported interactions), or there is a computational error. This must be resolved before the economic magnitudes can be assessed.

### 3.4 "Greater sensitivity to credit growth" is not identified by the specification

The abstract and conclusion state that activation probabilities are "more sensitive to credit growth" under stronger governance, and the authors read this as evidence of risk-responsive policy. No specification includes an interaction between credit growth and governance.

In a logit, any differences in the probability response across groups arise mechanically from the nonlinearity: marginal effects are largest near p = 0.5. A group with a higher baseline probability will show larger percentage-point responses by construction. To support the claim, the authors need to:
- interact credit growth with the governance indicators;
- evaluate the interaction appropriately on the probability scale (Ai–Norton-type cross-partials) and on the index scale;
- report standard errors.

Absent this, the claim should be removed.

### 3.5 Endogeneity and the construction of the "strongest" cluster

**Mechanical link between the classification and the outcome.** For this paper, "good tools" was expanded to include a formal FSC recommendation role on the CCyB (Section 4). The FSC strongest indicator is thus partly defined by a CCyB-specific governance feature, close to the outcome being explained. This raises two concerns:
- a mechanical link between the classification and the outcome;
- reverse causality: countries that intend to use the CCyB may assign the FSC a formal CCyB role.

Please show results using the original Edge–Liang (2019) clusters, before the redefinition.

**The cluster analysis adds little over the raw variables.** With four binary variables, two clusters have zero within-cluster sum of squares (Figure 3 table). The "strongest" and "teal" clusters differ only in having tools. Simply entering the four indicators (or "has tools") directly would be more transparent and would show which feature drives the result.

**Timing.** Please document, country by country, whether the governance arrangement (FSC formation, assignment of CCyB authority, advisory roles) predates first activation. G_i is time-invariant, but some FSCs and CCyB frameworks were established during 2014–2017.

**Common causes.** Crisis fiscal cost and peak NPLs are reasonable controls but far from sufficient. Of the 14 activators, 13 are European, and the remaining one is Hong Kong. EU and EEA countries operate under common legislation and ESRB guidance that shaped both the design of national macroprudential authorities and the CCyB-setting process (e.g., regular CCyB rate-setting). Euro area SSM participants additionally face ECB top-up authority (noted in Table 2). EU/EEA membership is therefore a first-order omitted variable correlated with both FSC design and activation. Please include EU/EEA and SSM indicators and/or present results within the European subsample.

**The bivariate recursive probit does not help identification.** None of the first-stage variables explaining FSC strongest is significant. Identification therefore rests entirely on functional form, with no credible exclusion restriction. The results are also not shown. The conclusion section further describes this as "bivariate logit." This exercise should either be reported in full with a defensible exclusion restriction or dropped as evidence against endogeneity.

### 3.6 Mapping estimates to functional versus symbolic delegation

The test conditions in Section 5 are not mutually exclusive. Functional delegation is supported by "FSC exists > 0 and one or more of…" and symbolic delegation by "any of…", so the same estimates can satisfy both. More fundamentally:
- Lombardi and Moschella's symbolic-delegation argument does not clearly predict lower CCyB activation. Accountability-motivated bodies might well act visibly.
- Higher activation is not evidence of better policy, as the authors themselves acknowledge. Functional delegation is about delegating to expertise, which might produce fewer activations if the expert view is that risks are contained.

I recommend treating the delegation framework as motivation rather than as a formal test, or deriving sharper, falsifiable predictions.

### 3.7 The FSC size results are fragile and partly undercut the narrative

**Thresholds.** The implied threshold depends on the column:
- col. 3: 10.92 − 6.65(n−1) > 0 only for n < 2.6;
- col. 5: n < 2.9;
- col. 4: n < 3.6.

Yet the text says "more than three agencies" (Section 5) and the introduction says "four or more." In col. 5, FSC exists is itself insignificant (t = 1.63).

**Comparison with the no-FSC baseline.** Table 5 shows "FSC does not exist" at 0.18, while FSCs that are neither strongest nor weakest are at 0.15 and the weakest at 0.07. Only the strongest cluster is barely above the no-FSC baseline (0.21). At typical sizes, then, having an FSC is associated with equal or lower activation than a sole authority. This deserves explicit discussion.

**Specification and confounding.**
- The linear-in-number-of-agencies specification is restrictive given the distribution (mostly three to four agencies; one country each at eight and nine, Table 1).
- FSC size is mechanically related to whether sectoral supervisors are separate, that is, to "CB is a wide PR" and financial-system complexity. Please control for these jointly and use category dummies.
- The statement that the financial markets development control leaves the agency coefficient "negative" (not shown) should be reported with its significance.

### 3.8 The direct-authority results

**What the categories capture.** Per Section 5, CB sets CCyB in 34 countries "wherever they are also the prudential regulator." CB sets CCyB is therefore essentially collinear with CB is a PR. The comparison of CB versus PR authority thus cannot separate macroprudential authority from microprudential structure. The finding that FSC/MF authority raises activation is really a finding about six countries relative to everyone else.

**Pooling in Table 5.** The probabilities pool "FSC/MF sets CCyB" with "FSC advises on CCyB." The latter coefficient is insignificant throughout (Table 4B), so the pooled 45–50% figure overstates what is estimated. Please report these separately with confidence intervals.

**Sectoral CCyBs and other coding.** Appendix B notes Switzerland's sectoral CCyB. Please clarify how sectoral CCyBs are coded in the dependent variable, since this could flip a key observation in a six-country category. Similarly, Norway has an MF-set CCyB but a "weakest" FSC (Table 2), which is worth discussing directly.

### 3.9 The SIB surcharge analysis

**Outcome definition.** Twenty-five of the 30 countries with minimum surcharge ≥ 1% are exactly at 1%. The outcome is largely "any D-SIB/G-SIB surcharge at Basel's lowest G-SIB bucket." The minimum across banks also depends on how many institutions a country designates, which is itself a policy choice. Please clarify:
- how countries with no designated SIBs are coded;
- whether the continuous minimum (or the maximum or mean) yields similar conclusions.

**Interpretation.** The text simultaneously reports significant FSC exists / No. of FSC agencies effects "similar to results for using the CCyB" and concludes that FSCs have "little to no effect" on SIB surcharges. The claimed difference in coordination thresholds (three versus four agencies) is not statistically tested and rests on point estimates with t-statistics near 2. The interpretation that the CCyB is uniquely susceptible to FSC influence would be stronger if the CCyB–SIB contrast were formally tested, for example in a stacked model.

**Unreported CCoB analysis.** The CCoB analysis is entirely unreported, yet it is used as supporting evidence in Sections 5 and 6. Please include it in an appendix.

### 3.10 Specification search and unreported results

The robustness section states that "we included only specifications and results … that we found to be robust across other slightly modified specifications." Combined with many "not shown" results, this invites concerns about specification search. The unreported results include:
- the credit-to-GDP gap, equity returns, and house prices;
- the financial markets index;
- probit estimates and equation (9)/(11) probabilities;
- the CCoB analysis and the bivariate probit.

Please provide a full online appendix and, ideally, a pre-specified baseline. The 2019-only cross-section (Table 6) has 52 rather than 54 observations; please explain why. Its results are notably weaker (FSC strongest t = 1.66; credit growth(t−1) ≈ 0), and the claim that it shows the panel significance is "not misleading" is overstated.

---

## 4. Additional Substantive Comments

1. **Credit and cycle measures.** Credit growth is nominal and the inflation coefficient is large and highly significant. Please use real credit growth or changes in the credit-to-GDP ratio, and discuss why inflation should predict activation. The reported mean nominal private credit growth (1.27%) is surprisingly low; please verify.
2. **House prices.** These are a central input to CCyB decisions in several activating countries. The authors report data for only 38 of 55 countries. More complete cross-country residential property price series could be sought.
3. **Credit-to-GDP gap.** The discussion of the gap is useful. Given that it is the BCBS anchor, it would be informative to report the regression with the gap, and to show that results are robust to including it, rather than only describing group means.
4. **De jure versus de facto measures.** The governance variables are de jure and partly drawn from self-reported IMF survey data (Appendix C). A discussion of measurement error, and of whether de jure authority corresponds to de facto influence (e.g., through Table 2 case narratives), would help.
5. **External validity.** The sample covers only an expansion phase, so activation is the only margin observed. The release margin is arguably where governance and political economy matter most. An extension using subsequent release decisions, if data become available, would substantially strengthen the paper.
6. **Unused governance variables.** FSC chair identity (MF vs. CB) and independent members differ across clusters (Figure 3 table) but are not exploited. They speak directly to the political economy arguments in Section 3.

---

## 5. Presentation and Minor Issues

- **Units and labels.** Clarify the units and scaling of all regressors. Table 3 lists private credit-to-GDP with mean 3.01 (apparently a log), while the Figure 3 table reports values around 106 and Table 7 uses the level. "GDP" in Table 7 should be labeled log real GDP.
- **Probabilities.** Report standard errors or confidence intervals for all predicted probabilities and marginal effects (Table 5). Statements such as "significantly higher" (e.g., 50% vs. 18%) currently have no inferential support.
- **Internal inconsistencies:**
  - first-activation years (Table 2 vs. Section 2 text);
  - "bivariate recursive probit" (Section 5) vs. "bivariate logit" (Section 6);
  - "FSC or Gov sets CCyB" (Table 6 discussion) vs. "FSC or MF sets CCyB."
- **Citations:**
  - Cerutti, Claessens, and Laeven is cited as 2017 in the text but 2015 ("forthcoming") in the references;
  - Boar et al. is 2018 in the text and 2017 in the references;
  - "Amone" should be "Arnone";
  - "Straeck" should be "Schaeck";
  - "Hsaio" should be "Hsiao";
  - "O'Hallaran" in the introduction should be "O'Halloran."
- **References not cited in the text.** Several listed references (Koetter et al., Merrouche and Nier, Nier et al., Goodhart and Schoenmaker) do not appear in the text. Nier et al. (2011) and Koetter et al. (2014) seem directly relevant to the literature review and should be engaged.
- **Footnote 2.** Clarify the sample selection from Cerutti et al. (2016) and whether selection on prior macroprudential activity affects interpretation.
- **Typos.** Examples include "Sections 2 provides," "Bank prudential regulators are on all FSC;," and "regulatory occurring assessment."
- **Abstract.** The claim that "most FSCs are created for symbolic political reasons" is stronger than the evidence supports and should be tempered.

---

## 6. Recommendation

**Major revision.**

The data and question are valuable, and the CCyB-versus-SIB contrast is a nice idea. The core empirical claims, however, need to be re-established before the paper's conclusions can be accepted. The essential changes are:
- an estimation framework appropriate for an absorbing-state outcome with few events;
- governance measures not mechanically tied to the outcome;
- controls for EU/EEA institutional requirements;
- transparent and internally consistent reporting of magnitudes;
- explicit interaction tests for the credit-sensitivity claim.

If the main results survive these checks, even in attenuated form, the paper would make a useful contribution as careful descriptive evidence on how macroprudential governance correlates with CCyB use. It should then be framed with corresponding modesty about causal interpretation and the delegation hypotheses.