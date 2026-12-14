# exp-12 review: COMPLETE

Run: 20261107_022603_bb29c337ce
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

This is a clear, tractable policy-oriented paper. Its sound core shows that, under optimal policy, global neutral-rate shocks are absorbed by policy rates while country-specific shocks move the exchange rate through the terms of trade. It also shows that spillovers when σ≠1 make each country's r* load on foreign fundamentals. It draws a useful distinction between information-sharing coordination and binding cooperation.

The weakest elements are three:
- the advertised 0.70 dollar–HLW correlation, which lacks inference, uses a chart-selected lag, and is not model-consistent (a stationary error set against a unit-root nominal index);
- the presentation of the r* term as an independent driver, when in the model it equals −a_t;
- policy conclusions on coordination gains and cooperation costs that are asserted rather than derived.

Several results also depend on special closures that are labelled as general. All three reviewers judged these problems repairable within the existing data and model through re-specification, derivation and claim narrowing. Novelty is LOW in the methodological, empirical and theoretical domains and MEDIUM in the policy domain. Insight is MEDIUM.

## Rationale

All three reviewers (Theorist, Econometrician, Policymaker) completed both debate rounds and their POST assessments. All three independently reached RESUBMIT with repair scope 2. Nobody retracted an issue. Several issues were narrowed during debate, and the current versions are summarised below.

Soundness of the theory. Every reviewer reports that the Section III model is internally coherent. The Theorist checked s_t = a_t + x_t, the gap-form Euler equation, the Phillips-curve slope and the discretionary inflation solution. A000001 also showed that the bad-news/good-news threshold (α<λ) follows from the displayed first-order condition, and that sub-point was removed from I000012.

The main interpretive problem is I000001, which overlaps I000014. With a stationary a_t, the present value of expected country-specific r* differentials equals −a_t. Within the model, eq. (3) is therefore the terms-of-trade condition restated, and the 'r* component' is not an independent driver of the exchange rate. A000007 narrowed this point, and both originators accepted the narrowing: the decomposition is not empty. It implies a testable restriction if expected r* differentials are measured independently, for example from the forward real yields in Figs. 2–3. The paper never runs that test. The current concern is therefore about framing and an unexploited test, not about the algebra.

The generality issues remain current in narrowed form:
- I000003 and I000018: 'without loss of generality' for the passive-foreign closure conflicts with eqs. (6) and (10), where foreign gap and price terms enter. The no-FX-adjustment and no-currency-war results rest on identical loadings, balanced trade and producer-currency pricing. A000008 persuaded the Theorist that the no-cooperation-gain result comes from σ=1 and is cited from CGG rather than produced by the closure.
- I000017: the 'policy rates do all the work' result needs unconstrained pass-through. Under the model's own s = a + x, a binding lower bound would open a gap and move the exchange rate.
- I000020: the model's r* is short-run and mean-reverting, while the motivation is a secular decline. Section V concedes this.

I000004 (the Section IV example is underived and the implied common component is modest and unreported) and I000005 (the Nash neutral rate depends on endogenous gaps) are held at moderate or low confidence. Their originators note that the relevant equations are garbled in the extracted text. I share that caution. The manuscript text available to me is also truncated in the middle of the σ=3 numerical example.

On I000007, the leading '‐' in point 5 ('In symbols ‐ Et Σ rH*t = at') may be a minus sign. If so, the sign is consistent with the derivation and only the index notation is inconsistent. This is a minor presentation matter.

Soundness of the empirical claim. The abstract presents a 'novel empirical regularity', and this is the weakest element of the paper. I000002, I000008 and I000013 converge on the same object and are linked as possible duplicates. They report:
- one simple correlation of 0.70;
- a 12-quarter lag described as one that 'appears to lead';
- no inference, sample statement, sign, or lead–lag profile;
- persistent series and a smoothed, generated r*;
- a lagging response that sits awkwardly with a forward-looking asset price.

A000005 adds a point that I find persuasive on the manuscript's own terms. Section III states that the nominal exchange rate 'must possess a unit root', yet the HLW VECM error is stationary by construction. Correlating the nominal TWD level with that error, without p_t and x_t as eq. (3) requires, is therefore not a model-consistent test.

I000009 (narrowed) records a disagreement that remains open. A000004 argues that the Fig. 4 series is the right type of object (a level r* differential) and could proxy for the present value if it is persistent. A000012 replies that the model's differential is mean-reverting by construction, while HLW's is a trend object, so the horizon, persistence and weights do not match. The originator kept the narrowed version.

I000019 was narrowed after A000013. Its firmer element is look-ahead: two-sided smoothed estimates undermine reading the error as 'leading' the dollar. Reverse causality remains a secondary, unquantified concern. I000010 notes that the global-factor evidence in Section II is visual. The paper itself concedes the UK fit is 'much looser', and nobody challenged this issue.

Some narrowed versions arrived late with no further response opportunities: I000001 v2, I000009 v2, I000012 v2, I000014 v2 and I000019 v2. Their current forms are untested by peers. However, they are narrowings that the debate prompted, not new objections.

Soundness of the policy conclusions. I000006, I000011, I000015 and I000016 agree that the abstract's claims about 'substantial' coordination gains and about credibility costs that 'swamp' benefits are not derived from the models. Sections III–IV assume that r* and its drivers are observed. A000003 and A000009 add two points:
- In the paper's own example, foreign productivity enters home r* with a small weight. This reading rests on garbled equations and is held at moderate confidence.
- The paper itself notes existing information exchange at the G7, G20, IMF and BIS, so the marginal gain from further sharing is undefined.

A000010 and A000011 disagree over whether the information-friction critique applies symmetrically to the Nash rule. The Theorist's distinction holds: the communication friction against cooperation is separate from unobservability. Neither side disputes that no welfare ranking of the two regimes is offered.

Stated novelty. All three reviewers rate methodological, empirical and theoretical novelty LOW and policy novelty MEDIUM. The reasons given are:
- the model reuses the Galí–Monacelli and CGG frameworks;
- the decomposition is a rearrangement of existing conditions;
- the only new empirical fact lacks inferential support;
- the coordination-versus-cooperation distinction is a useful but informally argued policy framing.

I accept these ratings. I note that for an expository policy paper, LOW formal novelty does not by itself argue for rejection.

Insight. All three reviewers rate insight MEDIUM. The global versus country-specific r* intuition is clear, and so is the argument for why depreciation after a country-specific r* decline is not beggar-thy-neighbour under balanced trade. The insight is limited because the r* channel is productivity relabelled, the empirical link is weak, and the policy payoffs are conjectural.

Repair scope. All three reviewers assess level 2: substantial work within the existing data and model. The needed work is a re-specified dollar exercise, a derivation of the Section IV example, and either formalisation or explicit downgrading of the coordination and closure-dependent claims. The conceptual core survives, so the paper remains substantially the same. The advertised empirical regularity and the 'substantial gains' policy headline are not supported as stated. RESUBMIT is the appropriate verdict.

## Author letter

Dear Author,

The reviewers found the two-country framework transparent and the central intuition useful. Global neutral-rate shocks can be absorbed by policy rates with no exchange-rate adjustment, while country-specific neutral-rate shocks move the currency through the terms of trade, and that depreciation is not beggar-thy-neighbour under balanced trade. The distinction between information-sharing coordination and binding cooperation is also a valuable framing for policy audiences. The reviewers checked the Section III derivations and found them internally consistent, including the bad-news/good-news threshold.

The revision should address the following concerns, which are the paper's most prominent claims.

1. The empirical regularity is not yet supported. The 0.70 correlation is reported without inference, sample period, expected sign or robustness, at a 12-quarter lag that appears to have been read from the chart. It pairs the nominal trade-weighted dollar level, which your model says has a unit root, with the HLW VECM error, which is stationary by construction. It omits the p_t and x_t terms that eq. (3) requires. It uses full-sample smoothed r* estimates, which makes a 'leads' interpretation problematic. The HLW trend differential also differs in horizon, persistence and weighting from the model's short-run bilateral differential.

2. Within the model, the present value of expected r* differentials equals −a_t. Please present eq. (3) as linking two measures of the same state variable, not as r* independently driving the exchange rate. The reviewers agree that this framing gives the decomposition real empirical content: it implies a restriction you could test with the forward real-yield measures you already show in Figs. 2–3.

3. The Section III closure is not 'without loss of generality'. Foreign gap and price terms appear in your own eqs. (6) and (10). Please state the conditions behind the no-FX-adjustment and no-currency-war results: identical loadings, a passive foreign block, balanced trade and producer-currency pricing. Attribute the no-cooperation-gain result to σ=1 and the cited CGG framework. Discuss the effective lower bound and r* uncertainty as qualifications to 'policy rates do all the work'. Note that the model's mean-reverting r* does not represent the secular decline that motivates the paper.

4. The claims that coordination gains 'could be substantial' and that credibility costs could 'swamp' the benefits of cooperation are not derived from your models, which assume observed drivers. Please either add a simple signal-extraction and welfare exercise, measured relative to existing information exchange, or present these claims explicitly as conjectures.

5. Please derive the Section IV σ=3 example step by step. Report the implied cross-country r* correlation and how much of r* is common. Clarify how the gap terms affect the separation between the business-cycle and r* components.

Several equations were difficult for the reviewers to verify. Some appeared garbled, eq. (16) is numbered twice, and the notation in point 5 is ambiguous. Please fix these.

We believe these changes are feasible with your current data and model, and that they would make the paper's contribution considerably more credible.

## Revision path

1) Empirical section. State the sample and data vintage. Analyse the order of integration of the dollar, the HLW error and a model-consistent left-hand side (e − p − x, or a real/PPP-deviation measure). Regress that measure on the r* differential, with p_t and x_t included as eq. (3) requires. Report HAC or bootstrap inference that accounts for persistence and the generated, smoothed regressor. Show the full lead–lag profile, including positive leads, and state the expected sign. Use real-time or one-sided r*, or market-based expected-r* measures. Either reconcile the trend-versus-short-run, cointegrating-weight and multilateral-index mismatches, or present the correlation as motivating only, and drop the 'novel regularity' language if it does not survive.
2) Reframe eq. (3). State that the present value of the r* differentials equals −a_t in the model. Present the decomposition as a restriction between independently measured expected r* differentials and −(e − p − x). Test it with the forward real-yield data in Figs. 2–3, or present it as a proposed test.
3) Section II. Quantify the common factor in the HLW r* estimates (a factor model or variance share with uncertainty), and address common-method artefacts.
4) Section IV. Provide the full derivation of eqs. (11)–(18) and of the σ≠1 Phillips curve, welfare weight and Nash first-order conditions. Report the implied r*–r*F correlation and the contribution of the gap terms, and clarify the interaction between the business-cycle and r* terms.
5) Generality. Replace 'without loss of generality' with explicit conditions. Show how foreign gap and price terms enter. Attribute the no-cooperation-gain result to σ=1 and the cited CGG framework. Prove or drop the claim about non-stationary cointegrated productivity. Qualify the no-FX-adjustment, 'do all the work' and no-currency-war claims for the effective lower bound, r* measurement uncertainty, and the gap between the model's transitory r* and the secular decline.
6) Policy claims. Either add a simple signal-extraction and welfare comparison (Nash with and without pooled information, against cooperation) that measures the marginal value over existing central-bank exchanges and addresses institutional constraints, or recast the coordination-gains and credibility-cost conclusions in the abstract and Section IV as conjectures.
7) Presentation. Fix the duplicated eq. (16), the notation and sign in point 5, and the garbled equations.

## PRE assessments

### Theorist: OK

Verdict: RESUBMIT
The formal skeleton is sound and the intuition is useful, but several headline claims outrun the supporting analysis. The 'r* factor' in the exchange rate decomposition is largely a relabeling of productivity and gap terms. The empirical 'regularity' is a lag-selected correlation that conflicts with the model's own forward-looking asset-price logic. The Section IV global-factor claim and the 'substantial gains to coordination' claim are asserted from a single numerical example and informal discussion. None of these defects is fatal to the project, but the claims need narrowing and the derivations and empirics need real repair.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the CGG (2002) and Gali-Monacelli (2005) frameworks and an off-the-shelf HLW system. The only new construct is a decomposition of the exchange rate that is close to an identity. |
| empirical | LOW | The only new empirical element is a single correlation (0.70) between the trade-weighted dollar and a lagged HLW VECM error, with no inference or robustness. The remaining figures are descriptive comparisons of r* with TIPS forwards. |
| theoretical | LOW | The exchange-rate/r* decomposition is a bounded, somewhat new restatement of known model solutions. The claim that spillovers create a global factor in r* is plausible but not carefully established. |
| policy | MEDIUM | The distinction between coordination (information sharing on unobserved r* and potential output) and cooperation (binding rules reacting to foreign inflation), together with the communication-credibility argument, is a useful policy framing. It is argued informally and not quantified. |

Insight: MEDIUM — The 'passing r* through to policy does all the work' intuition and the contrast between country-specific and global r* components are illuminating. The depreciation-with-high-productivity story, the bad-news-good-news condition, and the Orphanides-style point about unobserved inputs add to this. However, parts of the mechanism are accounting identities presented as drivers, and the policy-coordination payoffs are asserted rather than derived.
Repair scope: 2 — The theory can be retained, but the paper needs a substantially reworked presentation of the decomposition and a clear statement of what is identity versus mechanism. It also needs a fuller derivation of Section IV (coefficients, signs, correlations), a properly specified and tested empirical exercise, and either a formal treatment of the coordination claims or a substantial narrowing of them. All of this is feasible within the existing model and data.
Revision path: (1) State explicitly that the PV of country-specific r* differentials equals −a_t in Section III, and reframe the decomposition as a restatement of terms-of-trade determination. In Section IV, show how the telescoping of gap terms in (9)/(10) affects the separate 'business cycle' and 'r*' components. (2) Provide the full derivation and parameter mapping of (11)–(18), and report the implied cross-country correlation of r* (including sign) under independent productivity. (3) Redo the empirical exercise: motivate the horizon from theory or justify it, use real-time or one-sided r* estimates, address persistence and spurious correlation, report inference and robustness, and test the model-implied relationship including p_t and x_t. (4) Narrow the claims about gains from coordination and costs of cooperation, or add a signal-extraction extension that quantifies them. (5) State that the 'no exchange rate adjustment to global shocks' and 'no gains from cooperation' results depend on the special closure (σ=1, Cobb-Douglas, passive foreign country). (6) Clean up notation and sign inconsistencies.

### Econometrician: OK

Verdict: RESUBMIT
As a theoretical note the paper is coherent and illuminating, but its empirical claim ('novel empirical regularity', 0.7 correlation at a 12-quarter lag) is presented without inference, robustness or a theoretical rationale for the lag. The data evidence does not test the model: the HLW r* is a long-run trend, while the model's r* is a short-run flexible-price rate. The policy conclusions, namely that coordination gains are substantial and that cooperation has credibility costs, go beyond what the models show. The central theoretical message survives, but the empirical and policy claims need substantial recalibration or supporting analysis.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper uses existing DSGE machinery and the existing HLW VECM output, with no new estimation or identification method. |
| empirical | LOW | The only new empirical fact is a single correlation (0.70) between the dollar and a 12-quarter lag of the HLW equilibrium error. It comes with no inference, no robustness and no test of the model's prediction, so it is a weak new fact. |
| theoretical | MEDIUM | The exchange-rate decomposition in terms of the present value of expected neutral-rate differentials, and the 'global shock does all the work through policy rates' result, are a useful bounded extension of known models. The point that spillovers (σ≠1) create a global r* factor even with independent productivity is also a modest new ingredient. The results rest on special-case assumptions. |
| policy | LOW | The case against binding cooperation and for information-sharing coordination is an argument rather than a quantified finding. The credibility-cost claim is asserted without evidence or modelling. |

Insight: MEDIUM — The paper offers a useful intuition for separating global from country-specific r* shocks in exchange-rate determination. It also explains why correlated policy does not imply coordination, and it distinguishes coordination from cooperation. This illumination is bounded by special-case assumptions and by a weak link between model and data.
Repair scope: 2 — The empirical section needs proper time-series inference and robustness (real-time vs smoothed r*, lag selection, stationarity, sign, uncertainty bands). The model-data mapping and the coordination claims need to be either substantiated or toned down. The model itself and its basic message can largely stay, so this is substantial work within the current framework and data.
Revision path: (1) Treat the 0.70 correlation as exploratory unless it is backed by proper inference. This needs a stationarity and cointegration analysis between the dollar and the equilibrium error, HAC or bootstrap inference that accounts for estimation error in r*, and a lag chosen by a pre-specified criterion or reported across all leads and lags. It also needs sample sub-period stability, real-time or filtered r* vintages, and an explicit statement of the expected sign. (2) State clearly how the HLW long-run equilibrium error maps (or does not map) to the model's short-run flexible-price r* differential. Where possible, derive or test an implication of the present-value formula, for example by regressing the exchange rate on forecasts of r* differentials. (3) Quantify the global factor in Section II with uncertainty bands and a formal factor or variance-share measure. (4) Either calibrate the gains from coordination (information sharing) and the credibility costs of cooperation, or reword the abstract and conclusions to present them as conjectures. (5) Qualify the 'without loss of generality' claim and the 'no exchange-rate adjustment to global shocks' result as dependent on the special-case assumptions. Correct the duplicated equation numbering and the typos, and show the algebra behind the numerical example.

### Policymaker: OK

Verdict: RESUBMIT
The paper makes a coherent, well-motivated policy argument inside a standard model, and the cooperation-versus-coordination distinction is useful. Its two most distinctive claims are weakly supported. The first is the empirical dollar-versus-lagged-r*-error regularity, which has no statistical treatment, an ad hoc lag, and no clear link to the model. The second is the policy claims about coordination and cooperation, whose costs and benefits are asserted rather than shown. The policy-facing conclusions also rely on a stylized setting that omits r* uncertainty, the effective lower bound, and financial linkages. The central model results are internally sensible, so the project is repairable as the same paper with narrower claims and added analysis.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper applies a known DSGE framework (Gali-Monacelli, CGG 2002, Clarida 2014) and extends it only by rewriting the exchange rate in terms of r* differentials. The empirical exercise is a simple correlation of two plotted series with an ad hoc lag. There is no new method. |
| empirical | LOW | The paper offers one claimed "novel empirical regularity", a 0.70 correlation between the trade-weighted dollar and the 12-quarter-lagged HLW VECM error. It is not tested, its sample is unspecified, and it is not tied to the model. Figures 1-3 reuse existing HLW and market-implied estimates. The fact is potentially interesting but is not established. |
| theoretical | LOW | The exchange-rate decomposition largely re-expresses the goods-market equilibrium condition (s_t = a_t + x_t, e_t = s_t + p_t) using the stationarity identity. The spillover result that r* depends on foreign productivity comes from CGG (2002). The new elements are interpretive rather than new model structure. |
| policy | MEDIUM | Framing coordination as information pooling on unobservable r* and potential output, and distinguishing it from binding cooperation, is a useful and policy-relevant contribution. The credibility and communication argument against cooperation is also a useful addition. Both are asserted rather than modeled or quantified, which limits the novelty to a bounded advance. |

Insight: MEDIUM — The paper gives clear intuition. A global r* shock can be absorbed by common policy-rate moves, while a country-specific r* shock requires exchange-rate adjustment. Even with independent productivities, cross-country spillovers create a global factor in r*. Cooperation requires rules that react to foreign inflation, which is hard to communicate. The illumination is bounded because several of the headline claims rest on a special-case model and on assertion.
Repair scope: 2 — Substantial work is needed, but within the same paper. The empirical regularity needs proper time-series treatment and a model-consistent specification. The coordination and cooperation claims need either a signal-extraction or welfare-loss calculation or a substantial narrowing. The policy prescriptions need to address r* uncertainty and the effective lower bound. The generality claims must be qualified or tested against alternatives.
Revision path: 1) Redo the empirical section. State the sample and data vintage. Treat persistence and nonstationarity (differences or cointegration tests), and report inference that accounts for the generated-regressor and smoothing problems in HLW r*. Pre-specify the lead, or show robustness across leads. Include controls such as rate differentials and risk measures. Reconcile the 12-quarter lag with the model's contemporaneous, forward-looking exchange rate. Tone the claim down if it does not survive. 2) Be explicit that eq. (3) is the goods-market condition rewritten, and say what identifies an "r* channel" separately from productivity and terms of trade. 3) Either formalize the coordination gains (a simple signal-extraction model of r* with foreign information) and quantify the cooperation welfare gains in the σ≠1 calibration, or restate the "substantial gains" and "credibility costs swamp benefits" claims as conjectures. Discuss institutional feasibility: mandates, independence, confidentiality, strategic reporting. 4) Add discussion of r* measurement uncertainty and the effective lower bound as qualifications to "pass r* through one for one" and "policy rates do all the work". 5) State the conditions (symmetric loadings, balanced trade, no financial flows, passive foreign block) under which the no-currency-war result holds. Prove or drop the non-stationary-productivity claim. Fix the duplicated equation numbering.

## POST assessments

### Theorist: OK

Verdict: RESUBMIT
The formal skeleton is coherent: the Section III closure is internally consistent, and the intuition about global versus country-specific r* is useful. The paper's distinctive claims are weaker than presented. (i) The 'r* factor' in the exchange rate is the productivity level restated, which is a useful link to measurable expectations but not an independent driver. (ii) The empirical 'regularity' pairs a stationary VECM error with a nominal index level that the model says has a unit root. It uses a chart-selected 12-quarter lag, smoothed two-sided r*, no inference and no p_t or x_t controls. Its horizon and weights also do not match the model's short-run bilateral differential. (iii) The Section IV global-factor claim rests on one underived example whose own coefficients imply a modest, unquantified common component. (iv) The policy conclusions on coordination gains, credibility costs and 'no currency war' are conjectures, or depend on the special closure, σ=1, and the neglect of the lower bound and r* uncertainty. The debate corrected some of my sub-points: the α<λ condition is derivable, the Fig. 4 series is the right kind of object, and the no-cooperation-gain result is σ=1-driven. It left the core concerns intact. These problems are repairable within the same paper through re-specification, derivation and claim-narrowing, so RESUBMIT rather than REJECT.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the Gali–Monacelli and CGG (2002) DSGE frameworks and the published HLW cointegrating vector. It introduces no new estimation, identification or solution method. The exchange-rate decomposition is a rearrangement of the goods-market and asset-market conditions, not a new tool. |
| empirical | LOW | The only new empirical fact is a single 0.70 correlation between the trade-weighted dollar and the HLW VECM error lagged 12 quarters. It has no inference, no stated sample or sign, and a lag read off a chart. It is not established as a regularity and is not tied to a model-implied restriction. Figs. 1–3 reuse existing HLW and market-forward series descriptively. |
| theoretical | LOW | The exchange rate as price level plus gap plus the PV of expected r* differentials is correct. Within the model, however, the PV term equals −a_t, so it restates terms-of-trade determination. It could gain content if expected differentials were measured independently, but the paper does not exploit this. The spillover-induced co-movement in r* for σ≠1 comes from the CGG framework and is shown only in one underived numerical example. Both results are bounded, special-case, and mostly interpretive. |
| policy | MEDIUM | Separating information-sharing coordination from binding cooperation is a useful framing. So are the argument that cooperation requires rules reacting to foreign inflation and the communication-credibility concern. These are bounded advances because they are argued informally, with no signal-extraction or welfare analysis. They are also qualified by the lower bound, r* uncertainty and the model's transitory-r* scope. |

Insight: MEDIUM — The paper clearly separates global from country-specific r* components. Under optimal policy a global shock is absorbed by policy rates, while a country-specific shock needs exchange-rate adjustment tied to the terms of trade. This also explains why such depreciation is not a currency war. The coordination-versus-cooperation distinction is useful. The illumination is bounded because the 'r* channel' is productivity restated, the example is underived, and the policy payoffs are asserted.
Repair scope: 2 — The model and message can stay. The work needed is substantial but within current data and design. It consists of three parts. (a) Redo the dollar exercise with a model-consistent left-hand side (e − p − x or a real measure), pre-specified or fully reported leads and lags, persistence-robust inference, and real-time or one-sided r*. (b) Derive the Sec. IV example and report the implied cross-country correlation. (c) Either formalize or narrow the coordination, cooperation and closure-dependent claims.
Revision path: 1) Reframe eq. (3): state that the PV of country-specific r* differentials equals −a_t. Present the decomposition as a link between terms-of-trade news and measurable expected r* differentials, and test the implied restriction with forward real-yield or survey differentials. 2) Redo the dollar exercise. Use e − p − x or a real or PPP-deviation measure, since the model implies a unit-root nominal rate and the HLW error is stationary. State the expected sign, report all leads and lags with persistence-robust inference, use real-time or one-sided r*, and discuss feedback from the dollar into the LW inputs. Reconcile the horizon and weight mismatch between HLW trend r* and the model's short-run bilateral differential. 3) Derive eqs. (11)–(18) in full, report the implied r*–r*F correlation and the gap-term contribution, and clarify how the telescoping of gap terms affects the 'business cycle' versus 'r*' split. 4) Qualify 'without loss of generality' and the no-FX-adjustment and no-currency-war results. Show how foreign gap and price terms enter, and state that the no-cooperation-gain result comes from σ=1 and the cited CGG framework. Prove or drop the non-stationary-productivity claim. 5) Either add a simple signal-extraction and welfare exercise, or reword the 'substantial gains from coordination' and 'credibility costs swamp benefits' claims as conjectures. Address the marginal value over existing information exchange, and apply information and communication frictions to both the Nash and cooperative rules. 6) Discuss the effective lower bound and r* uncertainty as qualifications to 'policy rates do all the work'. Fix equation numbering and sign inconsistencies.

### Econometrician: OK

Verdict: RESUBMIT
The theoretical core is a coherent, tractable and mostly sound illustration. The problems lie in the claims built on it. The 'novel empirical regularity' is a single correlation at a data-chosen 12-quarter lag. It has no inference, uses a stationary VECM residual against an I(1) nominal index, and mixes two-sided smoothed HLW trend estimates with a model about transitory flexible-price rate differentials. The Sec. II global-factor evidence is visual. The coordination-gain and credibility-cost conclusions are not derived from the models, and the generality of several results is overstated relative to the special closure. None of this makes the project a different paper, since the model can be retained. The empirical and policy claims must be redone or substantially narrowed, so resubmission is the appropriate verdict.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the Gali-Monacelli/CGG DSGE machinery and the published HLW cointegrating vector. It introduces no new estimation, identification or inference method. The empirical exercise is a simple lagged correlation of two plotted series. |
| empirical | LOW | The only new empirical fact is one correlation (0.70) between the trade-weighted dollar and the 12-quarter-lagged HLW equilibrium error. It has no inference, no stated sample, a lag apparently chosen by inspection, and no sign discussion. A new fact built from standard objects can count, but this one is not established as a regularity. Figures 1-3 are descriptive comparisons of existing series. |
| theoretical | LOW | The exchange-rate decomposition restates the terms-of-trade condition. Under the model's stationarity assumption the present value of expected r* differentials equals minus a_t. It is useful because it ties the exchange rate to measurable expected-rate differentials and implies a testable restriction, but the paper does not exploit this. The spillover-driven global factor in r* comes from the CGG framework and is illustrated by a single numerical example with no derivation. |
| policy | MEDIUM | Separating information-sharing coordination from binding cooperation is a useful policy framing. So is the point that a global r* shock needs no exchange-rate adjustment when policy rates pass it through. The coordination-gain and credibility-cost claims are asserted rather than modelled or quantified, which bounds the advance. |

Insight: MEDIUM — The paper clearly separates the country-specific component of r* (which moves the exchange rate) from the global component (absorbed by policy rates). It explains why depreciation after a country-specific r* decline is not 'beggar thy neighbor' under balanced trade. It also shows how spillovers make each r* depend on foreign fundamentals. The illumination is bounded. Part of the mechanism is an identity read as a driver, the empirical link to the model is weak, and the policy payoffs are conjectural.
Repair scope: 2 — The theory can stay. The dollar exercise needs a specification and inference that fit the model: a model-consistent dependent variable (e − p − x or a real rate), unit-root and cointegration treatment, a pre-specified or fully reported lead-lag profile, and real-time or one-sided r*. The coordination claims need either a signal-extraction calculation or a clear downgrade to conjecture. The special-case assumptions need explicit conditions attached. All of this is feasible with the current data and model, but it is substantial work.
Revision path: (1) Redo the empirical section. State the sample and data vintage. Test the order of integration of the dollar, the equilibrium error and any model-consistent left-hand side. Regress e − p − x, or a real-rate measure, on the r* differential. Report HAC or bootstrap inference that accounts for the generated-regressor and smoothing problems. Report the full lead-lag profile, including positive leads, rather than a single inspected 12-quarter lag. State the expected sign. Use real-time or one-sided r* estimates, or a market-based expected-r* measure. (2) Say plainly that the PV term equals −a_t in the model. Reposition the decomposition as a testable restriction between forward-based expected r* differentials (Figs. 2-3) and −(e − p − x), and run that test if possible. (3) Explain how the persistent HLW trend differential maps to the model's transitory short-run differentials, and why the weights and the multilateral dollar are appropriate. Otherwise present the correlation as motivating only. (4) Quantify the global factor in Sec. II with a formal common-factor or variance-share measure and uncertainty bands. (5) Derive the Sec. IV example step by step, report the implied cross-country correlation of r*, and either add a signal-extraction calculation for the value of pooled nowcasts or recast the coordination and credibility-cost claims as conjectures. Compare Nash and cooperation on a common footing. (6) State the conditions behind the 'without loss of generality', no-FX-adjustment and no-currency-war claims, and discuss the effective lower bound and the stationarity requirement. Fix the equation numbering and sign inconsistencies.

### Policymaker: OK

Verdict: RESUBMIT
The paper is a coherent, tractable policy-oriented note. The cooperation-versus-coordination distinction and the global/country-specific r* intuition are useful. Its most distinctive deliverables are weakly supported. The empirical regularity has no inference, a data-chosen 12-quarter lag, a persistent estimated regressor, a stationary dependent object that cannot match a unit-root nominal rate, and a horizon mismatch with the model. The coordination-gains and cooperation-cost conclusions are not derived from the models, and the information-friction logic is applied to cooperation but not to the Nash baseline. The policy prescriptions assume r* known and unconstrained rates, and they rest on a short-run mean-reverting r* that does not represent the persistent low-r* episode in the motivation. In debate, several of my points were narrowed. The Fig. 4 series is a level r* differential of the right type, and the r* term has testable content if expected differentials are measured independently. The no-cooperation-gain result comes from σ=1 and not from the passive foreign closure. These narrowings reduce the severity of the theory-interpretation concerns but leave the empirical and policy-support gaps intact. The project remains the same paper, so I recommend resubmission with narrowed claims and substantial added analysis.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The paper reuses the Gali-Monacelli, CGG (2002) and Clarida (2014) frameworks and takes the HLW cointegrating vector as given. The empirical test is a simple lagged correlation of two plotted series. No new estimation, identification or solution method is introduced. |
| empirical | LOW | The one new fact is a 0.70 correlation between the dollar and the HLW equilibrium error lagged 12 quarters. It has no inference, no sample or sign discussion, no robustness, and a data-chosen lag. Its mapping to the model's present-value r* term is weak. Figures 1-3 reuse existing estimates descriptively. |
| theoretical | LOW | The exchange-rate decomposition is the goods-market and terms-of-trade condition rewritten using a stationarity identity. The PV of r* differentials equals minus a_t. It has potential empirical content if expected r* differentials are measured independently, but the paper does not exploit this. The spillover-driven global factor in r* is inherited from CGG and illustrated by one underived numerical example. |
| policy | MEDIUM | Separating coordination (pooling information on unobserved r* and potential output) from binding cooperation (rules reacting to foreign inflation), and adding a communication-credibility argument against the latter, is a useful and policy-relevant framing. It is entirely conjectural. There is no signal-extraction model, no marginal-value counterfactual relative to existing G7/IMF/BIS exchanges, and no institutional analysis. The novelty is therefore a bounded conceptual advance. |

Insight: MEDIUM — The paper gives clear intuition. A global r* shock can be absorbed by common policy-rate moves with no FX adjustment, while a country-specific r* shock moves the currency. Depreciation with high productivity is not beggar-thy-neighbor under balanced trade. Spillovers make each r* depend on foreign fundamentals. This is bounded because several policy conclusions are asserted rather than derived, and the r* term is productivity restated. The setting is short-run and stationary, which differs from the secular-r* motivation.
Repair scope: 2 — The model can stay. The empirical exercise needs proper time-series treatment (stationarity, inference, real-time or filtered r*, pre-specified or robust lag, a model-consistent dependent variable such as e−p−x, an explicit sign). The coordination and cooperation claims need either a signal-extraction and welfare exercise or explicit downgrading to conjecture. Implementation caveats (r* uncertainty, ELB, persistence versus the model's short-run r*, closure dependence) need to be added. This is substantial work within the existing design and data.
Revision path: 1) Redo the dollar exercise: state sample and vintage, treat persistence (cointegration or differences), give HAC or bootstrap inference that accounts for the generated and smoothed r*, report results across leads and lags, state the expected sign, and use a model-consistent left-hand side (e−p−x or a real rate) with p and x included. Use real-time or one-sided r* if possible. If the result does not survive, drop the 'novel regularity' language. 2) Say plainly that the PV of r* differentials equals −a_t in the model. Reframe the decomposition as expected r* differentials and the terms of trade measuring one state variable. Use forward real-yield differentials to test the implied restriction, or present it as a possible test. 3) Either build a simple signal-extraction model of r* with foreign information and compute the marginal value over existing central bank exchanges, or restate 'substantial gains' as a conjecture. Do the same for the credibility-cost argument, and discuss the legal and mandate limits on data sharing. Apply the information-friction critique symmetrically to the Nash rule. 4) Qualify 'pass r* through one for one' and 'rates do all the work' for r* measurement uncertainty and the effective lower bound, using the model's own link s=a+x. 5) State the closure conditions (passive foreign block, identical loadings, σ=1, balanced trade, producer-currency pricing) behind the no-FX-adjustment and no-currency-war claims, and attribute the no-cooperation-gain result to σ=1 and the cited literature. Say that the model's short-run, mean-reverting r* cannot represent the secular post-crisis decline that motivates the paper. 6) Add the derivation and implied cross-country correlation for the Sec. IV example. Fix the duplicated equation numbering and the sign inconsistency in point 5.

## Current issue record

### I000001 / version 2

Originator: Theorist; stance: MAINTAIN
In Sec. III, with s_t = a_t + x_t, e_t = s_t + p_t and stationary a_t, the identity a_t = −E_tΣ_{i≥1}Δa_{t+i} makes the PV of expected country-specific r* differentials equal to −a_t. The 'r* term' in eq. (3) is therefore the productivity level restated, and a transitory productivity shock moves both the expected r* path and the exchange rate. The decomposition is not wrong, and it has empirical content if expected r* differentials are measured independently (for example from forward real yields): it then implies the testable restriction that the measured PV of expected differentials equals −(e − p − x). The paper does not exploit this restriction. Its dollar exercise uses a contemporaneous trend-r* residual that cannot test it. The abstract and Sec. III headline ('an expected decline in the path of the real neutral policy rate reflected in a depreciation') nonetheless present r* as an independent driver. No source of variation separates r* expectations from productivity in the model. The defensible claim is that expected r* differentials and the terms of trade are two measures of the same state variable, not that r* drives the exchange rate.
In the model the 'r* term' in the exchange rate equation is productivity in another form. It is useful because it ties the currency to measurable rate expectations. It should not be presented as r* separately pushing the currency, and the paper does not use it to run the test it implies.
Severity: 4.5; confidence: 7.0
Late: True; later valid response opportunities: 0

### I000002 / version 1

Originator: Theorist; stance: MAINTAIN
The 'novel empirical regularity' (correlation 0.7 between the trade-weighted dollar and the HLW VECM equilibrium error lagged 12 quarters) is not an adequate test of the model for several reasons. (i) The 12-quarter lag is chosen from the data by inspection ('appears to lead by about 12 quarters') with no theory or pre-specification. (ii) The model implies a forward-looking asset price that reflects the current PV of expected differentials, so it predicts a contemporaneous or leading relationship. A dollar that follows the error by 12 quarters is at odds with that logic. (iii) The model's r* is a short-run, stationary-mean flexible-price concept, whereas HLW's r* contains persistent trend components, and the paper acknowledges this mismatch in the conclusion. (iv) HLW estimates are full-sample, smoothed, and highly uncertain, so there is look-ahead and measurement error. (v) A nominal index level is correlated with a persistent stationary error without inference, with a short effective sample, and without controls for p_t and x_t, which equation (3) requires. No standard errors, robustness checks, sign discussion or out-of-sample evidence are given.
The headline correlation could be a coincidence of a hand-picked lag on slow-moving series, and its timing does not match what the model predicts.
Severity: 6.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000003 / version 2

Originator: Theorist; stance: MAINTAIN
The Section III closure (foreign always at potential, constant foreign price, R^F = r*F) is not 'without loss of generality'. The paper's own general expressions show that the foreign output gap and foreign price level enter the exchange rate: (6) and (10) contain terms in (x − x^F) and (p − p^F), and Sec. IV says its equations 'simplify to their counterparts in Section III' at σ=1, which holds only after setting x^F = 0 and p^F = 0. Balanced trade with Cobb-Douglas preferences gives s_t = a_t + x_t − x^F_t when foreign output deviates from potential. A foreign cost-push shock would then move the exchange rate and the home terms of trade, and the foreign gap would enter the home Euler equation. The Sec. III statements that exchange rates depend only on home variables and that global shocks need no adjustment are therefore valid only under this closure. Separately, the 'no gain to cooperation' result (point 2) is driven by σ=1 and Cobb-Douglas preferences, not by the passive foreign block. It is cited from the CGG literature rather than derived here, and no Nash-versus-cooperative welfare comparison is shown for this model. Point 7 ('not a currency war') is likewise asserted. The abstract and Introduction present these as general implications.
The 'general' conclusions come from a setup where the foreign country is switched off. The paper's own richer model shows foreign conditions do affect the exchange rate. The no-gains-from-cooperation result comes from other special assumptions and is cited rather than shown.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000004 / version 2

Originator: Theorist; stance: MAINTAIN
The Sec. IV claim that each r* carries a 'global factor' even with independent productivities is supported only by a single numerical example (σ=3, φ=1) whose derivation from (11) is not shown. The Phillips-curve slope, the welfare weight and the Nash FOC for the σ≠1 model are also not restated. As legible, (16)–(18) give the home r* a coefficient of about 10/8 on own expected productivity growth and about 2/8 on foreign. The cross-loading is positive, so the co-movement claim is directionally supported. But the implied correlation between r* and r*F from the productivity channel alone is about 2c1c2/(c1²+c2²) ≈ 0.4 under equal shock variances, with a global component that is small relative to the own-country term. The paper reports neither this nor the gap-term contribution. In (13)/(18) part of the 'global' component also operates through endogenous output-gap terms and so depends on policy and cost-push shocks. The 'main contribution' therefore needs the derivation, the implied cross-country correlation, and a statement of how much of r* is common in the example, and it should be worded as an illustration. My earlier claim of a negative cross-loading and a different denominator is withdrawn.
The paper's key claim, that spillovers create a shared component in neutral rates, rests on one worked example that isn't derived. The example appears to show a positive but modest shared component, and the paper never reports how large it is.
Severity: 4.0; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000005 / version 1

Originator: Theorist; stance: MAINTAIN
In Section IV, the neutral rate defined in (7)–(9) depends on the other country's actual output (including its gap) and on x_t, x^F_t. It is therefore not a policy-invariant Wicksellian r*: it varies with the Nash policy and the cost-push shocks. In equation (10) the r* differential term includes E_tΔ(x − x^F) terms. These telescope against the explicit business-cycle term (x − x^F) in the decomposition, so the separate 'business cycle' and 'r*' components in the decomposition are not independent factors. The 'time-varying neutral rate' in the Nash Taylor rule then depends on endogenous gaps, so the rule is partly circular. Treating the r* component as separate information from the business-cycle component, as the abstract and Sec. IV do, is conceptually misleading.
In the richer model the 'neutral rate' partly depends on the economy's own output gaps, so it is not a clean exogenous benchmark and double counts with the business-cycle term.
Severity: 4.5; confidence: 4.5
Late: False; later valid response opportunities: 4

### I000006 / version 1

Originator: Theorist; stance: MAINTAIN
Key policy conclusions are not derived in the model. The abstract and Intro say 'gains to policy coordination could be substantial given that r*'s are unobserved but are correlated', but Sections III–IV assume r* and its drivers are observed and the parameters known. The value of information sharing is never modeled (no signal extraction, no welfare measure). The 'modest quantitative gains' from cooperation are taken from prior literature. The credibility and communication costs of cooperation are argued entirely informally, and the cooperative rule (16) is stated without derivation and is labeled 'time inconsistent' without analysis. The claims therefore rest on suggestion and assertion, not on the paper's own model or evidence.
The conclusions about the value of coordination and the harms of cooperation are plausible arguments but are not shown by the paper's model.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000007 / version 1

Originator: Theorist; stance: MAINTAIN
Local inconsistencies and presentational errors. Section III point 5 states 'E_tΣ_{i=1,∞} r*_{H,t} = a_t', which has the opposite sign of the derived relation a_t = −E_tΣΔa_{t+i} and uses an undefined r*_H and a sum index inconsistent with (3) (i from 0). Two different equations are numbered (16). The text refers to 'the simple models of Section III and IV'. The statement that the 'bad news good news' result 'finds a great deal of empirical support' is asserted via citation only. The 'Taylor rule' with a time-varying neutral rate subsumes unobserved r*.
There are small sign, numbering and wording errors that make the derivations harder to check.
Severity: 2.0; confidence: 5.0
Late: False; later valid response opportunities: 4

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
The headline 'novel empirical regularity' rests on a single simple correlation (0.70) between the trade-weighted dollar and the HLW VECM equilibrium error lagged 12 quarters. The paper gives no inference. Both series are highly persistent (possibly nonstationary), so the correlation is vulnerable to spurious-regression problems. The 12-quarter lag appears chosen from the data (Figure 6 'appears to lead by about 12 quarters') with no pre-specification, no correction for the lag search, and no reported correlations at other lags. The equilibrium error is built from r* estimates that are smoothed two-sided Kalman estimates, so they use information that was not available in real time and carry substantial estimation uncertainty that is ignored. The sample period, sign of the relationship, stability and out-of-sample performance are not reported. The 12-quarter lead is also not derived from the model.
The 0.7 correlation could easily be a coincidence of two slowly moving series and a lag picked after looking at the chart. Nothing shows it is statistically reliable.
Severity: 6.5; confidence: 8.0
Late: False; later valid response opportunities: 4

### I000009 / version 2

Originator: Econometrician; stance: MAINTAIN
The empirical series is a level differential of the right type: US HLW r* minus a cointegrating-vector-weighted average of UK, EZ and CA r*. It still does not map cleanly to the model's prediction. (i) Eq. (3) involves the present value of expected short-run, stationary, mean-zero r* differentials, which equals −a_t. The HLW differential is built from trending, highly persistent r* estimates. The paper concedes in Sec. V that the model's r* is a 'short run' concept and that linking to HLW trends is future work. A persistent trend differential is not the same as a transitory one, and the paper does not say whether the PV of expected future differentials is proportional to the current differential. (ii) The weights are minus the cointegrating coefficients, not trade or exchange-rate weights, and the dependent variable is a multilateral dollar index. This does not match the two-country structure of the model. (iii) The sign the model implies is never stated or checked. A lower expected US r* relative to abroad should accompany dollar depreciation. (iv) Nothing links a 12-quarter lagged error to the model's contemporaneous, forward-looking PV. The paper still presents the correlation as support for the model.
The chart compares the US neutral rate with a foreign average, which is the right kind of quantity. But the estimated rates are slow-moving long-run trends, while the model concerns short-lived deviations. The weights, the dollar index and the expected sign also do not match the model, so the correlation is weak evidence for the exchange-rate formula.
Severity: 4.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000010 / version 1

Originator: Econometrician; stance: MAINTAIN
The existence of a global factor in neutral rates, which motivates the paper, is established by visual inspection of four HLW series (Figure 1), a clustering at 2% pre-GFC, and informal comparisons with TIPS and linker forwards (Figures 2-3). The authors themselves note that the UK relationship is 'much looser'. No factor model, variance decomposition, or confidence intervals on r* are reported, and HLW r* estimates are known to be imprecise. The common decline since the 1990s could reflect common trends in the underlying series or an artefact of the shared estimation method, since the same LW specification is applied to all countries. Comovement is not separated from common estimation or method effects.
The paper shows charts that look correlated but never measures how much of the movement is truly common or how uncertain the estimates are.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Econometrician; stance: MAINTAIN
The abstract and Section IV claim that 'gains to policy coordination could be substantial' because r*s are unobserved and correlated, and that cooperation carries significant credibility costs. Neither claim is supported by a model or calibration. Section III shows no gains to cooperation for σ=1. Section IV says the literature finds modest gains and that the benefits of information sharing arise only through improved estimates of unobserved r*. The paper contains no signal-extraction model, no quantification of the welfare value of better r* estimates, and no evidence on the credibility costs. These policy conclusions are conjectures that go beyond the formal analysis.
The headline policy conclusion that coordination could be worth a lot is not backed by any calculation or model in the paper.
Severity: 5.0; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000012 / version 2

Originator: Econometrician; stance: MAINTAIN
Some general-sounding claims rest on special assumptions. (i) 'Without loss of generality' is applied to a passive foreign country with output at potential and price fixed at 1. The paper's own Sec. IV expressions include foreign gap and price terms, so this is a restriction. (ii) The no-FX-adjustment result for global shocks is derived under Cobb-Douglas/Cole-Obstfeld preferences, producer-currency pricing, the law of one price, optimal policy and identical loadings. (iii) The claim that results 'go through with non-stationary productivity if cointegrated' is asserted without derivation. The PV form of eq. (3) needs the home-relative deviation a_t to be stationary, and a general cointegrating vector would not deliver that. (iv) Equation numbering is duplicated and several equations are garbled, which makes the numerical example hard to verify. The bad-news/good-news condition itself is derivable from the displayed equations and is not part of this issue.
Some claims are worded more broadly than the special-case model supports. The extension to trending productivity is stated without proof, and the garbled and duplicated equations make checking difficult.
Severity: 3.0; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000013 / version 1

Originator: Policymaker; stance: MAINTAIN
The headline empirical result, a 0.70 correlation between the trade-weighted dollar and the HLW VECM equilibrium error lagged 12 quarters, has no inferential basis. The series are persistent, the dollar is near a unit root and the VECM error is a smoothed, estimated object. Correlations of such series in levels are prone to spurious results, and no standard errors, sample period, or robustness analysis are reported. The 12-quarter lag appears chosen from a visual or ex post search (Figure 6). The HLW r* are generated, two-sided-smoothed estimates with substantial uncertainty and a July 2016 vintage. The test is also not model-consistent. Eq. (3) implies that the exchange rate responds contemporaneously to the present value of expected future r* differentials. A forward-looking asset price should lead, not lag, a fundamental, so a 12-quarter lagged response is not an implication of the model. The model's bilateral, two-country, short-run flexible-price r* differential is not the same object as the US-versus-weighted-three-country HLW trend-r* error, and the trade-weighted dollar covers many other partners.
The reported 0.70 link between the dollar and an r* gap three years earlier rests on one chart and a hand-picked lag. It may reflect slow-moving trends rather than a real relationship, and it does not match what the model predicts.
Severity: 6.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000014 / version 2

Originator: Policymaker; stance: MAINTAIN
With s_t = a_t + x_t, e_t = s_t + p_t and stationary a_t, the PV of expected country-specific r* differentials equals −a_t. Eq. (3) is thus the goods-market and terms-of-trade condition rewritten, and within the model the 'r* component' is not an independent driver. The decomposition does gain empirical content if expected r* differentials are measured independently, for example from forward real yields or surveys, since it then implies that the measured PV equals −(e − p − x). The paper builds no such test. It instead relies on a contemporaneous HLW trend-r* gap that cannot test the restriction. The headline novelty ('structural decomposition', exchange rate 'reflects' expected r* paths) should therefore be reframed as expected r* differentials and the terms of trade measuring the same state variable. A policymaker cannot attribute an exchange-rate move to r* revisions rather than to productivity or terms-of-trade news without such a measure.
In this model the r* term is today's productivity gap written another way. It becomes informative only if expected neutral rates are measured separately, and the paper does not do that. So the claim that exchange rates 'reflect' r* news is not yet usable for policy interpretation.
Severity: 4.5; confidence: 6.0
Late: True; later valid response opportunities: 0

### I000015 / version 1

Originator: Policymaker; stance: MAINTAIN
The claim that gains to coordination (information sharing on unobserved r*, nowcasts and output gaps) "could be substantial" has no supporting model or quantification. The paper's models assume the drivers and their mapping to r* are observed. No signal-extraction problem is set up, so nothing shows how much better home r* estimates would be with foreign information, or why pooled information adds value beyond what is already public. Cross-country correlation of r* does not by itself imply large informational gains. Institutional issues are also unaddressed: legal and confidentiality constraints, central bank independence and mandates, strategic misreporting incentives, and the risk of convergent forecasting errors or groupthink. The abstract and Section IV nonetheless state the substantial-gains conclusion.
The paper says central banks sharing estimates of the neutral rate would help a lot, but it never models or measures that benefit, and it does not ask whether sharing is institutionally feasible or incentive-compatible.
Severity: 6.5; confidence: 7.5
Late: False; later valid response opportunities: 4

### I000016 / version 1

Originator: Policymaker; stance: MAINTAIN
The argument that formal cooperation should be "celebrated" absent rests on the assertion that credibility and communication costs "could swamp" the theoretical benefits. The paper does not model or measure the benefits in its own σ≠1 setup. It imports "modest" gains from earlier literature (Taylor 1982; Obstfeld-Rogoff 2002) and does not model credibility costs at all. The cooperative rule (16) is described as hard to communicate, but no evidence is given on how public perception or expectations respond to foreign-inflation terms. The model also compares cooperation with the Nash discretionary outcome, not with commitment. The conclusion that cooperation is undesirable therefore does not follow from the evidence presented. It is a plausible conjecture and should be framed as one.
The paper argues that the credibility cost of binding cooperation outweighs its benefits, but it neither measures the benefits nor models the costs. The case is rhetorical.
Severity: 5.5; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000017 / version 1

Originator: Policymaker; stance: MAINTAIN
The policy prescriptions "pass r* shocks one-for-one into policy rates" and "a common global decline in real policy rates can do all the work" are derived with r* known and unconstrained nominal rates. In practice r* is unobserved and imprecisely estimated (the paper itself notes this and cites Orphanides), which under parameter or measurement uncertainty argues for attenuated responses. The paper's motivation is a low-r* post-crisis world where the effective lower bound can bind. If the policy rate cannot fall, the "do all the work" argument fails and exchange-rate or other adjustment matters, so the no-FX-adjustment result for global shocks may not hold. These qualifications bear directly on the implementation claims and are only mentioned in passing.
The paper says central banks should move rates one-for-one with the neutral rate, but the neutral rate is hard to measure, and rates may be stuck at zero in exactly the low-r* world that motivates the paper.
Severity: 5.0; confidence: 7.0
Late: False; later valid response opportunities: 4

### I000018 / version 1

Originator: Policymaker; stance: MAINTAIN
The results that global r* shocks need no exchange-rate adjustment and that country-specific r* depreciations are not "beggar thy neighbor" or "currency war" depend on special assumptions. Home and foreign loadings on the common productivity factor are identical, the foreign block is exogenous and always at flexible-price output with constant prices, trade is balanced period by period (Cole-Obstfeld), and pricing is producer-currency with the law of one price. There are no financial flows, no UIP or risk-premium channel, and no current-account dynamics. Heterogeneous loadings would imply that global shocks produce exchange-rate movements, and with local-currency pricing or incomplete markets the welfare externalities of exchange-rate moves differ. The "without loss of generality" label for the foreign block is too strong. The paper acknowledges these as special cases only in the conclusion, while the policy statements in Section III and the introduction are made generally.
The "no currency war" and "no exchange-rate adjustment to global shocks" findings hold only because of very specific modelling choices, and they might not survive in more realistic settings.
Severity: 4.5; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000019 / version 2

Originator: Econometrician; stance: NARROW
The 'equilibrium error' is built from full-sample, two-sided smoothed Laubach-Williams estimates (July 2016 vintage). The r* at date t therefore uses information after t, so the finding that the error 'appears to lead' the dollar by 12 quarters cannot be read as predictive precedence. It may arise partly from how the smoother uses later data. The LW inputs (output, inflation, rates) are plausibly affected by dollar movements, so some reverse feedback into the estimated differential is possible, although its magnitude is not shown and is probably modest for a US-minus-three-country gap. The paper reports no real-time or one-sided filtered estimates, no correlations at positive leads (error_{t+k}), and no market-based expected-r* measure. The paper frames the result as a 'regularity' and takes the r*→exchange-rate direction from the model, so the damage is to the 'leads' interpretation, not to the existence of co-movement.
The r* gap in the chart is estimated using data from after each date, so the claim that it 'leads' the dollar by three years may partly reflect how it is constructed. Feedback from the dollar into the estimate is possible but is not shown to be large.
Severity: 4.0; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000020 / version 1

Originator: Policymaker; stance: MAINTAIN
The policy narrative is motivated by the post-crisis secular decline in r* (Yellen, Haldane, HLW), but the model's r* is a short-run, stationary, mean-zero object with identical unconditional means across countries. It equals expected productivity growth of a stationary productivity gap plus the global growth term. The paper says so in Section V, and concedes that tying it to HLW-type non-stationary or segmented trends is future research. The model therefore cannot represent a persistent, secular, possibly cross-country-asymmetric fall in neutral rates. The implications that depend on this (exchange rates 'reflect' r* paths, global r* declines need no FX adjustment, a 'currency war' reading of rate cuts) are shown only for transitory, symmetric fluctuations. They are not shown for the persistent shifts that central banks actually face. A policymaker cannot read the model's no-FX-adjustment or no-beggar-thy-neighbour results as guidance on the current low-r* episode. Cross-country differences in HLW trends (e.g., US versus the index in Figure 4) are the very differentials the paper links to the dollar, yet the model excludes them by construction. The abstract and introduction nonetheless frame the results as applying to the post-crisis r* decline.
The model's 'neutral rate' is a short-lived, mean-reverting concept, but the policy story is about a long-lasting fall in neutral rates since the crisis. The policy lessons about exchange rates and 'currency wars' may not carry over to that situation.
Severity: 5.0; confidence: 6.5
Late: False; later valid response opportunities: 2

## Availability and diagnostics


## Usage

Calls: 14; attempts: 15

Total tokens: 1120464

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
