# Referee Report

**Manuscript:** "Do Minorities Pay More for Mortgages?" (FEDS 2020-007)
**Authors:** Neil Bhutta and Aurel Hizmo

---

## 1. Summary

The paper asks whether mortgage lenders charge black and Hispanic borrowers more than comparable white borrowers, and argues that the answer depends critically on measuring *all three* dimensions of mortgage price: the note rate, discount points/lender credits, and other closing fees. The authors assemble a novel loan-level dataset by merging (i) FHA administrative records on the universe of FHA-insured home-purchase originations in 2014–15, (ii) HMDA (for race/ethnicity, lender identity, and the reported APR spread), and (iii) Optimal Blue rate-lock data (for discount points and, in a separate sample, secondary-market execution prices).

Main findings:
1. Unconditional interest-rate gaps of ~8 bp (black) and ~10 bp (Hispanic) relative to non-Hispanic white borrowers fall to ~3 bp and ~1.5 bp with county×week, borrower, and lender fixed effects (Table 2, col. 4).
2. Conditional on the same controls, black and Hispanic borrowers pay fewer discount points (−0.083 and −0.050 points; Table 3, col. 6), roughly offsetting the rate gap.
3. Estimated point–rate schedules are statistically indistinguishable across white, black and Hispanic borrowers, especially within lender (Figure 4B, Table A2 col. 2).
4. Because pass-through of secondary-market premia is incomplete (Figure 5), sorting to higher-rate points on the schedule generates modestly higher lender revenue from black (~0.075 points, ~$130) and Hispanic (~0.057 points) borrowers within lender (Table 4, col. 3).
5. No economically or statistically significant gaps in other upfront fees, estimated by inverting the APR (Table 6).
6. Large apparent gaps in the probability of originating a "higher-priced" (reportable APR spread) loan (Table 7) are shown to be almost fully accounted for by small differences in point–rate contract selection, implying that the widely used HMDA APR-spread indicator can be seriously misleading.

The paper is well written, transparent about its data construction, institutionally informed, and asks a question of first-order policy relevance. I regard the core contribution — showing that interest-rate gaps in a market with negligible risk-based pricing are offset by points, and that the point–rate schedule is common across groups — as an important and publishable result. The measurement critique of the HMDA APR-spread literature (Section IV.F) is, in my view, the single most valuable and durable contribution and is currently underweighted in the framing.

That said, I have substantive concerns about (a) the interpretation of the central "sorting" result, which is essentially assumed rather than identified; (b) the treatment of the revenue/profit analysis, which sits uneasily with the paper's headline conclusion; (c) sample selection in the Optimal Blue merge; (d) several inference and specification issues; and (e) the strength of some of the abstract's claims relative to what the data can support. I detail these below.

---

## 2. Importance and Originality

The research question is important. The DOJ settlements cited on p. 1, the Warren–Jones letter, and the contemporaneous Bartlett, Morse, Stanton and Wallace (BMSW) paper make clear that interest-rate gaps are being read directly as evidence of discrimination in both policy and academic discourse. Demonstrating that this reading is not warranted when points are unobserved is a genuine contribution with immediate implications for fair-lending supervision and for a sizeable empirical literature.

The originality lies chiefly in the data. To my knowledge this is the first post-crisis dataset combining (i) protected-class status, (ii) lender identity, (iii) a full set of underwriting variables, and (iv) direct observation of discount points at scale. Woodward (2008) had complete pricing but ~1,500 pre-crisis loans; BMSW have scale but no points. The three-way merge is a real accomplishment and the paper is right to emphasize it.

Two caveats on originality:
- The conceptual point that mortgage price is multi-dimensional and that rate–point menus exist is not itself new (Woodward 2008; Woodward and Hall 2012; the points literature more broadly, e.g. work on mortgage contract choice and prepayment). The contribution is empirical, not conceptual, and the framing should be honest about that.
- The paper does not engage with the (large) literature on borrower shopping/search in mortgage markets beyond a footnote reference to Bhutta, Fuster and Hizmo (2019). Since the preferred interpretation of the results is *demand-side sorting*, this literature is directly relevant and should be discussed rather than relegated to footnote 17.

---

## 3. Relation to the Literature

The discussion of BMSW (pp. 4) is fair and constructive. Two suggestions:

- **Be precise about what your result does and does not say about BMSW.** BMSW study GSE loans; you study FHA. These are different borrower populations, different pricing structures (the GSEs have loan-level price adjustments that FHA lacks), and potentially different points behavior. The paper asserts on p. 4 that "Without data on discount points, it is not possible to reach firm conclusions about discrimination," which is well taken, but the paper cannot establish that BMSW's specific gaps *are* offset by points. The claim should be stated as a measurement critique, not as a refutation.
- **Woodward (2008) comparison.** The paper attributes the difference in the estimated point–rate tradeoff (near-zero slope in Woodward vs. steep slope here) to post-crisis loan-officer compensation rules (p. 5, and footnote 30). This is plausible but is a conjecture layered on a comparison across very different samples, time periods, and origination channels (Woodward's sample is broker-originated). Either provide some evidence (e.g. do retail vs. broker channel differ in your data? Does Optimal Blue flag channel?) or soften the claim considerably.

Minor: Bartlett et al. is cited as both (2018) and (2019) in the text (p. 1 vs. p. 4) — please reconcile. Cheng, Lin and Liu is cited as (2015) in text but (2014) in references.

---

## 4. Conceptual Framework and Validity of the Argument

### 4.1 The identification of "no discrimination" is weaker than the paper claims

The paper's logic is: (i) groups face the same point–rate schedule; (ii) therefore any rate gap reflects choice, not treatment; (iii) therefore there is no pricing discrimination. Step (i)→(ii) requires that the *menu* be the object of choice and that location on the menu be chosen freely by the borrower. But the paper's own footnote 12 concedes the alternative: lenders (or loan officers) may steer minority borrowers toward higher-rate/lower-point locations on a common schedule. **Steering along a common schedule is itself a fair-lending concern (indeed, potentially disparate treatment) and is observationally equivalent to preference-based sorting in these data.**

The paper's stated reasons for favoring sorting over steering are weak:
- "the small differences in interest rates across groups" — small gaps are equally consistent with mild steering.
- "Asian borrowers get the lowest interest rate/highest point loans" — this is not evidence against steering of black and Hispanic borrowers; Asian borrowers' outcomes are simply a separate fact.

This matters a great deal because the abstract states flatly that sorting "may reflect systematic differences in liquidity or preferences," and the conclusion says "we find that minority and white borrowers all face the same point-rate schedule" as though this settles the discrimination question. **My strong recommendation is to reframe the paper's contribution as: "interest-rate gaps in this market do not reflect differential price schedules," and to state explicitly that the paper cannot distinguish preference-driven sorting from steering.** The title question "Do minorities pay more?" is, on the paper's own evidence, answered "not per unit of the rate–point menu," which is different from "no."

### 4.2 Evidence that could strengthen the sorting interpretation

The paper has data that could be brought to bear and largely is not:
- **Liquidity.** Table 1 reports "months reserves ≥ 3 months" (0.43 white vs. 0.41 black/Hispanic) and footnote 43 calls this "modest evidence." This is a very thin reed. The FHA data contain liquid assets, down payment source (gift funds?), seller concessions, and cash-to-close. A direct test would be: conditional on race, does the *level* of liquid assets predict location on the point–rate schedule? And does controlling for liquidity (finely, not just a ≥3-month dummy) attenuate the race coefficients in Tables 2–3? If liquidity fully explains the sorting, that is a strong result supporting the paper's interpretation. If it does not, the paper should say so.
- **Expected duration.** First-time-buyer status, age (not available), and loan size could proxy for expected tenure. Appendix Table A1 shows FTB share is 0.82; is it different by race, and does it predict point choice?
- **Financial sophistication / shopping.** If the authors can link to any measure of shopping intensity (Bhutta, Fuster and Hizmo 2019 apparently does something like this), even a rough proxy would help discriminate between "informed liquidity-driven choice" and "uninformed acceptance of the loan officer's suggestion." The latter is much closer to a market failure with disparate impact.

### 4.3 The revenue result undercuts the headline

Section IV.C shows that within lender, revenue from black borrowers is ~0.075 points (~$130) higher, and *across* lenders ~0.19 points (~$330) higher (Table 4, cols. 2–3). The paper describes this as "small," which it is in absolute terms, but the framing is inconsistent with the abstract and conclusion, which report only "no differences."

Two issues:
1. **The abstract and conclusion should disclose the revenue gap.** A reader who reads only the abstract would not learn that lenders earn measurably more, on average, from black and Hispanic borrowers in this market. Whether or not this constitutes illegal discrimination, it is a material finding and should be stated.
2. **Incomplete pass-through with differential sorting is arguably a disparate-impact story.** Footnote 3 correctly notes that disparate impact — a practice lacking business necessity that disproportionately burdens protected groups — is illegal. If the point–rate schedule systematically under-compensates borrowers who need cash at closing, and minority borrowers disproportionately need cash at closing, that is precisely the structure of a disparate-impact claim. The paper should engage with this rather than treating "same schedule ⇒ no discrimination" as dispositive.

### 4.4 Equation (1) and the revenue construction

Equation (1) sets $R_i = P_i + v(r_i)$. Several problems:
- $v(\cdot)$ is estimated from a *different* sample of 13,797 loans (footnote 34) than the 157k analysis sample. The paper should document how these samples differ (lender composition, geography, time) and whether $\hat v$ is credible out of sample. Because $v$ is estimated, $R_i$ is a generated regressand and the standard errors in Table 4 do not account for estimation error in $\hat v$. Please either bootstrap or acknowledge.
- $v$ is estimated conditional on "FICO and fixed effects for county, week, and lender" (footnote 34), but Figure 5's note lists a *different* control set ("FICO, LTV, DTI, loan amount, and fixed effects for lender, MSA, and lock date"). These are inconsistent; please reconcile.
- Revenue $\neq$ profit. The paper acknowledges this (p. 17) but the servicing/prepayment argument is one-sided: higher-rate loans have *higher* prepayment risk, which the paper notes, but higher-rate FHA borrowers also plausibly differ in default risk, servicing cost, and origination cost (e.g. more time spent structuring a low-cash-to-close transaction). Calling the estimates "an upper bound on profitability gaps" is an assertion, not a demonstration. Soften or substantiate.
- Figure 5's "YSP" terminology in the figure title/notes is nonstandard here — yield spread premium historically refers to broker compensation, not secondary-market execution price. Please relabel to avoid confusion with the Woodward–Hall usage.

---

## 5. Data and Measurement

### 5.1 Strengths
The FHA setting is well chosen: the government guarantee plausibly shuts down statistical discrimination on credit risk, which is the central identification problem in this literature. This is a genuine advantage over GSE or portfolio settings. The institutional exposition in Section II is clear and useful, and the 2014 FHA premium change that mechanically pushed APRs over the reporting threshold (Section III.A) is a clever source of fee data.

### 5.2 The Optimal Blue merge is the paper's main vulnerability

The key results (points, schedules, revenue) rest on 157,853 loans — about 16% of the 971k FHA-HMDA analysis sample. The paper states (p. 11) that Optimal Blue covers ~25% of the market, implying a ~65% match rate *conditional on OB coverage*. But:
- **Selection into Optimal Blue coverage is not random.** OB is used by particular lenders. Since the paper's headline within-lender results depend on lender composition, and since OB lenders are plausibly more technologically sophisticated / more likely to use standardized rate sheets and pricing engines, the finding that groups face identical schedules may not generalize to non-OB lenders. **This is a first-order external validity concern and deserves more than the two sentences it currently receives.** At minimum: report the number of distinct lenders in the OB-matched sample vs. the FHA-HMDA sample; report bank vs. nonbank composition; compare OB lenders' HMDA-level rate gaps to non-OB lenders'.
- **Selection into a successful match, conditional on OB coverage, is also not random.** The matching requires exact agreement on county, loan amount, LTV (rounded), and rate, plus FICO within 10 points. Loans that fail to match may differ systematically (e.g. loans whose terms changed between lock and close — precisely the loans where renegotiation and potentially differential treatment occur). Please report match rates by race/ethnicity and by rate spread decile. If black/Hispanic loans match at different rates, the estimates are potentially biased.
- Appendix Table A1 shows the matched sample has a higher high-cost share (0.56 vs. 0.48) and a higher interest rate (4.13 vs. 4.09), a higher Hispanic share (0.19 vs. 0.17), and a slightly lower FICO. These are not trivial differences and suggest the OB sample tilts toward higher-rate lending. No standard errors or formal balance tests are provided.

### 5.3 The fee measure

The fee estimate $F$ in Section IV.E is an *inversion* of a reported APR, and I have several concerns:
- The measure is only defined for loans with a reportable APR spread, and the paper restricts to loans with rate spread ≥20 bp to mitigate selection (p. 19, Figure 7). But Figure 7 shows shares by *race*, and by construction this restriction conditions on an outcome (the interest rate) that the paper has just argued is chosen jointly with points. Conditioning on a choice variable can induce selection bias even if the extensive-margin race gaps are small. The paper's dismissal ("it mitigates our concern") is too quick. Please show robustness to alternative thresholds (15, 25, 30 bp) and, ideally, present the fee analysis with a bounding exercise.
- Footnote 40 concedes that $F$ is mechanically increasing in the interest rate for a fixed dollar fee, and dismisses this as "negligible." Given that the estimated race gaps in Table 6 are on the order of 0.2 bp of APR and the rate gaps are ~3 bp, this mechanical term is not obviously negligible relative to the coefficients being estimated. Please quantify it explicitly.
- The measure depends on assumed MI premiums (135 bp annual, 15 bp upfront-equivalent). Footnote 19 notes the premium was 5 bp lower for LTV ≤ 95%. The sample includes LTV > 90%, so some loans have the lower premium. Is this accounted for loan-by-loan, or is 135 bp imposed uniformly? If uniformly, there is measurement error correlated with LTV, and LTV may correlate with race.
- $APOR^*$ is defined at the rate-lock week (footnote 39) but the paper says the lock week is not observed in HMDA or FHA. How is $APOR^*$ then constructed for the FHA-HMDA fee sample? This appears to be an internal inconsistency and needs clarification.
- The claim "no evidence of systematic discrimination in fees" (abstract) rests on statistical insignificance in Table 6 col. 3, with SEs ~0.0014–0.0038 bp of APR. What dollar fee gap could be ruled out at conventional levels? The paper should report the implied confidence interval in dollars. An "absence of evidence" framing is not the same as "evidence of absence," and the abstract currently claims the latter.

### 5.4 Other data points
- Race/ethnicity is self-reported HMDA data with a nontrivial missing/not-provided rate, especially for loans not taken in person. How are missing-race loans handled? The five categories in Table 1 sum to the full N, so it appears missing observations are either dropped or assigned to "Other." Please state this explicitly and show sensitivity.
- The "Other" category is a residual and its coefficients (which flip sign across specifications in Tables 2 and 3) are hard to interpret. Consider dropping it from the tables or splitting it.
- Table 1 Panel A reports "Fraction single female" of 0.452 for black borrowers vs. 0.227 for Hispanic. Since single-borrower status likely correlates with liquidity and cash-to-close, this is a potentially important mediator for the sorting story and deserves exploration, not just inclusion as a control.

---

## 6. Empirical Strategy, Estimation, and Inference

### 6.1 The core specification
The regressions are straightforward OLS with progressively richer fixed effects. Because the FHA guarantee neutralizes credit risk, the "omitted risk variable" critique is much weaker than usual — a real strength. However:

- **"County and week fixed effects" vs. interacted effects.** Table 2 notes say "County and week fixed effects," which I read as additive. Figure 1, by contrast, uses MSA-*by*-week fixed effects. Mortgage rates move daily and local market conditions vary; additive county + week effects will not absorb differential local rate dynamics. Since minority borrowers are geographically concentrated, this is not innocuous. Please report county×week (or at least MSA×week) specifications.
- **Timing of the rate lock.** In the FHA-HMDA data the rate-lock date is unobserved, and the spread is measured against PMMS in the FHA-application week (or closing week if >60 days). Rate locks occur at different times relative to application, and if lock timing differs systematically by race (e.g. because of differences in shopping, pre-approval, or transaction complexity), the measured spread contains a race-correlated error. Panel B of Table 1 and the OB sample use the actual lock date — good — and the fact that the estimates are similar is reassuring (p. 13). I would like this stated as an explicit robustness check rather than an aside.
- **Lender fixed effects and the definition of "lender."** HMDA respondent IDs are institution-level. Within-institution pricing discretion often resides with branches, loan officers, or brokers. The within-lender estimates therefore do not rule out loan-officer-level differential treatment that averages out across officers. Given that the DOJ settlements cited in the introduction were precisely about discretionary loan-officer/broker markups, this limitation should be discussed prominently.
- **Channel.** Retail vs. broker/correspondent channel is likely the single most important omitted dimension, given the pre-crisis literature (Woodward and Hall 2012; Ambrose, Conklin and Lopez 2018). Does Optimal Blue record channel? If so, the analysis should be run separately by channel; the pooled result could mask broker-channel gaps.

### 6.2 Functional form of the point–rate schedule test
Figure 4 and Table A2 test for a common schedule using rate-spread *deciles* interacted with race. Two comments:
- Deciles of the *pooled* spread distribution are used. Since the groups have different spread distributions, the same decile bin covers different borrowers across groups, and within-bin composition differs. Consider using fixed rate-spread bins (e.g. 10-bp bins) rather than deciles, so that "same bin" means "same rate."
- The interaction coefficients in Table A2 col. 2 are individually small and mostly insignificant, but several Hispanic interactions are significant (deciles 5, 6, 8, 9, 10) and monotonically negative, reaching −0.185 at the top decile. That pattern — Hispanic borrowers receiving *smaller* credits than white borrowers at high rates — is not obviously consistent with the claim that schedules are "virtually identical." **Please conduct a formal joint test of all race×decile interactions (F-test) and report the p-value.** "Virtually identical" should be backed by a failure to reject, not by eyeballing a figure. If the joint test rejects, the language must change.
- Relatedly, the reported claim (p. 14) that the level is "pinned down" using white borrowers' average points in the lowest bin (−0.4) means Figure 4 displays a normalized object; please make clear in the figure that levels are not separately identified and that only *differences in slope* are being tested.

### 6.3 Inference
- Standard errors are clustered at the county level throughout. Given lender fixed effects and the likelihood that pricing shocks are correlated within lender (and within lender×week), two-way clustering by county and lender would be more appropriate. This matters because several headline coefficients (e.g. Hispanic rate gap of 0.0156 with SE 0.0021) are "highly significant" and the paper's argument turns on whether small point gaps are statistically distinguishable from the offsetting rate gaps.
- **The paper never formally tests its central claim.** The claim is that the points gap "offsets" the rate gap. This is an equality restriction across two regressions and should be tested jointly. Convert to a common metric — e.g. the implied dollar cost gap under a range of expected-holding-period assumptions (3, 5, 7, 10 years), with a standard error — and test whether it is zero. Currently the reader is asked to compare a 3.1 bp rate coefficient in Table 3 col. 3 with a −0.083 point coefficient in col. 6 and take the offset on faith. Since the point–rate slope is estimable from the same data, this is straightforward: at the observed slope (roughly −2.5 points per 100 bp from Table A2 col. 2, i.e. ~0.04 points per bp), a 3.1 bp rate gap "should" be compensated by ~0.12 points, versus an observed 0.083. That difference is in the direction of black borrowers being *under*-compensated. The authors should do this calculation properly and report it; it is central to the paper's conclusion and may well qualify it.
- Multiple hypothesis testing: four race coefficients × several outcomes × several specifications. Not fatal, but worth noting when interpreting marginally significant coefficients (e.g. Table 6 col. 1 black coefficient, p<0.05).
- Table 7's outcome is binary; OLS is fine as an LPM but please note it.

### 6.4 Figure 6 / Table 4 lender-level analysis
The lender-by-lender exercise (Figure 6) is a good idea but is currently descriptive. Estimating 100 lender-specific gaps and reporting that "85 are under $250" and "3 are between $500 and $900" invites a multiple-testing correction and/or an empirical-Bayes shrinkage exercise. As presented, one cannot tell whether the dispersion in Figure 6 exceeds what sampling noise alone would produce. Please report (i) the expected number of significant estimates under the null, and (ii) a test of whether the *variance* of true lender effects is zero. This would substantially strengthen (or appropriately qualify) the "no bad actors" implication.

---

## 7. Do the Results Support the Conclusions?

Partially. The following claims are well supported:
- Rate gaps in the FHA market are small conditional on lender and observables (Tables 2, 3).
- Black and Hispanic borrowers pay fewer points / receive larger credits (Table 3).
- The HMDA APR-spread "higher-priced" indicator produces gaps that can be almost entirely accounted for by contract selection (Table 7 and the counterfactual on p. 21). **This is the paper's most compelling result and should be elevated.**

The following claims are over-stated relative to the evidence:
- **"we find no differences in total fees by race or ethnicity" (abstract).** This should be "we find no *statistically significant* differences in total fees, with confidence intervals that rule out gaps larger than $X." The measurement of fees is indirect and the sample is conditioned on an endogenous variable.
- **"minorities and whites face identical schedules" (abstract).** No formal test of equality is reported; Table A2 contains several significant Hispanic interactions.
- **"Such sorting may reflect systematic differences in liquidity or preferences" (abstract).** Not tested. Steering is not ruled out and is conceded in footnote 12.
- **"Rather than reflecting discrimination, our results underscore..." (p. 1).** Too strong. The paper shows the rate gap does not reflect *differential price schedules*; it does not establish an absence of discrimination, especially given (a) steering, (b) disparate impact of incomplete pass-through, (c) the revenue gap, and (d) the paper's own acknowledgment (p. 6) that accept/reject, service quality, and lender-choice margins are out of scope.

I would also note a tension the paper does not resolve: across lenders, black borrowers systematically use higher-priced lenders (Table 4 col. 2 vs. col. 3; also acknowledged as consistent with Bayer, Ferreira and Ross 2017b). The paper's within-lender framing "explains away" a gap that, from the borrower's perspective, is real. The abstract should not leave the impression that minority borrowers do not pay more in this market; it should say that the gap does not arise from differential schedules *within* lender.

---

## 8. Robustness, Alternative Explanations, External Validity

Priority robustness checks I would want to see:
1. **Liquidity as a mediator.** Add fine controls for liquid reserves, cash-to-close, gift funds, seller concessions, and down payment. Does the race coefficient in the points regression attenuate?
2. **Joint test of schedule equality** (see §6.2) and formal test of rate-gap/point-gap offset (see §6.3).
3. **Split by channel** (retail/broker/correspondent) if available.
4. **Split by bank/nonbank.** Given the paper's own motivation (p. 2: >70% of FHA loans from nonbanks facing "least regulatory scrutiny"), this heterogeneity test is directly implied by the framing and is conspicuously absent.
5. **OB selection diagnostics** (match rates by race and rate decile; OB vs. non-OB lender rate gaps in the full FHA-HMDA data).
6. **County×week fixed effects**, and lender×week fixed effects (a lender's schedule shifts daily; this is arguably the right level of within-lender comparison, and would be a much sharper test of "same schedule").
7. **Two-way clustering** (county and lender).
8. **2014 vs. 2015 separately**, since the MI premium change alters the APR-reporting environment and possibly borrower composition.
9. **Sensitivity of the fee analysis** to the 20 bp threshold and to loan-specific MI premiums.

External validity: the paper is admirably clear that it studies FHA home-purchase loans in 2014–15. But the FHA population is selected on precisely the margin that drives the result (cash constraints), so the sorting behavior documented here may be especially pronounced. Conversely, because FHA has essentially no risk-based pricing, the absence of statistical discrimination is not informative about markets where risk-based pricing gives lenders more scope for proxying. Both directions should be stated in the conclusion.

---

## 9. Clarity, Organization, Presentation

The paper is clearly written and the institutional background (Section II) is well done. Specific issues:

- **Section numbering.** Section IV runs IV.A, IV.B, IV.C, then **IV.E**, IV.F. IV.D is missing.
- **Cross-reference errors.** Page 20 refers twice to "column 2 of Table 6" when discussing the high-cost regressions, but those results are in **Table 7**. Page 21 repeats "the same as the black-white difference estimated in column 2 of Table 6" — again should be Table 7. Similarly "the type of regression in Table 6" (p. 20) should be Table 7.
- **Equation rendering.** Equation (1) and the fee equation are garbled in the PDF ("$R_i = P_i + v(r_i)$" appears with displaced symbols; "$v(r)$, a given interest rate spread" on p. 16 is scrambled; "using the relationship... to estimate . In column 3" on p. 17 has a missing $v(r_i)$). These need fixing.
- **Figure 6 is referenced before Figure 5** (Figure 6 discussed on p. 15, Figure 5 on p. 16). Reorder.
- **Figure numbering in appendix:** "Appendix figure A3" (footnote 36) but Appendix has Table A1, Table A2, Figure A3. Renumber as Figure A1 or Table A3/Figure A3 consistently.
- **Figure 2** note reads "...was submitted. conditional on county fixed effects." — incomplete sentence; also the figure shows 90th/mean/10th lines but it is unclear whether these are residualized percentiles or percentiles of residuals. Please clarify.
- **Table 1** note: "owner-ccupied" typo; "categeories" typo recurs in Tables 2–7 notes.
- **Figure 4/Table A2 sample restriction inconsistency:** Figure 4 note says spreads "over -50 bps and under 110 bps"; Table A2 note says "over -55 bps and under 90 bps." Reconcile.
- **Table A2 N = 135,099** vs. 157,332 in Table 3 — explain the sample difference (presumably the spread trimming and dropping Asian/Other), in the table note.
- Appendix Table A1 column headers are misaligned/duplicated ("FHA-HMDA - FHA-HMDA Optimal Blue"); the header row needs repair.
- Several appendix cells in Table A1 are blank (e.g. home value, LTV, interest rate for the HMDA column) without explanation. Add "n/a — not in HMDA."
- Table 4's dependent variable is described in the note as "discount points plus expected YSP," but the text calls it revenue from equation (1). Use consistent terminology.
- The abstract should report magnitudes (basis points, points, dollars), not just signs.

---

## 10. Recommendation

The core empirical contribution is valuable and the data are genuinely novel. I would encourage the authors to pursue publication, but the paper requires substantial revision before it is ready for a general-interest or top field journal. The most important revisions, in order of priority:

1. **Reframe the interpretation.** Replace "no discrimination" with "no differential price schedules." State clearly and prominently that the paper cannot distinguish borrower sorting from lender steering, and engage with the disparate-impact implication of incomplete pass-through combined with differential sorting.
2. **Formally test the two central claims**: (a) equality of point–rate schedules across groups (joint F-test); (b) that the points gap offsets the rate gap in a common dollar metric, with a standard error and under stated holding-period assumptions.
3. **Bring the liquidity data to bear** on the sorting interpretation, rather than relying on a single ≥3-months-reserves dummy in footnote 43.
4. **Address Optimal Blue selection** — both lender-level coverage and conditional match success — with diagnostics and a discussion of external validity.
5. **Repair the fee analysis**: clarify the $APOR^*$ construction, use loan-specific MI premiums, quantify the mechanical rate–fee relationship, show threshold robustness, and report power/confidence intervals in dollars.
6. **Report the revenue gap in the abstract and conclusion**, and moderate the "upper bound on profits" claim.
7. **Elevate Section IV.F.** The demonstration that HMDA APR-spread gaps are almost fully attributable to contract selection is a clean, important, well-identified result with direct implications for a large literature. It is currently buried as the fifth of six subsections.
8. Fix the numerous cross-reference, numbering, and equation-rendering errors listed in §9.

I want to close by reiterating the paper's genuine strengths: the FHA setting is a smart solution to the statistical-discrimination identification problem; the three-way merge is difficult and well documented in the appendix; and the central measurement insight — that a one-dimensional reading of mortgage price can manufacture apparent discrimination — is both correct and consequential. With sharper testing and more careful interpretive language, this could be an influential paper.