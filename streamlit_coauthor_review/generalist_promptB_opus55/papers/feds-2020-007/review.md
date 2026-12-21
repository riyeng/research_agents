# Referee Report

**Manuscript:** "Do Minorities Pay More for Mortgages?" by Neil Bhutta and Aurel Hizmo (FEDS 2020-007, October 2019 draft)

---

## 1. Summary

The paper tests whether mortgage lenders charge black and Hispanic borrowers more than non-Hispanic white borrowers. It studies FHA-insured, 30-year fixed-rate home purchase loans originated in 2014–2015. The authors build a new dataset by merging three sources:

- FHA administrative records (underwriting variables, rates, dates);
- HMDA (race/ethnicity, lender identity, and, for "higher-priced" loans, the APR spread);
- Optimal Blue rate-lock data (discount points), matched for about 158,000 loans.

The main findings are:

1. **Interest rates.** Black and Hispanic borrowers pay rates about 8–10 bp higher than white borrowers unconditionally. Within lender, after controls, the gap is about 1.5–3 bp (Table 2).
2. **Points.** Within lender, black and Hispanic borrowers pay about 0.08 and 0.05 fewer discount points (Table 3, col. 6). Point–rate schedules by decile of the rate spread look nearly identical across groups (Figure 4).
3. **Revenue.** Because secondary-market premia are not fully passed through (Figure 5), lenders earn about 0.075 points (≈$130) more revenue from black borrowers within lender, and about 0.19 points across lenders (Table 4).
4. **Fees.** Fees inferred from 2014 APRs show no racial gaps (Table 6).
5. **High-cost indicator.** The HMDA "higher-priced" indicator shows sizable residual gaps (Table 7). A simple counterfactual argues these gaps are an artifact of borrowers sorting along the point–rate schedule.

The authors conclude that within-lender interest rate gaps reflect borrower sorting, possibly driven by liquidity or preferences, rather than lender discrimination. They also conclude that rate-only or APR-based analyses can be misleading.

## 2. Overall Assessment

**Importance.** The question matters greatly for policy and the paper arrives at a timely moment. The central conceptual point is important and underappreciated in applied work: mortgage prices are multidimensional, so rate gaps alone are not evidence of disparate treatment.

**Data contribution.** The combination of FHA administrative data, HMDA, and Optimal Blue is a genuine contribution. Observing points across the full rate distribution, for a large post-crisis sample, is new relative to Woodward (2008) and Woodward and Hall (2012). The writing is clear and the empirical design is transparent.

**Main reservation.** The paper's conclusions are stated more strongly than the evidence supports, in four respects:

- **The headline answer depends on lender fixed effects.** The paper's own estimates show that minorities pay more across lenders. The "offset" result holds only within lender.
- **The schedule test is coarse.** It is not fully consistent with the appendix regression, which shows statistically significant Hispanic–white differences in the schedule.
- **The points variable may be mechanical.** Key measurement questions about the Optimal Blue points variable could make the "identical schedule" result partly mechanical.
- **The fee measure has gaps.** The APR-based fee measure omits fee categories the text claims to cover, and it may be biased toward a null.

**Interpretation.** The interpretation that sorting reflects preferences or liquidity is asserted rather than tested, even though the FHA data appear to contain the variables needed to probe it.

I view the paper as potentially publishable in a good field journal after a substantial revision that addresses the points below.

## 3. Major Comments

### 3.1 The answer to the title question depends on conditioning on lender, and the paper's framing understates this

The abstract and conclusion state that rate gaps "are offset by differences in discount points." This holds only within lender.

- **Table 3 without lender FE.** In col. 2, black borrowers pay 4.4 bp more in rate. In col. 5 they pay only 0.03 fewer points, which is statistically insignificant.
- **Back-of-envelope slope.** The schedule in Table A2 implies roughly 1.6–2.5 points per decile-span of roughly 100 bp. I am uncertain about decile boundaries, which are not reported. On that basis, a 4.4 bp rate gap should be compensated by roughly 0.07–0.11 points. The observed compensation is much smaller.
- **Revenue.** Table 4 shows raw revenue gaps of 0.45 points (≈$800 on a $175k loan) for black borrowers and 0.19 points after borrower controls. Both are statistically significant and large relative to the within-lender estimate.

So the answer to "Do minorities pay more?" appears to be yes, modestly, largely through which lenders they use. The paper notes this (p. 17–18) but treats it as secondary.

**Why this matters.** Lender choice may itself be an outcome of discriminatory marketing, steering by real estate agents or brokers, or differential access to information. Conditioning on lender is the right test for within-lender disparate treatment. It is not a test of whether minorities pay more in the market.

**Requests:**

- Reframe the abstract, introduction, and conclusion to distinguish "within-lender disparate treatment" (the paper's focus) from "market-level price disparities" (the title question).
- Report the across-lender gaps prominently.
- Characterize the lenders that minorities disproportionately use (nonbank share, channel, size, price level). This would connect to Bayer, Ferreira, and Ross (2017b), which the authors cite.

### 3.2 The "identical schedule" test is coarse and is partly contradicted by Table A2

The text says the schedules are "virtually identical" (p. 14) and that "all borrowers face the same point-rate price schedule." The appendix regression is more nuanced.

- **Hispanic borrowers, col. 2 (with lender FE).** The main effect is +0.074** points; Hispanic borrowers pay more points in the lowest rate decile. The interactions become increasingly negative, reaching −0.185** in the top decile. Several interactions are significant.
- **Implication.** Hispanic borrowers face a steeper schedule: they pay more for low rates and receive more credits at high rates. The appendix text acknowledges the column-1 pattern and says it "attenuates," but significance remains.
- **Black borrowers.** The pattern also has a small positive tilt in middle deciles, for example 0.085* at the 4th decile.

Several features of the design could generate or mask differences:

- **Coarse bins.** Rate-spread deciles are wide, and the top decile is open-ended up to 90 or 110 bp; the two cited bounds conflict (see 4.1). If minorities sit higher within each bin, which is plausible given they sort higher overall, they will mechanically appear to receive more credits within the bin. This could produce the negative Hispanic interactions in upper deciles even if the true schedule were identical, or offset a true penalty.
- **Noisy market benchmark.** The spread is measured against weekly PMMS, while rate sheets change daily, sometimes intra-day, and are lender-specific.

**Suggested cleaner test.** Compare points across borrowers who lock the *same note rate* (rates move in 1/8 increments, so exact-rate cells are feasible) with the *same lender* on the *same lock date*. This means lender × lock-date × note-rate fixed effects. Also control for the loan-level price adjustments on FHA rate sheets: FICO bins, loan amount bins (small-balance adjustments), state, lock period, and channel. This specification directly tests "same price for the same loan on the same day."

**Additional suggestions:**

- Test equality of the full schedule jointly (F-test on all race × decile interactions) and report it.
- Examine distributions of points conditional on rate, not only means. Discrimination via discretionary overages could affect the tails rather than the mean.

### 3.3 What exactly does the Optimal Blue points variable measure?

This is the most important clarification needed. Historically, discriminatory pricing operated largely through discretionary loan-officer or broker overages and concessions relative to the rate sheet.

**The concern.** The Optimal Blue variable might reflect the lender's rate-sheet price (base price plus standard adjustments) at lock, rather than the final price after discretionary pricing exceptions. If so, identical schedules across groups would be close to mechanical, since all groups are priced off the same rate sheet. The test would also have little power to detect the main historical channel of discrimination.

**Please clarify:**

- (a) Whether recorded points include lender or loan-officer pricing exceptions, overages, and concessions.
- (b) Whether "points" include origination charges, for example a 1% origination fee or borrower-paid compensation, or only discount points.
- (c) How relocks, lock extensions, float-downs, and changes in lender credits between lock and closing are handled. For example, credits are often used to cure tolerance violations or cover closing costs. These are recorded at lock in Optimal Blue but realized at closing.

If lock-level points can differ from closing-level points, the authors should discuss whether the discrepancy could vary by race and, ideally, validate against closing data for a subsample.

### 3.4 The sorting/preferences interpretation is asserted, not tested; alternative explanations deserve more attention

The paper interprets the location differences on the schedule as reflecting liquidity needs or preferences. The only supporting evidence is a modest difference in the share with three or more months of reserves (fn. 43). The FHA data reportedly include liquid assets, reserves, DTI, and other underwriting variables. The authors should therefore test the interpretation directly:

- **Liquidity controls.** Do rate and points gaps shrink when controlling flexibly for reserves, liquid assets, and cash-to-close?
- **Heterogeneity by liquidity.** Do gaps differ across the liquidity distribution?

Several alternative explanations deserve attention:

- **Down payment assistance (DPA) and seller concessions.** Many DPA programs used with FHA loans, including state housing finance agency programs and "premium rate" assistance, carry higher note rates by design. FHA also permits seller concessions. If minorities disproportionately use DPA, the "sorting" may reflect program structure rather than preferences. This would be important to document, including for disparate impact considerations. The FHA data may contain gift or assistance source fields; if so, please use them.
- **Steering.** Footnote 12 argues that the Asian results make steering less likely. This logic is weak: steering targeted at black and Hispanic borrowers is entirely consistent with Asian borrowers buying down rates. Useful diagnostics include:
  - variation in sorting by channel (retail vs. broker vs. correspondent) or loan-officer compensation structure;
  - variation by lender-level characteristics;
  - whether minority borrowers with ample liquidity also sort to high-rate/low-point loans.
- **Information and shopping.** The authors' companion work on shopping (Bhutta, Fuster, and Hizmo 2019) is relevant here. Differences in financial knowledge or shopping intensity could drive location on the schedule. Whether the result is "discrimination" or "preferences" matters less than whether borrowers are making informed choices.

### 3.5 The revenue analysis and its relationship to discrimination

The revenue analysis is a valuable addition, but it needs more support and more careful interpretation.

- **Representativeness of v(r).** v(r) comes from a separate sample of 13,797 locks (Figure 5). The paper should describe this sample: lenders, execution type (best-efforts vs. mandatory, Ginnie pooling vs. aggregator sale), and whether these prices include servicing-release premia. Confidence bands on both lines in Figure 5 are needed to judge whether the lines are indeed non-parallel.
- **The "upper bound" on profits is not established (p. 17).** Origination costs could differ by group, for example through documentation complexity or DPA processing. Servicing-related costs and risks could also differ: FHA servicers advance payments on delinquent loans and bear buyout costs. Either could push profit gaps in either direction.
- **v(r) may depend on borrower characteristics.** Prepayment speeds on premium loans affect Ginnie pool values. If minority borrowers prepay more slowly, as some literature suggests, their high-rate loans are worth more to investors. The true revenue gap could then be larger than estimated, since v(r) is assumed common.
- **Disparate impact.** The paper defines disparate impact in footnote 3 but never returns to it. Lenders extract higher margins from borrowers who want lower upfront costs, and this disproportionately affects black and Hispanic borrowers. That pattern is arguably relevant to disparate impact analysis. The conclusion should address this rather than implicitly treating "no disparate treatment within lender" as "no discrimination."

### 3.6 Fee analysis: measurement and selection

The fee result, of no racial gaps in fees, relies on backing out fees from the 2014 HMDA APR spread. Several issues need attention.

1. **Coverage of fees.** The text says the fee measure captures "underwriting fee, credit check fee, appraisal fee, etc." (pp. 18, 22). My understanding is that Regulation Z excludes certain bona fide real-estate-related charges from the finance charge, such as appraisal, credit report, and title fees. If so, the APR does not capture several fees the paper claims to cover. Please clarify which fees enter the APR and revise the claims accordingly.
2. **Positive points contaminate F.** Positive discount points are included in the APR, so F mixes fees and positive points. Whites and Asians pay more positive points (Table 3). This biases the minority–white difference in F *downward* and could mask higher fees for minorities. In the Optimal Blue-matched 2014 subsample, the authors could subtract observed positive points to isolate fees.
3. **Timing mismatch.** APOR* in the APR spread corresponds to the lock week, but the authors subtract APOR from the FHA application week (fn. 39). This measurement error may be correlated with race if lock timing relative to application differs by group. The Optimal Blue lock date can be used for the matched subsample.
4. **Approximation of MIP contributions.** The annual premium's contribution to APR is not exactly 135 bp. The upfront premium's contribution varies with the rate and is about 130 bp for loans with LTV ≤ 95. Computing the "no-fee APR" loan by loan via the actual amortization formula would be more accurate and straightforward.
5. **Selection on the outcome.** Restricting to loans with spreads ≥ 20 bp conditions on a variable that differs by race. Figure 7 suggests reporting is near-universal above this threshold, but "almost universally" should be quantified by race. Any residual censoring is correlated with F by construction, since low-fee loans fall below the threshold. The authors should report robustness to higher cutoffs (e.g., 30 or 40 bp) and bounds that account for censoring.
6. **Sample coverage.** Fees are estimated for 2014 only, while points cover 2014–2015.

### 3.7 Credit risk and identification

The paper argues that FHA lenders bear "little or no credit risk," so unobserved risk is not a threat (p. 2). This is overstated for the 2014–2015 period. Lenders faced several sources of exposure:

- FHA performance monitoring (compare ratios, Neighborhood Watch) with sanctions for high early-default rates;
- indemnification demands and, notably in this period, substantial False Claims Act exposure;
- servicing costs on delinquent Ginnie loans.

These incentives plausibly generated credit overlays and some risk-based pricing; FICO adjustments exist on rate sheets, as the authors note. The robustness to LTV, DTI, and reserves (fn. 27) is reassuring and should be shown in a table rather than asserted. The paper should also soften the claim that statistical discrimination incentives are absent.

### 3.8 Lender-level heterogeneity (Figure 6)

The lender-by-lender analysis is useful. However, dismissing the few large positive gaps ($500–$900) because some large negative gaps also exist (p. 15) is not a valid inference. Positive gaps at some lenders and negative gaps at others are both consistent with real heterogeneity. The authors could:

- report a joint test that all lender-specific gaps are zero;
- compare the share of significant positive gaps to the 2.5% expected under the null;
- report empirical-Bayes shrunken estimates.

Lenders need only 10 black and 10 Hispanic loans to be included, so many estimates are imprecise; shrinkage would help. Note also that some of the "top 100" lenders may have very few minority loans despite 300+ total loans.

### 3.9 Representativeness of the Optimal Blue sample

The text says the matched sample "looks very similar to the broader market" (p. 11). Table A1 and Table 1 show meaningful differences:

- mean rate spread of 0.150 vs. 0.089;
- high-cost share of 0.56 vs. 0.48;
- higher income;
- a higher max-LTV share.

Because the central result comes from this subsample, the authors should:

- discuss which lenders use Optimal Blue (likely skewed toward independent mortgage banks);
- show that the Table 2 rate-gap results are similar when the FHA-HMDA sample is reweighted to match;
- report rate gaps in the FHA-HMDA sample restricted to lenders that appear in Optimal Blue.

### 3.10 External validity and relationship to Bartlett et al.

The paper's critique of Bartlett et al. concerns GSE loans, while the evidence here is for FHA loans in 2014–2015. Point-taking behavior, borrower liquidity, and pricing structure (LLPAs, g-fees) differ substantially between the two markets.

**Suggested extension.** The 2018 HMDA data, publicly available by the time of this draft, include discount points, lender credits, total loan costs, and origination charges for all loans, including GSE loans. Using them would allow the authors to:

- test whether the GSE rate gaps found by Bartlett et al. are offset by points;
- check whether the FHA findings extend beyond 2014–2015.

This extension would substantially raise the paper's contribution.

Relatedly, the APR/high-cost critique (Section IV.F) relies on an unusual setting. In 2014, FHA premiums pushed APRs to within a few basis points of the reporting threshold, so small APR differences produced large changes in reporting. The authors should be clearer that the magnitude of the bias they illustrate is specific to this setting. It may be considerably smaller for subprime-era studies, where APR distributions were far from the threshold.

## 4. Minor Comments and Presentation

1. **Internal inconsistencies:**
   - Figure 4 notes say spreads between −50 and 110 bp; Table A2 notes say −55 and 90 bp.
   - Table A2 notes say loans "originated in 2014"; Figure 4 and the text suggest 2014–2015.
   - The N in Table A2 (≈135k) differs from Table 3 (≈157k) without explanation.
2. **The 3.6 bp figure.** The counterfactual in Section IV.F uses a black–white rate gap of 3.6 bp. This number does not appear in Tables 2 or 3, where the estimates are 3.82, 3.08, and 3.11. Please reconcile.
3. **Table references.** Section IV.F twice refers to "column 2 of Table 6" when Table 7 is meant.
4. **Section numbering.** Numbering skips IV.D (IV.C is followed by IV.E). Figure 6 is discussed before Figure 5.
5. **Citation inconsistencies.** Bartlett et al. is cited as 2019 (p. 1) and 2018 (p. 4, references). Cheng, Lin, and Liu appears as 2015 (text) and 2014 (references). "Bhutta, Popper, and Ringo 2014" (p. 13) and "Bhutta, Ringo, and Popper 2015" (p. 9) appear to be the same reference.
6. **Hispanic gap description.** The intro says within-lender gaps are "2–3 bp." The Hispanic estimate in Table 2, col. 4 is 1.56 bp.
7. **FHA–HMDA match.** Matching is on the year 2014 only (p. 9: "year of origination (i.e. 2014)"), but the sample covers 2014–2015. Please clarify. Also, the appendix drops FICO < 600 and > 800, which is not mentioned in the main text.
8. **Figure 1 sample.** Figure 1 uses Optimal Blue data with MSA-by-week and lock-day FE, but the text describes it as "our data" generally. Specify the sample.
9. **Fixed effects.** County and week FE enter additively. County × week (or MSA × lock-date) FE would better absorb local market conditions and are feasible given the sample size.
10. **Inference.** With lender FE, consider two-way clustering by county and lender, since lender-level pricing shocks are likely correlated across counties.
11. **Loan amount control.** Loan amount affects pricing through small-balance adjustments and the fixed-cost share in points. It differs notably for Asian borrowers and is not among the listed borrower controls in Tables 2–4.
12. **Dollar conversions.** Specify the loan size used in each conversion. Both $175k and $200k are used.
13. **Woodward (2008) comparison.** The paper attributes the difference from Woodward's finding to the loan-officer compensation rules. This is plausible but untested; it should be framed as conjecture. Comparing broker and retail channels in the current data, if channel is observed, could provide some evidence.
14. **Appendix detail.** Report the decile boundaries of the rate spread used in Figure 4 and Table A2.

## 5. Recommendation

The paper makes a useful conceptual and data contribution, and its main message is important for researchers, regulators, and policymakers: rate gaps are not sufficient evidence of discriminatory pricing. However, the strong conclusion of "no discrimination" rests on several unresolved issues:

- a within-lender specification that sidesteps meaningful across-lender disparities;
- a coarse schedule comparison that shows some significant differences;
- uncertainty about what the points variable captures;
- a fee measure with incomplete coverage and possible bias toward zero.

Addressing comments 3.1–3.6 is essential. Doing so, especially with an exact-rate, same-lender, same-day comparison and, ideally, an extension to the post-2018 HMDA data, would make this a significantly stronger and more convincing paper. I recommend a **major revision**.