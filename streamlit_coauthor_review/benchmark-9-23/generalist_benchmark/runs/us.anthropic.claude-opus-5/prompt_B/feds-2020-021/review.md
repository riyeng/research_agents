# Referee Report

**Manuscript:** "The Increasing Deflationary Influence of Consumer Digital Access Services" (FEDS 2020-021)
**Authors:** David M. Byrne and Carol A. Corrado

---

## 1. Summary of the Paper

The paper asks whether official price indexes for consumer digital access services — fixed internet access, mobile/cellular service, cable/satellite TV, and subscription video streaming — understate the rate of quality-adjusted price decline, and whether any such bias has grown over time. The authors argue yes on both counts.

The method is a "weighted unit value" approach: for each of four service categories, the authors construct a direct volume index and divide nominal PCE spending by that volume index to obtain an implicit price. Volume is built from three margins — number of users, hours of use per user, and a quality-per-hour indicator. For internet and mobile the quality indicator is bits of IP traffic (Cisco VNI data); for cable it is the log of the average number of channels per system (FCC); for streaming it is the log of library size (films + series episodes, with two episodes weighted as one film).

Main findings: (i) the alternative aggregate digital access price index falls about 12 percent per year over 1988–2018 versus a roughly +1 percent per year rise in the NIPA-based aggregate (Tables 1a/1b, Figure 3); (ii) the gap widens from 7 pp (1988–97) to 15 pp (1998–2007) to 19 pp (2008–18); (iii) substituting the alternative index into total PCE lowers measured PCE inflation by about ¼ pp on average over 30 years and by roughly 36 basis points (39 bp including IT durables) since 2008 (Table 1, Figure 4); (iv) labor productivity growth is revised up by about 0.3 pp in both the 1995–2004 and post-2005 periods, so that the Fernald (2015) productivity slowdown narrows from about 1¼ pp to about 1 pp; (v) an ancillary claim that consumer surplus from digital goods and services amounted to roughly $30,000 per user, 2004–2017.

The paper is a short-format piece (main text ~15 pages) that reads as an *AEA Papers and Proceedings*–style note or a companion/summary to Byrne and Corrado (forthcoming) and Byrne and Corrado (2020).

---

## 2. Overall Assessment

The research question is important and the descriptive facts assembled here are genuinely useful. The paper's central observation — that official deflators for digital access services imply essentially zero quality improvement over three decades, and that this is implausible given what we know about the underlying IT capital and cloud service prices — is a serious and well-taken point that deserves attention from statistical agencies and from macroeconomists thinking about the inflation and productivity slowdowns.

However, in its present form the paper's headline quantitative claims rest on a measurement convention that is asserted rather than justified, and whose implications are, on reflection, economically implausible. Specifically, the paper's smartphone price index falls **50 percent per year for 11 years** (Section III), and its internet access index falls **41 percent per year for 30 years** (Table 1a). Taken literally, the latter implies an internet access price level in 2018 that is on the order of $10^{-7}$ times its 1988 level. The authors do not confront this. They instead argue that the *aggregate* 12 percent per year decline "accords with our expectation" because IT investment prices fell 13 percent per year — but the aggregate figure is a weighted average in which cable (falling ~1 percent) has large weight, so the agreement with the 13 percent benchmark is the product of averaging two components that are wildly on either side of it, not evidence that the component indexes are right. This is the central weakness, and it goes to the identification of the object being measured, not merely to robustness.

I therefore see the paper as publishable in a short-form outlet **only** if the authors substantially sharpen the conceptual justification for the unit-value approach, present the component indexes with appropriate caveats and sensitivity analysis, and — most importantly — demonstrate that the headline PCE and productivity numbers are not driven by the components whose measurement is least defensible. As a full-length journal article the paper would need considerably more.

---

## 3. Importance and Originality of the Question

**Strengths.** The question is first-order. Digital access services are over 2 percent of PCE (p. 3) and their share has risen sharply (Figure 1); if their deflator is badly biased and the bias is growing, then measured inflation, real consumption, and productivity are all affected in a time-varying way. The paper's framing in the introduction (pp. 2–3) — that a *stable* bias is manageable for policy but an *evolving* bias is not — is a genuinely useful organizing idea and is, to my knowledge, an original emphasis relative to Boskin et al. (1998), Moulton (2018), Bils (2009), and Goolsbee and Klenow (2018), all of which the authors correctly note were silent on the time-variation of bias (footnote 4).

**Concerns.**

1. The "increasing" claim in the title is doing a lot of work, and it is partly mechanical. The gap between the alternative and official aggregate indexes widens over time in part because the *composition* of digital access services shifts toward the categories where the authors' method produces the largest declines (mobile and internet) and away from cable. Since the enormous declines for mobile and internet are precisely the ones most vulnerable to the critique in Section 4 below, the "increasing bias" result is not robust to the same degree as the level result. The authors should decompose the widening gap into (a) within-category changes in the alternative-official spread and (b) shifting expenditure weights across categories.

2. The paper's novelty relative to the authors' own companion work is unclear. Byrne and Corrado (forthcoming, NBER WP 25188) and Byrne and Corrado (2020) are cited repeatedly as containing the underlying estimates, the IT durables indexes, the consumer capital services framework, and the consumer surplus calculation. The editor should ask the authors to state explicitly what is new here. As written, the appendix on "Consumer Digital Capital Services" (pp. 17–18) and the $30,000 consumer surplus figure (p. 14) are asserted without derivation and simply point the reader elsewhere. They should either be developed or dropped.

---

## 4. Validity of the Conceptual Argument

This is where the paper is weakest, and where revision is most needed.

### 4.1 Bits are not a welfare-relevant quantity unit

The paper treats internet and mobile service as "utilities delivering homogeneous bits of data" (p. 6) and defends this with an analogy to electricity kWh and to postal delivery ("the quality of delivery service for a letter is independent of the content"). The analogy fails in a specific and consequential way.

For electricity, a kWh delivers a fixed quantity of *useful* energy; the marginal kWh and the average kWh are close substitutes in the household's production function. For data, the marginal bit is emphatically *not* equivalent to the average bit of an earlier era. The single largest driver of IP traffic growth over this period is video, and specifically **increasing bitrate for the same content** — the same 90-minute film delivered in SD, then HD, then 4K, consumes roughly an order of magnitude more bits while delivering a far smaller multiple of consumer utility. The authors themselves cite Sandvine (footnote 23) reporting that video is 61 percent of downstream traffic. Codec and resolution changes therefore mean that a large share of measured bit growth is *not* a quality increase at all in any welfare-relevant sense; indeed, improved codecs (H.264 → H.265 → AV1) *reduce* bits for given quality, which under the authors' method would register as a price *increase*. This is a sign-ambiguous measurement problem, not a conservative one.

Relatedly, much traffic growth reflects background/automated traffic, pre-caching, autoplay, advertising, and cloud synchronization — bits the household never consciously "consumes."

The authors do acknowledge a version of this in footnote 11 ("the data transmission may be regarded as an input into a production process that takes place on the user's device"), but they do not follow through. If bits are an *input*, the appropriate deflator for the *service* is not spending per bit; one needs a model mapping bits to the final consumption service. This should be addressed head-on.

**Concrete suggestion.** Construct an alternative internet/mobile volume index that holds video bitrate fixed — e.g., convert video traffic to "video-hours at constant quality" using published average bitrates by resolution, and treat non-video traffic separately. Report the resulting price index alongside the bits-based index. My conjecture is that this alone would cut the measured decline by a large factor, and the paper would be far more credible for having shown it.

### 4.2 The implausibility of the component indexes

Section III states that smartphone data per dollar "has doubled annually for 16 years" (p. 7) — note in passing that the stated period is 2007–2018, i.e., 11 years, not 16; this needs correcting. But the substantive point is that a 50 percent annual price decline sustained over a decade, and a 41 percent annual decline for internet access sustained over three decades, imply cumulative price declines of many orders of magnitude. The authors nowhere report the *level* of their indexes, which I suspect is not accidental. Figure 3 presumably plots them but is not reproduced in the material I can see; the text gives only growth rates.

Three diagnostics the authors should supply:

- **Report index levels** (1988 = 100) for each of the four services and the aggregate, in a table. Let the reader see what a 41 percent annual decline implies.
- **Benchmark against independent hedonic estimates.** The authors cite Stranger and Greenstein (2007/2009) and Yu and Prud'homme (2010) at roughly 15 percent per year for the 1990s, and Greenstein and McDevitt (2011) and Flamm and Herrera (2017) as "more modest" for the 2000s (footnote 20). Their own estimate is 41 percent per year. The paper dismisses this as "noticeably slower prices than we find in our study" (p. 11) and moves on. A gap of 25+ pp per year against the entire hedonic literature is not a footnote-level discrepancy; it requires a substantive reconciliation. Which specification difference generates it? Is it the treatment of bits as quality? The absence of an intercept?
- **Cross-check against cloud.** The authors invoke Byrne, Corrado, and Sichel (forthcoming) cloud prices falling 7–17 percent per year (p. 5) as supporting evidence. But their internet index falls at *triple* the top of that range. If anything the cloud evidence argues *against* the internet and mobile numbers and in favor of something closer to the aggregate. The paper should acknowledge this tension rather than citing cloud as corroboration.

### 4.3 The zero-intercept restriction is not second-order

Section IV (p. 11) concedes that the method is "akin to a hedonic regression with a single quality control variable" and that it is "constrained to pass through the origin, meaning that the consumer derives no value from a purchased service she does not use." The authors dismiss this as "second-order at the high volumes of service we observe."

I do not think that is right, and it can be checked. The willingness to pay for connectivity has a large fixed component — always-on availability, the ability to make a call or send a message, network access as an option value — that is essentially independent of throughput. A functional form in which the value of the service is proportional to bits will mechanically attribute all of the growth in bits to quality and none to changing composition of a largely fixed-value service. The relevant test is easy to describe: estimate a hedonic on plan-level cross-sections (price on log data allowance/throughput plus controls) and see whether the elasticity is anywhere near unity. If the elasticity is, say, 0.2, the implied price decline is roughly one-fifth of what the unit-value method delivers. The authors have the data sources (Corrado and Ukhaneva 2016, 2019 do exactly this kind of cross-country plan-level work for bundled broadband) and should do this, at least for a subperiod.

### 4.4 Cable and streaming quality indicators

The log-channels indicator for cable (p. 6) and log-library-size for streaming (p. 6, footnote 13) are, as the authors admit for cable, "coarse" (footnote 12). Two issues:

- The log specification is asserted, not estimated — "the quality improvement is the same when a system goes from 10 to 20 channels as when the system goes from 100 to 200 channels." This is a strong assumption at the top of the distribution (the 200th channel is plausibly worth much less than the 20th relative to the log rule), and Anstine (2001), which the authors cite, indicates channel types differ substantially in valuation. Since cable is the largest weight in the early sample, the specification matters for the level and for the "increasing bias" result.
- The streaming weighting — "each film the same weight as two series episodes" (footnote 13) — is arbitrary. More importantly, library *size* is a poor proxy for streaming quality when the industry's competitive strategy has shifted toward fewer, higher-budget originals; Netflix's catalog has at times *shrunk* while subscriber willingness to pay rose. The authors should report sensitivity to alternatives (e.g., hours viewed, content spending).
- Netflix/Hulu/Amazon SVOD is used to deflate the whole BEA "Video and audio streaming and rental" line from 2007 (footnote 9), and the consumption measure is "a portion of" that line "corresponding to our estimate of subscription video on demand spending" (footnote 5). The details of this allocation are consequential and are not provided.

---

## 5. Data and Measurement

**Strengths.** Assembling a consistent 1987–2018 annual series on connected households, users, hours per user, and volume across four services from Cisco, Nielsen, FCC, company reports, trade groups, and consultancies is real work and a contribution in itself. The three-margin decomposition (users × hours per user × quality per hour) is transparent and pedagogically clear; Figure 2 illustrating it for smartphones is effective.

**Serious concerns.**

1. **Reproducibility.** The appendix says "Complete accounting of the calculations is provided in the spreadsheet available from the authors on request" (p. 16). For a paper whose entire contribution is a constructed measure, this is inadequate. The spreadsheet, or a full data appendix with series-by-series sources, splices, and interpolation rules, must be published. The "online technical appendix" referenced in footnote 10 is not included in the manuscript I received, so I cannot evaluate the construction. **This is a binding limitation on my ability to assess the paper.**

2. **Cisco VNI as the central data source.** Cisco's Visual Networking Index is a proprietary, model-based *forecast-and-estimate* product, not a measurement. It has no published methodology of the kind that would allow replication, its historical figures have been revised, and Cisco has a commercial interest in projecting traffic growth (it sells networking equipment). A paper whose headline result is driven almost entirely by the growth rate of this one series must (a) say so explicitly, (b) discuss the provenance and revision history, and (c) validate against at least one independent source — internet exchange point traffic (e.g., DE-CIX, AMS-IX), FCC Measuring Broadband America, MLab, or carrier-reported data volumes in 10-K filings. The authors also need to explain how Cisco's *global/regional* traffic totals are mapped to *U.S. household* consumption, and how business traffic is stripped out.

3. **Coverage of the spending measure.** Nominal spending comes from BEA PCE lines. But the mapping from BEA lines to the volume measures is not clean. Bundled "triple play" packages are a major share of household spending; how is a bundled bill allocated between internet, cable, and voice, and does the allocation change over time in ways that mechanically affect the unit values? Similarly, footnote 14 notes that BEA's mobile services line now includes handset spending and that the authors construct a composite equipment-plus-services index falling 20 percent per year; the treatment of this boundary needs more than a footnote, since it materially changes the mobile number (42 percent for services proper vs. 20 percent for the composite).

4. **The 1987–1997 period.** Internet access was negligible in household budgets before the mid-1990s and IP traffic data for that era are extremely thin. What is the source for the early internet volume series, and how much of the reported 41 percent average annual decline for internet comes from a handful of very early years with tiny weights and enormous growth rates? Please report subperiod averages by *component* (not just the aggregate), as is done for the aggregate in Table 1a.

5. **Hours per user.** Nielsen-type panel measures of time spent have well-documented discontinuities as measurement technology changed (diaries → meters → digital measurement → cross-platform). Splices here will directly contaminate the volume index. The paper should document splice points and show sensitivity.

---

## 6. Empirical Strategy, Estimation, and Inference

There is essentially no statistical inference in the paper, and this is a real shortcoming for a paper making quantitative claims about magnitudes that feed into policy conclusions.

- **No uncertainty quantification.** Every number in Tables 1a/1b and Figure 3/4 is a point estimate built from a chain of judgments — the appendix itself says the authors "make myriad judgements" (p. 16). A paper whose punchline is "36 basis points, a 'weak ½'" (footnote 21) needs a range. I would strongly urge a Monte Carlo or systematic sensitivity exercise: vary the quality-elasticity on bits (1.0, 0.5, 0.25), the log-channels specification, the streaming weighting, and the handling of bundles, and report the resulting distribution of the effect on PCE inflation and productivity. This would also let readers see which assumption the result hinges on.

- **The aggregation is not described.** How are the four component indexes combined — Fisher, Törnqvist, Laspeyres? With what weights, and are they chained annually? Given the extreme dispersion of component growth rates (+1 percent for cable to −41 percent for internet), the aggregation formula matters enormously. Likewise for the substitution into total PCE: the authors need to state whether they re-aggregate the full Fisher PCE index consistently (including the effect of changed real quantities on chain weights) or apply a simple weighted-average approximation. A −41 percent component price in a chained index implies exploding real quantities, which will interact with weights in ways that a simple approximation misses.

- **The productivity calculation (p. 15) is underdocumented.** The authors report labor productivity revised from 1.1 to 1.4 percent (2005–) and 2.3 to 2.4 percent (1995–2004). But consumer digital access services are *output of the business sector*, so changing their deflator changes both real business output and, potentially, real intermediate inputs elsewhere. The mechanics of the revision need to be spelled out: what is the output concept, which industries are affected, and is there any offsetting effect through intermediate use? The appendix note (p. 15) that consumer-capital-services moves "do not affect measured output per hour in the business sector" is asserted without demonstration.

- **A discrepancy to check.** Section V says the alternative total PCE index rises 1.9 percent vs. 2.1 percent official over 30 years, described as "¼ percentage point more slowly." 2.1 − 1.9 = 0.2, and the text elsewhere says "nearly ½ percentage point" for the post-2008 period and 36 bp in footnote 21. The abstract says "nearly 1/2 percentage point slower... since 2008." These figures need to be stated consistently and with explicit periods attached; as written the reader cannot tell which number applies to which sample.

---

## 7. Do the Results Support the Conclusions?

Partially.

- The conclusion that **official digital access deflators embed essentially no quality improvement** is well supported and is the paper's most robust and valuable finding. The comparison in Figure 3 between the official aggregate and the *price-per-user* index (which controls only for the number of users) is a clean and telling diagnostic: they track each other closely, implying official indexes credit no per-user quality gain over 30 years. The accompanying observation that this holds *despite* BLS use of hedonics for internet, TV, and cellular (p. 10, footnote 17), and the conjecture that infrequent item turnover combined with flat posted plan prices is the culprit (pp. 10–11, drawing on Greenstein 2002 and the Nakamura–Steinsson 2012 mechanism) is insightful and constitutes a plausible, testable hypothesis about *why* official indexes behave as they do. I would encourage the authors to foreground this.

- The conclusion that **the bias is quantitatively large and growing**, with specific magnitudes for PCE inflation and productivity, is *not* adequately supported, for the reasons in Sections 4–6. The magnitudes are entirely a function of (i) treating bits as proportional to service quality and (ii) the zero intercept. Neither is validated.

- The **consumer surplus claim** — "about $30,000 per user from 2004 to 2017" (p. 14) — is presented with no derivation whatsoever, no statement of whether it is cumulative or annual, and no explanation of the counterfactual. The appendix (p. 18) merely says it is "built from the price and quantity dynamics of three separately estimated components of PCE as set out in table 3 of Byrne and Corrado (2020)." As it stands this is an unsupported assertion in a paper that otherwise tries to be careful, and it invites the reader to doubt the rest. Either derive it or remove it.

- The **policy implications section** (Section VI, pp. 13–15) overreaches in one respect that should be corrected. The paper suggests that if BEA adopted this method, "monetary policy would need to remain accommodative for longer to ensure the economy reaches the 2 percent inflation target" (pp. 13–14). But the 2 percent goal is a goal for a *measured* index; a one-time redefinition of the index would presumably be accompanied by reconsideration of the numerical goal (as the authors' own framing in the introduction, pp. 2–3, implies). More importantly, for monetary policy what matters is not the *level* of the bias but its *variation at business-cycle frequencies*; a smooth secular trend in bias is largely absorbed into the estimate of the target-consistent measured inflation rate. The paper's own emphasis on the *change* in bias is the right one, but the change here is slow-moving and secular, which is quite different from a cyclically varying wedge. This distinction deserves a paragraph.

---

## 8. Alternative Explanations and Interpretation

Several alternative readings of the evidence deserve discussion and currently get none:

1. **Falling marginal cost of bits ≠ falling price of the service consumers buy.** The cost of transporting a bit has collapsed; the price of a household's *access subscription* has not, and the industry is characterized by substantial market power and price discrimination. The authors briefly gesture at the iPhone/market-power question in the opening paragraph but never return to it. A model in which marginal cost falls dramatically while price is set by demand (with rising surplus captured by consumers *and* producers) implies that the unit-value approach conflates falling marginal cost with falling quality-adjusted price. Since the paper's own capital-theoretic benchmark (Jorgenson 1963, p. 4) is a *cost-side* argument, this is exactly the wedge one should worry about. Note the authors themselves flag that capital service prices and investment prices "may diverge as utilization rates adapt" (p. 4) — that caveat cuts against their headline validation.

2. **Free content is the driver of bit growth, and it is outside the PCE boundary.** The paper acknowledges this (p. 14, footnote 23) but does not draw the implication: if bits grow because YouTube and Instagram content is free and abundant, the increase in value accrues to the *content*, not to the access service. Attributing it to the access deflator double-counts relative to the free-goods literature (Brynjolfsson et al. 2019; Nakamura, Samuels, and Soloveichik 2017) that the authors also invoke. The paper needs to take a clear stand on where the surplus is booked to avoid internal inconsistency.

3. **Do households behave as if quality-adjusted prices fell 41 percent per year?** A useful external validity check: what does the expenditure share and substitution behavior imply? If the quality-adjusted price of internet access fell by seven orders of magnitude, standard demand systems with plausible elasticities would predict expenditure share dynamics quite different from what Figure 1 shows (a share rising to only ~2 percent of PCE). A back-of-envelope consistency check against a demand system would be informative and is the kind of discipline this literature often lacks.

4. **External validity / international comparison.** Abdirahman et al. (2017) and Coyle et al. (2019) applied a similar approach to UK telecoms (cited on p. 5, footnote 7). What declines did they find, and are the U.S. results in the same ballpark? This is a natural and cheap validation exercise.

---

## 9. Clarity, Organization, and Presentation

The paper is well written at the sentence level and the motivating examples (the iPhone cameras, the delayed inclusion of cellular in the CPI) are effective. The three-margin framework is clearly explained. But presentation problems are numerous:

**Substantive presentation issues**
- **No index levels reported anywhere.** Add a table of levels for all components and aggregates.
- **Figures 1–4 are referenced but the manuscript as provided does not display legible figure content** (only page-break artifacts appear). I therefore cannot evaluate the figures, and note this as a limitation of my review. Axis labels, units, and sources must be clear in the published version.
- **Tables 1, 1a, 1b are discussed in text but not visible in the material provided.** Same limitation. Please ensure they report: component and aggregate growth rates by subperiod, expenditure weights by subperiod, and the official counterparts.
- **Two appendices are both titled "Appendix."** Retitle as Appendix A (Data Sources and Methods) and Appendix B (Consumer Digital Capital Services). Appendix A consists of a single paragraph plus a reference to an unavailable table; it must be expanded substantially.
- Section VI mixes three quite different exercises (PCE, productivity, consumer surplus) at very different levels of rigor. Consider separating the well-supported from the speculative.

**Errors and inconsistencies to fix**
- p. 1, footnote: "Board of Governors of the Federal Reserve **Systemu**" — typo.
- p. 7: "data used per dollar spent on smartphone service has doubled annually for **16 years**" — the stated sample is 2007–2018 (11 years). Also, a 50 percent annual price decline corresponds to doubling of data per dollar; please state the arithmetic explicitly.
- p. 8: "Our mobile phone service index... moves down **42 percent** per year" vs. Table 1a reportedly showing mobile access at 18 percent per year and footnote 14 giving a 20 percent composite. Three different mobile numbers appear; the definitions and periods must be disambiguated in one place.
- Section V: the 1.9 vs. 2.1 percent figures are described as a "¼ percentage point" gap (0.2 pp). Reconcile with the abstract's "nearly ½ percentage point... since 2008" and footnote 21's 36/39 bp.
- p. 5, footnote 12 and reference list: "**Astine** (2001)" in the footnote vs. "**Anstine**, Diane Bruce (2001)" in the references.
- References: "**Stranger** and Greenstein" — the correct surname is Stranger? Please verify; the text (footnote 20) dates it 2007 while the reference list says 2009. Reconcile.
- Reference list: Byrne and Corrado (forthcoming) and Byrne, Corrado, and Sichel (forthcoming) are both given as "NBER Working Paper (25188)" — one of these must be wrong.
- Reference list: Coyle, Abdirahman, Heys, and Stewart (2019) has no journal/outlet; Abdirahman et al. (2017) appears to be the same work under a different author order — clarify whether these are two items or one.
- Goolsbee and Petrin (2004) appears in the references but I do not see it cited in the text; either cite or remove.
- p. 16 and p. 5: Corrado and Ukhaneva is spelled "Ukaneva" in footnote 12 and "Ukhaneva" in the references.

---

## 10. Summary of Principal Recommendations

**Essential (must be addressed)**

1. Publish the full data appendix and construction spreadsheet. Without it the paper is not evaluable or reproducible.
2. Relax the unit-elasticity assumption on bits. Report the alternative indexes under (a) constant-video-bitrate volume, and (b) hedonic elasticities estimated from plan-level cross-sections. Show how the headline PCE and productivity numbers move.
3. Report index *levels* and confront the magnitudes implied by 41 and 50 percent annual declines.
4. Reconcile with the existing hedonic literature (Stranger–Greenstein, Yu–Prud'homme, Greenstein–McDevitt, Flamm–Herrera, Yun et al.) and with the cloud price evidence in Byrne–Corrado–Sichel, rather than noting the discrepancy in a footnote.
5. Validate Cisco VNI against at least one independent traffic source and document the U.S.-household mapping.
6. Decompose the widening alternative-official gap into within-category and composition effects.
7. Provide a systematic sensitivity/uncertainty analysis for the PCE inflation and productivity revisions.
8. Either derive or delete the $30,000 consumer surplus figure; document the productivity calculation mechanics.
9. Fix the numerical inconsistencies (mobile index, 16 vs. 11 years, ¼ vs. ½ pp) and the reference-list errors.

**Desirable**

10. Document the aggregation formulas and the re-aggregation of total PCE.
11. Address the marginal-cost-vs.-price wedge and the free-content double-counting issue explicitly.
12. Sharpen and moderate the monetary policy discussion, distinguishing secular from cyclical bias.
13. Compare with the UK results of Abdirahman et al. / Coyle et al.
14. Foreground the "flat posted plan prices + infrequent item turnover" diagnosis, which is the paper's most actionable insight for statistical agencies.

---

## 11. Recommendation

**Major revision.** For a short-form outlet (e.g., *AEA Papers and Proceedings*, or the intended volume in the Corrado–Haskel–Miranda–Sichel series), items 1–4, 6, 8, and 9 are the minimum. For a full-length journal, the paper would additionally need the sensitivity analysis (7), the independent data validation (5), and a serious engagement with the conceptual issues in Section 4 of this report.

I want to close by emphasizing that I regard the underlying project as valuable. The demonstration that official digital access deflators imply zero quality change over three decades — and the diagnosis of why — is an important contribution that should be published. My objections are to the specific quantitative magnitudes and to the confidence with which they are carried into policy conclusions, not to the enterprise.