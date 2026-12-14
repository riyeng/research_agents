# exp-12 review: COMPLETE

Run: 20261107_022604_15bdd2f1ef
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A clearly structured paper whose credible contribution is a bounded predictive fact. Slack measures improve out-of-sample forecasts of the NFCI nonfinancial-leverage subindex, with honestly reported nulls for the other NFCI components. The headline claims of causal 'seeds sown', imbalance build-up 'across all dimensions', and business-cycle shocks mattering more than monetary policy currently outrun the evidence. The main reasons are:
- an undocumented and apparently inconsistent sign convention for the outcome (footnote 7);
- an undocumented subindex construction;
- bivariate predictive designs read causally;
- an SVAR that does not separate demand from leverage-driven shocks and ranks shocks from a single draw;
- a narrative pillar without a base rate;
- forecast tests lacking benchmark specification, HAC treatment, multiplicity control and head-to-head comparisons.

Novelty: empirical MEDIUM, methodological LOW, theoretical NONE, policy LOW. Insight: LOW. Repair: substantial work within the existing data and design (level 2). Verdict: RESUBMIT, with the paper reframed around a well-documented predictive result for nonfinancial leverage.

## Rationale

Scope of the record. All three reviewers completed PRE, both debate rounds, and POST. Every debate call returned successfully. No issue was retracted. Several issue versions were revised late and received no further peer response: I000005, I000014, I000015, I000017, I000021, I000023, I000026 and I000031 in the debate rounds, and I000013 narrowed only in POST. The record also flags I000013, I000014, I000021, I000023, I000026 and I000031 as late-raised with no response opportunities. Their current versions are therefore less tested, and silence about them is not evidence for or against them. The supplied manuscript text breaks off partway through Section 3.3, at the start of the conditional-forecast discussion. Claims about Section 3.4, Figures 6–9, Table 5 and the Conclusions rest on reviewer quotations that could not be checked directly here. The Introduction's summary of the structural results is visible and is consistent with those quotations. Points checked directly in the visible text:
- Footnote 7.
- The Table 2 Leverage p-values of 0.141 and 0.217.
- The 'negative supply shock' wording in the Introduction.
- The conflicting TED definitions.
- Four lags versus AIC-selected lags.
- The Table 3 and Table 4 ratios and p-values.

Strongest credible contribution. All reviewers agree on a bounded, useful empirical regularity. In recursive pseudo-out-of-sample forecasts over 1980–2017, adding slack measures to a bivariate VAR lowers RMSFE for the NFCI nonfinancial-leverage subindex at 1, 4 and 8 quarters. The ratios run from 0.65 to 0.88, with Diebold-Mariano p-values of 0.01–0.05. There are essentially no gains for the NFCI, ANFCI, Risk, Credit or Leverage. Reporting those null results openly is a real strength. The paper approaches one question three ways: narrative history, reduced-form in-sample and out-of-sample forecasting, and a sign-restricted SVAR with a narrative restriction. The narrative section is candid that the role of expansions 'per se, is less obvious'.

Soundness. The main problems concern interpretation and measurement, not the existence of predictability.

(1) Sign convention of the outcome (I000011, with I000004 and I000025). Footnote 7 states that 'increasing risk, tighter credit conditions, and declining leverage are consistent with tightening financial conditions'. The text nevertheless reads every positive GIRF as an imbalance 'build-up across all dimensions'. The visible text also says nonfinancial leverage 'increases and peaks' in hot periods. The debate sharpened this point (A000001, A000003). Under any single orientation consistent with footnote 7, positive Risk and Credit responses (more risk, tighter credit) and a positive Leverage response cannot all mean an imbalance build-up. Either some series were sign-transformed without disclosure, or the interpretation is applied inconsistently. This is probably a documentation problem. The existence of predictability does not depend on it. It does determine what the headline sign means, and it cannot be resolved from the manuscript. This is a serious, readily verifiable gap.

(2) Construct and construction (I000012, I000003). The NFCI is a financial-conditions index. Its use as a measure of 'imbalances' rests on an uncited 'range of empirical evidence'. The nonfinancial-leverage subindex is described in one line. Its components, frequency, interpolation, vintage and any GDP scaling are not reported, so a mechanical link to the slack measures cannot be ruled out. No one has shown such an artifact. The concern is that the paper offers no way to check.

(3) Causal and directional language (I000002, I000018, I000024). The paper says it 'fills this gap' on the 'causality direction', and the abstract and conclusions use 'seeds sown' and 'spurs'. These claims rest on bivariate Granger tests and forecast gains. The bivariate systems include no policy rate or asset prices, and no reverse-direction test is reported. Reviewers agree that the supported statement is predictive.

(4) Structural identification (I000001, I000016). The demand shock leaves leverage, and the funds rate, unrestricted. No credit or financial shock is identified; it falls into 'Other'. A leverage-driven expansion could therefore satisfy the demand restrictions. A peer noted that the funds rate rises after the median demand shock, which makes the monetary-overlap sub-point less likely. The Data Scientist lowered confidence on I000016 for that reason. The reverse-causality concern in I000001 was untouched by debate. The historical-decomposition ranking of business-cycle against monetary shocks (I000008, I000017, I000029) comes from a single median-target draw. No dispersion is shown across the 3,032 accepted draws, and 68% sets are described as 'significant'. This weakens the claim that the link is 'rooted in factors beyond monetary policy' while leaving qualitative signs possibly intact.

(5) Forecast inference (I000005, I000014, I000026, I000033, I000032). The debate usefully narrowed this cluster. The reviewers converged, through A000002 and two concessions, on the view that the nested-model DM issue is mainly a correctness point and probably conservative. That is reviewer reasoning, and I record it as such. The remaining gaps are:
- No HAC treatment is documented for overlapping h=4 and h=8 errors.
- There are about 54+9 comparisons with no multiplicity discussion.
- The AR benchmark is unspecified.
- No direct slack-versus-spread test is reported, even though Table 4 shows the term and TED spreads also rejecting at h=4 with ratios of 0.75 and 0.80.
- No stability analysis is reported.

I000033 identifies a checkable anomaly: ratios are identical to two decimals across all three slack measures in several cells (NFCI 1.24/1.24/1.24 at h=1 and 1.06/1.06/1.06 at h=4), and some VARs do far worse than the AR (Credit, unemployment gap, h=4: 1.95). This suggests a specification component unrelated to slack. One detail in I000033 should be corrected: the 1.43 at h=8 belongs to the ANFCI unemployment-gap column, not to the NFCI. The point is otherwise unaffected. The originator also concedes that the nonfinancial-leverage ratios do vary across measures at h=4 and h=8. Confidence in I000033 is moderate. A placebo or own-lag benchmark would settle it within the existing design. I000032 notes that gains are largest at h=1 although the in-sample responses peak at 8–12 quarters. Its originator lowered confidence and conceded the two patterns need not conflict, so it is a fair diagnostic request, not an established flaw.

(6) Narrative pillar (I000007, I000015, I000022, I000023). 'Hot' is the union of a positive output gap and a negative unemployment gap. No base-rate share of hot quarters and no episode-inclusion rule are given. The section's own conclusion ('less obvious') is weaker than the abstract's 'typically' and the Introduction's 'common denominator'. The macro-performance commonality is the authors' overlay of CBO gaps, not a finding of the cited histories. The authors themselves describe this evidence as suggestive.

(7) Local inconsistencies (I000009, I000010, I000020, I000028, I000031, I000006/I000019/I000027, I000034). These are verifiable and fixable:
- Leverage p=0.141 and 0.217 in Table 2 contradict 'all dimensions'.
- The Introduction's 'negative supply shock' wording conflicts with the reported cost-push response.
- The TED spread is defined two different ways, and lag selection is described inconsistently.
- Several footnoted robustness claims are asserted without results.
- Figure 5's two-episode conditional forecasts are judged by eye but called 'very well'.
- The Yellen 'markedly and persistently hot with low rates' conjecture is not what a linear slack regressor tests.
- There are citation mismatches.

Novelty. Reviewers agree on the following. Empirical novelty is MEDIUM: a bounded new fact concentrated in one subindex, with informative nulls elsewhere, limited by the documentation gaps above. Methodological novelty is LOW: all tools are standard and cited. Theoretical novelty is NONE: no model, and nothing discriminates among the cited theories (I000030). Policy novelty is LOW: there is a one-sentence macroprudential remark, and nothing links predicted leverage to later distress or tests value beyond existing indicators. The literature-positioning concern (I000021) is moderate. The paper calls the hypothesis a 'well-known narrative' while claiming to fill a gap, and it does not say what the cited credit-boom literature already shows. This argues for a positioning paragraph, not for lower empirical value.

Insight. All three POST assessments rate insight LOW. The paper does not explain why only nonfinancial leverage responds. It does not separate ordinary credit procyclicality from an 'imbalance', and it does not tie the three evidence strands into a mechanism.

Repair scope. All three reviewers assessed level 2: substantial work within the current data and design. That is my judgment too. If the sign or construction checks reversed the reading of the headline, more would be needed. No reviewer considers that likely, but it cannot be excluded from the manuscript.

Verdict. Not ACCEPT: the outcome variable's orientation is undocumented, the headline causal and 'all dimensions' claims overreach, and the structural ranking lacks uncertainty. These go beyond minor edits. Not REJECT: the central predictive regularity is credible, appears robust to the most likely test correction, and can be secured within the existing project. RESUBMIT, with the headline narrowed to a predictive fact about nonfinancial leverage.

## Author letter

Dear authors,

Thank you for a clearly organized paper on an important question. All three reviewers see a credible and useful core finding. Slack measures, including one-sided and growth-based versions, improve pseudo-out-of-sample forecasts of the NFCI nonfinancial-leverage subindex at 1–8 quarters. The same measures do not help forecast the NFCI, ANFCI, Risk, Credit or Leverage. We especially value that you report these null results openly, and that your narrative section is candid that the role of expansions is 'less obvious'. We are asking for a resubmission because the paper's interpretation and headline claims currently go beyond what this evidence supports, and several measurement and inference details need documenting. We believe the required work fits within your current data and design.

The most important point is the sign convention. Footnote 7 says that 'increasing risk, tighter credit conditions, and declining leverage are consistent with tightening financial conditions'. Yet the text reads all positive responses, including those of Risk, Credit and Leverage, as a 'build-up of financial imbalances', and reads nonfinancial leverage as 'increasing' in hot periods. These readings cannot all hold under one orientation. Please state the scale and sign of every series used in Tables 2–4 and Figures 3–9, and any sign transformations. Reconcile the interpretation of each subindex. Please also document the components of the nonfinancial-leverage subindex: frequency, interpolation, vintage, and whether any inputs are scaled by GDP or valued at market prices. Show that the main forecasting result holds for a direct household and business leverage measure. Either support the use of the NFCI as a measure of 'imbalances' with cited evidence, or adjust that language.

Second, please align the language with a predictive design. Bivariate Granger and forecast evidence does not establish that strong performance 'spurs' leverage or that 'seeds are sown'. Report reverse-direction tests in the same VARs, and consider adding the policy rate or other controls. Otherwise describe Sections 3.1–3.3 as predictive throughout. Please also correct 'across all dimensions': Table 2 reports Leverage p-values of 0.141 and 0.217.

Third, on the forecast evaluation:
- Specify the AR benchmark (order and estimator).
- Use Clark–West or Clark–McCracken tests with HAC treatment for the overlapping h=4 and h=8 errors.
- Discuss multiplicity across the roughly 54+9 comparisons.
- Test slack against spreads directly. At h=4 the term and TED spreads also reject, with ratios of 0.75 and 0.80.
- Add subsample stability checks, including excluding the GFC.
- Explain why ratios are identical across the three slack measures in several Table 3 cells (e.g., NFCI 1.24/1.24/1.24 at h=1), and why some VARs do much worse than the AR (Credit, unemployment gap, h=4: 1.95).

A same-prior own-lag BVAR benchmark, a placebo regressor and cumulative squared-error-difference plots would show whether the nonfinancial-leverage gain is specific to slack. Please also define the 'real-time output gap', show the real-time robustness claimed in footnote 3, and say whether the NFCI used is a single full-sample vintage. A brief explanation of why gains are largest at h=1 while in-sample responses peak at 8–12 quarters would help readers.

Fourth, on the SVAR:
- The demand shock leaves leverage unrestricted and no credit shock is identified, so a leverage-driven expansion could satisfy the demand restrictions. Please address this, for example by identifying a financial or credit shock, or by reporting sensitivity to alternative restrictions.
- Discuss the zero-lower-bound period.
- Report the historical decomposition across accepted draws and the size of 'Other', rather than a single median-target draw.
- Avoid calling 68% credible sets 'significant'.
- Correct the Introduction's 'negative supply shock' wording so that it matches the reported cost-push response, and say explicitly that supply-driven leverage increases reflect favourable supply realizations.

Fifth, on the narrative evidence:
- Report the share of quarters classified as 'hot' and compare onset rates in hot and other quarters.
- State inclusion and dating rules, and list hot periods with no disturbance.
- Present the macro-performance commonality as your own overlay of CBO gaps, not as a conclusion of the cited histories.
- Align the Abstract and Introduction ('typically', 'common denominator') with the section's own more cautious conclusion.

Finally:
- Evaluate the Figure 5 conditional forecasts quantitatively over all expansion episodes, against a benchmark.
- Replace 'fills this gap' with a paragraph explaining what the cited credit-boom and financial-cycle literature already shows and what you add.
- Calibrate the Yellen link: a linear slack regressor does not test 'markedly and persistently hot' conditions combined with low rates.
- Fix the TED definition, the lag-order description, the sample-end differences and the citation mismatches (Bordo et al. 2000/2001, Romer and Romer 1989, Riksbank 2014/2015).

We look forward to a revised version built around the nonfinancial-leverage result.

## Revision path

1. Measurement first. Document the sign orientation, units and any transformations of every NFCI series used, and reconcile footnote 7 with all interpretive statements. Document the components of the nonfinancial-leverage subindex: frequency, interpolation, vintage and GDP or valuation scaling. Replicate the headline result with a direct debt-based leverage measure. If the orientation changes the reading of any result, rewrite those interpretations.
2. Forecast inference. Specify the AR benchmark. Use Clark–West or Clark–McCracken tests with HAC treatment for h=4 and h=8, and discuss multiplicity. Test slack against spreads directly. Add subsample and break checks. Add a same-prior own-lag BVAR benchmark, a placebo-regressor VAR and cumulative loss-differential plots, and explain the identical ratios across slack measures. Define the real-time output gap and report the real-time vintage robustness asserted in footnote 3.
3. Direction and language. Report reverse-direction Granger and forecast tests, and add policy-rate controls where feasible. Recast Sections 3.1–3.3 and the abstract and conclusions in predictive terms. Correct 'across all dimensions' using Table 2, and either report the footnoted robustness results or remove the claims.
4. SVAR. Add a credit or financial shock, or sensitivity to alternative restrictions, to address leverage-driven demand. Treat or discuss the ZLB period. Report historical-decomposition uncertainty across accepted draws and the magnitude of 'Other'. Drop 'significant' for 68% sets. Fix the supply-shock description.
5. Narrative. Add the base rate of hot quarters, onset rates in hot versus other quarters, inclusion and dating rules, and hot periods without disturbances. Attribute the commonality to the authors' overlay, and align the headline wording with Section 2 and the Conclusions.
6. Conditional forecasts. Give quantitative point and density accuracy over all expansion episodes against a benchmark, or present Figure 5 as illustrative.
7. Positioning and calibration. Explain what the cited empirical credit-boom literature already shows. Limit the theory claims to consistency with the models, not support for them, and qualify the Yellen and macroprudential remarks. Fix the TED, lag-order, sample and citation inconsistencies.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
The paper combines narrative, reduced-form and structural evidence on an important question. It has a genuine out-of-sample finding: slack improves forecasts of the nonfinancial leverage subindex but not of the other subindexes. The headline claims go well beyond that. 'Seeds of financial imbalances are sown in good times' and 'business cycle shocks are important drivers' are stated as causal and general. The evidence is a bivariate predictive relation for one subindex of a financial-conditions index. The narrative evidence lacks a base rate. The SVAR does not separate business-cycle shocks from leverage-driven demand. The inference has several weaknesses. The index sign convention is ambiguous, and the claim that predicted leverage is an 'imbalance' is never linked to instability. The core predictive finding probably survives, but the causal, structural and policy interpretation needs substantial re-analysis and narrowing within the same project.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper applies existing tools: BVARs with Giannone et al. priors, Pesaran-Shin GIRFs, Diebold-Mariano tests, Banbura et al. conditional forecasts, and Antolin-Diaz/Rubio-Ramirez narrative sign restrictions. Using them together for this question is not a methodological advance. |
| empirical | MEDIUM | The paper documents a bounded empirical regularity: real-time slack measures improve pseudo-out-of-sample forecasts of the NFCI nonfinancial leverage subindex but not of most other subindexes. It also benchmarks slack against standard spreads and offers historical shock decompositions. The facts are useful and somewhat new, but they are narrow and not cleanly identified. |
| theoretical | NONE | There is no model or new theoretical argument. Existing theories (Minsky, Gorton-Ordonez, Bordalo et al.) are cited as motivation, and the paper does not test their mechanisms. |
| policy | LOW | The paper speaks to a live debate (Yellen's warning about running the economy hot) and mentions the countercyclical capital buffer. The evidence does not connect leverage buildup to later financial distress, and the structural result does not isolate overheating. The policy implications are therefore suggestive only. |

Insight: LOW — The question is well motivated, and splitting policy shocks from business-cycle shocks is a sensible way to organize the evidence. Beyond that, the paper does not explain why only nonfinancial leverage responds, how 'hot' differs from ordinary expansion, or what links leverage buildup to instability. The authors' own narrative conclusion that expansions' role is 'less obvious' sits uneasily with the headline.
Repair scope: 2 — The data and design can mostly be kept. Repair requires substantial new work: a financial or credit shock in the SVAR, a regime-dependent 'hot' specification, proper nested-model tests and multiplicity control, fuller reporting of conditional-forecast accuracy, clarification of the index sign and composition, and rewording of causal and 'imbalance' claims.
Revision path: (1) Clarify NFCI sign conventions and subindex composition. Show the result is not a GDP-denominator artifact, for example with alternative leverage measures such as credit-to-GDP gaps, household and firm debt growth, and measures that link to crises. (2) Add a baseline base-rate comparison for the narrative evidence, and tie leverage buildup to later distress or drop the 'imbalance' language. (3) Use Clark-West or Clark-McCracken tests for nested models with HAC errors, control for multiple comparisons across the 54 tests, test slack against spreads directly, and add subsample stability. (4) Report conditional-forecast accuracy over all episodes rather than two hand-picked ones. (5) Add an identified credit or financial shock to the SVAR, fix the overlap between demand and expansionary monetary shocks, handle the zero lower bound, report full posterior uncertainty for the historical decomposition, and stop reading 68% sets as significance. (6) Test hot versus normal expansion nonlinearly. (7) Show the robustness results currently asserted in footnotes. (8) Replace causal language with predictive language unless identification improves.

### Data_Scientist: OK

Verdict: RESUBMIT
The question is relevant and the evidence is multi-pronged. The main out-of-sample result, that slack predicts nonfinancial leverage, is potentially interesting. However, the evidence base has data-construction and measurement problems that bear directly on the headline claim. The NFCI sign convention appears to conflict with the interpretation of the responses. The NFCI is a full-sample-estimated financial conditions index whose nonfinancial-leverage inputs may be cyclical or mechanically tied to output, and its real-time properties are undocumented. The narrative evidence is not benchmarked against the base rate of 'hot' quarters. The forecast evaluation uses inappropriate tests for nested models and many untreated comparisons. The SVAR identification has overlapping demand and monetary-easing patterns, a very low acceptance rate, and an undocumented text–figure inconsistency about the supply shock. Conclusions are phrased causally ('spurs', 'sowing the seeds') on top of predictive and set-identified evidence. These issues are fixable largely within the existing design, so the project remains the same paper but needs meaningful repair.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper applies existing tools: Bayesian VARs, GIRFs, Diebold-Mariano comparisons, conditional forecasts, and narrative sign restrictions. The tools are combined for a new question, but no new technique or inference procedure is introduced. |
| empirical | MEDIUM | The paper documents that economic slack has out-of-sample predictive content specifically for the NFCI nonfinancial-leverage subindex, and compares this with spread-based predictors. It adds a structural decomposition of leverage episodes. This is a bounded but useful set of new facts, with measurement concerns that limit how much weight it can carry. |
| theoretical | NONE | The paper proposes no model or new mechanism. It cites existing theories (Minsky, Gorton-Ordonez, Bordalo et al.) as consistent with its results but does not test channels that distinguish them. |
| policy | LOW | The paper speaks to the 'running hot' debate and to the countercyclical capital buffer. The policy link is asserted in a sentence rather than developed or quantified, and rests on a predictive relationship with measurement caveats. |

Insight: LOW — The finding that nonfinancial leverage is the one dimension where slack helps out of sample is informative. The paper does not explain why this subindex responds while risk, credit and leverage do not. It also does not explain whether the link reflects genuine borrowing behaviour or the mechanical cyclicality of ratio-type or valuation-based inputs. The narrative section concedes that the role of expansions 'per se, is less obvious', so the narrative adds little illumination. The structural section is the most illuminating part but is not tied back to the reduced-form results.
Repair scope: 2 — Most repairs fit within the existing data and design. They include clarifying and fixing the NFCI sign convention, documenting the construction and timing of the subindex, restating the narrative evidence against base rates, correcting the forecast tests (Clark-West or equivalent, multiplicity adjustment, formal slack-versus-spread tests), and adding uncertainty and robustness to the SVAR. Some pieces require substantial re-analysis, such as real-time or vintage versions of the financial index and tighter shock identification. The central finding could change, so the work is more than local rewording.
Revision path: (1) State the NFCI sign convention explicitly and reconcile footnote 7 with the interpretation of positive and negative responses in Sections 3.1-3.4. Document the construction, frequency, interpolation, release timing and revision of the nonfinancial-leverage components, and test whether the result survives in real-time or vintage data and with a non-NFCI leverage measure such as credit-to-GDP, household and firm debt, or a debt measure with a non-GDP denominator. (2) Make the narrative evidence comparative by reporting the share of quarters classed as 'hot' and the share of disturbance onsets in hot versus non-hot quarters, with a stated episode-inclusion rule, per-episode and per-measure classification, and treatment of the 1982 episode, which began in a recession. (3) Replace the Diebold-Mariano tests for nested models with Clark-West or equivalent, account for multiple comparisons, report the AR benchmark specification and sub-sample stability, and formally test slack-based versus spread-based forecasts. (4) Add controls (policy rate, credit growth or expectations) to the reduced-form VARs, or soften causal language. (5) Strengthen the SVAR by addressing overlap between demand and monetary-easing sign patterns, the zero-lower-bound period, the low acceptance rate (3,032 of 3,750,000 draws), and the prior-dependence of sign-restricted posteriors. Report historical decomposition uncertainty across accepted draws and the size of the 'Other' component. (6) Correct the internal inconsistencies (supply shock sign, lag order, TED definition, 'all dimensions') and evaluate the conditional forecasts quantitatively.

### Historian: OK

Verdict: RESUBMIT
The project asks a reasonable question and the central out-of-sample result for nonfinancial leverage is a credible, bounded finding. Several headline claims outrun the evidence. (a) The research-gap claim is not reconciled with the authors' own cited empirical literature. (b) The narrative evidence is attributed to sources that emphasize other causes, uses no base rate, and is inconsistent about whether onsets fall in or follow hot periods. (c) A directional claim is made without testing the reverse direction. (d) The dependent variable is a financial conditions index whose sign convention and construction are not clarified. (e) Forecast inference uses DM tests for nested models, and the claims conflict with Table 2 on the Leverage subindex. (f) The intro misdescribes the supply-shock result. None of this destroys the contribution, but the paper needs meaningful revision and narrower claims.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The toolkit is entirely off the shelf: BVAR with data-driven priors, Pesaran-Shin GIRFs, Diebold-Mariano tests, Bánbura et al. conditional forecasts, Stock-Watson one-sided gaps, and Antolín-Díaz and Rubio-Ramírez narrative sign restrictions. The only new element is applying them to NFCI subindexes. The narrative restriction is a single sign restriction at 1979Q4. |
| empirical | MEDIUM | The paper documents a specific, bounded fact: slack improves out-of-sample forecasts of the NFCI nonfinancial-leverage subindex at all horizons, whereas it does not for the other subindexes, and it beats spread-based predictors. It also compiles a table of episodes. Measurement and identification concerns limit how far this advance goes. |
| theoretical | NONE | No model or new mechanism is developed. Existing theories (Minsky, Gorton-Ordonez, Bordalo et al., Cao-L'Huillier) are cited as consistent with the findings, but nothing discriminates among them. |
| policy | LOW | The policy implication is a single sentence suggesting the relationship 'may be desirable' to consider for the countercyclical capital buffer. There is no analysis of its incremental value over existing indicators, nor of costs. |

Insight: LOW — The organizing idea is clear and the data work is well-motivated. However, the paper does not explain why nonfinancial leverage, and not the other imbalance dimensions, responds to slack. It also does not say which theoretical mechanism the evidence favours, and it does not reconcile the narrative section (which finds the role of expansions 'less obvious') with the headline claim.
Repair scope: 2 — The repairs fit within the current data and design. They include documenting the NFCI sign convention and construction, adding a reverse-direction and nested-model-appropriate inference exercise, quantifying narrative base rates, adding uncertainty to the historical decompositions, repositioning against the cited empirical literature, and tempering causal and policy language. Together this is more than local rewording but does not require a new design.
Revision path: (1) Reposition the contribution against the already-cited empirical literature (Schularick-Taylor, Claessens et al., Borio, Drehmann et al., Reinhart-Rogoff, Gorton-Ordonez, Mian-Sufi) and state what is new, dropping 'fills this gap'. (2) Reconcile the narrative with the headline: state the coding protocol, give base rates of shaded versus unshaded time, separate 'preceded by' from 'onset within', and report episodes outside shading. (3) Document the NFCI sign convention (footnote 7 versus the interpretation of positive responses as build-up), the constituents of the nonfinancial leverage subindex, any mechanical overlap with GDP, and the full-sample estimation of the index. Justify NFCI as an imbalance measure with citations, and consider direct credit-gap or debt-to-GDP measures. (4) Test the reverse direction (leverage to slack) in the same bivariate VARs, and soften causal language. (5) Use nested-model-appropriate forecast tests, discuss multiple comparisons, and correct claims that conflict with Table 2 for Leverage. (6) For the conditional forecasts, provide quantitative accuracy measures and a non-selected set of episodes. (7) For the SVAR, correct the contradictory description of supply-shock effects, report the uncertainty of the historical decompositions across accepted draws, and be explicit about what 'business cycle shocks' represent. (8) Fix the citation errors (Bordo et al. 2000/2001, missing Romer and Romer 1989, Riksbank 2014/2015, Adrian-Liang venue, Romer 2013) and align the sample claims with the 1971-73 start.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
The paper asks an important question and produces a credible, bounded finding. Slack measures improve pseudo-out-of-sample forecasts of the NFCI nonfinancial-leverage subindex, large nested-test gains survive likely corrections, and the null results for other subindexes are reported honestly. The headline claims go beyond that. The design is predictive and bivariate, the SVAR does not separate business-cycle shocks from credit or leverage-driven demand, and the narrative evidence has no base rate. The outcome variable's sign orientation and construction are undocumented and appear inconsistent in the text. Several 'all dimensions' and robustness statements are contradicted by or absent from the tables. The nested-model DM issue is probably conservative and so does not threaten the leverage result. The remaining inference gaps (HAC treatment, multiplicity, benchmark specification, a head-to-head spread test, stability) and the sign/construction ambiguity do threaten how the result is read. Most repair is feasible with the current data and design, so the project remains the same paper after a resubmit.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper combines existing tools: Giannone et al. BVAR priors, Pesaran-Shin GIRFs, Diebold-Mariano comparisons, Banbura et al. conditional forecasts, and Antolin-Diaz/Rubio-Ramirez narrative sign restrictions. No new estimator, test or identification device is proposed. The application to this question is new, but the toolkit is not. |
| empirical | MEDIUM | The paper documents a bounded new fact: real-time slack measures lower pseudo-out-of-sample RMSFE for the NFCI nonfinancial-leverage subindex at 1, 4 and 8 quarters (ratios 0.65-0.88). The same measures give no gains for most other NFCI components, and slack also compares favourably with term, TED and EBP spreads. The question is important and the negative results for other subindexes are informative. The value is limited by an undocumented sign convention and construction of the outcome, a predictive-only design, and unreported attribution of the gains. The structural HVD adds suggestive but weakly identified facts. |
| theoretical | NONE | There is no model or new mechanism. Minsky, Gorton-Ordonez, Bordalo et al. and Cao-L'Huillier are cited as motivation. Nothing in the evidence discriminates among their channels. |
| policy | LOW | The paper engages the 'running hot' debate (Yellen 2017) and mentions the countercyclical capital buffer. The analysis does not test overheating intensity or persistence, and it does not link predicted leverage to later distress or losses. It does not show that slack adds information beyond existing indicators. The policy message is suggestive only. |

Insight: LOW — Splitting business-cycle shocks from monetary shocks is a sensible way to organise the evidence. Showing that the effect is concentrated in nonfinancial leverage is informative. The paper does not explain why only this subindex responds, how it differs from ordinary credit procyclicality, or why the gains are largest at one quarter while the GIRF peaks at 8-12 quarters. The narrative section concedes that the role of expansions is 'less obvious', which sits uneasily with the headline. The three evidence strands are not tied together into a mechanism.
Repair scope: 2 — The data and the three-part design can be kept. Repair needs substantial work within them. This includes documenting the NFCI sign convention and subindex construction, and checking the result with an alternative leverage measure. It also includes base-rate evidence for the narrative, proper nested-model inference with HAC and multiplicity control, and a direct slack-versus-spread test. A placebo or own-lag benchmark and a loss-differential plot are needed. The SVAR needs a financial-shock or reverse-causality check and posterior uncertainty for the HVD. The causal and 'imbalance' language must be narrowed. The central out-of-sample result probably survives, so this is not a different paper.
Revision path: (1) State explicitly the scale, units and sign orientation of every NFCI subindex used, and reconcile footnote 7 with the 'positive = build-up' readings in the Introduction, Section 3.1 and Section 3.4. Document the nonfinancial-leverage components, frequency, GDP scaling and vintage. Show the result with a direct leverage measure such as credit-to-GDP or household and firm debt. (2) Report the AR benchmark order and estimator and use Clark-West/Clark-McCracken tests with HAC treatment for h=4 and 8. Add a multiplicity discussion covering all 54 + 9 tests. Test slack-VAR against spread-VAR directly. Add a placebo or own-lag BVAR benchmark, a cumulative squared-error-difference plot and subsample stability checks, including excluding the GFC. Explain why gains are largest at h=1 given the 8-12 quarter GIRF peak. (3) Test the reverse direction (leverage to slack) in the same VARs, and add policy-rate or other controls. Otherwise restate Sections 3.1-3.3 as predictive. (4) For the SVAR, address overlap between demand shocks and credit/leverage-driven activity, for example by identifying a financial or credit shock or adding sensitivity to alternative restrictions. Treat the ZLB period and report HVD uncertainty across accepted draws, with the size of 'Other'. Do not call 68% sets 'significant'. (5) Give the narrative evidence a base rate (share of 'hot' quarters, onset rates in hot versus other quarters) and an episode-inclusion rule. Attribute the macro-performance link to the authors' own overlay, not to the cited histories. (6) Report quantitative accuracy for the conditional forecasts over all expansion episodes. (7) Correct 'across all dimensions' against Table 2, the supply-shock description, lag-order statements, and the footnote robustness claims by showing the results. Calibrate the 'seeds of imbalances' and policy claims to 'slack predicts the nonfinancial leverage subindex'.

### Data_Scientist: OK

Verdict: RESUBMIT
The question is relevant, and the finding that real-time slack improves forecasts of the NFCI nonfinancial-leverage subindex is a credible and bounded contribution. It is the one result that survives across the three slack measures and the horizons. The p-values are mostly 0.01-0.05, and a nested-model correction would probably not reverse them. The headline interpretation goes well beyond it. The outcome variable's sign convention is stated inconsistently (footnote 7 versus the reading of responses), and its composition and vintage are undocumented. The narrative pillar has no base rate or inclusion rule. The forecast evidence lacks a documented benchmark, multiplicity treatment, a direct slack-versus-spread test and a stability check. The SVAR rests on one chosen draw and loosely separated shocks. Language is causal ('spurs', 'seeds are sown') on top of predictive evidence, and the claim 'across all dimensions' conflicts with Table 2. These are mostly repairable within the existing data and design, so the verdict is resubmit and not reject. Several issues concern documentation of the data, so the severity of the sign and construction issues depends on facts the manuscript does not provide.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | All tools are standard and cited from prior work: Giannone-Lenza-Primiceri BVARs, Pesaran-Shin GIRFs, Diebold-Mariano tests, Banbura et al. conditional forecasts, Stock-Watson one-sided gaps, and Antolin-Diaz and Rubio-Ramirez narrative sign restrictions. The combination is applied to a new question, but there is no new technique, test or data construction. |
| empirical | MEDIUM | The paper documents a bounded, useful fact: real-time slack measures improve pseudo-out-of-sample forecasts of the NFCI nonfinancial-leverage subindex (RMSFE ratios 0.65-0.88) but not of the NFCI, ANFCI, Risk or Credit (Leverage is mostly at or above 1). The slack-based gains are larger than those from three spreads at short horizons. It adds a shock decomposition and a compiled episode table. The provenance and sign of the outcome series are undocumented, and the gains are not tested against a clean benchmark, which limits how far the fact can be trusted. |
| theoretical | NONE | No model or mechanism is developed. The paper cites Minsky, Gorton-Ordonez, Bordalo et al. and Cao-L'Huillier as consistent with its results, and no test discriminates among them. |
| policy | LOW | The paper links its results to Yellen's warning about running the economy hot and mentions the countercyclical capital buffer. The policy remark is one sentence. 'Hot' is measured as any positive gap, not persistent overheating combined with low rates. The paper never shows that predicted leverage build-ups precede distress. |

Insight: LOW — The organizing question is clear, and separating business-cycle shocks from monetary shocks is a sensible way to structure the evidence. The paper does not explain why only the nonfinancial-leverage subindex responds out of sample. It does not say whether that reflects genuine borrowing or mechanical cyclicality in the index's inputs. It does not reconcile the narrative section's own statement that the role of expansions is 'less obvious' with the headline claim. It does not tie the reduced-form and structural results together, or link leverage build-ups to instability.
Repair scope: 2 — The design can largely be retained. The repair needs substantial work within it: document the NFCI sign and subindex construction (components, frequency, timing, vintage); run placebo and own-lag-BVAR benchmarks and a loss-differential decomposition; use proper nested-model tests with HAC errors, multiplicity control and direct slack-versus-spread comparisons; report base rates for the narrative evidence; report uncertainty for the historical decomposition; and narrow the causal and 'imbalance' language. If the sign or construction check changes the headline, more would be needed, but this is not clearly the case.
Revision path: (1) State the sign orientation and units of every NFCI subindex used. Reconcile footnote 7 with the reading of positive responses as leverage build-up in Sections 3.1-3.4 and the Introduction. List the nonfinancial-leverage components, their frequency, interpolation, timing and GDP scaling, and replicate the main result with a direct debt-based leverage measure (for example, household and firm debt-to-GDP or credit gaps). (2) Document the vintage of the NFCI and of the real-time predictors, and show the real-time robustness claimed in footnote 3. (3) Specify the AR benchmark. Add an own-lag BVAR benchmark with the same prior, a placebo regressor, and a cumulative squared-error-difference plot. Explain why the ratios agree across slack measures in many cells. Use Clark-West or Clark-McCracken tests with HAC errors for the overlapping horizons. Address the roughly 54+9 comparisons. Test slack against spreads directly and add subsample stability. (4) Make the narrative evidence comparative: report the share of 'hot' quarters, the onset rate in hot versus other quarters, and a stated episode-inclusion rule. Say that the macro-performance commonality is the authors' overlay, not a finding of the histories. (5) Add reverse-direction tests and controls such as the policy rate, or soften causal language to predictive language throughout. Reconcile 'across all dimensions' with Table 2. (6) Evaluate the conditional forecasts quantitatively over all expansion episodes with an AR-conditional benchmark. (7) In the SVAR, report sensitivity to the restrictions, the ZLB period and the low acceptance rate. Report historical-decomposition uncertainty across accepted draws and the size of 'Other'. Correct the supply-shock wording. (8) Fix internal inconsistencies (TED definition, lag order, sample ends) and citation mismatches, and reposition the contribution against the cited empirical credit-cycle literature.

### Historian: OK

Verdict: RESUBMIT
The central finding is credible and bounded: slack carries out-of-sample predictive content for the NFCI nonfinancial-leverage subindex, and not for most other dimensions. The debate has narrowed several inferential worries. The nested-model DM distortion is probably conservative, so it is a correctness and documentation point. The multiplicity count is 54 tests, not 18. My own lineage concerns remain. The research-gap claim is overstated against the paper's own 'well-known narrative' language and the empirical credit-boom literature it cites. The narrative pillar is attributed to histories that stress other causes, and it has no base rate or coding rule. The causal 'sown/spurs' language rests on one-directional predictive evidence. The Yellen conjecture is tested only in a diluted linear form. The sign convention and composition of the key outcome variable are unresolved, as other reviewers also stress. These issues require re-framing and supplementary analysis, not a different paper. The right outcome is resubmission with narrower, better-attributed claims.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | All tools are taken from existing work: Giannone et al. priors, Pesaran-Shin GIRFs, DM tests, Banbura et al. conditional forecasts, Stock-Watson one-sided gaps, and Antolin-Diaz/Rubio-Ramirez narrative sign restrictions with Fry-Pagan median target. The only new element is the application to NFCI subindexes. The single 1979Q4 restriction is a standard choice, not a new technique. |
| empirical | MEDIUM | The paper documents a bounded new fact. Real-time slack measures improve pseudo-out-of-sample forecasts of the NFCI nonfinancial-leverage subindex at 1, 4 and 8 quarters. They do not improve forecasts of the overall NFCI or most other subindexes. For nonfinancial leverage they also compare favorably with the term, TED and EBP spreads. A dated episode table and a shock decomposition add to this. Under footnote 7's convention, the direction of the reported effect is unclear. The AR benchmark is undocumented and the ratios are suspiciously similar across slack measures. The construct is a financial-conditions subindex, not a validated imbalance measure. These points limit the advance. |
| theoretical | NONE | No model or mechanism is developed. Minsky, Gorton-Ordonez, Bordalo et al. and Cao-L'Huillier are cited as consistent with the findings. No test discriminates among their channels or from a plain financial-accelerator story. |
| policy | LOW | The paper engages a live debate, Yellen's warning about running the economy hot, and mentions the countercyclical capital buffer. The policy remark is one sentence. The measured object (any positive gap, linear) differs from Yellen's 'markedly and persistently hot with low rates'. There is no link from predicted leverage to later distress and no incremental-value test against existing indicators. |

Insight: LOW — Separating business-cycle shocks from monetary shocks is a sensible way to organize the evidence. The finding that only nonfinancial leverage is out-of-sample predictable is informative. The paper does not explain why only this subindex responds. It does not separate a genuine borrowing channel from a mechanical or procyclical index construction. It does not say which theory the evidence favors, or why a leverage rise is an 'imbalance' and not ordinary procyclicality. The narrative section's own conclusion, that the role of expansions is 'less obvious', is not reconciled with the headline.
Repair scope: 2 — The data and design can be kept. The repair needs substantial work within the existing design: a positioning paragraph against the cited empirical literature; a narrative base rate and episode-coding protocol; a clear NFCI sign and composition statement; reverse-direction tests; nested-model tests with HAC treatment, multiplicity control and benchmark documentation; and uncertainty for the historical decomposition. The headline and policy language must be narrowed. This is more than local rewording but does not require a new paper.
Revision path: (1) Replace 'fills this gap' with a positioning paragraph. State what Schularick-Taylor, Claessens et al., Borio, Drehmann et al. and Reinhart-Rogoff already show about booms and leverage, and say that the paper's contribution is an out-of-sample test concentrated in one subindex. Reconcile the 'much less is known' wording with the Conclusions' 'well-known narrative'. (2) Present the narrative section as the authors' own overlay of CBO gaps on a dated episode list, not as a finding of the cited histories. Report the share of 'hot' quarters, onset rates in hot versus other quarters, an explicit inclusion and dating rule, and the shaded periods with no disturbance. Align the Abstract and Introduction with the Conclusions' narrower statement. (3) State the sign convention of every subindex, reconcile footnote 7 with the reading of positive and negative responses, and list the components of the nonfinancial leverage subindex. Check robustness to a direct leverage measure not scaled by GDP. Support the NFCI-as-imbalance claim or drop the 'imbalance' wording. (4) Report reverse-direction tests (does leverage predict slack?) and replace 'spurs' and 'seeds' with predictive language unless identification improves. (5) Use Clark-West or Clark-McCracken tests with HAC treatment for overlapping errors. Report the AR order and estimator, a multiplicity discussion, a direct slack-versus-spread test, and subsample stability. Include a placebo or own-lag benchmark to explain the near-identical ratios across slack measures. Correct the 'across all dimensions' claim against Table 2, and show the footnote robustness results. (6) Evaluate the conditional forecasts quantitatively over all hot episodes against an AR-conditional benchmark. (7) Show the distribution of the historical decomposition across accepted draws and the size of 'Other'. Fix the supply-shock wording in the Introduction. Qualify the Yellen link: linear slack is not 'markedly and persistently hot', and the policy rate is absent from the bivariate VARs. (8) Fix the citation mismatches: Bordo et al. 2000/2001, the missing Romer and Romer (1989), and Riksbank 2014/2015. Align the stated 1960s/60-year scope with the 1971-73 quantitative start.

## Current issue record

### I000001 / version 1

Originator: Econometrician; stance: MAINTAIN
The SVAR does not identify a business-cycle shock that is separate from leverage or credit shocks. No financial or credit supply shock is identified; it falls into 'Other'. The demand shock is defined only by positive GDP, deflator and commodity-price responses on impact. Leverage and the fed funds rate are unrestricted. A credit or leverage expansion that raises GDP and prices would satisfy these restrictions, so the finding that 'demand shocks raise leverage' can reflect reverse causality from leverage to activity. The demand and expansionary monetary patterns also overlap. The loosening monetary shock (FFR down, prices up, GDP up) shares its price and GDP signs with the demand shock, whose FFR response is unrestricted, so the two are separated only through weak narrative restrictions. The claims that business-cycle shocks drive leverage and that the predictive link is 'rooted in factors beyond monetary policy' are therefore not identified.
The model cannot tell a boom that causes more borrowing from a borrowing surge that causes a boom, so it does not show that good times drive leverage.
Severity: 7.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000002 / version 1

Originator: Econometrician; stance: MAINTAIN
Predictive evidence from bivariate VARs is interpreted causally. The paper speaks of the 'causality direction from strong economic performance to financial instability' and of an 'increase in the output gap' leading to imbalances. Generalized IRFs (Pesaran-Shin) are not structural, and Granger causality and forecast gains do not establish that slack drives leverage. The systems omit the policy rate, asset prices and other state variables. They use two-sided CBO gaps that embed ex post information, and the literature the authors cite reports financial-to-real feedback. The results in Sections 3.1-3.3 are conditional correlations or predictive content.
Showing that one series helps forecast another does not show that it causes it.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
The NFCI and its subindexes are measures of financial conditions, not validated measures of financial imbalances. The paper offers only an uncited assertion that 'a range of empirical evidence' links the NFCI to stability risks. Rising leverage in an expansion may be ordinary credit procyclicality. The paper never shows that predicted nonfinancial leverage buildups precede crises, losses or busts. Out-of-sample support exists for one subindex only. NFCI, ANFCI, Risk, Credit and Leverage show no gains, with most RMSFE ratios at or above 1. The supported conclusion is that slack predicts the nonfinancial leverage subindex. 'Seeds of financial imbalances sown in good times' and the 'running hot' policy inference go further than that.
The paper shows that borrowing indexes rise after strong growth, not that dangerous financial imbalances are being sown.
Severity: 6.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
Measurement and sign interpretation of the key outcome variable is unclear. Footnote 7 says 'declining leverage [is] consistent with tightening financial conditions', implying a convention in which a higher index means less leverage. The text nevertheless reads positive responses as leverage and imbalance buildup. The SVAR reads a negative response to monetary tightening as leverage building up under loosening. The composition of the nonfinancial leverage subindex is not documented. If it contains debt-to-GDP or income ratios, GDP appears in the denominator, which could produce mechanical co-movement with the slack measures. The index is also a full-sample PCA of revised series, so the pseudo-real-time exercise is not truly real time for the outcome.
It is unclear whether a higher index means more or less borrowing, and the index may be mechanically tied to GDP.
Severity: 6.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000005 / version 2

Originator: Econometrician; stance: MAINTAIN
Inference in the out-of-sample comparison is incompletely documented and the comparative claims are overstated. (a) The VAR nests the AR, so Diebold-Mariano normal critical values are not the correct reference. Clark-West or Clark-McCracken should be used, although for recursive nested comparisons the DM distortion is usually conservative and so understates the significance of the large nonfinancial-leverage gains. (b) The p-values are not documented as HAC-robust for the overlapping 4- and 8-quarter errors, which is the direction in which they could be too small. (c) About 54 comparisons (6 indices x 3 slack measures x 3 horizons) are made, and the finding is highlighted for the one subindex that works, with no multiplicity discussion. (d) No subsample stability analysis is provided, so a single 1980-2017 window including the GFC could drive the result. (e) The claim that slack is 'superior' to spreads rests on separate ratios against the AR, with no direct slack-versus-spread test. At h=4, slack ratios are 0.69-0.74 versus 0.75 for the term spread and 0.80 for TED, and at h=8 they are 0.84-0.88 versus 0.91 and 0.93, so differences are small and untested.
The forecast tests are not documented or corrected for the many comparisons run, and the claim that slack beats other predictors is not tested head-to-head. The correction for nested models probably does not reverse the headline result.
Severity: 4.5; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000006 / version 1

Originator: Econometrician; stance: MAINTAIN
The 'conditional forecast' evidence in Figure 5 is weak. Forecasts are conditioned on the realized output-gap path up to one year ahead, which is not out-of-sample for the slack input. Only two hand-picked episodes are shown. No accuracy statistics, density forecast scores or calibration are reported. The claim that 'both the point and density forecasts capture the actual evolution... very well' rests on visual inspection. The text itself notes the forecast for the pre-GFC episode only 'correctly predicts the direction'.
The 'forecast works well in hot periods' result is a picture of two episodes, built using the future path of GDP.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Econometrician; stance: MAINTAIN
The narrative evidence in Figure 1 lacks a base rate. 'Hot' periods are defined as output gap > 0 or unemployment gap < 0 (a union of two ex post, two-sided CBO measures), which can cover a large share of quarters. Finding that disturbance onsets fall within shaded areas is uninformative without comparing the share of shaded time. The episode list is author-assembled and includes foreign or external crises (Latin American, Mexican, Asian, Euro area). Several onsets coincide with tightening or recession (1974, 1982), and the 2005-2007 growth rate was only about 2 percent. The narrative section's own conclusion is that the role of expansions 'per se is less obvious'. The narrative covers 1960 onward, while the quantitative work starts around 1971-1973.
Showing that crises start in booms means little if most years count as booms.
Severity: 4.5; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
Inference and reporting in the SVAR are weak. The paper calls responses 'significant' based on 68% HPD sets. Only 3,032 of 3.75 million draws (0.08%) are accepted, so the posterior is heavily shaped by the sign and narrative restrictions and the prior over rotations. The authors describe the sets as reflecting 'model uncertainty' without clarifying whether reduced-form parameter uncertainty is included. The historical decomposition uses a single draw selected by the median-target method, with no uncertainty bands. Its conclusions about the relative size of demand, supply and monetary contributions (for example, a smaller demand role pre-GFC and a large monetary role pre-GFC) are therefore not quantified. A 1971-2019 constant-parameter system includes the zero lower bound period with an unmodified FFR, and a single narrative restriction (1979Q4) is imposed on a regime-change episode.
The structural conclusions about which shocks matter most come from one chosen model draw, and wide-ranging uncertainty is described as significance.
Severity: 5.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Econometrician; stance: MAINTAIN
The structural results are summarized inconsistently, and the supply-shock mechanism does not match the overheating hypothesis. The introduction says leverage increases following a 'negative supply shock'. Figure 6 and its discussion show that leverage falls after a cost-push (output-reducing) shock. The leverage rise attributed to supply shocks must therefore come from favorable supply developments, which is a different mechanism from the demand-pressure 'overheating' in the Yellen quote. Grouping demand and supply as 'business cycle shocks' blurs this distinction in the conclusion that business-cycle shocks are non-trivial drivers.
The text says one thing about supply shocks and leverage in the introduction and another in the results, and good supply news is not the same as an economy running hot.
Severity: 3.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: Econometrician; stance: MAINTAIN
Several robustness and specification claims are asserted but not shown, and some specification details are inconsistent. Footnote 3 asserts robustness to alternative measures, lag orders and real-time vintages. Footnote 12 asserts similar results for a sample ending in 2007Q4. Footnote 8 omits the unemployment-gap and GDP-growth GIRFs. Granger p-values use an AIC lag order, while the bivariate VARs are described as having four lags and being estimated with Bayesian shrinkage. The abstract and conclusions say all dimensions of the NFCI respond in sample, yet Table 2 shows Leverage with p=0.141 and 0.217 for two of three slack measures. Persistent series in levels raise a concern about Granger test asymptotics, which is not addressed.
Key robustness claims are not backed by reported results, and one 'all dimensions' claim is contradicted by the paper's own table.
Severity: 3.0; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The sign convention of the NFCI subindex used as the 'financial imbalance' measure is internally inconsistent. Footnote 7 states that 'declining leverage [is] consistent with tightening financial conditions', which implies that a higher NFCI-type value corresponds to lower leverage. Yet positive impulse responses to slack are read as a build-up of leverage, and Section 3.4 reads a negative response of the nonfinancial leverage index to a tightening shock as 'nonfinancial leverage builds up in response to monetary loosening'. Either the series was sign-flipped without disclosure, or the interpretation of the main reduced-form and structural results is reversed. The manuscript never states the scale, sign orientation or units of the series used.
It is unclear whether a higher value of the leverage index means more or less debt. If the index runs the opposite way from how the authors read it, the main finding would be backwards.
Severity: 7.0; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The NFCI and its nonfinancial-leverage subindex are used as the measure of financial imbalances with little validation of construct or provenance. The NFCI is a principal-component index of 105 series designed to measure financial conditions, not imbalances. The nonfinancial-leverage block is described only as 'leverage measures of households and nonfinancial firms'. The manuscript does not document the underlying components, their frequency (such components are plausibly quarterly), interpolation to the series' frequency, release lags, or whether they are scaled by GDP or by equity or asset values. If so, the output-gap and growth predictors would be mechanically related to the target through denominators or procyclical valuations. The 1971Q1 start also raises the question of how the composition of the index changes with data availability. The quantitative sample begins around 1971-73, while the narrative claims cover the 1960s. Without this, the predictive result may reflect index construction rather than the economic relationship.
The 'leverage' series is a statistical index built from many underlying series, and the paper does not explain what goes into it. Part of the link to GDP growth could be an artifact of how it was built.
Severity: 6.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000013 / version 2

Originator: Data_Scientist; stance: NARROW
The real-time status of the pseudo-out-of-sample exercise is under-documented. Tables 3-4 use 'real-time output gap' and 'real-time unemployment gap', but the construction is described only as a Stock-Watson style one-sided exponentially weighted full-utilization value for the unemployment rate and GDP growth. It is not stated how the real-time output gap is formed or whether GDP and unemployment data are real-time vintages. Footnote 3 claims robustness to real-time vintages for real activity but reports no results. The NFCI target is a revised, full-sample principal-components index with undocumented vintage. This affects the AR and the VAR equally in principle, but could favor the VAR if the index's inputs or weights carry information correlated with the slack predictors. The conditional forecast in Figure 5 conditions on the realized output-gap path.
The paper calls the forecast test 'real-time' but does not clearly explain how the slack measures were built or whether the data are as they would have been known then. The effect on the main result is uncertain.
Severity: 4.8; confidence: 4.2
Late: True; later valid response opportunities: 0

### I000014 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The forecast evaluation is under-documented, and its comparative claims are not formally tested. (i) The VAR nests the AR, so Clark-West or Clark-McCracken is the appropriate test. The DM normal approximation is probably conservative here, so this is a correctness point and not a threat to the nonfinancial-leverage gains. (ii) The p-values are not documented as HAC-robust for the overlapping 4- and 8-quarter errors, which is the direction in which they could be too small. (iii) Table 3 has about 54 VAR-vs-AR comparisons (6 targets x 3 slack measures x 3 horizons), and Table 4 adds 9 more, with no multiplicity discussion. The headline rests on the one target that works. (iv) The AR benchmark's lag order and estimator for a highly persistent index are not reported, which matters for a 35% one-quarter RMSFE reduction (ratio 0.65). (v) The claim that slack beats spreads, including 'uniformly at all horizons', rests on separate ratios against the AR and is not tested directly. The unemployment-gap p-value at h=1 is 0.05. (vi) There is no sub-sample or break analysis, although the sample spans regime changes. The evaluation sample ends in 2017Q4 while data run to 2019.
The forecast tests are not documented or corrected for the many comparisons run, the benchmark model is not described, and the claim that slack beats other predictors is not tested head-to-head. The mismatch in test type probably does not reverse the headline gain.
Severity: 4.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000015 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The narrative evidence that disturbances 'typically occur when the economy is running hot' has no base rate and no transparent selection rule. 'Hot' is the union of a positive output gap or a negative unemployment gap, which can cover a large share of quarters. The paper does not report the unconditional share of 'hot' quarters, so onsets falling in shaded areas are uninformative without it. The episode list includes foreign episodes (Asian crisis, LTCM, Russia, the euro-area sovereign crisis, the Tequila crisis). It has no stated inclusion criteria, and onset dates come from heterogeneous sources. The manuscript's own text shows episodes that sit uneasily with 'hot economy': the 1974 crisis coincided with a severe recession, and growth averaged only about 2% in 2005-07 and about 2.5% in 1978-80. The authors say 'the role of economic expansions, per se, is less obvious from the narratives' and that they 'do not precisely date the start of the buildup'. The narrative therefore cannot carry the 'common denominator' claim stated in the abstract and introduction.
Showing that crises mostly start in good times means little if good times cover most of the sample. The list of crises is also chosen without clear rules, and the authors admit the role of booms is not obvious from the histories.
Severity: 5.5; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000016 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The sign-restriction identification of 'business cycle' versus monetary shocks is only weakly separated, and the posterior is dominated by the restrictions. The demand shock (GDP, prices and commodity prices up, federal funds rate unrestricted) shares its sign pattern with a monetary loosening, so the demand-shock effect on leverage may partly capture monetary easing, and the conclusion that business cycle shocks matter 'beyond' monetary policy is not secured. Only 3,032 of 3,750,000 draws (about 0.08%) satisfy the restrictions, so the narrative restriction on a single quarter (1979Q4) and the prior over rotations drive the results. The 'model uncertainty' interpretation of the credible sets is thus really prior-dependent set identification. The system mixes log-levels of GDP and prices with an index and the federal funds rate over 1971-2019 with five lags, and does not address the zero lower bound period, where the policy rate cannot respond as the restrictions assume.
The method may not cleanly tell apart a demand boom from easier monetary policy, and very few model draws survive, so the restrictions rather than the data may produce the results.
Severity: 6.0; confidence: 4.6
Late: False; later valid response opportunities: 4

### I000017 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The historical decomposition in Figure 9 supports the claim that business-cycle shocks are 'more important contributors' than monetary policy shocks. It uses a single draw chosen by the Fry-Pagan median-target method. No uncertainty across the 3,032 accepted draws is shown, and the size of the 'Other' component is not quantified. Episode-specific attributions (for example supply shocks in the early 1980s and pre-GFC, demand shocks in the late 1980s) are read from one draw. The median-target draw is a device for making contributions sum to the data, not a posterior summary. The ranking of monetary versus business-cycle contributions is therefore not established with any measure of its precision.
The conclusion about which shocks matter most for leverage build-ups rests on one chosen model draw, with no measure of how uncertain it is.
Severity: 5.0; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000018 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The paper uses causal and mechanistic language ('seeds ... sown', 'spurs the build-up of nonfinancial leverage', 'running the economy too hot can indeed be a harbinger') on the basis of bivariate Granger and forecast evidence and set-identified sign restrictions. The bivariate VARs include no policy rate, credit supply, asset prices or expectations, so omitted variables could drive both the gap and leverage. Predictive content, particularly where leverage is a slow-moving stock responding to past growth, does not establish that expansions cause imbalances. The out-of-sample evidence supports only one of six financial dimensions, yet the abstract says in-sample links hold 'across all dimensions'. In Table 2, the Leverage subindex has p=0.141 and 0.217 for two of three slack measures. The findings would be better described as a predictive association concentrated in nonfinancial leverage.
The evidence shows that growth helps predict later debt, not that growth causes it. The claims about causes and about all aspects of financial imbalances go further than the results.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000019 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The conditional forecast exercise (Figure 5) is evaluated only visually, on two hand-chosen episodes 'at the edge of period of economic expansion'. It conditions on the realized output gap path. No point or density scoring (RMSFE, log scores, coverage) or comparison to an unconditional or AR-based conditional forecast is provided. The introduction nevertheless states that 'both the point and density forecasts ... capture the actual evolution ... very well' and calls this 'more substantial evidence'. Conditioning on the realized gap, possibly the two-sided measure, gives the model information about future activity that is not available ex ante, and selecting episodes where leverage rose in expansions favors the hypothesis. The exercise cannot support strength claims.
The forecast charts for two chosen episodes are judged by eye, with no scores and no comparison benchmark, so they cannot show that the link is 'strong'.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000020 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Several statements are internally inconsistent or under-documented. (i) The introduction says leverage increases 'following a positive demand, negative supply shock', but Section 3.4 and Figure 6 report that leverage responds negatively to a cost-push (negative supply) shock. (ii) Section 3.1 says the bivariate VARs have four lags, while Table 2 states the lag order is chosen with the AIC. (iii) The TED spread is defined as T-bill minus LIBOR in the introduction and as Eurodollar minus Treasury in Section 3.3. (iv) The generalized impulse responses are shown only for the output gap; results for the other slack measures are asserted as 'very similar' and omitted. (v) The sample for the structural model (to 2019Q3) differs from the forecast sample (to 2017Q4) without explanation. (vi) The Bayesian VAR estimation is used alongside frequentist Granger p-values without describing how they are computed.
Some descriptions in the paper contradict each other or are not explained, which makes it hard to know exactly what was done.
Severity: 3.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000021 / version 2

Originator: Historian; stance: MAINTAIN
The Introduction says 'much less is known' about the direction from strong macroeconomic performance to financial imbalances and that 'our paper fills this gap'. It also describes the post-GFC literature as 'mostly' about imbalances exacerbating downturns. The Conclusions instead say the paper puts 'the well-known narrative that seeds of crises are sown in good times' to the test, and the theory paragraph cites Minsky, Gorton-Ordonez, Bordalo et al. and Cao-L'Huillier as motivating this direction. The defensible novelty is therefore an empirical test of a familiar conjecture, concentrated in one subindex, not the opening of an unstudied area. Footnote 4 lists empirical credit-boom and financial-cycle works (Claessens et al.; Borio; Schularick-Taylor; and others) under the 'exacerbate downturns' strand. By their titles, some of these concern the interaction of business and financial cycles or credit booms. The manuscript never states what they already establish about leverage build-ups in expansions, or how its estimates differ. Section 2 also says 'some researchers' link the pre-GFC build-up to strong macroeconomic performance but cites none. The remedy is a positioning paragraph and softer gap language. It does not require new analysis.
The paper says little is known about whether good times breed financial excess, yet it also calls this a well-known narrative. It does not say what the credit-boom and financial-cycle papers it cites already show. It should state its added value more modestly.
Severity: 4.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000022 / version 1

Originator: Historian; stance: MAINTAIN
The narrative section is presented as a meta-analysis of historical accounts, and the introduction says 'relying on historical accounts ... we find that a common denominator ... is the foregoing good health of the economy'. The cited sources (Table 1) are used for episode facts, and the manuscript itself concludes that fundamental reasons are 'mainly attributed to financial innovation ... Regulatory factors, policy regimes, and other external factors' and that the role of expansions 'is less obvious from the narratives'. The macro-performance commonality therefore comes from the authors' overlay of CBO gaps, not from the literature. The abstract's 'typically occurs when the economy is running hot' and the introduction's 'common denominator' are stronger than the section's own conclusion. The wording also drifts between onset 'within' shaded areas (Introduction, Figure 1) and Table 1, which dates overheating episodes before the disturbances.
The history sources mostly blame other things, such as new financial products and regulation. The 'good times' pattern is the authors' own overlay, and they should say so.
Severity: 4.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000023 / version 2

Originator: Historian; stance: MAINTAIN
The narrative test has no stated protocol for selecting or coding episodes, and no base rate. 'Hot' is defined as a positive output gap or a negative unemployment gap, a broad union that likely covers a large share of the sample. The share of shaded quarters is not reported, and neither is the number of shaded periods without a disturbance (including 2010-2019). Figure 1 shows only the 'most representative' episodes. The manuscript's own account places the 1974 episode in a severe recession, and the authors say they 'do not precisely date the start of the buildup'. The statement that nearly all onsets fall in hot periods is therefore uninformative about association.
If the economy is above potential much of the time, most crises will inevitably start in 'hot' times. Without the base rate and a clear rule for choosing episodes, the pattern says little.
Severity: 5.0; confidence: 6.5
Late: True; later valid response opportunities: 0

### I000024 / version 1

Originator: Historian; stance: MAINTAIN
The central claim concerns the direction of the link, from macroeconomic performance to financial imbalances. The evidence is bivariate GIRFs and Granger tests from slack to NFCI components, and out-of-sample forecast gains from adding slack. The manuscript does not report the reverse direction (do NFCI subindexes help predict slack in the same VARs?) or any attempt to rule out common drivers. The authors cite Brunnermeier et al. (2019) and Lopez-Salido et al. (2017) to argue that financial variables predict macro conditions. Predictive content, and the 'spurs' and 'seeds' language in the conclusion, therefore do not establish the asserted direction. The SVAR addresses policy shocks, but its demand and supply shocks are not 'macroeconomic performance' per se.
Showing that growth helps forecast leverage does not show that growth causes leverage, especially since the paper never checks whether leverage also forecasts growth.
Severity: 6.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000025 / version 1

Originator: Historian; stance: MAINTAIN
The dependent variable is the Chicago Fed NFCI and its subindexes, which are financial conditions indexes from a 105-series principal-components extraction. Its validity as a measure of 'imbalances' is justified only by an uncited statement that 'a range of empirical evidence' links it to stability risks. Footnote 7 states that 'increasing risk, tighter credit conditions, and declining leverage are consistent with tightening financial conditions', which implies a sign convention under which positive NFCI movements correspond to declining leverage. The text nevertheless reads positive subindex responses as build-ups of leverage. The manuscript does not say whether the series were sign-reversed. It also does not list the constituents of the nonfinancial leverage subindex, so potential mechanical links to GDP (e.g., debt-to-GDP ratios or equity valuations) cannot be assessed. Nor does it discuss that the indexes are estimated on the full sample and are therefore not real-time. A 35% RMSFE reduction at the 1-quarter horizon for a persistent series (ratio 0.65) is large enough to raise this question. The ANFCI is adjusted for macroeconomic conditions, which makes its role in the exercise conceptually unclear.
It is not clear that the index measures what the paper calls financial imbalances, or which direction an increase means. The strongest result could partly reflect how the index is built.
Severity: 7.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000026 / version 2

Originator: Historian; stance: MAINTAIN
The out-of-sample evaluation compares nested models (the AR is nested in the bivariate VAR) with Diebold-Mariano tests and standard normal critical values. Clark-West or Clark-McCracken is the appropriate procedure. For recursive nested comparisons the DM distortion is usually conservative, so the point mainly concerns correctness and documentation, not the headline gains. The paper reports about 54 VAR-vs-AR tests in Table 3 (6 targets x 3 slack measures x 3 horizons), plus more in Table 4. It gives no multiplicity discussion and no HAC treatment for the overlapping 4- and 8-quarter errors. Several summary statements also exceed the tables. The abstract and introduction say in-sample links hold 'across all dimensions' and are 'highly statistically significant', while Table 2 gives Granger p-values of 0.141 and 0.217 for Leverage under the unemployment gap and growth. The 'strong and robust' out-of-sample claim holds for one subindex only. Footnote 3 asserts robustness to alternative measures, lag orders and real-time data, but reports no results.
The forecast tests are not the standard ones for comparing nested models, and the many comparisons are not adjusted for. This probably does not erase the main result. Some summary claims, such as 'all dimensions', are still stronger than the paper's own tables.
Severity: 4.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000027 / version 1

Originator: Historian; stance: MAINTAIN
The conditional-forecast evidence (Figure 5) is used to claim that 'both the point and density forecasts ... capture the actual evolution very well'. It is a visual comparison of two hand-picked episodes at the edge of expansions, with conditioning on the realized output-gap path and no accuracy metric. No density-forecast evaluation (e.g., log scores or PITs) is reported, and no comparison is made with an unconditional or AR-based conditional benchmark. For the pre-GFC episode the text says only that the forecast 'correctly predicts the direction'.
Two charts are shown as proof that the forecasts work very well, and no numbers are given to back this up.
Severity: 4.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000028 / version 1

Originator: Historian; stance: MAINTAIN
The introduction states that leverage 'increases following a positive demand, negative supply shock'. Section 3.4 reports that the cost-push (supply) shock, identified by positive inflation and negative output, produces a significantly negative leverage response (Figure 6: 'Both output and leverage respond negatively to a supply shock'). The introduction's wording therefore contradicts the results. The HVD discussion then says supply shocks 'appear to be important drivers of increasing leverage', which would be consistent only with favorable (negative cost-push) realizations. The distinction is not made explicit.
The summary says bad supply shocks raise leverage, but the results say they lower it. The text needs to be reconciled.
Severity: 3.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000029 / version 1

Originator: Historian; stance: MAINTAIN
The conclusion that business cycle shocks are 'sizable and in many cases more important' than monetary policy shocks rests on a historical decomposition from a single draw selected by the median-target method. No uncertainty across the 3,032 accepted draws (out of 3,750,000) is reported. The credible sets in the IRFs are only 68% HPD sets. Impact-only sign restrictions plus a single sign-based narrative restriction at 1979Q4 leave the rotation largely unconstrained. Demand shocks are 'unrestricted' on the policy rate and leverage, so the demand shock mixes the endogenous policy response to booms with business cycle effects. Describing the demand and supply shocks as 'macroeconomic performance' is also an interpretive step, since they are different disturbances that raise or lower activity. The narrative restriction is also justified in part by Romer and Romer (1989), which does not appear in the reference list, and by Sims and Zha (2006), whose relevance to treating 1979Q4 as an exogenous shock is asserted rather than shown.
The claim that business-cycle shocks matter more than monetary policy rests on one selected model draw, with little to show how uncertain that ranking is.
Severity: 6.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000030 / version 1

Originator: Historian; stance: MAINTAIN
The paper says its results 'provide empirical support' for models such as Gorton-Ordonez, Bordalo et al., Cao-L'Huillier and Minsky. Nothing in the evidence discriminates among these mechanisms or between them and a simple financial-accelerator story. The cited Gorton-Ordonez framework features both 'good' and 'bad' booms, so only some credit booms end in crises. A positive average slack-to-leverage link does not speak to which build-ups become destabilizing. The key step from a rise in an NFCI subindex to later disturbances is not tested: no analysis relates subindex increases to the dated episodes in Table 1.
The paper says its results back several theories, but the data cannot tell them apart. It also never shows that the build-ups it measures actually lead to crises.
Severity: 4.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000031 / version 2

Originator: Historian; stance: MAINTAIN
Scope and citation hygiene should be corrected. (i) The paper frames itself as covering the U.S. 'since the 1960s' and 'past 60 years', but the quantitative sample starts around 1971-1973, with forecasts from 1980. (ii) The macroprudential remark about the countercyclical capital buffer is not backed by any analysis of whether slack adds information beyond existing indicators. (iii) Table 1 cites Bordo et al. (2000) while the references list 2001. Romer and Romer (1989) is cited in Section 3.4 but absent from the references. 'Riksbank (2014)' appears in the text while the references list 'Sveriges Riksbank (2015)'.
Some claims about the time span and policy usefulness are broader than the analysis, and a few citations do not match the reference list.
Severity: 2.5; confidence: 7.5
Late: True; later valid response opportunities: 0

### I000032 / version 1

Originator: Econometrician; stance: MAINTAIN
The horizon pattern of the out-of-sample gains does not match the slow lead-lag build-up that the 'seeds sown in good times' reading requires. The in-sample GIRFs are described as hump-shaped, peaking at 8-12 quarters. The pseudo-out-of-sample RMSFE gains for nonfinancial leverage are largest at the shortest horizon (ratio 0.65 at h=1 for GDP growth and the output gap). They then shrink with horizon (0.74 and 0.72 at h=4; 0.84 at h=8). The unemployment gap is non-monotone (0.74, 0.69, 0.88). A roughly 35% one-quarter-ahead RMSFE reduction for a slow-moving balance-sheet-based index, from a slack variable that is also in a bivariate system with the index's own lags, is hard to square with gradual accumulation. It is more consistent with contemporaneous co-movement of a measurement nature, such as valuation-sensitive or GDP-scaled components or the timing and interpolation of quarterly inputs. It could also reflect a fast common cyclical factor. The paper does not examine the lead-lag structure, for example by dropping the most recent slack observation, forecasting innovations of the index, or decomposing the gain by horizon. Predictive content at h=1 therefore cannot be read as evidence that expansions sow imbalances over time.
The forecasting gain is biggest one quarter ahead and fades at longer horizons, yet the story is that debt builds up slowly over years. That pattern may reflect how the index is built or a quick common swing, not a slow build-up.
Severity: 5.0; confidence: 4.0
Late: False; later valid response opportunities: 2

### I000033 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The VAR/AR RMSFE ratios in Table 3 contain a large component that does not depend on the slack variable. Ratios and p-values are nearly identical across the three slack measures in most cells. For NFCI at h=1 all three ratios are 1.24, and at h=4 all three are 1.06. Risk at h=1 gives 1.26 and 1.26. Nonfinancial leverage at h=1 gives 0.65 and 0.65. The year-on-year growth and 'real-time output gap' columns agree to within about 0.02 in almost every cell. The unemployment gap has different dynamics but also gives 1.24 for NFCI. The text defines one-sided full-utilization values only for unemployment and growth, so the construction of the 'real-time output gap' is unclear. The VAR is also much worse than the AR in several non-leverage cells (Credit 1.95 at h=4, NFCI 1.43 at h=8) while the nonfinancial leverage gains are almost as large in the other direction. The text describes this as 'gains ... very small'. This pattern is what one would see if the VAR-vs-AR difference partly reflects specification (four-lag Bayesian VAR with data-driven shrinkage vs. an AR of unreported order and estimator) or a few episodes. It would not be expected if the difference reflected the information in each slack measure. The headline 0.65 for nonfinancial leverage could therefore partly reflect a weak or differently estimated AR benchmark for a persistent index. The paper reports no placebo or own-lag VAR benchmark (for example, a bivariate VAR with the series' own lag or an irrelevant regressor), no AR specification, and no cumulative squared-error-difference plot showing when the gains arise.
The forecast scores are almost the same whichever measure of the economy is used, and the model sometimes does far worse than the benchmark. This suggests part of the 'gain' comes from how the two models are set up, not from what the economy measure adds.
Severity: 5.5; confidence: 4.8
Late: False; later valid response opportunities: 2

### I000034 / version 1

Originator: Historian; stance: MAINTAIN
The paper positions its results as confirming Yellen's (2017) conjecture, but the object it measures differs from the object she describes. The quoted passage concerns an economy running 'markedly and persistently hot' in combination with 'persistently low interest rates', with risks that 'would likely take time to emerge'. The empirical work uses any positive output gap or negative unemployment gap, or year-on-year GDP growth, as a linear regressor. It does not test magnitude, persistence or nonlinear 'hotness'. It also does not test interaction with the policy rate, since the federal funds rate is unrestricted in the demand shock and absent from the bivariate VARs. The SVAR 'demand' and 'cost-push' shocks, and the favorable-supply reading needed to rationalize the leverage rise attributed to supply shocks, are different from persistent overheating. The statement in the Conclusions that the results are 'consistent with Yellen (2017)'s conjecture' and that 'running the economy too hot can indeed be a harbinger' therefore attributes to the cited source a claim that the analysis does not test. At most, the evidence supports the claim that slack measures carry linear predictive content for the nonfinancial leverage subindex.
The quoted official warned about an economy running persistently and markedly hot together with very low interest rates. The paper only checks whether any above-trend growth helps predict later borrowing, so it does not really test that warning.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 2

## Availability and diagnostics


## Usage

Calls: 14; attempts: 15

Total tokens: 1540902

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
