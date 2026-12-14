# Referee Report

**Manuscript:** "Does Price Regulation Affect Competition? Evidence from Credit Card Solicitations"
**Authors:** Yiwei Dou, Geng Li, Joshua Ronen (FEDS 2019-018)

---

## 1. Summary of the Paper

The paper asks whether the CARD Act of 2009 — which restricted credit card issuers' ability to reprice existing balances — had the unintended consequence of weakening competition among issuers. The authors propose a novel reduced-form measure of competition, which they call "competitive responsiveness": the coefficient from regressing the annual change in an issuer's county-average offered purchase APR on the lagged annual change in the county-average APR offered by its five largest rivals.

Using Mintel/Comperemedia direct-mail solicitation data for 2001–2016 for the six largest issuers, and using small business card offers (not covered by the Act) as a control group, the authors estimate a difference-in-differences specification (equation 2). The headline result (Table 3, Panel B, col. 3) is that pre-Act responsiveness for consumer cards was 0.432 and fell by 0.380 — roughly 88%, not the "about 40 percent" claimed in the abstract and introduction (see comment 9.1 below) — after the Act.

Extensions show: (i) the decline is concentrated in responses to rivals' rate *decreases* (Table 6); (ii) no divergent pre-trends in 2007–2008, with effects appearing in 2009 (Table 7); (iii) larger declines in high-subprime-share counties (Table 8); (iv) no analogous decline in responsiveness on introductory rates, rewards, or annual fees (Table 5); (v) no change in responsiveness with respect to recipients' credit quality (Table 9); and (vi) increased offered-rate dispersion and markups over the two-year Treasury (Table 10).

---

## 2. Overall Assessment

The research question is important and the data are genuinely valuable. The paper's use of solicitation-level supply measures is a real asset, and the small-business-card control group is a sensible and now-established design in this literature (following Agarwal, Chomsisengphet, Mahoney, and Stroebel 2015). The battery of falsification and heterogeneity tests is reasonably comprehensive by the standards of applied work in this area.

However, I have serious reservations that, in my judgment, currently prevent the paper from supporting its central claim — that the CARD Act *reduced competition*. The core problems are (a) the absence of any theoretical or empirical justification for interpreting the "competitive responsiveness" coefficient as a measure of the intensity of competition; (b) a likely severe attenuation/mechanical bias arising from measurement error in the thin small-business sample and from the construction of the lagged competitor variable; (c) an unaddressed alternative explanation based on the well-documented level shift in consumer APRs and the compression of *variation* in offered rates after the Act; and (d) the price-dispersion/markup results in Section 5, which I do not believe are identified as stated. I elaborate below.

My recommendation is **major revision** if the target is a good field journal (e.g., *Journal of Money, Credit and Banking*, *Journal of Banking and Finance*, *Journal of Financial Intermediation*). For a top-five or top field outlet (*RFS*, *JF*, *AEJ: Applied*), the conceptual gap described in Section 4 would need to be closed with a model, and I am skeptical this is achievable within the current framework.

---

## 3. Importance and Originality

**Strengths.** The cost-benefit accounting of the CARD Act is an active and policy-relevant debate (Agarwal et al. 2015; Han, Keys, and Li 2018; Nelson 2018; Debbaut, Ghent, and Kudlyak 2016). Adding a competition channel is a legitimate and novel contribution in principle. The Mintel solicitation data are underused and the paper's aggregation at the issuer–county–year level is a creative way to construct a rival-response object.

**Concerns.** The claim to originality rests heavily on the "competitive responsiveness" measure, which the authors describe as "intuitive and theoretically appealing" (p. 2) and "a new, appealing measure of competition" (p. 7). Intuition is not enough. The paper cites Doyle and Snyder (1999) and Li (1985) as precedent, but those papers study information sharing and quantity coordination in Cournot settings, where the sign and magnitude of best-response slopes have specific structural interpretations. The mapping from those results to a reduced-form coefficient on lagged rival county-average APRs in a differentiated-product credit market with search frictions is asserted rather than derived. Grodzicki (2015, 2017) — cited by the authors — has already built structural models of credit card competition using similar data; the paper does not explain why a reduced-form response coefficient is preferable, nor does it benchmark its measure against any established competition metric (markups, pass-through of cost shocks, entry, switching rates).

---

## 4. Validity of the Conceptual Argument (Most Serious Issue)

**4.1 The sign of the response coefficient is not a measure of competition intensity.** In standard oligopoly pricing models with strategic complements, the slope of the best response function is determined by demand curvature and substitutability — not monotonically by "how competitive" the market is. In the limit of perfect competition, prices equal marginal cost and do *not* respond to rivals' prices at all; the response coefficient goes to zero. In pure monopoly the coefficient is also zero (no rivals). Positive response coefficients are a feature of *imperfect* competition. A decline in the estimated coefficient is therefore consistent with (i) less competition, (ii) *more* competition (prices pinned closer to cost), (iii) a change in the degree of product differentiation, (iv) a change in demand elasticity, or (v) a change in the informational environment. The paper never confronts this ambiguity. The verbal argument on pp. 2–3 — that repricing restrictions raise the cost of matching a rival's rate cut — is plausible as a statement about the *cost of price matching*, but "reduced price matching" and "reduced competition" are not the same object, and in some models they move in opposite directions.

**Recommendation:** Write down even a simple two-period model with switching costs, a repricing constraint, and heterogeneous credit risk, and show that (a) the best-response slope declines when the constraint binds, and (b) consumer surplus falls. Without (b), the welfare language throughout ("adverse effects on consumers," p. 27) is unsupported.

**4.2 The asymmetry prediction is not derived.** The paper argues (Section 4.3) that the Act should reduce responsiveness to rivals' rate *cuts* but not *increases*. The intuition is that a low offered rate cannot later be raised. But by the same logic, the Act also makes *increases* less attractive in a different way: an issuer that follows a rival upward may lose new-account share and is subject to the §101(c) periodic re-evaluation requirement (footnote 6). More importantly, the introductory-rate exemption noted on p. 9 ("except when the prior rate was an introductory rate") is a substantial loophole; Table 2 Panel A shows the share of consumer offers with introductory rates rose from 58% to 83% post-Act. If issuers shifted toward introductory-rate structures precisely to preserve repricing flexibility, the mechanism the paper posits should be *weaker* post-Act, not stronger. This tension deserves direct treatment.

**4.3 Offered rates on new accounts versus repricing of existing accounts.** The Act constrains repricing of *existing* balances, and constrains increases on new transactions only in the first year. The paper's outcome is the *offered* go-to rate on *new* solicitations. The link runs through issuers' anticipation that a low go-to rate today is harder to raise tomorrow. This is a reasonable channel, but it is an inference about issuer expectations that is nowhere tested. A more direct test would examine whether issuers that relied more heavily on repricing pre-Act (measurable in, e.g., Y-14M or CCP data, or proxied by subprime share as in Table 8) exhibit larger declines — the Table 8 partition is a start, but the heterogeneity is measured at the county rather than issuer level, and the difference is significant only at 10% (p = 0.095).

---

## 5. Data and Measurement

**5.1 The small business control group is very thin.** Table 2 reports 1,008 pre-Act and 890 post-Act issuer–county–year observations for small business cards, against 24,565 and 18,046 for consumer cards. Table 1 indicates only 28,625 small business offers across ~317 counties. This means that many small-business cell averages are constructed from a handful of underlying offers — possibly one or two. The constructed regressor $\Delta Rate^C_{t-1}$ for the control group is therefore measured with large error, which will *attenuate* $\gamma_2$ and $\gamma_4$ toward zero. Since the coefficient of interest $\gamma_5$ is a difference of differences involving these attenuated control-group coefficients, differential measurement error across treatment and control is a first-order threat, not a nuisance. The robustness check in Table 4 col. 2 (counties with ≥3 offers) is helpful but the threshold of three is very low, and the check does not report how many *small business* offers per cell. Please report the distribution of the number of offers per issuer–county–year cell separately for consumer and small business cards, and show robustness to much stricter thresholds (≥10, ≥20). Better still, implement an errors-in-variables correction or an instrumental-variables approach (e.g., split the rival offers into two random halves and instrument one half-average with the other).

**5.2 The reported "40 percent" decline appears inconsistent with the estimates.** Page 4 states responsiveness "decreases by about 40 percent," and the abstract echoes this. But p. 18–19 correctly states that 0.432 falls by 0.380 "to essentially zero." These cannot both be right. Please reconcile; the abstract and introduction appear to substantially understate the estimated magnitude, which is itself a red flag — a near-total elimination of price matching within a year of the Act is a very large effect and invites suspicion of a mechanical driver.

**5.3 Composition of the Mintel sample.** Mintel relies on voluntary panelist forwarding of mail. Respondents who received *and were interested in* an offer detach the response portion and forward the remainder (p. 11). The paper should discuss whether selection into forwarding varies over time and differentially between consumer and small business mail (small business owners may be systematically different panelists). The covariate balance table (Panel C) addresses recipient demographics but not response propensity. Note also that Panel C reports a significant pre-period difference in household income changes (p = 0.06) and several other differences of economically non-trivial size with p-values in the 0.11–0.22 range, which given the small control sample is weak evidence of balance rather than strong.

**5.4 Rate levels versus rate changes.** Table 2 Panel A shows consumer APRs rose from 11.50% to 14.85% (+3.36 pp) while small business APRs rose from 11.02% to 13.21% (+2.19 pp). The standard deviation of consumer APR *changes* is essentially unchanged (2.65 → 2.59), but the composition shifts: mean change moves from +0.20 to +0.44. A key omitted diagnostic: what happened to the *cross-issuer dispersion* of $\Delta Rate^C$ within county-years? If post-Act rate changes became more synchronized across issuers (e.g., all issuers repricing up in 2009–2010 in response to the Act itself and to the crisis), then the within-county-year variation in $\Delta Rate^C$ collapses and $\gamma$ is estimated off very little signal, again mechanically attenuating the coefficient. This is a plausible and important alternative explanation that the paper does not address.

**5.5 Missing variable definitions.** Table 2 Panel A lists "Have rewards program?" with means of 69.6 and 79.1 but no "(%)" label, while other rows carry it. "Annual fee amount" of 58.4 pre-Act is presumably conditional on having a fee — please clarify. Equation (3) text says $\Delta Var_t$ is "any one of the five metrics" but then lists four. Table 8's note says "High (low) means above (below) the sample median" while the text and title say top/bottom quartiles — please fix.

---

## 6. Empirical Strategy, Identification, and Inference

**6.1 Mechanical bias from the lagged-dependent-variable / rival-average structure.** The specification includes $\Delta Rate_{t-1}$ (own lag, coefficient ≈ −0.37, strongly significant) and $\Delta Rate^C_{t-1}$ (rival lag). Because own and rival changes are drawn from a common county-year process, and because $\Delta Rate$ is a first difference of a noisy average, classical measurement error in the *level* of the county-issuer average induces negative serial correlation in $\Delta Rate$ and positive correlation between own current changes and rival lagged changes to the extent that common county shocks are present. The large negative coefficient on the own lag is consistent with both mean reversion *and* measurement error in levels. Any change in the amount of sampling noise between pre- and post-periods (and Mintel mail volumes did change dramatically around the crisis — consumer solicitation volume collapsed in 2008–2009) will change these coefficients mechanically. A placebo test using *randomly assigned* rival groups (i.e., pairing issuer $i$ in county $c$ with the rival average from a randomly drawn different county) would be very informative: if the "responsiveness" coefficient and its post-Act decline appear in placebo pairings, the result is mechanical.

**6.2 Absence of fixed effects.** Equations (1)–(6) appear to include no issuer, county, or year fixed effects. The pooled specification identifies $\gamma_5$ off a single Post dummy interacted with Consumer. This means:
- The 2008–2009 financial crisis, which hit consumer and small business credit very differently, is absorbed only through county unemployment and HPI controls.
- Issuer-specific pricing strategies (Capital One vs. American Express have very different business models and very different exposure to the Act) are unmodeled. Issuer × Consumer fixed effects, and ideally issuer × year fixed effects, seem essential.
- County × year fixed effects would be feasible in the restricted sample of Table 4 col. 1 (counties with both card types) and would absorb all local demand shocks. This should be the paper's preferred specification.

**6.3 The event-study is not a clean pre-trend test.** Table 7 (equation 5) is described as testing pre-trends, but the omitted category pools *all* years through 2006 into the baseline, and the year dummies start in 2007. With a 2001–2016 sample there is no reason to omit 2001–2006 from the dynamics. Moreover, Table 7 shows the *level* terms $\Delta^-Rate^C \times Year_{2007}$ and $\times Year_{2008}$ are significantly negative (−0.524, −0.507, both p<0.05), i.e., there *are* pre-Act changes in responsiveness affecting both groups; the identifying claim rests on the triple interactions being insignificant in 2007–2008 (−0.324, s.e. 0.302; −0.147, s.e. 0.221). These are imprecise nulls, not evidence of parallel trends: the 2007 point estimate is nearly as large as the 2009 estimate (−0.395) with a standard error 50% larger. Please plot the full event study with confidence intervals and report a joint test of pre-period coefficients.

**6.4 Interpretation of 2009 "anticipation."** The text (p. 5, p. 23) argues the 2009 effect reflects anticipation of the Act plus the Fed's December 2008 rules. This is plausible but is also exactly when the crisis was most acute and when issuers were repricing en masse and slashing solicitation volume. Because 2009 is coded as pre-period in the baseline Post dummy (2010–2016) but shows a significant effect in Table 7, the authors should show results treating 2009 as excluded or as a separate transition year in the baseline.

**6.5 Inference.** Standard errors are clustered by county (or MSA). With treatment defined at the year × card-type level, and with a single treatment date, the effective number of clusters for the key variation is small. Two-way clustering by county and year, or wild cluster bootstrap by year, would be reassuring. Also, given that the outcome is a county-average constructed from weighted survey data with cell sizes varying by orders of magnitude, weighted least squares (weighting by cell size) or a precision-weighted estimator would be more efficient and less sensitive to noisy small cells; please report.

**6.6 The Table 6 magnitude calculation is problematic.** On p. 22 the authors compute "an issuer's offered interest rates to consumers are about 1.3 percentage point higher (−0.672 × −1.914%)." This multiplies a *response coefficient* by the *conditional mean of negative rate changes* to obtain a level effect. That calculation is not valid: the response coefficient describes a one-period partial adjustment within a dynamic system that also includes a strongly mean-reverting own lag (−0.37). The long-run level implication requires solving the dynamic system, and even then only for a counterfactual path of rival rates. As written, the number is not interpretable, and it is not consistent with the levels in Table 2 Panel A (consumer APRs rose 1.17 pp *more* than small business APRs, not 1.3 pp, and virtually all of that could be crisis-driven repricing). I would delete or fully rederive this calculation.

---

## 7. Section 5 (Dispersion and Markups) — Not Identified as Written

I have the most serious reservations about Table 10.

**7.1 The markup measure is not a markup.** "Markup" is defined as the county-year average offered APR minus the two-year Treasury yield (p. 25). This is a *spread over a risk-free benchmark*, not a markup over marginal cost. Credit card marginal cost includes expected default losses, funding spreads over Treasuries, and operating costs — all of which moved enormously between 2001–2007 and 2010–2016, and all of which moved *differentially* for consumer versus small business portfolios during and after the crisis. The coefficient on Post CARD alone is +4.753, i.e., the measured "markup" rose by nearly 5 percentage points for small business cards — which is obviously not a competition story but a reflection of collapsing Treasury yields. The DiD coefficient of +0.695 is then a difference of two objects each dominated by unmeasured cost movements. Unless the authors can construct issuer-portfolio-specific cost measures (charge-off rates by segment are available in Call Report / Y-14 data), I do not think this result should be presented as evidence on markups.

**7.2 Dispersion result has the wrong sign on the main effect and an unclear unit of observation.** Offered rate dispersion is defined as "the difference between the maximal and the minimal offered rates to the same consumer in a year" (p. 25), implying the unit is a consumer-year (N = 260,831). But the controls are county-level and the Consumer dummy varies at the offer level. A consumer who receives both a personal and a small business offer is presumably rare; how is $Consumer$ defined for a consumer-year observation? Is the dispersion computed within card type? Please clarify precisely. Also note Post CARD loads at −1.511, i.e., small business dispersion *fell* by 151 bp while consumer dispersion fell by 74 bp — dispersion fell in both groups. Framing this as "the Act increased price dispersion" (p. 26) is misleading.

**7.3 Direction of inference.** Greater dispersion is not unambiguously evidence of less competition; the theoretical literature (including Gerardi and Shapiro 2009, cited by the authors) delivers ambiguous predictions, and search-theoretic models (Burdett–Judd style) generate dispersion *because* of competition. The paper asserts the interpretation rather than defending it.

---

## 8. Robustness, Alternative Explanations, and External Validity

**Strengths.** I want to credit the authors for several genuinely useful checks: the placebo on non-rate terms (Table 5), which is the single most persuasive piece of evidence in the paper; the recipient-credit-quality responsiveness test (Table 9); the five alternative samples (Table 4); and the quarterly MSA analysis.

**Remaining concerns.**

1. **Compositional shift in the offer portfolio.** Table 2 Panel A shows a dramatic shift in consumer offers toward introductory rates (58% → 83%) and higher annual fees ($58 → $85). If the product became a bundle in which the go-to rate is a less important competitive margin, responsiveness *on the go-to rate* would fall without any change in overall competition. Table 5 shows no change in responsiveness on intro rates, but the relevant test is whether responsiveness on a *composite* price (e.g., expected effective APR over the first two years, or go-to rate net of fees) declined. This is the most important alternative explanation and it is not addressed.

2. **Table 4 col. 5 (quarterly) is much weaker.** The triple interaction falls to −0.090 (s.e. 0.036, p<0.05) from −0.380 at the annual level, and the pre-Act consumer responsiveness is only 0.084. The authors present this as confirmatory, but a tenfold drop in magnitude when moving to quarterly frequency suggests the annual result may be driven by low-frequency common trends rather than genuine strategic response. This deserves discussion, not a one-line "we continue to find robust results" (p. 4).

3. **Other concurrent regulation.** The Act's provisions were phased in through August 2010; the Dodd-Frank Act and the creation of the CFPB (2010–2011) also affected consumer but not small business cards; the Fed's Regulation Z amendments and the ability-to-pay requirements bind consumer cards only. The paper's design cannot separate the CARD Act's *repricing* provisions from this bundle. The Table 5 placebo partly helps, but late/over-limit fee provisions of the Act itself are consumer-only and are excluded from the placebo set (footnote 3), which weakens the placebo's logic.

4. **Small business cards as a control group.** Agarwal et al. (2015) used small business cards for *fee* outcomes. Here the control group must satisfy a stronger condition: that the *strategic pricing game* among issuers in the small business segment would have evolved in parallel to the consumer segment absent the Act. Small business credit was hit exceptionally hard in 2009–2011, and several issuers (notably Advanta) exited entirely. The composition of the six-issuer small business offer set may have changed materially. Please document issuer-level mail volumes by segment over time.

---

## 9. Clarity, Organization, and Presentation

The paper is generally readable but requires careful editing.

1. **Inconsistent headline magnitude** (40% vs. ~88%) — see 5.2. This must be fixed.
2. **Section numbering errors.** Section 4's roadmap (p. 15) refers to "Section 4.7" for the recipient-credit-quality test, which is actually Section 4.6; Section 4.3's content is described before Section 4.2 in the roadmap ordering; text on p. 20 promises "Five sets of tests... in Sections 4.2-4.6" but that is five subsections covering four distinct tests plus dynamics.
3. **Equation (3)** has $\Delta Var$ in the first three terms but reverts to $\Delta Rate$ in the interaction terms $\gamma_4$ and $\gamma_5$ — presumably a typo, but as written the equation is incoherent. Same issue in equation (4)/(5) notation.
4. **Equation (6)** defines the control vector as $\theta Z$ in the equation but the text refers to "the vector X."
5. **Equations are rendered with corrupted characters** throughout (e.g., "∆ܴܽݐ݁") — a font/encoding problem that must be fixed.
6. **Table 8** column headers are garbled ("Low Subprime sshaShare"), standard errors are truncated to two digits ("0.00", "0.15"), and the note contradicts the title (median vs. quartiles).
7. **Table 7** lists two rows labeled $\Delta^-Rate^C_{t-1} \times Year_{2007}$ (the second should presumably be $\times Consumer$).
8. **Table 1 note** lists five issuers ("American Express, Bank of America, Capital One, Chase, and Citigroup") but the text says six (Discover is omitted).
9. **Table 5** header reads "ΔVart = ΔHave Intro ΔVart = ΔHave Rewards..." — formatting is broken.
10. **Table 10** row label truncated ("Offer recipients' demographic and socioeconomic h").
11. **Typos:** "contractural" (p. 8), "Brito and Hartley (1995) and Calem and Mester (1995) argues" (p. 9), "Jambulapati and Stanvis" vs. "Stavins" (pp. 5, 23 vs. references), "oligololy" in the Li (1985) reference, "Shrounded" in the Gabaix–Laibson reference, stray space in "in a given county ." (p. 4), "Journal of Credit Money and Banking" for Firestone (should be *Journal of Money, Credit and Banking*).
12. **Figures 1 and 2** are described but the scatter plots as reproduced contain no visible axis labels or values in the manuscript provided; I cannot evaluate them. Please ensure axes, scales, and sample sizes are labeled, and consider binned scatter plots, since raw scatters of ~44,000 points with 1,900 control observations will be visually dominated by the treatment group.
13. **Table 3 Panel A** is presented as a stepping stone but is essentially uninformative given the crisis; consider relegating to an appendix.

---

## 10. Summary of Principal Recommendations

**Essential:**
1. Provide a formal model linking the repricing constraint to the best-response slope *and* to consumer welfare, or substantially retreat from the "reduced competition / adverse effects on consumers" framing.
2. Add issuer, county, and year fixed effects; present county × year FE results in the both-card-types sample as the preferred specification.
3. Address differential measurement error: report cell-size distributions by card type, impose much stricter minimum-offer thresholds, and run a randomized-rival placebo to rule out a mechanical driver.
4. Reconcile and correct the 40% vs. 88% magnitude discrepancy; delete or rederive the 1.3 pp calculation on p. 22.
5. Address the shift toward introductory-rate/annual-fee bundles as an alternative explanation, using a composite price measure.
6. Either rebuild the markup measure with genuine cost proxies or drop Section 5's markup result; clarify the unit of observation and correct the interpretation of the dispersion result.
7. Present a full event study from 2001 with confidence intervals and a joint pre-trend test; report results treating 2009 separately.

**Desirable:**
8. Benchmark the new competition measure against at least one established metric (cost pass-through, switching, entry).
9. Reconcile the large discrepancy between annual and quarterly estimates.
10. Two-way or year-level-robust inference; consider precision weighting.
11. Document issuer-level small business mail volumes over time and discuss segment-specific shocks (e.g., issuer exit).
12. A thorough copy-edit, with attention to equation rendering, table formatting, cross-references, and the reference list.

I hope these comments are useful. The data and the question merit a serious paper; my concern is that the current draft moves too quickly from a suggestive correlation in offered rates to a strong welfare-relevant claim about competition, and that several mechanical explanations have not been ruled out.