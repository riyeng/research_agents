# Referee Report

**Manuscript:** "Central Clearing and Systemic Liquidity Risk" (FEDS 2020-009)
**Authors:** Thomas King, Travis D. Nesmith, Anna Paulson, and Todd Prono

---

## 1. Summary of the Paper

This paper is a policy-oriented survey/discussion piece on the financial-stability implications of central clearing, with a specific focus on the liquidity — as opposed to credit — risks that central counterparties (CCPs) transmit to their clearing members. The central argument is that while CCPs mitigate counterparty credit risk, they do so by converting that risk into a *liquidity* obligation on members, and that the resulting demands for cash and collateral are inherently procyclical: they rise precisely when market volatility is high and when member balance sheets are already strained.

The paper proceeds in five substantive parts. Section 2 describes the U.S. CCP landscape (six major CCPs: FICC-GSD, FICC-MBSD, NSCC, OCC, CME, ICC, plus LCH SwapClear) and documents the post-crisis growth of clearing. Section 3 reviews CCP risk management mechanics — variation margin (VM), initial margin (IM), mutualized default funds, and the default waterfall. Section 4, the core of the paper, enumerates six channels through which CCPs extract liquidity from members in stress: (i) VM, (ii) IM, (iii) settlement obligations at securities CCPs, (iv) default fund contributions and assessments, (v) absorption of defaulting members' house and client positions, and (vi) drawdowns on committed liquidity lines. Section 5 argues that CCP-level ("micro") liquidity stress tests cannot capture system-wide, cross-CCP liquidity demands, and advocates macroprudential, multi-CCP supervisory liquidity stress testing.

Empirically, the paper is descriptive. It draws principally on the CPMI-IOSCO public quantitative disclosures (accessed via Clarus CCPView), CFTC data on futures commission merchant margin and capital, the VIX, realized S&P 500 volatility, and the Federal Reserve H.8 release. The headline factual claims are: IM at the covered derivatives CCPs roughly doubled from under \$194bn (end-2013) to over \$425bn (Aug-2019) (Figure 4); the five largest clearing members account for roughly 60–75% of client IM requirements (Figure 5); peak quarterly VM co-moves with realized volatility (Figure 6); CME S&P 500 futures IM as a percent of contract value co-moves strongly with the VIX, with a robust regression slope of $\beta = 1.39$ (Figures 8–9); quarterly changes in aggregate IM are only weakly related to VIX changes (Figure 11); and CCP committed credit lines and repo facilities amount to roughly 5–20% of large U.S. banks' cash and Treasury holdings (Figure 15).

---

## 2. Assessment of Contribution and Originality

### Importance of the question
The research question is genuinely important. Central clearing mandates were one of the signature G-20 post-crisis reforms, and the concentration of risk in a handful of CCPs whose members are the same handful of G-SIBs is a first-order financial-stability concern. The insight that clearing "transforms" credit risk into liquidity risk — following Cont (2017), whom the authors cite — and that this transformation has procyclical systemic consequences is a real and underappreciated point. The Nasdaq Clearing default (September 2018) and the LCH Brexit margin calls (June 2016) are well-chosen motivating episodes, and the paper's completion just before the March 2020 dash-for-cash episode looks, in retrospect, rather prescient.

### Originality
Here I am more equivocal, and this is my central concern about the paper as currently framed.

The paper's own literature review (pp. 3–5) does a conscientious job of situating the contribution, but in doing so it also reveals how little of the analytical content is new. Margin procyclicality has been studied by Murphy, Vasios and Vause (2014), Glasserman and Wu (2018), Houllier and Murphy (2017), Raykov (2012), and O'Neill and Vause (2016). The breadth of CCP resource demands beyond margin is the explicit subject of Maruyama and Cerezetti (2019), which the authors acknowledge (p. 4) "notably studies the inherent procyclicality of CCP risk management, including some of the additional demands that banks could face." The CCP-bank nexus and destabilizing feedback loops are the subject of Faruqui, Huang and Takáts (2018). The case for macroprudential CCP stress testing is made in CPMI-IOSCO (2017) and Anderson, Cerezetti and Manning (2020). Cross-CCP interdependence is documented in FSB (2017a, 2018a), from which Figure 13's motivating statistic is directly drawn.

The authors' stated differentiation — that they "focus more on the inherent procyclicality in CCP risk management and the implications for feedback vis-à-vis banks" (p. 3), and that they "are not aware of any studies that focus on the impact of this procyclicality on bank condition" (p. 4) — would be a genuine contribution if the paper actually delivered an analysis of bank condition. It does not. There is no measurement of the effect of CCP liquidity demands on bank balance sheets, no counterfactual, and no model. Figures 14 and 15 come closest, in that they scale CCP-related exposures by bank capital and liquid assets respectively, but these are ratios of levels, not analyses of impact.

**My overall assessment:** this is a competent, well-informed, and useful *synthesis*, of the type that would be a strong contribution to a policy-facing outlet — the *BIS Quarterly Review*, the *Journal of Financial Market Infrastructures*, a Federal Reserve *Economic Perspectives* or *Current Issues*, or an *Annual Review*-style venue. It is not, in its present form, a contribution to a general-interest economics or finance journal, because it advances no new theoretical result and no new identified empirical finding. The editor should calibrate expectations accordingly. If the target is a general-interest journal, the paper requires substantial reconstruction along the lines I suggest in Section 8 below.

---

## 3. The Conceptual Argument

### Strengths
The taxonomy in Section 4 is the paper's most valuable analytical contribution. Organizing the liquidity demands into six distinct channels — and, crucially, noting that several have *no counterpart in bilateral trading* (p. 13) — clarifies thinking considerably. The observation on p. 19 that VM/IM calls depend on the member's own portfolio whereas default-fund assessments depend on *other* members' portfolios, and are therefore outside the member's control, is an incisive point about the risk-management problem a clearing member faces. It deserves more development than the single sentence it receives.

The discussion of CCP incentives and discretion (Section 4.7) is also valuable. The CLAM (Bignon and Vuillemey, 2018) risk-shifting episode and the MF Global margin-withholding episode (Heckinger, 2014) together make a sharp point: rulebooks are incomplete contracts, and the exercise of discretion under stress may be systemically costly even when it is individually rational for the CCP. Footnote 27's acknowledgment that discretion can also cut the other way is appropriately even-handed.

### Weaknesses

**(a) "Procyclical" is used loosely and sometimes incorrectly.** The paper's core claim — that CCP resource demands are "inherently procyclical with respect to market conditions" — conflates several distinct objects:

1. *Volatility-sensitivity of margin.* IM rises with volatility. This is mechanical and well-documented.
2. *Comovement with the business cycle or with aggregate financial conditions.* This is what "procyclical" conventionally means in macroprudential discourse, and it is *not* established anywhere in the paper. Volatility spikes and financial crises are correlated but far from identical; the February 2018 and December 2018 VIX spikes that Figure 10 highlights were not periods of banking-sector stress.
3. *Correlation of CCP liquidity calls with the liquidity constraints of the entities being called.* This is the systemically relevant object, and it is asserted rather than demonstrated.

Concept (3) is what the paper needs to show, and it does not show it. The nearest thing to evidence is Figure 14 (largest client position / other members' excess capital), where the authors concede the ratio "has been subdued in recent years" and rely on the conjecture that "it is not difficult to imagine it rising quickly during a banking crisis." That is a hypothesis, not a finding. The sample period (roughly 2015–2019 for most of the disclosure-based figures) contains no episode of banking-sector distress, so the paper is structurally unable to test its central claim. This limitation should be stated explicitly and prominently — probably in the introduction — rather than left for the reader to infer.

**(b) The VM argument is internally in tension with itself.** Section 4.1 (p. 14) correctly observes that, because CCPs run matched books, "VM payments to CCPs do not reduce aggregate liquid resources available to market participants" — VM is a transfer, not a drain. The paper then offers three qualifications: (i) transfers still create stress for the payers; (ii) payment-chain frictions and settlement-bank credit reluctance can delay pass-through; (iii) CCPs may haircut VM payouts.

Qualification (i) is a *distributional* point, not an aggregate liquidity point, and the paper does not distinguish the two carefully. Qualifications (ii) and (iii) are aggregate points, but they are supported only by a 1987 reference (Presidential Task Force, 1988) and the Brexit episode, where the paper itself notes (footnote 18) that "the financial system itself did not appear to be under a particularly high level of pressure." The Brexit example thus does more to illustrate that VM calls can be *annoying* to members than that they are *systemically* destabilizing. Given that Maruyama and Cerezetti (2019) identify VM as "the main driver of CCP margin calls" (cited on p. 10), the paper's strongest quantitative channel is the one whose aggregate systemic relevance is weakest. This tension needs to be confronted directly.

**(c) The counterfactual is never specified.** Repeatedly the paper asserts that clearing is stabilizing "relative to a world in which trades are bilateral" (p. 2). But bilateral trading under the post-crisis BCBS-IOSCO (2015) margin regime also involves IM and VM, also involves procyclical margin models, and involves *more* gross exposure because of the loss of multilateral netting. The paper acknowledges the bilateral margin rules in footnote 17 and on p. 7 but never uses them to construct the relevant comparison. Without a counterfactual, statements like "the counterparty risk that is mitigated with central clearing is, in a sense, replaced with liquidity risk" (p. 25) are not falsifiable. Is aggregate procyclical liquidity demand *higher* under central clearing than under bilateral clearing with mandatory margin? The paper does not say. This is arguably the most important unanswered question in the paper, and Sidanius and Zikes (2012) and Duffie (2014), both cited, provide starting points.

**(d) The trade-off on pp. 12–13 is stated but not modeled.** The discussion of why CCPs do not simply pre-fund everything ex ante — because doing so would tie up collateral, impose costs on members, and drive activity out of clearing — is sensible and important. But it is purely verbal. A simple two-period model with a CCP choosing between ex ante collateral and ex post calls, with a cost of ex post liquidity that is state-dependent, would formalize the trade-off, generate the procyclicality result endogenously, and yield testable comparative statics. This would materially raise the paper's contribution.

---

## 4. Data and Measurement

### Strengths
The use of the CPMI-IOSCO public quantitative disclosures (required since 2015) is a genuine strength, and the authors are right that these data are underexploited. The combination with CFTC data on FCM margin and excess net capital (Figures 4, 5, 14) is also valuable, particularly Figure 14, which covers 2003–2019 and thus spans the crisis.

### Weaknesses

**(a) The disclosure data have serious known limitations that go undiscussed.** The CPMI-IOSCO disclosures are quarterly, self-reported, not audited, and — critically for this paper — report *peak* and *average* values within a quarter rather than daily series. The authors are aware of this (see the parenthetical on p. 13–14: "Although the data do not tell us for certain, it is likely that the peaks in the two series occur on the same days of each quarter"), but they proceed to build Figure 6's central comparison on precisely that unverified assumption. This is a real problem: if the quarterly peak in VM and the quarterly peak in realized volatility occur on different days, Figure 6 may reflect little more than the fact that both series have fat tails and that quarters containing *any* turbulent day show high maxima of both. The comparison is not merely "crude" (the authors' word); it may be uninformative about the contemporaneous relationship the paper needs.

Additionally, disclosure definitions are not fully harmonized across CCPs — netting conventions, treatment of house vs. client accounts, and currency aggregation differ. Figures 6, 11, 12, 13 and 15 aggregate across CCPs; the paper should discuss the comparability problem and, ideally, show robustness to excluding the most idiosyncratic reporters.

**(b) Figure 4's "more than doubled" claim needs scrutiny.** The growth from \$194bn to \$425bn coincides with the phase-in of clearing mandates (p. 7 documents clearing rates rising from ~50% to ~75% for IRS over 2012–2014) and with the migration of bilateral positions into clearing following BCBS-IOSCO margin rules (FSB, 2018b, cited on p. 7). Much of the IM growth is therefore *extensive-margin* growth in cleared volume, not intensive-margin growth in risk per position. The paper's inference on p. 10 that "this growth in IM also implies commensurate growth in the amount of risk CCPs are managing" is correct only in the narrow sense that CCPs now manage more positions; it does not establish that procyclical liquidity demand per unit of exposure has risen. Normalizing by notional cleared, or by gross/net exposure, would sharpen this considerably.

**(c) Several figures' scales and definitions are unclear or apparently inconsistent.**
- **Figure 1** (p. 26): the caption states blue bars = notional outstanding on the *left*-hand scale and the red line = percent cleared on the *right*-hand scale, but the axis labels indicate "Percent Cleared" on the left (0–70%) and "Outstanding (\$tril)" on the right (0–600). The text (p. 7) refers to "the percentage of cleared IRS trades (the blue line)." These three descriptions are mutually inconsistent and must be reconciled.
- **Figure 12** (p. 32): the caption says the blue line uses the left-hand scale and the red line the right-hand scale, but only one axis range is shown (−120 to 120 \$mil). If both series share a scale, the caption is wrong; if not, the second axis is missing. This matters because the paper's point is that large-CM and other-CM assessments differ in magnitude.
- **Figure 2** (p. 26): the column header says "Approx. prefunded resources" with the note "Date as of Q2-2018," yet CME is reported at \$130.5bn and LCH SwapClear at \$179.9bn while FICC is \$22bn. These numbers presumably mix IM-inclusive and IM-exclusive concepts (the text on p. 11 notes that "the US securities CCPs instead mutualize all IM"), and possibly mix house and client resources. The definitional basis must be stated, or the cross-CCP comparison is misleading. Similarly, the "max daily margin call since 2015" column needs to specify whether this is VM, IM, or total, and whether gross or net.
- **Figure 15** (p. 33): "large banks" are defined as domestic banks with over \$250bn in assets, drawn from H.8. But H.8 does not report by size class in that way, and the authors acknowledge (p. 21) that "not all of the CCP liquidity providers are large US banks." The denominator is therefore neither the right set of institutions nor obviously constructible from the stated source. The construction needs full documentation, and the mismatch between numerator (global CCP liquidity lines) and denominator (domestic large-bank liquid assets) needs to be quantified rather than waved at.

**(d) Figure 5's concentration measure conflates two things.** The share of *client* IM at the five largest parent firms measures concentration of the client-clearing business. The systemic-risk-relevant concentration is the share of total (house + client) exposure, or the share of default-fund contributions. The paper uses Figure 5 to support the claim that "margin calls are likely to come in a more coordinated manner in a world with central clearing" (p. 13), which does not follow: concentration among *intermediaries* says nothing about whether the *underlying* margin calls are more correlated than they would be bilaterally. Indeed, the underlying clients and positions are largely the same either way.

---

## 5. Empirical Strategy and Inference

The paper is explicitly descriptive and does not claim causal identification, which is appropriate given the data. However, the one place where formal estimation appears — Figures 8 and 9 — is handled in a way that requires correction.

**(a) Figure 9's regression.** The paper reports $\beta = 1.39$ from "an M-type estimator with Huber's T norm (Huber, 1981) to make the regression robust against the large positive outliers" (footnote 19), with a bootstrapped 99% confidence interval described as "barely visible."

Several issues:
- **Units are not stated.** IM is a percentage of contract value; VIX is in annualized-percentage points. A slope of 1.39 is uninterpretable without knowing which is the dependent variable and in what units. From Figure 9's axes, IM-percent appears on the *x*-axis and VIX on the *y*-axis, which would make the regression of VIX *on* margin — the reverse of the economically meaningful direction and inconsistent with the text's description ("the significant positive relationship can be seen by the slope of the regression line," p. 16).
- **Both series are highly persistent.** CME's IM on the S&P 500 contract changes infrequently (it is reset discretely), and the VIX is autocorrelated. Daily observations from 2002–2019 (Figure 8 spans this period) therefore contain far fewer independent observations than the nominal sample size. The bootstrapped confidence interval, if constructed by i.i.d. resampling, is severely understated — which is precisely why it is "barely visible." Block bootstrap, Newey-West, or estimation in changes is required.
- **The relationship is mechanical, not behavioral.** CME's SPAN scan ranges are set as a function of recent volatility. Finding that IM correlates with VIX is close to a tautology about the margin model's specification, not evidence about procyclicality's systemic consequences. The paper should say so.
- **The sample is a single contract at a single CCP.** Generalizing from the S&P 500 futures contract at CME to "CCP IM is procyclical" is a leap. The authors implicitly recognize this by noting on p. 16 that portfolio-level IM is "more complicated than the direct relationships suggested by Figures 8 to 10."

**(b) Figure 11 undercuts the paper's thesis and this is under-engaged.** Regressing (or plotting) quarterly changes in aggregate IM against quarterly changes in the VIX, the authors find the relationship "appears muted relative to the one between volatility and VM" (p. 16). They offer two explanations: anti-procyclicality tools (ESMA 2018b buffers and floors) and idiosyncratic surcharges.

This is the single most important empirical result in the paper, and it points *against* the headline claim. If aggregate IM is only weakly responsive to volatility because anti-procyclicality tools work, then the policy problem may be substantially smaller than advertised. The paper should: (i) report the actual correlation/regression rather than eyeballing the figure; (ii) decompose the muted response into position-size effects (which could offset volatility effects if members delever as volatility rises — exactly the Adrian-Shin (2010) mechanism the paper cites) versus margin-rate effects; and (iii) revisit the conclusion in light of the answer. As written, the paper notes the inconvenient result in one paragraph and moves on.

**(c) Figures 6, 10, 12, 13 and 15 are short time series (roughly Q3-2015 through Q1-2019, i.e. ~15 quarters) over a low-volatility period.** No inference of any kind is drawn from them, which is honest, but it also means they carry little evidentiary weight. Figure 13 in particular shows unfunded commitments fluctuating between roughly 20% and 33% of non-IM default resources with no discernible relationship to anything; it is unclear what the reader is meant to take from it.

**(d) No statistical evidence is offered for the paper's central correlation claim** — that CCP liquidity calls are positively correlated with member funding stress. Feasible tests exist even with these data: correlate quarterly peak margin calls with LIBOR-OIS, the GC repo spread, CDS spreads of the large clearing members, or the Fed's financial stress indices. This would be straightforward with the data in hand and would substantially strengthen the paper.

---

## 6. Do the Results Support the Conclusions?

Partially.

**Well supported:**
- CCPs are large, concentrated, and interconnected with G-SIBs (Figures 2, 5; FSB 2017a, 2018a).
- CCP resource demands include several categories beyond margin, some of which are mechanically tied to default events (Section 4.4, 4.5, 4.6).
- Individual-CCP liquidity stress tests cannot, by construction, capture cross-CCP interdependencies arising from common members who are simultaneously clearing members and liquidity providers (Section 5, pp. 23–24). This argument is logically airtight and is the paper's cleanest contribution.
- IM at major CCPs has grown substantially (Figure 4), and margin rates on at least one major contract track implied volatility closely (Figures 8–9).

**Not adequately supported:**
- That CCP liquidity demands are *procyclical in the macroprudential sense* — i.e., correlated with aggregate financial stress rather than merely with volatility. Not tested.
- That CCP liquidity demands *strain* bank condition. No measurement of impact; Figures 14 and 15 are ratios, not effects.
- That central clearing has *increased* aggregate procyclical liquidity demand relative to the relevant bilateral counterfactual. No counterfactual constructed.
- That the concentration documented in Figure 5 implies "more coordinated" margin calls than under bilateral trading (p. 13). Non sequitur.
- The conclusion's statement (p. 25) that counterparty risk is "replaced with liquidity risk" overstates what has been shown. Credit risk is *reduced* (netting, mutualization, default funds) and liquidity risk is *increased*; whether the net effect on systemic risk is positive or negative is exactly the open question, and the paper's own framing on p. 2 ("in most circumstances CCPs improve financial stability") suggests the authors believe the net effect is favorable. The conclusion should be reconciled with the introduction.

---

## 7. Robustness, Alternative Explanations, External Validity

**Alternative explanations the paper should address:**

1. **Endogenous member behavior.** Clearing members know that margin rises with volatility and can pre-position liquidity. The MF Global and Nasdaq episodes involved members that were *already* impaired or running extreme concentrated positions. If well-capitalized members routinely absorb volatility-driven margin calls without incident — as the 2015–2019 sample suggests they did — the systemic concern is about the tail, and the paper's evidence from the body of the distribution is not very informative about it.

2. **Anti-procyclicality tools may be adequate.** Figure 11 is consistent with this, as discussed above. The paper cites the relevant literature (Murphy et al. 2014; Glasserman and Wu 2018; Houllier and Murphy 2017; Raykov 2012; ESMA 2018b) but does not assess how much of the procyclicality problem these tools have already solved. Raykov (2012) is cited (footnote 20) for the finding that reducing IM procyclicality "does not necessarily reduce systemic risk" — a result directly in tension with the paper's policy thrust, which deserves more than a footnote.

3. **Central bank backstops.** The paper is silent on the role of central bank liquidity provision, discount window access for clearing members, and the standing repo facilities that exist in several jurisdictions. If the binding constraint in a crisis is the central bank's willingness to lend rather than the private supply of liquidity, the policy implications change substantially. This omission is notable in a Federal Reserve working paper.

4. **Cross-CCP margin offsets and portfolio margining** could reduce, rather than amplify, aggregate demands. Not discussed.

**External validity:** The paper focuses on U.S.-relevant CCPs plus LCH. Most disclosure-based figures cover 2015–2019 — a period of historically low volatility, abundant bank liquidity, and no credit events. The Nasdaq, MF Global, CLAM and 1987 episodes used to make the stress-period arguments are all drawn from outside the estimation sample and are, as the authors sometimes concede, idiosyncratic (Nasdaq: "some elements of this event were idiosyncratic," p. 2; the KRX and Nasdaq defaults "occurred during times of relative market calm," pp. 18–19). The paper should be more forthright that its quantitative evidence and its stress-period narratives come from disjoint samples.

---

## 8. Specific Suggestions

In rough order of importance:

1. **Decide what the paper is.** If it is a survey/policy piece, say so in the abstract and introduction, drop the claim to fill a gap on "the impact of this procyclicality on bank condition" (p. 4), and target a policy outlet. If it is intended as a research contribution, it needs either (a) a simple model of the CCP's ex ante/ex post collateral choice generating procyclicality endogenously, or (b) genuine empirical work correlating CCP calls with member funding stress. Option (b) appears feasible with data the authors already have.

2. **Test the central claim.** Correlate quarterly peak VM, IM changes, and default-fund changes with LIBOR-OIS, GC repo spreads, clearing-member CDS spreads, or an aggregate financial stress index. Report coefficients and standard errors. Even null results would be informative and honest.

3. **Fix Figure 9.** Clarify which variable is dependent; state units; correct inference for serial correlation (block bootstrap or Newey-West); extend to more contracts/CCPs; and acknowledge the mechanical nature of the volatility-IM link.

4. **Engage Figure 11 seriously.** Decompose the muted aggregate IM response into rate and quantity components, and reassess how much anti-procyclicality tools have already accomplished. If they largely work, say so; the paper will be more credible for it.

5. **Construct the bilateral counterfactual.** Using BCBS-IOSCO (2015) margin requirements and Sidanius-Zikes (2012)-style calculations, offer at least a back-of-the-envelope comparison of aggregate procyclical collateral demand under central versus bilateral clearing.

6. **Address central bank liquidity provision** as a mitigant, including the interaction with the macroprudential stress-testing proposal in Section 5.

7. **Develop Section 5's policy proposal.** The argument that micro stress tests miss cross-CCP interdependencies is the paper's strongest logical point, but the proposal itself occupies barely two pages and is largely a summary of CPMI-IOSCO (2017). What scenarios? What entities in scope? What would constitute a failure? How would results be used or disclosed? Given that the abstract's final sentence makes this the paper's headline policy recommendation, it deserves proportionate treatment.

8. **Repair the figure documentation.** Specifically: Figure 1's axis/caption/text inconsistency; Figure 2's definitional basis for prefunded resources and max margin call; Figure 12's missing or erroneous second axis; Figure 15's construction of the large-bank denominator; and, throughout, the treatment of house vs. client resources and the cross-CCP comparability of disclosure items.

9. **State the sample limitation prominently.** The quantitative evidence covers a tranquil period containing no banking stress; the paper's central claim concerns behavior in crises. This belongs in the introduction, not only implicitly in the figure notes.

10. **Develop the own-portfolio vs. others'-portfolio distinction** (p. 19). This is an original and important observation about the risk-management problem clearing members face, and it deserves a subsection rather than a clause.

11. **Typographical and copy-editing.** The manuscript needs a careful pass. Examples: "Ivana Ruffini Ruffini" (acknowledgments, name duplicated); "secund traders" (footnote 10, presumably "second" or "second[ment of] traders"); "insulating members' from each others' defaults" (p. 2, stray apostrophe); "Shleifer and Vishny" (references, should be Vishny → Vishny/Vishny — the co-author of the 2011 *JEP* fire-sales piece is Robert W. Vishny in the reference list but the standard spelling is "Vishny"/"Vishny"; please verify); "is and generally viewed to be effective" (p. 24); "increases clearing volumes" (p. 7, missing "in"); Figure 3's embedded text is garbled in the PDF rendering; Figure 9's "$\beta = 1.39$" annotation lacks units. The apparent loss of inter-word spacing throughout the PDF suggests a font-embedding problem that should be fixed before circulation.

12. **Reference issues to verify.** Raykov (2012) is listed with a 2018 DOI and volume 7(2), 43–59; Tompaidis (2012) with volume 6(4), 41–54 and a 2018 DOI; Maruyama and Cerezetti (2019) with a 2018 DOI. These year/volume mismatches should be checked. Bignon and Vuillemey (2018) is listed as forthcoming with pages 1–30.

---

## 9. Clarity, Organization, Presentation

The prose is clear, well-paced, and accessible to a reader without specialized clearing knowledge — no small achievement given the institutional detail involved. Sections 2 and 3 are efficient and genuinely useful as background. The Section 4 taxonomy is well organized.

Three presentational problems:

- **The introduction is too long and too much of it is literature review** (pp. 3–5 are almost entirely citations). The paper's own contribution is stated only obliquely. A tightened introduction that states the thesis, the evidence, and the limitation in the first two pages would serve the reader better.
- **All figures are collected at the back (pp. 26–33), separated from the text that discusses them.** For a paper this figure-dependent, in-text placement is strongly preferable.
- **The figure notes are inconsistent in detail and, as catalogued above, sometimes contradict the axes or the text.** For a paper whose contribution rests substantially on assembling and presenting new disclosure data, the data appendix is essentially absent. A table listing each disclosure item used, its CPMI-IOSCO field number, the CCPs included, and any adjustments would materially improve replicability.

---

## 10. Recommendation

**For a policy-oriented outlet** (*Journal of Financial Market Infrastructures*, *BIS Quarterly Review*, Federal Reserve *Economic Perspectives*, or similar): **minor to moderate revision.** Fix the figure documentation and inconsistencies (items 8, 11, 12), correct or drop the Figure 9 regression (item 3), state the sample limitation explicitly (item 9), engage Figure 11's inconvenient finding (item 4), and address the central bank backstop omission (item 6). The paper would then be a valuable and well-executed synthesis.

**For a general-interest economics or finance journal:** **reject in present form**, with encouragement to resubmit if the authors pursue item 1(a) or 1(b). The institutional knowledge and data access on display are considerable; what is missing is an identified finding or a formal result. Either a simple model that generates procyclical CCP liquidity demand endogenously and yields testable predictions, or an empirical analysis establishing the correlation between CCP calls and member funding stress, would transform the contribution.

I want to close by emphasizing that my critical comments should not obscure the paper's genuine merits. The authors have identified a real and under-studied mechanism, they have assembled data that few others have used, and their institutional understanding is evidently deep. Section 5's argument about the structural limits of CCP-level stress testing is, I think, correct and important. The paper would be considerably stronger if it made fewer claims and supported them more fully.