# Referee Report

**Manuscript:** "Central Clearing and Systemic Liquidity Risk" by King, Nesmith, Paulson, and Prono (FEDS 2020-009)

---

## 1. Summary

The paper argues that central counterparties (CCPs), while generally improving financial stability by mutualizing and netting counterparty credit risk, convert much of that credit risk into liquidity risk for their members. Because CCP resource demands rise with market volatility and with member defaults, these demands are "inherently procyclical." Large CCPs are concentrated and are interconnected with the same small set of global systemically important banks (GSIBs). Their liquidity demands may therefore arrive in a coordinated way, at times when banks' own liquidity is already strained.

The paper makes three contributions:

- **Description of the landscape.** It describes the US CCP landscape (Section 2, Figure 2) and CCP risk management (Section 3).
- **A taxonomy of six channels.** It catalogs six channels through which CCPs draw resources from members (Section 4):
  - variation margin (VM);
  - initial margin (IM);
  - settlement;
  - default-fund contributions and assessments;
  - absorbing defaulting members' positions;
  - liquidity provision through committed lines.
  
  It also adds a discussion of CCP discretion and incentives (Section 4.7).
- **A policy proposal.** It argues for macroprudential, multi-CCP liquidity stress tests (Section 5).

The empirical content is descriptive. It consists of time-series charts built from CPMI-IOSCO quantitative disclosures (via Clarus CCPView), CFTC data, and BIS data, plus one robust regression of CME S&P 500 futures IM on the VIX (Figure 9, β = 1.39). Several case studies illustrate the channels: the 1987 crash, Lehman, MF Global, Brexit, Nasdaq Clearing 2018, the 1974 Paris CLAM failure, and KRX 2013.

## 2. Overall Assessment

The topic is important and policy-relevant, and the paper is a useful, well-informed synthesis by authors with clear institutional expertise. Its strengths are:

- the systematic enumeration of resource-demand channels beyond margin, which is the part least covered in the academic literature;
- an early use of the public quantitative disclosure data;
- well-chosen historical episodes;
- the useful point (Section 5) that micro-level CCP liquidity stress tests cannot, by construction, capture common exposures across CCPs.

As a research contribution, however, the paper is thin. Its central claim is that CCP liquidity demands create systemic liquidity risk that is underappreciated and potentially destabilizing for banks. That claim is asserted and illustrated but not quantified, and it is not benchmarked against the relevant counterfactual.

The empirical exhibits are short (2015/16–2019, a period without systemic stress), largely bivariate, and in several places inconsistently documented. The policy proposal is stated at a high level of generality.

In its current form the paper is better suited to a policy or practitioner outlet (e.g., a financial-market-infrastructure journal or a central bank review) than to a research journal in economics or finance. Below I outline what would be needed to strengthen it for either audience.

## 3. Major Comments

### 3.1 The counterfactual: procyclical relative to what?

The paper's key normative claim is that central clearing creates systemic liquidity risk. The relevant comparison, however, is with the bilateral world that clearing replaced. The paper concedes (p. 13) that VM and IM existed bilaterally, if "somewhat ad hoc and flexible," and that bilateral margin is now mandated (fn. 17). It also stresses that multilateral netting reduces gross exposures (p. 2).

Netting should reduce gross VM flows relative to bilateral margining. That cuts against the claim (p. 13) that concentration implies margin calls "come in a more coordinated manner." The paper needs to be explicit about which features are genuinely new and which are amplified or dampened by clearing:

- coordination and timing (e.g., standardized hourly cash VM);
- discretion removed (p. 13);
- obligations with no bilateral analogue (default fund, assessments, auction participation, liquidity lines).

Even a stylized calculation would substantially sharpen the contribution. For example, compare gross VM under bilateral versus multilateral netting for a representative portfolio under a stress shock, or decompose total resource demand into "would have existed bilaterally" and "CCP-specific."

### 3.2 Distinguishing transfers from aggregate liquidity drains

The paper correctly notes (p. 14) that VM is zero-sum across members because CCPs run matched books. It nonetheless treats VM as a leading example of procyclical resource demand (Figures 6–7).

The paper should separate three things more carefully:

- **(a) Redistributive flows.** VM is the main example. These strain particular institutions but do not withdraw liquidity from the system, except through payment delays, which the 1987 and Brexit examples illustrate, and through VM haircutting.
- **(b) Net absorption of liquidity by CCPs.** Examples are IM increases, default-fund calls, haircut increases, and settlement guarantees.
- **(c) Contingent demands that materialize only upon default.** Examples are assessments, liquidity-line draws, and absorbed positions.

The systemic-risk implications differ across these categories. For (a), the key question is distributional: are VM payers systematically liquidity-constrained (e.g., non-bank clients or directional hedgers), while receivers hoard? Is pass-through by clearing members to clients asymmetric in timing (p. 14)? The data in Figures 6 and 7 cannot address this because they report gross peaks.

### 3.3 Definition and measurement of "procyclicality"

"Procyclical" is used with respect to market volatility (Figures 6–11), bank condition (p. 4), and the financial cycle (p. 4, citing Adrian and Shin). These are different concepts. Risk-sensitive margin rising with volatility is the intended design, not a flaw. The policy-relevant question is whether margin is *excessively* procyclical, that is, whether it rises more sharply or later than a well-calibrated risk measure would, as in Murphy et al. (2014) and Glasserman and Wu (2018).

The authors should:

- define the concept they use;
- state the benchmark;
- connect the evidence to it.

At present, the observation that "IM rises with VIX" (Figures 8–9) is consistent both with sound risk management and with harmful procyclicality.

### 3.4 Empirical evidence: sample, specification, and inference

**Sample period.** Most exhibits cover roughly 2015/16–2019, a period without systemic stress. The worst events in the sample are Brexit, February 2018, and December 2018. Drawing conclusions about crisis dynamics from this window requires caution. The paper should state this limitation prominently.

Since the paper was circulated shortly before the March 2020 market turmoil, which produced large and well-documented CCP margin calls, a revision should incorporate that episode. It is the most informative natural experiment available for the paper's thesis.

**Figure 6.** The figure plots quarterly peak VM against quarterly peak realized volatility. The authors acknowledge they cannot verify the peaks coincide (p. 14) and call the comparison "crude." The caption says peak VM is "the industry average of the maximum paid by/to each CCP." Averaging maxima across CCPs with different product mixes, many unrelated to equities, is hard to interpret. At minimum, the authors should:

- report a correlation or regression with appropriate inference;
- use CCP-relevant volatility measures (e.g., rates volatility for SwapClear and CME IRS, credit spreads for ICC);
- show CCP-by-CCP results.

**Figures 8–9.** These show a daily regression of IM (as a percent of contract value) on the VIX, in levels, over roughly 2002–2019.

- *Mechanical correlation.* CME sets S&P futures margins per contract, and these change discretely. Expressing margin as a percentage of contract value therefore builds in a mechanical correlation with the VIX: when the index falls, the denominator falls and the VIX typically rises. The authors should show results using dollar margin and/or margin changes, and should mark the dates of margin resets.
- *Persistence and inference.* Both series are highly persistent. A levels regression with a "bootstrapped confidence interval" is likely to badly overstate precision unless a block or stationary bootstrap was used. Please specify the bootstrap.
- *Units and axes.* The units of β = 1.39 are not stated. The axis labels in Figure 9 appear inconsistent with the caption: margin seems to be on the horizontal axis and VIX on the vertical, while the caption describes margin "versus VIX." Please clarify which variable is the regressand.
- *Plausibility check.* An IM percentage approaching 40% for S&P 500 futures is far above what I would expect. Please verify the series and its definition.

**Figure 11.** Changes in aggregate IM conflate changes in volatility, changes in positions, and model changes. The paper acknowledges this (p. 16) but then attributes the muted correlation to anti-procyclicality tools without evidence. A decomposition, even an approximate one using open interest or notional by CCP, would be informative.

**Figure 12 and Section 4.4.** These exhibits support the claim that default-fund calls are material and volatile:

- quarterly average changes in default-fund contributions per member;
- the largest individual call of over $540 million.

But the paper does not relate these calls to market conditions. Are large calls concentrated in high-volatility quarters? Without this, the procyclicality of default-fund calls is asserted rather than shown.

**Settlement (Section 4.3).** The paper reports that "the sum of the peak payment obligations in the prior twelve months was over $132 billion." Summing peaks across CCPs, and possibly across dates, overstates any simultaneous need. Please clarify what is summed, whether peaks are contemporaneous, and how this compares with netted settlement obligations.

### 3.5 The link to bank condition is not established empirically

The paper claims novelty in focusing on the impact of CCP procyclicality "on bank condition" (p. 4). Yet no exhibit uses bank-level data. The closest are Figures 14 and 15, both aggregate ratios with mismatched numerators and denominators.

**Figure 15.**
- *Numerator.* Committed CCP lines appear to cover all CCPs in the disclosure data, and the providers include non-US banks.
- *Denominator.* The denominator is liquid assets of large US domestic banks.
- *Inconsistent labels.* The caption ("liquid assets includes cash and other highly liquid assets") does not match the legend ("Cash and Treasuries").

**Figure 14.** "Largest total client position" is not defined. Is it client IM, notional, or capital required? "Excess capital" presumably refers to FCM adjusted net capital in excess of requirements; please state the regulatory definition.

To support the paper's central claim, the authors could:

- use supervisory data (FR Y-9C, FR 2052a, or FCM financial reports) to relate CCP-related outflows to bank liquidity buffers;
- or, at minimum, construct a stylized "stress-sum" combining channels 1–6 for a representative GSIB under a hypothetical scenario, and compare it with that bank's HQLA.

Even a back-of-the-envelope aggregation would go far beyond the current channel-by-channel discussion. That discussion never answers the question the title raises: *how large, in total, could CCP liquidity demands on banks become in a severe-but-plausible stress?*

### 3.6 Mitigants are underexplored

A balanced assessment should discuss factors that dampen the mechanisms described:

- **Central bank account access.** Designated FMUs' ability to hold cash at the Federal Reserve under Title VIII of Dodd-Frank is relevant to Section 4.6. The paper mentions CCPs withdrawing deposits from banks, but central bank deposits would reduce this channel.
- **Regulatory liquidity treatment.** The LCR and bank liquidity stress-testing treatment of CCP-related outflows matters.
- **Anti-procyclicality tools.** Floors and buffers (ESMA 2018b) are mentioned only briefly.
- **Offsetting VM inflows.** A bank's net position across many CCPs may include offsetting VM inflows.

The interaction between bank liquidity regulation and CCP demands is a natural place where the paper could add value. It is currently relegated to footnote 24.

### 3.7 The policy proposal needs more specificity

Section 5 is persuasive that multi-CCP liquidity stress tests could add value. It does not, however, say what such a test would involve:

- the scenarios;
- how bank-side liquidity responses and second-round effects would be modeled;
- the output metric;
- data-sharing requirements across jurisdictions (LCH SwapClear is UK-supervised);
- who would act on the results.

It also does not explain how the proposal differs from the CFTC (2016, 2017) and ESMA (2018a) exercises the authors cite, beyond including securities CCPs. Adding a concrete design sketch would strengthen the policy contribution considerably, including what the existing exercises found and what they missed.

Footnote 29 claims the macroprudential nature of the test "likely eliminates" window-dressing. That claim is unsupported, because CCPs can adjust margin parameters and liquidity arrangements in anticipation of tests.

### 3.8 Positioning and novelty

The claim that "we are not aware of any studies that focus on the impact of this procyclicality on bank condition" (p. 4) sits awkwardly with the paper's own discussion of Faruqui et al. (2018) on the CCP–bank nexus and with Gibson and Murawski (2013). The authors should state more precisely what is new relative to these papers and to Maruyama and Cerezetti (2019). The most defensible novelty is the multi-channel, multi-CCP aggregation perspective; the paper should lean into it.

The conceptual discussion could also engage more directly with the theoretical literature on margin spirals and funding liquidity, for example the Brunnermeier and Pedersen (2009, RFS) liquidity-spiral framework. The paper cites only Brunnermeier (2009, JEP). It could also engage with empirical work on collateral demand under central clearing. Footnote 4's description of "Duffie (2014)" as studying collateral demand under mandatory clearing does not match the cited chapter ("Too Important to Fail"); please check this citation.

### 3.9 Case-study interpretation

Several causal statements are stronger than warranted:

- **MF Global** (p. 17). The statement that LCH surcharges "led directly to its failure" simplifies a failure with multiple contributing factors, including its euro-sovereign repo-to-maturity exposures and rating downgrades. A more measured phrasing, such as "contributed materially," would be appropriate.
- **Lehman at CME** (p. 6). The statement that the portfolio "had a net value around $21 billion in May 2008" is puzzling given that the close-out occurred in September 2008. Please clarify the date and the meaning of "net value."
- **CCP incentives** (Section 4.7). The incentive discussion relies on two episodes, one from 1974 and one involving withheld margin of about $100 million. The general conclusion that CCPs "may have the ability and incentive to hoard" is plausible. It would be strengthened by linking it to ownership structure (member-owned versus for-profit, as hinted on p. 22) and to the size of skin-in-the-game.

## 4. Minor Comments and Presentation

**Figure 1.**
- The caption assigns the bars to the left-hand scale (notional) and the line to the right-hand scale (percent cleared). The axes and the text (p. 7, "the blue line") suggest otherwise.
- The text says clearing rose to 75%, but the percent axis tops out at 70%.

**Figure 4.** The text cites IM rising from under $194bn at end-2013 to over $425bn in August 2019, but the axis starts in 2014 and tops out at $400bn. Please clarify whether the series are stacked.

**Date notes on figures.** Figures 6, 7, 10–13, and 15 state "Date as of Q2-2018," yet the axes and text (e.g., OCC December 2018) refer to data through 2019. Please correct the notes.

**Figure 11.** The caption refers to "six major US CCPs," but LCH SwapClear is UK-based.

**Figure 12.**
- The caption refers to "the six CCPs," while footnote 22 says securities CCPs are excluded.
- The caption refers to left- and right-hand scales, but only one scale is shown.
- The text has "changes in average changes" (p. 18).

**Figure 13.** Specify which CCPs are included and whether the series is an average or an aggregate.

**Footnote 24.** It cites BCBS (2019) on the *leverage ratio* treatment of client cleared derivatives, but the text refers to the *liquidity coverage ratio*. Please reconcile.

**References.**
- CFTC (2016) and CFTC (2017) share the same URL.
- Raykov (2012) and Tompaidis (2012) carry 2018 DOIs.
- O'Neill and Vause (2016) points to a 2018 working paper.
- Bignon and Vuillemey is listed as forthcoming.

Please update all of these.

**Typos and wording.**
- "Ivana Ruffini Ruffini" (acknowledgements)
- "members' from each others' defaults" (p. 2)
- "originated due the clearing member's" (p. 3)
- "Nordic and German Power" (p. 3)
- "secund traders" → "second" (fn. 10)
- "one option the CCPs has" (p. 15)
- "Affairesen Marchandises" (p. 22)
- "is and generally viewed" (p. 24)
- "IM margin" (p. 16)
- JEL codes in lowercase

**Section 3, "Success means defaults are not amplified..."** This sentence and the following one could be tightened.

**Nasdaq Clearing.** The $107 million replenishment figure (p. 2) and the "two-thirds of the mutualized default fund" figure (p. 18) should be sourced.

**FSB (2018a) figure reference** (p. 23–24). The citation "FSB (Figure 11 2018a, on page 21)" is garbled.

**Haircuts** (p. 17). The sentence "rising haircuts ... could lead to changes in haircuts" is circular. Please rephrase. Also give the source and date for "approximately half of IM is in the form of securities."

**Data appendix.** Consider adding a short appendix describing the quantitative disclosure fields used, the CCP coverage of each figure, and any aggregation choices. This would aid replicability.

## 5. Recommendation

The paper addresses an important question and offers a valuable taxonomy and institutional synthesis. However, its central claim—that CCP liquidity demands constitute a material, procyclical source of systemic liquidity risk for banks—is supported mainly by illustration. The analysis lacks a counterfactual benchmark, an aggregation across channels, or bank-level evidence. Several exhibits also need correction and clearer documentation.

**For a research journal**, I would recommend **major revision** (or reject and resubmit). A revision would need to:

- clarify the bilateral counterfactual;
- separate redistributive flows from net liquidity absorption;
- provide at least one quantitative aggregation, either a stylized stress-sum or bank-level evidence;
- strengthen the econometrics in Figures 6, 9, and 11;
- incorporate the March 2020 episode.

**For a policy or practitioner outlet**, the paper is closer to publishable. It would still need the presentation corrections listed above, a more balanced treatment of mitigants, and a more concrete design for the proposed macroprudential stress test.