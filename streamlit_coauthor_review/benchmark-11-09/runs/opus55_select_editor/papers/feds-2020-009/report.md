# exp-12 review: COMPLETE

Run: 20261107_022604_0ffdb033f6
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A well-organized policy synthesis with a credible core contribution. It sets out a six-channel taxonomy of CCP liquidity demands on banks, together with a cross-CCP, shared-provider argument for macro-level liquidity stress testing, illustrated with newly public CCP disclosure data. All three reviewers recommend revision, not rejection.

The main problems are calibration and evidence quality:
- 'Inherently procyclical' and 'replaced with liquidity risk' overreach the paper's own evidence, which is muted IM co-movement, zero-sum VM, calm-period defaults, gross rather than net flows, and no bilateral baseline.
- Data construction is under-documented.
- Several exhibits use informal inference or mismatched ratios.
- The research-gap claims are overstated relative to cited work.
- The stress-test proposal lacks institutional and design detail.

These can be repaired within the existing data and design by narrowing claims, documenting data, fixing or caveating exhibits, and either developing or reframing Section 5. A scenario-based aggregation would be a valuable but optional strengthening.

Novelty by domain:
- Methodological: NONE.
- Empirical: MEDIUM.
- Theoretical: LOW.
- Policy: MEDIUM in two assessments and LOW in one.

Insight is MEDIUM.

## Rationale

Scope and record. All three personas (Policymaker, Data_Scientist, Historian) completed PRE, both debate rounds and POST. Every POST assessment returned RESUBMIT. Repair scope was 2 from the Policymaker and Data_Scientist and 1 from the Historian. No issue was retracted. Two issues were narrowed by their originator. I000015 is now a minor attribution point about restating Cont (2017) without citation in the Conclusion. I000017 is now a promise-versus-delivery point about Section 5. In debate, the 'over 75% vs nearly 40%' item in I000013/I000018 was reduced from a contradiction to an ambiguity, with the Data_Scientist conceding. The Historian's challenge to the Nasdaq sub-point of I000016 (A000010) was made from truncated text. The Historian withdrew it in POST, and the visible Introduction supports the original reading: the Nasdaq default 'illustrates the potential for liquidity problems at a CCP to amplify systemic risk'. The supplied manuscript is truncated partway through Section 4.1. Items in later sections (Figs. 9–15, fn. 19, 22, 24, Sec. 4.5, Sec. 5, the reference list) rest on reviewers' consistent quotations rather than on text I can see directly. Those quotations are mutually consistent across personas and were not disputed.

Strongest credible contribution. All personas agree the paper is a well-organized, policy-oriented synthesis. It sorts CCP demands on members into six channels: VM, IM, settlement, default fund and assessments, liquidity lines, and absorption of defaulted positions. It separates demands tied to a member's own portfolio from demands that depend on other members. It argues that the same large banks are members and liquidity providers across many CCPs, so single-CCP liquidity stress tests cannot see the interdependence. It assembles the newly public CPMI-IOSCO quantitative disclosures with CFTC and other data into a first cross-CCP descriptive view. It is also candid about several limits, for example that the VM–volatility comparison is 'crude' and that IM co-movement is muted. This contribution survives the debate.

Soundness. The central concerns are calibration and inference, not a broken mechanism.
(a) The headline wording outruns the evidence. 'Inherently procyclical' is applied to all channels (I000016, I000012), and the Conclusion says counterparty risk is 'replaced with liquidity risk' (I000001). The paper's own text undercuts both. It says VM is a zero-sum pass-through and that IM co-movement with volatility is muted. It describes the default episodes as idiosyncratic and calm-period (I000004). It concedes that margin draws 'are not unique to clearing relationships', and its fn. 17 notes bilateral margin requirements, so the bilateral baseline is itself margined.
(b) The exhibits measure gross CCP-side flows and stocks, not the net burden on banks or the increment over bilateral trading (I000011, I000020). The 'more coordinated' margin-calls inference rests on a client-IM concentration stock in Fig. 5, not on call timing.
(c) Data construction is under-documented and inconsistent across figures (I000009, confidence 7). Examples are the CCP sets, vintages, 'collected' versus 'paid by/to', unsourced magnitudes such as the $132bn sum of non-coincident peaks, and a proprietary source with no appendix.
(d) Specific exhibits overstate what they show. Figs. 6/10/11 rely on eyeballed dual-axis overlays and use causal wording such as 'clearly identified as causing' (I000007). The Fig. 9 regression on persistent levels uses unspecified bootstrap inference and deliberately downweights stress observations (I000008). Figs. 14–15 divide mismatched numerators and denominators (I000010).
Each of (c) and (d) damages a supporting exhibit rather than the taxonomy. VM's volatility sensitivity is close to mechanical, which is why severities sit at 3.5–5 rather than higher.

Gap claims and policy section. The research-gap claims, 'not aware of any studies' and 'very little attention', sit uneasily with literature the paper itself cites and with its own Bernanke (1990) and 1987 lineage (I000014, I000006). The Section 5 recommendation is the headline policy contribution, but it is under-specified (I000002, I000017, I000021). It does not say who would run the test given the SEC/CFTC/BoE split shown in fn. 9. It does not say what data would be used, given that institution-level house data are said to be unavailable. It does not say what results would trigger, or what the test adds beyond the existing CFTC/ESMA work. It does not name the externality that makes the aggregate burden a social problem. I000005 (alternatives to stress testing) and I000019 (thin treatment of LCR and leverage-ratio rules, plus a BCBS 2019 citation mismatch) are modest supporting points.

What repair is required versus optional. Reviewers disagree on repair scope. The Policymaker and Data_Scientist want an illustrative scenario-based aggregation and a bilateral-baseline comparison (level 2). The Historian judges a framing-narrowed paper credible without them (level 1). My judgment is that the paper does not claim to have sized systemic liquidity risk. Its abstract positions macro stress tests as the means to 'assess' it. A full aggregation exercise is therefore a valuable extension rather than a precondition. Narrowing the headline claims, stating the gross-versus-net and bilateral-baseline limits, documenting the data, and fixing or caveating the weak exhibits are required. These are more than minor, because they touch most quantitative exhibits and the abstract and conclusion, so ACCEPT is not appropriate. They do not require new core evidence or a different paper, so REJECT is not warranted either.

Novelty and insight. Methodological novelty: NONE, by agreement. The only estimation is a Huber line. Empirical novelty: MEDIUM, by agreement. The paper offers new cross-CCP descriptive facts from recently public disclosures, bounded by a short, calm sample and loose documentation. Theoretical novelty: LOW, by agreement. The framework is verbal, the transformation idea is credited to Cont (2017), and the increment is the taxonomy. Policy novelty: two personas say MEDIUM, crediting the extension to securities CCPs and to bank-side, cross-CCP provider overlap as reasoned agenda-setting. The Historian says LOW because no design is given. This disagreement is preserved, and it narrows if Section 5 is made concrete. Insight: MEDIUM across all personas. The own-portfolio versus other-member distinction and the shared-provider argument illuminate, but the systemic link remains argued by plausibility.

Verdict reasoning. RESUBMIT reflects meaningful but bounded repair, within the existing data and design, of a paper whose core framing contribution holds.

## Author letter

Dear authors,

Thank you for a clear and useful paper. Reviewers agreed on its main value. The six-channel taxonomy of CCP resource demands is helpful. So is the distinction between demands tied to a member's own portfolio and those that depend on other members. The point that the same large banks act as members and liquidity providers across many CCPs is important, because it is invisible to single-CCP stress tests. Your use of the newly public CPMI-IOSCO quantitative disclosures adds descriptive facts that are new. We see this as a credible framing and agenda-setting contribution. We are asking for a revision because several headline statements and exhibits claim more than the evidence supports.

The main requests are as follows.

(1) Calibrate the headline claims. 'Inherently procyclical' is well grounded for VM, and partly for risk-based IM, by design. For the default-fund, assessment, absorption and liquidity-line channels it is argued rather than observed. Your own text describes the IM–VIX link as muted, average default-fund changes as small, and the Nasdaq and KRX defaults as idiosyncratic and calm-period. Please state the claim channel by channel.
- Qualify 'counterparty risk is replaced with liquidity risk'. VM is a zero-sum transfer, and bilateral margining (BCBS-IOSCO 2015, your fn. 17) also generates IM and VM calls. The incremental claim should be about the concentration and correlation of CCP-driven demands.
- Reconcile the Introduction's use of Nasdaq Clearing as an illustration of systemic amplification with Section 4.4's description of it as idiosyncratic.
- Cite Cont (2017) where the Conclusion restates the transformation idea.

(2) Be explicit that the data show gross CCP-side flows and stocks, not the net liquidity burden on banks or the change relative to bilateral trading. The coordinated-calls inference from Fig. 5 (a client-IM concentration stock) and the reading of the doubling of IM in Fig. 4 as 'commensurate growth in risk' both need either support or softening. An illustrative scenario-based aggregation of simultaneous calls on the largest common members, set against their liquid resources, would greatly strengthen the paper. If you choose not to do this, please present it clearly as what the proposed test would deliver.

(3) Document the data. Provide an appendix giving, for each figure, the CCP set, sample window and vintage. Reconcile the 'Date as of Q2-2018' notes with axes that run to 2019, and the 'six CCPs' caption of Fig. 12 with fn. 22. Define 'peak', 'paid by/to', 'call' and 'prefunded resources', and explain how securities CCPs that mutualize IM are treated. Source the $132bn, 'about half of IM in securities' and default-fund call figures, and justify summing non-coincident peaks.

(4) Tighten the exhibits.
- For Figs. 6, 10 and 11, either report simple statistics with appropriate time-series inference, or present the figures explicitly as illustrations. Remove causal wording such as 'clearly identified as causing'.
- For Fig. 9, state the regression direction and the bootstrap scheme, show results with and without the Huber downweighting, and use autocorrelation-robust inference.
- For Figs. 14 and 15, match numerators to denominators (liquidity providers versus H.8 large US banks; position size versus excess capital; FCMs versus bank clearing members), or caveat them heavily.

(5) Develop Section 5, or reframe it as motivation. If you develop it, address who would run a cross-agency test given the supervisory split in fn. 9, how bank-level and cross-border data would be obtained, what the test adds to the CFTC/ESMA/CPMI-IOSCO work and to Heath et al., what actions results could inform, and what externality or friction makes the aggregate burden a social rather than a private cost. A brief comparison with alternatives would help judge proportionality: anti-procyclicality calibration, central bank access, and LCR or leverage treatment of client margin.

(6) Align the gap statements ('not aware of any studies', 'very little attention') with the literature you cite, including Faruqui et al., Heller and Vause, Maruyama and Cerezetti, Sidanius and Zikes, the FSB interdependency work, and your own Bernanke (1990) lineage. State the increment precisely.

(7) Fix the traceability items:
- the Fig. 1 text and caption mismatch (blue versus red line; 75% versus an axis ending at 70%);
- the ambiguous 'over 75%' IRS/CDS statistic;
- the duplicate CFTC 2016/2017 URLs;
- reference years that conflict with their DOIs;
- the BCBS (2019) citation in fn. 24.

We believe these revisions would leave the paper substantially the same, but more accurate and more useful to policymakers.

## Revision path

Required:
(1) Rewrite the abstract, introduction and conclusion so that 'inherently procyclical' is stated channel by channel. VM and risk-based IM are procyclical by design and observed. The other channels are argued. Qualify 'replaced with liquidity risk' using the paper's own zero-sum and bilateral-margin points, cite Cont (2017) in the Conclusion, and reconcile the Nasdaq example.
(2) Add an explicit limitations passage covering three points: the data are gross CCP-side flows and stocks; no net member-level or bilateral-baseline comparison is available; the 2015–2019 sample contains no systemic stress. Soften the Fig. 4 and Fig. 5 inferences about risk growth and coordinated calls.
(3) Add a data appendix with CCP coverage, sample window and vintage per figure, variable definitions, cross-CCP treatment, and sourcing for the quoted magnitudes. Reconcile the caption and footnote inconsistencies.
(4) For Figs. 6 and 9–11, report statistics with appropriate time-series inference or relabel the figures as illustrative. Remove causal wording. Re-specify Fig. 9 with stated direction, robust inference, and results with and without downweighting. Match or heavily caveat the ratios in Figs. 14–15.
(5) Either give Section 5 a concrete sketch (owner and authority, data route, scenario and metrics, aggregation to bank liquidity, use of results, increment over existing tests, the externality motivating intervention) or reframe it as motivation consistent with the Introduction's promise.
(6) Recalibrate the gap and novelty statements against the cited literature.
(7) Correct the citation and figure-text defects: Fig. 1, the 75% statistic, the CFTC URLs, reference years, and BCBS 2019 in fn. 24.

Recommended but optional:
- an illustrative scenario aggregation of simultaneous multi-channel calls on the largest common members against their liquid resources, with a rough bilateral-margining comparison;
- a short comparison of stress testing with alternative mitigants.

## PRE assessments

### Policymaker: OK

Verdict: RESUBMIT
The paper identifies a real, under-examined set of interlinked liquidity channels and a credible policy direction. The headline conclusions are stronger than the evidence. The 'systemic' and 'inherently procyclical' conclusions are supported by illustrations, many of them idiosyncratic or non-systemic, and not by an aggregate quantification or a comparison with the bilateral world. The stress-test recommendation is not tied to design, legal-authority or institutional feasibility analysis. These issues call for substantial reframing and some new analysis, but not a different paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | NONE | The paper uses simple time-series plots and one robust regression. It proposes no new method; the stress-test design is only sketched and refers to other work. |
| empirical | LOW | The paper brings the new CPMI-IOSCO public quantitative disclosures together with CFTC data to illustrate peak VM, IM calls, default fund changes and liquidity lines. This is useful new description. The analysis is mostly co-movement plots over a short window (2016-2018), with no formal inference or aggregate sizing. |
| theoretical | LOW | The conceptual point is that CCPs convert credit risk into liquidity risk and that this demand is procyclical. It is stated informally and builds on cited work (Cont 2017, Faruqui et al. 2018, Murphy et al. 2014). No model is offered. |
| policy | MEDIUM | The paper places a multi-CCP, cross-channel macroprudential liquidity stress test on the agenda, positioned against existing CFTC/ESMA tests and the CPMI-IOSCO framework. The channel taxonomy gives the proposal a concrete shape. Its design, authority and use are not developed. |

Insight: MEDIUM — The taxonomy of resource demands, the observation that large members are the same across CCPs and are also liquidity providers, and the distinction between VM (mechanical) and IM (discretionary and dampened) are useful. The main inference, that this is systemic, remains largely at the level of plausibility. The offsetting benefits and the counterfactual of bilateral margining are not weighed.
Repair scope: 2 — Most of the work can be done within the existing data and discussion. It would require an illustrative aggregate quantification of simultaneous demands against bank liquidity under a defined scenario, a comparison with bilateral margining, and a substantive treatment of how a macro stress test would be authorized, run and used. The existing evidence and narrative need to be recalibrated, and some new analysis is needed.
Revision path: (1) Narrow the claims of 'inherent' procyclicality and 'replaced with liquidity risk' to what the evidence shows, and add a comparison to the bilateral-margin counterfactual. (2) Add an illustrative, scenario-based aggregation of VM, IM, default fund, settlement and liquidity-line demands against bank liquid resources for the largest members, with stated assumptions. (3) Develop the policy proposal: who would run and have authority over the test (SEC, CFTC, Fed, BoE/ESMA), cross-border data access, how results would feed into actions, and risks such as disclosure effects. (4) Compare the proposal with alternatives such as calibration of anti-procyclicality tools, central bank liquidity access for CCPs, margin transparency and intraday-liquidity requirements. (5) Add statistical or at least clearly caveated support for the co-movement figures, and align the novelty statements with the cited literature.

### Data_Scientist: OK

Verdict: RESUBMIT
The paper is a conceptual policy synthesis whose central mechanism, that margin and related CCP calls are procyclical and concentrated among a few banks, is plausible and partly supported by the VM evidence. The empirical exhibits, however, are loosely constructed. They use heterogeneous self-reported aggregates with undocumented definitions and inconsistent sample windows. Several figures use dual axes on very short samples with no statistics. Some compare non-comparable quantities (Figures 14-15), and some prose overstates what the figures show ('clearly identified as causing'; 'the pattern is clear'). The headline that CCP liquidity demands are 'inherently procyclical' across all channels is only evidenced for VM and partially for IM. None of this requires a different paper, but the evidence needs documentation, proper treatment or retreat to illustration, and claims need narrowing. That is a meaningful repair within the same project.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | NONE | No new method is introduced. The only estimation is a Huber M-type regression and a bootstrapped CI in Figure 9; the rest is descriptive plotting. |
| empirical | LOW | The paper assembles recent cross-CCP disclosure data (VM peaks, IM, default fund changes, committed lines) into aggregate series, which is a useful but modest empirical contribution. The figures are descriptive and short-sample, and several are built from heterogeneous, non-validated aggregates. The new facts are bounded relative to the claims. |
| theoretical | LOW | The paper offers a verbal framework linking CCP risk management to procyclical bank liquidity demands, but there is no formal model or testable propositions. It mostly connects existing literatures (hoarding, margin spirals, bank stress). |
| policy | MEDIUM | It argues for macroprudential, multi-CCP liquidity stress tests that include securities CCPs and bank-side obligations. This is a reasoned but brief extension of existing CFTC/ESMA/CPMI-IOSCO work, and it is not developed into a design. |

Insight: MEDIUM — The paper clarifies that clearing converts counterparty credit exposure into liquidity exposure. It distinguishes the mechanical VM channel from discretionary and contingent channels, and it notes that member-level obligations to multiple CCPs are triggered in the same stressed states. The CCP-incentives section (discretion, hoarding) adds understanding. Illumination is bounded because the quantitative link to bank liquidity is not established.
Repair scope: 2 — The conceptual argument stands, but the empirical exhibits need rebuilding with documented definitions and consistent CCP/period coverage. They need appropriate time-series treatment or an explicit retreat to illustration, and matched numerators and denominators in Figures 14-15. Claims need recalibration channel by channel. This is substantial work within existing data and the existing design rather than a new design.
Revision path: (1) Add a data appendix documenting each series: CCP set and period per figure, the definition of 'peak', 'paid by/to', 'call' and 'prefunded resources', the cash/securities split, the treatment of securities CCPs that mutualize IM, and the vintage. Reconcile the 'as of Q2-2018' notes with axes and text running to 2019. (2) For Figures 6, 8-11, either report proper statistics (correlations or regressions in changes, HAC or block-bootstrap inference, same-day alignment of peaks, robustness to dropping individual CCPs or episodes) or reword to purely illustrative language. Apply a like-for-like comparison of VM and IM sensitivity to volatility. (3) Re-estimate Figure 9 without downweighting stress observations, or show both versions. (4) Replace the mismatched ratios in Figures 14-15 with matched numerators and denominators (the same liquidity providers, risk-weighted exposures, FCM versus bank capital), or caveat them heavily. (5) Display or source the unreferenced figures ($132bn, 'half of IM', default fund call sizes) and explain how the $132bn sum was built. (6) Correct the internal inconsistencies (75% versus ~40% CDS clearing, Figure 1 description, Figure 12 versus footnote 22, duplicated CFTC URL). (7) Recalibrate the conclusion to separate channels with empirical support (VM, partly IM) from channels that are argued but not observed (default fund, assessments, absorption, lines). State explicitly that net bank-side liquidity burden relative to a bilateral counterfactual is not measured.

### Historian: OK

Verdict: RESUBMIT
This is a useful, well-organized policy synthesis with illustrative new disclosure-based facts and a coherent taxonomy of CCP liquidity demands. From a lineage standpoint, its positioning is overstated. It claims a research gap that its own citations partly fill, presents a conceptually inherited idea (credit-to-liquidity transformation) as its highlighted finding, and promises stress-test proposals that largely restate existing supervisory work. Its headline of 'inherently procyclical' systemic liquidity risk is stronger than the descriptive evidence and its own qualifications support. These are repairable by reframing and tightening within the current evidence, so the central contribution remains credible but needs a narrower, more accurately attributed statement.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | NONE | The paper introduces no new model, estimator or measurement framework. The only statistical work is a robust regression of CME margin on VIX and simple time-series comparisons. |
| empirical | MEDIUM | It assembles recently available CPMI-IOSCO quantitative-disclosure data and CFTC series into a cross-CCP descriptive picture. Examples are peak VM against volatility, Brexit VM at LCH, concentration of client IM, default-fund changes, committed lines relative to large-bank cash, and largest client position relative to others' excess capital. These are useful new facts, but they are descriptive, cover a calm 2015-2019 sample, and are not formally tested. |
| theoretical | LOW | The conceptual claims (CCPs transform credit into liquidity exposure; procyclical resource demands; bank-CCP feedback) are verbal. The credit-to-liquidity transformation is attributed to Cont (2017), and feedback loops to Faruqui et al. (2018). The marginal conceptual advance is the multi-channel taxonomy and the 'own-portfolio versus others' portfolios' distinction. |
| policy | LOW | The macroprudential liquidity stress test for CCPs is advocated, but the manuscript itself cites CFTC (2016, 2017), ESMA (2018a), CPMI-IOSCO (2017) and Anderson et al. (2020) as existing or proposed multi-CCP tests. The incremental ingredients are the inclusion of securities CCPs and the bank-side liquidity linkage. No concrete design (scenarios, metrics, linkage to bank liquidity) is provided. |

Insight: MEDIUM — The six-channel decomposition, the distinction between self-generated and other-member-dependent calls, and the point that CCP incentives and discretion can themselves amplify liquidity strain (MF Global margin withholding, the Caisse de Liquidation) clarify how CCP risk management interacts with bank liquidity. The synthesis links the CCP-specific literature to the bank-hoarding, fire-sale and stress-testing literatures. The intuition is bounded by the absence of any quantification of how large or correlated these demands would be in a systemic event.
Repair scope: 1 — Most defects can be fixed by recalibrating the research-gap and procyclicality claims, correcting attribution and factual inconsistencies, and either delivering or dropping the promised stress-test proposals. All of this is possible with the existing evidence base. A more developed stress-test sketch would take more effort but not a new paper.
Revision path: (1) Rewrite the gap statements ('not aware of any studies', 'very little attention') to state precisely what Faruqui et al. (2018), Heller and Vause (2012), Heckinger (2014), Maruyama and Cerezetti (2019), Barker et al. (2017), FSB (2017a, 2018a) and the CFTC/ESMA tests already cover. Also state what is incremental here (multi-channel, multi-CCP, bank-side, securities CCPs). (2) Credit Cont (2017) for the credit-to-liquidity transformation in the conclusion/abstract, and sharpen the distinction from Faruqui et al. and Maruyama-Cerezetti. (3) Qualify 'inherently procyclical' and 'systemic': separate zero-sum VM pass-through from net liquidity drains, reconcile with the muted IM-VIX relation, anti-procyclicality tools and idiosyncratic calm-period defaults, and treat the figures as illustrative. Add serial-correlation-robust inference or drop the 'highly significant' language. (4) Either provide a concrete macro stress-test design (scenario, metrics, how bank-side liquidity is aggregated, what is new relative to CPMI-IOSCO 2017/Anderson et al.) or retitle Section 5 as motivation. (5) Fix factual and citation inconsistencies (CFTC 2016/2017 sources, CDS-versus-IRS clearing share, FSB membership statistic, figure date notes, 'success' versus 'challenges' in the crisis).

## POST assessments

### Policymaker: OK

Verdict: RESUBMIT
The paper is a coherent policy synthesis. It sets out six channels through which CCPs draw liquidity from a small set of large banks and uses newly public disclosure data to illustrate several of them. The weak point is the step from description to policy. The documented flows are gross, short-sample and mostly calm-period, and no net or aggregate bank-side burden is sized against a bilateral baseline. The paper never names the market failure or externality that would make the aggregate burden socially excessive. The macroprudential stress-test recommendation names no responsible authority, data route or use of results. That gap matters because the six CCPs sit under different supervisors (fn. 9) and the paper concedes that institution-level house-position data are unavailable (Sec. 4.5). It also does not compare the proposal with alternatives and does not say what an existing test already covers. These are material but repairable with scenario-based illustration, claim narrowing and an institutional sketch. The project would remain substantially the same paper, so I recommend RESUBMIT. Debate has not changed my view. Peers' additional points reinforce the missing counterfactual and the gross-versus-net data limits. The Historian's challenge on the Nasdaq example does not hold in the visible text, which says the episode 'illustrates the potential for liquidity problems at a CCP to amplify systemic risk'.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | NONE | No new method, model or measurement framework is introduced. |
| empirical | MEDIUM | This brings recently available cross-CCP disclosure data to bear on bank-side liquidity channels, which yields useful new descriptive facts. The sample is short and calm, and the measurement is loosely documented, so the novelty is bounded. |
| theoretical | LOW | The conceptual claims are verbal and rest on cited work. The increment is the channel taxonomy and the observation that the calls are correlated across CCPs and with other bank liquidity drains. |
| policy | MEDIUM | Extending supervisory liquidity stress testing to securities CCPs and to bank-side, cross-CCP provider overlap is a reasoned agenda-setting step. The cited work already covers multi-CCP and macroprudential tests, and no design, authority or use of results is given, so the novelty is bounded. |

Insight: MEDIUM — The taxonomy, the own-portfolio versus other-members distinction, the discretion and incentives discussion, and the cross-CCP provider overlap argument for why single-CCP tests miss something are useful. Illumination is bounded because the paper does not say what externality makes the burden systemic, does not weigh the bilateral baseline, and does not size the aggregate.
Repair scope: 2 — The repair needs new work within the current design and data. This includes an illustrative scenario-based aggregation of simultaneous calls against large-bank liquidity, a bilateral-baseline comparison, narrowed procyclicality and 'replaced' claims, and an institutional sketch of the stress-test proposal (authority, data, use of results, alternatives). The descriptive channel taxonomy and disclosure data can stay as they are, so this is not a different paper.
Revision path: (1) Narrow 'inherently procyclical' and 'replaced with liquidity risk' to what is shown. Separate VM, which is observed and mechanical, from IM (muted) and the default-fund, absorption and line channels, which are argued but not observed. Credit Cont (2017) for the credit-to-liquidity transformation in the abstract and conclusion. (2) Add an illustrative, scenario-based aggregation of simultaneous VM, IM, default-fund, settlement and line demands on the largest common members against their liquid resources. Compare it with a bilateral-margining baseline, using the paper's own BCBS-IOSCO and FSB sources. Explain the limits of gross CCP-side data (Sec. 4.5) and name net member-level exposure as the key data need. (3) State the externality or friction that makes the aggregate burden socially costly, and map the test's outputs to specific actions (disclosure, buffers, CCP rule changes). (4) Develop Sec. 5 institutionally. Say who would run the test given the SEC, CFTC and BoE/Fed split in fn. 9, how cross-border and bank-level data would be obtained, what the test adds to the CFTC, ESMA and CPMI-IOSCO tests, and whether publication could itself be procyclical. (5) Compare the proposal with alternatives such as anti-procyclicality calibration, central bank access and LCR or leverage treatment of client margin. Fix the BCBS (2019) citation and footnote 24 wording. (6) Align the gap and novelty statements with the cited literature, and correct local inconsistencies (Fig. 1 text and caption, duplicated CFTC URL, figure date notes).

### Data_Scientist: OK

Verdict: RESUBMIT
The paper is a useful, well-organised synthesis. Its VM-volatility channel is mechanically grounded, and it uses newly public cross-CCP disclosure data. The central contribution is credible as a framing and taxonomy. As a data audit, though, the quantitative support is thin and loosely constructed. Series are heterogeneous and undocumented, the CCP and period sets vary, and the sample has no systemic stress episode. The statistics are eyeballed dual-axis overlays and one regression whose inference ignores serial dependence and downweights stress observations by design. Figs. 14-15 divide non-comparable quantities. Gross CCP-side flows are interpreted as bank burden without a net measure or a bilateral baseline. 'Inherently procyclical' and 'replaced with liquidity risk' overreach what the evidence shows. These problems can be repaired within the same paper by documenting the data, narrowing claims, and adding modest statistics or explicit caveats. None of them requires a different project, so the right verdict is RESUBMIT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | NONE | No new estimator, measurement framework or data-construction method is introduced. The only estimation is a Huber M-estimator line of CME IM on VIX with a bootstrapped interval. Everything else is descriptive plotting, and the stress-test design is only gestured at. |
| empirical | MEDIUM | The paper assembles the newly public CPMI-IOSCO quantitative disclosures with CFTC, BIS and H.8 data into a first cross-CCP descriptive view. This gives peak VM, the LCH Brexit call, client-IM concentration, default-fund changes, unfunded commitments and committed lines relative to bank cash. These are useful new facts. The window is short and calm (2015-2019), the series are not documented or reconciled, and several ratios are mismatched, so the advance is bounded and mainly descriptive. |
| theoretical | LOW | The framework is verbal. The credit-to-liquidity transformation is credited to Cont (2017) and bank-CCP feedback loops to Faruqui et al. (2018). The own increment is the six-channel taxonomy, including the distinction between demands tied to a member's own portfolio and demands that depend on other members' portfolios. There is no model or testable proposition. |
| policy | MEDIUM | The paper argues that single-CCP tests cannot see shared members and liquidity providers, and that a coordinated multi-CCP test should include securities CCPs and bank-side obligations. This is a reasoned agenda-setting extension of the CFTC, ESMA and CPMI-IOSCO work it cites. The design, authority and use of results are not developed. |

Insight: MEDIUM — The six-channel decomposition clarifies how clearing converts credit exposure into contingent liquidity exposure. It separates the mechanical VM channel from the discretionary IM channel and from channels that depend on other members. It also points out that the same large banks recur as members and liquidity providers across CCPs. The discussion of CCP discretion and incentives adds understanding. Illumination is bounded because the paper never sizes the net burden or compares it with the bilateral baseline. The synthesis therefore remains at the level of plausibility.
Repair scope: 2 — The conceptual argument can stay. The empirical exhibits need documented definitions and consistent CCP and period coverage. They need either appropriate time-series treatment or an explicit retreat to illustration. Figs. 14-15 need matched numerators and denominators. The claims need recalibrating channel by channel, and the net-versus-gross and bilateral-baseline limits need stating. This is substantial work within existing data and design, not a new paper.
Revision path: (1) Add a data appendix giving, for each figure, the CCP set, period and vintage. Reconcile the 'as of Q2-2018' notes with axes that run to 2019, and the 'six CCPs' wording in Fig. 12 with footnote 22. Define 'peak', 'paid by/to', 'call' and 'prefunded resources', and explain how securities CCPs that mutualize IM are treated. State how the $132bn sum was built and why summing non-coincident maxima is informative. (2) For Figs. 6 and 8-11, either report correlations or regressions in changes with HAC or block-bootstrap inference, same-day peak alignment and leave-one-CCP or episode-out checks, or reword to explicitly illustrative language. Drop 'clearly identified as causing'. (3) Re-estimate Fig. 9 with and without Huber downweighting, with autocorrelation-robust inference, and state the regression direction. (4) Replace the mismatched ratios in Figs. 14-15 with matched providers and denominators, or caveat them heavily. Explain how FCM-level CFTC data relate to bank clearing members. (5) State clearly that the data show gross CCP-side flows, not net bank burden or the incremental effect against a bilateral baseline. Qualify 'replaced with liquidity risk' and 'inherently procyclical', and separate channels with observed volatility sensitivity (VM, partly IM) from channels that are argued but not observed. (6) Fix the traceability defects: the Fig. 1 text and caption mismatch, the ambiguous 75% statistic, the duplicated CFTC URL, and 'collected' versus 'paid by/to'. (7) Either sketch the macro stress test concretely (authority, data, use of results, increment over CFTC and ESMA) or present Section 5 as motivation.

### Historian: OK

Verdict: RESUBMIT
The paper is a useful, well-organized synthesis with new disclosure-based illustrations and a coherent six-channel taxonomy. The central contribution survives. Its scholarly self-location is overstated in three ways. The 'no studies / very little attention' claim sits uneasily with the paper's own citations and its Bernanke lineage. The headline 'inherently procyclical / systemic' wording outruns the evidence the paper itself qualifies as muted, zero-sum or calm-period. The policy section promises proposals but mostly restates and complements existing supervisory frameworks. Debate sharpened my views in two ways. The full text shows the Introduction does use Nasdaq Clearing to illustrate systemic amplification, so that sub-point of I000016 stands despite my earlier challenge made from a truncated reading. The attribution concern on the transformation idea is narrower than I first stated: the Introduction's 'we highlight a different problem' concerns procyclical contingent liquidity, and only the Conclusion's uncited restatement is a real problem. The stress-test issue is more about promise versus delivery than about misattributed novelty, since the paper credits CFTC, ESMA, CPMI-IOSCO and Heath et al. These are repairable by reframing, hence RESUBMIT and not REJECT. I make no claim about peers' measurement and design issues beyond noting that they are consistent with the narrower framing.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | NONE | No new model, estimator or measurement framework is introduced. The only estimation is a Huber M-estimator line of CME IM on VIX, plus descriptive plots. |
| empirical | MEDIUM | The paper brings the recently public CPMI-IOSCO quantitative disclosures together with CFTC series into a cross-CCP descriptive picture. The picture covers peak VM, the Brexit VM episode, client IM concentration, default fund changes, committed lines and absorption capacity. These are new facts and a bounded advance. They are short-sample, calm-period and gross rather than net, with construction ambiguities, so the novelty sits in the assembly and not in inference. |
| theoretical | LOW | The conceptual claims are verbal. The credit-to-liquidity transformation is credited to Cont (2017) in Section 3, and bank-CCP feedback loops to Faruqui et al. (2018). The paper's own conceptual increment is the six-channel taxonomy. It includes the distinction between calls tied to a member's own portfolio and calls that depend on other members' portfolios, plus the CCP-incentives discussion. |
| policy | LOW | The paper advocates a coordinated macroprudential multi-CCP liquidity stress test and openly positions it as complementary to, and consistent with, existing CFTC, ESMA and CPMI-IOSCO work. The stated increments are including securities CCPs and the bank-side linkage. The case rests on cross-CCP lender overlap. No scenario, metric, authority or use of results is specified, so the policy advance is a motivated agenda item and not a design. |

Insight: MEDIUM — The decomposition into six resource demands is useful. So is the separation of mechanical VM pass-through from discretionary and dampened IM, and of own-portfolio calls from other-member-dependent calls. The point that the same large banks are members and liquidity providers across CCPs, which single-CCP tests cannot see, is a real insight. The illumination is bounded because the 'systemic' link is argued by plausibility. Magnitudes are not netted or compared with the bilateral baseline, and no externality is identified.
Repair scope: 1 — From a lineage and positioning standpoint, the main fixes are recalibrating the gap claims and the 'inherently procyclical' and 'systemic' language, correcting attributions and reference defects, and either developing or de-emphasising the 'proposals' promised for Section 5. These can be done within the existing evidence. Peers' requests for scenario aggregation and a bilateral baseline would add work, but a framing-narrowed version of the paper is credible without them.
Revision path: (1) Rewrite the gap statements ('not aware of any studies', 'very little attention') to say precisely what Faruqui et al. (2018), Heller and Vause (2012), Heckinger (2014), Maruyama and Cerezetti (2019), Barker et al. (2017), Sidanius and Zikes (2012), the FSB interdependency reports and the CFTC/ESMA tests already cover. State the increment as the multi-channel, multi-CCP, bank-side synthesis using the new disclosures. Reconcile the gap claim with the paper's own Bernanke (1990) and 1987 lineage. (2) Add attribution to Cont (2017) where the Conclusion restates the 'replaced with liquidity risk' idea. (3) Qualify 'inherently procyclical' and 'systemic': distinguish VM and contract-level IM, where there is observed volatility sensitivity, from the default-fund, absorption and line channels, which are argued. Reconcile with the muted IM-VIX relation. Reconcile the Nasdaq example, which the Introduction uses to illustrate systemic amplification, with its description as idiosyncratic and calm-period. Soften the 'highly significant' language. (4) Either give Section 5 a concrete design (scenario, metrics, data and authority, how results map to bank liquidity, increment over CPMI-IOSCO 2017 and Anderson et al.) or recast it as motivation for such a test, in line with the Introduction's 'proposals' promise. (5) Fix traceability: separate the CFTC (2016) and CFTC (2017) URLs, correct reference years and DOIs, reconcile 'Date as of Q2-2018' with the plotted ranges, clarify the combined versus per-product 75% clearing statistic, and align the Figure 1 text and caption.

## Current issue record

### I000001 / version 1

Originator: Policymaker; stance: MAINTAIN
The central claim is that CCPs create a systemic, inherently procyclical liquidity risk. This is not sized or compared with a counterfactual. The paper does not estimate aggregate simultaneous CCP calls under a stress scenario against the liquid resources of the relevant banks. It does not compare liquidity demands under central clearing with those under the bilateral margining it replaces, and it acknowledges that bilateral margining also generates IM and VM. It also notes that VM is a zero-sum transfer and that IM co-movement with volatility is muted. Taken together, the evidence supports 'CCPs reshape liquidity demands in ways that merit monitoring', not 'counterparty risk is replaced by liquidity risk' with systemic consequences.
The paper says clearing creates a big, volatile liquidity drain on banks, but it never adds up the demands or compares them with the world without clearing.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000002 / version 1

Originator: Policymaker; stance: MAINTAIN
The recommendation for liquidity-focused macroprudential stress tests is not developed enough to survive implementation questions. The paper does not say which authority would run or own the test. Six CCPs are split across the SEC, CFTC and Bank of England, with the Fed only participating. It does not say how cross-border data and bank-level exposure data (which the paper says are unavailable at the institution level) would be obtained. It does not say what results would trigger, what the test would add to the existing CFTC and ESMA joint tests, or whether publication could itself be procyclical or distort CCP behaviour. The claim that such tests would not induce window-dressing is asserted in a footnote.
The paper recommends a new kind of stress test but does not show who would run it, with what data, or what would be done with the results.
Severity: 5.5; confidence: 7.2
Late: False; later valid response opportunities: 4

### I000003 / version 1

Originator: Policymaker; stance: MAINTAIN
The empirical support for procyclicality is co-movement between mechanically linked series over a short sample. VM is by definition tied to price changes. CME IM is regressed on VIX in levels, which is likely to reflect persistent series and CME's volatility-based rules. Peak quarterly VM is compared with a realized-volatility series that the authors say may not even coincide in time. Figure 11 shows a muted IM–VIX relationship. These exhibits establish that calls rise with volatility but not their magnitude relative to system liquidity, and they do not distinguish procyclical dynamics from the one-off effect of positions. No inference or robustness is reported for the figures.
The charts show that margin calls rise with market volatility, which is expected, but they do not show how big the effect is or whether it is dangerous.
Severity: 4.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Policymaker; stance: MAINTAIN
The episodes used to show that CCP calls amplify systemic stress are largely idiosyncratic or non-systemic. The Nasdaq Clearing default and the KRX loss are stated to have occurred in relative market calm. The Brexit VM call came when 'the financial system itself did not appear to be under a particularly high level of pressure'. MF Global is a single-firm case. The paper therefore has no observed case in which CCP calls themselves strained bank liquidity in a systemic episode. The claim that the demands coincide with periods of bank stress is an assumption, and the evidence for it is thin.
The real-world examples were mostly small or calm-market events, so they do not show that CCP calls make a system-wide crisis worse.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000005 / version 1

Originator: Policymaker; stance: MAINTAIN
The policy discussion does not evaluate alternatives or mitigants to a macro stress test. These include central bank liquidity access for CCPs, calibration or transparency of anti-procyclicality tools, tighter limits on discretion, and intraday liquidity or LCR treatment of client margin (which the paper notes in passing). It also does not weigh the trade-off it identifies between pre-funding and costs that push activity out of clearing, or the finding it cites (Raykov 2012) that reducing procyclicality does not necessarily reduce systemic risk. As a result, it is unclear whether stress testing is the most effective or proportionate response.
The paper does not compare stress tests with other ways of dealing with the same risk.
Severity: 3.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Policymaker; stance: MAINTAIN
The novelty claim that the authors are 'not aware of any studies' on the impact of margin procyclicality on bank condition, and that these obligations have received 'very little attention', sits uneasily with literature the paper itself cites (Faruqui et al. 2018 on CCP-bank feedback loops, Heller and Vause 2012, Maruyama and Cerezetti 2019, Sidanius and Zikes 2012, FSB interdependency analyses). The contribution is better framed as synthesis plus a combined cross-channel view.
The paper somewhat overstates how little earlier work exists on this topic.
Severity: 2.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The procyclicality evidence rests on visual co-movement of short quarterly series with no inference. Figure 6 compares the industry-average quarterly maximum VM with quarterly peak realized volatility over about 12 quarters (axes begin Q3 2015 and the data are 'as of Q2-2018'). Figure 11 compares quarterly changes in total IM with 'quarterly maximum change in VIX' on dual axes rescaled to the same numeric range. Figure 10 attributes IM jumps at OCC to Feb/Dec 2018 volatility with the word 'clearly identified as causing', based on two episodes and no controls for position growth. No correlations, tests or robustness checks are reported, and the text concedes that the peaks in the two series may not occur on the same days. A maximum-per-quarter statistic is also sensitive to single events and to which CCPs enter the average. The text nonetheless states 'the pattern is clear' and treats the VM-versus-IM contrast ('muted') as established, even though the two figures use different transformations (levels of peaks versus changes in totals).
The charts show series that move together over a dozen quarters, but no statistics back this up. The words 'clearly' and 'causing' claim more than eyeballed overlays on rescaled axes can show.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The Figure 8-9 regression of CME S&P 500 futures IM (% of contract value) on the VIX uses daily data for 2002-2018. These are highly persistent, step-like series, since margins are reset discretely and stay flat for long spells. The reported 'highly significant' 99% bootstrapped interval appears to ignore serial dependence (the bootstrap scheme is unspecified) and nonstationarity. A Huber M-estimator is used 'to reduce the influence of outliers that would increase the slope further', so the weight on the stress episodes that matter for procyclicality is deliberately reduced and the estimated slope understates stress sensitivity. The slope β = 1.39 is ambiguously directed: the axes show VIX against margin, so it is unclear which variable is regressed on which. The relationship is for one contract, and CME's margin setting references volatility directly, so a close relationship is close to mechanical. It is then used as evidence for the system-wide IM channel, which Figure 11 itself says is much more muted.
The margin-versus-VIX fit treats slow-moving, step-wise series as independent daily draws and downweights the crisis days on purpose. It also covers one contract, so it says little about how total margin responds across the system.
Severity: 3.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The aggregate series built from self-reported quantitative disclosures and other sources lack documented construction and a consistent sample. (a) Definitions are undocumented or inconsistent. Figure 6 is described in the text as the VM 'collected' by CCPs and in the caption as the industry average of the maximum 'paid by/to' each CCP. Figures 2 and 10 use 'margin call' and 'IM call' without defining them (VM versus IM, house versus client, cash versus securities). 'Prefunded resources' in Figure 2 mix CCPs that hold a separate default fund with securities CCPs that mutualize all IM (Section 3), so cross-CCP comparability is unclear. (b) The CCP set varies across figures: Figure 4 includes ICEU, ICE US and LCH SA beyond the six major CCPs; Figure 12 is described as covering 'six CCPs' while footnote 22 says only derivatives CCPs are included. (c) Figures carry the note 'Date as of Q2-2018' but have axes running to Q1 2019, and Figures 4-5 and 14 run to August 2019. The actual data vintage and sample window are unclear. (d) Several magnitudes are quoted with no figure, table or date: 'over $132 billion' (a sum of peak payment obligations over twelve months, which adds maxima that need not coincide), 'approximately half of IM is in the form of securities', and default-fund call sizes of $540 million and $160 million. (e) The Clarus CCPView source is proprietary and no replication appendix is provided. Disclosure definitions can also differ across CCPs and over time, and no validation or reconciliation is shown.
Readers cannot tell exactly what each number measures, which CCPs and dates are included, or how to reproduce the totals. Some headline figures are quoted without any displayed source, and summing the CCPs' peak days overstates what would be needed at one time.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Figures 14 and 15, which carry the 'banks' ability to absorb' and 'liquidity line burden' arguments, divide quantities that do not match. In Figure 15 the numerator is committed lines of credit and repo arrangements at CCPs from the disclosures. The paper says these are provided by a broad set of global members, and the CCP set is not specified. The denominator is cash or cash plus Treasuries at 'large domestic banks' (> $250bn assets) from H.8, which excludes foreign banks, broker-dealers and bank holding company affiliates. The paper acknowledges that 'not all of the CCP liquidity providers are large US banks' but still reads the ratio and its rise as evidence of rising significance. The paper also attributes the rise partly to falling bank cash holdings, i.e., to the denominator. In Figure 14, the largest 'total client position' of a clearing member is compared to 'excess capital' of the remaining members. A position size is not a capital requirement (risk weights and netting are not applied). The CFTC data cover futures commission merchants, which are not the same as the bank clearing members the text then extrapolates to ('banking crisis'). Neither ratio is a bank-level liquidity or capital shortfall measure.
These two charts compare numbers that are not on the same footing: global CCP lines against US-only bank cash, and raw position sizes against excess capital. The ratios therefore cannot show how burdensome these obligations would be for the banks actually involved.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The data measure gross CCP-side margin flows and stocks, not the incremental liquidity burden on banks or its effect on bank condition. The paper states that VM is zero-sum across clearing members and that aggregate liquid resources are not reduced, so peak gross VM paid (Figures 6-7) is not a measure of net drain on any member. The paper has no member- or bank-level data on liquidity buffers, net payers versus receivers, or funding costs. There is also no bilateral-world counterfactual of margin and VM obligations under uncleared trading (the paper concedes the 'most common resource draws ... are not unique to clearing'). The introduction nonetheless positions the paper as the first to study the impact of margin procyclicality on bank condition and concludes that counterparty risk is 'replaced with liquidity risk'. What the figures can support is that cleared-market obligations are large and volatile at the CCP level. They cannot support claims about stress on banks or the net change relative to bilateral trading.
The charts show how much money flows to CCPs, not how much liquidity strain falls on banks after offsetting receipts, or whether clearing made things worse than the uncleared world. The bank-impact framing goes beyond what the data show.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The abstract and conclusion state that CCP liquidity needs are 'inherently procyclical' across all resource types. The evidence presented is uneven. VM, and to a lesser extent contract-level IM, show observed volatility sensitivity. The paper itself reports that aggregate IM co-movement is muted, that default-fund changes have been small on average (Figure 12), that unfunded commitments are a flat-ish ratio (Figure 13) and that the Nasdaq Clearing and KRX defaults 'occurred during times of relative market calm'. The absorption and liquidity-line channels are supported only by ratios whose construction is questionable (see the separate issue on Figures 14-15) or by arguments about what could happen. The examples used (Brexit, MF Global, Nasdaq, CCP discretion) are selected anecdotes with no systematic sampling or base rates. The procyclicality of the default-fund, assessment, absorption and line channels is therefore an argument about stress states rather than an observed empirical regularity, and the conclusion should say so.
Only margin calls are shown to rise with volatility. For the other channels the paper's own data show little movement, or the cited defaults happened in calm markets, so 'inherently procyclical' for all channels is argued rather than demonstrated.
Severity: 4.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000013 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Several descriptive and traceability defects weaken the data narrative. (i) The Introduction's 'over 75%' cleared share for 'IRS and CDS' gives no product breakdown. It sits beside the Section 2 CDS figure of 'nearly 40% by 2017', so the reader cannot tell whether it is a combined or per-product share. This is an ambiguity, not a shown contradiction. (ii) The text says IRS clearing 'rose to 75%' and refers to a 'blue line'. The Figure 1 caption describes the percent-cleared series as the red line, and its axis ends at 70%. (iii) The pre-2012 cleared shares and the construction of that series are not documented beyond 'Source: BIS'. (iv) The 2012-14 clearing jump is read as a mandate effect, while the same section notes compression and bilateral-margin rules as other drivers. (v) The CFTC (2016) and CFTC (2017) references carry identical URLs. (vi) Text and caption differ on whether VM is 'collected' or 'paid by/to' (Figure 6).
Some chart descriptions and references do not line up with each other, and one clearing-share statistic is ambiguous. These should be cleaned up so the data story can be traced.
Severity: 2.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000014 / version 1

Originator: Historian; stance: MAINTAIN
The research-gap claims are stronger than the manuscript's own literature review supports. The text says 'we are not aware of any studies that focus on the impact of this procyclicality on bank condition' and that these obligations 'have received very little attention in the literature'. Yet it cites Faruqui et al. (2018), who study the CCP-bank nexus and bank-CCP feedback loops. It cites Heller and Vause (2012), who show clearing rules 'can place significant liquidity burdens on clearing members, potentially contributing to their failure'. It cites Heckinger (2014) on MF Global liquidity failure from CCP calls, Barker et al. (2017) on banks' interconnected CCP exposures, FSB (2017a, 2018a) on CCP-bank interdependencies, and Maruyama and Cerezetti (2019), who study procyclicality including 'some of the additional demands that banks could face'. Footnote 4 dismisses Heller-Vause, Duffie and others as 'static', yet it also reports Sidanius and Zikes (2012) estimating stressed versus normal collateral demand, which is a condition-dependent estimate. The difference from Faruqui et al. and Maruyama-Cerezetti is reduced to 'focus more' / 'does not focus as much'. The claim that CCP commitments 'do not generally factor into' liquidity measures such as Berger-Bouwman and Bai et al. is asserted without showing what those measures include. The defensible novelty is the joint, multi-channel and multi-CCP treatment with bank-side implications, not an absence of prior work.
The paper says almost nobody has studied how CCP liquidity demands affect banks, but several papers it cites already do much of that. It should say precisely what it adds.
Severity: 5.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000015 / version 2

Originator: Historian; stance: NARROW
Section 3 credits Cont (2017) for the observation that VM turns the credit exposure to the original counterparty into a liquidity exposure to the CCP. The Conclusion restates the same idea ('the counterparty risk that is mitigated with central clearing is, in a sense, replaced with liquidity risk') without a citation, and the abstract's opening sentence does likewise. The Introduction's 'we highlight a different problem' is about procyclical contingent liquidity access, which is distinct, so the paper's own increment is the enumeration of channels and the procyclicality and multi-CCP bank-side view. A citation to Cont (2017) in the Conclusion, and a sentence separating the paper's contribution from the transformation point, would fix the framing.
The idea that clearing swaps credit risk for liquidity risk is credited to earlier work in the middle of the paper, but the conclusion restates it without credit. A citation there would fix this.
Severity: 2.5; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000016 / version 1

Originator: Historian; stance: MAINTAIN
The headline that CCP liquidity needs are 'inherently procyclical' and create 'systemic liquidity risk' is stronger than the supporting evidence and the paper's own qualifications. (i) Section 4.1 states VM is largely zero-sum pass-through and 'does not reduce aggregate liquid resources', so the VM–volatility figures show gross flows rather than net drains. (ii) The IM–VIX relation is described as 'muted' (Figure 11) and attributed to anti-procyclicality tools. The paper cites Lewandowska and Glaser (2017) that haircuts do not rise, and Raykov (2012) that reducing procyclicality does not necessarily reduce systemic risk. (iii) The default-based examples (KRX 2013, Nasdaq Clearing 2018, MF Global) are described as idiosyncratic and in 'relative market calm', yet Nasdaq is used in the Introduction to illustrate systemic amplification. (iv) The evidence is descriptive: peak-VM versus peak-volatility bar comparisons, a levels regression of margin on VIX (β=1.39) described as 'highly significant' despite obvious serial dependence and a capped dependent variable, and no estimate of aggregate bank-level exposure or of correlation with other liquidity drains in a stress episode. (v) Figure 15 compares CCP lines to large US bank holdings, though the text concedes many providers are not large US banks. The sample (2015–2019) contains no systemic stress. The defensible claim is that CCP-related contingent demands are plausibly state-dependent and warrant systemic assessment, rather than demonstrated systemic procyclicality.
The paper says CCP liquidity demands are inherently procyclical and systemic, but its own data show only partial links, mostly gross and zero-sum flows, in calm times, and with no estimate of the total system impact.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000017 / version 2

Originator: Historian; stance: NARROW
The Introduction promises 'some proposals for incorporating CCP liquidity into a macro stress-testing framework'. Section 5 mainly restates PFMI liquidity requirements and the cross-CCP lender overlap, then argues that a coordinated test 'would greatly enhance' understanding. The paper credits existing CFTC, ESMA, CPMI-IOSCO, Anderson et al. and Heath et al. work, so the attribution is sound. The stated increment (securities CCPs, bank-side linkage) is not developed into a scenario, metrics or an aggregation method, and the claim that the test 'goes beyond prior analysis, such as Heath et al.' is not argued. Section 5 should either supply a concrete sketch or be framed as motivation for such a test.
The paper promises proposals for a system-wide CCP liquidity stress test but mainly argues the case for one. It does credit earlier work, so the fix is mostly honest framing or a short concrete sketch.
Severity: 3.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000018 / version 2

Originator: Historian; stance: MAINTAIN
Several verifiable citation and traceability defects weaken the scholarly record. (a) CFTC (2016), 'Supervisory Stress Test of Clearinghouses', and CFTC (2017), 'Evaluation of Clearinghouse Liquidity', carry the same URL (…dcr_ecl1017.pdf). The source for the $27 billion post-Brexit VM figure and for the stress-test claims therefore cannot be told apart. (b) Several references show a year that does not match the linked item. Examples are O'Neill and Vause (2016) with a 2018 working-paper URL, Raykov (2012) with a JFMI.2018 DOI, and Tompaidis (2012) with a JFMI.2018 DOI. (c) Figure source notes read 'Date as of Q2-2018' while the plotted series extend into 2019, so the data vintage is unclear. (d) The Introduction's 'over 75%' cleared share for 'IRS and CDS' is ambiguous between a per-product and a combined reading and sits beside the Section 2 CDS figure of 'nearly 40 %'. The sentence should state which it means. (e) Sections 2 and 6 attribute CCP 'success' in the crisis largely to two Lehman close-outs, while acknowledging 'some challenges'. This is a calibration point only.
A few references and figure notes are hard to trace: two different CFTC reports share one link, some reference years do not match their links, and one clearing-share statistic is ambiguous. These should be cleaned up.
Severity: 2.0; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000019 / version 1

Originator: Policymaker; stance: MAINTAIN
The discussion of how bank regulation interacts with CCP liquidity demands is thin and contains a citation mismatch. Footnote 24 says that the BCBS (2019) revision to the treatment of client margin addresses 'liquidity ratio' or 'liquidity coverage ratio' concerns that affect banks' willingness to absorb defaulted positions. The reference list gives BCBS 2019 as 'Leverage Ratio Treatment of Client Cleared Derivatives'. The text does not say whether the cited change is about the LCR or the leverage ratio. It also does not discuss how regulatory treatment of CCP margin, default-fund contributions or committed lines already shapes banks' liquidity buffers. This matters because the paper's case rests on CCP obligations being invisible to bank liquidity measures. It also does not say whether the PFMI requirement for qualifying liquid resources at CCPs already addresses part of the lines channel. A policymaker cannot tell what gap remains once existing prudential rules are taken into account.
The paper says bank liquidity rules treat CCP obligations badly, but it does not explain what those rules actually do. Its footnote also cites a leverage-ratio document for a liquidity-ratio point.
Severity: 2.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000020 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Figures 4-5 are used to argue that 'margin calls are likely to come in a more coordinated manner in a world with central clearing', but they measure something different. Fig. 5 reports the share of client IM requirements held at the five largest parent firms. This is a stock of requirements (not calls), is limited to client accounts (house IM is excluded), and is aggregated to the parent level. The identity of the top five 'can vary from month-to-month'. Fig. 4 shows total IM more than doubling between 2013 and August 2019, and the text reads this as 'commensurate growth in the amount of risk CCPs are managing'. The CCP set in Fig. 4 is wider than the six major CCPs: ICEU, ICE US and LCH SA are included. No normalization by cleared positions, notional, or volatility regime is shown, and no counterfactual concentration for bilateral margin exists. Concentration of margin stocks does not by itself establish synchronized call timing, and the doubling of IM is not separated into volume, price and rule effects. Fig. 5 also cannot show whether concentration is higher than in the uncleared world.
The paper shows that a few big firms hold most client margin requirements, and that total requirements have doubled. It then concludes that margin calls will arrive in a more coordinated way and that risk has grown. Neither chart measures call timing or risk, and neither compares with the pre-clearing world.
Severity: 3.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000021 / version 1

Originator: Policymaker; stance: MAINTAIN
The paper does not say why the liquidity demands it documents are a market failure that warrants macroprudential intervention, as opposed to a privately internalised cost of clearing. It concedes that CCPs 'generally improve financial stability', that VM is a zero-sum transfer, and that bilateral margining also creates calls. It never identifies the externality that would make the aggregate burden socially excessive. Candidate externalities would be fire sales, liquidity hoarding by members, or CCP discretion amplifying calls. The text names some of these in passing, but none is linked to evidence or to a specific policy lever. Without that link, the recommendation that 'liquidity-focused macroprudential stress tests could help to assess and manage this systemic liquidity risk' stays a diagnostic proposal. The abstract's word 'manage' is unsupported, because no action follows from the test results.
The paper shows that CCPs call on liquidity but does not say what the social problem is, so it is unclear what a stress test would be meant to fix.
Severity: 3.5; confidence: 5.0
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 16

Total tokens: 1348064

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
