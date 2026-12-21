# Referee Report

**Manuscript:** "Does Price Regulation Affect Competition? Evidence from Credit Card Solicitations" (Dou, Li, and Ronen, FEDS 2019-018)

---

## 1. Summary

The paper asks whether the CARD Act of 2009 weakened competition among credit card issuers. The Act restricts issuers' ability to raise interest rates on existing accounts.

The authors propose a measure of competition called "competitive responsiveness." It is the coefficient from regressing the annual change in an issuer's average offered go-to APR in a county on its competitors' lagged annual change in the same county. The data are Mintel/Comperemedia direct-mail solicitations, 2001–2016, for the six largest issuers.

Identification is a difference-in-differences design. Small business card offers, which the Act does not cover, serve as the control group. The coefficient of interest is the triple interaction ΔRateC_{t-1} × Consumer × Post (equation 2).

Main findings:
- **Baseline.** Before the Act, consumer-card issuers moved roughly 0.4 pp for each 1 pp lagged change in competitors' rates, relative to small business cards. This response falls by about 0.38 post-Act (Table 3B), i.e., to roughly zero.
- **Asymmetry.** The decline is concentrated in responses to competitors' rate *decreases* (Table 6).
- **Timing.** The decline appears in 2009–2010 and not in 2007–2008 (Table 7).
- **Heterogeneity.** It is larger in high-subprime counties (Table 8).
- **Placebos.** It is absent for non-rate terms (Table 5) and for recipient credit quality (Table 9).
- **Prices.** Offered-rate dispersion and "markups" (rate minus the 2-year Treasury) rose for consumer cards relative to small business cards (Table 10).

The authors conclude that the Act had an unintended anticompetitive effect.

The question is policy-relevant, and the solicitation data are a genuine asset. However, I have serious concerns about four things:
- whether the responsiveness coefficient measures competition at all;
- whether the county-level construction mostly captures noise and composition;
- the absence of time fixed effects, given the coincidence of the Post period with a flat prime rate;
- whether the small business control group is informative.

Several numerical claims in the text also do not match the tables. I detail these below.

---

## 2. Importance and Originality

The paper addresses an important gap. Prior CARD Act evaluations focus on:
- fees (Agarwal et al. 2015; Bar-Gill and Bubb 2012);
- credit supply (Han, Keys, and Li 2018; Debbaut et al. 2016);
- adverse retention and welfare (Nelson 2018).

They say little about strategic interaction among issuers. Using offer terms from solicitations to study the supply side of acquisition competition is sensible, since acquisition is where competition is most direct (Section 2.1).

The originality claim rests heavily on the new "competitive responsiveness" measure. That measure is also the paper's weakest conceptual link (Section 3 below). The contribution would be considerably stronger if the measure were grounded in a model, or validated against known episodes.

---

## 3. Conceptual Framework: Is Responsiveness a Measure of Competition?

**3.1 The mapping from reaction-function slope to competitive intensity is not established.**

The paper asserts (p. 2) that "if competition in the credit card market weakened, each issuer will dampen its responses to competitors' changes." Standard oligopoly theory does not deliver this monotone mapping:

- **Bertrand with differentiated products.** Best-response slopes depend on demand curvature and substitutability, not on conduct per se.
- **Perfect competition.** Prices co-move because they track common costs. A high "responsiveness" is then pass-through of common shocks, not strategic reaction.
- **Tacit collusion.** Under tacit coordination, firms closely follow one another's price moves, so high responsiveness could indicate *less* competition. Knittel and Stango (2003), which appears in the reference list but is never discussed, is directly relevant: regulation can create focal points that facilitate coordination.
- **The paper's own motivating citation.** Doyle and Snyder (1999) concerns information sharing among competitors. It is not a case where responsiveness proxies for competitive intensity.

The authors need a simple model of offered-rate setting with and without a repricing option. It should show:
- under what conditions the CARD Act lowers the slope of an issuer's response to rivals;
- why that slope change maps into lower consumer surplus or higher markups.

Without this, a decline in the coefficient is consistent with several stories that have different welfare implications.

**3.2 The proposed mechanism also predicts reduced pass-through of *all* shocks, not just rivals' moves.**

The argument on p. 3 is that losing the repricing option makes any rate reduction more costly, because it is a quasi-commitment. This logic applies equally to an issuer's response to:
- its own funding-cost shocks;
- risk shocks;
- index changes.

The finding may therefore reflect generally stickier offered rates (a pricing-technology effect, as in Nelson 2018) rather than weakened rivalry. A natural test is whether the Act also reduced issuers' responsiveness to non-strategic cost shifters, such as Treasury yields, funding costs, or local charge-off rates. If it did, the "competition" interpretation weakens considerably.

**3.3 Framing.**

The CARD Act does not regulate the level of prices; it restricts repricing of existing accounts. The title's "price regulation" will lead IO readers to expect price caps. I suggest reframing around "repricing restrictions."

---

## 4. Data and Measurement

**4.1 Are offered rates set at the county level?**

Large issuers generally price nationally by product and credit tier. County-level average offered rates therefore largely reflect *which* products and tiers are mailed to *which* recipients in a given county-year. They do not reflect county-specific pricing decisions.

If so, "issuer i responds to competitors' rate changes in county c" mainly captures co-movement in the composition of mailings and in national rate schedules. It is not local strategic interaction.

The authors should:
- document whether there is meaningful within-issuer, within-product, cross-county variation in offered rates;
- consider analyses at the issuer × product × credit-tier × time level, where strategic pricing plausibly happens.

**4.2 Strong signs that the county-year averages are dominated by noise.**

- **Volatility of changes versus levels.** Table 2 shows that the SD of annual changes in consumer offered rates (2.65 pre, 2.59 post) is as large as or larger than the SD of levels (2.44, 2.70). The text notes this (p. 14) without comment. For a persistent price, changes should be far less volatile than levels. Comparable volatility is what one expects when levels contain large transitory measurement or composition error.
- **Own-lag coefficient.** The coefficient on ΔRate_{t-1} is about −0.37 (Table 3), and about −0.44 at the quarterly level. This is close to the −0.5 implied by pure i.i.d. noise in levels.

This matters for identification. Classical measurement error in ΔRateC_{t-1} attenuates its coefficient toward zero. Any differential change in measurement error across groups or periods produces spurious changes in "responsiveness." Two such changes are plausible:
- Mail volumes collapsed in 2009–2010, so there were fewer offers per county-year.
- Small business offers are sparse: about 1,900 issuer-county-year observations in Table 2 versus over 42,000 for consumer cards.

The robustness check requiring at least 3 offers (Table 4, column 2) is a very weak threshold.

Please report:
- the distribution of offers per issuer-county-year, by group and period;
- results weighting by the number of underlying offers;
- results from a measurement-error-robust approach, e.g., split-sample instrumenting, using one random half of competitors' offers to instrument for the other half.

**4.3 Composition of the competitor average.**

ΔRateC_{t-1} is the change in the average across "the other five issuers" present in the county. The set of issuers mailing into a county changes from year to year, especially in the small business sample. As a result, ΔRateC_{t-1} mixes genuine rate changes with entry and exit of issuers into the average. Please construct competitor changes over a balanced set of issuers present in both periods.

**4.4 Sampling weights.**

Mintel weights are designed to make national totals representative. It is not obvious they are appropriate for county-level averages. Please show unweighted results.

**4.5 Measurement of the go-to rate post-Act.**

Post-Act solicitations commonly disclose APR *ranges*, depending on creditworthiness, and variable rates indexed to prime. How does Mintel record the go-to rate when a range is shown: the minimum, midpoint, or maximum? Did disclosure practices for consumer cards change around 2009–2010 in ways that do not apply to small business cards? Any differential change in how rates are disclosed would directly contaminate the DiD.

**4.6 Sample definition inconsistencies.**

- The text (p. 12) lists six issuers. The note to Table 1 lists five, omitting Discover.
- The text says counties must have at least two issuers "in a given year" (p. 13). The Table 1 note says "in at least one of these years."
- Which issuers actually appear in the small business sample? If American Express dominates small business mailings, the control group's issuer composition differs sharply from the treatment group's.

---

## 5. Empirical Strategy and Identification

**5.1 No time fixed effects, which is a critical omission.**

Equations (1)–(2) include a Post dummy but no year (or year × product) fixed effects, and no issuer or county effects. The pre-period (2001–2009) features large common swings in the rate environment:
- the 2001–2003 easing;
- the 2004–2006 tightening;
- the 2007–2008 easing.

From December 2008 to December 2015, the prime rate was essentially fixed. This almost exactly spans the Post period.

Many card APRs are indexed to prime. Lagged competitor rate changes therefore co-move with an issuer's own changes in the pre-period because of persistent common index movements. That co-movement mechanically disappears when the index is frozen.

The authors might respond that small business cards are also prime-indexed, so the triple difference handles this. That defense requires small business cards to have had the same pre-period exposure to the common component. Yet the small business pre-period responsiveness is approximately zero (−0.026, Table 3B). This suggests the control group either does not share this common component or is too noisy to detect it (Section 4.2).

At a minimum, the authors should:
- add year × Consumer fixed effects (ideally year × issuer × Consumer), so that responsiveness is identified from cross-county variation in competitor moves relative to the national common component;
- show responsiveness to competitors' moves *net of* changes in the prime rate or Treasury yields;
- show whether the results survive in the pre-period subsample with high versus low index volatility.

**5.2 The control group carries little identifying information.**

In Table 3B:
- Small business responsiveness is about zero both pre (−0.026) and post (−0.026 − 0.030).
- Consumer responsiveness goes from 0.406 to about 0.

The DiD estimate (−0.380) is therefore essentially identical to the single-difference estimate in Panel A (−0.409). The "control" does not move and plausibly cannot move, given attenuation.

A control group whose outcome is a precisely or imprecisely estimated zero throughout does not help rule out time-varying confounders. The confounders of concern are the financial crisis, the ZLB, Dodd-Frank, the CFPB's creation, and post-crisis shifts in risk-based pricing. The authors should acknowledge this frankly and find additional sources of variation, for example:
- cross-issuer variation in exposure to the repricing restriction, such as pre-Act reliance on penalty or risk-based repricing (Levitin 2011 and Nelson 2018 suggest heterogeneity);
- variation in the pre-Act share of balances subject to repricing.

**5.3 Validity of small business cards as a control.**

Beyond Agarwal et al. (2015), the paper offers little evidence that small business card pricing is a valid counterfactual over 2007–2012. Concerns include:
- Small business borrowers were hit differently by the recession.
- Small business card portfolios are more concentrated.
- Small business cards are underwritten partly on business credit.

The authors should also discuss whether some issuers voluntarily extended CARD Act-style protections to small business cards. The Federal Reserve Board (2010) report in the reference list addresses the small business card market and could be used here. Spillovers would bias toward zero, but they also complicate interpretation of the null placebo results.

The balance tests in Table 2, Panel C, compare *changes* in recipient demographics. Changes have high variance and low power, and household income differs at p = 0.06 pre-Act. Comparing levels, and comparing how differences in levels evolve, would be more informative.

**5.4 Timing of Post.**

The Act was signed in May 2009, with key provisions effective in August 2009 and February 2010. The Fed's final rules were adopted in December 2008.

Coding 2009 as pre-period is defensible. However, Table 7 shows effects in 2009, so the baseline Post estimates are contaminated by treated observations in the "pre" period. More importantly, 2008–2009 is the peak of the financial crisis. Separating the Act from the crisis is the central identification challenge, and the paper does not engage with it beyond the control group.

**5.5 Inference.**

Standard errors are clustered by county. The identifying variation in ΔRateC_{t-1} is, however, likely largely common across counties within a year, especially if pricing is national. With 16 years, the effective number of independent observations may be very small, and county clustering will substantially overstate precision.

Please report:
- two-way clustered standard errors (county and year), and/or issuer × year clustering;
- wild-cluster bootstrap p-values given the small number of time clusters;
- some accounting for the generated-regressor nature of ΔRateC_{t-1}, whose construction shares offers across observations of different issuers in the same county-year.

**5.6 Lagged-change specification.**

Why should an issuer respond only to competitors' *previous-year* change, rather than contemporaneously? With annual data, most strategic responses would occur within the year. The quarterly MSA analysis (Table 4, column 5) offers the most relevant timing, and there the results are much weaker:
- pre-period consumer responsiveness of 0.084 versus 0.36–0.46 annually;
- a triple interaction of −0.090 (p < 0.05) versus −0.29 to −0.38.

This large discrepancy deserves discussion rather than being reported as confirmation. If strategic responses happen at high frequency, the annual coefficients are not capturing them. In that case, the annual results likely reflect persistence of common annual movements.

---

## 6. Do the Results Support the Conclusions?

**6.1 Misstatements of magnitude.**

- **Size of the decline.** The Introduction (p. 4) says responsiveness was "about one half of a percentage point" and "decreases by about 40 percent after the implementation of the Act." Table 3 implies a decline of about 0.38 from about 0.41, i.e., roughly 90–100 percent, to essentially zero (as Section 4.1, p. 19, correctly states). "40 percent" appears to confuse 0.4 pp with 40 percent.
- **Units.** "One percent" and "percentage point" are used interchangeably throughout.

**6.2 The asymmetry result (Table 6).**

The paper's interpretation rests on one coefficient being significant (decreases: −0.672) and the other not (increases: −0.066, se 0.100). This is not a test of asymmetry.

Implied consumer responsiveness to *increases* also falls, from about 0.20 to about 0.03, which is proportionally large. Please report a formal test of equality between the two triple interactions.

The economic-magnitude calculation (p. 22: "about 1.3 percentage point higher") multiplies the coefficient by the *conditional* mean of negative competitor changes. This is a one-period effect conditional on competitors cutting rates. It is not an unconditional or cumulative effect on rate levels, and it ignores the strong own-lag mean reversion. It should be reworked, e.g., via the implied dynamic response, or removed.

**6.3 Dynamic effects (Table 7).**

There are several problems.

- **Significance overstated.** The text states the 2009, 2010, and post-2010 triple interactions are significant "at p < 0.01." The table shows −0.395* (p < 0.10), −0.545** and −0.403** (p < 0.05).
- **Pre-trends not ruled out.**
  - The 2007 triple interaction is −0.324 (se 0.302). This is comparable in size to the post-period estimates, and its label in the table omits "× Consumer."
  - The test has very low power to reject pre-trends. "Not significant" is not evidence of parallel trends here.
- **Unstable control group.**
  - The base-period (2001–2006) small business responsiveness to decreases is 0.353**, very different from Table 6 (−0.098).
  - Small business responsiveness then drops significantly in 2007 and 2008 (−0.524**, −0.507**).
- **Specification unclear.** Equation (5) still includes Post CARD, and it is unclear whether year main effects are included. R² jumps from 0.158 to 0.225 relative to Table 6, which suggests more than interaction terms were added. Please clarify.

An event-study figure with confidence intervals, a clearly defined reference period, and year × group fixed effects would be far more convincing.

**6.4 Subprime heterogeneity (Table 8).**

- **Weak differential.** The differential is significant only at 10% (p = 0.095).
- **Driven partly by the control group.** The Δ-RateC × Post coefficient for *small business* cards also differs across subsamples (−0.068 vs. 0.328, p = 0.061). Part of the triple-difference gap is driven by control-group behavior in high-subprime counties.
- **Wrong population.** The partition uses the county population's subprime share, not recipients' credit quality.
- **Inconsistent description.** The table note says "above (below) the sample median" while the text says top and bottom quartiles. The observation counts (about 11,200 each) are consistent with quartiles.

**6.5 Placebo on other terms (Table 5).**

This test is less clean than presented, for two reasons.

- **The terms are not unregulated.** The Act is not "silent" (p. 20–21) on introductory rates, which must last at least six months, or on some first-year fees, which are subject to limits relative to the credit limit.
- **There is no pre-period responsiveness to lose.** Consumer pre-period responsiveness for these terms is essentially zero (e.g., rewards: −0.031 − 0.016; annual fee presence: −0.048 + 0.023), except intro-rate presence (0.091). A null post-Act change is uninformative when there is no responsiveness to begin with. Binary presence indicators may also be poorly suited to measuring strategic reaction.

Additionally, equation (3) uses ΔRateC in the Post interactions where ΔVarC is presumably intended. The text promises five metrics but lists four.

**6.6 Recipient credit quality (Table 9).**

This test is nearly uninformative.

- **Almost no pre-period.** Scores are available only from 2007. Constructing ΔVarC_{t-1} requires data from t−2, so the first usable observation is 2009. With Post = 2010–2016, the "pre" period is essentially a single, partially treated year. Please clarify how many pre-period observations exist.
- **Unusual threshold.** VantageScore < 700 is an unusual subprime cutoff.
- **The test does not target the alternative.** The concern is that issuers' target pools diverged after the Act. The appropriate checks would be:
  - whether cross-issuer dispersion in recipient credit quality within county-years increased;
  - whether the main result survives controlling for recipients' credit scores, or computing rates within score bins, over 2009–2016.

**6.7 Price dispersion and markups (Table 10).**

- **The "markup" adds nothing beyond a rate-level DiD.** It subtracts the same Treasury yield from both groups, so the DiD on "markups" is simply a DiD on rate levels. The large Post coefficient (4.75) mostly reflects the collapse in Treasury yields.
- **Higher rates do not identify reduced competition.** A relative increase in consumer offered rates is the direct prediction of the loss of the repricing option. With less ability to reprice, issuers rationally charge higher up-front rates to cover risk (Nelson 2018). This is distinct from a reduction in competition. Charge-off and risk dynamics also differed between consumer and small business portfolios post-crisis. The evidence therefore cannot distinguish "reduced competition" from "risk-based pricing of a lost option."
- **Dispersion measure is mechanically tied to offer counts.** Dispersion is measured as the max-minus-min rate offered to the same consumer in a year, which depends on how many offers the consumer receives. Offer counts changed sharply post-Act and differ across groups. Please control for the number of offers or use a variance or IQR measure. It is also unclear how this is computed for small business recipients, and why N = 260,831 here versus 64,496 for markups.
- **Overstated conclusion.** The statement that "reduced competition as a result of the Act eventually led to... higher prices" (p. 26) is not established by this regression.

---

## 7. Alternative Explanations to Address Directly

1. **Disappearance of common index movements** during the ZLB / flat-prime period (2009–2015). See Section 5.1.
2. **Differential measurement error** from falling offer counts post-crisis and sparse small business data. See Section 4.2.
3. **Shift to variable-rate or range pricing** post-Act, which changes what the "go-to rate" captures. See Section 4.5.
4. **Generalized pricing rigidity** rather than strategic effects: test responsiveness to non-rival cost shifters. See Section 3.2.
5. **Financial-crisis effects** on consumer-card risk relative to small business cards, and post-crisis capital constraints.
6. **Other contemporaneous regulation** (Dodd-Frank, CFPB supervision from 2011) that applied differentially to consumer products.
7. **Changes in issuer mix** within counties over time, especially in the small business sample.

---

## 8. Relationship to the Literature

The paper cites the relevant CARD Act literature well. Several highly relevant works appear in the reference list but are never engaged in the text:
- Knittel and Stango (2003) on regulation and tacit collusion;
- Stango (2000, 2003) on competition, pricing, and strategic responses to regulatory threat;
- Calem, Gordy, and Mester (2006) on switching costs and adverse selection;
- Kerr and Dunn (2008) on search;
- Mester (1994) on rate stickiness.

Knittel and Stango is particularly important because it implies that co-movement of rates can indicate *coordination*. A discussion of how the paper's reduced-form findings relate to Nelson's (2018) structural estimates, beyond footnote 4, would also help. In particular, are the magnitudes in Table 10 consistent with Nelson's predicted price effects absent any change in conduct?

Minor citation issues:
- Grodzicki 2014 in the text vs. 2015 in the references;
- "Jambulapati and Stanvis" typo (pp. 5, 23);
- Firestone's journal name ("Journal of Credit Money and Banking");
- the year and journal details for Agarwal et al. (2006);
- "Shrounded" in Gabaix and Laibson.

---

## 9. Presentation and Clarity

- **Section numbering and roadmap.**
  - Section 2 has two subsections numbered 2.1.
  - The roadmap on p. 15 refers to Section 4.7, which does not exist.
  - The text says "Five sets of tests... Sections 4.2–4.6."
- **Equation (6).** The text refers to vector X while the equation uses Z.
- **Table 2.**
  - The notes mention "mail volume," which does not appear in the table.
  - Panel C reports p-values as percentages.
  - The note claims no significant differences, which contradicts the income difference (p = 0.06) noted in the text.
- **Terminology.** Δ+RateC and Δ-RateC are called "indicators" but are continuous truncated variables.
- **Variable definitions.** Please report summary statistics for ΔRateC_{t-1} by group and period, and the number of competitors underlying each average.
- **Figures 1–2.** Binned scatter plots with confidence bands would be more informative than raw scatter plots of tens of thousands of points.
- **Typos.** "contractural," "oligololy," "implement of the CARD Act," "sshaShare" in Table 8, and truncated standard errors in Table 8, column 2.
- **Data description.** Section 3.1 should explain how offers with APR ranges and variable rates are coded, and how small business offers are identified in Mintel.

---

## 10. Overall Assessment

**Strengths:**
- an important and under-studied question;
- valuable proprietary data on the supply side of the market;
- an intuitive asymmetry prediction (decreases versus increases) tied to the specific provision of the Act;
- a commendable effort to probe mechanisms through heterogeneity, placebos, and outcome effects.

**Weaknesses.** In its current form the paper does not convincingly establish its central claim, for four reasons.
1. The responsiveness coefficient is not shown to measure competitive intensity.
2. The county-level construction appears dominated by noise and composition.
3. The specification omits time fixed effects precisely when the common rate environment changed most dramatically.
4. The control group is essentially uninformative, since its estimated responsiveness is near zero throughout.

Several textual claims also overstate the tables, notably the "40 percent" figure, the p < 0.01 claims in Section 4.4, and the 1.3 pp magnitude.

**Recommendation: Major revision.** A revised version should:
1. provide a simple model linking reaction-function slopes to conduct under repricing restrictions;
2. include year × group (and issuer) fixed effects and net out index movements;
3. address measurement error and competitor-composition issues, e.g., split-sample IV and balanced competitor sets;
4. use inference robust to common time shocks;
5. present a proper event study with year × group effects;
6. test pass-through of non-strategic cost shocks to separate "stickiness" from "competition";
7. reconsider the interpretation of Table 10 in light of the direct option-value channel;
8. correct the numerical and presentational inconsistencies.

If the main result survives the fixed-effects and measurement-error checks, the paper could make a useful contribution to the CARD Act evaluation literature.