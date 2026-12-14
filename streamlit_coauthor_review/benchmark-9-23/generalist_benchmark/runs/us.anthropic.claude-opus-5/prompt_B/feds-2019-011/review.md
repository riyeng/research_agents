# Referee Report

**Manuscript:** "Over-the-Counter Market Liquidity and Securities Lending"
**Authors:** Foley-Fisher, Gissler, and Verani (FEDS 2019-011)

---

## 1. Summary of the paper

The paper asks whether the ability of dealers to borrow securities in the securities lending market affects liquidity in the corresponding OTC spot market. The setting is the U.S. corporate bond market, where life insurers are the dominant lenders of bonds, and the identifying event is the collapse and forced wind-down of AIG's securities lending program in the second half of 2008 — a shock the authors argue was driven by losses on AIG's cash-collateral reinvestment portfolio (mostly non-agency RMBS) rather than by anything happening in the corporate bond spot market.

The empirical design is a difference-in-differences: the cross-sectional "treatment intensity" is the share of a bond's insurer-lender holdings accounted for by AIG as of year-end 2006 (`AIGFrac2006`), and the time dimension is pre/post the 2008 shutdown. The key control is the share of the bond's outstanding amount held by all lending insurers, also interacted with time, so that the comparison is *within* insurer-held bonds. The data combine regulatory (dealer-identified) TRACE, Markit Securities Finance loan- and availability-level data, NAIC Schedule D holdings and on-loan flags, and Mergent FISD characteristics: 279,404 bond-months on 17,994 bonds, 2006–2010.

Main findings: (i) a one-s.d. (15 pp) increase in `AIGFrac2006` is associated with a ~2 bp widening of the realized bid-ask spread in 2009–2010 (Table 2, cols. 1–2); (ii) availability, lending volume, and the rebate rate all fall for AIG-heavy bonds, consistent with a supply shock (Table 2, cols. 3–5); (iii) pre-trends are flat through 2008Q3 (Figure 8); (iv) AIG did not disproportionately sell or buy corporate bonds after August 2008 (Table 4); (v) post-shock, AIG-heavy bonds show a higher interdealer share of volume, more dealers, and smaller per-dealer trades (Table 9, Figure 9), with price dispersion rising temporarily in dealer-dealer trades but persistently in dealer-client trades (Figure 10).

---

## 2. Assessment of the contribution

**Importance and originality.** The question is genuinely important and, to my knowledge, has not been credibly answered. The theoretical OTC literature (Duffie–Gârleanu–Pedersen 2002, Vayanos–Weill 2008, Sambalaibat 2017) posits a feedback between the lending/repo market and the spot market, but direct causal evidence is essentially absent for corporate bonds; the existing empirical work on bond lending (Asquith et al. 2013; Nashikkar–Pedersen 2007) is descriptive and focuses on fees/specialness. Related evidence on lending supply and price efficiency exists for equities (Saffi–Sigurdsson 2011; Kolasinski–Reed–Ringgenberg 2013) but concerns exchange-traded markets and price efficiency rather than OTC trading costs. The paper therefore fills a real gap, and the AIG episode is a well-chosen, plausibly exogenous shock.

**Data contribution.** This is a genuine strength. The combination of *dealer-identified* TRACE with bond-level MSF availability/loan data and bond-level insurer holdings is, as far as I know, new, and the dealer identifiers enable the Section 5 mechanism analysis that would otherwise be impossible.

**Overall recommendation.** The paper is publishable in a good finance/banking field journal (e.g., *JFI*, *JBF*, *Review of Finance* with revisions; *JFE*/*RFS* would require substantially more work on the points in §4 below). The central weaknesses are (a) the treatment variable measures *holdings*, not lending exposure, so the "securities lending channel" interpretation is not sharply separated from a pure "AIG distress/holdings" channel; (b) the parallel-trends window is short and the post period overlaps with the most turbulent months of the crisis; (c) the economic-magnitude calculation rests on a weak benchmark; and (d) the interdealer-market narrative in Section 5 is presented more confidently than the evidence supports. Presentation also needs work (see §8).

---

## 3. Conceptual/theoretical argument

The conceptual framing (Figure 1 and Section 1.1) is clear and intuitive: borrowing is one of three ways a dealer can fill a client buy order, alongside inventory and interdealer search, so a contraction in lending supply should raise intermediation costs. This is sensible and consistent with the search literature cited.

Two conceptual points deserve more attention:

1. **The sign of the equilibrium prediction is not unambiguous.** Section 5 argues that lending frictions are *lower* than spot-market frictions ("dealers are willing to borrow corporate bonds … suggesting that the severity of frictions in the securities lending market is lower than that of the spot market," p. 25). This is a revealed-preference argument that does not quite work: dealers use all three channels simultaneously, and the marginal cost of each depends on the bond and the order. A short model — even a two-page reduced-form one in which the dealer chooses between inventory, interdealer search, and borrowing, with the bid-ask spread as the envelope of costs — would discipline both the sign and the mechanism predictions (interdealer share up, trade size down, chain length up) and make the Section 5 results a *test* rather than a description.

2. **Which margin of liquidity?** Realized spread is a *revenue* measure for the dealer, not a pure cost measure; it embeds inventory-risk compensation, adverse selection, and bargaining power. If the mechanism is a higher cost of sourcing bonds, the effect should also appear in imputed round-trip costs and in measures like Bao–Pan–Wang gamma or Feldhütter's imputed round-trip cost. Reporting at least one alternative liquidity measure (e.g., Roll, imputed round-trip cost, price impact) would materially strengthen the paper, since the 2-bp effect is small relative to the cross-sectional and time-series variation in the dependent variable (s.d. 0.61 pp, Table 1).

---

## 4. Identification

### 4.1 The treatment variable measures holdings, not lending

This is my central concern. `AIGFrac2006` is AIG's share of *holdings* by lending insurers, not AIG's share of *bonds actually made available or on loan*. The paper's own data contain the Schedule D on-loan flag and MSF loan-level data, so it should be possible to construct a treatment variable based on AIG's share of a bond that was actually *on loan* (or available) in 2006–07. Without this, the design cannot distinguish:

- (H1, the paper's claim) loss of AIG's *lending supply* raised dealers' sourcing costs; from
- (H2) AIG's distress affected liquidity of bonds it *held* for other reasons — e.g., markets anticipated fire sales, AIG stopped providing two-sided quotes/participating in trades, AIG's bonds were concentrated in issuers or sectors correlated with its own exposures, or the AIG-heavy bonds were simply the ones AIG had bought at issuance and were therefore more "buried" in buy-and-hold portfolios generally.

Table 4 (no differential sales/purchases) is a useful and well-executed partial response to the fire-sale version of H2, but it does not address the others. Two concrete suggestions:

- **Horse-race the treatment variables.** Include `AIGFrac2006` (holdings) *and* AIG's share of the bond on loan in 2006 (or availability) simultaneously, each interacted with year dummies. If the lending channel is operative, the on-loan measure should absorb the effect. Figure 7 shows AIG and MetLife lend bonds in which they hold larger fractions, so the two variables are correlated, but not perfectly — there should be usable variation.
- **Placebo on non-lent AIG bonds.** Restrict to bonds AIG held but *never* flagged as on loan or available, and re-estimate. Under H1 the coefficient should be near zero; under H2 it should be similar to the baseline. This would be a very informative test and the data appear to support it.

### 4.2 Selection of AIG's holdings

Figures 4 and 5 compare AIG's holdings to other lending life insurers on rating, maturity, sector, and liquidity quartile at end-2006, and the distributions look broadly similar. This is helpful but the comparison is (i) only at the aggregate portfolio level rather than the bond level, and (ii) not a balance test on the actual estimating sample. Please report a proper balance table at the bond level: regress (or tabulate means of) `AIGFrac2006` against pre-period bond characteristics — rating, issue size, age, maturity, issuer sector, pre-period liquidity level *and trend*, pre-period availability and on-loan share, turnover, number of dealers. Also report whether issuer identity matters: how concentrated is `AIGFrac2006` across issuers? If AIG's high-share bonds cluster in financial-sector issuers (plausible, and Figure 4 shows meaningful "Banks & Trusts" and "Insurance Companies" shares), then 2008–09 liquidity effects could be driven by issuer-level credit shocks. **Issuer × time fixed effects** would go a long way here and should be feasible given the panel size; at minimum, industry × rating × time effects.

### 4.3 Pre-trends and the timing of the shock

Figure 8a is reassuring as far as it goes, but the window is short: the quarterly specification in equation (2) starts the event dummies in 2008Q1, so effectively only 2006–2007 serves as the pre-period, and the figure's quarterly dummies begin in 2008Q1 rather than, say, 2006Q1. Please extend the event-study window backwards through the whole pre-period (2006Q1 onward) with an explicitly omitted base quarter, and state which quarter is the reference. Also please report a formal joint test that the pre-period coefficients are zero, and a test of a linear pre-trend, rather than relying on visual inspection of overlapping confidence intervals.

A related timing concern: the shutdown coincides almost exactly with the Lehman failure, the peak of dealer balance-sheet stress, and the AIG rescue itself. Month fixed effects absorb *common* shocks, but not *interactions* between the crisis and bond characteristics that also correlate with `AIGFrac2006`. The 32 bond characteristics × time fixed effects help, but funding-liquidity interactions of the Brunnermeier–Pedersen type that the authors themselves raise on p. 15 are precisely of this form. One useful check: does the effect survive when the dealer-inventory/funding-stress channel is controlled for more directly, e.g., by interacting time dummies with the bond's pre-crisis *dealer* composition (share of volume intermediated by Lehman, Bear, Merrill)? Bonds heavily intermediated by distressed dealers lost liquidity for reasons documented by Dick-Nielsen–Feldhütter–Lando (2012), and it is not obvious that this is uncorrelated with AIG's holdings.

### 4.4 The three stated identifying assumptions

The paper states three assumptions (pp. 5–6). Assumption 1 (AIG did not reinvest collateral mostly in corporate bonds) is verified from filings — good, though note that "less than 20 percent" of an $88bn pool is still ~$17bn of corporate bonds, which is not trivially small; the authors should discuss whether liquidation of *that* portfolio could itself have affected corporate bond liquidity, and whether the identity of those bonds is observable (Schedule D should reveal them). Assumption 2 (reverse causality) is supported by timing and narrative and is convincing. Assumption 3 ("differ only along observable dimensions") is a strong statement; the paper's own strategy relies on fixed effects to handle time-invariant unobservables, so the assumption really needed is *parallel trends conditional on controls*, not "no unobserved differences." I would rewrite this passage more carefully.

### 4.5 Inference

Two-way clustering by bond and month with ~55 month clusters and >3,000 bond clusters is reasonable; the footnote 42 statement that results survive one-way clustering and robust SEs is welcome (please report at least one such variant in the appendix rather than "available on request"). However, with a *single* treated lender, the effective number of treatment clusters is one. The treatment intensity is continuous across bonds, which mitigates this, but the source of the shock is one firm's decisions, and any AIG-specific, bond-level correlated shock is indistinguishable from the treatment. I would (a) acknowledge this explicitly, and (b) consider a randomization/permutation inference exercise: re-assign the "treated lender" label to each of the other large lending insurers in turn (MetLife, Hartford, etc.), estimate the placebo DiD, and locate the AIG estimate in the resulting distribution. This is straightforward with the existing data and would be persuasive.

---

## 5. Data and measurement

Strengths: comprehensive and well-matched; standard TRACE cleaning with the advantage of dealer IDs for duplicate removal (footnote 32); careful treatment of reissuance and rating-change dating (Ellul–Jotikasthira–Lundblad 2011).

Concerns and requests:

1. **NAIC holdings are annual (year-end) snapshots.** The treatment variable is therefore measured at a very different frequency than the outcome. This is acknowledged implicitly but should be discussed: year-end "window-dressing" in securities lending programs is well documented, and the on-loan flag at 12/31 may be unrepresentative. Does MSF allow construction of a continuous, bond-level measure of AIG's lending (via lender identity)? If MSF is lender-anonymized, say so explicitly, since readers will wonder why the authors do not simply use AIG's own loans.

2. **Zero imputation.** "We assume that the available and loan amounts are zero" for non-matched bond-months (p. 13–14). Given that MSF covers >90% of bond-months, this is probably minor, but please report robustness to dropping non-matches.

3. **Sample attrition.** Table 1 reports 279,404 bond-months, but Table 2 has 150,451 observations and Table 5 has 177,778. The paper never explains the drop. Is it the requirement of both buy and sell client trades on the same day to compute realized spread, plus non-missing controls? Please add a sample-construction table showing how the sample falls from 279,404 to the regression samples, and discuss whether this selection is related to treatment (it plausibly is: bonds with two-sided client trades are the more liquid ones). Selection on the availability of the liquidity measure is a real threat, since a *liquidity* shock may reduce the probability of observing two-sided trades — creating attrition bias in the direction of *understating* effects, but also possibly in the opposite direction.

4. **Winsorizing.** All variables winsorized at 1%. Fine, but the liquidity variable's minimum of −2.89 pp suggests a very fat tail; report results with alternative trims.

5. **Table 1 oddities.** The percentile columns for liquidity are printed in the wrong order (P25 = −0.08, P50 = −0.26, P75 = −0.56), i.e., decreasing. Also the "Initial maturity" minimum is −7.67 years, which is impossible. Please fix.

6. **Rebate rate.** Median 0.95 with mean 2.12 and range [−15.5, 18] percentage points. Since the rebate is paid *to the borrower out of reinvestment income*, its level is dominated by the level of short rates, which fell precipitously in late 2008. Month fixed effects absorb the common component, but the interpretation of the rebate coefficients in Table 2 col. 5 as evidence of "specialness" requires the *spread* to a benchmark (e.g., Fed funds or OIS), not the level. Please construct a rebate spread. As written, the specialness claim ("even as those bonds became more special," p. 20) is not established: a falling rebate could reflect either specialness or a mechanical rate effect interacted with portfolio composition.

---

## 6. Do the results support the conclusions?

Broadly yes for the core claim, with caveats.

**Magnitudes.** The paper claims a 2-bp effect and then says trading costs "are in the order of 10 basis points for smaller traders," concluding costs rose "by at least 20 percent" (p. 20, footnote 43). This benchmark is problematic: (i) the cited sources (Hong–Warga 2000; Schultz 2001) predate TRACE and post-TRACE cost declines, which the authors acknowledge; (ii) it is internally inconsistent with the paper's own Table 1, where the *median* realized spread is 26 bp — so 2 bp is ~8%, not 20%+; and (iii) "at least 20 percent" does not follow from dividing 2 by 10 under any reading. Please recompute the economic magnitude relative to the paper's own sample distribution and to an accepted modern benchmark, and drop the "at least."

**Interpretation of the 2008 coefficient.** The text attributes the smaller 2008 coefficient to annual averaging (p. 20). That is plausible, but Figure 8a shows the effect only becoming negative from 2008Q4, i.e., the pre-2008Q4 quarters are essentially zero. The annual-dummy specification therefore mixes a null and a large effect; the quarterly specification should be the headline, not the robustness check.

**Persistence.** The 2010 coefficient is smaller than 2009 in Table 2 but the text emphasizes "long-term" decline and challenges the Adrian et al. (2017) survey conclusion (p. 7). The evidence for persistence is at most through 2010, i.e., ~2 years, and the sample ends in 2010. I would soften "long-term" to "persisted for at least two years." Extending the sample to 2012–2013 (data permitting) would make this claim much stronger and would also help separate the crisis from the post-crisis regime.

**Section 5 (mechanism).** The authors are commendably careful to describe these as "only suggestive of causality" (p. 25). But the narrative in the abstract and conclusion is stated more strongly: "an important mechanism behind the decrease in corporate bond liquidity was a shift towards relatively small trades among a greater number of dealers." There are two problems. First, Table 9 uses the same DiD, so the interdealer results are causal in the same sense as the main results; the issue is not causality but *mediation* — the paper does not establish that the interdealer shift *accounts for* the liquidity decline. Table 8 provides only conditional correlations, which cannot do this. If the authors want a mediation claim, they should either present a formal decomposition or reframe the section as "the associated changes in trading patterns." Second, the Table 9 magnitudes are described inconsistently: the text says the interdealer volume ratio rose "by 1 percentage point" using a 30-pp (p90–p10) treatment difference, while Table 9's 2009 coefficient of 0.052 times 0.30 gives 1.6 pp; and Table 1 reports the mean of `volDD/vol` as 0.27, not "on average 10 percent across all bonds" as claimed on p. 5 and p. 26. Please reconcile these numbers — they appear to refer to different variables.

Also, Figure 9's caption and the text on p. 27 mention a "hump-shaped response in price dispersion" in a paragraph summarizing *trading* results; this looks like a drafting error.

---

## 7. Robustness, alternative explanations, external validity

**Done well:** timing of the treatment variable (2006 vs. 2007 vs. annual: Tables 5–7); restricting to bonds still insurer-held at end-2010 (Table 3); AIG sales/purchases placebo (Table 4); time-varying insurer share (Online Appendix Tables 10–11).

**Missing or under-explored:**

1. **The placebo-lender / permutation test** (§4.5) — the single most valuable addition.
2. **Non-lent-AIG-bond placebo** (§4.1).
3. **Alternative liquidity measures** (§3).
4. **Issuer × time fixed effects** (§4.2).
5. **Alternative substitutes for AIG's lending.** Did *other* lenders' availability in AIG-heavy bonds increase? If other insurers or agent lenders stepped in for these specific bonds, the estimated effect is a lower bound; if not, the "substitution" story should note it. Figure 3a suggests AIG-heavy bonds' availability fell relative to others, but the level of *non-AIG* availability in those bonds is the relevant object.
6. **Heterogeneity.** The theory predicts larger effects where alternatives are worse: small issues, low-rated bonds, older bonds, bonds with few active dealers, bonds with high pre-period specialness. Testing these would substantially raise confidence in the mechanism and is entirely feasible. It would also allay the concern that the effect is a generic AIG-distress artifact.
7. **Volume result.** The volume coefficients are marginal (Table 2 col. 6, −0.002 with s.e. 0.0008) and vanish in several robustness tables (e.g., Table 6 col. 6, Table 12). The text should not lean on these.
8. **External validity.** The shock is one firm in one crisis. AIG's lending program was unusually large and its collapse unusually abrupt. The paper should be explicit that the estimate is a local, crisis-period treatment effect and discuss whether it generalizes to, e.g., post-Dodd-Frank lending contractions or to Treasury/agency markets where lending frictions differ.

---

## 8. Clarity, organization, presentation

The paper is generally well written and the institutional sections (1.2, 1.3) are informative and useful. Several presentational issues:

- **Figures 2, 3, 7, 8, 9, 10, 11 appear to be missing panel content** in the version supplied (only captions and axis labels reproduce). I cannot evaluate the visual evidence, which is central to §4.3 and §5. This limits my ability to assess the parallel-trends claim beyond what is stated in text.
- **Redundancy.** The identification logic is stated three times (Introduction pp. 4–6, §3 pp. 15–17, §3.2). The MetLife narrative (§3.1, footnotes 35–37) is interesting but long; consider compressing and moving detail to an appendix.
- **Table 2** would be clearer with the treatment variable's standard deviation and implied economic magnitudes reported in a footer row, and with the number of bonds (not just bond-months).
- **Equation (1)**: `InsFrac2006_b × Month_t` — clarify that `Month_t` denotes the full set of month dummies (it reads as a linear time trend).
- **Section 5.3 / Table 8** are hard to interpret and arguably dispensable; conditional correlations with endogenous regressors on both sides add little.
- Table headings in Tables 3, 5, 11–14 refer to "columns 1 and 2" and "columns 3 and 4" when only five columns exist and the mapping is shifted by one. Please correct.
- Footnote 7's regression is a bond+time-fixed-effects specification with quarter dummies; with month fixed effects also included, the quarter dummies are collinear. Please clarify what is actually estimated in Figure 3.
- Typos: "the impact of the effect of insurance companies lending programs" (p. 3, repeated p. 15); "investors withdrawal" (p. 23); "progam" (p. 26); "others dealers" (p. 26).

---

## 9. Summary of principal requests

**Essential:**
1. Distinguish the lending channel from the holdings channel: horse-race holdings-based and lending-based treatment variables, and run the never-lent-AIG-bonds placebo (§4.1).
2. Permutation/placebo inference over alternative "treated" insurers (§4.5).
3. Full pre-period event study from 2006Q1 with a stated base quarter and formal pre-trend tests (§4.3).
4. Bond-level balance table on pre-period characteristics *including pre-period liquidity trends and lending activity*; add issuer × time (or industry × rating × time) fixed effects (§4.2).
5. Explain and document sample attrition from 279,404 to ~150,000 observations and assess selection on the availability of the realized spread (§5.3).
6. Fix the economic-magnitude calculation and reconcile the inconsistent interdealer magnitudes (§6).
7. Convert the rebate rate to a spread over a short-rate benchmark before interpreting it as specialness (§5.6).

**Desirable:**
8. At least one alternative liquidity measure.
9. Heterogeneity tests aligned with the theoretical mechanism.
10. Extend the sample beyond 2010 to support persistence claims.
11. A short model formalizing the dealer's channel choice, so that Section 5 becomes a test rather than a description.
12. Reframe Section 5 as documenting associated changes in trading patterns rather than as establishing the mechanism, unless a mediation analysis is provided.

Despite the substantial list above, I want to be clear that I regard the underlying question as important, the data assembly as a genuine contribution, and the AIG shock as a well-motivated research design. With the identification concerns in §4.1–4.3 addressed, this could be an influential paper on the interaction between securities financing markets and OTC market quality.