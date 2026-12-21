# Referee Report

**Manuscript:** "The Increasing Deflationary Influence of Consumer Digital Access Services" (Byrne and Corrado, FEDS 2020-021)

---

## 1. Summary

The paper argues that official price measures for consumer digital access services overstate inflation. These services are internet access, mobile phone service, cable/satellite TV, and subscription video on demand (SVOD), which together are just over 2 percent of PCE in 2018. It further argues that this overstatement has grown over time, so the bias in aggregate PCE inflation is not stable.

The method is a unit-value approach. For each service, nominal spending is divided by a constructed volume index:

- **Internet and smartphone service:** IP data transmitted, mainly from Cisco's Visual Networking Index.
- **Feature phones:** talk time.
- **Cable:** viewing hours times log channels.
- **Streaming:** usage times log library size.

The authors interpret this as a hedonic regression with a single quality characteristic, constrained to pass through the origin (p. 11).

The headline findings are:

- The aggregate digital access price index falls about 12 percent per year over 1988–2018, versus a rise of about 1 percent for the corresponding NIPA prices.
- The gap widens from about 7 pp (1988–97) to 15 pp (1998–2007) to 19 pp (2008–18).
- Substituting the index into PCE lowers average inflation by about ¼ pp over 30 years and by about 36 bp ("a weak ½") since 2008.
- The authors infer that labor productivity growth since 2005 is about 0.3 pp faster than measured (1.4 vs. 1.1 percent per year). They draw implications for monetary policy, fiscal indexation, and the measurement of "free" digital goods.

The question matters, and the authors are among the leading contributors to measuring IT prices. The core empirical claim (official telecom deflators fall far more slowly than any reasonable usage-based metric) is striking and worth documenting. However, the paper's central quantitative conclusions rest on one strong, largely untested identifying restriction: that consumer value is proportional to bits transmitted. Several other problems need attention before the conclusions can be accepted at face value:

- data and aggregation details are missing;
- quality metrics are inconsistent across services;
- there is no sensitivity analysis;
- the policy discussion contains some questionable reasoning.

---

## 2. Importance and Originality

**Strengths**

- The paper identifies a sector where measured prices sit far from plausible cost and usage trends.
- It emphasizes a time-varying bias rather than a level bias (pp. 2–3). This is an economically important distinction for policy and is well motivated with the Bernanke–Mishkin and Social Security COLA quotations.
- The decomposition into users, hours per user, and intensity per hour (pp. 5–7) is a transparent organizing device.
- The comparison with a "price per user" index (pp. 8, 10) usefully diagnoses what the official indexes are implicitly capturing.

**Qualifications**

- The claim that a worsening bias is "unremarked upon in previous literature" (p. 3) is strong. The authors' own earlier work (Byrne and Corrado 2017a,b) and Abdirahman et al. (2017), both cited, address closely related issues for telecom deflators.
- The contribution relative to the companion paper (Byrne and Corrado, forthcoming/2020) is not clearly delineated. The consumer surplus figure ($30,000 per user), the IT durables adjustment (fn. 21), and the capital-services appendix all come from that paper. The authors should state precisely what is new here.

---

## 3. Conceptual Framework

This is the most important set of concerns.

### 3.1 The proportionality assumption: bits as constant-quality units

The index treats a bit of data as a homogeneous commodity whose value to consumers does not change over time (p. 6). The analogy to electricity (p. 5) is instructive but, I think, misleading in a key respect:

- Electricity is sold at a per-kWh marginal price, so expenditure divided by kWh is a meaningful transaction price.
- Most fixed broadband, and increasingly mobile service, is sold on flat-rate or tiered plans with near-zero marginal price for usage within the allowance. Under such pricing, expenditure divided by usage is an average revenue per bit, not a price the consumer faces at the margin.

When usage expands at zero marginal cost, the unit value falls mechanically, whether or not the expansion reflects any increase in consumer welfare.

Several channels can raise bits per hour without proportionate welfare gains:

- higher default video bitrates chosen by content providers;
- autoplay and background app refreshes;
- advertising payloads;
- software updates;
- Wi-Fi-enabled IoT devices.

The paper acknowledges (p. 14, fn. 23) that video, including free video and advertising, accounts for 61 percent of downstream traffic. Video traffic per hour rises steeply with resolution, while willingness to pay rises much less than proportionally. Taken at face value, the approach implies that a move from SD to 4K streaming, with roughly an order of magnitude more bits per hour, is an order-of-magnitude increase in the real quantity of access services consumed.

In hedonic terms (p. 11), the method imposes an elasticity of value with respect to data volume of exactly one. Hedonic studies of broadband plans, including the cited Corrado–Ukhaneva work and Greenstein–McDevitt, generally find price elasticities with respect to speed or allowance well below one. That is consistent with the much slower declines the paper reports from that literature (p. 11, fn. 20).

The authors note that they "suspect the distortion from [the through-the-origin restriction] is second-order" (p. 11). The more consequential restriction is the unit elasticity, not the intercept.

**Requests:**

- (a) Present indexes for a range of value elasticities, using volume^θ for θ in, say, {0.25, 0.5, 0.75, 1}. Report how the PCE gap and the productivity adjustment change. My guess is that the qualitative conclusion of a widening gap survives, but the magnitudes would shrink substantially. Readers need to see this.
- (b) Where possible, discipline θ with evidence: plan-level hedonic coefficients on allowances or speeds, or revealed willingness to pay across data tiers.
- (c) Discuss explicitly how flat-rate pricing affects the interpretation of a unit-value index.

### 3.2 Inconsistent quality aggregators across services

Data are entered linearly for internet and smartphone service, while cable channels and streaming libraries enter in logs (p. 6). The justification given is that the former are "commodities" and the latter "differentiated products." This distinction is asserted rather than demonstrated, and it drives much of the difference in results across components:

- cable roughly +1 percent per year;
- internet −41 percent per year.

The data consumed over internet connections are themselves overwhelmingly differentiated content (video, social media). The letter-delivery analogy (p. 6) does not establish that the marginal bit has constant value. A unified treatment, or at least a robustness check applying a common functional form, is needed.

### 3.3 Usage versus price

For cable and streaming, the volume measure includes viewing hours (Appendix, p. 16). A household that pays the same subscription price but watches more TV registers a price decline; one that watches less registers a price increase.

This conflates movements along a demand curve, and changes in time allocation driven by competing activities (e.g., the migration of viewing to streaming), with changes in the price of a constant-quality service. Declining cable viewing hours in the 2010s mechanically push the cable index up, which may partly explain its small rise. The authors should:

- explain why usage, rather than capacity or availability, is the right volume concept for subscription services;
- show results using access- or capacity-based volume measures (e.g., subscribers × channels; provisioned speed rather than realized traffic).

### 3.4 The capital-theory benchmark

The paper uses the correspondence between its 12 percent aggregate decline and the roughly 13 percent decline in IT investment prices as corroboration (pp. 4, 9). This benchmark is weak for three reasons:

1. **Cost structure.** Access-service prices reflect labor, content and programming costs (very large for cable), spectrum, rights-of-way, and markups, not just IT capital costs. There is no reason to expect the service price to track IT investment prices one-for-one.
2. **Coincidental match.** The aggregate match is partly a weighting coincidence, since components range from +1 percent to −41 percent per year.
3. **Circularity.** The benchmark is the authors' own earlier estimates.

A cost-share-weighted dual calculation, treating service price change as a weighted average of input price changes plus TFP, would be a more convincing consistency check.

### 3.5 Cost-of-living interpretation

The paper moves between "price index," "true cost of living index," and "mismeasurement" without a clear welfare framework. For a new good such as smartphone data, the welfare-relevant price change is usually computed with reservation prices (e.g., Hausman 1999, cited). A unit-value decline is not equivalent.

The authors should state what index concept they are targeting and under what conditions their unit-value index approximates it.

### 3.6 Potential double counting with "free" goods

The implications section (p. 14) argues that rising data volumes reflect derived demand for free content, and the companion paper adds consumer surplus from free services. If the value of free content is already embedded in the access-service volume measure (because bits are valued at a constant access price), then adding a separate free-goods adjustment risks double counting. This should be addressed explicitly.

---

## 4. Data and Measurement

1. **Transparency.** The appendix (p. 16) refers to a table of sources and says complete calculations are "available from the authors on request." Footnote 10 instead refers to an "online technical appendix." For an index that "make[s] myriad judgements," a full public data appendix with replication files is essential.

2. **Cisco VNI.** VNI traffic figures are model-based estimates and forecasts, not direct measurements, and Cisco's methodology has changed across vintages. The authors should:
   - document which vintages are used;
   - explain how consumer traffic is separated from business traffic;
   - explain how the series is extended before VNI coverage begins, given an index starting in 1988.
   
   Internet access volumes in the dial-up era are particularly uncertain. Because the internet index falls 41 percent per year, early-period measurement error could materially affect the long-run averages.

3. **Wi-Fi offload.** A substantial share of smartphone data travels over home Wi-Fi and hence over fixed broadband connections. If smartphone volumes (users × hours × data per hour, Figure 2) include Wi-Fi traffic, there is double counting with fixed internet volumes. Mobile carrier revenue would also be divided by traffic it did not carry. Please clarify.

4. **Construction versus direct traffic.** Aggregate smartphone data are constructed as the product of three series (p. 7). It is not clear why this route is preferred to aggregate mobile traffic directly, or whether the two are reconciled.

5. **Streaming.** The index is based on Netflix, Amazon, and Hulu (fn. 9) but used to deflate the entire "Video and audio streaming and rental" line from 2007. That line includes audio streaming and rentals. The film = two episodes weighting (fn. 13) is arbitrary and needs sensitivity analysis. Library title counts at some providers reportedly fell as they shifted toward original content; the authors should report what their library series shows and how this affects the index.

6. **Spending shares.** Footnote 5 includes "a portion" of line 219 corresponding to "our estimate" of SVOD spending. The estimation method should be documented.

7. **Mobile equipment.** Footnote 14 indicates that the final alternative PCE combines service and handset prices. The paper should state clearly which index enters which spending line, and how the BEA reallocation of handset spending is handled throughout the sample.

---

## 5. Index Construction, Aggregation, and Inference

1. **Aggregation formula.** The paper does not state how the four service indexes are combined, how feature-phone and smartphone indexes are combined (p. 7), or how the alternative digital index is aggregated with the rest of PCE (p. 12). Specifically:
   - Is the formula chained Fisher, as in the NIPAs, or Törnqvist?
   - Are weights nominal spending shares?
   
   Given extreme relative price movements, the formula and chaining frequency matter.

2. **Comparability of the "official" aggregate.** "Our aggregation of the indexes used in the NIPAs" (p. 9) should be reconciled with BEA published components.

3. **Uncertainty and sensitivity.** There are no standard errors, confidence bands, or sensitivity tables. Given the judgmental inputs, a table showing the PCE gap under alternative assumptions would greatly strengthen the paper. Relevant variations include θ, the cable/streaming functional forms, VNI vintages, and the Wi-Fi treatment.

4. **Reconciling with prior hedonic estimates.** Prior hedonic studies find roughly 15 percent annual declines for 1990s internet access and more modest declines in the 2000s (p. 11, fn. 20). The present 41 percent figure is far outside this range. A direct reconciliation, ideally on overlapping periods, would help determine whether the gap reflects the unit-elasticity restriction (§3.1) or genuine omissions in hedonic methods.

5. **Price-per-user diagnostic.** The price-per-user comparison (p. 10) is interesting, but its interpretation needs care:
   - The statement that official prices imply "little change in quality ... for 30 years" sits uneasily with footnote 16, which states that real quality rose about 20 percent.
   - The mechanism offered is that item prices are flat and quality adjustment occurs only at item replacement (pp. 10–11). It is explicitly "speculat[ive]" and based on "casual observation."
   
   Because this mechanism is the paper's main explanation for the official-index shortfall, it deserves evidence. Possible sources include plan-level price histories, BLS documentation on replacement frequencies, or comparisons with the hedonic adjustments BLS reports for these strata.

---

## 6. Do the Results Support the Conclusions?

### 6.1 PCE inflation

The arithmetic is internally plausible. A roughly 2 percent share times a 19 pp gap gives roughly 0.38 pp, consistent with 36 bp. The direction of the result (official indexes understate declines) is credible. The magnitude, however, depends heavily on the unit-elasticity assumption and should be presented as an upper bound, or as one point within a range.

The framing of the headline number is also inconsistent:

| Location | Statement |
|---|---|
| Abstract | "nearly 1/2 percentage point slower ... since 2008" |
| Section V (p. 12) | magnifies "the marked reported slowdown ... since 1997 by nearly ½ percentage point" |
| Footnote 21 | 36 basis points, a "weak ½" |

These describe different objects: a level gap over 2008–18 versus a change in the gap relative to an earlier period. They should be stated precisely and consistently. Rounding 36 bp to "nearly ½" in the abstract overstates the finding.

### 6.2 Productivity

The productivity revision (p. 15) is reported without any description of the calculation. Key questions:

- What share of business-sector output do these services represent?
- Is the adjustment applied to final consumption only, or are intermediate purchases of the same services by businesses also re-deflated? Business purchases of telecom services are large; re-deflating them consistently affects industry value added, not aggregate business output.
- How are imports of equipment treated?

The claim that the slowdown is "on the order of 1 percentage point, rather than 1-¼" also needs care. The adjustment reduces the slowdown by about 0.2 pp (from 1.2 to 1.0). Moreover, mismeasurement that also existed, though smaller, before 2004 matters for explaining the slowdown only through its change. That should be stated more clearly.

### 6.3 Monetary policy

The statement that the FOMC "would need to remain accommodative for longer" (p. 14) follows only under a narrow reading of the target. Several considerations are not discussed:

- The 2 percent goal was set with knowledge of measurement bias, so a methodological change might lead to a reconsideration of the numerical goal.
- The rationale for positive inflation (lower-bound risk, downward nominal rigidities) concerns prices and wages that are sticky. Technology-driven relative price declines in a flexibly priced, quality-dominated sector may not call for accommodation at all; a substantial literature on which price index a central bank should target is relevant here.
- The authors' own argument (pp. 2–3) is that an evolving bias is what matters. The policy-relevant quantity is therefore the change in bias over the period during which the target was set, which is smaller than the level.

### 6.4 Fiscal policy

The claim that "increases to (nominal) tax revenues from 'bracket creep' would be more modest" (p. 14) appears to have the sign wrong. Federal tax brackets are indexed to the CPI. If measured CPI inflation were lower, bracket thresholds would rise more slowly. More nominal income would then fall into higher brackets, raising rather than lowering revenue. The same logic applied to benefits (slower COLA growth) is stated correctly.

In addition:

- Indexation uses CPI-U and chained CPI-U, not PCE. CPI weights for these services differ, so the PCE estimate does not translate directly.
- Real-income and welfare statements (p. 13) are subject to the same caveats as §3.5.

### 6.5 Consumer surplus

The $30,000-per-user figure (p. 14) is not derived in this paper. It is unclear whether it is cumulative, annual, or a present value. It should either be removed or clearly attributed and defined.

---

## 7. Robustness and Alternative Explanations

Beyond the requests above, I suggest the following:

- **Supply-side measures:** results using provisioned bandwidth or advertised speeds rather than realized traffic.
- **Subperiod sensitivity:** start dates of 1995 or 2000, to limit reliance on early-period internet volume data.
- **Market structure:** a discussion of whether markups changed (e.g., consolidation in cable and wireless). Rising markups would make official prices partly correct even with large quality gains.
- **Composition effects:** shifts across household types (e.g., cord-cutting by younger households), and whether averaging over users biases the indexes.
- **External validity:** a brief discussion of whether similar gaps appear in other countries. Abdirahman et al. (2017) on the UK would be a natural comparison, and could show whether methodological differences across statistical agencies produce different official trends.

---

## 8. Clarity, Organization, and Presentation

The paper is concise and readable, and its structure (motivation → method → example → aggregates → implications) is effective. Several presentation issues should be fixed:

**Tables and figures**
- Figures 1–4 and Tables 1a/1b are referenced but their contents do not appear in the text I received, so I could not verify the numbers.
- Section V refers to "table 1" while Section IV refers to "tables 1a, 1b."
- Tables should report subperiod averages for every component, both official and alternative, plus spending shares.

**Internal inconsistencies**
- "Data used per dollar spent on smartphone service has doubled annually for 16 years" (p. 7), but the stated period is 2007–2018 (11 years).
- Internal inconsistency on the ½ pp headline (see §6.1).

**Citation and reference errors**
- "Ukaneva" (fn. 12) vs. "Ukhaneva" (references).
- "Astine" (fn. 12) vs. "Anstine."
- "Stranger and Greenstein (2007)" (fn. 20) vs. 2009 in the references.
- Byrne and Corrado (forthcoming) and Byrne, Corrado and Sichel (forthcoming) are both attributed to NBER WP 25188.
- Byrne and Corrado (2020) is cited (fn. 11; appendix) but appears to be the same as the "forthcoming" reference.
- Goolsbee and Petrin (2004) and Coyle et al. (2019) appear in the references but not in the text.

**Typos**
- "Systemu" in the affiliation footnote.
- "due to in large part" (fn. 4).
- "each these services" (p. 5).
- "instead going" (p. 17).

**Appendix**
- The second appendix (pp. 17–18) on consumer digital capital services is only loosely connected to the main analysis. It could be shortened or folded into a reference to the companion paper.
- The SNA quotation in footnote 8 cautions against direct volume measures, which is exactly the method used here. The paper should engage with this objection in the main text rather than leave it in a footnote.

---

## 9. Assessment and Recommendation

**Strengths of the paper**
- It tackles a policy-relevant measurement question.
- It uses a creative and transparent decomposition of usage.
- It convincingly shows that official telecom deflators show little quality improvement relative to any usage-based metric.
- Its emphasis on a widening, rather than constant, bias is valuable.

**Main weaknesses**
1. The headline magnitudes depend on an untested assumption that consumer value is proportional to data volume, applied inconsistently across services. This is compounded by flat-rate pricing, which makes average revenue per bit a poor price concept.
2. Data construction and aggregation are insufficiently documented, and there is no sensitivity analysis.
3. The productivity and policy implications are asserted without the underlying calculations, and in one case (bracket creep) appear to be mis-signed.

**Recommendation: major revision.** The most valuable revision would present the alternative PCE gap as a range under transparent, empirically disciplined assumptions about the value elasticity of data and the choice of volume concept. It should also document fully the data, aggregation, and productivity calculations. If the widening-gap result survives these checks, as I suspect it may in qualitative terms, the paper would make a useful contribution to the price-measurement literature.