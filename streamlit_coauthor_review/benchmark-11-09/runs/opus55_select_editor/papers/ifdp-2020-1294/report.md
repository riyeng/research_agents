# exp-12 review: COMPLETE

Run: 20261107_015611_4347916ea1
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A useful, well-organized and timely reference survey of risk, uncertainty and volatility measures. Its catalog of constructions, sources and event-period behavior is credible, and it highlights valuable distinctions: real-time versus ex-post construction, measurement horizon, and risk-neutral versus physical distributions. The required revision is mainly calibration and documentation within existing material:
- narrow the abstract's source-dependence and spillover conclusions to what the cited evidence supports;
- drop or justify 'exhaustive';
- add a brief conceptual framework that also reconciles the competing explanations of the post-2016 VIX/EPU gap;
- correct the description and interpretation of the single ambiguity measure;
- fix numerous labeling and definitional inconsistencies;
- expand Table A.1 with horizon, frequency and real-time attributes.
Novelty is inherently limited for a survey and is not the basis for this decision. Insight is useful but bounded by the missing conceptual framework. All three reviewers independently recommend RESUBMIT, and none sees a need for new data or design.

## Rationale

Scope of evidence. The supplied manuscript text ends partway through Section 2.8. I could check these claims directly in it: the abstract, the four Introduction lessons, Figure 1 notes, and Sections 2.1–2.7 (EPU, MPU, TPU, WUI, GPR, Scotti, the survey-uncertainty citation list, the Grishchenko et al. term structure, JLN and Rogers–Xu, REU, stochastic-volatility factors). Claims about Sections 3–5, Table A.1 and Figures 15–31 rest on the reviewers' quotations. All three reviewers report those passages in a mutually consistent way, but this synthesis cannot independently confirm them. Debate rounds 1 and 2 completed for all three personas, and all three POST assessments returned. No issue was retracted. Several sub-points were withdrawn through narrowing: the one-sided HP filter as a look-ahead source, the 62-bin count, the claim that no within-study comparison exists, and the claim of no positioning against prior reviews. Most debate arguments address earlier issue versions, and their substance was folded into the current versions. Only A000010 (I000009) and A000014 (I000023) engage current versions directly. I000025 (wrong cross-references) was raised in POST and was never debated.

Strongest contribution. All three reviewers agree on the best case. The paper is an organized, practitioner-oriented reference. It collects many dispersed measures of risk, uncertainty and volatility, states for most of them the object captured, the construction and the source, and plots them around 2008, the 2018–19 trade tensions and spring 2020. It adds Fed-staff series and flags useful distinctions: real-time versus ex-post (the Rogers–Xu JLN contrast, which is visible in the supplied text), the VIX's 30-day horizon, risk-neutral versus physical distributions, and dispersion versus individual uncertainty. Nothing in the record suggests the catalog itself is wrong.

Soundness. No current issue is typed substantive_flaw, and I agree with that typing. The paper's own analysis is descriptive. The problems lie in headline claims that exceed the evidence presented, and in documentation errors in a paper whose value depends on precise documentation. The most consequential cluster is I000002, I000008 and I000014. The abstract says the size and persistence of effects 'depend crucially on the source of uncertainty'. In the supplied Introduction this rests on three cited macro-versus-financial contrasts, given without magnitudes or identification. The body quotes effects from non-comparable designs: TPU 1–2% investment from bivariate VARs, WUI 1.4% output at 10 quarters, and JLN 'large declines'. Debate (A000003) correctly narrowed this from a missing-comparison claim to an over-generalization and attribution problem. All three originators now frame it as substantial_rephrasal, with severity around 4.5–5.

The second cluster, I000021 and I000022, concerns the spillover lesson. In the supplied text the sentence on Brexit, the euro area and COVID weighing on U.S. growth has no citation. Londono (2013) and Londono and Wilson (2018) are cited for correlations. Bachmann and Bayer (2014) is cited for 'cross-sectional dynamics' in support of a sector-transmission claim. The one transmission-type result is the authors' own FEDS Note on foreign REU. The Econometrician narrowed I000022 after re-reading Section 2.7. The Historian's I000021 stands at a similar scope. Both remain calibration issues of moderate severity.

I000001 and I000013 concern the 'exhaustive' claim. It has no stated inclusion rule, and the supplied Section 2.6 does list several measures in a single sentence with no construction details. Peers agreed with the core of this concern and corrected only some of the examples.

I000005 concerns the Brenner–Izhakian ambiguity description and its belief-based interpretation. It rests on reviewer quotations from Section 4, which I could not read. Three reviewers consistently report that the described construction does not show how dispersion of probabilities enters, and that a realized 5-minute-return statistic, rescaled by 10, is read as perceived investor uncertainty. This matters because it is the only Knightian-type measure in the survey.

The documentation cluster I000006, I000011 and I000017 is reported with high mutual consistency: the Figure 15 region, Figure 21 units, two skewness-premium definitions, the VXX description, the risk-reversal direction and the Reuters/Bloomberg mismatch. Each item is local. Together they reduce reliability for a reference document. I000010 (an in-sample VRP forecast with VIX² on both sides) and I000016 (no real-time or frequency attributes in Table A.1) are local documentation fixes. The Econometrician challenged I000016's breadth, and its originator accepted that challenge.

Lower-weight items:
- I000019: option-tail readings.
- I000023: the low-volatility 'presage' claim without base rates.
- I000024: event-timing readings of monthly or quarterly series. The supplied text does say MPU follows the Baker et al. monthly normalization, though the originator kept confidence low.
- I000018: replicability overstatement.
- I000025: cross-references, untested.
All are minor and local.

Stated novelty. Methodological and theoretical novelty are NONE or LOW across reviewers. This is expected for a survey that introduces no new estimator, model or framework. Empirical and policy novelty are LOW: the value is documentary and timely consolidation, plus staff series extended to spring 2020, with no new identification. Low novelty does not decide the verdict here, because a survey's contribution is consolidation and the reviewers judge that useful.

Insight. The reviewers split: two rate it MEDIUM and the Data_Scientist rates it LOW. The shared reasoning is that the lesson 'measures are tied to particular objects and horizons' is useful and well illustrated. However, the paper concedes it 'treated risk and uncertainty interchangeably' before Section 4, it offers no definitional framework despite its own first lesson, and it gives three unreconciled accounts of the post-2016 VIX/EPU gap (I000003, I000009, I000020). I read insight as bounded and closer to MEDIUM, with the conceptual gap as the main limit.

Repair scope. The reviewers differ between level 1 (Econometrician) and level 2 (Historian, Data_Scientist). The difference is whether a new conceptual section and a comparative-effects table count as local reframing or as substantial work within existing material. All agree that no new data or design is needed.

Verdict. RESUBMIT is consistent across all three independent POST judgments, and I see no basis to depart from it. The project remains the same paper. However, two of the abstract's three substantive conclusions (source-dependence and cross-country spillovers) need narrowing or re-support, the one Knightian measure needs a corrected description, and the documentation errors are numerous enough that the paper should not circulate as a reference without revision. REJECT is not warranted, because the central catalog contribution holds. ACCEPT is not warranted, because the headline narrowing changes what readers should take away from the paper.

## Author letter

Dear authors,

Thank you for a well-organized and timely survey. All reviewers found real value in having so many risk, uncertainty and volatility measures documented in one place. The paper states what each measure captures, how it is constructed and where it comes from, and shows how the measures behaved around 2008, the trade tensions and the COVID-19 outbreak. The distinctions you flag are among the most useful features of the paper: real-time versus ex-post construction (the Rogers–Xu JLN comparison), the VIX's short horizon, risk-neutral versus physical distributions, and dispersion versus individual uncertainty. We are asking for a revision, not because the catalog is unsound, but because several headline statements go beyond what the paper shows, and because a number of documentation errors undermine its use as a reference.

First, the abstract states that the size and persistence of effects 'depend crucially on the source of uncertainty'. In the text this is supported directly only by citations to studies contrasting macro and financial uncertainty, given without magnitudes or identification. Effects for other sources come from separate designs that are not comparable: bivariate VARs for TPU, a 46-country panel for the WUI, and correlational evidence elsewhere. Please either restrict this conclusion to the cited comparative studies and add a table of their identification, samples, horizons, shock normalization and effect sizes, or soften it to say that effects differ across studies and measures. Please also hedge causal wording where the underlying evidence is VAR-based or correlational. Your own Conclusion lists endogeneity and causality as thinly explored.

Second, the claims that uncertainty 'spills over across countries' and that 'the transmission of risks is substantial, both across sectors and across countries' need recalibration:
- The sentence about Brexit, euro-area and COVID uncertainty weighing on U.S. growth has no citation.
- Most of the cross-country evidence cited is correlation, which common global shocks would also produce.
- The one transmission-type result is your own FEDS Note, and its identification is not described.
- Bachmann and Bayer (2014), as you describe it, concerns cross-sectional dynamics, not sector-to-sector transmission.
Please limit the claim to co-movement plus the cited result, state that result's identification, and discuss common shocks as an alternative.

Third, please remove 'exhaustive', or state your inclusion criteria and acknowledge the weight given to Federal Reserve staff and co-authored work. Several cited measures receive no construction detail and no Table A.1 entry, for example those listed together in Section 2.6.

Fourth, the paper's own first lesson is that defining the nature of risk carefully matters. Yet Section 4 concedes that risk and uncertainty were treated interchangeably until then. A short conceptual section would substantially raise the paper's value. It should separate risk, uncertainty, disagreement, volatility, risk premia and ambiguity, and use those distinctions to organize Table A.1. In the same spirit, please reconcile the three accounts of the post-2016 gap between the low VIX and high policy uncertainty (horizon, variance risk premium compression, ambiguity), or present them explicitly as untested hypotheses.

Fifth, please revise the Section 4 treatment of ambiguity:
- Rewrite the Brenner–Izhakian description so that the construction visibly maps onto your definition of ambiguity as uncertainty about the probability distribution.
- Reconcile the two statements of what is averaged.
- Temper the reading that a rescaled realized-return statistic shows investors 'more uncertain about the state of the economy', or support it with comparisons to other proxies.
- Explain how Knight's distinction relates to the formal ambiguity models you equate it with.
- Name the 'other modifications' to rational-expectations models.
- Address the dual role of Feunou et al. (2018), which serves as an authority in Section 3.4.3 and as a counterexample in Section 4.

Sixth, please correct the documentation inconsistencies the reviewers identified:
- the Figure 15 note (euro area versus U.S.);
- Figure 21 units;
- the two definitions of the skewness risk premium (Section 3.4.3 versus Table A.1);
- the VXX description;
- the risk-reversal protection direction;
- the Reuters versus Bloomberg source mismatch;
- 'realized variance' versus volatility, and the unstated annualization;
- the units of the '1.01 percent' crisis-probability statement;
- duplicated panel references;
- internal cross-references.
Please add frequency, horizon, sample, units and real-time or in-sample status to Table A.1, since the Introduction names these as the defining dimensions. Report the expected-variance equation behind the variance risk premium, and either provide a recursive version or caveat the in-sample construction.

Finally, several interpretive readings should be hedged or minimally quantified:
- event-timing claims drawn from monthly, quarterly or rolling-window series, such as the MPU response to the March 2020 FOMC meeting;
- the low-volatility 'presage' reading, which needs base rates or should be attributed to the cited regressions;
- the fine features of option-implied tails, which need extrapolation caveats and a note on risk-neutral versus physical probabilities;
- the inflation-uncertainty term-structure attribution to the 2012 target announcement, which rests on two dates.

None of this requires new data or a new design. We believe a revision along these lines would make the paper a considerably more reliable and illuminating reference.

## Revision path

1. Narrow the abstract's 'depend crucially on the source' claim to the cited macro-versus-financial studies, and add a comparison table (identification, sample, horizon, shock size, outcome, magnitude). Hedge causal language elsewhere.
2. Recast the 'spills over across countries' and 'transmission is substantial' claims as co-movement plus the single cited transmission result, with its identification stated. Cite or remove the Brexit/euro-area/COVID sentence, reframe the Bachmann–Bayer citation, and discuss common global shocks.
3. Drop 'exhaustive', or state inclusion criteria and acknowledge the weight on Fed-staff and co-authored work. Describe, or add to Table A.1, the measures that are only listed by citation.
4. Add a short conceptual section separating risk, uncertainty, disagreement, volatility, risk premia and Knightian uncertainty/ambiguity. Reconcile the three VIX/EPU explanations, or label them as hypotheses.
5. Rewrite the Brenner–Izhakian construction so it matches the stated definition, reconcile the two descriptions, and temper or validate the investor-uncertainty reading. Clarify the Knight-to-ambiguity mapping and name the alternative modifications. Address the Feunou et al. dual use.
6. Correct all verified documentation errors: Figure 15 region, Figure 21 units, skewness risk premium definitions, VXX, risk-reversal direction, Reuters/Bloomberg source, realized variance/volatility and annualization, '1.01 percent' units, panel labels and cross-references.
7. Expand Table A.1 with frequency, horizon, sample, units, vintage and real-time/in-sample status. Report the VRP expected-variance equation and provide a recursive alternative or explicit caveat. State whether the quantile regressions are estimated recursively.
8. Hedge or minimally test interpretive readings: common smoothing/scaling and simple correlations for cross-measure plots; base rates for the low-volatility 'presage' claim; extrapolation and risk-neutral caveats for option tails; frequency caveats for event-timing claims; a pre/post comparison or hedge for the 2012 inflation-target attribution.
9. State explicitly what this measurement-focused review adds relative to Bloom (2014) and Fernández-Villaverde and Guerrón-Quintana (2020), and cite or remove the claim that prior research 'struggled' to quantify uncertainty.

## PRE assessments

### Historian: OK

Verdict: RESUBMIT
As a survey the paper is organized and useful, and its description of most measures tracks the cited sources. Several claims about its own positioning and synthesis exceed what is shown. The paper calls its coverage 'exhaustive' while citing many measures it does not describe. Its abstract headline on effects depending on the source rests on non-comparable studies. It treats Knightian uncertainty and ambiguity as synonyms and gives a hard-to-replicate account of the one ambiguity measure. It also has several factual and internal inconsistencies. These weaken the reliability and calibration of the survey but not its basic value, so substantial but local revision is warranted rather than rejection.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | NONE | This is a survey. It introduces no new estimator or measure, and the Fed-staff calculations apply methods documented in the cited literature, such as Breeden-Litzenberger, Britten-Jones-Neuberger and Datta et al. |
| empirical | LOW | Several series are Fed-staff calculations extended through spring 2020 (Figures 17, 22-29). They are descriptive and mostly rely on existing methods. Consolidating many measures around the same episodes has some value, but no new tests or identification are offered. |
| theoretical | NONE | The paper provides no new theory. The taxonomy is organized by data source and method rather than by a conceptual framework distinguishing risk, uncertainty, disagreement and risk premia. |
| policy | LOW | The paper is useful for monitoring, with COVID-era readings across measures. It offers little analysis of how policymakers should interpret or act on discrepancies between measures. |

Insight: MEDIUM — The lesson that measures are tied to a particular type of uncertainty and horizon is useful and is illustrated with concrete cases (VIX versus EPU, real-time versus ex-post JLN, low volatility preceding crises, upside versus downside variance premia). The explanations offered for cross-measure divergences are, however, conjectural, and several competing explanations are never reconciled. Illumination is therefore bounded.
Repair scope: 2 — The core review stands. Repair needs corrections of factual and attribution slips, narrowed claims ('exhaustive', 'depend crucially'), and a short conceptual section defining risk, uncertainty, ambiguity and volatility. It also needs a comparative synthesis of effects, with clear separation of correlation from identified causal evidence. This is substantial writing but no new data or design.
Revision path: (1) Drop or substantiate 'exhaustive'. Either add the measures cited but not described (Altig et al. survey, Caldara-Scotti-Zhong, Rossi-Sekhposyan, Bekaert et al. VIX decomposition, equity market volatility trackers) or state explicit selection criteria and acknowledge the weight on authors' and Fed-staff work. (2) Add a conceptual section defining risk, uncertainty, disagreement, volatility, risk-neutral expectations with risk premia, and Knightian uncertainty versus ambiguity. Reorganize or cross-tabulate Table A.1 by the object measured. (3) Replace the abstract's 'size and persistence depend crucially on the source' with a comparative table of reported effects (sample, identification, units, horizon), or narrow the claim. Distinguish correlational from identified causal results and discuss the exogenous-versus-endogenous debate. (4) Reconcile the competing explanations of the post-2016 VIX/EPU divergence (horizon, risk-premium compression, ambiguity). (5) Correct the Brenner-Izhakian description and the other factual inconsistencies identified. (6) State the gap relative to Bloom (2014) and Fernández-Villaverde and Guerrón-Quintana (2020).

### Econometrician: OK

Verdict: RESUBMIT
This is a survey, so there is no identification of its own to audit. The empirical-design concerns are: the headline conclusions go beyond what the reviewed studies identify, cross-measure comparisons are visual and the explanations are untested, and some staff-computed series have look-ahead issues that the paper itself warns about. There are also several descriptive inaccuracies and inconsistencies. The contribution as a reference remains credible, and the repairs are a reframing plus added comparison, so the project stays substantially the same paper.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper mostly reviews existing constructions. The only partly new methodological content is a unified exposition and staff implementations, such as the interpolation choices for option-implied densities and the in-sample expected-RV forecast for the variance risk premium. The paper offers no new estimator or formal assessment. |
| empirical | LOW | Most figures reproduce published series. Some are Fed staff calculations updated through spring 2020, including RV, variance risk premia, the cost of insurance, swaption volatilities, WTI densities and market-based monetary policy uncertainty. Their value is mainly documentary and timely. |
| theoretical | NONE | There is no new model or proof. Section 4 summarises ambiguity-aversion preferences from existing literature. |
| policy | MEDIUM | The paper offers a monitoring toolkit for policymakers. It also gives interpretive guidance, for example why VIX can be low while policy uncertainty is high and how to read the different COVID-19 spikes. Much of this guidance is untested. |

Insight: MEDIUM — The unifying lessons are useful: horizon and type of uncertainty matter, ex-post measures differ from real-time ones, and risk-neutral measures commingle beliefs and preferences. The paper uses these to explain why measures diverge. But these explanations are asserted rather than demonstrated, and the synthesis stays largely descriptive.
Repair scope: 2 — The topic and structure are fine. Repair needs a substantial rewrite of the evaluative and causal language. It also needs a systematic, quantitative cross-measure comparison and a critical identification discussion, plus correction of several descriptions. No new core design is required.
Revision path: (1) Separate descriptive facts from causal claims; for each cited 'effect' state the identification strategy (recursive VAR, narrative, local projection, forecasting) and its limits, and weaken the abstract and introduction accordingly. (2) Add a quantitative comparison, such as correlations or common-factor decomposition across measures, with real-time versus revised availability and sample, and test or soften the explanations for divergences (VIX horizon, Fed inflation target). (3) Flag look-ahead and in-sample features of the staff-constructed series (variance risk premium, expected-RV regressions, HP trend) and give real-time versions or caveats. (4) Correct the inconsistencies (Fig. 15 euro-area note versus the U.S. text; realized variance versus volatility; units for the '1.01 percent' statement; the 'left/left' panel description; 'exhaustive'). (5) Correct the description of the Brenner–Izhakian ambiguity index and temper its interpretation. (6) Reconsider the taxonomy, since Scotti, quantile regressions and low volatility fit the headings awkwardly.

### Data_Scientist: OK

Verdict: RESUBMIT
This is a useful synthesis with a clear structure and timely coverage. Its contribution is bounded by its nature as a review, and several headline claims are stronger than the review's evidence. These include the 'exhaustive' list, the 'replicability' claim, the claim that effects depend crucially on the source of uncertainty, and the visual-comparison narratives. The numerous inconsistencies in the descriptions of data series (units, regions, definitions, signs) reduce reliability for users who may rely on it as a reference. None of this overturns the central contribution, but it needs substantial cleanup and recalibration before publication.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reviews existing methods and introduces no new estimator. The only methodological content is a concise exposition of the option-implied distribution procedure and the oil-option application, which draw on authors' earlier work (Datta et al.). |
| empirical | LOW | There are some updated or staff-computed series (Figures 17, 21, 23, 25 and 26-29, extended to spring 2020) and a side-by-side event comparison. The paper reports no new empirical identification or systematic comparative test. The value is mostly consolidation and updating. |
| theoretical | NONE | The paper offers no model or conceptual framework of its own. Section 4 summarizes ambiguity-aversion literature, and the risk/uncertainty/volatility distinction is not formalized. |
| policy | MEDIUM | As a monitoring toolkit it is useful for policymakers, especially for the COVID-19 episode and for matching measures to the source and horizon of risk. The policy content is mostly descriptive and carries no new policy analysis. |

Insight: LOW — The four stated lessons (define the type of risk, measures are horizon-specific, effects differ by type, transmission is global) are reasonable but mostly asserted from summaries of cited work. Explanations for divergences, such as the VIX versus EPU after 2016, are offered speculatively or by different sections in different ways. The paper does not turn the survey into a conceptual map of what distinguishes risk, uncertainty and volatility.
Repair scope: 2 — The project survives, but repair is more than cosmetic. It needs explicit inclusion criteria and a softened 'exhaustive' claim, a rebuilt comparison table (frequency, horizon, sample, real-time status, normalization), correction of the inconsistencies, and a more careful treatment of cross-study effect comparisons and cross-measure plots. All of this is possible with the existing material and cited literature.
Revision path: (1) Fix the factual and labeling inconsistencies: Fig. 15 caption versus text, Fig. 21 units, the skewness risk premium definition in Table A.1 versus the text, the VXX description, 'CAC 100', RV annualization and units, FX risk-reversal sign conventions, and cross-references. (2) Add explicit inclusion criteria, drop or qualify 'exhaustive', and acknowledge the heavy weight on Fed-staff and coauthor work. (3) Expand Table A.1 with frequency, horizon, sample span, units, normalization, vintage and real-time status, and the construction details used for replication. (4) Present effect-size evidence in a harmonized table (identification, shock size, horizon, outcome) or soften the abstract's 'depend crucially on the source' claim. (5) For cross-measure figures, use consistent normalization and smoothing, or caveat the visual inferences, and either test or hedge the horizon explanation of the VIX-EPU divergence. (6) Flag which series are in-sample or ex post (VRP expected variance, quantile regressions, JLN-type measures), and add robustness or uncertainty caveats for tail-insurance costs. (7) Describe the ambiguity index accurately and temper its interpretation. (8) Describe data and code availability honestly, given the proprietary inputs.

## POST assessments

### Historian: OK

Verdict: RESUBMIT
As a reference survey the paper is organized, timely and mostly traceable to its sources, and its core catalog value stands. From a literature-lineage perspective, several claims about the paper's own place in the record exceed its support. 'Exhaustive' has no stated selection rule, and the coverage is tilted toward authors' and Fed-staff work. The abstract's 'depend crucially on the source' and 'spills over across countries' rest on a few cited macro-versus-financial contrasts, cross-country correlations, one uncited sentence, and a mismatched sector citation. Section 4 equates Knightian uncertainty with formal ambiguity, presents ambiguity as the leading alternative to rational-expectations models without a comparison set, and gives a garbled account of the single Knightian measure it reviews. These problems are largely calibration, attribution and presentation problems fixable with existing material, so I see no reason to reject. The number of corrections is large enough that revision is needed before the paper can serve as a reliable reference.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | NONE | This is a survey. It introduces no new estimator or measure. The staff-computed series apply methods the paper itself credits to others (Britten-Jones and Neuberger; Breeden and Litzenberger; Datta et al.). |
| empirical | LOW | Several figures are Federal Reserve Board staff calculations extended to spring 2020 (RV, variance risk premia, cost of insurance, swaption volatilities, WTI densities). Putting many measures side by side around the same episodes has documentary value. There is no new identification or formal comparative testing, and the interpretations are narrative. |
| theoretical | NONE | There is no new model or conceptual framework. Section 4 summarizes existing ambiguity-preference literature and borrows simulations from other papers. The paper concedes it 'treated risk and uncertainty interchangeably' before Section 4. |
| policy | LOW | The paper is a practical monitoring reference that shows how different measures behaved in COVID-19 and the 2018 trade disputes. It gives some interpretive guidance, such as the VIX's 30-day horizon. That guidance is untested, and it offers no analysis of how to act on disagreement between measures. |

Insight: MEDIUM — The organizing lesson is that measures are tied to a particular object, source and horizon. It is illustrated with concrete cases: the VIX horizon, real-time versus ex-post JLN, upside versus downside variance premia, and risk-neutral versus physical distributions. This is useful. The illumination is bounded because there is no conceptual framework separating risk, uncertainty, ambiguity and volatility. The explanations for the post-2016 VIX/EPU divergence (horizon, risk-premium compression, ambiguity) are never reconciled. The headline claim that effects depend on the source is asserted rather than shown.
Repair scope: 2 — The project and structure survive. The repair is mostly calibration: drop 'exhaustive', narrow the 'depend crucially on the source' and 'spills over' claims, and correct the definitional and labeling errors. It also needs some real writing: a short conceptual section on risk, uncertainty and ambiguity, a table of the cited comparative studies' identification and effect sizes, and a corrected account of the Brenner-Izhakian index. No new data or design is needed.
Revision path: (1) Remove 'exhaustive', or state inclusion criteria and acknowledge the weight on authors' and Fed-staff work. Either describe, or add to Table A.1, the cited-but-undescribed measures (Business Uncertainty Survey, Rossi-Sekhposyan, Binder, Jo-Sekkel, Dahlhaus-Sekhposyan, Caldara-Scotti-Zhong). (2) Restrict the abstract's 'depend crucially on the source' to what the cited macro-versus-financial contrasts support. Add a table of those studies' identification, horizon, shock size and outcomes. Separate correlational from identified causal evidence. (3) Limit 'spills over across countries' and 'transmission is substantial' to co-movement, unless identified spillover evidence is cited. Cite or delete the Brexit/euro-area/COVID sentence. Replace or reframe the Bachmann-Bayer sector citation. Note common global shocks as an alternative explanation. (4) Add a short conceptual section defining risk, uncertainty, disagreement, risk premia, Knightian uncertainty and ambiguity. In Section 4, explain how Knight's distinction maps onto formal ambiguity models, name the alternative explanations of the asset-pricing puzzles, and reconcile the use of Feunou et al. as both authority and counterexample. (5) Rewrite the Brenner-Izhakian description so it matches the paper's own definition of ambiguity, reconcile the two statements of what is averaged, and temper the reading that 'investors are more uncertain about the economy'. (6) Reconcile the competing accounts of the post-2016 VIX/EPU gap, or present them explicitly as hypotheses. (7) Fix the definitional and labeling errors: VXX, the skewness risk premium definition in Table A.1 versus Section 3.4.3, the Figure 15 note, Figure 21 units, the Scotti type label, the risk-reversal sign convention, the Reuters/Bloomberg source, and cross-references. (8) Add frequency, horizon, sample and real-time status columns to Table A.1. State the gap relative to Bloom (2014) and Fernández-Villaverde and Guerrón-Quintana (2020).

### Econometrician: OK

Verdict: RESUBMIT
The central contribution is a practitioner-oriented reference that gathers dispersed risk, uncertainty and volatility measures and shows how they behaved through COVID-19. That contribution holds. The survey has no identification of its own, so the audit concerns whether its headline interpretive claims exceed the evidence reviewed. The abstract's 'size and persistence depend crucially on the source' is supported in the text only by three cited macro-versus-financial contrasts, reported without magnitudes. It is generalized to all sources from heterogeneous designs. The spillover claim rests largely on co-movement, one self-authored FEDS note and an uncited sentence, and the paper itself lists causality and spillovers as thinly explored. Cross-measure explanations rest on visually compared, differently smoothed and rescaled series. The reading of the ambiguity index as investor uncertainty maps a realized-return statistic onto beliefs without validation. Debate narrowed several of my earlier points: the one-sided HP filter is not look-ahead, the 62-bin count is consistent, and the paper does cite within-study macro/financial contrasts. The surviving problems are mostly claim calibration and presentation, plus the in-sample VRP and the missing real-time classification. These need meaningful but mostly local repair of a basically sound survey, which supports RESUBMIT and not REJECT. The number of factual and labeling slips and the overreaching headline claims keep it from a minor-revision ACCEPT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | This is a survey and proposes no new estimator or measure. The only methodological content is a unified exposition of existing constructions and the staff implementations of them. These include the smoothing-spline interpolation in implied-volatility space with constant-volatility tails, and the in-sample expected-variance regression for the variance risk premium. |
| empirical | LOW | Most series are reproduced from published sources. Some are Fed-staff calculations extended to spring 2020 (RV, variance risk premia, cost of insurance, swaption volatilities, WTI densities, market-based MPU). They are shown side by side around common episodes. The value is documentary and timely. No new test, identification or formal cross-measure comparison is offered. |
| theoretical | NONE | No model, proof or conceptual framework of the authors' own is offered. Section 4 summarizes ambiguity-aversion preferences from the existing literature, and the paper concedes it treated risk and uncertainty interchangeably until then. |
| policy | LOW | The paper is a practical monitoring reference, with COVID-era readings across many measures. It suggests why the VIX and policy uncertainty can diverge. The policy guidance is mostly descriptive and untested, and there is no analysis of how to choose among measures or act on their disagreements. |

Insight: MEDIUM — The organizing lesson is useful and is illustrated with concrete cases. Measures are tied to a particular object and horizon, as with the VIX's 30-day horizon, real-time versus ex-post JLN, and upside versus downside variance premia. Risk-neutral measures are also noted to commingle beliefs and preferences. However, the explanations for divergences among measures are conjectural, several rival explanations of the same puzzle are never reconciled, and the cross-measure comparisons are visual. Illumination is therefore bounded.
Repair scope: 1 — After debate, most surviving issues are calibration or presentation problems. They are the 'exhaustive' and 'depend crucially on the source' wording, the spillover wording, the unreconciled VIX/EPU stories, the in-sample VRP and missing real-time labels, and the description errors. They can be fixed by reframing and by supplying detail already available to the authors. These fixes are narrowing claims, attributing comparisons to the cited studies, expanding Table A.1 with horizon, frequency and real-time columns, correcting figure notes, and clarifying the Brenner–Izhakian construction. A short conceptual section and an effects table would be useful but need no new data or design.
Revision path: (1) Narrow the abstract and introduction. Attribute 'effects depend on the source' to the macro-versus-financial studies actually cited, and tabulate their identification, shock size, horizon and outcome. Replace 'exhaustive' and 'comprehensive' with stated inclusion criteria or 'selective', and acknowledge the weight on Fed-staff and coauthor work. (2) Recast 'spills over across countries' and 'transmission is substantial' as cross-country co-movement unless identified spillover evidence is described. Cite or drop the Brexit/euro-area sentence, and discuss common global shocks. (3) Expand Table A.1 with frequency, horizon, sample, units, vintage and real-time or ex-post status. State the estimation scheme for the quantile regressions, report the VRP expected-variance equation, and provide a recursive alternative or an explicit caveat. (4) Hedge or minimally test the cross-measure explanations (VIX horizon, risk-premium compression, ambiguity, the 2012 inflation target). Use common smoothing and scaling and report simple correlations. State base rates for the low-volatility 'presaging' reading, or attribute it only to the cited regressions. Add caveats on extrapolation, strike coverage and risk-neutral versus physical probabilities for the option-tail readings. (5) Rewrite the Brenner–Izhakian description so that the construction maps to the stated definition. Reconcile the 'across trading days for each bin' wording, and temper the 'investors are more uncertain' reading of a realized statistic. (6) Correct the verified inconsistencies: Figure 15 region, Figure 21 units, the skewness premium definition, VXX, the risk-reversal sign convention, the Reuters/Bloomberg source, the Scotti label and the 'On the left' panel description. (7) Add a brief conceptual section separating risk, uncertainty, disagreement, volatility and ambiguity, and state the gap relative to Bloom (2014) and Fernández-Villaverde and Guerrón-Quintana (2020).

### Data_Scientist: OK

Verdict: RESUBMIT
As a reference survey the paper is organised, timely and mostly traceable to its sources, and I see no fatal flaw. Its data-and-measurement description is unreliable in places, with verified inconsistencies in figure notes, units, definitions and sources. It does not document which series are in-sample or real-time. Its headline lessons, including comparative effects by source, 'exhaustive' coverage and 'replicable' detail, outrun what it shows. Its cross-measure inferences from differently smoothed and scaled plots and its option-tail readings lack robustness evidence. These are calibration and documentation defects, repairable within the existing paper, and so warrant RESUBMIT. The debate moved me toward narrower, rephrasal-level framing of several concerns, for example dropping the one-sided HP filter as a look-ahead source and the bin-count point. It did not change my overall view.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | NONE | This is a survey. It proposes no new estimator or measure. The staff-computed series apply existing procedures: Breeden-Litzenberger with smoothing-spline interpolation, Britten-Jones and Neuberger, and a variance-risk-premium construction from the literature. |
| empirical | LOW | The paper consolidates many series around common episodes. Several are Fed-staff calculations extended to spring 2020 (RV, variance risk premia, insurance costs, swaption volatilities, WTI densities). The contribution is documentary and timely. It offers no new identification or formal cross-measure testing, and the descriptive inconsistencies reduce its value as a reference. |
| theoretical | NONE | There is no new model or proof. Section 4 summarises the existing ambiguity-preference literature, and the risk, uncertainty and volatility distinction is not formalised. |
| policy | LOW | The toolkit is useful for monitoring, and the COVID-era comparisons across measures are practically relevant. Guidance on choosing among measures or acting on their disagreements is thin and rests on untested explanations. |

Insight: LOW — The lesson that measures are tied to a particular type of uncertainty and horizon is sensible and illustrated with concrete cases (VIX versus EPU, real-time versus ex-post JLN, upside versus downside variance premia). The explanations for divergences are conjectural and several competing accounts are never reconciled. The headline lessons mostly restate cited work. There is no organising conceptual framework separating risk, uncertainty, ambiguity and disagreement.
Repair scope: 2 — The project stays the same paper. Repair needs narrowing or documenting the 'exhaustive', 'replicable' and 'depend crucially on the source' claims, expanding Table A.1 with frequency, horizon, sample and real-time status, and correcting the descriptive inconsistencies. It also needs hedging or lightly quantifying the cross-measure and tail readings, and a short conceptual section. This is substantial rewriting using existing material, with no new core design.
Revision path: (1) State inclusion criteria and acknowledge the weight on authors' and Fed-staff work, or drop 'exhaustive'. (2) Expand Table A.1 with frequency, horizon, sample, units, vintage handling and real-time versus in-sample status. Report the variance-risk-premium forecasting equation and say whether the quantile regressions are recursive. (3) Attribute the abstract's 'depend crucially on the source' claim to the cited macro-versus-financial studies and tabulate their identification and effects, or narrow it to say effects differ across studies and designs. (4) Fix the verified inconsistencies: the Figure 15 region, Figure 21 units, the two skewness-premium definitions, the VXX description, the risk-reversal direction, the Reuters/Bloomberg source mismatch, and realized variance versus volatility with its annualisation. (5) Reconcile the Brenner-Izhakian description with its definition, and temper the 'investors are more uncertain' reading. (6) For cross-measure plots and option-tail readings, use common smoothing and scaling, add simple correlations or a sensitivity note on extrapolation, and add base rates or caveats for the low-volatility 'presage' reading. (7) Add a short conceptual section on risk, uncertainty, ambiguity and volatility, and either reconcile the competing VIX/EPU explanations or flag them as untested.

## Current issue record

### I000001 / version 2

Originator: Historian; stance: MAINTAIN
The conclusion asserts that 'the list of measures presented in this paper is exhaustive' and the abstract calls the review 'comprehensive'. Several measures the manuscript cites get no structured treatment and do not appear in Table A.1. Rossi-Sekhposyan, Binder, Jo-Sekkel, Dahlhaus-Sekhposyan and Caldara-Scotti-Zhong appear only in citation lists or the Introduction. The Business Uncertainty Survey (Altig et al.) is discussed only in the Introduction. Other measures (Baker et al. 2019a, Larsen, Kalamara et al.) receive one-sentence mentions but are likewise absent from the table. Coverage also leans toward work by the authors and Fed staff (Londono, Rogers, Cascaldi-Garcia, Caldara, Ferreira, Jahan-Parvar, Datta, Zer, Loria, Grishchenko), including several unpublished mimeos. No inclusion criteria are stated, so the exhaustiveness claim is not supportable as written.
The paper says its list of measures is exhaustive. It mentions several others in passing without including them in its summary table, and it relies heavily on the authors' own circle with no stated selection rule.
Severity: 3.5; confidence: 7.2
Late: False; later valid response opportunities: 2

### I000002 / version 2

Originator: Historian; stance: NARROW
The abstract states that the 'size and persistence' of uncertainty's effects 'depend crucially on the source of uncertainty'. The text supports this directly only for macro versus financial origin, through citations to Ludvigson et al. (2019), Carriero et al. (2018) and Londono et al. (2019). No magnitudes, persistence or identification are reported for those contrasts. For other sources, effects are quoted from separate designs: WUI 1.4% output at 10 quarters, TPU 1-2% investment in bivariate VARs, and JLN 'large declines'. These are not put on a common footing, so differences cannot be attributed to the source rather than the method. Causal wording ('shocks that increase the MPU index', 'transmission') goes beyond largely VAR and correlational evidence. The Conclusion itself lists endogeneity and causality as thinly explored. The headline should be limited to the cited macro-financial contrasts, supported by a table of their identification and effects, and the causal language should be hedged.
The paper's headline says effects depend on the type of uncertainty. It is backed only by a few cited macro-versus-financial comparisons, and it is stretched to every type of uncertainty with no like-for-like evidence.
Severity: 4.5; confidence: 6.3
Late: True; later valid response opportunities: 0

### I000003 / version 1

Originator: Historian; stance: MAINTAIN
The taxonomy is organized by data source and method, not by the conceptual object measured. News-based, survey-dispersion, forecast-error, quantile-risk, realized-volatility, risk-neutral and ambiguity measures are placed side by side under 'uncertainty'. The introduction stresses that 'carefully defining the nature of risk is quite important', yet there is no definitional section, and Section 4 concedes risk and uncertainty were treated interchangeably until then. Section 3.4 itself notes that derivative-implied measures commingle beliefs and risk preferences, but the introduction explains the 2016-17 VIX/EPU divergence only by horizon. The paper later offers other explanations: the low variance risk premium (3.4.3) and rising ambiguity (Section 4). These three accounts are never reconciled or tested against one another.
The paper says definitions matter but never lays them out, and it offers several different, unreconciled explanations for the same puzzle (why the VIX stayed low while policy uncertainty was high).
Severity: 4.5; confidence: 6.2
Late: False; later valid response opportunities: 4

### I000004 / version 2

Originator: Historian; stance: NARROW
Section 4 states 'We use Knightian uncertainty and ambiguity about the dynamics of state variables as synonyms', crediting the concept to Knight (1921), and gives only an informal mapping of risk versus ambiguity. It does not distinguish Knight's unmeasurable uncertainty from the formal multiple-priors and smooth-ambiguity models. It says 'a number of modifications' to rational-expectations models exist, then calls ambiguity aversion a 'powerful contender' without naming or comparing the alternatives. The claim that rational-expectations models need 'structures on the state variables that are hard to justify' is supported by two examples. One of them, Feunou et al. (2018), is used in Section 3.4.3 as an authoritative source on the variance risk premium decomposition. The section's applications and illustrations lean on co-authored work (Jahan-Parvar and Liu; Gallant et al.). Bayesian learning models (Ju and Miao) sit under the same 'departs from rational expectations' label without comment. The positioning of ambiguity in the literature is thus one-sided.
The paper treats Knight's idea of uncertainty and modern ambiguity models as the same thing and presents ambiguity as the leading alternative to standard models, without naming or weighing the other approaches it says exist.
Severity: 3.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000005 / version 2

Originator: Historian; stance: MAINTAIN
Section 4 defines ambiguity as uncertainty about the 'true' probability distribution. It then describes the Brenner-Izhakian index as 'the expected product of the conditional expected value ... and the conditional variance' of returns, built as a 'scaled sum of the product of each bin's mean and variance'. A later passage computes it 'across trading days for each bin'. The description never shows how dispersion of probabilities enters, which the paper's own definition requires. It also does not reconcile the two statements of what is averaged. The bin count (60 interior intervals plus two tail bins = 62) is consistent and is not part of this concern. The interpretation also outruns the evidence. A realized, backward-looking statistic computed from 5-minute ETF returns is read as showing that 'investors are more uncertain about the state of the economy'. This maps a realized-return statistic onto a belief object. No test, no comparison with other uncertainty proxies and no bin-sensitivity check supports that mapping. The ×10 rescaling to look comparable to the VIX is a visual device. The 'detailed, replicable' promise in the Conclusion is not met for this entry.
The paper's one ambiguity measure is described in a way that does not match its own definition, so it cannot be reproduced. The paper then reads a single chart as proof that investors are more uncertain about the economy.
Severity: 4.0; confidence: 5.8
Late: True; later valid response opportunities: 0

### I000006 / version 2

Originator: Historian; stance: MAINTAIN
Several local definitional and labeling inconsistencies remain. (a) VXX, an exchange-traded note on VIX futures, is described as 'similar to the VIX ... but with a 9-day horizon', which conflates a traded futures product with a 9-day implied-volatility measure. (b) The skewness risk premium is defined in Section 3.4.3 as the difference between upside and downside variance risk premia (signed jumps), but Table A.1 defines it as option-implied minus expected realized skewness. (c) Scotti's index is typed 'Survey-based' in Table A.1 although it is built from squared macro surprises relative to consensus forecasts. (d) The Figure 15 note says euro-area, four-quarter-ahead, while the text and Figure 16 describe U.S. core CPI. (e) Figure 21's axis says basis points for a 0-4 range. (f) Realized volatility is credited to an intradaily-return approach while Figure 17 uses daily returns, and the figure notes say 'variance' where the text says volatility. The earlier claim about Bachmann, Elstner and Sims being cited in two sections is withdrawn as not demonstrating an inconsistency.
A few descriptions and labels in the paper contradict each other or look wrong, such as the VXX description, two different definitions of the skewness premium, and a figure note naming the wrong region. These are fixable but matter in a reference paper.
Severity: 3.0; confidence: 5.8
Late: True; later valid response opportunities: 0

### I000007 / version 2

Originator: Historian; stance: NARROW
The Introduction implicitly distinguishes this review of measures from Bloom (2014) on why uncertainty changes and Fernández-Villaverde and Guerrón-Quintana (2020) on transmission mechanisms. It never states an explicit research gap or what a measurement-oriented review adds beyond them. Its opening assertion that 'traditional economic models and empirical research have struggled' to quantify uncertainty has no citation. The claimed value-added (a unified structure and replicable detail) is only partly delivered, since many entries are brief and defer to the original papers.
The paper separates itself from two earlier reviews by topic but never says what gap it fills, and it makes an uncited claim that earlier research struggled to measure uncertainty.
Severity: 2.5; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000008 / version 2

Originator: Econometrician; stance: MAINTAIN
The abstract states that the 'size and persistence' of uncertainty's effects 'depend crucially on the source of uncertainty', and the introduction says uncertainty has 'first-order effects' that differ by type. The only common-design support in the text is for macro versus financial uncertainty, via citations to Ludvigson et al. (2019), Carriero et al. (2018) and Londono et al. (2019), reported without magnitudes, persistence or identification. For the other types reviewed (policy, trade, geopolitical, world, asset-market), effects come from heterogeneous designs: bivariate VARs, recursive orderings, forecasting regressions and firm-level regressions. These differ in samples, shock normalization and outcome. They are never harmonized, so cross-source differences in size and persistence cannot be attributed to the source rather than the method. The conclusion lists endogeneity and causality as thinly explored, and the cited Ludvigson et al. title poses the exogenous-impulse versus endogenous-response question, which the survey does not engage. The headline should be limited to what the cited within-study comparisons show, and the causal vocabulary should be hedged.
The paper's headline, that effects depend on the type of uncertainty, is backed by a few side-by-side comparisons of macro versus financial uncertainty. It generalizes that to every type without comparable evidence and without addressing cause versus effect.
Severity: 5.0; confidence: 6.4
Late: False; later valid response opportunities: 2

### I000009 / version 1

Originator: Econometrician; stance: MAINTAIN
Divergences among measures are explained with untested narratives. The low VIX versus high EPU after 2016 is attributed to VIX's 30-day horizon, to ambiguity (Section 4), and elsewhere to other factors. The change in the U.S. inflation-uncertainty term structure is attributed to the Fed's January 2012 inflation target announcement. Variance swaps are said to 'follow a pattern more similar' to EPU, with no figure or statistic. The comparisons rely on normalised time-series plots, often with different frequencies and smoothing (12-month moving averages for EPU/TPU), and no correlations, lead-lag tests or factor decomposition. The paper offers several competing explanations for the same puzzle without discriminating among them.
The paper explains why different uncertainty gauges disagree by telling stories, but never checks the stories with numbers.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000010 / version 2

Originator: Econometrician; stance: MAINTAIN
The paper stresses that real-time and ex-post constructions differ in level and forecasting content (Rogers-Xu on JLN), yet does not apply that distinction to its own staff-computed series. The variance risk premium in Figure 23 is VIX² minus an 'in-sample forecast of realized variance' built from lagged RV, VIX², country implied volatility and two recent-return RV measures. Because VIX² is itself a regressor in the expected-variance equation, the premium depends on fitted coefficients that are not reported. It is also estimated over the full sample, so it is not an ex-ante quantity, and its level and sign could change with the estimation window. Figure 23's text reads the premium's behavior after 2016 and 2018 as informative. The paper gives no real-time version or sensitivity. Table A.1 does not mark which series are real-time, so readers cannot tell which are usable for monitoring. The fix is a clear classification, the forecasting equation with coefficients, and a recursive or out-of-sample alternative for the VRP.
The paper's variance risk premium uses a forecast fitted on the whole sample, so it isn't something a monitor could have computed at the time. The paper never says which of its series are real-time and which aren't.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000011 / version 1

Originator: Econometrician; stance: MAINTAIN
Several statements are imprecise or internally inconsistent. (a) 'A 1 percent decrease in volatility below its trend translates to a 1.01 percent increase in the probability of a crisis' leaves units (percentage points versus relative) and the specification unclear. (b) Figure 15's notes refer to 'four-quarter ahead euro area core CPI inflation' while the text and the Figure 16 notes describe U.S. core CPI. (c) Figure 17's notes say 'realized variance' while the text and the formula describe volatility, and annualisation is not stated for the '92 percent' figure. (d) Section 4 says 'On the left' twice for the two panels, while the notes describe top and bottom. (e) The Brenner–Izhakian ambiguity index is described as the expected product of the conditional mean and variance, and the conclusion that 'investors are more uncertain about the state of the economy' is drawn from an ETF intraday-return construction without addressing alternative readings. (f) The conclusion says 'we believe the list of measures presented in this paper is exhaustive', which the survey's scope does not support (for example, firm-level survey measures and other text-based indexes are only mentioned in passing).
A number of descriptions have unclear units, mismatched figure labels or overly strong interpretations that need to be fixed.
Severity: 3.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: Econometrician; stance: MAINTAIN
The three-part taxonomy is not a clean partition and is presented as a 'unified structure'. Scotti's index is labelled survey-based although it is built from squared data surprises relative to consensus forecasts. Quantile-regression growth- and inflation-at-risk objects are placed under 'news, survey and econometric' alongside indicators of uncertainty, though they are conditional-distribution forecasts. Section 4 mixes preference-based theory with a single empirical index. Table A.1 does not provide comparable attributes (horizon, frequency, real-time availability, forward- versus backward-looking, risk-neutral versus physical) that would let readers compare measures, even though the introduction says those dimensions are the key differences.
The way the measures are grouped does not neatly match what they actually are, and the summary table leaves out the very features the paper says matter most.
Severity: 3.0; confidence: 5.8
Late: False; later valid response opportunities: 4

### I000013 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The paper calls itself a 'comprehensive survey' and says in the conclusion 'we believe the list of measures presented in this paper is exhaustive', yet it states no search protocol or inclusion/exclusion criteria. The measures covered lean heavily on Federal Reserve Board staff and coauthor work, including unpublished mimeos and staff calculations (Caldara et al., Londono et al., Cascaldi-Garcia, Ferreira, Feunou et al., Aramonte et al., Datta et al., Grishchenko et al.). The same section later concedes that new measures will be added. Without a stated selection rule, coverage cannot be assessed and may reflect author-network selection rather than the state of the literature. The claim should be narrowed to a selective survey.
The paper says its list of uncertainty measures is exhaustive but never explains how measures were chosen, and many come from the authors' own circle.
Severity: 4.5; confidence: 6.8
Late: False; later valid response opportunities: 4

### I000014 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The abstract states that the size and persistence of uncertainty's effects 'depend crucially on the source of uncertainty'. The Introduction rests this on cited studies that contrast macro and financial uncertainty (Ludvigson et al., Carriero et al., Londono et al.). The body never reports those contrasts. It instead quotes isolated estimates from non-comparable designs: a 1.4% output decline at 10 quarters per one-SD WUI shock in 46 countries, a 1–2% investment decline for TPU in bivariate VARs, and a '1.01 percent' crisis-probability effect for low volatility. These differ in sample, outcome, horizon, shock normalization and identification, so they cannot show that the source drives the differences. The headline should be attributed explicitly to the cited comparative studies, with a table of their identification and effects, or softened to say that effects 'differ across studies and measures'.
The paper's headline says effects depend on the type of uncertainty. The support is in cited papers, but the survey itself does not show it and only lists unrelated numbers, so the claim should be attributed or softened.
Severity: 4.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000015 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Cross-measure statements rest on visual comparison of series with different frequencies, smoothing and scaling. In Figure 1 EPU and TPU are 12-month moving averages while the other series are not, and all are renormalized over 1985–2019. In Figure 31 the ambiguity index is multiplied by 10 to look 'comparable' to the VIX. The claims that financial uncertainty 'seems to be the only measure capturing the dot.com bubble' and that 'only certain types of uncertainty increase around most other crises' come from four series and a few episodes, with no correlation or event-study evidence. The horizon explanation of the low post-2016 VIX is hedged in the Introduction and Section 3.4.2. Section 4 then presents rising ambiguity as the interpretation of the same puzzle ('investors are more uncertain about the state of the economy') without reconciling the two. The wording should be calibrated, or the comparisons made on common smoothing and scaling, with at least simple correlations.
The paper eyeballs charts that were smoothed and rescaled differently and then draws conclusions about which measure picks up which crisis. These should be worded more cautiously or checked with simple statistics.
Severity: 3.5; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000016 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The Introduction says measures differ in horizon and in whether they can be computed in real time. Section 2.7 reports that the real-time JLN series has notably worse forecasting performance than the ex-post version. Table A.1 nevertheless has no column for frequency, horizon, sample span, units, vintage handling or real-time status. Readers therefore cannot tell which series could have been computed at the time. The one documented in-sample construction is the VRP expected-variance forecast (Figure 23 notes), covered under I000010. For the other series, such as the quantile-regression risk measures and the factor-based measures, the text does not state whether estimation is recursive or full-sample. The omission matters most for the COVID-era comparisons with the GFC. The fix is to add these attributes to Table A.1 or the text.
The paper says real-time availability matters but does not say which of its series were really available in real time. A few extra table columns would fix this.
Severity: 3.5; confidence: 5.8
Late: True; later valid response opportunities: 0

### I000017 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Several descriptions of data series are internally inconsistent. (a) Figure 15's note describes 'four-quarter ahead euro area core CPI inflation', while the text and Figure 16 refer to U.S. core CPI. (b) Figure 21's y-axis is labeled 'basis points' with a 0-4 range for the 90% width of the one-year-ahead funds-rate distribution, which is probably percentage points. (c) Table A.1 defines the skewness risk premium as option-implied minus expected realized skewness, while Section 3.4.3 defines it as the difference between upside and downside variance risk premia. (d) VXX is described as 'similar to the VIX ... but with a 9-day horizon', which conflates a futures-based ETN with an implied-volatility index. (e) Realized volatility is called 'realized variance' in Figure 17's notes, and annualization is unstated although values over 92 percent are quoted. (f) The FX paragraph says a long risk reversal protects against 'an unfavorable drop', while Figure 28 frames it as the cost of insurance against euro depreciation, so the March 2020 sign reading is ambiguous. (g) Table A.1 lists Reuters as the source of the Euro-USD risk reversals, while Figure 28's note says Bloomberg Finance LP. These are local and correctable, but the paper's stated value is precise definitions and replicable construction.
A few figure labels, units, definitions and sources contradict the text or each other. Readers who use the paper as a reference could misread the series. Each is easy to fix.
Severity: 3.5; confidence: 7.2
Late: True; later valid response opportunities: 0

### I000018 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The conclusion says the paper explains 'in detail' the calculation methods 'to facilitate the replicability of existing evidence'. But several measures are described only verbally, with no formulas or parameters for the Scotti index, the stochastic-volatility factors, the quantile-regression/skewed-t specifications, and the variance-risk-premium forecasting equation. Many plotted series are 'Federal Reserve Board staff calculations' on proprietary data (Bloomberg, OptionMetrics, ICAP, CME), and the Source column of Table A.1 often says only 'Website'. Replication data and code are not provided, and data vintages are not documented. The replicability claim is overstated.
The paper claims to explain methods well enough to be replicated, but many descriptions lack the details needed and some series rely on proprietary data with no code or data shared.
Severity: 4.0; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000019 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Option-implied 'cost of insurance' tails (Figures 25, 29) depend on interpolation in implied-volatility space and on constant implied volatility beyond the observed strike range. The paper acknowledges this and the law-of-one-price violation (footnote 13). It nevertheless interprets fine features: that the cost of insurance against a 10% rise was 'slightly higher' than against a decline during COVID, and that the December 2020 oil density is bimodal, reflecting 'two possible scenarios'. No sensitivity to extrapolation, no strike-coverage diagnostics and no confidence bands are shown. These are risk-neutral objects embedding state prices, so a larger up-tail price need not mean a higher rally probability. The readings should be hedged or accompanied by a robustness check.
Small differences in the tails of option-based distributions can come from modelling choices and risk premia. The paper reads them as specific investor views without showing they are robust.
Severity: 3.5; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000020 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The paper opens by stressing that carefully defining the nature of risk matters, but offers no explicit conceptual framework separating risk, uncertainty, volatility, ambiguity and disagreement. Section 4 begins 'we have treated risk and uncertainty interchangeably'. The taxonomy of three types in the abstract is not what Table A.1 uses (types such as 'Report-based', 'Derivatives', 'Asset markets', 'Econometric'). Scotti's index, built on squared surprises relative to Bloomberg forecasts, is labeled 'Survey-based'. Section 4 interprets Brenner and Izhakian's single-ETF ambiguity index as showing 'investors are more uncertain about the state of the economy', with an inconsistent description of the construction (bins, 'on the left ... on the left') and no validation against other ambiguity proxies. The synthesis is therefore a catalog more than an organizing framework.
The paper says clear definitions matter but never provides a framework that distinguishes the concepts, labels some measures inconsistently, and reads one ambiguity measure as proof of broad investor uncertainty.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000021 / version 1

Originator: Historian; stance: MAINTAIN
The abstract and the fourth 'lesson' state that uncertainty 'spills over across countries' and that 'transmission of risks is substantial, both across sectors and across countries'. The support offered does not establish transmission. The sentence that Brexit and euro-area business-cycle uncertainty 'increased uncertainty about the U.S. business cycle and weighed on U.S. growth and asset prices, as has uncertainty over COVID-19' has no citation. Londono (2013) and Londono and Wilson (2018) are cited for 'strong correlations' in volatility across countries. Correlation is not transmission, and a common global shock would produce the same pattern. The one transmission-type result is Londono et al. (2019), a Federal Reserve FEDS Note by the paper's own authors. The sector-level claim cites Bachmann and Bayer (2014), whose title and the paper's own description ('cross-sectional dynamics') concern investment dispersion across firms and the business cycle. That is not a result on transmission across sectors. The headline spillover conclusion therefore rests on uncited assertion, correlations, and self-authored work. It should be narrowed to co-movement, or supported with identified spillover studies.
The paper says uncertainty spreads across countries and sectors. The evidence is one uncited sentence, correlations between countries, and one note by its own authors, and one cited paper is about something else.
Severity: 4.0; confidence: 6.2
Late: False; later valid response opportunities: 2

### I000022 / version 2

Originator: Econometrician; stance: NARROW
The abstract and the fourth lesson assert that uncertainty 'spills over across countries' and that 'the transmission of risks is substantial'. The only transmission-type evidence described is a foreign real-economic-uncertainty result in a Federal Reserve FEDS Note by the paper's own authors (Londono et al. 2019). Its identification of foreign uncertainty shocks is not described. The remaining support is cross-country correlation of volatility and variance premia, which the paper reads as 'a sizeable global component'. Correlation is equally implied by common global shocks. The specific sentence that Brexit and euro-area uncertainty 'increased uncertainty about the U.S. business cycle and weighed on U.S. growth and asset prices' carries no citation. The Conclusion itself lists cross-country spillovers as thinly explored. The claim should be limited to co-movement plus the cited result, with its identification stated, or supported by identified spillover studies.
The paper says uncertainty spreads across countries. The support is mostly that measures move together, which could just reflect shared global shocks, plus one note by its own authors whose method is not described.
Severity: 3.8; confidence: 5.8
Late: True; later valid response opportunities: 0

### I000023 / version 1

Originator: Econometrician; stance: MAINTAIN
Section 3.2 reads Figure 19 as showing that 'Low volatility seems to presage stress events' and cites three episodes (late 1920s, mid-1990s, mid-2000s). Low volatility is defined as realized volatility below its one-sided HP trend, so the 'low' state occurs frequently by construction. Selecting a few events that were preceded by such episodes carries no information about predictive content without base rates, such as the share of low-volatility episodes not followed by crises or the false-positive rate. The out-of-sample predictive claims belong to Danielsson et al. (2018), and the plot adds nothing to them. The manuscript presents the figure as illustrating the result, and no crisis-conditional frequencies or timing statistics are shown. The statement should be attributed to the cited study's regressions or hedged. The '1 percent ... 1.01 percent' translation should state its units and the conditioning on a five-year low-volatility spell.
The paper picks a few crises that came after calm periods and says calm 'presages' crises. Calm periods are common, so without counting the calm periods that were not followed by crises this doesn't show much.
Severity: 3.5; confidence: 6.2
Late: False; later valid response opportunities: 2

### I000024 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Several narrative readings assign event-level timing to series that appear to be monthly, quarterly or rolling-window. The MPU text says the index 'declines in the immediate aftermath of the FOMC's 100 basis point cut ... of 15 March 2020' and concludes that the timing 'shows the ability of the index to capture the ex post and ex ante uncertainty'. The index follows the Baker et al. newspaper-share normalization, which is monthly, so a mid-month meeting cannot be separated from pre- and post-event articles in the same month. The WUI is quarterly, and Figure 17's RV uses a 22-trading-day rolling window that smooths and lags spikes. These frequency and window properties are not stated beside the event interpretations, and no event-window or lead–lag check is offered. The ex-ante versus ex-post claim for MPU is therefore not demonstrated by the evidence shown.
Some charts use monthly, quarterly or rolling-window data, but the text reads them as if they pinpoint reactions to a specific day, such as a mid-March policy meeting.
Severity: 3.0; confidence: 4.5
Late: False; later valid response opportunities: 2

### I000025 / version 1

Originator: Historian; stance: not yet stated
Several internal cross-references point to the wrong sections. Section 4 cites 'sections 3.2 and 3.4.4' for long episodes of low realized and option-implied volatility, but option-implied volatility is in 3.4.2 and 3.4.4 covers implied distributions. Section 3.4.7 says 'As with equities (see section 3.4.2)' for the currency variance risk premium and its components, but those are in 3.4.3. These are small, but they add to the definitional and labeling slips in a paper whose stated value is a traceable, unified structure.
A few 'see section X' pointers send readers to the wrong place, which makes the reference harder to use.
Severity: 1.5; confidence: 6.5
Late: True; later valid response opportunities: 0

## Availability and diagnostics


## Usage

Calls: 14; attempts: 14

Total tokens: 1500865

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
