# Referee Report

**Manuscript:** "Over-the-Counter Market Liquidity and Securities Lending" (Foley-Fisher, Gissler, and Verani; FEDS 2019-011, December 2018 draft)

---

## 1. Summary of the Paper

The paper asks whether securities lending markets causally affect liquidity in the corresponding OTC spot market. The setting is U.S. corporate bonds.

**Data.** The authors build a new bond-month panel for 2006–2010 by merging:
- regulatory TRACE (with dealer identifiers);
- Markit Securities Finance (MSF) lending data;
- Mergent FISD bond characteristics;
- NAIC Schedule D insurer holdings.

**Identifying shock.** AIG's life subsidiaries had a securities lending program of roughly $88 billion. It was wound down between late 2007 and December 2008, after borrowers ran on AIG because of losses in its RMBS-heavy cash-collateral reinvestment portfolio. Other insurers' programs, notably MetLife's, survived.

**Specification.** The main specification (eq. 1) is a continuous-treatment difference-in-differences:
- Treatment intensity is AIG's 2006 share of lending-insurer holdings of each bond (AIGFrac2006), interacted with year dummies.
- Controls are bond and month fixed effects, InsFrac2006 × month, and 32 bond characteristics interacted with time.

**Main findings.**
- After the shutdown, bonds with greater AIG exposure saw lower lending availability, less lending, lower rebate rates (more "specialness"), lower spot volume, and lower liquidity (negative realized spread).
- A one-standard-deviation increase in AIGFrac2006 lowers liquidity by about 2 bp in 2009 (Table 2).
- Event-study plots (Fig. 8) show no pre-trend in 2008Q1–Q3.
- AIG did not differentially sell bonds (Table 4).
- On mechanism (Section 5), interdealer trading rose (Table 9; Fig. 9), with more dealers each trading smaller shares. Price dispersion rose temporarily in interdealer trades and persistently in dealer-client trades (Fig. 10). The authors interpret this as dealers substituting interdealer search for securities borrowing, with the costs eventually passed to clients.

---

## 2. Overall Assessment

**Strengths.**
- The question is important and under-studied. Theory (e.g., Vayanos & Weill 2008; Duffie, Gârleanu & Pedersen 2002) predicts feedback from lending markets to spot liquidity, but credible causal evidence for OTC markets is scarce.
- The AIG episode is a natural and well-documented candidate shock.
- The data merge, particularly regulatory TRACE with MSF and Schedule D, is a genuine contribution.
- The paper is generally clearly written and the institutional discussion is helpful.

**Weaknesses.** In its current form I do not think the evidence establishes the paper's central causal claim: that the liquidity decline operates *through the securities lending channel*. Four problems drive this concern:
1. The treatment variable measures AIG *holdings*, not AIG *lending*. AIG's distress plausibly affected the liquidity of bonds it held through several non-lending channels: overhang/fire-sale anticipation, reduced trading by AIG as a client, and AIG's portfolio restructuring.
2. The pre-trend evidence is thin, and the "pre" period is partly treated.
3. The liquidity measure is defined only on bond-days with two-sided client trading. This creates a selection problem precisely because treated bonds' volume fell.
4. Several reported magnitudes are inconsistent with the paper's own summary statistics, and the economic significance is overstated.

The mechanism section is suggestive but not tightly linked to the lending channel. These concerns are addressable with the data the authors already have, and I list concrete suggestions below.

---

## 3. Major Comments

### 3.1 Holdings versus lending: separating the lending channel from other "AIG-holder" channels

The exclusion restriction requires that AIG's 2006 holdings share affects post-2008 liquidity *only* through reduced lending supply. Several alternative channels are not ruled out.

**(a) Overhang and anticipated fire sales.** In late 2008 the market widely expected AIG might have to liquidate assets. Dealers rationally widen spreads and reduce inventory in bonds with a large potential distressed seller, even if sales never materialize. Table 4 tests realized sales only, so it cannot rule this out. Note also that AIG's rescue terms and asset divestitures (sales of subsidiaries) were uncertain throughout 2009–2010, the period in which the effect is largest.

**(b) AIG as a trading counterparty.** Table 4, columns 3–4 indicate that AIG *reduced* both sales and purchases relative to other insurers over 2006–2010. A large holder that stops trading removes a natural counterparty. This can lower liquidity and volume in "its" bonds independently of lending. This channel predicts exactly the pattern in Table 2 column 6 (lower volume). The authors present the reduction as reassuring (p. 24), but it is a competing explanation.

**(c) Contemporaneous holdings matter on their own.** In Table 7, the contemporaneous holdings share AIGFrac_by enters the liquidity regression with a coefficient of about −0.11 (highly significant), conditional on the 2006-based interactions. This deserves discussion. It suggests that AIG holding a bond is associated with lower liquidity in a way that is not obviously tied to the lending shutdown.

**(d) Reinvestment portfolio corporates.** The authors note that less than 20 percent of collateral was reinvested in corporates (p. 5, 11). Even so, 20 percent of roughly $80 billion is up to about $16 billion of corporate bonds that had to be liquidated or transferred when collateral was returned. Do these bonds overlap with the treatment bonds? Are they in Schedule D, and are their sales captured in Table 4?

**Suggested tests using data the authors already have:**
- **Use the lending flag directly.** Schedule D flags whether each bond is on loan (p. 14). Construct AIG's 2006 *lent* share and AIG's *held-but-not-lent* share and enter both. The lending channel predicts the effect loads on the lent share. Overhang and counterparty channels predict both shares matter.
- **Run a placebo on non-lending AIG entities.** If AIG's P&C subsidiaries (or non-lending legal entities) held corporate bonds but did not participate in the life companies' lending program, their holdings should have no effect under the lending hypothesis.
- **Exploit heterogeneity in borrowing demand.** The lending channel should bite only for bonds that were actually borrowed pre-crisis (high pre-period utilization, low rebate, positive loan quantity). It should be weak or absent for bonds rarely borrowed. Holder-based channels do not make this prediction.
- **Estimate an IV/2SLS.** Instrument availability (or loan quantity) with AIGFrac2006 × Post. This yields an interpretable liquidity elasticity with respect to lending supply and forces an explicit statement of the exclusion restriction. Report first-stage F-statistics. Table 2 columns 3–4 are effectively first stages.

### 3.2 Construction of the treatment intensity

AIGFrac2006 is AIG's share of *lending-insurer* holdings, not of amount outstanding. Two bonds with the same AIGFrac can therefore experience very different lending-supply shocks:
- one where lending insurers hold 1 percent of the bond;
- one where they hold 70 percent.

InsFrac2006 × month controls for the level of insurer ownership but not for this interaction. The economically relevant shock is closer to AIG holdings (or lending) divided by amount outstanding, or divided by total pre-period availability in MSF. I recommend:
- reporting results with these alternative normalizations;
- showing heterogeneity by InsFrac terciles.

Relatedly, the text alternately describes the first difference as AIG's share of "industry holdings" (p. 5, 18) and of lending insurers' holdings. Please harmonize.

### 3.3 Pre-trends and timing

**(a) The pre-period is too short.** Equation (2) estimates quarterly interactions only from 2008Q1 onward. The 2006–2007 period is the pooled omitted category, so the reader sees only three pre-shock quarters. Please report a full event study from 2006Q1, with a single omitted reference quarter, for all outcomes. Report joint tests of pre-period coefficients.

**(b) The "pre" period is partly treated.** AIG's program shrank from $88.4 billion (September 2007) to $69 billion (August 2008) (p. 11). The Wall Street Journal report suggests deliberate shrinkage before September 2008. Figure 3a shows the availability gap opening gradually. The authors should:
- discuss how this affects the control period;
- consider dropping 2007Q4–2008Q3 or using an earlier reference period.

**(c) Base-year choice is not innocuous.** The authors say 2006 was "the earliest year available in our data sample" (p. 22). Yet p. 12 (fn. 31) states the sample "begins in 2005," while p. 13 says the final dataset covers 2006–2010. Please clarify. If 2005 data exist, they would greatly strengthen the pre-trend evidence.

### 3.4 Liquidity measure, sample selection, and composition

**(a) Selection on trading.** The realized spread requires both client buys and client sells in a bond-day. The estimation sample (150,451) is about half the full panel (279,404), and the drop is not explained. Treated bonds experienced lower volume (Table 2, column 6). The set of bond-months with a defined spread is therefore endogenous to treatment.

Please:
- document the extensive margin (probability a bond-month has a defined spread, or any trade) as an outcome;
- report results on a more balanced panel;
- use measures defined with one-sided trading, such as the imputed roundtrip cost (Feldhütter 2012), Roll, Amihud, or price dispersion relative to a benchmark.

**(b) Trade-size composition.** The mechanism (Section 5) emphasizes a shift toward smaller trades. Small trades mechanically carry higher realized spreads in corporate bonds. A volume-weighted daily spread may therefore rise purely from composition. Please estimate effects within trade-size buckets, or control for the trade-size distribution.

**(c) Units.** Please state the units of the spread explicitly (percent of par?). The 2 bp statement depends on this.

### 3.5 Magnitudes and internal consistency

Several numbers in the text do not match the tables.

**Economic significance (p. 20).**
- The 2 bp effect is compared with a "10 bp" trading cost to claim "at least 20 percent." Footnote 43 itself notes that the sample median realized spread is 26 bp, and Table 1 reports a mean of 41 bp.
- Against the paper's own data, the effect is roughly 5–9 percent.
- The "at least" framing is unwarranted, and the headline economic significance should be restated.

**Interdealer share.**
- The text (p. 6, 26) says the interdealer share "is on average 10 percent," but Table 1 reports a mean of 0.27.
- With the 90–10 difference of 0.30 and the 2009 coefficient of 0.052, the change is about 1.6 pp. That is roughly 6 percent of the mean, not 10 percent.

**Number of dealers.** The "4 percent" increase in the number of dealers (p. 26) relies on column 2 of Table 9, where the 2008 and 2009 coefficients are insignificant.

**Table 1 anomalies.**
- For liquidity, Min (0.9) > Max (−2.89), and P25 > P75. The columns appear mis-ordered or mis-signed.
- Initial maturity has a negative minimum (−7.67).
- Initial maturity has identical quartiles to residual maturity (2.67/5.17/8.5).
- The text states median initial maturity is 9 years and median residual maturity 5 years (p. 13), inconsistent with the table.
- The lending fee referenced in the text is not in the table.

**R² jump in Table 2.** R² rises from 0.283 (column 1) to 0.510 (column 2) merely from adding InsFrac2006 × month. That is about 55 regressors in a sample of 150,451 with bond fixed effects already included. This is implausible unless something else differs between the columns; the same pattern appears in Tables 6, 7, and 10. Please verify. Also, the Table 2 note says "all tests include InsFrac2006 × Month FE," contradicting column 1.

**Sample sizes.** Observation counts change across robustness tables, for example 177,778 in Table 5 versus 150,451 in Table 2. Please explain how the sample is defined in each case, e.g., whether bonds issued in 2007 enter.

### 3.6 Inference

**(a) Issuer-level correlation.** Insurers buy bonds by issuer. AIG's exposures are likely concentrated by issuer and industry, and Figure 4 shows a large share in banks/trusts and industrials. Shocks during 2008–2010 were strongly issuer- and sector-specific. I recommend:
- clustering at the issuer level (and issuer × month, or two-way issuer and month);
- most importantly, adding **issuer × month fixed effects**, identifying off variation in AIG exposure across bonds of the same issuer at the same time.

This single specification would substantially strengthen the paper.

**(b) Table 4 has one treated unit.** The specification has a single treated unit (AIG) among about 60 groups, with heteroskedasticity-robust standard errors. Inference with one treated cluster is unreliable. Randomization/permutation inference, assigning "treatment" to each other group in turn, would be more credible. Further issues:
- Sales are in par levels, so AIG's size matters. Scaling by group holdings would be more informative.
- Footnote 46's reasoning ("extreme data points were working against us") is not a valid argument and should be removed or replaced with a proper analysis.

**(c) Balance tests.** Figures 4–5 are visual comparisons of portfolio shares. Please add a formal balance table, with normalized differences, of 2006 bond characteristics and pre-period liquidity levels and trends across AIGFrac terciles.

### 3.7 Persistence of the effect and the interpretation of "general equilibrium"

**(a) Why does the effect persist?** The effect persists through 2010, and availability remains depressed (Table 2, columns 3–4). Why did other lenders, agent lenders, or MetLife (which became the largest corporate bond lender, p. 4) not fill the gap? Persistent non-replacement is somewhat surprising under a pure lending-supply story and more consistent with a holder-based or AIG-specific explanation (§3.1). The authors should:
- discuss this;
- show whether non-AIG insurers' availability in treated bonds rose.

**(b) The DiD does not identify GE effects.** The conclusion claims the estimate "includes the general equilibrium effects of substitution" (p. 29). A DiD identifies a *relative* effect. If dealers or other lenders reallocated toward treated bonds, or if the shock affected all bonds through dealer balance sheets, control bonds are contaminated (SUTVA violation). The relative estimate then neither equals nor bounds the aggregate effect. Please temper this claim and discuss the likely direction of bias.

**(c) External validity.** The authors acknowledge amplification during the crisis. Given that the strongest effects are in 2009, in a period of extreme dealer balance sheet stress, the "normal times" interpretation in Section 5 and the Conclusion should be stated more cautiously.

### 3.8 Mechanism (Section 5)

The narrative—dealers substitute interdealer search for borrowing, with costs passed to clients—is plausible, but the evidence is only loosely linked to it.

**(a) Distinguishing predictions.** The interdealer share and dealer count would also rise if:
- dealers reduced inventory in risky "AIG-overhang" bonds and intermediated more on an agency/riskless-principal basis; or
- AIG's own reduced trading changed the client mix.

Tests that would sharpen the interpretation:
- Do effects concentrate in **client buys** (where a dealer short/borrow is needed) rather than client sells? The lending channel is asymmetric: dealers borrow to fill client buy orders.
- Do they concentrate in bonds with high pre-period utilization?
- Can dealer inventory changes (from regulatory TRACE) show reduced short positions in treated bonds?

**(b) Inconsistencies in Section 5.**
- The paragraph on Figure 9 (p. 27) concludes about a "hump-shaped response in price dispersion," which is the subject of Figure 10.
- Figure 9b is labeled "Number of trades" with the caption describing "log number of trades," while the text describes "number of dealers."
- The Figure 9 caption mentions dealer-bond and dealer-quarter fixed effects, but eq. (5) has dealer fixed effects, and Table 9 lists dealer × bond and dealer × month.
- The text describes "smaller trades among a greater number of dealers," but Table 9 column 4 shows dealers' interdealer *share* rising. Average trade size is never directly estimated as an outcome; please do so.

**(c) Price dispersion measure.** The daily high-minus-low range mechanically increases with the number of trades, and the number of trades rises with treatment. Please normalize, e.g., by the number of trades, or use dispersion around a benchmark price (an interquartile range or a volume-weighted deviation).

**(d) Section 5.3 is correlational.** Table 8 is purely correlational and would fit better as descriptive validation.

### 3.9 Robustness design choices

- **Table 3 conditions on a post-treatment outcome.** It restricts to bonds insurers "continued to hold at the end of 2010." This can induce bias. Please justify it or replace it with a sample defined on pre-period characteristics.
- **Imputing zeros for unmatched bonds.** Assigning zero availability and lending to unmatched TRACE–MSF observations (p. 13–14) should be checked by dropping unmatched bonds.
- **Specify the 32 controls.** Please list them in an appendix, along with the definition of "time" (month or year) in the interactions. Some, such as time-varying ratings, may themselves respond to the crisis.

---

## 4. Minor Comments

1. **Equation (1) notation.** Writing "ζ InsFrac2006_b × Month_t" suggests a single coefficient on a linear trend, whereas the tables indicate InsFrac × month fixed effects. Use ζ_t.
2. **Footnote 6 and Figure 3.** The 40 percent threshold is said to be "not crucial." Please show it.
3. **Figure 3 versus Figure 11 colors.** In Figure 3, blue denotes non-AIG insurer bonds. The Appendix A.3 text says blue denotes AIG-dominated bonds. Harmonize.
4. **Figure 3, footnote 7.** The specification with bond fixed effects, a common time fixed effect α²_t, and quarterly dummies is collinear as written. Clarify what is actually estimated.
5. **Table 3 column numbering.** The note refers to columns 3–6, but the table has five columns. The same issue appears in Tables 11–14.
6. **Table 13 note.** The note refers to "InsFrac2007_by."
7. **Typos and wording.**
   - "the impact of the effect of insurance companies lending programs" (p. 3, 15)
   - "progam" (p. 27)
   - "Bear-Sterns"
   - "Financial Regulatory Authority" should be FINRA, the Financial Industry Regulatory Authority
8. **Rebate rates.** These are heavily influenced by the 2008–09 collapse in short rates. Month fixed effects absorb the level, but showing lending fees (mentioned on p. 14) as an alternative specialness measure would help.
9. **"First evidence" claim.** Given the concerns in §3.1, the claim that OTC liquidity is "vulnerable to run risks arising in the securities lending market" (p. 6) should be softened until the lending channel is isolated.
10. **Figure 7 narrative.** The claim that "both MetLife and AIG tend to lend bonds in which they individually hold a relatively larger fraction" is not easily read off the figure. Consider a binned scatter or a simple regression.
11. **Literature.** The paper would benefit from engaging more with work on dealer capital commitment and inventory constraints in corporate bonds. These offer the main competing explanation for the observed shift toward agency-style, interdealer-intensive intermediation after 2008.

---

## 5. Recommendation

The paper tackles a valuable question with an attractive setting and novel data. However, the central inference—that the shutdown of AIG's *lending* program caused the decline in liquidity of AIG-held bonds—is not yet separated from other channels through which AIG's distress could affect "its" bonds. In addition, several measurement, inference, and internal-consistency issues need resolution.

I recommend a **major revision**. The most important additions are:
- decomposing treatment into AIG-lent versus AIG-held-not-lent bonds, plus a non-lending AIG-entity placebo;
- heterogeneity by pre-period borrowing demand and by client-buy versus client-sell trades;
- issuer × month fixed effects and issuer-level clustering;
- a full event study from 2006 (or 2005);
- addressing selection in the spread measure;
- correcting the summary statistics and economic magnitudes.

If these tests support the lending channel, the paper would make a clear and useful contribution.