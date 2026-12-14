# Referee Report

**Manuscript:** "Getting Smart About Phones: New Price Indexes and the Allocation of Spending Between Devices and Services Plans in Personal Consumption Expenditures" (Aizcorbe, Byrne, and Sichel; FEDS 2019-012)

**Note on calibration:** The manuscript is a working paper slated for an edited Elsevier volume (*Measuring Economic Growth and Productivity*). I therefore evaluate it primarily as a measurement/applied-statistics contribution in the tradition of *Review of Income and Wealth*, *Survey of Current Business*, or a NBER/CRIW conference volume, rather than as a general-interest theory-or-identification paper. By that standard the paper is a useful and largely well-executed contribution; my comments below are aimed at tightening the measurement arguments and, in particular, at repairing what I regard as a genuine conceptual problem in Section 5.

---

## 1. Summary

The paper has two distinct parts.

**Part 1 (Sections 2–4).** Using IDC's *Worldwide Quarterly Mobile Phone Tracker* — model-level average selling prices, units, and characteristics for the U.S. market, 2010Q1–2018Q1, 1,294 models — the authors construct quality-adjusted price indexes for smartphones. They report matched-model (Jevons, Törnqvist) indexes and three hedonic variants: a pooled time-dummy regression (eq. 1), a sequence of revenue-weighted adjacent-quarter regressions (eq. 2), and manufacturer-specific adjacent-quarter regressions. The preferred adjacent-quarter pooled specification falls 15.5 percent per year (Table 2, line 5). Chain-aggregating with a matched-model feature-phone index yields an all-mobile-phone index falling 16.6 percent per year, roughly 4 percentage points slower than the Byrne–Corrado (2015) index now used by BEA.

**Part 2 (Section 5).** The authors argue that under the pre-2013 "subsidy" model, revenue that economically represents device purchases was recorded by carriers (and hence in the Economic Census benchmark and in PCE) as *service* revenue. They propose a two-step correction: (i) use the Service Annual Survey line "Reselling services for telecomm equipment, retail" to identify out-of-pocket device revenue inside carrier receipts (Table 5, line 4: 9.4% in 2010 rising to 18.1% in 2017); and (ii) gross this up by the ratio of IDC average prices (no-contract) to J.D. Power survey prices (out-of-pocket, net of subsidy), which they read as a subsidy factor (Table 5, line 5: 2.79 in 2010 falling to 1.16 in 2017). The resulting device share of PCE "Cellular Telephone Services" averages 28 percent. Re-deflating the two components yields a deflator for the category falling 7.7 percent per year versus 3.5 percent published, and correspondingly ~4 pp faster real PCE growth (Table 7), worth 4–5 basis points on aggregate real PCE.

---

## 2. Importance and originality

The research question is squarely important. Mobile phones are one of the most rapidly improving consumer durables of the past decade, and yet, as the authors note (p. 5), the BLS does not publish a separate mobile-phone index (it is buried inside "telephone hardware, calculators, and other consumer information items"), and BEA's deflator until 2018 rested on an index built partly from *used*-phone prices. The very short list of prior work the authors cite — Byrne and Corrado (2015), Watanabe et al. (2010), and two conference papers (Chessa 2016; Karamti and Haouech 2018) — is, to my knowledge, accurate and complete, which itself documents how thin the literature is. A new, quarterly, revenue-weighted, new-phone hedonic index for the U.S. is a real contribution.

The second contribution is more original still: I am not aware of prior work that attempts to reallocate bundled handset-and-service revenue within the national accounts. The idea is clever and the institutional detective work (annual-report accounting conventions, the SAS "reselling" line, the Verizon quotations in footnotes 34 and 35) is genuinely valuable. It is also, unfortunately, the part of the paper where the logic is weakest (Section 5 below).

A limitation the authors themselves flag (footnote 8) is that the GDP implications are muted because phones are largely imported. The paper is therefore mainly about prices/real PCE, not productivity. That should be stated more prominently — the abstract and conclusion both gesture toward "the pace of innovation," which the paper does not really measure.

---

## 3. Relation to the literature

Placement is generally good, but three gaps:

1. **Pakes (2003) is cited but not engaged.** The authors invoke Pakes to justify treating characteristics as controls (footnote 27) and to note the alternative imputation approach (footnote 19), but Pakes's central point — that hedonic coefficients are equilibrium objects whose *time variation* is precisely what an adjacent-period specification does and does not handle — deserves more than a footnote, especially given that the pooled and adjacent-quarter estimates differ by 4 pp per year (19.6 vs. 15.5). The paper should explain *why* the more flexible specification gives a *slower* decline; that is not obvious and is economically interesting.

2. **The measurement-of-consumer-surplus / new-goods literature is absent.** The smartphone is a textbook new good in the sense of Hausman/Nordhaus, and the introduction-quarter dummy the authors add (pp. 16–17) is in part an attempt to purge exactly the new-good valuation problem. At minimum the paper should acknowledge that the hedonic index is a constant-quality price index, not a cost-of-living index, and that the two diverge sharply for this product class.

3. **The bundling problem has close analogues** in the treatment of cable/satellite set-top boxes, leased equipment, and — most directly — the long-standing NIPA/CPI literature on auto financing and rebates. The paper would be stronger for connecting its Section 5 proposal to that precedent, and for noting how the 2018 adoption of ASC 606/IFRS 15 (which forced carriers to allocate bundled contract revenue between performance obligations) bears on the problem. The Verizon quotations in footnotes 34–35 are describing exactly this transition, but the paper never names the accounting change.

---

## 4. Data and measurement

**Strengths.** The IDC data are well suited to the task: near-population coverage of models, quarterly frequency, revenue weights, and — crucially — *transaction* prices rather than MSRPs. The authors' verification exercise (p. 10: checking that recorded prices deviate from a manufacturer's publicized MSRP) is the right check and is well described. Table 1's characteristics summary is informative and makes the quality-change case vividly (storage +29%/yr, RAM +33%/yr, cores 1→5.2).

**Concerns.**

- **"Average selling price" is an aggregate, not a transaction price.** The IDC price for a model-quarter is an average across channels, carriers, promotions, and geography. Within-model dispersion is therefore differenced away, but any *shift in the composition of that dispersion* (e.g., growth of promotional/prepaid channels) enters the index as a price change. Given that the authors elsewhere lean heavily on the distinction between no-contract and subsidized prices, they should say more about how IDC constructs its ASP and whether the mix of channels within a model-quarter is stable. Footnote 10 concedes that the IDC taxonomy document is subscriber-only; that is a real transparency limitation for replication.

- **The data-cleaning rules (footnote 11) need justification and a robustness check.** Interpolating "missing" model-quarters (zero units flanked by positive units) is defensible. But smoothing any ≥10% increase followed by a ≥10% decrease (and symmetrically) is aggressive in a market with genuine promotional cycles and genuine launch-quarter price dynamics — precisely the dynamics the introduction-quarter dummy is designed to capture. How many observations are affected? Does the preferred index change if the rules are dropped, or if the threshold is 20%? This belongs in the paper, not a footnote.

- **The 90/10 consumer/commercial split.** The authors note (p. 9) that model-level market detail is unavailable and ~90% of units are consumer. Fine, but the same limitation resurfaces in Section 5 as a candidate explanation for the IDC–J.D. Power gap (p. 28), where it is dismissed with "a small share." The authors cannot have it both ways: if commercial sales are non-negligible and systematically higher-priced (business-tier devices, no consumer promotions), they contaminate the level comparison that drives the entire subsidy adjustment. A bound on this contamination is needed.

- **Feature phones are handled much more crudely** than smartphones — a matched-model index over "narrowly defined groups" defined by nine characteristics (footnote 29). Since feature phones are 62% of units in 2010 and get substantial weight early in the sample, and since the feature-phone index has implausible-looking movements (−48.6% in 2014, then −0.9% in 2017; Table 2 memo), the aggregate index's early years deserve a sensitivity analysis. What happens to the 16.6% aggregate figure if feature phones are given the smartphone rate of change, or dropped?

- **J.D. Power.** Essentially nothing is reported about this survey: sample size, sampling frame, response rate, weighting, whether the reported price is for a phone acquired *this* period or at some earlier date. The last point is critical. The question quoted in footnote 32 — "How much did your *current* wireless phone cost…?" — is retrospective and asks about a *stock*, not a current-period flow. Respondents may be reporting prices paid one, two, or three years ago, and doing so from memory ("your best estimate is fine"). Using the contemporaneous IDC/J.D. Power ratio as a *current-period* subsidy rate then involves a timing mismatch and recall error of unknown sign and magnitude. This needs to be addressed head-on; it is arguably the single largest measurement vulnerability in Part 2.

- **Zero-price observations.** Table 6 reports J.D. Power averages with and without zero-price phones, and the authors use the version *including* zeros for the adjustment (p. 28). Free-with-contract phones are real, so including them is defensible — but the choice moves the adjustment factor materially (e.g., 2010: 174 vs. 174; 2017: 398 vs. 457), and the sensitivity of Table 5 line 6 and Table 7 to this choice should be reported.

---

## 5. Empirical strategy and inference

**Hedonics.** The specification choices are sensible and transparently discussed. Three issues.

1. **Interpretation of the introduction-quarter dummy.** The authors offer four competing rationales (early-adopter premium, disequilibrium/law-of-one-price failure, beta-tester discount, Apple's September launch truncating the quarterly average) and then say "whatever the correct explanation" (p. 17). But these have *opposite* implications for whether the launch-quarter price should be in or out of the index. A premium paid by early adopters is a genuine (if transitory) price; a mechanical artifact of averaging over one month rather than three is not. Since excluding the dummy slows the index by 2.6 pp per year (p. 18) — one-sixth of the total measured decline — the paper cannot be agnostic here. At a minimum: (a) report the index with and without the dummy in Table 2 as separate lines, and (b) test the Apple-timing explanation directly, e.g., by interacting the dummy with launch month, or by restricting the dummy to Q3, or by dropping launch-quarter observations entirely rather than dummying them.

   Note also an internal inconsistency: the Table 3 notes state "14 of 19 significant coefficients for the entry-quarter dummy are **positive**," while the text on p. 19 says the coefficient is "negative on average, and negative in 14 of 19 cases where the variable is significant." One of these is wrong. Since the sign determines the direction of the 2.6 pp effect, please fix and reconcile.

2. **Inference.** Footnote 26 asserts that "because our data covers the entire population of mobile phone models, p-values reflect population dispersion, rather than sampling variation." This is used to justify preferring the pooled specification on "precision" grounds. The argument is muddled. Even with a population of models, the hedonic function is a statistical approximation and the residual is not zero; standard errors measure how well the estimated time effect is pinned down *given the functional form*, and specification uncertainty (which is large here) is not captured at all. Moreover, using "number of significant time dummies" as the model-selection criterion is not a defensible basis for choosing between the pooled and manufacturer-specific indexes — it mechanically favors specifications with more observations per regression. A cleaner approach: compare out-of-sample price prediction, or report a range and let the reader see how much the choice matters (it is 15.5 vs. 16.0, so in fact not much — say so plainly).

3. **The van Dalen–Bode correction** (footnote 20) is applied to lines 4 and 5 of Table 2 but apparently not line 6. Please apply consistently or explain.

4. **Weighted vs. unweighted regressions.** The paper weights by contemporaneous-quarter revenue. For an adjacent-quarter regression covering two periods, the natural analogue of a superlative index would weight by an average of the two periods' shares (as the authors themselves do for the Törnqvist). Why the asymmetry? Given that weighting moves the matched-model index by *9 percentage points* (line 2 vs. line 3), the weighting scheme in the hedonics deserves a sensitivity check.

5. **A substantive puzzle that is not addressed.** The unweighted Jevons index falls 19.3%/yr, the weighted Törnqvist falls 10.0%/yr, and the revenue-weighted hedonic falls 15.5%/yr. The hedonic is weighted, yet falls much faster than the weighted matched-model index. The authors attribute the Jevons–Törnqvist gap to one manufacturer (presumably Apple) with high revenue share, few models, and slow price declines (p. 15). But then why does a *revenue-weighted* hedonic behave so differently from the revenue-weighted Törnqvist? The likely answer is entry/exit and quality change not captured by matching, which is exactly the paper's motivation (p. 11–12) — but the paper should demonstrate this rather than leave a 5.5 pp discrepancy hanging. A decomposition (e.g., contribution of entering/exiting models) would substantially strengthen Section 4.

---

## 6. Section 5: the conceptual problem

This is my most serious concern, and I think it is fixable but requires real work.

**6.1 The gross-up may double-count.** The logic of Table 5 is: (device share of carrier revenue from SAS) × (IDC price / J.D. Power price) = true device share. The multiplicative gross-up is meant to convert out-of-pocket device revenue into full-cost device revenue, with the increment pulled *out of* service revenue.

But the SAS line item is "Reselling services for telecomm equipment, retail," and the paper's own Table 4 shows that carriers recorded the *upfront* payment as equipment revenue in the SAS. Under a subsidized contract, that upfront payment is $199. The gross-up to $499 is correct *for subsidized transactions*. The problem is that the adjustment factor on line 5 is applied to the *entire* SAS reselling share, including transactions that were never subsidized — outright purchases and installment plans (rows 2 and 3 of Table 4), for which the SAS already records the full $499. For those transactions, multiplying by 2.79 does not gross up a subsidy; it manufactures device revenue out of thin air.

One might reply that the IDC/J.D. Power average-price ratio is itself a *weighted average* across subsidized and unsubsidized transactions, and so automatically accounts for the mix. That is plausible, but it is not the same operation as what Table 5 performs, and the paper never makes the argument. Concretely: if a fraction $\lambda_t$ of transactions are subsidized with average subsidy $s_t$ and the rest are unsubsidized, then $\text{IDC}_t/\text{JDP}_t \approx P_t/(P_t - \lambda_t s_t)$ and applying that ratio to total upfront equipment revenue $R_t$ gives $R_t P_t/(P_t - \lambda_t s_t)$, whereas the correct full-cost figure is $R_t + \lambda_t s_t Q_t$. These coincide only under restrictive conditions (essentially, only if upfront revenue per unit equals $P_t - \lambda_t s_t$ uniformly, which requires the SAS "reselling" line to cover exactly the same universe of units as the J.D. Power denominator). Since the SAS line explicitly includes *business* customers and *non-phone* equipment (footnote 31), while J.D. Power is a *consumer phone* survey, the universes do not match. I would ask the authors to write down the accounting identity explicitly and show what assumptions deliver their formula.

**6.2 An internal plausibility check fails.** Consider 2010. Table 5 implies device revenue inside PCE Cellular Telephone Services of $25.7 billion (line 7). Average IDC smartphone price was $485 (Table 6) and smartphones were 38% of units (Table 1), so a blended mobile-phone ASP was substantially below $485 — call it $300–$350. That implies roughly 75–85 million phones sold through carriers in 2010, on top of whatever was sold at retail and recorded in "telephone and related communication equipment." Against a U.S. subscriber base of roughly 290–300 million at the time, that is a replacement cycle well under four years — not impossible, but the paper should verify it. **The most persuasive validation available is a units cross-check**: the IDC dataset contains units, the SAS contains dollars, and the paper's imputed device revenue implies a unit count. Reconciling those three would go a long way toward establishing that the 28% figure is right. As it stands, the reader has no way to assess whether a 36.6% device share of "cellular telephone services" in 2012 is plausible.

**6.3 The proposed PCE treatment (Table 4, rightmost columns) is not obviously the right one.** The paper's proposal records $499 of equipment at the moment of a subsidized purchase and $50/month of services thereafter. This is a *sale* treatment. But under a two-year contract with an early-termination fee, the consumer does not own the $499 device free and clear at $t=0$ in any economically meaningful sense; the arrangement has features of a lease or of a purchase financed by the carrier. The national-accounts question — whether to impute a consumer loan, a lease, or an outright purchase with imputed financing — is genuinely debatable, and it matters for the *timing* of real PCE (and hence for quarterly growth rates), not just its level. The paper asserts the sale treatment without discussion. Please engage with the alternatives and explain why the sale treatment is preferred. Relatedly, if the subsidy is financed by inflated service fees, the correct service price is the *unbundled* price; the paper assumes the CPI for wireless services is the right deflator for the residual, but that CPI is collected on *bundled* plans during much of the sample. Footnote 37 gestures at this ("the price of service plans collected for construction of the CPI do not vary depending on the device purchased") but the argument is too quick: the relevant question is whether plan prices fell as subsidies were withdrawn, which is exactly the contamination at issue.

**6.4 The counterfactual is missing.** The headline "4 percentage points faster real PCE growth" (abstract; Table 7 line 9) is a *level*-and-*composition* effect: reallocating expenditure toward a component with a much faster-falling deflator mechanically raises real growth for the aggregate. But the reallocated share *itself falls* over the sample (36.6% in 2012 → 20.9% in 2017), which mechanically *reduces* measured real growth in later years. The 4 pp average therefore blends a genuine deflator-correction effect with an artifact of the declining subsidy share. Table 7 line 9 shows exactly this: +1.7 pp in 2011, +8.0 pp in 2014, +0.8 pp in 2017. The paper should decompose the difference into (i) the effect of applying a better device deflator to a given share and (ii) the effect of the time-varying share, and should be candid that the year-to-year pattern in line 9 is driven substantially by the latter. The concluding remark that "our best guess is that our results do not imply acceleration of PCE" (p. 30) is precisely the right instinct but is asserted rather than shown; the decomposition would show it.

**6.5 Uncertainty.** No confidence intervals, bounds, or sensitivity analysis accompany any Section 5 number. Given that the adjustment rests on (a) a survey question with recall error, (b) mismatched universes, (c) a multiplicative functional form that is not derived, and (d) an unmeasured business/consumer split, the 7.7% and the 4 pp should be presented as a central case within a range. I would consider this essential before publication. A simple table showing the adjusted deflator under, say, four alternative assumptions about the subsidy factor (including the no-zeros J.D. Power series, a 50% haircut to the gross-up, and no gross-up at all) would be far more informative than a single point estimate.

---

## 7. Do the results support the conclusions?

**Part 1: largely yes.** The claim that smartphone quality-adjusted prices fell 15–16% per year, and mobile phones overall ~17%, is supported by the data and is robust across reasonable specifications (Table 2 lines 3–6 span 10.0% to 19.6%, with the three hedonics tightly clustered at 15.5–19.6%). The claim in the abstract that the index "falls at an average annual rate of 17 percent" is a rounding of 16.6% (Table 2 memo) and is fine.

One caveat: the abstract's inference that "Given relatively flat average prices over this period, our index points to substantial quality improvement" is correct but tautological — the hedonic index *is* the decomposition of flat average prices into quality and price. The independent evidence for quality improvement is Table 1, and the paper should lean on that.

**Part 2: not yet.** For the reasons in Section 6, the 28% share, the 7.7% deflator, and the 4 pp real-growth differential should be regarded as illustrative magnitudes from a promising methodology rather than as estimates. I would recommend the authors reframe Section 5 accordingly — as "a method and an illustrative application" — unless they can supply the units cross-check and the accounting derivation.

---

## 8. Alternative explanations and external validity

- **Market concentration.** Table 1 shows the Herfindahl index rising from 0.16 to 0.44. The paper notes this (p. 11) and footnote 9 acknowledges that margin swings complicate the price-to-innovation inference — but then the conclusion (p. 32) nonetheless infers "continued rapid technical advance." With a tripling of concentration and one dominant firm whose prices fall much more slowly than rivals', the markup channel is not a footnote-level concern. If Apple's share rose while its quality-adjusted prices fell slowly, the aggregate index is sensitive to the weighting of a firm whose pricing may reflect market power rather than cost. The manufacturer-specific results (12% to 29% range, p. 18) speak directly to this and deserve more prominence, including a table of the seven manufacturer indexes.

- **Selection into the introduction quarter** and into exit. Models exit when demand collapses, often after deep clearance discounting. Adjacent-quarter regressions capture the last observed price but not the terminal markdown if the model simply disappears. This is the classic exit-bias problem and, along with entry, is probably behind the hedonic/Törnqvist gap noted in §5.5. A bound (e.g., imputing a terminal price for exiting models) would be informative.

- **External validity.** The IDC price concept (no-contract, transaction) is the right one for a deflator, but it is *not* the price faced by most consumers during 2010–2013, who paid $199 up front. The paper is clear about this, but the welfare/CPI interpretation deserves a sentence: a constant-quality index built on no-contract prices answers a different question from "how did the price consumers faced change?"

- **Generalizability.** The Section 5 method is specific to a U.S. institutional arrangement that has now largely vanished. The paper should say whether the method has forward-looking value (it does — for device-financing plans, bundled cable/broadband, and, prospectively, for any subscription-bundled hardware) or whether it is purely retrospective.

---

## 9. Clarity, organization, presentation

The paper is generally well written and the institutional exposition in Section 5 (especially the iPhone 3G worked example and Table 4) is a model of clarity. Specific items:

1. **Section numbering.** The conclusion is labeled "5. Conclusion" but follows Section 5; it should be Section 6 (as the roadmap on p. 8 correctly anticipates).

2. **Table 3 note contradicts the text** on the sign of the entry-quarter dummy (see §5.1 above). Also, the note says "All significant coefficients for storage, camera resolution, screen size, and processor speed are positive," yet Table A1 (2010Q1–Q2) reports negative point estimates for processor speed (−0.209) and screen size (−0.0978); these are insignificant, so the statement is literally consistent, but a reader will be confused. Consider reporting the distribution of coefficients across the 32 regressions (e.g., box plots or deciles) rather than only means and significance counts.

3. **Inconsistent counts.** The text says there are 43 manufacturers (p. 16) and 58 operating systems (p. 16); Table 3 refers to 41 manufacturer dummies and 54 operating-system dummies, and footnote 28 counts 17+9+9+8+11 = 54. Please reconcile.

4. **Table 5, line 8** is labeled "(1) − (6)" but must be "(1) − (7)"; and the row averages in the final column are means of levels, which for line 4–6 shares is fine but for lines 1–3, 7–8 mixes levels across a period of nominal growth. Label clearly.

5. **Table 2, line 1** is headed "Average prices" — presumably the unweighted mean of model prices, but possibly the revenue-weighted ASP. Table 6's IDC series (485 → 460, −0.8%/yr) matches line 1's 2010Q1–2018Q1 figure of −0.8%, so it appears to be an unweighted mean of *models*. Clarify, and report the *unit-weighted* ASP as well, since that is what most readers will have in mind when they read "average prices are flat."

6. **Figure 1** would benefit from (a) plotting both J.D. Power series (with and without zeros), (b) marking 2013 when subsidies began to be withdrawn, and (c) quarterly rather than annual frequency if available.

7. **Table 7** does not report standard errors or alternative scenarios (see §6.5). Also, "Tornquist" → "Törnqvist" (and spelled two ways in the paper).

8. **Footnote 8** contains an important qualification (limited GDP implications; the Guvenen et al. profit-shifting point) that belongs in the text.

9. **Reference list errors:** "Bureau of Economic Affairs" (acknowledgments) should be "Bureau of Economic Analysis"; "Erick Sanger" in footnote 25 and the reference list vs. "Erick Sager" in the acknowledgments — these appear to be the same person, misspelled; Guvenen et al. appears twice (2016 and 2017); Hennessy and Patterson is dated 2011 in the references and 2012 in footnote 2; the Ahmadnejad Quora citation is dated "December 20, 2019" for a 2019 paper; Aizcorbe, Bridgman, and Nalewaik is 2009 in footnote 23 and 2010 in the references. Also, footnote 22 and footnote 13 cite "Byrne, Oliner, and Sichel (2018)" while the reference list has only 2017 entries.

10. **Relying on a Quora post** (footnote 2) for the transistor count of the original iPhone is not appropriate in a Federal Reserve working paper destined for an Elsevier volume. Use a primary source or drop the comparison; the 51,000× figure is doing rhetorical work and should be sourced properly.

---

## 10. Recommendation

**Accept subject to substantial revision** of Section 5, with minor revisions to Sections 3–4.

Part 1 is close to publishable as is and makes a clean contribution: a transparent, quarterly, revenue-weighted, new-phone hedonic index for a product category where the official statistics are thin. Part 2 contains a genuinely novel idea and excellent institutional groundwork, but the key adjustment is not derived from an accounting identity, is not validated against units, applies a subsidy factor to a universe that includes unsubsidized transactions, rests on a retrospective survey question, and is reported without any uncertainty.

### Priority revisions

1. **Derive the Section 5 adjustment formally** from an accounting identity, stating the assumptions under which multiplying the SAS share by the IDC/J.D. Power price ratio recovers full-cost device revenue. Address the treatment of unsubsidized transactions and the business/non-phone contamination of the SAS line.
2. **Validate with units.** Reconcile imputed device revenue with IDC unit counts and with plausible handset replacement rates.
3. **Report a range** for the Section 5 results under alternative assumptions (zeros excluded, partial gross-up, no gross-up), and decompose the 4 pp real-PCE differential into deflator-correction and share-shift components.
4. **Resolve the introduction-quarter dummy**: fix the sign inconsistency, report indexes with and without the dummy, and test the Apple-timing mechanism directly.
5. **Explain the hedonic vs. Törnqvist gap** (15.5% vs. 10.0%) with an entry/exit decomposition.
6. **Document the J.D. Power survey** (sample, frame, weighting, recall window) and the IDC ASP construction, and report robustness to the data-cleaning rules in footnote 11.
7. **Feature-phone sensitivity**, given their large early-sample weight and volatile index.
8. Fix the numerous internal inconsistencies and reference errors listed in §9, and either substantiate or soften the "pace of innovation" claims in light of rising concentration.

The paper is a worthwhile contribution and I would be glad to see a revised version.