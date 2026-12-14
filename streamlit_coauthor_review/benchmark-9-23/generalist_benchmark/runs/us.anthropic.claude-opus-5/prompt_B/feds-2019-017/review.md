# Referee Report

**Manuscript:** "Introducing the Distributional Financial Accounts of the United States"
**Authors:** Batty, Bricker, Briggs, Holmquist, McIntosh, Moore, Nielsen, Reber, Shatto, Sommer, Sweeney, and Volz
**FEDS Working Paper 2019-017**

---

## 1. Summary of the Paper

This paper documents the construction of, and presents a first look at, the Distributional Financial Accounts (DFAs): a new Federal Reserve Board statistical product providing quarterly estimates of the distribution of U.S. household wealth from 1989:Q3 to the present. The DFAs join two existing Board products: (i) the aggregate household balance sheet in the Financial Accounts of the United States (specifically the newer Table B.101.h, which excludes nonprofits), and (ii) the triennial Survey of Consumer Finances (SCF), which measures household-level balance sheets with an oversample of wealthy families.

The construction proceeds in three steps (p. 2): (1) a line-by-line conceptual reconciliation of the 19 B.101.h balance-sheet items with SCF-based measures, including imputation of items the SCF does not collect (DB pension entitlements, annuity reserves, life insurance reserves, "miscellaneous assets"); (2) temporal disaggregation of the reconciled, triennial SCF wealth-group aggregates to quarterly frequency using the Chow–Lin (1971) method with Financial Accounts and macro indicator series; and (3) rescaling so that wealth-group shares of the reconciled SCF are applied to the B.101.h aggregates, guaranteeing additivity to the published national-accounts totals (Appendix C).

Main descriptive findings: the top 10% wealth share rose from roughly 60% in 1989 to 70% in 2018, with the top 1% share rising from about 23% to nearly 32% (Section 4.1, Figure 2); the increase came largely at the expense of the 50th–90th percentiles; corporate and noncorporate business equity are the most concentrated and the principal drivers of the trend (Figure 5). Relative to the World Inequality Database (WID), the DFAs show a lower level of concentration (top 1% share of ~31% vs. ~37% in 2014) but a similar upward trend (Figure 6). At quarterly frequency, the top 1% share is procyclical while the 90–99th share is countercyclical (Figure 8). A pseudo-real-time exercise (Figure 10) suggests the interpolation/forecast machinery would have performed reasonably well through the Great Recession. Section 5 reports sensitivity to alternative reconciliation choices and SCF sampling variability.

---

## 2. Overall Assessment

This is a valuable and carefully executed data-documentation paper. As a statistical-agency product description it is close to exemplary: the line-by-line reconciliation in Section 2 is more transparent and more complete than anything previously available for the SCF–Financial Accounts comparison, the authors are candid about where the match is poor, and the sensitivity analysis in Section 5 is directly targeted at the choices that matter most. The DFAs have since become (as the record shows) a widely used statistical series, and the paper provides the documentation that makes such use responsible.

That said, evaluated as a *research* paper rather than as documentation, the manuscript has real weaknesses. The central one is that the paper's headline methodological claim — that the DFAs constitute a "comprehensive integration" of micro and macro data that "reduces the need for strong assumptions" (p. 2) — is only partly supported. The construction rests on a strong and largely untested assumption (proportional scaling of wealth-group shares within each balance-sheet line), a second strong assumption for imputed categories (DB pensions, annuities, insurance reserves, miscellaneous assets — together roughly 27% of B.101.h assets), and a temporal-disaggregation step whose statistical properties are essentially unvalidated given only 10 SCF waves. The paper acknowledges each of these but does not, in my view, confront them with sufficient rigor. In several places (detailed below) the sensitivity analyses do not test what the authors claim they test.

My recommendation for a general-interest economics journal would be **major revision**; as a Board working paper / documentation piece intended to accompany a data release, it is largely publishable as is, but the specific issues in Sections 4–6 below should be addressed because they affect how users will interpret the data.

---

## 3. Importance and Originality of the Research Question

**Strengths.** The motivation (pp. 1–2) is well grounded. The three claimed advantages — comprehensiveness of the wealth concept, quarterly frequency, and timeliness — are genuine and non-trivial. Neither the SCF (triennial, ~1-year lag), the capitalization-based estimates (annual, multi-year lag), nor the PSID/SIPP provide a quarterly, near-real-time, national-accounts-consistent wealth distribution. The IAG/G-20 and BEA efforts cited in footnote 1 establish that there is institutional demand for exactly this product.

**Limitations.** The paper is a data-construction paper, and the substantive economic findings in Section 4 are, by the authors' own framing, illustrative rather than novel. The trends replicate known results; the cyclicality finding (Section 4.2) is the one genuinely new empirical contribution but is presented only descriptively (Figure 8 shows four-quarter moving averages of share changes against NBER shading, with no formal statistics). For a general-interest journal I would want at least one of the claimed advantages to be used to answer a question that could not otherwise be answered. As written, the paper demonstrates the *existence* of new variation but does not exploit it.

---

## 4. Relation to the Literature

The paper situates itself well. The SCF–Financial Accounts reconciliation literature (Avery et al. 1987; Antoniewicz 1996; Maki et al. 2001; Henriques and Hsu 2014; Dettling et al. 2015) is appropriately cited, and the three stated extensions (use of B.101.h rather than B.101; distribution of previously-excluded categories; deeper examination of specific problem categories) are real advances (p. 4).

Two gaps:

1. **The comparison to alternative distributional national accounts is thin.** Section 4.1 compares only to the WID. There is no comparison to Piketty, Saez, and Zucman (2017) DINA wealth series as such, to the Saez–Zucman (2016) capitalization estimates directly, or to Bricker et al. (2016), even though the latter is co-authored by one of this paper's authors and is the natural reference for reconciling SCF- and tax-based concentration measures. The reader is told (p. 30) that "Bricker et al. (2017) and Bricker et al. (2018)" account for "most of the discrepancy," but this is asserted rather than shown. A decomposition — how much of the 31% vs. 37% gap is due to (a) unit of observation (household vs. adult individual; acknowledged only in footnote 41), (b) inclusion of unfunded DB and consumer durables, (c) capitalization assumptions — would be far more useful, and is feasible with the authors' own building blocks.

2. **The temporal-disaggregation literature is cited narrowly.** Chow–Lin, Fernández, and Litterman are the classics, but there is a large subsequent literature on multivariate and constrained temporal disaggregation (e.g., Denton-type methods, state-space approaches) that would be worth at least acknowledging, especially because the authors' problem involves multiple series that must satisfy adding-up constraints.

---

## 5. Validity of the Conceptual Argument

### 5.1 The proportional-scaling assumption

This is the paper's key identifying assumption, and it deserves a more explicit and prominent statement than it receives. The DFA level for group $p$, line $j$, quarter $t$ is $\bar\gamma^{j,p}_t = \Gamma^j_t \omega^{j,p}_t$ (Appendix C), where $\omega^{j,p}_t$ is the reconciled-SCF share. This assumes that any level discrepancy between the SCF and B.101.h aggregate within a line is distributed *proportionally* across wealth groups.

The authors state this repeatedly (e.g., pp. 3–4, 17) and correctly identify it as the crux. But the evidence offered is mostly an absence-of-evidence argument:

- For consumer durables (p. 7): the authors map SCF responses into 28 BEA categories and "find little systematic evidence that the SCF more severely underreports consumer durable goods that are likely more evenly distributed." No table or figure is shown. Given that this category has a ratio of only 61% on average (Table 1) and that the SCF question explicitly prompts for "substantial assets" (footnote 11), a prior in favor of skewed under-reporting seems reasonable. **The supporting analysis should be reported, not merely asserted.**
- For time deposits (55%), debt securities (68%), corporate/foreign bonds (55%), and consumer credit (60%): the paper simply states that there is "no reason to believe that the disconnect is driven by one end of the wealth distribution" (p. 17). No evidence at all is offered for these.

There *is* relevant evidence available. The SCF-to-B.101.h ratios could be computed separately by wealth group for lines where the Financial Accounts has any independent distributional information (e.g., credit bureau data for consumer credit and mortgages; HMDA; the G.19 for student and auto loans; SOI data for taxable interest and dividends). At minimum, a comparison of SCF interest and dividend income by wealth group against IRS SOI aggregates would provide a genuine external test of whether interest-bearing-asset under-reporting is skewed. I would urge the authors to attempt at least one such test.

### 5.2 The "confident wealth" robustness check does not test what it claims

Column (3) of Table 2 constructs a net-worth concept that *drops* the poorly-matched lines and shows shares change by less than about one percentage point. The authors conclude (p. 39) that "the level differences between the data sets for these components are roughly proportional across the wealth distribution."

**This inference is invalid.** Dropping a category and finding little change in the overall distribution tells you only that the category is *small* (or that its distribution resembles the distribution of the remaining aggregate). It says nothing about whether the SCF-to-B.101.h discrepancy *within* that category is proportional across groups. To illustrate: suppose all of the missing consumer durables belonged to the bottom 50%. Dropping durables entirely (5% of assets) would move the bottom-50% share only slightly; but correctly attributing the missing durables to the bottom 50% would raise their share by considerably more than the "confident wealth" exercise suggests. The right robustness exercise is a *bounding* exercise: reassign the entire SCF–B.101.h gap in each problematic line to (a) the top 1% and (b) the bottom 50%, and report the resulting bounds on the wealth shares. This is easy to implement and would be far more informative. I regard this as the single most important revision.

The same logical problem applies to the real-estate check in Column (4) and the noncorporate-business checks in Columns (5)–(6): these vary the *aggregate control total* or the SCF *valuation basis*, which is a useful check, but they again do not test proportionality of the gap.

### 5.3 Imputed categories

The imputations for DB pensions, annuities, life insurance reserves, and miscellaneous assets are thoughtfully done, and the actuarial work in Appendix A is a genuine and unusual strength — very few distributional wealth studies attempt this. Several concerns:

- **Quantitative importance.** Column (2) of Table 2 shows that excluding imputed items raises the top 1% share by 6–10 percentage points (and drives the bottom-50% share negative in 2010–18). So these imputations are not a detail: they are the largest single determinant of the level of measured concentration in the DFAs, and they are among the least well-grounded components. The paper's framing ("Column (2) shows that doing so has significant effects," p. 39) understates how much this matters for interpreting the headline numbers. The imputation uncertainty for DB pensions deserves its own sensitivity analysis: e.g., how do shares change under alternative discount rates, alternative differential-mortality assumptions, or alternative rules for the residual allocation to current-job DB participants?

- **The residual DB allocation** (p. 11, footnote 21) is a notable weak point. Accrued benefits for current-job DB participants — the largest sub-group — are obtained as a residual and then spread according to wage, tenure, and age. The formula/weighting is not specified in the text (the reader is referred to Sabelhaus and Volz 2019). Since this residual absorbs *all* of the discrepancy between the B.101.h DB total and the present values computed for the other two groups, any error in the B.101.h total or in the discounting of the first two groups is loaded entirely onto the third group. A sensitivity check here would be valuable.

- **Miscellaneous assets** (1.1% of assets) are imputed partly using an HRS-based income-decile mapping for accident and health insurance reserves, with the acknowledged and explicitly untestable assumption that ownership-by-income is invariant to age (footnote 25). Given the category's size this is defensible, and the authors say so honestly. Fine.

- **Social Security.** Footnote 20 notes that Social Security is excluded because it is not in the Financial Accounts, and footnote 52 acknowledges that including it would have a "similarly large effect." This is the right disclosure, but given that DB pension inclusion moves the top-1% share by 6–10 pp, and that Social Security wealth is even more equalizing, the paper should be more forthright in the abstract/introduction that the DFA wealth concept is one of several defensible choices and is not "the" comprehensive measure. The phrase "more comprehensive measure of household wealth" in the abstract should be qualified.

### 5.4 Forbes weighting correction

Appendix F is short and the method (equation 6) is not fully transparent. The relative-frequency formula uses weighted and unweighted counts in four bins defined as multiples of the minimum Forbes wealth, but the logic linking equation (6) to a valid dual-frame estimator is not explained, and the assumption that "Forbes families are self-representing with weight of one" (footnote 58) is asserted rather than justified. Given persistent debate about top-tail coverage (Vermeulen 2018 is cited), the paper should (i) report how much this correction moves the top-1% share, and (ii) show the DFA series with and without it. Currently I cannot tell from the manuscript whether the correction is material. This is a real gap.

---

## 6. Data and Measurement

**Strengths.** The line-by-line documentation in Section 2 is careful and unusually honest. Table 1 is an excellent piece of transparency — presenting all 19 lines for all 10 SCF waves rather than summary statistics is exactly right. The discussion of the housing-wealth divergence (pp. 5–6, footnotes 8–9) is well handled and appropriately references Gallin et al. (2018). The treatment of credit-card convenience use (p. 15) is a good example of the authors identifying a conceptual mismatch that plausibly correlates with wealth, and then bounding its importance (7% of consumer credit).

**Concerns.**

1. **Table 1 raises red flags the text does not fully address.** The depository-institution-loans row includes ratios of 1897%, 3133%, and *−3153%* (2004). A negative ratio implies a sign flip in one of the series. The text dismisses this as a "very poor match" in a small category (p. 17), which is fair on materiality grounds, but a negative aggregate is a symptom of something wrong (presumably the residual construction of B.101.h net of nonprofit loans producing a negative household figure) and should be explained rather than tabulated without comment. Similarly, the checkable-deposits ratio of **842% in 2007** is extreme even relative to the surrounding years (210%, 268%); footnote 15 speculates about "measurement error in the Financial Accounts" but this is a large enough anomaly in a line used as an indicator series that it warrants more investigation.

2. **Table 1 notes are mislabeled.** Note (4) refers to "net worth of nonfinancial noncorporate business," which should correspond to "Equity in noncorporate business," but that row is flagged "(5)"; meanwhile "Home mortgages" is also flagged "(5)." The footnote numbering in the table does not line up with the rows. Please correct.

3. **Aggregate mismatch is larger than the text suggests in places.** Footnote 31 reports that in 2016 the SCF/B.101.h ratios are 100% for assets, 84% for liabilities, and 102% for net worth. But Table 1 reports 107% for total assets in 2016 and 111% for net worth. These are inconsistent. Please reconcile.

4. **No standard errors on the published DFA series.** Table 3 reports bootstrap standard errors for net-worth shares in four SCF years only. But the *published quarterly* series compound three sources of uncertainty: SCF sampling variability, imputation uncertainty for the non-SCF categories, and Chow–Lin interpolation/extrapolation error. The paper reports the first (in SCF years only) and offers informal evidence on the third (Appendix D, Figure 10), but never combines them. Users of a quarterly statistical product need some guidance on the precision of, say, a 0.8 pp quarterly change in the top-1% share (the 2018:Q4 movement highlighted on p. 34). Without an uncertainty band, the paper's own headline near-real-time claim is hard to evaluate. **I would strongly encourage the authors to publish confidence bands, or at minimum a rough decomposition of total uncertainty, with the DFA release.**

5. **Vintage inconsistencies.** Figure 10's note says "All panels use the (current) 2018Q4 vintage," while Figure E.1's note says "2018Q3 vintage." These appear to be the same exercise at different levels of disaggregation. Please make consistent, or explain.

---

## 7. Empirical Strategy, Estimation, and Inference

### 7.1 Chow–Lin specification and inference

Section 3.1 and Appendix B lay out the method correctly, but the presentation has problems:

- **Equation (2) and the text below it.** The text states "ˆβ is a vector obtained from the generalized least squares regression specified in Equation 2 with *Y* as the dependent variable, *B′Z* as the dependent variable." The second "dependent" should be "independent." Also, Equation (2) is written $Y = B'Z'\beta + B'u$, which is dimensionally inconsistent with Equation (1) $Y = B'X$ and $X = \beta'Z + u$; the transposes are used inconsistently across (1), (2), (3), and (4). Please make the notation internally consistent.

- **Footnote 33** is garbled: the matrix $B$ is displayed as a single column of blocks, and the text says "where represents a k-dimensional column vector with one as the first element" — the symbol $\iota$ is missing from the sentence. Also, $B$ is described as $n \times m$ but $Y = B'X$ with $X$ being $n\times 1$ requires $B$ to be $n \times m$; this is right, but the displayed matrix does not make the block structure legible.

- **Degrees of freedom.** With 10 SCF observations per target series and, per Table E.1, 3–4 indicator series, the GLS regressions have roughly 5–7 residual degrees of freedom. The paper acknowledges this ("the small number of SCF years limits our power," footnote 35) but then proceeds as if the estimated $\hat\beta$ were reliable for extrapolation as far as 9 quarters beyond the last SCF. The iterative estimation of the AR(1) parameter $a$ from 10 observations (Appendix B) is particularly fragile. The authors should at least report the estimated $\hat\beta$'s and $\hat a$'s (or a representative subset) so readers can judge. Currently, none of the estimated coefficients from the core estimation step appear anywhere in the paper or appendices — only a list of which indicators are used (Table E.1). **This is a significant transparency gap for a statistical product.**

- **No adding-up constraint in estimation.** The Chow–Lin step is run separately for each (line, wealth group), and then shares are computed and applied to B.101.h totals. The rescaling in Appendix C mechanically restores adding-up to the aggregate, which is fine, but it means the interpolation errors are absorbed into the shares in an uncontrolled way. It would be worth reporting how large these rescaling factors are — i.e., how much the summed interpolated SCF aggregate deviates from B.101.h quarter by quarter. Figure 1 shows this for two lines visually, but a summary statistic (e.g., mean absolute deviation of $\sum_k \gamma^{j,k}_t$ from $\Gamma^j_t$, by line) would be informative, especially for lines where the aggregate match is poor.

- **Selection of indicators.** Table E.1 shows the indicator sets were chosen judgmentally ("we parsimoniously choose the indicator series that measure similar quantities," p. 21). Given 10 observations this is defensible — formal selection is infeasible — but the paper should be explicit that the indicator sets were not chosen by any out-of-sample criterion, and that the Appendix D horse race therefore evaluates error processes conditional on a pre-selected indicator set, not the specification as a whole.

### 7.2 Validation exercises

The three validation exercises are the paper's weakest empirical link, though they are honestly labeled as informal.

- **Section 3.3 (Figure 1).** The authors check that the summed interpolated series "closely tracks" the B.101.h aggregate. But the B.101.h series is itself an indicator in every regression, so tracking is close to mechanical — the authors acknowledge this ("not targeted or matched by construction," footnote 38) but the acknowledgment undersells the circularity. The "second check" — that fluctuations are larger for wealthier groups — is a plausibility check, not a test. Neither exercise can distinguish a good interpolation from a bad one in any quantifiable sense.

- **Appendix D (Table D.1).** This is the most useful validation, and it is well designed in concept: hold out the 2013 and 2016 SCF waves and compare forecasts/interpolations. But the reported metric — "total squared errors... normalized by $1 Trillion" — is uninterpretable as presented. A TSE of "32.4" for the 2016 total-wealth forecast is meaningless without a benchmark. The authors should report (i) RMSE in dollars or as a percent of the relevant level, and (ii) comparison to a naive benchmark, e.g., holding the 2013 shares fixed and applying them to 2016 B.101.h totals. If the Chow–Lin machinery does not beat "constant shares," that is important information for users, and my reading of the text ("the 2016 forecast errors are somewhat larger") suggests it is at least worth checking. Note also that the text on p. 53 reports "$3–7 trillion" and "$37–46 trillion" for the 2013 and 2016 total-wealth forecasts, but Table D.1 shows 2.7–7.7 and 32.4–41.3. The text and table disagree.

- **Section 4.3 / Figure 10 (pseudo-real-time crisis exercise).** This is a nice idea and the most persuasive validation in the paper. But the comparison is compromised: the "2009Q1 (Full)" bar uses the 2018:Q4 *vintage* of the Financial Accounts, so the "actual" benchmark is itself partly a construct of the same machinery with a later SCF anchor — the authors are comparing a forecast to a later interpolation, not to ground truth. The 2009 SCF panel re-interview (mentioned in footnote 44 and footnote 47 but not used) is the closest thing to ground truth available. **Using the 2009 panel as an out-of-sample validation target would substantially strengthen the paper**, and the authors' decision not to use it is asserted rather than explained. If the panel is unusable for this purpose (e.g., because of attrition, non-comparable weights, or the different reference concept), the reasons should be stated.

Also, the errors in Figure 10 are not trivial: the text says the forecast "underestimates the fall in net worth by about $1 trillion" for the top 1% (p. 35), on a base of roughly $20 trillion. For a group whose share is ~30%, a $1 trillion error over six quarters is on the order of 1–1.5 pp of the wealth share — comparable in magnitude to the *entire* 2018:Q4 movement the paper highlights as a near-real-time finding (p. 34). The paper should confront this tension between the accuracy demonstrated in Figure 10 and the precision implicitly claimed in Section 4.3.

### 7.3 Cyclicality claim (Section 4.2, Figure 8)

The claim that the top-1% share is procyclical and the 90–99 share countercyclical is asserted from visual inspection of a four-quarter-moving-average plot over two recessions. With two recessions in the sample and a smoothed series, this is a very thin empirical basis. Elementary strengthening would include: (i) correlating share changes with a business-cycle indicator (GDP growth, unemployment gap) and reporting a coefficient with standard errors; (ii) reporting whether the pattern survives excluding 2008–09; (iii) noting that the mechanism (portfolio composition differences, per p. 32) implies the pattern is really about *asset price* cycles rather than business cycles, and that the two need not coincide. Point (iii) matters for interpretation: the 2000–01 episode and the 2008–09 episode had very different asset-price compositions (equities vs. equities + housing), and the paper's own Figure 5 shows housing is much more equally distributed than equities. The paper should be careful not to generalize a two-episode pattern into a structural claim; footnote 46's speculation that "the top 1% share could be increasingly more cyclical over time" is unsupported.

---

## 8. Do the Results Support the Conclusions?

Mostly yes, with the qualifications above. Specifically:

- **"Marked increase in wealth concentration... consistent with prior studies"** (p. 2): Supported. Figures 2–5 are clear.
- **"Somewhat lower overall wealth concentration than measured in other data sets"** (p. 2): Supported descriptively (Figure 6) but *not explained*. The paper offers two candidate explanations (capitalization methodology; Financial Accounts revisions) without quantifying either. Given that the DFAs will be used alongside the WID/DINA series, an accounting of the gap is close to essential. Note also that part of the gap is a unit-of-observation artifact (households vs. adults), relegated to footnote 41 — this should be in the text and, ideally, adjusted for before the comparison is made.
- **"Wealth share of the top 1% was strongly pro-cyclical"** (p. 2): Weakly supported (see §7.3). The word "strongly" is not earned.
- **"DFA estimates correspond well to the actual data that was published much later"** (p. 3): Partially supported. The correspondence in Figure 10 is qualitative; there are errors of order $1 trillion; and the "actual" benchmark is not independent of the method (§7.2).
- **"Reduces the need for strong assumptions to generate a distribution"** (p. 2): Overstated. Relative to capitalization methods, yes, for the directly-observed categories. But the proportional-scaling assumption is itself strong, and Table 2 Column (2) shows that the imputation-dependent categories drive 6–10 pp of the measured top-1% share. I would recommend rewording this claim.

---

## 9. Robustness, Alternative Explanations, External Validity

Section 5 is a genuine strength in intent but, as argued in §5.2, does not test the assumption that matters most. Additional robustness exercises I would like to see:

1. **Bounding exercise** for the SCF–B.101.h gap within poorly-matched lines (top priority; see §5.2).
2. **Alternative DB pension assumptions** (discount rate, mortality, residual allocation rule).
3. **With/without Forbes correction** (§5.4).
4. **Uncertainty bands on the published quarterly series** combining SCF sampling, imputation, and interpolation error (§6.4).
5. **Revision analysis:** how much do DFA estimates for a given historical quarter change when a new SCF wave arrives, or when the Financial Accounts are revised? This is the operationally crucial question for a real-time product — a user in 2018:Q4 wants to know the expected revision to the just-published estimate. The 2010/2013 hold-out exercises in Appendix D are informative about the first channel but are not framed this way, and the second channel (FA revisions, mentioned on p. 31 as an explanation for the WID gap) is never quantified.
6. **Alternative wealth-group definitions.** All results use four fixed groups. The finer top-tail behavior (top 0.1%) is where most of the recent debate lies, and the paper does not say whether the DFA methodology can support such a breakdown or why not. Given the SCF's list-sample design, this seems feasible and would be of high interest; if it is infeasible, the reason should be stated.

On external validity: the methodology is explicitly U.S.-specific in its inputs, but the paper's aspiration (p. 42) to contribute to international comparability would be better served by a short discussion of what a country needs to replicate this (a wealthy-oversampled household survey plus a sectoral balance sheet), and where the binding constraints lie.

---

## 10. Clarity, Organization, and Presentation

The paper is generally well written and logically organized. Section 2 is long but the length is justified by its documentary purpose. Figures are clean and the stacked-area format is appropriate.

Specific issues:

**Substantive presentation.**
- Section 2's 15 pages of line-by-line detail will deter most readers. Consider moving the smaller categories (miscellaneous assets, deferred premiums, mortgage assets, other loans) to an appendix and keeping in the main text only the categories that matter for the distribution (real estate, pensions, corporate equity, noncorporate business, mortgages, consumer credit) plus a summary discussion of the imputation strategy.
- The three "contributions" structure of Section 4 is clear and effective.
- A summary table or box stating the key identifying assumptions explicitly, in one place, would greatly help users.

**Errors and inconsistencies to fix.**
- p. 20: "with *Y* as the dependent variable, *B′Z* as the dependent variable" → independent.
- Notation inconsistency across Eqs. (1)–(4) regarding transposes on $Z$ and $\beta$.
- Footnote 33: missing symbol ($\iota$); matrix $B$ display is garbled.
- Equation (5) in Appendix B is written $u_t = a u_{t-1} + \epsilon_t$; the main text (p. 21) writes the Fernández/Litterman process as $u_t = u_{t-1} + v_t$ with "$\rho = 0$" for Fernández described as "a random walk" — but Appendix B writes the same process as $u_t = a u_{t-1} + v_t$. Please harmonize.
- Appendix B: the displayed matrix $A$ has an entry "$a^{3n-1}$" in the lower-left, which should presumably be $a^{n-1}$.
- Appendix C: "$\bar\gamma^{assets,p}_t = \sigma_{j\in A}\bar\gamma^{j,p}_t$" — $\sigma$ should be $\sum$.
- Table 1 footnote numbering does not match row flags (see §6.2).
- Footnote 31 vs. Table 1 (2016 ratios) inconsistent (see §6.3).
- Appendix D text ($ trillions) vs. Table D.1 values inconsistent (see §7.2).
- Figure 10 note ("2018Q4 vintage") vs. Figure E.1 note ("2018Q3 vintage") inconsistent.
- p. 33, footnote 46 refers to "Figure 9 (b)" but the discussion concerns Figure 8, which has no panels.
- Reference list: "Vermuelen" should be "Vermeulen"; "OMuircheartaigh" should be "O'Muircheartaigh"; Chow–Lin is dated 1971 throughout the text but Appendix D refers to "Chow Lin (1976)"; Appendix B refers to "Chow-Lin (1971)" with a hyphen in one place and to "Chow and Lin (1971)" elsewhere. Auclert (2019) is listed as "Forthcoming" — update if possible.
- Table 2, Column (4), 1989–1999 rows are identical to the baseline Column (1) to one decimal. If the AVM series is only available from a later date, say so in the note; as presented it looks like an error.
- p. 27: "The rise in wealth concentration stems primarily from increased concentration of assets (Figure 3) rather than a decreased concentration in liabilities (Figure 4)" — "rather than a decreased concentration in liabilities" is confusing; presumably the point is that liability concentration was roughly stable. Please rewrite.
- Figures lack units/axis labels in several cases (e.g., Figure A.1's x-axis is unlabeled — presumably attained age).
- Table 3 reports "Standard Errors from 999 Bootstrap Samples" in the title but the text (p. 40, footnote 56) refers to "standard deviations of wealth shares"; clarify which.

---

## 11. Summary of Principal Recommendations

**Essential:**
1. Replace or supplement the "confident wealth" exercise (Table 2, Col. 3) with a **bounding analysis** that reassigns the entire SCF–B.101.h gap in poorly-matched lines alternately to the top and bottom of the distribution. The current exercise does not test the proportionality assumption (§5.2).
2. Report the **estimated Chow–Lin coefficients and AR parameters**, or a representative subset. As it stands, no estimate from the core estimation step is reported anywhere (§7.1).
3. Make **Appendix D's forecast-accuracy metrics interpretable** (RMSE in dollars or percent) and benchmark them against a naive "constant shares" alternative (§7.2).
4. Quantify the **Forbes weighting correction's** effect on the top-1% share and report the series with and without it (§5.4).
5. Provide some measure of **total uncertainty** for the published quarterly series, or state clearly that none is available and what users should therefore not infer from small quarterly movements (§6.4).
6. Fix the numerous internal inconsistencies and typographical errors listed in §10.

**Strongly recommended:**
7. Use the **2009 SCF panel re-interview** to validate the pseudo-real-time crisis forecast, or explain why it cannot be used (§7.2).
8. **Decompose the DFA–WID gap** into unit-of-observation, wealth-concept, and capitalization-methodology components (§4, §8).
9. Strengthen or soften the **cyclicality claim**: report a formal correlation with a cycle indicator, and distinguish asset-price cycles from business cycles (§7.3).
10. Report the **empirical analysis of consumer durables by BEA category** that is described but not shown (p. 7).
11. Add a **revision analysis** documenting how historical DFA estimates change with new SCF waves and Financial Accounts revisions (§9.5).
12. Soften the claim that the approach "reduces the need for strong assumptions" and qualify "more comprehensive measure of household wealth" in the abstract, given the exclusion of Social Security and the reliance on imputation for ~27% of assets (§8).

**Optional:**
13. Move small balance-sheet categories from Section 2 to an appendix; add a summary box of key identifying assumptions.
14. Discuss whether a top-0.1% breakdown is feasible.

---

## 12. Conclusion

This is a well-executed and useful paper documenting a statistical product that fills a real gap. The reconciliation work in Section 2, the actuarial appendix, and the candor about where the SCF and Financial Accounts disagree are all genuine strengths, and the resulting data series is likely to be widely used. The main weaknesses are (i) the paper's central identifying assumption is asserted with little direct evidence and is tested by an exercise that does not actually test it; (ii) the temporal-disaggregation step is implemented with very few degrees of freedom and validated only informally, with none of the estimated parameters reported; (iii) the near-real-time claims are not accompanied by any measure of uncertainty; and (iv) the manuscript contains an unusual number of internal inconsistencies and notational errors for a paper documenting an official statistic. Items (i)–(iii) require substantive additional work; item (iv) requires only careful proofreading but should be attended to precisely because this paper will serve as the reference documentation for the series.