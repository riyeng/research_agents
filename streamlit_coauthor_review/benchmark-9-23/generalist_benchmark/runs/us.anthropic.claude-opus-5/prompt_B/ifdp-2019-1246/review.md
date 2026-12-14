# Referee Report

**Manuscript:** "Institutional Investors, the Dollar, and U.S. Credit Conditions"
**Authors:** Friederike Niepmann and Tim Schmidt-Eisenlohr
**IFDP No. 1246 (April 2019)**

---

## 1. Summary of the Paper

The paper documents a novel empirical regularity: an appreciation of the trade-weighted U.S. dollar is associated with a contraction in U.S. banks' commercial and industrial (C&I) loan originations. The headline magnitude is that a one-standard-deviation (2.5 point) increase in the broad dollar index is associated with a 10 percent reduction in quarterly loan origination volumes for a panel of 16 large U.S. bank holding companies (FR Y-14 data, 2011:Q3–2017:Q4).

The proposed mechanism — which the authors label the "secondary market channel" — runs as follows. U.S. banks originate syndicated C&I loans with the intent of distributing a large share to non-bank investors (mutual funds, CLOs). These institutional investors are sensitive to the dollar, which the literature has interpreted as a barometer of global risk appetite. When the dollar appreciates, investor demand on the secondary market falls, secondary-market prices decline and bid-ask spreads widen, and banks — anticipating worse distribution terms — originate fewer loans, tighten credit standards (SLOOS), and shift toward safer borrowers (lower weighted-average PD on new originations).

Supporting evidence includes: (i) SLOOS "reasons for easing/tightening" responses, where only "changes in liquidity in the secondary market for these loans" correlates with the dollar (Table 5); (ii) cross-bank heterogeneity — banks with higher shares of loans held for sale (HFS) are more dollar-sensitive (Tables 7, 16); (iii) LSTA loan-level price and bid-ask regressions (Tables 8, 9); (iv) an interaction with the time-varying U.S.-bank share of secondary-market purchases (Table 10); (v) EPFR mutual fund flows into U.S. bank-loan funds (Table 11); (vi) a 2SLS exercise instrumenting secondary market prices with the dollar (Table 12); and (vii) an IV using high-frequency dollar responses to foreign central bank announcements (Table 13). A battery of placebo/alternative-explanation tests addresses trade exposure (Table 14), credit demand (Tables 15, 16), credit risk migration on existing loans (Table 17), banks' foreign operations (Table 18), and bank funding costs (Table 20). Section 5 shows the results are driven primarily by the EME dollar index post-GFC and extends the finding to corporate bond yields (Table 23).

---

## 2. Overall Assessment

This is an interesting, timely and well-motivated paper that documents a genuinely novel correlation and marshals an impressive range of confidential supervisory and proprietary market datasets. The core stylized fact — that dollar appreciation coincides with tighter C&I credit supply by U.S. banks — is likely to be of interest to macro-finance, international finance, and financial stability audiences. The paper's emphasis on the *domestic* consequences of the "global dollar cycle" for U.S. borrowers (rather than the standard EM focus) is its most valuable conceptual contribution.

However, the paper in its current form substantially overstates what the evidence can support. My central concern is that the identification never convincingly moves beyond time-series correlation. Several of the headline regressions have 25 quarterly observations; the key IV is underpowered and admits a plausible exclusion-restriction violation; and the two "differential sensitivity" designs — which are the only specifications with time fixed effects — rest on a single, endogenous, cross-sectionally coarse interaction (the HFS share) and produce coefficients whose interpretation is unclear. The mechanism is *plausible and consistent with the facts*, but the paper's repeated claims that the secondary market channel "fully explains" the dollar–lending link (abstract; §3.4) are not established.

I would recommend **major revisions**. The paper is publishable in a good field journal (e.g., *JIE*, *JMCB*, *Journal of Financial Intermediation*) if the authors substantially moderate the causal language and strengthen the cross-sectional identification; it is not, in my view, currently at the standard of a top-five general-interest journal, primarily because the identification does not resolve the core endogeneity problem the authors themselves flag (§4, p. 18).

---

## 3. Importance and Originality of the Research Question

**Strengths.** The question is important. The post-crisis migration of loan-holding from banks to non-bank investors is one of the most consequential structural changes in U.S. credit intermediation, and whether this shift has created new transmission channels from global financial conditions to domestic credit supply is first-order for both macroeconomics and financial stability policy. Figure 1 (U.S.-bank share of secondary purchases falling from ~65% in 1993 to 18% in 2014) is a compelling motivating fact.

**Concerns.**

1. The "novelty" claim needs sharpening. The paper positions the secondary market channel as distinct from the Bruno–Shin bank-balance-sheet channel. That distinction is well taken. But the paper's ultimate explanation for *why* institutional investors are dollar-sensitive is that the dollar proxies for global risk appetite (§5.2, p. 27, citing Avdjiev et al.). If so, the deeper contribution is not a new *shock* but a new *propagation mechanism* — global risk appetite transmits to U.S. corporate credit through the non-bank loan investor base. The paper should be explicit that it is documenting a transmission channel conditional on an unidentified risk shock, not identifying a causal effect of the exchange rate.

2. Relatedly, the paper never confronts the possibility that the entire result is a manifestation of a single latent global risk factor that moves the dollar, leveraged loan prices, mutual fund flows, credit standards and originations *simultaneously*, with no causal ordering among them. The authors' own §5.2 discussion effectively concedes this ("if institutional investors pull out of U.S. corporate debt at the same time as they make other adjustments to their portfolios that affect the dollar," p. 6). This possibility is not merely a robustness footnote — it undercuts the paper's framing of the dollar as a driver.

---

## 4. Relationship to the Literature

The literature discussion is adequate but scattered across the introduction and §5.2 rather than presented in a dedicated section. Several gaps:

1. **The pipeline-risk literature is under-exploited.** Bruche, Malherbe and Meisenzahl (2017) is the closest theoretical antecedent and provides exactly the microfoundation the paper needs (banks hold loans in a pipeline; unfavorable investor demand forces higher retention; retention capacity constrains new arranging). It is cited only in footnotes 28 and in the conclusion. This paper's mechanism is essentially "pipeline risk shocked by the dollar," and the framing would be much tighter if the authors built explicitly on that model, derived comparative statics, and tested them.

2. **The institutional-investor-demand-and-loan-pricing literature** (Ivashina and Sun 2011 is cited once in a footnote) is directly relevant: it establishes that institutional demand pressure moves loan spreads and terms. That result is a key input to the paper's argument and deserves foreground treatment.

3. **Missing or under-engaged strands.** (a) The CLO literature — CLOs are identified as a major buyer group (Fig. 1) but are never analyzed, despite being arguably *less* flow-sensitive than mutual funds (they have locked-in liabilities), which matters for the mechanism's quantitative plausibility. (b) The mutual fund flow-performance and fire-sale literature (Coval–Stafford type arguments) is relevant for Table 11 and for whether flows are a cause or a consequence. (c) The literature on exchange rates and U.S. firm-level outcomes.

4. **The VAR exercise (Fig. 3) is presented without connection to any literature** on financial conditions indices or on exchange rates in VARs, and without discussion of the identification (Cholesky ordering with the dollar *last*, i.e., maximally endogenous, footnote 4). This ordering choice is not innocuous and should be justified and varied.

---

## 5. Conceptual/Theoretical Argument

The paper is purely empirical; no model is presented. I do not think a full model is required, but the verbal argument has several gaps that a stylized framework would discipline.

1. **Why should the *originating* bank contract supply rather than simply reprice?** If secondary market prices fall, the arranger's expected distribution revenue falls. The natural first-order response is to widen primary spreads and/or tighten non-price terms on *new* loans — which is consistent with the SLOOS evidence — but the paper offers no argument for why *volumes* should fall by 10% rather than prices adjusting. A compensated-demand argument (borrowers withdraw when spreads rise) is a *demand* response, which sits uncomfortably with the paper's insistence that the effect is pure supply. The paper needs to be clear about the equilibrium logic: a supply-curve shift generates lower quantities *and* higher prices. Do primary market spreads on Y-14 originations rise when the dollar appreciates? The Y-14 data contain interest rate spread information; this is a critical missing test and would be far more persuasive than anything currently in §3.

2. **The "extensive margin" result is under-interpreted.** Table 2 attributes 75–80% of the effect to the number of loans rather than average size. Under a pipeline/retention-constraint story, one might expect banks to arrange fewer *large* leveraged deals (which require the most distribution) — i.e., an intensive-margin or composition effect. The observed pattern (fewer loans, same average size) is not obviously the model's prediction and deserves discussion.

3. **The timing/anticipation logic is not spelled out.** Banks must *anticipate* distribution conditions at origination. Over what horizon? Contemporaneous quarterly correlations are consistent with banks responding to current conditions, but the paper elsewhere notes that "it takes time to originate loans" (p. 28). If pipeline lags are material, one would expect lagged dollar effects; none are reported. Please report specifications with leads and lags of the dollar change (this also serves as a useful pre-trend/placebo test: a *lead* of the dollar should not predict current originations under the causal story).

4. **The share of originations actually distributed is never quantified in the Y-14 data.** The paper's mechanism requires that a large share of Y-14 originations be destined for sale, and that this share be large enough that secondary-market conditions bind on total origination volume. The paper asserts this (citing Lee et al. 2017, ~20% non-bank participation) but the Y-14 data presumably allow direct measurement of which originations are syndicated/leveraged versus bilateral relationship loans. A split of the dependent variable into leveraged/syndicated versus non-syndicated originations would be a powerful, almost dispositive test: the effect should be concentrated in the former. Its absence is a significant omission.

---

## 6. Data and Measurement

**Strengths.** The data assembly is genuinely impressive: FR Y-14 loan-level, confidential bank-level SLOOS, LSTA daily pricing, FR Y-9C, FFIEC 009, CRANE, EPFR, SNC-derived buyer shares from Irani et al. (2018), and high-frequency FX responses to central bank announcements. The Data Appendix is helpful.

**Concerns.**

1. **Sample length.** The core Y-14 results rest on **25 quarterly observations** (Tables 2, 4, 19, 27, 29). With six controls, Table 2 column (2) has 18 residual degrees of freedom; the adjusted $R^2$ falls from 0.145 to 0.059. Table 4 column (2) has adjusted $R^2$ of 0.077 versus 0.195 in the univariate specification, and Table 27 columns (3)–(4) report *negative* adjusted $R^2$. These are not meaningfully informative multivariate time-series regressions. The authors should be candid about this and lean much more heavily on the panel dimension.

2. **The "16 banks continuously in the sample" selection** (p. 10) is not explained. How many BHCs are in the Y-14 panel in total? Why do banks enter/exit? Is the balanced-panel restriction consequential? Table 7 uses 679 bank-quarter observations, implying roughly 26 banks per quarter, so the aggregate series discards information.

3. **Dependent variable construction.** "A loan is labeled a new loan if its reported origination date lies in the quarter in which the loan was first reported by the bank" (footnote 14). This conflates true new origination with reporting-threshold crossings, refinancings, and amendments-and-extensions. Given that A&E activity in the leveraged loan market is itself strongly procyclical with market conditions, this measurement choice could mechanically generate the correlation of interest. Please document robustness to excluding refinancings/A&Es if the data permit, and report what fraction of "new loans" are refinancings.

4. **The HFS share — the paper's central cross-sectional variable — is problematic.**
 - It is measured as a *time-invariant bank average* (2011–2017 for Y-14; 1992–2017 for SLOOS, footnote 25). This is a design choice made to avoid absorption by bank fixed effects, but it means the variable is an equilibrium outcome averaged over the same period in which the outcome is measured. Banks that are more dollar-sensitive for *other* reasons (e.g., business model, borrower composition, leveraged-lending franchise) will mechanically have higher HFS shares.
 - "Loans held for sale" in Y-9C includes mortgages and other non-C&I assets. This is a noisy proxy for C&I distribution intensity. Why not construct a direct measure from Y-14 (share of originations subsequently sold or share of leveraged/syndicated originations) or from SNC/DealScan (share of arranged deals where the bank retains a small share)?
 - The economic magnitude is hard to assess because the distribution of the HFS share is never reported. A coefficient of −1.294 on the interaction (Table 7, col. 3) is uninterpretable without knowing the interquartile range of HFS shares. **Summary statistics are entirely absent from the paper.** This is a serious presentational deficiency: there is no table reporting means, standard deviations, and percentiles for any variable, including the dollar indices (the 2.5 s.d. is stated in text but never tabulated).

5. **LSTA sample selection.** Loans appear in LSTA only if actively quoted, and quoted loans are disproportionately large, leveraged, and liquid. Entry/exit from the quoted sample is likely itself correlated with market conditions (loans stop being quoted when trading dries up). Since the bid-ask spread regressions (Table 8, cols. 5–6) are precisely about liquidity, conditioning on being quoted is a live concern. Please discuss and, if possible, report results on a balanced panel of continuously quoted loans.

6. **The "Risky" indicator (price ≤ 97) in Table 9 is mechanically related to the dependent variable.** Classifying loans by their *contemporaneous average price* and then regressing *price changes* on an interaction with that classification introduces a mechanical link (loans near par have bounded downside; distressed loans have higher price volatility). The regression may be recovering heteroskedasticity/nonlinearity rather than a risk-differential response. Use a lagged (e.g., t−3 or initial) price or an independent risk measure (rating, spread at issue).

7. **Table 10's interaction with the U.S.-bank purchase share.** The authors acknowledge "there is a time trend in the participation of institutional investors" (p. 16). This is decisive: with an annual, monotonically trending interaction variable and no time fixed effects, the interaction term is identified off a time trend interacted with the dollar. The implied thresholds ("the correlation becomes negative when the share of U.S. banks drops below 26 percent... which happened for the first time around 2001," p. 16) are extrapolations far outside the estimation sample (March 2007–December 2017), since the share is below 26% throughout that period. This inference is not supported. At minimum, include a linear time trend × dollar interaction and report whether the U.S.-bank-share interaction survives.

8. **Table 20 (funding costs)** reports a coefficient of −5.0 to −6.5 basis points per unit change in the dollar index. Scaled by 2.5, this implies a 13–16 bp *decline* in marginal funding rates per s.d. dollar appreciation. This is very large and, taken at face value, would suggest a large offsetting force on lending. The authors' interpretation (banks' "willingness to pay goes down," p. 25) is speculative and could equally reflect composition of instruments/counterparties. This table raises more questions than it settles.

9. **The EPFR fund sample** covers 106 monthly observations with AUM of $146bn. This is a small slice of the $1tn+ leveraged loan market. The extrapolation in §3.3 ("this effect would scale to about $11.9 billion if all other non-bank buyers in the secondary market reacted similarly," p. 17) is explicitly conditional on a strong and untested assumption — CLOs in particular have term funding and do not face redemptions. The scaling exercise should either be dropped or heavily caveated.

---

## 7. Empirical Strategy, Identification, and Inference

This is the weakest part of the paper.

### 7.1 The core specifications are time-series regressions with a small T

Tables 2–6, 8 (cols. 1–2), 11, 12, 19, and the appendix robustness tables are aggregate time series. The authors' defense — "The regressions presented in this section are largely run on aggregate data to emphasize the aggregate relevance of the correlations shown" (p. 9) — is reasonable as a *descriptive* motivation, but the paper then draws causal conclusions from them. With T = 25 and a highly persistent, endogenous right-hand-side variable, no identification is achieved. The paper should relabel §3 explicitly as descriptive.

### 7.2 Inference issues

- **No HAC/Newey-West standard errors** are reported anywhere in the time-series regressions, despite quarterly overlapping information sets, persistent regressors, and (in the SLOOS specifications) a lagged dependent variable. With a lagged dependent variable and serially correlated errors, OLS is inconsistent, not merely inefficient. Please report HAC standard errors and, for the SLOOS specifications, either Arellano-Bond-type corrections or (better, given T) results without the lagged dependent variable.
- **Clustering in the loan-level regressions is by month** (Table 8). With 168 months and a single time-varying regressor of interest, this is the right choice in spirit, but with only ~130 non-crisis months the effective number of clusters for identification is small. Wild cluster bootstrap p-values would be reassuring.
- **Table 16** has 57 million observations clustered by bank-time (col. 2–3). With ~26 banks × 25 quarters ≈ 650 clusters this is fine, but the coefficient (−0.00174, p<0.10) on a dependent variable taking values {−1,0,1} is economically minuscule and only marginally significant. It is presented as confirming the main mechanism under borrower-time fixed effects; the honest reading is that it is weak.

### 7.3 Multiple hypothesis testing in Table 5

Table 5 runs 16 regressions (8 reasons × tighten/ease) and reports one significant coefficient at the 1% level and one at 10%. With 16 tests, finding one significant result at conventional levels is unremarkable. Moreover, the *sign pattern* is odd and the authors note it themselves: secondary market liquidity is significant as a reason for *easing* but not for *tightening*, which is explained away as "related to banks' reporting incentives and practices" (footnote 22). This asymmetry is difficult to reconcile with the mechanism, which predicts that dollar *appreciations* cause tightening *because of* secondary market conditions. If the mechanism operates, the tightening regression should be the one that loads. The paper's central piece of "smoking gun" evidence is therefore considerably weaker than presented. Please report multiple-testing-adjusted p-values and address the asymmetry substantively.

### 7.4 The foreign monetary policy IV (Table 13)

This is the paper's most serious attempt at identification, and I appreciate the effort. But:

1. **Relevance.** The first stage (col. 2) has $R^2 = 0.188$ including the lagged dependent variable; only the EMU surprise is individually significant (−0.00577, p<0.05). No first-stage F-statistic on the excluded instruments is reported. With five instruments and one marginally significant coefficient, the first stage is very likely weak. Please report the Kleibergen-Paap F, Anderson-Rubin confidence sets (robust to weak instruments), and over-identification tests.

2. **Exclusion restriction.** The authors' argument (footnote 7, §4.1) is that any direct spillover of foreign monetary policy to U.S. credit conditions through interest rates would bias *against* their finding. This is a thoughtful argument but incomplete. Foreign monetary policy surprises are now well documented to move global risk appetite, global term premia, and U.S. asset prices directly (the "global financial cycle" literature the authors themselves cite). A dovish ECB surprise that simultaneously appreciates the dollar *and* compresses global risk premia would bias the IV in the direction the authors find only if the risk-premium channel *eases* U.S. credit — but the sign of that spillover is exactly what is in dispute. The claim that this "excludes that U.S.-specific developments correlated with the dollar are responsible for our results" (p. 18) is too strong; the IV rules out U.S.-*origin* shocks but not *global* shocks, and global risk is precisely the confound at issue.

3. **The IV fails for the paper's main outcomes.** The authors report that "IV results for loan originations and secondary market prices are not significant at standard levels" (p. 19). This is a material negative result reported in a single sentence, with the explanation that the instrument lacks power for the EME dollar index. That explanation is plausible but untested, and the null results for the *central* outcome variables should be reported in a table, not relegated to text. Readers cannot assess whether the IV point estimates are large-and-imprecise or near-zero.

4. The IV coefficient (2.265) is "around 50 percent higher than the OLS coefficient" (p. 19). With a weak first stage, upward-biased IV point estimates are the expected finite-sample pathology, not evidence for the mechanism.

### 7.5 The 2SLS "quantification" (Table 12) does not do what is claimed

Section 3.4 and Table 12 regress loan originations on secondary market prices, instrumenting prices with the dollar, and conclude: "the movements in quantities and credit standards we observe can be fully explained by changes in prices in response to dollar movements" (p. 18).

This is not a valid inference. The IV estimate here is *mechanically* equal to the reduced-form coefficient divided by the first-stage coefficient. Therefore the statement that "we obtain exactly the same effect from a one-standard deviation increase in the broad dollar index as compared to the reduced form regression" is a tautology, not an empirical finding: it holds by construction for any just-identified IV. The exercise contains zero additional information about mechanism. The exclusion restriction required — that the dollar affects loan originations *only* through secondary market prices — is exactly the hypothesis under test and cannot be assumed.

This passage should be removed or entirely reframed. As written it is likely to mislead readers, and the abstract's claim that "the secondary market channel can fully explain the link" rests on it.

Note also that the second-stage coefficient in Table 12 col. (3) is 14.13 with a standard error of 7.24 (p<0.10), while the OLS coefficient in col. (1) is 2.00 (insignificant) — a seven-fold difference. Column (6) has −332.2 versus OLS −147.1. Such divergences are hallmarks of weak instruments, not of a well-identified LATE.

### 7.6 The "differential sensitivity" designs are the only quasi-experimental evidence, and they need work

Tables 7 and 16 are the only specifications with time fixed effects, and Table 16 is the only one with borrower-time fixed effects. These are the right designs and should be the centerpiece of the paper. But:

- In Table 7, the level of the HFS share is included separately and is *positively* and significantly associated with origination growth (0.964, col. 1). Combined with the negative interaction, this is a difficult pattern to interpret and is not discussed.
- The Tier 1 capital interaction is positive and (marginally) significant (0.0113, col. 3), which the authors interpret as better-capitalized banks being less constrained (p. 13). Fine — but this immediately raises the question of whether the HFS interaction is picking up a correlated balance-sheet characteristic rather than distribution intensity. A horse race against other plausible interactions (leveraged-loan share of portfolio, C&I share, size, syndication market share from DealScan/SNC) is needed.
- Table 16's outcome (a {−1,0,1} origination-change dummy at the bank-borrower level) is a strange object. Why not estimate the intensive margin (log change in committed exposure) at the bank-borrower level, or a standard Khwaja-Mian within-borrower specification on loan volumes for multi-bank borrowers? The latter is the workhorse design for exactly this question and would be far more persuasive.
- Neither table reports the economic magnitude of the differential effect (e.g., difference between a 75th- and 25th-percentile HFS bank).

### 7.7 Recession exclusion

The decision to drop NBER recessions and 2007:Q3–2009:Q2 (footnote 19) is justified as focusing on "normal times," but note that the full-sample SLOOS dollar coefficient in Table 3 col. (2) is **−0.076 (insignificant, wrong sign)** and becomes 0.918 (p<0.05) only after dropping recessions. This is a large sample-dependent swing in a central result and deserves more than a footnote. Please show how the coefficient varies with alternative crisis windows, report the full-sample result prominently, and discuss why the relationship reverses in recessions — when, on the paper's logic, it should be strongest.

---

## 8. Do the Results Support the Conclusions?

Partially. Specifically:

**Supported:**
- The dollar is negatively correlated with U.S. bank C&I originations, SLOOS credit standards, and leveraged loan secondary market prices, and positively with bid-ask spreads, over the sample periods examined.
- These correlations survive an extensive set of macro/financial controls (though with the caveats above about degrees of freedom).
- Banks with higher HFS shares exhibit stronger conditional correlations (Table 7), including under time fixed effects.
- Several alternative explanations (bank foreign exposure, industry trade intensity, measured credit-risk migration on legacy loans, marginal funding cost pressure) receive no support.

**Not supported as stated:**
- **"The secondary market channel can fully explain the link"** (abstract, §3.4). As argued in §7.5, this rests on a tautological IV decomposition.
- **"This decline is driven by a reduction in the demand for loans on the secondary market"** (abstract). "Driven by" is causal language that the evidence does not sustain. The paper establishes co-movement and one suggestive cross-sectional interaction.
- **"Dollar movements caused by foreign developments affect the credit standards set by U.S. banks"** (p. 5). This rests on a likely-weak IV with a contestable exclusion restriction, and fails for the paper's other outcomes.
- **The aggregate quantification** ($100bn of foregone lending 2014:Q1–2017:Q1, p. 17) applies a coefficient estimated from 25 quarterly observations to a 12-quarter cumulative dollar move. The paper argues this "likely underestimates" the effect (three reasons given, p. 17), but does not acknowledge the offsetting considerations: substitution to bonds and non-bank lenders, and the possibility that the estimate is biased upward by omitted global risk. I would recommend either dropping this calculation or presenting a genuine confidence interval.

---

## 9. Robustness, Alternative Explanations, External Validity

**Commendable.** The alternative-explanations section (§4.2) is thorough and is the paper's methodological strength. The trade-intensity tests (Table 14), the risk-rating migration tests (Table 17), and the foreign-claims interactions (Table 18) are well-designed and the null results are genuinely informative. Table 18 cols. (5)–(6) — the effect holds for banks with essentially no foreign business — is a nice and persuasive result against a Bruno-Shin mechanism operating directly on U.S. banks.

**Remaining gaps.**

1. **The single most important omitted alternative: substitution, not contraction.** If risk appetite falls, borrowers may shift *between* markets (bank loans ↔ bonds ↔ private credit) rather than reduce total borrowing. Table 23 shows corporate bond yields also rise with the dollar, which is consistent with a common factor but does not distinguish "credit supply contracts" from "risk premia rise everywhere." Linking Y-14 borrowers to bond issuance (Mergent FISD/SDC) and testing whether total debt issuance falls, or whether the loan-share falls, would sharpen the interpretation considerably.

2. **Demand controls are weak.** The "change in share of committed exposures drawn" (Table 15, col. 2) is itself procyclical in an ambiguous direction (firms draw down credit lines when external finance dries up — a *precautionary* motive — which makes drawdowns a poor demand proxy). The SLOOS demand question (col. 4) is a bank's *perception* of demand, available only in the aggregate. Neither is a substitute for borrower-side variation. The Table 16 borrower-time fixed effects specification is the right approach and should be developed.

3. **Reverse causality / simultaneity is never directly tested.** Do loan originations or fund flows Granger-cause the dollar? At weekly or daily frequency, does the dollar lead or lag leveraged loan index returns? The LSTA data are daily and the EPFR data weekly; higher-frequency lead-lag analysis is feasible and would help enormously in establishing the direction of the relationship. Its absence is conspicuous given the authors' own concession (p. 6) that portfolio rebalancing could move both jointly.

4. **The EME/AFE decomposition (§5.1) is suggestive but fragile.** The two indices are correlated, and in Table 21 the EME coefficient is significant post-2008 while the AFE coefficient is significant pre-2008 (cols. 3–4) — i.e., the "EME driver" result is entirely sample-period-specific and based on 34 observations. The authors' interpretation (linking to post-2009 EM dollar corporate debt issuance) is plausible but the evidence is thin. Note also that the paper offers no test of the EM-debt-exposure hypothesis; there is no attempt to measure whether the marginal U.S. loan investor actually holds EM dollar debt. This is acknowledged (§5, p. 25: "Because of a lack of data on these investors' balance sheets, we are not able to delve deeper"), which is honest, but the section should then be framed as conjecture rather than as an explanation.

5. **External validity / regime dependence.** Y-14 results cover 2011–2017, a period of exceptional monetary accommodation, compressed credit spreads, and a secular dollar appreciation (2014–2016). Whether the channel operates symmetrically in depreciation episodes, or in a higher-rate regime, is untested. The full-sample SLOOS results (which do include earlier periods) show the relationship vanishes in recessions, which suggests real regime dependence.

6. **Missing robustness:** (i) alternative dollar measures (bilateral USD/EUR, DXY, real vs. nominal, Fed's new broad index); (ii) alternative dollar transformations (log changes vs. level changes); (iii) results excluding 2014–2016 (when the dollar rose ~20 points, footnote: this episode may drive everything); (iv) sub-period stability of the Y-14 results; (v) a formal test of whether the dollar adds explanatory power beyond a first principal component of global risk proxies (VIX, EBP, VRP, TED, GZ spread).

---

## 10. Clarity, Organization, Presentation

The paper is readable and generally well written, but presentation problems are substantial and would need to be fixed before publication.

**Major:**

1. **No summary statistics table.** This is a significant omission. The reader cannot evaluate any economic magnitude (HFS share distribution, dollar index volatility, origination volumes, PD levels, bid-ask spread levels, fund flow volatility).

2. **Table numbering is broken.** The text refers to "Table 26 in the appendix" for the pre/post-GFC SLOOS split (p. 11), but the appendix table with that content is **Table 24**. The text refers to "appendix table 25" for other loan types (footnote 20), which matches Table 25. Text on p. 14 refers to "table 8" for the secondary-market-reason regression, but that content is in **Table 6**; Table 8 is the secondary market price/liquidity table (which p. 14 also refers to as Table 8). Section 4.2 refers to "Table 27 through 32" — Tables 27–32 exist but the cross-references in §4.2 and §3.2 are inconsistent. Please audit all cross-references.

3. **Table 9 and Table 32 contain a stray row "c1" with coefficient 0 and "(.)" standard errors** — clearly an output artifact that should be removed.

4. **Column labels are inconsistent with text.** In Table 14, the text (p. 21) describes "Columns (3) and (4) show results for loan originations to firms in industries that neither import nor export. Columns (5) and (6) show results for industries with positive imports or exports," but the table note says columns (4)–(5) are the no-trade sample and (6)–(7) the trade sample. Similarly on p. 21 "Columns (2) and (3) include the two interactions terms" conflicts with the table note. Please reconcile.

5. **Table 11 and 22 report no adjusted $R^2$**, while other tables do; be consistent.

6. **Table 12's $R^2$ is reported as "." for the IV column** — either report or omit the row.

7. **Section 3 mixes descriptive and causal claims.** I recommend restructuring: §3 = stylized facts (explicitly descriptive); §4 = mechanism evidence (cross-sectional, with fixed effects, as the centerpiece); §5 = identification attempts and their limitations; §6 = alternative explanations.

**Minor:**

- Several typos: "autogression" (p. 2), "exlusion" (footnote 7), "suprises" (footnote 7), "simliar" (p. 23), "endogeneous" (p. 5), "qualitiative" (footnote 29), "dollar idex" (footnote 15), "appropriateness" usage OK but "orginations" (p. 9), "insure" for "ensure" (p. 28), "behaviour" vs. "behavior" inconsistency (p. 6).
- Figure 3 axis labels are minimal; the units of the IRF should be stated in the figure, not only in the text.
- The abstract states "reduces U.S. banks' corporate loan originations by 10 percent" without noting this is based on 25 quarterly observations for 16 banks; some qualification is warranted.
- Footnote 19's recession definition should be moved to the main text given its importance.
- p. 19: "we will keep working on constructing instruments for the emerging markets dollar index" — this forward-looking statement is inappropriate for a finished paper; either construct the instrument or state the limitation.

---

## 11. Summary of Required Revisions

**Essential:**

1. Remove or fundamentally reframe the Table 12 "full explanation" quantification (§3.4) and the corresponding abstract claim. As currently constructed it is a tautology.
2. Report HAC/Newey-West standard errors in all time-series specifications; address the lagged-dependent-variable inconsistency in SLOOS regressions.
3. Report first-stage F-statistics, weak-instrument-robust (Anderson-Rubin) inference, and over-identification tests for Table 13; report the failed IV results for originations and prices in a table.
4. Add a summary statistics table and report economic magnitudes for all interaction terms.
5. Add a linear-time-trend interaction to Table 10 and drop the out-of-sample threshold extrapolation.
6. Split the Y-14 origination measure into syndicated/leveraged versus non-syndicated originations and show the effect is concentrated in the former. This is the most important missing test.
7. Test whether *primary market spreads* on Y-14 originations rise when the dollar appreciates. A supply-shift story requires this.
8. Replace the contemporaneous "Risky" indicator in Table 9 with a lagged or ex-ante risk measure.
9. Moderate causal language throughout ("is associated with," "is consistent with," rather than "is driven by," "affects").
10. Fix all table cross-references and remove output artifacts.

**Strongly recommended:**

11. Develop the borrower-time fixed effects design (Table 16) into a proper within-borrower (Khwaja-Mian) specification on loan volumes, and make it the centerpiece of the identification.
12. Construct a direct measure of distribution intensity from Y-14 or SNC/DealScan to replace the Y-9C HFS share; run a horse race against other bank characteristics.
13. Report higher-frequency (daily/weekly) lead-lag analysis using LSTA and EPFR data to speak to direction of causality.
14. Report leads and lags of the dollar change as pre-trend/placebo tests.
15. Report the full-sample SLOOS result prominently and discuss why the relationship reverses in recessions.
16. Add a test of whether the dollar survives controlling for a common factor extracted from global risk proxies.
17. Address CLOs explicitly — they are the other major buyer group and their term funding structure has different implications for the mechanism.
18. Discuss substitution to bond markets and, if feasible, test it.
19. Reframe §5 as conjecture, and either drop the mutual-fund scaling exercise or heavily caveat it.

---

## 12. Conclusion

The paper documents a striking and policy-relevant empirical regularity and assembles an unusually rich dataset to explore it. The mechanism proposed — that the migration of loan-holding to non-bank investors has created a new channel from global risk conditions to U.S. corporate credit supply — is plausible, important, and consistent with the pattern of evidence. The alternative-explanations section is a genuine strength.

The paper's central weakness is that its causal claims outrun its identification. The headline time-series results rest on very short samples; the instrument is weak and the exclusion restriction contestable; the "full explanation" decomposition is tautological; and the one design with credible fixed effects rests on a coarse, endogenous, time-invariant interaction. None of this means the paper's story is wrong — I suspect much of it is right — but the paper should either substantially strengthen the cross-sectional identification (items 6, 7, 11, 12 above are the highest-value additions and appear feasible with the data in hand) or substantially moderate its claims and present itself as a careful descriptive contribution documenting a new stylized fact and its likely mechanism.

I would be glad to review a revised version.