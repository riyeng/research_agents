# exp-12 review: COMPLETE

Run: 20261107_015610_ba09989a80
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

The paper links TRACE, Markit lending and NAIC holdings data in a new way and exploits AIG's 2008 securities-lending shutdown. It credibly documents that spreads widened, relative to other bonds, in bonds with greater pre-crisis AIG exposure, alongside first-stage declines in availability and lending. Empirical novelty and insight are moderate. Methodological novelty is low and theoretical novelty is absent. Reviewers split on policy novelty, between MEDIUM and LOW. The main gaps lie in support for the causal interpretation, not in the existence of the association:
- the pre-period is untested over 2006–07;
- non-lending AIG channels and issuer-level confounds are untested at the bond level;
- sample construction and coding of the treatment variable are undocumented;
- the abstract's 'important mechanism' claim is overstated relative to suggestive Section 5 evidence;
- some magnitude and generality statements are miscalibrated.
All repairs are feasible within the current data and design. The verdict is a resubmission requiring substantial re-analysis, not a different paper.

## Rationale

Scope of the evidence. The supplied manuscript text is truncated partway through Section 2. Table-level figures discussed below (Tables 2–9, observation counts, coefficients) come from the reviewers' citations in the ledger. I could not verify them directly against the text supplied, though no reviewer disputed any of them. The parts that are in the text are consistent with the reviewers' framing:
- the abstract's 'important mechanism' wording;
- the identification assumptions resting on timing and 'anecdotal evidence';
- the lending contraction dated from early 2008;
- the 10 bp benchmark for the cost comparison;
- the 'about 10 percent' interdealer base;
- the definition of lending insurers using any year-end loan during the sample;
- unmatched MSF bond-months coded as zero.

Strengths and best-case contribution. All three reviewers agree on the paper's strengths. It builds a new bond-level link between confidential TRACE trades (with dealer identifiers), Markit Securities Finance lending and availability data, and NAIC Schedule D insurer holdings. It pairs this with a clearly documented institutional shock: AIG's lending program was shut down while MetLife and other insurers continued lending. The design is a transparent continuous-exposure difference-in-differences. Availability, lending and rebate outcomes move with AIG exposure in a way that is plausibly a first stage. Credited at full strength, the contribution is reduced-form, bond-level evidence that a run-driven contraction in non-bank securities lending widened spot-market spreads in the affected bonds. The effect is about 2 bp per standard deviation of exposure and persists into 2010. Descriptive evidence on dealer adjustment accompanies it.

Soundness: current concerns. No issue was retracted. The live concerns fall into four clusters.

(1) Pre-trends and timing (I000016, I000003, narrowed I000009).
- Eq. (2) pools all of 2006–07 into the omitted baseline.
- The 'no difference before 2008Q4' claim therefore rests on 2008Q1–Q3. The paper itself places these quarters inside the gradual wind-down.
- The statement that this 'confirms the key parallel trends' is not supported.
- No reviewer rebutted this point, and the remedy is cheap.
- I000009 was narrowed to drop the sub-claim that a 2009–10 peak undermines the story, since the first stage also peaks in 2009. The 2008 proportionality diagnostic was explicitly downgraded to a secondary, unit-sensitive observation.

(2) Exclusion restriction and confounding (I000001, I000017, I000010, I000023, plus the Table 4 critiques I000002 and I000011).
- The debate usefully resolved one strand. All participants, including the originators, now agree that Table 7 does not support a bond-level fire-sale confound. The 2006-based interactions strengthen when contemporaneous AIG holdings are added, and the level coefficient has the wrong sign for fire sales.
- What remains is untested at the bond level: reduced AIG participation, dealer counterparty exposure to AIG, AIG-linked issuers, and issuer- or sector-specific crisis shocks.
- Balance is shown only at the portfolio level. There are no issuer or sector × time controls and no issuer clustering.
- Table 4 is an aggregate group-month regression with a single treated unit and unclustered SEs. Its unexplained observation counts make it uninformative for the bond-level confound it is cited against. Its own significant decline in AIG sales is an unexamined behavioural change.
- These concerns bear on the causal attribution to securities lending. They do not bear on the existence of the reduced-form association.

(3) Data construction (I000007, I000026, I000025, I000004, I000008, I000020, I000014, I000015).
- The regression samples (about 150k–178k bond-months) are well below the 279,404 in Table 1. They also vary with the base date of the exposure variable, and no inclusion rule is documented.
- A useful clarification from the debate: the spread is defined for all 279k observations. The two-sided-trading requirement therefore cannot explain this attrition. It remains a separate selection-into-sample concern (I000020).
- The treatment ratio uses an ex post lender definition, and its zero-coding conflicts with the text.
- The Section 5 dealer-variable sample sizes are internally inconsistent.
- There are several text–table inconsistencies.
None of these points was contested. Individually each is moderate. Collectively they bear on what population the headline coefficient describes.

(4) Mechanism and calibration (I000005, I000012, I000018, I000024, I000027, I000021, I000006, I000013, I000019, I000022).
- The abstract's claim that a shift to small trades among more dealers was 'an important mechanism' goes beyond evidence that Section 5 itself calls 'only suggestive'.
- Trade size is not measured. The interdealer outcome is a ratio whose denominator falls in treated bonds. Dispersion is a high-low range that rises mechanically with trade counts.
- The debate correctly withdrew the stronger claim that the channel is quantitatively small. The live claim is 'unsupported and unquantified'.
- I000027 was narrowed by its originator. The 2008 ratio rise cannot be explained by the denominator, so the ratio result is not purely mechanical.
- The 'at least 20 percent' cost increase rests on an old 10 bp benchmark rather than the sample's own spreads. Reviewers report a 26 bp median and put the implied increase at about 5–9%.
- The 'normal times' language extrapolates from 2009–10.

Procedural notes.
- Several current issue versions were revised in POST or round 2 and carry late_raised=true: I000009, I000011, I000012, I000017, I000018, I000024, I000027. No other reviewer had an opportunity to respond to these versions.
- These revisions narrowed rather than expanded the concerns, so their untested status does not increase the case against the paper.
- Engagement counts are low for many issues. Silence is not taken as confirmation. Where these issues stand, they do so because they are tied to specific, checkable manuscript content.
- All debate calls and all three POST assessments completed successfully.

Stated novelty.
- Empirical: MEDIUM, by unanimous reviewer judgement. The data linkage and the shock-based fact about lending-to-spot-liquidity spillover are new ingredients. Their reliability is bounded by the identification and documentation gaps.
- Methodological: LOW. The design is a standard continuous-exposure DiD.
- Theoretical: NONE. The paper has no model, and the authors state the analysis is not a direct test of search models.
- Policy: reviewers split. Two rate it MEDIUM, citing the shadow-banking run-risk link to OTC liquidity. One rates it LOW, citing a single episode, no counterfactual and the unsupported 'normal times' extrapolation. I record this disagreement rather than resolve it. Both views agree that policy relevance is real but bounded.

Insight. MEDIUM, unanimously. The dealer fill-order framing (Figure 1) and the AIG/MetLife contrast clearly illuminate where the identifying variation comes from. The mechanism section blurs 'offsetting substitute' and 'cost channel' and offers no discriminating test (I000024).

Repair scope. Level 2 from all three reviewers. Every requested repair can be done with the existing data and design:
- full 2006–07 leads and a joint test;
- issuer or sector × time effects and issuer clustering;
- a sample-construction table and a common sample;
- bond-level AIG-participation tests;
- volume-level interdealer outcomes;
- count-robust dispersion;
- recalibrated claims.

Verdict. The central reduced-form result is credible in outline, and nothing in the record shows it fails. Its causal interpretation, however, currently rests on an untested pre-period, a narrative exclusion argument and opaque sample construction. The advertised mechanism also needs downgrading. This is meaningful repair within the same paper, so the verdict is RESUBMIT. It is neither ACCEPT nor REJECT.

## Author letter

Dear authors,

Thank you for a well-motivated paper on an important question. The reviewers valued three features in particular:
- the new bond-level linkage of TRACE (with dealer identifiers), Markit Securities Finance, and NAIC Schedule D holdings;
- the clear institutional contrast between AIG's shutdown and the continued lending of MetLife and other insurers;
- the coherent first-stage movement in availability, lending and rebates.

The reduced-form finding, that spreads widened in bonds more exposed to AIG after the shutdown, is credible in outline. The reviewers also found that your Table 7 robustness works in your favour. Adding contemporaneous AIG holdings strengthens the 2006-based interactions, and the holdings coefficient has the opposite sign from a fire-sale confound. We encourage you to make this argument explicitly.

To support the causal and mechanism claims as currently written, several things are needed.

First, the parallel-trends evidence. Eq. (2) pools 2006–07 into the baseline. The only pre-shock quarters are 2008Q1–Q3, which your own account places inside the wind-down. Please report 2006–07 quarterly coefficients with a joint test, a bond-specific pre-trend, and placebo dates or placebo exposures.

Second, AIG-specific channels other than lending, and issuer-level confounding:
- Add issuer- or sector-by-time effects and cluster by issuer.
- Provide a bond-level balance table across the AIG exposure distribution.
- Test whether reduced AIG participation, dealer exposure to AIG, or AIG-linked issuers drive the result. Possible tests include contemporaneous AIG holdings interacted with post-shutdown dummies, and bonds AIG held but did not lend.
- Rebuild or reframe Table 4. It currently has a single treated unit, unclustered SEs, unstated units, and observation counts that do not reconcile with a 60-group panel.

Third, sample construction:
- Provide a step-by-step table linking the 279,404 bond-months to each regression sample.
- State how bonds issued after the base year, bonds with no lending-insurer holders, and unmatched MSF bonds are coded.
- Show results on a common sample.
- Address the ex post definition of 'lending insurer'.
- Reconcile the Table 1 anomalies and the text–table inconsistencies, including the 10 percent versus 0.27 interdealer share, the maturity statistics, the reversed liquidity min/max, the Figure 9b caption, and the fixed effects in Eq. 5 versus Table 9.

Fourth, the liquidity measure:
- Report the number of valid days or trades behind each spread.
- Report at least one alternative liquidity measure.
- Test whether the probability that a bond-month is observed varies with exposure × post.

Fifth, Section 5. Trade size is not measured, the interdealer outcome is a ratio whose denominator falls in treated bonds, and high-low dispersion rises with trade counts. Please estimate interdealer and client-dealer volumes separately, use a dispersion measure robust to trade counts, and add a trade-size outcome. Then either supply a mediation or heterogeneity analysis linking the size of the dealer shift to the size of the liquidity loss, or recast the abstract's 'important mechanism' as an accompanying pattern. Please also state clearly whether you view interdealer activity as an offset, a cost channel, or both.

Finally, recalibrate two sets of claims. Restate the 'at least 20 percent' cost increase against your sample's own spread distribution. Limit 'normal times' and general statements to what a relative, 2008–2010 cross-bond comparison can support.

We believe these revisions can be made with your existing data and would substantially strengthen the paper.

## Revision path

1. Event study. Extend Eq. (2) to quarterly interactions covering 2006–07. Report a joint pre-trend test and a bond-specific linear trend. Add placebo-date and placebo-exposure tests. Treat 2008Q1–Q3 as part of the wind-down, not as pre-period.

2. Confounding. Add issuer- or sector-by-time fixed effects, especially for financials and housing-linked issuers. Cluster by issuer and report wild-bootstrap or permutation inference where relevant. Provide a bond-level balance table across terciles of AIG exposure.

3. Exclusion restriction. Interact contemporaneous AIG holdings with post-shutdown dummies. Test AIG-held non-lendable bonds, AIG-linked issuers and dealer exposure to AIG. Redo the Table 4 sales test at bond level, or document units, scaling, panel composition and observation counts, and use inference appropriate for one treated unit. Make explicit the Table 7 argument against fire sales.

4. Data documentation. Provide an attrition table from 279,404 bond-months to each regression N, including Tables 8 and 9. State the coding rules for bonds issued after the base year, bonds with zero lending-insurer holdings and unmatched MSF bonds. Report main results on a common sample. Rebuild the lender set with information available as of 2006. Fix the Table 1 and text inconsistencies.

5. Outcome robustness. Report valid days or trades per bond-month and an alternative liquidity measure. Test for selection into observed bond-months by exposure × post. Discuss rebate-rate selection and lender composition.

6. Mechanism. Estimate interdealer and client-dealer volumes in levels or logs, and add a trade-size outcome. Use dispersion measures robust to trade counts and test the dealer-client versus interdealer difference directly. Either add a heterogeneity or mediation analysis, or soften the abstract to 'accompanied by'. Clarify the offset-versus-cost interpretation.

7. Calibration. Recompute the cost-increase statement against the sample's own spreads. Correct the 10 percent interdealer base and the 5% and 4% figures. Confine 'normal times' and generality language to the relative 2008–2010 effect.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The paper addresses an important question with a well-motivated shock and rich data. The reduced-form pattern is plausible: availability and lending fall with AIG exposure, and spreads widen in 2009-2010 with robust sign across exposure definitions. The causal attribution to securities lending rests on an exclusion restriction that is argued mainly by narrative and aggregate balance charts. AIG's broader distress and government rescue coincide with the shutdown, and issuer or sector confounding is not addressed. Pre-trend evidence is thin, the inference may understate uncertainty, and the mechanism and 'normal times' claims go beyond what the evidence supports. These issues require substantial re-analysis and recalibrated claims, but the project remains the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard exposure-based difference-in-differences with high-dimensional fixed effects and two-way clustering. The novelty is the use of an insurer-specific shutdown as the shock, not any new estimator. |
| empirical | MEDIUM | The authors assemble a new merged micro dataset (TRACE with dealer identifiers, Markit lending, NAIC Schedule D) and exploit a large, concentrated shock to corporate bond lending. This yields a first causal-style estimate of the lending-to-spot-liquidity link. Identification is not airtight, which bounds the contribution. |
| theoretical | NONE | There is no model. Search-based theories are used only to motivate the interdealer channel, and the paper says it is not a direct test of them. |
| policy | MEDIUM | The paper provides evidence that run-prone cash-collateral securities lending by non-banks can spill over to market liquidity. This is relevant to shadow-banking and insurer regulation, but the estimates are crisis-specific and reduced-form. |

Insight: MEDIUM — The institutional narrative is clear: AIG's shutdown came from a cash-collateral reinvestment run, while MetLife continued to lend. The paper links lending availability to dealer inventory and search, and it separates dealer-client and interdealer margins. The mechanism discussion is largely descriptive and not tested.
Repair scope: 2 — Repair uses existing data. It needs bond-level tests of AIG selling, issuer or sector controls, a longer pre-period, issuer-clustered inference, attrition and selection diagnostics, and a toned-down mechanism section. These are substantial re-analyses but not a new design.
Revision path: (1) Address the exclusion restriction directly. Use bond-level data on AIG's sales and holdings changes and control for issuer or sector by time effects, including AIG-linked issuers and the financial sector. Add placebo or alternative-treatment tests, for example other distressed lenders, bonds AIG held but did not lend, and bonds held by AIG but not lendable. (2) Show a longer pre-period event study (2006-2007 quarters) with the pre-trend coefficients tabulated. Reconcile the timing of the liquidity decline with the first stage, separating 2008Q3, 2008Q4 and 2009. (3) Provide bond-level balance tables on AIG-heavy versus other-insurer-heavy bonds. Report the observation attrition from 279k to about 150k and its correlates. Address selection in the realized-spread measure, which requires two-sided daily trading, including its sensitivity to trade size and volume changes. (4) Cluster at the issuer level and report randomization or wild-bootstrap inference given concentrated exposure. (5) Reframe Section 5 as descriptive and fix the numerical inconsistencies in the interdealer share and the benchmark percentage claims. Temper the 'normal times' and mechanism statements. Consider scaling the reduced form by the first stage.

### Data_Scientist: OK

Verdict: RESUBMIT
The question is important, the data merge is valuable, and the quasi-experiment is credible in outline. The reduced-form pattern is internally coherent across availability, lending, rebate and spreads. However, several data-construction and measurement choices are insufficiently documented or validated: unexplained sample attrition, a noisy spread measure, coding of missing values as zero, and a short or pooled pre-period. The mechanism claim in the abstract is stronger than the evidence supports. The AIG fire-sale check is weakly powered and in places contradicts the text. Table 1 contains visible anomalies and inconsistencies with the text. These point to local re-analysis and reframing, not a different paper, so I recommend resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimator is a standard exposure-based difference-in-differences with high-dimensional fixed effects. The novelty lies in assembling and merging the data, not in a new technique. |
| empirical | HIGH | The paper builds a new bond-level merge of regulatory TRACE, Markit lending data and NAIC holdings. It exploits a major institutional shock to document a link between securities lending and OTC liquidity. By the authors' account this link had not been shown at the bond level, and I did not check that independently. The data and question are substantively new, although identification caveats remain. |
| theoretical | LOW | There is no formal model. The interpretation borrows qualitatively from search-based OTC theory, and the authors state the work is not a direct test of those models. |
| policy | MEDIUM | The paper documents a run-risk channel from non-bank securities-lending cash-collateral reinvestment to market liquidity. This is relevant to shadow-banking and insurer regulation, but the quantification is bounded and rests on a single episode. |

Insight: MEDIUM — Figure 1 and the institutional narrative (dealer borrowing as a substitute for inventory or interdealer search, AIG versus MetLife) explain the identifying variation clearly. The link to interdealer trading is a useful but only suggestive account of how the shock propagates, and its quantitative contribution is not established.
Repair scope: 2 — The concerns can be addressed with existing data: document sample construction, add alternative liquidity measures, run longer pre-trend and placebo tests, add issuer or sector controls, run bond-level AIG sale tests, and reframe the mechanism claims. Within-data re-analysis is substantial but does not require a new design.
Revision path: (1) Reconcile sample counts: 279,404 → 150,451 → 83,928. Document how missing MSF matches, missing AIGFrac, bonds issued after 2006 and bonds with no lending-insurer holders are coded, and show results on a balanced or consistently defined sample. (2) Report alternative liquidity measures (Amihud, imputed round-trip cost, Roll) and the number of trading days behind each bond-month spread. (3) Extend the event study with 2006–07 quarterly pre-period coefficients, placebo exposure and placebo dates, issuer or sector × time controls, issuer-level clustering, and a control for AIG's own distress-related bond sales at the bond level. (4) Recompute the economic-magnitude statement against sample-appropriate spreads. (5) Separate the mechanical content of the interdealer and price-dispersion analysis from the causal content. Provide a trade-size measure, a formal mediation decomposition, and a count-adjusted dispersion measure, or soften the abstract's mechanism claim. (6) Correct the Table 1 anomalies and the text–table inconsistencies.

### Theorist: OK

Verdict: RESUBMIT
The core reduced-form finding, that liquidity fell more in bonds with higher AIG exposure after the shutdown, is plausible and supported by consistent first-stage evidence and robustness variants. Several claims go beyond what the evidence supports. The parallel-trends test covers only 2008Q1 onward. Issuer-level confounds and AIG-specific behaviour (reduced trading, government rescue) are not ruled out at bond level. The mechanism claim in the abstract rests on suggestive evidence. By the paper's own coefficients the interdealer channel could account for only roughly 10-20% of the liquidity effect, even if the Table 8 correlations were causal. Some magnitude statements are miscalibrated or inconsistent with Table 1. These problems call for meaningful but feasible repair within the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The estimator is a standard exposure-based difference-in-differences. The novelty lies in the data linkage and in the use of AIG's lending shutdown as an instrument-like shock, not in new econometric technique. |
| empirical | MEDIUM | The paper links bond-level trades (with dealer identifiers), bond-level lending and insurer holdings. It uses this to give causal-style evidence on the lending-to-liquidity link, which the authors say previous work had not connected. The shock is well chosen. Identification and mechanism gaps limit how far the contribution extends. |
| theoretical | NONE | The paper contains no formal model or derivation. It refers to search-based OTC theory only qualitatively, and explicitly says its analysis is not a direct test of those models. |
| policy | LOW | The paper relates the results to run risk in non-bank securities lending and shadow banking. It offers no policy analysis, welfare assessment or counterfactual beyond the single AIG episode. |

Insight: MEDIUM — The dealer-sourcing logic (Figure 1) and the substitution toward interdealer markets are a useful, intuitive framing. The comparison of the shutdown with MetLife's continued lending is illuminating. The mechanism section is thin on structure, however, and does not link the evidence to a quantitative account of the liquidity effect.
Repair scope: 2 — The repairs fit within the existing data and design. They are: pre-period event-study coefficients, issuer-by-time controls and issuer clustering, bond-level tests of AIG trading, handling of sample selection from the spread measure, a trade-count-robust dispersion measure, a mediation or decomposition exercise, and recalibrated magnitude and mechanism claims. This is substantial but not a new paper.
Revision path: (1) Extend the quarterly event-study to the full 2006-2007 pre-period and test for pre-trends jointly. (2) Add issuer-by-time or sector-by-time fixed effects, and cluster by issuer. (3) Provide bond-level evidence that AIG's own trading, sales or holdings changes in the treated bonds do not drive the result, and reconcile the significant Table 4 four-year coefficients. (4) Address selection into the liquidity sample, for example by using a liquidity measure that does not require same-day two-sided trades or by showing a balanced panel. (5) Replace the high-low price range with a measure robust to the number of trades. (6) Either supply direct evidence on trade size and a mediation or decomposition of the liquidity effect through interdealer variables, or recast Section 5 as descriptive and tone down the abstract's mechanism claim. (7) Fix the numerical inconsistencies, such as the 10% versus 27% interdealer share and the '≥20%' trading-cost claim. (8) Restrict 'normal times' and 'several years' language to what the 2008-2010 window supports.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The core reduced-form finding is credible in outline. Availability and lending fall with AIG exposure, spreads widen in 2009–10, and the sign is stable across exposure definitions. Table 7 does not show a fire-sale confound; the 2006-based interactions strengthen once actual AIG holdings are controlled, and the AIG holdings coefficient has the opposite sign from a fire-sale story. But the causal attribution to securities lending rests on an exclusion restriction argued mainly by narrative and aggregate balance charts, and the pre-trend evidence is weak. The 'placebo' quarters sit inside the gradual wind-down, with no 2006–07 leads or joint test. Issuer and sector confounds are not addressed, and clustering ignores issuers. Sample construction is opaque, with 279k observations falling to about 150k and a lender definition that uses post-2006 information. The Section 5 mechanism claim in the abstract is not supported: trade size is never measured, the headline interdealer outcome is a ratio whose denominator falls in treated bonds, and the paper itself calls the results suggestive. The magnitude claims also need recalibrating. These are material but repairable with existing data, so the project survives as substantially the same paper. I weigh the debate as follows. It weakened some of my sub-points: the timing of the peak is consistent with the first stage, and the Table 7 reading is not evidence of an AIG-specific confound. It strengthened the sample-construction and ratio-denominator concerns.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard continuous-exposure difference-in-differences with high-dimensional fixed effects and two-way clustering. The novelty lies in the shock and the data linkage, not in any estimator. Using AIG's share of lending-insurer holdings as a shift-share-style exposure is sensible but conventional. |
| empirical | MEDIUM | The paper links confidential TRACE trades (with dealer IDs), Markit lending and availability data, and NAIC Schedule D holdings at the bond level. It exploits a large, institutionally documented shock to corporate bond lending. This gives a new reduced-form fact about the lending-to-spot-liquidity link, and the first-stage outcomes move sensibly. Opaque sample construction and an unproven exclusion restriction limit how firm the contribution is. |
| theoretical | NONE | There is no model or derivation. Search-based OTC theory motivates the interdealer discussion only qualitatively, and the authors say the analysis is not a direct test of it. |
| policy | MEDIUM | The paper shows that a run on non-bank cash-collateral securities lending can spill over to spot-market liquidity. This is relevant to shadow-banking and insurer regulation. The evidence is a single crisis episode and a reduced-form relative effect, with no welfare or counterfactual analysis, which bounds the contribution. |

Insight: MEDIUM — Figure 1's dealer-sourcing logic and the AIG versus MetLife contrast clearly explain the identifying variation and why lending supply should matter for spot liquidity. Separating dealer-client and interdealer margins is a useful framing. The mechanism section is largely descriptive. It does not distinguish an offsetting interdealer substitute from a cost-creating channel, and it does not quantify the channel's contribution.
Repair scope: 2 — All repairs can be done within the existing data and design. They are: full 2006–07 pre-trend event study with a joint test; issuer/sector × time controls and issuer clustering; a documented sample-construction and attrition table; a common-sample comparison across tables; bond-level and AIG-participation tests; interdealer outcomes in levels, not only as ratios; and a toned-down mechanism and magnitude discussion. This is substantial re-analysis but not a different paper.
Revision path: (1) Extend Eq. (2) to quarterly coefficients over 2006–07, report a joint pre-trend test and a bond-specific linear pre-trend, and run placebo dates; do not use 2008Q1–Q3 as pre-period, since the wind-down had already begun. (2) Document sample construction step by step, from 279,404 bond-months to each regression sample. State how bonds with no 2006 holder, bonds issued after 2006 and bonds with zero lending-insurer holdings are coded, and show the main result on a common sample. Build the lender set using information available as of 2006. (3) Add issuer- or sector-by-time effects, cluster by issuer, and use wild-bootstrap or permutation inference. Provide a bond-level balance table across AIGFrac. (4) Address non-lending AIG channels: interact contemporaneous AIG holdings with post-shutdown dummies, and test AIG-held non-lendable bonds, AIG-linked issuers and dealer exposure to AIG. Reframe or redo the Table 4 check at bond level, with units, panel balance and an explanation of the observation counts. (5) Show robustness of the spread to composition by reporting days or trades per bond-month, an alternative liquidity measure, and an analysis of whether observation probability varies with AIGFrac × post. (6) For Section 5, estimate interdealer and client-dealer volumes separately in levels or logs, use a trade-count-robust dispersion measure, and either supply a mediation-style heterogeneity analysis or recast the abstract's mechanism claim as 'accompanied by'. Clarify whether interdealer activity is an offset or a cost channel. (7) Recalibrate the '20 percent' claim against the sample's 26bp median spread, fix the Table 1 and text inconsistencies, and limit 'normal times' language to the 2008–2010 window.

### Data_Scientist: OK

Verdict: RESUBMIT
The question is important and the merged data are valuable. The reduced-form pattern (availability, lending and rebate fall and spreads widen with AIG exposure, across three exposure timings) is coherent and credible in outline. The debate removed or weakened two strands of criticism. Table 7 is partial evidence against a bond-level fire-sale confound, because the 2006-based interactions strengthen and the sign of AIGFrac_y runs the other way. A product-of-coefficients mediation share cannot show the channel is small. The central problems that remain are data-construction and identification gaps. These are the undocumented 279k to 150k sample attrition, which varies with the base date of the exposure variable. There is a treatment variable defined with ex post lender status and an unclear zero coding that conflicts with Table 1. The pre-period is untested over 2006-07. Issuer or sector confounds and non-sales AIG channels are untested at the bond level. Section 5's dealer variables have inconsistent samples and ratio and range constructions that can move mechanically. The mechanism claim in the abstract goes beyond the evidence. Each of these can be addressed with existing data, so the project is the same paper after substantial re-analysis and recalibration of claims.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard continuous-exposure difference-in-differences with bond and month fixed effects and controls interacted with time. The new element is using the AIG lending shutdown as the shock, not an estimator. |
| empirical | MEDIUM | The authors assemble a new bond-level merge of confidential TRACE (with dealer IDs), Markit Securities Finance and NAIC Schedule D holdings. They use it to link a lending-supply shock to spot-market liquidity, and also to dealer and interdealer behavior. That is a useful new fact base. I lower my PRE rating from HIGH because the single-episode design, the undocumented sample construction and the unresolved exclusion restriction bound how far the empirical contribution can be relied on. |
| theoretical | NONE | There is no model. Search-based OTC theory is used only to motivate the interpretation, and the authors say the analysis is not a direct test of it. |
| policy | MEDIUM | The paper links run-prone, non-bank cash-collateral securities lending to the liquidity of an OTC market, which bears on shadow-banking and insurer regulation. There is no welfare or policy evaluation, and the estimates come from one crisis episode and are relative effects. That bounds the contribution. |

Insight: MEDIUM — Figure 1's dealer-sourcing logic and the AIG versus MetLife contrast explain clearly where the identifying variation comes from. The interdealer discussion is only suggestive. It reads one reduced-form pattern as both a compensating margin and a cause of the liquidity loss, and it offers no discriminating test or decomposition.
Repair scope: 2 — Most repairs use the existing data and design. They are: a documented step-by-step sample construction table and common-sample results, 2006-07 quarterly leads with a joint test, issuer or sector controls and issuer clustering, bond-level AIG trading evidence, a check of treatment-variable coding, alternative liquidity and dispersion measures, volume-level interdealer outcomes, and recalibrated claims. This is substantial re-analysis but not a new design.
Revision path: (1) Add a sample-construction table linking the 279,404 bond-months in Table 1 to each regression N (Tables 2, 3, 5, 6, 7, 8, 9). State how bonds issued after the base year, bonds with no lending-insurer holders (a 0/0 ratio) and unmatched MSF bonds are coded. Report the main result on a common sample. (2) Document the construction of AIGFrac/InsFrac, including the ex post definition of 'lending insurer' and the zero-share inconsistency between Section 2 and Table 1. Reconcile the Table 1 anomalies (liquidity min/max and quartiles, maturity, the 10% versus 0.27 interdealer share). (3) Extend the event study to 2006-07 quarterly leads with a joint pre-trend test, add placebo dates, and add issuer or sector × time controls with issuer-level clustering. Present bond-level balance across AIGFrac. (4) Add bond-level evidence on AIG participation and an interaction of contemporaneous AIG holdings with post-shutdown periods, to separate holdings channels from the lending channel. Rework Table 4 (units, scaling, panel balance, inference with one treated unit). (5) Report alternative liquidity measures and the number of days or trades behind each spread. Use a trade-count-robust dispersion measure. (6) Estimate interdealer and client-dealer volumes in levels or logs, and add a trade-size outcome. Either provide a real mediation or heterogeneity test or recast Section 5 as descriptive and soften the abstract's 'important mechanism'. (7) Recompute the cost-increase statement against the sample's own spreads, and restrict 'normal times' language to the 2008-2010 window.

### Theorist: OK

Verdict: RESUBMIT
The central reduced-form finding is credible in outline. Bonds with higher pre-crisis AIG exposure show lower availability and lending and wider spreads after the shutdown. Robustness to exposure timing is reasonable. The debate removed some weaker objections. Table 7 does not support a fire-sale confound, because the 2006-based interactions strengthen and the AIGFrac_y sign runs the wrong way for fire sales. The 279k-to-150k attrition cannot be blamed on the two-sided-trading requirement, since Table 1 already reports Liquidity for all 279,404 observations. What remains is substantive but repairable. The parallel-trends evidence does not cover 2006–07, and the 'placebo' quarters sit inside the gradual wind-down. Non-sales AIG channels and issuer-level confounding are untested at the bond level. Sample construction and exposure coding are undocumented. The mechanism claim in the abstract goes beyond evidence that Section 5 itself calls suggestive. The headline magnitude and 'normal times' statements are miscalibrated. These all call for re-analysis on existing data and recalibrated claims, not a different paper, so RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The design is a standard continuous-exposure difference-in-differences with bond and month fixed effects and bond characteristics interacted with time. The new element is the choice of shock and the data linkage, not any estimator or identification device. |
| empirical | MEDIUM | The paper links confidential TRACE trades with dealer identifiers, Markit bond-level lending and NAIC bond-level insurer holdings. It uses a large, institutionally documented lending contraction to estimate a bond-level spillover from the lending market to spot-market liquidity. The first-stage outcomes (availability, lending, rebate) move in the expected direction. Identification gaps (pre-trends, non-lending AIG channels, issuer confounding) and undocumented sample construction keep this at MEDIUM. |
| theoretical | NONE | There is no model, derivation or comparative-statics prediction. Search-based OTC theory is invoked qualitatively, and the authors say the analysis is not a direct test of it. |
| policy | LOW | The paper draws a shadow-banking run-risk implication: non-bank cash-collateral lending can spill over to OTC liquidity. It offers no policy evaluation or welfare analysis. The evidence is a single crisis episode, and the 'normal times' extrapolation is not supported. |

Insight: MEDIUM — The dealer-sourcing framing in Figure 1 and the AIG versus MetLife contrast explain clearly where the identifying variation comes from. They also make it plausible that lendable supply matters for dealer inventory management. The mechanism section is thinner. It reads one reduced-form pattern (a rising interdealer share) as both a cushion and a cause of the liquidity loss, and it offers no discriminating test or quantitative link to the liquidity effect.
Repair scope: 2 — The reduced-form contribution can be repaired with the existing data and design. The repairs are: a full 2006–07 quarterly event study with a joint pre-trend test, issuer or sector × time effects and issuer-level clustering, documentation of sample construction, bond-level AIG trading evidence, count-robust dispersion, a separate interdealer volume outcome, and a recalibrated mechanism section. This is substantial re-analysis, but the paper stays the same paper.
Revision path: (1) Extend Eq. (2) to quarterly coefficients over 2006–07 with a joint test and a bond-specific linear pre-trend. Treat 2008Q1–Q3 as part of the wind-down, not as placebo quarters. (2) Add issuer-by-time or sector-by-time fixed effects (financials and housing-linked issuers in particular). Cluster at the issuer level. Provide a bond-level balance table across AIGFrac. (3) Give a step-by-step sample-construction table from 279,404 bond-months to each regression sample. Show the main results on a sample common to all tables. State how bonds with no 2006 lending-insurer holder, bonds issued after 2006, and unmatched MSF bonds are coded. Address the ex post definition of lending insurers. (4) Address the exclusion restriction more directly. Use bond-level AIG sales and holdings changes, bonds AIG held but could not lend, and AIGFrac_y interacted with post-shutdown dummies. Rebuild Table 4 with documented units, scaling, panel composition and inference suited to a single treated unit. (5) Show that the spread result survives selection into computable spreads. Report days per bond-month, use an alternative liquidity measure, and test whether observation probability varies with AIGFrac × post. (6) Recast Section 5 as descriptive, or add a real mediation design, for example heterogeneity in the size of the interdealer shift. Estimate interdealer volume in levels or logs separately from the ratio. Use count-robust dispersion. Reconcile the Table 1, 8 and 9 sample sizes. (7) Fix the magnitude statements ('at least 20 percent' against a 26bp median, the 10 percent base for the interdealer ratio, the 5%/4% figures) and the Table 1 anomalies. Narrow the 'normal times' and generality language to the 2008–2010 window.

## Current issue record

### I000001 / version 2

Originator: Econometrician; stance: MAINTAIN
The exclusion restriction is not established. The treatment (AIG's pre-crisis share of a bond's lending-insurer holdings) identifies the effect of the lending shutdown only if AIG's concurrent distress, rescue and balance-sheet changes affect bond liquidity solely through reduced lending. The shutdown coincided with AIG's near-failure, CDS/mortgage losses, rating downgrades, government intervention and asset-management changes. The lending program began shrinking in early 2008. The argument that the shutdown was unrelated to corporate bond liquidity rests on anecdote (Peirce 2014, press reports) and on the assertion that less than 20% of cash collateral was reinvested in corporate bonds. Non-sales AIG channels are untested at the bond level: reduced AIG trading and participation, dealer counterparty exposure to AIG, and the liquidity of AIG-linked issuers. In Table 2 the 2008 liquidity coefficient is significant (-0.056*) while the 2008 lending coefficient is not (-0.008), which suggests a non-lending component in the early period. Table 7 does show the 2006-based coefficients are not weakened by controlling for AIG's actual holdings. That mitigates a fire-sale confound but does not test these other channels.
AIG was failing in many ways at once, so a worse bond market for AIG-held bonds may not be due specifically to the end of its securities lending. The paper's checks address only one of these other channels, AIG selling.
Severity: 6.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000002 / version 1

Originator: Econometrician; stance: MAINTAIN
The check that AIG did not disproportionately sell bonds (Table 4, Eq. 3) cannot rule out the confound it targets. It is a group-month panel of about 60 life-insurance groups with a single treated unit (AIG) and robust standard errors not clustered. The outcome is aggregate sales or purchases, not bond-level sales in AIG-heavy bonds. Even so, the four-year window finds a significant decline in AIG sales (-0.451*, -0.488***) and weakly in purchases. The paper explains this as 'careful management', but a change in AIG's trading behavior is itself a candidate confound for bond-specific liquidity. AIG's holdings may also be reshuffled at bond level through the lending channel.
Looking at AIG's total bond sales does not show whether AIG traded the specific bonds that later became less liquid.
Severity: 5.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
Parallel-trend support is thin and comparability of 'observationally identical' bonds is asserted rather than demonstrated. The event study (Eq. 2) includes quarterly interactions only from 2008Q1, so the pre-period (2006-2007) is collapsed into the baseline and no long pre-trend coefficients are shown. Figures 4-5 compare aggregate portfolio composition (broad categories, rating, maturity, a liquidity tercile) between AIG and other insurers, not bond-level balance across AIGFrac exposure. The controls (rating, amount, issue size, bond type, maturity, age, held-by-insurer dummy) omit issuer, industry or financial-sector effects interacted with time, although AIG's holdings are plausibly tilted to particular issuer groups. These groups were hit differently by crisis shocks. Results move when the InsFrac control is added (Table 2, col. 1 vs 2), which the authors read as evidence of confounding. This suggests residual selection on unobservables is plausible. The treatment is also zero for a large fraction of bonds (median 0, 75th percentile 0.08), so identification is driven by a minority of bonds.
The paper does not show that AIG-heavy bonds were on the same liquidity path as otherwise-similar bonds before 2008, nor that they were similar in issuer type.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
Inference and sample selection are under-documented. (i) Clustering is by bond and month, but AIG exposure is concentrated and likely correlated across bonds of the same issuer, so issuer-level (or exposure-cluster) clustering is needed. (ii) The estimation sample is 150,451 observations in Table 2 versus 279,404 in Table 1, with no explanation, and the text reports 'more than 3,000 bond clusters' against 17,994 bonds. Attrition is likely correlated with illiquidity. (iii) The realized-spread measure requires both client buys and client sells in a day. Volume falls in AIG-heavy bonds (Table 2, col. 6), and the shift toward smaller trades documented in Section 5 changes the mix of trade sizes. The spread measure is therefore subject to selection and composition effects that can confound the estimated 'liquidity' effect. (iv) Several alternative specifications (Table 3, restricted sample) have weaker significance (2008 insignificant, 2010 only at 10%), and the 'not dependent on clustering' claim is only asserted ('available on request').
The standard errors may be too small and the liquidity measure only exists for bonds that keep trading, which could distort the results.
Severity: 4.5; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Econometrician; stance: MAINTAIN
The mechanism claim in the abstract ('an important mechanism behind the decrease ... was a shift towards relatively small trades among a greater number of dealers') is stronger than Section 5 supports. Section 5 only repeats the reduced-form difference-in-differences on interdealer outcomes. It does not establish mediation of the liquidity effect. Several estimates are weak (log dealers insignificant in 2008 and 2009; dealer volume share significant only at 10%). The price-dispersion and Table 8 results are conditional correlations, which the authors concede are 'only suggestive of the causality'. The rise in interdealer activity could simply reflect less liquid bonds trading with longer intermediation chains. Magnitudes in the text are inconsistent with the tables: the text says the interdealer ratio averages 10 percent and rises about 10 percent, but Table 1 shows a mean of 0.27, implying roughly a 4-6 percent rise. The 'general equilibrium' and 'passed on to clients' statements follow from descriptive patterns.
The evidence shows that interdealer trading changed alongside the shutdown, not that it is the reason liquidity fell.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The economic-magnitude and generalization statements are overstated. (i) The 'at least 20 percent' cost increase uses an approximately 10bp benchmark for small traders from older studies, while the authors' own sample median realized spread is 26bp (about 8 percent) and mean liquidity is -0.41pp. (ii) The estimates are reduced-form effects of a one-off AIG exposure on liquidity, not an elasticity of liquidity with respect to lending, since no first-stage scaling is given. They include substitution by other lenders and dealers. (iii) The claim that the interdealer market 'could not fully compensate even in normal times' relies on 2009-2010, an unusual post-crisis period with ongoing rescue programs and a falling lending market. The 2010 effect is also weaker in some specifications (Table 3). Table 1's liquidity minimum and maximum also appear reversed.
The size and 'normal times' conclusions go further than the data, which cover one crisis episode and mixed benchmarks.
Severity: 3.8; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Estimation-sample construction is opaque. Table 1 reports 279,404 bond-months for 17,994 bonds, but the Table 2 regressions use 150,451 observations (127,356 for rebate). Tables 3 and 5 use 83,928 and 177,778, and Table 6 uses 155,146, so the sample changes with the definition of the exposure variable. The text says only 'more than 3,000 bond clusters'. The paper does not explain how bond-months fall out, or how AIGFrac2006 and InsFrac2006 are defined for bonds issued after 2006 or for bonds with zero lending-insurer holdings (a 0/0 ratio, 25th percentile = 0). It does not say whether such bonds are dropped or coded as zero, which would make a heterogeneous population act as the untreated group. Restricting to bonds still held at end-2010 (Table 3) also conditions on a post-treatment outcome. If attrition or coding correlates with exposure and liquidity, the DiD coefficients are contaminated.
More than half the observations drop out between the descriptive table and the main regressions, and the paper never says why or who is lost. How never-held, newly issued and non-lending-held bonds are treated is also unclear, so the comparison group may not be what it appears.
Severity: 5.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The dependent variable is the negative of the difference between the daily volume-weighted average dealer-sell and dealer-buy prices, averaged over trading days. It is not a matched or round-trip cost estimate. It is therefore sensitive to the intraday timing and size mix of trades. Table 1 shows positive values (a 'min' of 0.9, meaning sell price below buy price) and implausible quartile ordering (P25 = −0.08, P75 = −0.56), pointing to noise or labelling errors. Spreads exist only on days with both client buys and client sells. Table 2 shows trading volume falls in treated bonds, so the days or trades contributing to a bond-month may change systematically with treatment. No alternative standard liquidity proxies (e.g. Amihud, imputed round-trip cost, Roll) and no count of valid days per bond-month are reported. The headline 2 bp effect could partly reflect composition or sampling changes in measurement.
The liquidity measure is computed in a way that can change just because fewer or different trades occur. If treated bonds trade less, the measure may shift for reasons unrelated to true trading costs.
Severity: 5.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: Data_Scientist; stance: NARROW
Parallel-trend and placebo evidence do not cover the relevant window. Eq. (2) pools all of 2006-2007 into the omitted baseline and adds only 2008Q1-2009Q1 quarterly coefficients. The 'no difference before 2008Q4' finding therefore rests on 2008Q1-Q3, which fall inside the gradual wind-down: the paper dates the contraction to early 2008, and availability is already significantly lower by 2008Q3. No 2006-07 quarterly coefficients, joint pre-trend test, bond-specific trend, placebo date or placebo exposure is reported. The Lehman failure and peak dealer funding stress coincide with the shock window, so exposure-correlated crisis shocks cannot be separated from the lending shutdown. The 2009-2010 peak of the liquidity effect is not itself evidence against the story, since the first-stage coefficients peak in 2009 as well. As a secondary diagnostic only, the liquidity effect is relatively larger compared with the first stage in 2008 (ratio of about 5-7) than in 2009 (about 2-3). Outcome units differ, so this is not a test.
The check that treated and comparison bonds moved together before the shock mostly looks only at the few quarters right before the shutdown, which were already part of the wind-down. It does not cover the earlier 2006-07 period, so a pre-existing divergence or a crisis shock tied to AIG exposure cannot be ruled out.
Severity: 5.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000010 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Comparability of high- and low-AIGFrac bonds is argued from portfolio-level composition (Figs 4–5, AIG vs other life insurers' holdings by broad category) and not from balance on bond-level characteristics across the treatment-intensity distribution. AIGFrac2006 is a ratio of AIG holdings to lending-insurer holdings, and it conflates concentrated AIG holdings with small total insurer holdings. Controlling linearly for InsFrac × month does not control for AIG's actual share of amount outstanding. The listed controls (rating, size, type, maturity, age, held-by-any-insurer) omit issuer or sector exposure, although AIG's bond portfolio was plausibly tilted toward financial-sector or other crisis-sensitive issuers. Treatment is plausibly correlated within issuer, but standard errors are clustered by bond and month only. The paper asserts the controls are 'all available' and the bonds 'observationally identical' without showing a balance table.
AIG's bond choices were not random. The paper shows AIG's overall portfolio looks similar to other insurers' but never shows that bonds AIG held heavily look like otherwise similar bonds it didn't. If they were concentrated in crisis-exposed issuers, the liquidity drop could reflect issuer-level distress and not lending.
Severity: 6.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000011 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The check against AIG fire-sales (Eq. 3, Table 4) uses an aggregate group-month panel and cannot establish the claim it is cited for. (i) It compares aggregate monthly corporate-bond sales and purchases across the 'largest 60' insurance groups with a single treated unit (AIG), using heteroskedasticity-robust standard errors that are not clustered by group. Inference with one treated unit is unreliable, and no permutation or wild-bootstrap procedure is given. (ii) The outcome is not bond-level, so it cannot show whether AIG sold high-AIGFrac bonds disproportionately. (iii) Units are unspecified and dollar levels are not logged or scaled by holdings, so a zero coefficient is uninformative about magnitude. (iv) Panel construction is hard to reconcile with the text. The text describes 60 groups and 'two-year' and 'four-year' windows. The table labels them 2007-2009 and 2006-2010 and reports N = 2,195 / 2,057 / 4,200 / 4,200. A balanced 60-group panel over 60 months would give 3,600, not 4,200, and columns 3 and 4 have identical N while columns 1 and 2 differ. How zero-sale months and unmatched bonds are handled is not stated. (v) The four-year window shows significantly lower AIG sales (-0.451*, -0.488***), which the text describes as 'if anything'. That is a sizeable change in AIG's behaviour that is not examined at the bond level. Table 7 is not evidence of a fire-sale confound (its AIGFrac_y sign cuts the other way), so the open issue is non-sales AIG behaviour, which Table 4 cannot test either.
The test that AIG did not dump bonds uses AIG's total sales against other insurers, with one AIG unit and observation counts that do not match the described design. It cannot show whether AIG traded the specific bonds that later became less liquid.
Severity: 4.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000012 / version 2

Originator: Data_Scientist; stance: NARROW
The abstract says a shift toward relatively small trades among a greater number of dealers is 'an important mechanism'. The evidence does not establish this. (i) No trade-size variable is analysed. 'Smaller trades' is inferred from lower dealer volume shares (Table 9 col. 3), but the mean share of volume per active dealer equals 1/(number of dealers), so shares fall mechanically when dealer count rises. (ii) The log(dealers) coefficient is insignificant in 2008-09 (0.070, 0.077) and significant only in 2010 (0.111**). (iii) The headline interdealer outcome is a ratio of interdealer to total volume, and total volume falls in treated bonds (Table 2 col. 6), so the ratio can rise through its denominator. No volume levels or logs are estimated. (iv) Price dispersion is a daily high-minus-low range, which rises mechanically with trade count. (v) Table 8 reports conditional correlations only, and Section 5 itself says the results are 'only suggestive of the causality'. No mediation, heterogeneity or instrumental analysis links the size of the interdealer shift to the size of the liquidity loss. Simple product-of-coefficients arithmetic is not informative about the channel's share, because the proxies are noisy and overlapping, so the right claim is 'unsupported and unquantified'. It should not be 'quantitatively small'.
The paper says a move to more, smaller dealer trades is an important reason liquidity fell. Trade size is never measured, some of the pattern is built into how the variables are constructed, and nothing links the size of the dealer shift to the size of the liquidity loss. The claim should be stated as an accompanying pattern, not a demonstrated cause.
Severity: 5.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000013 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The economic-magnitude statement is miscalibrated. The 2 bp effect per one-standard-deviation of AIG exposure is benchmarked against a roughly 10 bp trading cost from Hong–Warga (2000) and Schultz (2001), concluding that costs rose 'by at least 20 percent'. The authors' own sample median realised spread is 26 bp (mean about 41 bp), which implies roughly 5–9%. The authors concede the benchmark may be high. 'At least' is therefore unjustified. The result is also a reduced-form effect per unit of AIG exposure and is not scaled to the change in lending or availability.
The paper says trading costs rose by at least 20 percent, but that uses an old low benchmark. Against the paper's own spreads, the rise is closer to 5–9 percent.
Severity: 3.0; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000014 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The Markit-derived outcomes have measurement problems. Unmatched or missing bond-months are coded as zero availability and zero loans, so changes in MSF reporting coverage or lender participation would mechanically move these outcomes if correlated with AIG exposure. The AIG programme's own reporting is not discussed. The rebate rate is observed only when a loan exists (127,356 of 150,451 observations in Table 2), and loans fall for AIG-exposed bonds, so selection varies with treatment. The remaining loans come from different lenders with lender-specific cash-reinvestment returns, so a falling rebate cannot be read as 'more special' bonds. The lending-market results are used to validate the shock and its transmission.
Missing lending data are treated as zero, and the rebate rate is only observed when a loan exists. After AIG left, the rebate on its bonds comes from a different set of lenders, so the data cannot confirm that these bonds became scarcer.
Severity: 3.5; confidence: 4.5
Late: False; later valid response opportunities: 4

### I000015 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Several internal inconsistencies between the text and Table 1 and the figure captions raise data-quality concerns. (i) The text says the average interdealer volume share is 10 percent, so a 1 pp rise is about 10 percent. Table 1 reports 0.27, so the proportional increase is about 4 percent. (ii) The text states a median initial maturity of 9 years and residual maturity of 5 years. Table 1 shows identical quartiles (2.67 / 5.17 / 8.5) for both variables, and an initial maturity minimum of −7.67 despite 1 percent winsorisation. (iii) Liquidity min and max and its quartiles are reversed. (iv) The text describes Figure 9b as the number of dealers, while the caption says number of trades. (v) Eq. 5 lists dealer fixed effects, while the Table 9 notes list Dealer × Bond and Dealer × Month. (vi) The text says the sample begins in 2005 and also that it spans 2006–2010. (vii) The Table 4 note refers to 'AIG's purchases' in Panel A.
Numbers in the text, tables and figure captions do not always match (for example, the interdealer share, maturity statistics and what a figure shows). These look like errors, but they need fixing before the data can be trusted.
Severity: 3.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: Theorist; stance: MAINTAIN
The parallel-trends test does not cover the pre-period. Equation (2) includes quarterly interactions only from 2008Q1 to 2009Q1 plus a post-2009Q1 term, so all of 2006-2007 is the pooled baseline. The 'no difference before 2008Q4' result is therefore based on at most three placebo quarters (2008Q1-Q3), which are themselves part of the gradual wind-down. Differential pre-trends over 2006-2007, such as pre-crisis divergence in spreads between AIG-heavy and other bonds, cannot be detected. The identifying assumption is stated but not tested over the relevant window.
The check that treated and comparison bonds were moving together before the shock mostly only looks at the few quarters right before the shutdown, not at the whole earlier period.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000017 / version 2

Originator: Theorist; stance: MAINTAIN
The exclusion restriction is not fully established with respect to non-sales AIG-specific channels. AIG's distress and government rescue could reduce liquidity in AIG-heavy bonds through reduced AIG trading and market participation, dealer counterparty exposure to AIG, or the up-to-20% of cash collateral reinvested in corporate bonds. The only direct check (Table 4) is a group-month levels regression with one treated unit, unscaled sales and no bond-level test. It shows significantly lower AIG sales (-0.451*, -0.488***) and weakly lower purchases (-0.298*), which the paper reads as careful management. A holder withdrawing from trading is itself a way to reduce client flow in the treated bonds. Table 7 does mitigate the bond-level fire-sale version of this concern: adding contemporaneous AIGFrac_y strengthens the 2006-based interactions (2009: -0.159 to -0.182), and the sign of its level coefficient is the opposite of fire-sale pressure. It does not test the non-sales channels listed above.
AIG may have traded less in these bonds for reasons unrelated to securities lending, since it was in crisis and under government control. The paper's own check on AIG selling points away from fire sales, but it does not test AIG simply being less active as a trader or market participant.
Severity: 5.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000018 / version 2

Originator: Theorist; stance: MAINTAIN
The abstract and conclusion call the shift toward small trades among more dealers 'an important mechanism', but the evidence is not sufficient for that claim. Section 5 concedes the results are 'only suggestive of the causality'. Trade size is never measured. The log(dealers) effect is insignificant in 2008 and 2009 (0.070, 0.077) and significant only in 2010 (0.111**). The link to liquidity rests on Table 8 conditional correlations with no mediation analysis. A rough product of the Table 9 DiD coefficients and the Table 8 loadings (interdealer share: 0.052 × -0.243 ≈ -0.013 against a total of about -0.15; log dealers: 0.111 × -0.19 ≈ -0.021 against about -0.099 in 2010) suggests a small share. That arithmetic is illustrative and not a bound. It combines non-causal correlations, noisy proxies for the mechanism and different years, so attenuation or omitted correlated mediators could push the true share either way. The substantive point is that the paper does not demonstrate importance, so 'an important mechanism' should be recast as 'accompanied by'.
The paper says a move to more, smaller dealer trades is an important reason liquidity fell. Its own evidence only shows these things happened together, and a rough calculation suggests the channel may explain only a modest share. The calculation is itself crude.
Severity: 5.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000019 / version 1

Originator: Theorist; stance: MAINTAIN
Several quantitative statements are miscalibrated or inconsistent with the paper's tables. (i) The claim that trading costs rose 'by at least 20 percent' rests on a 10 bps benchmark from pre-2002 literature. The paper's own sample has a median spread of 26 bps and a mean of 41 bps (Table 1), so the 2.25 bps effect is roughly 5-9% of the sample's own spread. (ii) The text states the interdealer-to-total volume ratio averages 10% and infers a '10 percent' increase from a 1 pp rise. Table 1 reports a mean of 0.27, which implies about 4%. (iii) The '5 and 4 percent' effects for AIG holding 50% are inconsistent with the coefficients (for example, 0.052 × 0.5 ≈ 2.6 pp). The log(dealers) 4% matches the insignificant 2009 coefficient, while the 5% interdealer figure appears to be the 2010 log-dealers number. Table 1 also reports Liquidity with min 0.9 and max -2.89, which is reversed, and positive values imply negative spreads.
Some headline magnitudes do not match the paper's own tables. The cost increase looks smaller against the sample's actual spreads, and the base for the interdealer percentage is wrong.
Severity: 3.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000020 / version 2

Originator: Theorist; stance: MAINTAIN
The monthly liquidity measure is defined only for bond-days with both client buys and client sells. The 279,404-observation dataset (Table 1 reports Liquidity for all of them) is therefore already conditioned on two-sided trading, so bond-months with no or one-sided trading are absent by construction. The paper shows trading volume falls in treated bonds (Table 2 col. 6), so treatment can change which bond-months are observed. The thinnest, most illiquid observations plausibly drop out after the shock in high-AIGFrac bonds. That is non-random selection on the outcome that is correlated with treatment, with ambiguous bias. The averaged volume-weighted prices are also not time- or size-matched, so negative values (Table 1 min of 0.9) reflect noise from heterogeneous trades. No analysis shows that the probability of having an observed bond-month is unrelated to AIGFrac × post, and no bounds or alternative measure that does not require same-day two-sided trades is given. I do not attribute the further fall from 279k to about 150k regression observations to this mechanism; that gap is separately unexplained.
The spread can only be computed in months when a bond trades both ways. If the shock made treated bonds trade less, the thinnest months vanish from the data, which could distort the estimated effect.
Severity: 4.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000021 / version 2

Originator: Theorist; stance: MAINTAIN
Price dispersion is the monthly average of the daily high-minus-low price. The expected range of a sample of prices increases mechanically with the number of trades per day. The paper documents more trades and more dealers in treated bonds (Figure 9, Table 9), so rising dispersion, especially in dealer-client trades, partly reflects more observations rather than higher trading costs. The claim that costs were "eventually passed on" to clients, and the Table 8 correlations between dispersion and interdealer variables, are contaminated by this. In addition, the contrast between a persistent dealer-client effect and an interdealer effect that is insignificant in the long run (Section 5.2, conditional specification) is never tested as a difference. Appendix A.3, which omits the bond controls, describes the interdealer increase as remaining positive and significant. The interdealer-versus-client conclusion thus appears sensitive to specification, and no trade-count-adjusted dispersion measure is provided.
A high-minus-low price gap tends to grow when there are simply more trades. Since trades became more frequent in the treated bonds, the rise in dispersion may not mean higher costs. The claim that costs fell on clients rather than dealers also rests on comparing a significant and an insignificant estimate.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000022 / version 1

Originator: Theorist; stance: MAINTAIN
The paper draws general conclusions ('securities lending markets have a significant effect', 'the interdealer market could not fully compensate even in normal times') from a relative, crisis-era exposure effect that is identified only through 2010. The sample ends in 2010, so 'several years after' means about two years. 2009-2010 was a period of extraordinary policy support and market disruption, not 'normal'. The treatment variable (AIGFrac2006) is fixed while AIG's actual holdings changed, so the persistence of the effect cannot be cleanly attributed to continued absence of lending. The DiD identifies only the differential effect across bonds, not the aggregate effect, and the paper itself notes that results include general-equilibrium substitution. A claim of causal importance of securities lending for OTC liquidity generally, and of fragility from shadow banking, therefore extrapolates from one episode.
The evidence is a comparison between bonds in one crisis episode, ending in 2010. It does not show what happens in ordinary times or for lending in general.
Severity: 4.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000023 / version 1

Originator: Theorist; stance: MAINTAIN
AIG exposure varies at the bond level but is likely correlated within issuers and sectors. AIG's portfolio shares are plausibly concentrated in particular issuers, such as financials and housing-linked names, that were hit differentially by the crisis. The specification controls for rating, maturity, size and bond type interacted with time, but includes no issuer-by-time or sector-by-time fixed effects. Comparability of AIG and other life insurers is shown only through aggregate portfolio composition at end-2006 (Figures 4-5), not through bond-level balance or trends. Standard errors are clustered by bond and month, not by issuer, which likely understates dependence given many bonds per issuer. With only about 55 month clusters, two-way clustering is also fragile.
Bonds from the same company move together, and AIG may have held more of certain companies' bonds that were hit harder in the crisis. The tests neither compare bonds within the same issuer nor account for issuer-level clustering.
Severity: 4.5; confidence: 4.5
Late: False; later valid response opportunities: 4

### I000024 / version 2

Originator: Econometrician; stance: NARROW
The paper describes the rise in interdealer activity both as partial compensation for lost lending supply (Introduction, Section 5) and as 'an important mechanism behind the decrease' in liquidity (Abstract). These can be reconciled if interdealer sourcing is a costlier but partially offsetting substitute for lending. The paper does not state that reconciliation or the counterfactual on which it depends. Table 9 is a reduced-form DiD on interdealer outcomes and Table 8 is a conditional correlation. Neither identifies whether the interdealer shift dampens or amplifies the liquidity loss. A discriminating analysis is missing: for example, whether the liquidity decline is larger or smaller in treated bonds with a bigger interdealer shift, or an instrument for interdealer share using AIGFrac. The 'general equilibrium' and 'passed on to clients' narratives therefore remain interpretive.
The paper says more trading between dealers both cushioned the shock and helped explain the liquidity drop. These can both be true, since it is a costlier substitute, but the paper never spells this out or tests it.
Severity: 3.0; confidence: 4.0
Late: True; later valid response opportunities: 0

### I000025 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The interdealer and dealer-count samples used in Section 5 are inconsistent across Table 1 and Tables 8-9, and their construction is not documented. Table 1 reports 101,382 bond-months for both the number of dealers per bond and the interdealer volume ratio. Table 9 uses 64,857 observations for the interdealer volume ratio (column 1) and 115,892 for log(dealers) (column 2), even though both are bond-month outcomes with identical right-hand sides. The log(dealers) N exceeds Table 1's N. Table 8 Panel A regresses liquidity on the same interdealer ratio and log(dealers) using 148,672 observations, again above 101,382. The paper does not explain why bond-months drop from the liquidity sample, or why the interdealer ratio is missing for about 50k bond-months where log(dealers) exists. Log(dealers) is defined only when a bond trades at all, and the dealer-bond outcomes are defined only for dealers that traded the bond, so extensive-margin entry and exit of dealers is folded into the outcomes. If treatment changes which bond-months or dealer-bond pairs are observed (volume falls, Table 2 col. 6), the Section 5 DiD coefficients mix intensive and selection margins. The Section 5 evidence and the mediation story rest on these outcomes.
The paper reports different numbers of observations for the dealer-activity variables in its summary table and in its regressions, and some regressions use more observations than the summary table says exist. Which bond-months enter, and how missing months are handled, is never explained. This matters because the dealer-based mechanism story relies on these variables.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000026 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The treatment variable's construction conflicts with the paper's own summary statistics and uses ex post information. (i) 'Lending insurers' are defined as insurers with at least one bond on loan at any year-end during the sample period (Section 2). The 2006 denominator of AIGFrac2006 and InsFrac2006 therefore contains insurers selected by their post-2006 lending behavior, including any that began lending only in 2008-2010 or whose 2006 status is unobserved. AIGFrac2006 thus partly depends on post-treatment outcomes and the exposure is mismeasured. (ii) The text says 88 percent of bond-months have non-zero insurer holdings and 86 percent non-zero holdings by lending insurers. Table 1 gives a 25th percentile of 0 for both holding fractions and a median of 0.06 for lending insurers. With only 12-14 percent zeros, P25 should be strictly positive, so either zeros are over-represented, or the text or table is wrong, or missing holdings are coded as zero. (iii) The text puts the average insurer holding at about 16 percent, while Table 1 reports 0.20 (all insurers) and 0.14 (lending insurers). Because every coefficient scales with AIGFrac2006 (and InsFrac2006 enters as a control), mismeasurement or miscoding of this variable, particularly for bonds with no 2006 holder, directly affects the main DiD estimates and the 'one standard deviation' interpretation.
The measure of how much of each bond AIG held is built using which insurers ever lent bonds, including after 2006. Its descriptive numbers also do not square with the text, which suggests some missing holdings are treated as zero. That could distort who counts as treated.
Severity: 4.5; confidence: 5.0
Late: False; later valid response opportunities: 2

### I000027 / version 2

Originator: Theorist; stance: NARROW
The headline interdealer outcome is a ratio (interdealer volume / total volume, Table 9 col. 1), but the text reads it as a rise in interdealer trading volume ('about 10 percent'). A ratio can rise through its denominator, and the paper never estimates interdealer volume in levels or logs, nor client-dealer volume separately. In 2009–10 the magnitudes are consistent with a pure denominator effect. Total volume relative to amount outstanding falls with AIG exposure (Table 2 col. 6: -0.00202** in 2009, -0.00158* in 2010, against a Table 1 mean of 0.01). At the 30pp exposure used in the paper's example this is roughly a 5–6% fall in volume, and the Table 9 col. 1 coefficients (0.052 and 0.039) imply roughly +1.2 to +1.6pp on a 0.27 mean, about 4–6%. The approximation is rough and depends on the col. 6 volume measure sharing the denominator. In 2008 the denominator explanation does not apply: the volume coefficient is +0.0007 and insignificant, while the ratio coefficient is 0.038**. So the ratio result is not purely mechanical. The dealer-level shares (Table 9 cols. 3–4) have similar compositional problems because the number of active dealers is itself an outcome. The claim that interdealer trading volume rose by about 10 percent, and the interdealer-substitution leg of the mechanism, are therefore not identified as stated.
The paper says interdealer trading grew, but it measures the interdealer share of all trading. If client trading shrank, which the paper also finds, that share can rise even when interdealer trading did not change. This explains the 2009–10 pattern well but not 2008.
Severity: 4.0; confidence: 4.5
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 14

Total tokens: 1608281

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
