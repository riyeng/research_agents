# Referee Report

**Manuscript:** "Rising Import Tariffs, Falling Export Growth: When Modern Supply Chains Meet Old-Style Protectionism"
**Authors:** Kyle Handley, Fariha Kamal, Ryan Monarch
**IFDP No. 1270 (December 2019 draft)**

---

## 1. Summary of the Paper

The paper asks whether the 2018–19 U.S. import tariff increases depressed U.S. *export* growth through firm-level supply-chain linkages — i.e., whether tariffs on imported inputs acted as a de facto export tax for firms that both import and export.

The paper has two parts.

**Descriptive part (Sections 2.2–2.4).** Using the confidential Longitudinal Firm Trade Transactions Database (LFTTD) linked to the Longitudinal Business Database (LBD) for 2016 — deliberately pre-dating tariff anticipation — the authors match firms to the HS codes that would later receive tariffs. Key facts: ~33% of importers (32% of private non-farm employment) and ~19% of exporters (23% of employment) were in affected product categories; affected importers are roughly twice the size of the average importer and nine times the average firm; implied duties are ~$900/worker overall and ~$1,600/worker in manufacturing (Tables 1–3); and 84% of U.S. export value (24% of exporters) came from firms importing at least one tariffed product, falling to 43% (13%) when restricting to tariffed imports in the same HS4 heading as the firm's exports (Table 4).

**Econometric part (Sections 3–4).** The authors collapse the firm-level information into HS6 product-level "import tariff exposure" (ITE) measures — the share of 2016 exporters of product *p* who imported a tariffed product in (i) the same HS6 ("narrow"), (ii) the same HS4 ("baseline"), or (iii) any HS code ("broad"), plus a cost-based measure. These are merged with public monthly HS6×country export data (2017–2019Q3) and used in a difference-in-differences specification on 12-month log export changes, controlling for retaliatory export tariffs and a battery of fixed effects. Main result: moving from zero exposure to mean baseline exposure is associated with ~2 pp lower 12-month export growth by 2019Q3; the AVE of this friction is ~1.7% at the mean and ~3.7% at mean + 1 s.d. (Tables 10, 13). A decomposition (Table 14) attributes ~60% of the effect to the HS4/HS6-proximate ("supply chain") component rather than the residual broad exposure.

---

## 2. Overall Assessment

This is a timely, well-executed, and genuinely useful paper. The central idea — that in a world of firm-level global sourcing, import protection functions partly as an export tax, and that this channel is missing from the existing evaluations of the 2018–19 tariffs — is important and, to my knowledge, was novel at the time of writing. The descriptive facts in Tables 1–4 are, on their own, a valuable public good: the finding that firms accounting for 84% of U.S. export value were hit by import tariffs is a striking statistic that only the confidential microdata can produce. The methodological point — that 2016 firm-level micro moments can be projected onto near-real-time public trade data to evaluate contemporaneous policy — is a sensible and reusable idea.

My concerns are primarily about the credibility of the identification in the regression section, the interpretation of the ITE measure, and the quantitative claims (the AVE calculation and the counterfactual). I believe several of these can be addressed, but some are fundamental and should at minimum lead to more careful hedging of the language. I would characterize this as a **major revision** relative to the standard of a good general-interest or top field journal.

---

## 3. Importance and Originality

**Strengths.** The research question is first-order. Contemporaneous work (Amiti–Redding–Weinstein 2019; Fajgelbaum et al. 2020; Cavallo et al. 2019; Flaaen–Hortaçsu–Tintelnot 2019) focused on direct price and quantity effects on imports, and on retaliation effects on exports. The indirect input-cost/supply-chain spillover onto *exports to third countries* is a genuinely distinct margin, and if the magnitudes here are right they are large relative to the direct effects. The link to Blanchard–Bown–Johnson (2016) on optimal tariffs with global value chains is apt and well made (p. 4–5).

**Concerns on framing.** The abstract and introduction repeatedly use causal language ("import tariffs restrained U.S. exports," p. 1; "we estimate and quantify the supply chain spillovers," p. 1) that outruns what the design can deliver (see §5 below). The paper would be stronger, not weaker, if it were framed as: (a) definitive new descriptive facts on tariff incidence from microdata; plus (b) suggestive, cross-sectionally identified evidence that exposure predicts weaker export growth. Relatedly, the paper never engages with the most obvious alternative aggregate explanation for the 2019 export slowdown: the global manufacturing/trade slowdown of 2018–19 and the appreciation of the dollar. Figure 1 is offered as evidence that the decline is broad-based, but a *broad-based* decline is exactly what a global demand story predicts; Figure 1 therefore arguably weakens rather than strengthens the authors' case, and should be discussed accordingly.

---

## 4. Relationship to the Literature

The literature discussion is accurate, well-organized, and appropriately positioned. A few gaps:

1. The paper does not engage with the large literature on **import tariffs and export performance in developing countries** (e.g., the input-tariff/productivity and export-quality literatures), which provides the closest prior empirical analogues to the mechanism studied here and would give useful priors on elasticity magnitudes.
2. **Flaaen and Pierce (2019)** is cited (fn. 7) but not seriously confronted. That paper uses input-output tables to construct input-cost exposure for U.S. manufacturing and finds effects on employment and output. It is the natural benchmark: how do the authors' firm-based exposure measures compare to an IO-based measure at the same level of aggregation? Do they agree on which sectors are exposed? A horse race, or at least a correlation, would be very informative and would help distinguish "supply chain linkage" from "sector is input-intensive."
3. The Almunia et al. (2018) and Boehm et al. (2019) citations motivate amplification but are not used to discipline the magnitudes. Boehm et al. in particular provide an estimated elasticity of output to input disruptions that could be used as a sanity check on the implied effects here.

---

## 5. Identification and Empirical Strategy — Principal Concerns

### 5.1 The identifying variation is cross-sectional, and ITE is not plausibly orthogonal to product-level export trends

Equation (8) identifies ΓQt−0 from the interaction of a **time-invariant, product-level** exposure measure with post-2017 quarter dummies. The HS6-calendar-quarter fixed effects absorb level differences, but the identifying assumption is that, absent the tariffs, export growth in 2018–19 would have evolved *similarly* in high- and low-ITE products conditional on country×time and section×time effects.

Table 6 is evidence against this. In 2017 — before any tariffs — high-ITE products had *significantly higher* export growth (+0.077, s.e. 0.024). The authors acknowledge this and add HS6 fixed effects, but HS6 FEs remove level differences, not differential *trends*. If import-intensive, supply-chain-integrated products were on a differentially strong growth path in 2017, they may also be the products most exposed to the 2018–19 *global* trade slowdown — mean reversion, or exposure to the same global cycle that drove the tariffs' salience. The section×time fixed effects help, but ITE varies substantially *within* section (this should be documented), and the concern operates precisely at the within-section level.

**Requests:**
- Report a proper **event-study/pre-trend analysis** with ITE interacted with *pre-2018* quarters (e.g., 2016Q1–2017Q4 relative to 2015), not just a single pooled pre-period regression. Fajgelbaum et al. (2020) are cited (fn. 25) as evidence of no differential pre-trends for *their* treatment variable; that is not evidence about *this* treatment variable. The Table 6 result suggests there *is* a pre-trend.
- Report the R² / within-section variance decomposition of ITE, so readers can judge what is doing the work.
- Consider including product-level controls that proxy for exposure to global cycles: e.g., capital/intermediate/consumer good classification, durability, the product's pre-period import intensity from IO tables, and the product's global (non-U.S.) export growth. The last of these is especially valuable: if high-ITE products saw weaker *world* export growth ex-U.S., the result is a global-demand artifact. This strikes me as the single most important robustness exercise missing from the paper.

### 5.2 ITE may be a proxy for "China-linked product," not "supply-chain-linked product"

Because Section 301 tariffs dominate the tariff universe, a product with high ITE is largely a product whose U.S. exporters sourced from China. Such products may differ systematically in their global demand exposure (electronics, machinery). The Table 16 exercise excluding exports *to* China addresses a different concern (bilateral China-China correlation), not this one. Two suggestions:
- Construct a "placebo" exposure measure using 2016 imports from China in the same HS4 that were *not* tariffed, and include it alongside ITE. If the effect is about tariffs rather than China-linkage, the placebo should be insignificant. This is the cleanest available test and I would consider it close to essential.
- Similarly, construct exposure using tariffed products *not* in the firm's HS4 but imported from the same *source countries*, to separate country-sourcing from product-linkage.

### 5.3 Interpretation of ITE as a share of *exporters*, not of trade

The authors defend the count-based measure over value-weighting (p. 12–13, and Appendix A), and the arguments about outlier influence and non-proportional responses are reasonable. But the defense is incomplete in two ways. First, Appendix A equation (11)–(12) shows that the coefficient on the *count share* equals the average friction δ̄ **times an adjustment factor B** that depends on the relative size of affected firms. Since the paper documents that affected firms are much larger than average (Table 2), B > 1 mechanically, and the coefficient is not δ̄. Yet in Section 4.2 the coefficients are converted directly into AVEs as if they measured the average friction. This inconsistency should be confronted: what is the implied B, and how does it affect the AVE interpretation?

Second, if the count measure is preferred on robustness grounds, the value-weighted version should nonetheless be shown in an appendix. Readers will want to know whether the sign and rough magnitude survive; if they do not, that is important information.

### 5.4 The AVE calculation and the retaliation elasticity

Equation (9) computes the AVE by dividing the ITE coefficient by θτ, the estimated retaliation elasticity (≈ −1.06). Two issues:

(a) **θτ ≈ −1.06 is implausibly small in absolute value** for a trade elasticity estimated on HS6×country monthly flows. Fajgelbaum et al. (2020) obtain elasticities in this neighborhood for their specification, and the authors note the consistency (p. 17), but a small denominator mechanically *inflates* the AVE. The paper's headline AVE claims (2% at the mean, 4% at mean+1 s.d., 10% for the broad measure at mean+1 s.d. per Table 13) are therefore extremely sensitive to θτ. A 10% AVE from the broad measure is, frankly, not credible and should give the authors pause about the whole exercise. Please report AVEs under a range of plausible external trade elasticities (e.g., 3, 5) and be explicit that the headline numbers rest on the within-sample retaliation elasticity.

(b) The AVE in Table 13 is reported with negative signs (e.g., "−1.65"), which is confusing given equation (9) yields a tariff-equivalent. Also, the ordering of the AVEs is odd: the *broad* measure gives the *largest* AVE (−8 to −10%), which is the opposite of what the supply-chain story predicts and directly contradicts the decomposition in Section 4.2.1 that the HS4-proximate channel dominates. This tension is not addressed and needs to be.

### 5.5 The counterfactual (Section 4.2.1) is not well identified

The "60% smaller" counterfactual is arithmetic on coefficients from column (6) of Table 14, where the broad-net-of-baseline term is *statistically insignificant* (−0.052, s.e. 0.039). The counterfactual thus rests on an insignificant coefficient, and the decomposition relies on the three ITE measures being sufficiently non-collinear — which is doubtful given they are nested and share a denominator. Please report the pairwise correlations among ITE, ITE^Broad, ITE^Narrow and the residual differences, plus VIFs, and report a formal test of the difference between the baseline and residual-broad coefficients rather than reading significance off each separately. Footnote 31's alternative route to "60%" (1 − 0.052/0.131) is a ratio of coefficients whose standard error is not reported and which is likely enormous. I would either drop the counterfactual or present it with a confidence interval and heavy caveats. The abstract and conclusion currently present "60%" as a finding.

### 5.6 Inference

Standard errors are clustered on HS6, the level of ITE variation. This is appropriate for the treatment, but the dependent variable is a 12-month overlapping log difference measured monthly, which induces strong serial correlation *within* HS6×country over time; clustering on HS6 handles this if the serial dependence is entirely within HS6, but there is likely also correlation across products within country over time. Given country×time FEs, that may be largely absorbed, but two-way clustering on HS6 and country×time (or HS4 and country) should be reported. Also: with ~5,000 HS6 clusters, the number of clusters is fine, but the paper should state it.

Relatedly, the log-difference specification drops all zeros and all entering/exiting product-country flows. Extensive-margin adjustment is precisely one of the mechanisms the paper invokes ("exit export markets altogether," p. 2). Dropping it may attenuate, or bias in an unknown direction. Please report a PPML specification in levels with the same fixed effects, which handles zeros and is now standard for gravity-type estimation.

---

## 6. Data and Measurement

**Strengths.** The LFTTD–LBD linkage is the right data. The decision to fix exposure at 2016 is well-argued (p. 7) and the persistence argument is plausible. The tariff database construction from USITC schedules and Bown–Zhang is careful.

**Concerns.**

1. **The 2016 choice cuts both ways.** Trading status is persistent for large firms, but the paper asserts rather than demonstrates this. Please provide evidence: e.g., using LFTTD 2014–2016, report transition rates in HS4-level import participation, and ideally show that ITE constructed from 2014 is highly correlated with ITE constructed from 2016. A measure that is noisy across years is attenuated, and the attenuation may be heterogeneous across products.

2. **Table 2 reports "standard deviations in parentheses"** in the note, but no parentheses appear in the table. Please fix.

3. **Table 1 inconsistency.** The text (p. 8) says affected imports were "11.2% of total imports"; Table 1 reports 11.5%. Also, the abstract and Table 4 say 84% of exports were at affected firms, while the text on p. 3 says "the share of affected export value nearly doubles, to 84%" from 43% — 43→84 is slightly more than double. Minor, but please reconcile.

4. **The $900/worker duty figure** (Table 3) is computed as 2016 import values × tariff rates as of April 2019 (fn. 17), i.e., assuming no quantity adjustment and full pass-through. Given the paper's own emphasis that firms *did* adjust (redirecting trade, per Amiti et al.), this is an upper bound and should be labeled as such. More importantly: the wholesale figure of $5,049/worker vs. retail's $364/worker is a dramatic difference driven entirely by the import-to-employment ratio in wholesaling, and says little about economic incidence, since wholesalers pass duties downstream. A sentence of interpretation is needed.

5. **The intermediates share.** Section 2.1.1 reports intermediates = 56.8%, capital = 27.3%, consumption = 15.6%, summing to 99.7%. Please state the treatment of the residual and of dual-use codes.

6. **The "Other" sector** in Table 3 pools services and agriculture, but LBD excludes farms (fn. 13). Since agricultural exports were central to retaliation, the exclusion of farm employment materially limits the incidence analysis for the *export* side, and this limitation deserves more than a footnote.

---

## 7. Do the Results Support the Conclusions?

Partly. The direction and rough robustness of the estimates are consistent across the three count-based measures (Tables 10–12) and across regional exclusions (Table 16), which is reassuring. The timing pattern — effects concentrated in 2019Q2–Q3 — is consistent with cumulative tariff escalation and adjustment lags.

However, several features undercut the specific conclusions:

- **The cost-share results (Table 15) do not line up.** The cost measure — arguably the most direct measure of the input-cost mechanism — shows significance in 2019Q1 only, with *positive* (insignificant) coefficients in 2018Q1–Q2 and insignificant effects in 2019Q2–Q3, precisely when the count measures show the largest effects. The authors' explanation (p. 21) — that non-cost frictions matter — is plausible but is also exactly what one would say if the count measure were picking up something other than tariffs. A more probing treatment is warranted: e.g., interact ITE with the size of the tariff increase on the firm's imported HS4 products. If the effect is driven by tariffs, it should scale with tariff magnitude. This test is available in the data and would be highly persuasive.

- **The timing is not sharp.** Table 10 column (3) shows significant negative coefficients in 2018Q1 and 2018Q2 (−0.090, −0.108) — i.e., *before* most tariffs were in place — and an insignificant 2018Q3. Column (4), with tighter fixed effects, makes 2018Q1–Q3 insignificant but also makes 2018Q4 significant while 2019Q1 is not. The pattern is not monotone in cumulative tariff coverage. The authors should plot the estimated quarterly coefficients against the cumulative share of tariffed imports over time and discuss the fit.

- **The Europe result** (Table 16 col. 5): excluding Europe makes the coefficient 30% *less* negative (−0.073 vs. −0.111), which the authors interpret as import tariffs having "an outsize impact on U.S. exports to Europe" (p. 22). Note also that the retaliation elasticity jumps to −1.62 in that column. The interpretation given is plausible but a single-region sensitivity is thin ground; better to report the full set of region-specific ITE interactions in one specification.

- **Alternative explanations not ruled out:** (i) global manufacturing slowdown differentially hitting import-intensive/durable products (§5.1); (ii) dollar appreciation differentially affecting products with high import content (which, mechanically, should *cushion* such products — worth noting, as it works against the authors); (iii) policy *uncertainty* rather than realized tariffs, which the authors mention in passing but never distinguish; (iv) transshipment/re-export effects and tariff-engineering that mechanically move recorded exports.

---

## 8. Theoretical/Conceptual Framework

Appendix A is a useful aggregation exercise and I commend the authors for making the mapping from firm-level frictions to the estimating equation explicit. Comments:

1. As noted in §5.3, equation (12) makes clear that the estimated coefficient is δ̄ × B, not δ̄. The main text should carry this caveat and the AVE section should confront it directly.
2. The derivation assumes Ω_pc is fixed (extensive margin unchanged) and that N_pct ≈ N_p,2016. Both are assumptions the paper's own mechanism discussion contradicts. Please discuss the direction of bias.
3. φ_t (the time-varying share of affected firms relative to 2016) is absorbed into the quarter interactions, but this means ΓQt−0 conflates the *coverage* path with the *intensity* path. Since the coverage path is observable from the tariff timeline, it could in principle be imposed rather than estimated, which would be a tighter test.
4. The restriction δ_i ∈ [0,1] is described as "a testable assumption" (fn. 35) but is not tested. Some firms may have benefited from protection (the paper acknowledges this on p. 2). A specification allowing for heterogeneous signs — e.g., splitting products by whether the firm's *output* also received protection — would be valuable and would speak to the "import tariffs may have benefited some industries" point.

---

## 9. Presentation and Clarity

The paper is generally well written and the descriptive sections are a pleasure to read. Specific items:

1. **Typos/errors.** p. 1: "trade costs and demand within firms" — the phrase "and demand" appears twice, garbled. p. 1: "retaliatory export tariffs,underlines" — missing space. p. 12: "narrrow." p. 23: "disproportionaely." p. 12 footnote 22 attaches to the wrong sentence. p. 17, fn. 27: "We calculate (-0.04*0.10)=0.4 percent" — this equals 0.004, i.e., 0.4 percentage *points*; the arithmetic and units should be stated cleanly.
2. **Table 15**, column (3): the standard error for ∆ln(1+τ) is missing.
3. **Table 6** reports a dash for ∆ln(1+τ) with no explanation — presumably because there is no variation in 2017. State this.
4. **Table 13** should report standard errors or a delta-method CI for the AVEs; as it stands the reader cannot judge precision on the paper's headline quantitative claim.
5. **Notation.** "ITE_p × Q_t" in equation (8) and "Γ_{Qt−0}" are defined only in prose; a compact table mapping coefficients to interpretations would help. The subscript conventions for I (section) vs. i (HS2) in table notes are easy to misread — consider distinct symbols.
6. **Figure 1** would be much more informative with (a) confidence bands, (b) the number of observations in each panel, and (c) a comparison line for world ex-U.S. export growth. As drawn, four panels with hand-selected exclusions invite the reader to wonder about the exclusions not shown.
7. **Missing:** a table of the number of HS6 products, the distribution of ITE (histogram), and the share of products with ITE = 0 (the implicit control group). Without knowing the control group's size and composition, the "relative to products with no exposure" framing in the abstract is hard to evaluate.
8. The abstract states "84% of all exports" for firms "that eventually faced tariff increases on their imports" — this is the *broad* measure, while the headline 2 pp result uses the *baseline* measure. Mixing the broad incidence statistic with the baseline regression result risks overstating. Consider leading with 43% in the abstract.

---

## 10. Summary of Principal Requests

**Essential:**
1. Full pre-trend/event-study analysis with ITE interacted with pre-2018 periods; address the positive 2017 pre-period coefficient in Table 6 directly.
2. Control for, or condition on, world (ex-U.S.) export growth at the HS6 level to rule out the global-slowdown confound.
3. Placebo exposure measure using non-tariffed China imports (and/or same-source-country non-HS4 tariffed imports) to separate "tariff" from "China-linked."
4. Interact ITE with the *magnitude* of the input tariff increase; the effect should scale with the tariff.
5. Reconcile the AVE interpretation with Appendix A equation (12) (coefficient = δ̄ × B, not δ̄), and report AVEs under external trade elasticities.
6. Report correlations/collinearity diagnostics and formal tests for the Table 14 decomposition; soften or drop the "60%" counterfactual, or provide a CI.
7. Two-way clustering and a PPML-in-levels specification including zeros.
8. Reconcile the contradiction between Table 13 (broad measure → largest AVE) and Section 4.2.1 (narrow/baseline channel dominates).

**Valuable:**
9. Value-weighted ITE in an appendix.
10. Comparison of ITE with an IO-based input-cost exposure measure (cf. Flaaen–Pierce 2019).
11. Evidence on persistence of HS4 import participation (2014 vs. 2016 ITE correlation).
12. Distribution of ITE, within-section variation, and size of the ITE = 0 control group.
13. Region-specific ITE interactions in a single specification rather than sequential exclusions.
14. Temper causal language throughout; discuss dollar appreciation and policy uncertainty as alternatives.

---

## 11. Conclusion

This paper identifies an important and previously unquantified channel, brings the right data to bear on the descriptive side, and introduces a useful method for combining confidential micro moments with near-real-time public data. The incidence facts alone justify wide circulation. The regression evidence is suggestive and directionally robust, but the identification relies on cross-sectional exposure variation that is demonstrably correlated with pre-period export growth, the cost-based measure does not corroborate the count-based measures, and the headline quantitative claims (the AVE and the 60% counterfactual) rest on fragile foundations. With the additional tests requested above — particularly the world-trade control, the non-tariffed-China placebo, and the tariff-magnitude interaction — the paper could become a convincing and important contribution. Absent them, I would ask the authors to reframe the regression results as suggestive and to substantially soften the quantitative claims.

I look forward to seeing a revision.