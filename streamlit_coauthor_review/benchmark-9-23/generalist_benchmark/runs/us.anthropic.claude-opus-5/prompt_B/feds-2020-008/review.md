# Referee Report

**Manuscript:** "Treasury safety, liquidity, and money premium dynamics: Evidence from recent debt limit impasses" (FEDS 2020-008), by David Cashin, Erin E. Syron Ferris, and Elizabeth Klee

**Recommendation:** Major revision. The paper addresses a genuinely interesting question with a well-chosen natural experiment, but the empirical framework — particularly the decomposition exercise in Section 5.2.2 and the "information sensitivity" tests in Section 6 — is not currently tight enough to support the conclusions drawn.

---

## 1. Summary of the paper

**Question.** Treasury bills normally trade at a "money premium" — a yield below what a standard asset-pricing model would imply — reflecting their unusual safety and liquidity. The paper asks how this premium co-varies with its safety and liquidity components when the safety of Treasuries is temporarily called into question. The 2011 and 2013 debt limit impasses provide the source of variation.

**Contributions claimed.** (i) Estimating how the money premium varies with proxies for safety and liquidity, holding roughly fixed the slower-moving determinants (debt outstanding, level of rates) emphasized by Krishnamurthy and Vissing-Jorgensen (2012), Greenwood, Hanson, and Stein (2015), and Nagel (2016); (ii) providing the first evidence on whether Treasury bills — the safest, most liquid instrument — exhibit the non-linear safety/liquidity interaction predicted by the information-sensitivity-of-debt literature (Dang, Gorton, and Hölmström 2015; Hölmström 2015).

**Method.** Business-daily, CUSIP-level panel of T-bill yields, January 2011–December 2013 (24,494 observations, 185 CUSIPs, from CRSP). The key innovation relative to the earlier debt-limit literature is the control variable: rather than differencing against commercial paper, the authors difference against a maturity-matched OIS rate constructed by quadratic-spline interpolation of Bloomberg tenors. Equation (1) regresses first-differenced bill yields on first-differenced safety proxies (5-year U.S. CDS spread; Spanish-minus-U.S. CDS spread) and liquidity proxies (normalized market-average and CUSIP-specific bid-ask spreads), with all terms interacted with a 22-business-day impasse window. Equation (2) recovers date fixed effects ("average erosion") and date×at-risk-CUSIP fixed effects ("excess erosion"). Section 5.2.2 decomposes the Equation (2) fixed effects into safety and liquidity contributions by re-running Equation (1) with and without each factor block and re-estimating (2) on the residuals. Section 6 tests whether CDS spreads predict bid-ask spreads, and whether GC repo rates and agency discount note yields track at-risk bill yields differently in 2011 versus 2013.

**Main findings.** (a) A 1 bp rise in U.S. CDS spreads erodes the money premium by ~0.013–0.020 bp in normal times; the effect is roughly eight times larger inside an impasse when safety enters alone (Table 2, col. 1), though the differential becomes insignificant once liquidity is included (col. 4, line 6). (b) Market-average bid-ask spreads have essentially no effect outside impasses but a large effect inside them (~1.5 bp per standard deviation; Table 2, col. 4, line 8). (c) Within the 2013 impasse, the safety contribution is roughly constant at 1–2 bp while the liquidity contribution spikes only in the final days (Figure 5, bottom panel). (d) CDS spreads predict bid-ask spreads only during impasses, not during other episodes of large CDS movements (Table 3). (e) GC repo rates co-moved with bill yields far more strongly in 2011 than 2013 (Table 4, lines 3–4), and agency DNs showed excess yields in 2011 but not 2013 until the resolution (Figure 9) — interpreted as a pooling equilibrium in 2011 versus a separating equilibrium in 2013.

---

## 2. Importance and originality

The question is worthwhile. The money-premium literature has largely treated Treasury safety as a fixed attribute and studied how the premium varies with quantities or rates; inverting the exercise is a sensible and, as far as I know, novel move. Debt limit impasses are close to the only high-frequency variation in perceived U.S. sovereign default risk available, and the authors are right that this variation has not been exploited for this purpose.

The second contribution — testing information-sensitivity theory on Treasuries — is the more ambitious claim and, in my view, the less well-delivered one. The paper does not state the theory in a form that yields sharp, falsifiable predictions for the data at hand, and consequently the tests are suggestive at best. More on this below.

A candid observation: the set of genuinely new facts here is modest. That bill yields at the relevant maturities spiked in 2011 and 2013 is known (Nippani and Smith 2014; Ozdagli and Peek 2013; Cole 2012). That 2013 featured collateral discrimination in repo is documented in GAO (2015), which the paper cites and largely takes at face value. The paper's value-added is therefore mainly in (i) the OIS benchmark, which is a real improvement, and (ii) the safety/liquidity decomposition, which is where the econometric problems concentrate.

---

## 3. Relationship to the literature

The literature review (Section 2) is competent and appropriately organized around three strands. The critique of the CP-based identification in earlier debt-limit papers (p. 5–6) is fair and well argued: if CP yields respond to debt-limit news through contagion, the CP–bill spread understates default premia, increasingly so along the curve. Citing Ozdagli and Peek (2013) as direct evidence of CP term-structure movements in 2013 is apt.

Three gaps:

1. **Nagel (2016) is invoked as a "level of rates" story but is not used.** The sample sits at the zero lower bound throughout, which the authors note (p. 8). But Nagel's framework is directly about the liquidity component of the near-money premium, and a reader will want to know how the paper's estimates relate to his. At minimum, discuss whether a ZLB sample limits external validity: the money premium and its sensitivity to liquidity may behave quite differently when the opportunity cost of holding money is 4 percent rather than 10 bp.

2. **Fleming's work on Treasury market liquidity** (and the broader microstructure literature on bill bid-ask spreads and price impact) is absent. Given that a normalized bid-ask spread is the paper's central liquidity proxy, some engagement with what is known about its properties, its limitations as a liquidity measure in a dealer market, and available alternatives is needed.

3. **Klingler and Sundaresan (2019) and Augustin et al. (2019)** are relegated to footnote 2, yet Augustin et al. in particular bears directly on the paper's framing (whether Treasury yields embed a default component at all). This deserves a paragraph, not a footnote.

---

## 4. Conceptual argument

### 4.1 The OIS benchmark

The four-part justification on pp. 10–11 is the paper's strongest conceptual section, and the identifying assumption is stated honestly: any change in the bill–OIS spread is attributed to the money premium, conditional on term premia for the two instruments moving together (p. 11, footnote 15).

But the assumption is doing a great deal of work and is not tested. Two concerns:

- **OIS is not default-free in the relevant sense.** OIS references the effective federal funds rate, a rate on unsecured interbank lending. A Treasury default that impairs bank balance sheets, or that triggers a flight to reserves, would plausibly move expected EFFR and hence OIS. More importantly, a debt-limit breach could affect OIS through counterparty risk on the swap itself, and through changes in expected Fed policy (the paper assumes in footnote 14 that the Fed would not raise rates — reasonable, but the FOMC transcript cited in footnote 6 indicates the Fed was actively contingency-planning, which could plausibly have moved near-term rate expectations in either direction).

- **The interpolation is a source of measurement error that is never assessed.** OIS quotes exist at weekly tenors in month 1 and monthly thereafter; bills mature on arbitrary dates. A quadratic spline through monthly nodes will generate systematic errors in the 2–12 month segment, and these errors are likely largest precisely around the breach dates when the OIS curve had kinks. Since the *level* of the OIS rate enters as a regressor with an estimated coefficient (not as a differenced-out benchmark), classical measurement error will attenuate $\beta_7$ and, because OIS is correlated with the safety and liquidity proxies, bias the coefficients of interest in an unsigned direction. Please report the coefficient on OIS across specifications (it ranges from 0.52 to 0.58 in Table 2 columns 1–4 — notably far below 1, which is itself worth explaining under the expectations-hypothesis logic of Section 5.1) and show robustness to alternative interpolation methods and to restricting attention to bills whose maturities fall near OIS nodes.

### 4.2 Information sensitivity

The paper's second contribution rests on a theory that is never formalized for this setting. The verbal statement (pp. 4–5) is that debt is information-insensitive when default probability is low and becomes sensitive past a tipping point. The paper's tests are:

(i) liquidity affects the premium only inside impasses (Table 2, col. 4);
(ii) CDS predicts bid-ask spreads only inside impasses (Table 3);
(iii) the liquidity contribution spikes late in 2013 (Figure 5).

None of these is a sharp test. Each is equally consistent with a much simpler story: during impasses, some bills face a genuine probability of delayed payment, so (a) their fair value falls and (b) dealers widen spreads to compensate for inventory and valuation risk. This is standard inventory-risk microstructure, not information asymmetry. The distinguishing feature of information-sensitivity theory is *asymmetric information* about a common underlying value — but in a debt-limit impasse the relevant uncertainty (will Congress act?) is essentially symmetric and public; the Baker-Bloom-Davis news index in Figure 1 underscores how public it was. The authors need to confront this head-on. What would the data look like if inventory-risk-based illiquidity were the whole story, and how does that differ from the information-sensitivity prediction?

Relatedly, Section 6.2's pooling-versus-separating framing is loose. A pooling equilibrium in the sense of signaling models requires private information and a signaling technology. What the paper actually describes is a change in the *contractual/operational* ability to screen collateral: in 2011 repo systems could not identify individual CUSIPs, in 2013 they could. That is a change in the contracting environment, not an equilibrium selection. The economics may be interesting, but the labels are wrong and should be replaced with something like "undifferentiated versus differentiated collateral pricing."

Finally, footnote 20's explanation for why CDS movements outside impasses do not generate illiquidity — that impasses are "plausibly exogenous" shocks to safety whereas other CDS moves reflect "other factors" — is not a mechanism. If anything, this finding (Table 3, col. 3, line 3: the large-CDS-change interaction is −0.002 and insignificant once the impasse interaction is included) cuts against the theory: the theory's tipping point is about the *level* of default probability, not about the identity of the shock. The paper should either offer a substantive account (e.g., the debt-limit shock specifically concentrated risk on identifiable CUSIPs, which no other CDS-moving event did) or acknowledge that the result is awkward for the theory.

---

## 5. Data and measurement

**Strengths.** CRSP bill data with daily CUSIP-level bid, ask, and yield are appropriate. The exclusion of cash management bills is reasonable and, importantly, conservative — the authors note (footnote 10) that including the late-2013 CMB would *raise* their estimates. Matching agency DNs on maturity date is a nice idea. The GC repo series from FRBNY's primary dealer survey is a reasonable choice for the period.

**Concerns.**

1. **The safety proxy is a 5-year CDS.** The event is a possible delay of principal payments over a few weeks. A 5-year contract prices a very different object, and its spread is contaminated by the concurrent euro-area crisis, the S&P downgrade (August 5, 2011), and general risk sentiment. The authors mention in footnote 11 that "similar results" obtain with 6-month CDS — this is not adequate. Six-month or, better, 1-year CDS is the conceptually right instrument and should be the baseline, with 5-year as robustness. Please report the 6-month results in a table. Also: U.S. sovereign CDS is thinly traded and (as Chernov and others have noted) denominated in euros, so it embeds currency and quanto components; Hui and Chung (2011) is cited but the implications are not addressed.

2. **The Spanish-minus-U.S. CDS differential is a poor flight-to-safety proxy.** Mechanically, it contains U.S. CDS with a negative sign, so its coefficient is hard to interpret separately from the own-CDS coefficient. The interpretation on p. 12 — that a one-SD rise in the differential "is associated with a 1.25 bp increase in the money premium during a debt limit impasse" — conflates a change in Spanish risk with a change in U.S. risk. Use the Spanish CDS level directly, or an orthogonalized residual.

3. **The bid-ask normalization is ad hoc and possibly incorrect.** Footnote 12 says the series is normalized "by subtracting the mean and dividing by the variance." If the variance rather than the standard deviation was used, the units are wrong and all the "one standard deviation" interpretations in the text are wrong. Given the reported figures (pre-break mean 1.77, sd 0.69; post-break 0.99 and 0.35), please clarify and correct. More substantively: the structural break is asserted but not documented. What happened on March 7, 2012 (the date given in Table 1 notes)? Was it a change in CRSP's quote source or convention? Because the 2011 impasse falls in the high-variance regime and the 2013 impasse in the low-variance regime, the normalization directly determines the cross-episode comparison that Sections 5.2.2 and 6 build on. This is a first-order robustness issue, not a footnote. Show results with raw spreads, with regime-specific coefficients, and with a formal break test.

4. **Bid-ask spreads are a weak liquidity measure** in a market where quoted spreads for bills are often at the tick and much liquidity variation shows up in depth, trade size, and price impact. The paper acknowledges trading data are unavailable for the period (p. 20), which is honest, but a proxy from available data — e.g., Treasury on-the-run/off-the-run spreads, or a Roll-type estimator from bill prices — would help. Table 1 also shows the normalized CUSIP-specific spread reaching a max of 25 standard deviations, which suggests outliers that may drive results; please discuss trimming.

5. **Summary statistics.** Table 1 reports 24,494 bill observations but 750 dates for market-level variables, implying ~33 bills per day, which seems low for 185 CUSIPs over three years — presumably reflecting the CMB exclusion and short average maturity. A brief note on panel composition over time would be useful, especially since the number of outstanding bills changed during impasses (Treasury altered issuance patterns).

---

## 6. Empirical strategy, identification, and inference

### 6.1 The impasse window

The window is 22 business days (July 14–August 12, 2011; September 25–October 25, 2013), chosen without justification. Because the window defines the treatment, results should be shown for a range of windows (e.g., 10, 15, 30, 40 days). The choice matters especially for Table 3, where the impasse interaction is the headline coefficient, and for the "large CDS change" comparison, since a wider impasse window would absorb more of the CDS variation.

### 6.2 Inference

**This is the most serious technical problem in the paper.** Standard errors throughout are described as "robust" (Tables 2–4). With a panel of 185 CUSIPs observed daily and regressors that are almost entirely time-series variables (OIS, U.S. CDS, Spanish CDS, average bid-ask, repo), residuals will be strongly correlated across CUSIPs within a date. Heteroskedasticity-robust standard errors that ignore this cross-sectional dependence are badly understated — potentially by a factor of several. The effective number of independent observations for the market-level coefficients is 750 dates, not 24,494 bill-days.

Concretely: the impasse interaction on average bid-ask in Table 2 col. 4 is 1.507 with an SE of 0.231 (t ≈ 6.5), but this coefficient is identified off 22 days in each of two episodes. Clustering by date, or two-way clustering by date and CUSIP, is essential. Driscoll-Kraay or a time-series aggregation of the market-level regressors would also be informative. Footnote 16 says bootstrapped standard errors give "quantitatively similar results," but the bootstrap design is not described; if it resampled bill-days independently it would not address the problem. Until this is fixed, I do not know which of the paper's results are statistically significant.

A related point: the Table 2, columns 5–6 regressions for the single riskiest bills have 127 observations each. The 2013 result (line 8: 8.051, SE 2.509) is the paper's most striking estimate but rests on a handful of days; the 2011 analogue (1.882, SE 1.950) is insignificant. Some formal test of the 2011-versus-2013 difference is needed rather than eyeballing the two columns.

Finally, the significance stars are mislabeled: the notes to Tables 2, 3, 4, and B.1–B.6 say "∗, ∗∗, and ∗∗∗ denote significance at the 1, 5, and 10 percent level, respectively," which reverses the standard convention. Please correct.

### 6.3 The decomposition in Section 5.2.2 (Equations 3–4)

The procedure is: (a) estimate Equation (3) with CUSIP-specific coefficients, once with only safety factors and once with only liquidity factors; (b) regress each set of residuals on the date fixed effects of Equation (4); (c) subtract from the baseline Equation (2) coefficients to obtain "safety" and "liquidity" contributions.

Several problems.

- **The procedure is not a decomposition.** Safety and liquidity proxies are correlated (the paper emphasizes this: CDS predicts bid-ask spreads, Table 3). Omitting one when estimating the other means each "component" absorbs part of the other's contribution. The authors note that "summing the two components may overstate the combined effect" and that "the components are not additive" (p. 14) — but then treat this non-additivity as *evidence for* the theory: "once safety deteriorates past a certain point, liquidity is encumbered. Consequently, the two effects are not separable." This is a mechanical artifact of the estimation procedure being reinterpreted as an economic finding. Non-additivity of two omitted-variable-biased estimates tells us nothing about a tipping point. This passage should be removed or rewritten.

- **Sampling uncertainty is not propagated.** The bars in Figures 5 and 6 are differences between coefficients from separate regressions, each with CUSIP-specific slopes estimated from short panels. No standard errors are attached to the bars. Appendix Tables B.1–B.4 report SEs for the underlying fixed effects, but not for the differences. Please either construct SEs for the decomposed components (bootstrap or delta method) or present the figures as descriptive and stop drawing inferences about the relative timing of safety and liquidity contributions.

- **The 2011 "puzzle" is treated too casually.** In 2011 the safety and liquidity factors "explain little" of the average erosion (p. 15). This is a substantial failure of the framework in one of two episodes. The paper's explanation — differences in the information structure — is asserted, not demonstrated, and in any case the same CDS variation occurred in both years (Table 1: CDS spreads rose ~10 bp in each impasse) with similar estimated erosion. If the framework cannot account for 2011, that materially weakens the claim that the money premium's safety and liquidity components have been identified.

- **Appendix Table B.4 contains some large negative coefficients** (e.g., Oct 17, "All Safety" column: −12.11; Oct 16: −5.053), which are not discussed. Some of the decomposed "components" therefore imply negative contributions to erosion on days when the premium was eroding. The paper should reconcile these numbers with the figures.

### 6.4 Section 6.1 (Table 3): direction of causation

Table 3 regresses first-differenced bid-ask spreads on first-differenced CDS spreads and calls the result "the effect of market perceptions of safety on T-bill liquidity" (table title). At daily frequency, with both series responding to common news, this is a contemporaneous correlation with no directional content. The theory predicts a particular ordering (safety deteriorates, then liquidity), and the paper does claim ordering ("T-bill liquidity did not deteriorate in 2013 until after CDS spreads became elevated," p. 9). That claim requires lags, a VAR, or Granger-causality tests — none of which are presented. Also note the R² values in Table 3 (0.000–0.002): the explanatory power is essentially nil, which is hard to square with a claim that a one-SD CDS move produces a one-SD illiquidity move (p. 16). Please reconcile.

### 6.5 Section 6.2 (Table 4): the repo test

The comparison of $\beta$ on repo inside 2011 (0.133) versus 2013 (0.0599) is central to the information-structure story. Problems:

- The 2013 coefficient is *insignificant* (SE 0.0397); the paper says the two "are statistically different at the 10 percent level" (p. 18) but does not report the test statistic. Given the inference concerns above, this is fragile. With date clustering it may well vanish.
- The interpretation attributes the difference entirely to the change in repo collateral-identification technology. But many things differed across 2011 and 2013: the euro-area crisis, the S&P downgrade, the concurrent government shutdown in 2013, money fund reform discussions, the Fed's balance sheet, and the bid-ask regime change discussed above. The paper offers no way to separate these.
- The claim about the repo market structure change is sourced only to "reportedly" (p. 3) and "the structure of this market changed in advance of the 2013 episode" (p. 17), with no citation, date, or description of what changed. If this is the linchpin of the mechanism, it needs documentation — a tri-party platform change, a clearing bank policy, a specific GAO page reference.
- Figure 7 plots levels of the repo rate, the riskiest bill's yield, and average erosion on the same axis without describing units clearly; the y-axis labels are garbled in this version.

### 6.6 Section 6.3 (Figures 8–9): the DN test

The logic here is appealing but the prediction is oddly stated. The paper says that if investors substituted *toward* DNs in 2013, we should see the DN excess yield track the bill excess erosion *less* closely in 2013 (p. 19). But a demand shift toward DNs should push DN yields *down*, generating a *negative* excess yield, not merely a smaller positive one. Figure 9 shows roughly zero excess yield for the 2013 DN and a positive excess yield in 2011. The 2011 pattern (positive DN excess yield, ~4–6 bp per Table B.6) is, if anything, the puzzle: why did the DN maturing near the 2011 breach date carry a yield premium when DNs were not subject to the debt limit? A contagion or general-risk story would explain it, but that story would also undercut the "DNs are a clean safety benchmark" premise. Please address.

Also, footnote 27 floats the idea that DN yield movements provide "an alternative method to identify the safety component." This is intriguing and, if developed, could substitute for the problematic residual-based decomposition. I would encourage the authors to pursue it: a maturity-matched DN differences out safety-type news while preserving the debt-limit-specific liquidity risk, which is close to an ideal control.

---

## 7. Do the results support the conclusions?

Partially.

**Supported.** (i) Bill yields at maturities near the projected breach dates rose sharply, more so in 2013 (Figures 3, 6; Tables B.3–B.4). (ii) The bill–OIS spread moved with CDS spreads, with a larger response inside impasses when safety enters alone. (iii) Repo rates tracked at-risk bill yields more closely in 2011 than 2013. These are credible, if subject to the inference caveats.

**Not adequately supported.**

1. **"Changes in liquidity only affected the money premium during the impasses"** (abstract). This rests on the contrast between −0.041 (significant, but economically trivial) outside and 1.507 inside (Table 2, col. 4, lines 4 and 8). With correct clustering the inside coefficient is identified from 44 days and may not be distinguishable from anything. Moreover, a coefficient of near zero outside impasses on a *normalized* variable that barely moves outside impasses is close to mechanical.

2. **"Treasury safety and liquidity dynamics are generally consistent with the theory of the information sensitivity of debt"** (abstract). As argued in §4.2, the evidence does not discriminate between information sensitivity and simple inventory-risk illiquidity, and the Table 3 finding that large non-impasse CDS moves do *not* generate illiquidity is in tension with the theory's level-based tipping point.

3. **The pooling/separating claim.** This is an interpretation of one significant-versus-insignificant coefficient pair (Table 4) plus GAO anecdote. It should be presented as a hypothesis consistent with the data, not as a finding.

4. **Timing claims** about safety preceding liquidity (p. 9, p. 14, p. 16) require lag structure that is not estimated.

---

## 8. Robustness, alternative explanations, external validity

Robustness analysis is thin. Footnote 18 mentions that "other controls" (VIX, excess bond premium, oil, dealer positions, foreign yields, bills outstanding) were considered and "the results were generally invariant," but nothing is shown. Given the 2011 overlap with the euro crisis and downgrade, and the 2013 overlap with the government shutdown (Table A.2 notes the shutdown began October 1), showing these specifications is important rather than optional.

Specific alternative explanations that should be addressed:

- **Supply effects.** During impasses Treasury altered bill issuance (it had to, given the borrowing constraint). Changes in bill supply at specific maturities mechanically move yields and could generate both the average and the excess erosion patterns without any change in safety or liquidity per se. This is arguably the leading alternative and is not discussed. Bills outstanding is mentioned in footnote 18 as an unreported control, but maturity-specific supply is what matters.
- **The August 2011 downgrade.** S&P downgraded on August 5, 2011, three days after the breach date, and was on CreditWatch from July 14 — exactly the start of the 2011 window. Movements in U.S. CDS in July 2011 may reflect rating actions as much as debt-limit risk, and the downgrade would affect collateral haircuts and money fund eligibility. This should be explicitly handled.
- **The 2013 shutdown** as a separate macro shock affecting both risk appetite and money market flows.
- **Money fund behavior.** Both episodes saw documented outflows from government money funds; this is a supply-of-demand story for bills that operates independently of the safety/liquidity channel.

**External validity.** Two issues deserve discussion. First, the entire sample is at the ZLB with the Fed conducting large-scale asset purchases — both plausibly compress the money premium and its variation. Second, the paper's own Appendix A notes that 2015 and 2017 impasses were milder and that "operational features were adjusted so that market participants were better able to identify at-risk securities." If so, the 2011-versus-2013 contrast that the mechanism rests on may be a one-time historical feature. The authors should say what their framework predicts for 2015 and 2017 and, ideally, test it — extending the sample forward would be a natural and valuable addition, and would also address the small-number-of-episodes problem for inference.

---

## 9. Clarity, organization, and presentation

The writing is generally clear and the structure logical. Several issues:

**Substantive presentation problems**

1. **The abstract and title list two authors; the byline lists three.** Please fix.
2. **Significance-star conventions reversed** in all tables (see §6.2).
3. **Figures 1, 4, 5, 6, 7, 8, 9 have vertical axis labels rendered backwards** in this version ("noitcarF," "stnioP sisaB," "noitaiveD dradnatS"). Presumably a rendering artifact, but the figures as submitted are hard to read. Axis units should be stated in every figure.
4. **No standard errors or confidence bands on Figures 5, 6, 8, 9.** Given that these figures carry much of the paper's argument, this is a significant omission.
5. **Table 2, line 5, column 6**: the CUSIP bid-ask coefficient is 0.147 with SE 0.0133, implying t ≈ 11 — this is an order of magnitude tighter than neighboring estimates and looks like a typo. Please check.
6. **Equation (4) notation.** The dependent variable is written $\mu_{\widehat{c,t}}$; presumably $\hat{\mu}_{c,t}$ is intended. The relationship between Equations (3)–(4) and the resulting figures would benefit from a short, explicit algorithm box (steps 1–4) so readers can follow the decomposition.
7. **Section 5.2.2 is hard to follow** and, as noted, contains the paper's weakest logic. Consider restructuring: state the decomposition, state its assumptions (in particular that safety and liquidity contributions are additively separable — which the paper then denies), and report the results with uncertainty.
8. **Footnote 6** is important — the FOMC call suggests Treasury would have prioritized principal and interest — and belongs in the text, since it bears on whether investors should have feared a bill default at all.
9. **Footnote 23** on the specials market is doing real work (arguing that at-risk securities were not simply traded in specials) but reports volume patterns with no source, numbers, or table. Either document or drop.
10. **Section 3's discussion of the GAO quote** would be stronger with a page citation and a clearer statement of what GAO did and did not establish (survey of market participants versus transaction data).
11. **Typos:** "the the quantity" (p. 4); "soverign" (footnote 20); "foriegn" (footnote 18); "Treasusy" (Table 1); "persue" (footnote 23); "demonstrate" should be "demonstrates" (p. 20); "equilibriums" → "equilibria" (§6.2 heading); date-format inconsistency in Table 1 notes and figure labels.
12. **Appendix A's long Lew quotations** could be trimmed; the substantive point (a change in political tone after 2011) can be made in two sentences.

---

## 10. Summary of principal requests

**Essential**

1. **Cluster standard errors by date** (and ideally two-way by date and CUSIP) throughout; report the number of clusters. Re-assess which findings survive.
2. **Attach uncertainty to the decomposition** in Figures 5, 6, 8, 9, or reclassify them as descriptive.
3. **Fix or replace the Section 5.2.2 decomposition.** At minimum, remove the claim that non-additivity of two separately estimated, omitted-variable-biased components constitutes evidence for a tipping point. Consider the DN-based identification sketched in footnote 27 as an alternative.
4. **Clarify and document the bid-ask normalization** (variance vs. standard deviation; nature and date of the structural break) and show results with raw spreads and regime-specific coefficients.
5. **Use short-tenor U.S. CDS as the baseline safety proxy** and report those results in tables.
6. **Address supply effects, the August 2011 S&P downgrade, and the October 2013 shutdown** as alternative explanations, with specifications rather than footnotes.
7. **Distinguish information sensitivity from inventory-risk illiquidity**, or substantially soften the second contribution.
8. Fix the author-count discrepancy and the significance-star convention.

**Important**

9. Report window-length sensitivity for the impasse indicator.
10. Report the OIS coefficient's interpretation and robustness to alternative interpolation.
11. Add lag structure or Granger tests to support the safety-precedes-liquidity timing claim.
12. Document the 2013 change in repo collateral identification with a citation.
13. Show the unreported controls from footnote 18.
14. Discuss ZLB-period external validity; consider extending to 2015 and 2017.
15. Replace "pooling/separating equilibrium" language with terminology that matches the actual mechanism.

---

## 11. Overall assessment

The paper has a good idea, a well-chosen source of variation, and one clear methodological improvement over the prior debt-limit literature (the OIS benchmark). The descriptive facts in Figures 3, 4, 6, and 7 are informative and will be of interest to researchers and to the Treasury/Fed policy audience.

However, the paper currently over-claims relative to what the evidence can bear. The inference is not adjusted for the obvious cross-sectional dependence; the central decomposition is not a valid decomposition and is partly misinterpreted; the information-sensitivity interpretation is not identified against a simpler microstructure alternative; and the cross-episode contrast on which the most novel claim rests is confounded by several concurrent events and by a measurement change in the key liquidity variable.

These are addressable. A revision that (i) gets the inference right, (ii) either repairs or abandons the residual-based decomposition in favor of the DN-based approach, and (iii) reframes the information-sensitivity material as a suggestive interpretation rather than a test, would be a solid contribution suitable for a good field journal in finance or monetary economics. As a Fed working paper it is publishable in its current series, but I would recommend the authors not submit to a journal without addressing items 1–8 above.