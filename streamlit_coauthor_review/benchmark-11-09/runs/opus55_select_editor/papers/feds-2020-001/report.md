# exp-12 review: COMPLETE

Run: 20261107_022604_d95963bb2a
Schema: exp12-v2.1

## Editor verdict: RESUBMIT

A credible and distinctive empirical paper. Smoothed tone in confidential Fed forecast narratives predicts GDP and unemployment forecast errors beyond the point forecast, and the unemployment evidence clearly points to adverse-tail information. Debate cleared several overstated critiques: standardization and decay look-ahead, equity OOS collapse, and weak unemployment tail tests. The remaining gaps are under-corrected inference for overlapping, persistent series; missing cycle-state and alternative-dictionary benchmarks; an under-documented out-of-sample exercise with an irreproducible Campbell–Thompson figure; no episode-exclusion checks; and overstated interpretive claims ('most' downside, 'information not risk', 'very little' stickiness). There are also sample-documentation inconsistencies. All are fixable with existing data, so the verdict is RESUBMIT, with empirical novelty MEDIUM, insight MEDIUM and repair scope 2.

## Rationale

Scope of evidence. The supplied manuscript text is truncated early in Section III. The visible text covers the abstract, introduction, measurement section (II.A–C) and the first Tonality-on-forecast regressions. Most table-level numbers in the ledger (Tables 4–13, footnote 20) come from reviewer quotations and cannot be checked directly against the visible text. Where the visible text bears on a point, it is consistent with the reviewers' readings:
- Section II.A describes a 231/102-word hand-pruned Harvard list.
- Footnote 5 reports a 24% correlation with the Loughran–McDonald net measure.
- Footnote 6 uses 'rise' as its negation example.
- Footnote 8 describes separate pre- and post-August-1974 idf corpora.
- Footnote 9 gives 0.75 versus a Tonality-fit optimum of 0.77.
- The authors say high-frequency Tonality 'might reflect noise in our proxy'.
- The text says the sample begins January 1970 yet describes the Table 3 full sample as '1972 – 2009'.

Both debate rounds completed successfully for all three reviewers. All three POST assessments returned. No issue was retracted. All three reviewers independently reached RESUBMIT with repair scope 2.

Strongest credible contribution. All reviewers agree on this. Using a long (1970–2009), previously confidential series of Fed staff forecast narratives, the paper shows that a simple dictionary tone index has incremental predictive content beyond the staff point forecast. This holds especially for its smoothed (Trend) component and especially at the four-quarter horizon for GDP and unemployment. The same index relates to Blue Chip forecast errors, fed funds surprises and excess equity returns. The unemployment adverse-tail asymmetry (Q50 versus Q90, p ≤ 0.004 as quoted) is a concrete, robust-looking fact. The design is clear: efficiency regressions nest error regressions, two rival mechanisms are stated, idf is built from a trailing window, and an external Blue Chip check is included.

What debate settled. Several critiques were narrowed, and those narrowings should be credited to the authors:
- Full-sample standardization is an affine rescaling and is immaterial for OLS or quantile regressions with an intercept. The exception is regime-specific scale differences (I000027).
- The EWMA decay is calibrated on Tonality's own dynamics, not on outcomes. Only the 'maximize fit' wording needs reconciling.
- The Bai–Perron date enters only the Table 3 and Table 6 splits.
- Equity OOS R² is non-positive only in the D/P specification, not with Current Unemployment alone.
- The downside-risk reading is well supported for unemployment.
- The omitted-forecast-level concern (I000030) does not fit the unemployment numbers. It survives only as a GDP and Blue Chip robustness request.
- The Trend/Shock split was shown by algebra to be a reparametrization of (Tonality, Trend). This cuts both ways: it does not support a private-information reading, and it does not count against one either.

Current concerns. These are current versions; no retracted or historical claims are relied on.

(1) Soundness of inference (I000003, I000011; likely duplicates). Newey–West lags of 1/3/9 for returns and 2k+1 for macro horizons equal the post-1981 overlap but fall short in the pre-1981 monthly regime. The quantile block length of 5 is shorter than the 7–11 meeting overlap. The regressor is a persistent EWMA. The 12-month return coefficient has t ≈ 1.95. No persistence-robust inference is given.

(2) Identification of what Tonality measures (I000004, I000021, I000013, plus insight issues I000029 and I000031). Cycle-state controls such as term and credit spreads, lagged errors and outcomes are absent. Trend-only predictability is equally consistent with noise averaging, a cyclical-state proxy, or information. This does not threaten the descriptive predictive result. It does undercut the 'narrative' and 'private information' interpretations.

(3) Measurement (I000010, I000001, I000022, I000026, I000027, I000016). The dictionary was pruned with undisclosed criteria and has gaps in directional vocabulary. Sign-ambiguous words dominate. No predictive results are shown with alternative lists. The text pipeline is undocumented. The series is spliced across regimes. Document length grows fourfold, coinciding with the 1991 break.

(4) Real-time evidence (I000002, I000015, I000023). The OOS benchmark is defined only in Table 12. Table 6 Panel B OOS values (0.69/0.80 against an adjusted R² of about 0.02) are uninterpretable as incremental fit. No Clark–West or Diebold–Mariano tests are reported. Two reviewers independently checked the Campbell–Thompson arithmetic and found that the printed 6.1% for 6-month returns reproduces only with the 12-month in-sample R² at γ=1.

(5) Episode sensitivity (I000012). No leave-out-recession or leave-out-2008–09 results are given, despite about six recessions and heavy overlap.

(6) Claim calibration:
- The 'most of the power from downside risk' claim is uneven across variables and never quantified (I000014, I000005 v3, I000019).
- The 'information, not risk' interpretation of returns is argued, not tested (I000007 v2, I000018).
- The 'very little, if any' stickiness statement overreaches for Blue Chip (I000006, I000020).
- 'Power of narratives' outruns a bag-of-words index (I000025).

(7) Documentation (I000008, I000017, I000024, I000009, I000028). There are 1970 versus 1972 labels, while N=358 points to a 1970 start. Blue Chip start dates and matching rules conflict. The 2Q and 4Q samples differ. Several results are 'not shown'.

Untested late revisions. Some issue versions were revised in POST and have not been tested by other reviewers: I000005 v3 (now severity 3.8), I000007 v2 and I000030 v2. Both I000005 v3 and I000030 v2 are narrowings, which lowers their weight rather than raising it.

Severity. No current issue was rated at or above 7. The highest is the cycle-state proxy concern (6.5). The inference and episode concerns are at about 6. Measurement and OOS concerns are at 5–5.6. This pattern means material damage to interpretation and to several headline claims (equity returns, 'most', real-time value), while the core predictive association remains credible.

Novelty. The record and the visible text support the following assessments, which no reviewer contested:
- Empirical: MEDIUM, given the distinctive confidential corpus and the new linkage of narrative tone to forecast errors.
- Methodological: LOW, since tf-idf, a Harvard list and an EWMA are standard; the authors themselves say they forgo more elaborate methods.
- Theoretical: LOW, since the hypotheses are verbal and borrowed.
- Policy: LOW, given the five-year confidentiality lag and the 'not shown' Minutes result.

Insight. MEDIUM. The balance-of-risks framing and the persistent-component finding are useful. But each interpretive step admits untested simple alternatives.

Repair scope. Level 2: substantial re-analysis within the existing data and design, with no new design needed.

Verdict. RESUBMIT. The contribution holds, but the inference, control and robustness gaps and the overclaims need meaningful repair before the interpretive conclusions can be relied upon.

## Author letter

Dear authors,

Thank you for an interesting paper. Your study brings a long, previously confidential series of Greenbook narratives to a question the forecast-evaluation literature has largely ignored: does the tone of the forecast narrative carry information beyond the point forecast? All three reviewers found the core result credible and potentially useful. Trend Tonality adds predictive content for four-quarter GDP and unemployment errors, and it relates to Blue Chip errors. We also found the unemployment adverse-tail asymmetry a genuinely informative pattern.

Several concerns raised early in review did not survive scrutiny, and we want to be clear about them:
- Full-sample standardization is an affine transformation and does not affect your OLS or quantile fits.
- The EWMA decay appears calibrated on Tonality's own dynamics, not on outcomes.
- The equity out-of-sample deterioration is confined to the D/P specification.
- The downside-risk evidence is strong for unemployment.

The remaining issues are material but repairable with your existing data.

1. Inference. Your observations overlap heavily, the sampling frequency switches from monthly to eight per year, and Trend Tonality is persistent. Please tie Newey–West lags and bootstrap block lengths to the actual overlap in each regime, including the pre-1981 monthly period. For the return regressions, please add persistence-robust inference. The 12-month return coefficient (about 5.75 with s.e. about 2.95) is marginal under current methods.

2. What Tonality measures. Please show that Trend Tonality adds to standard public cycle predictors: term and credit spreads, lagged forecast errors and outcomes, and the unemployment level. Please also address whether the Trend-only result reflects noise averaging. Varying the decay and using lagged raw Tonality would help. As you note yourselves, high-frequency movements may be noise. Algebraically, the Shock coefficient only tests whether raw Tonality adds anything once Trend is included.

3. Measurement robustness. Please report predictive results with the Loughran–McDonald list, the unpruned Harvard list, or a frozen ex ante list, and provide word-level contributions. Please also address the following points about the dictionary and measurement:
- Several directional words, including 'rise' (your negation example in footnote 6), appear absent from Appendix A.
- Sign-ambiguous words appear among the most prominent words.
- Please document digitization and section extraction, and tf-idf length normalization.
- Please give post-1974 and post-1981 estimates, or use regime dummies, given the spliced idf corpora and trend.
- Please check whether the 1991 break survives controls for document length.

4. Out-of-sample evidence. Please define a single OOS statistic and benchmark for all tables. Please also report the following:
- How unrealized overlapping outcomes are handled in the recursive training windows.
- Clark–West or Diebold–Mariano tests, including an incremental test of Tonality given the controls in the return regressions.
- A recomputed Campbell–Thompson gain using OOS R² and a stated γ. As printed, the 6.1% figure reproduces only with the 12-month in-sample R² at γ=1, not the 6-month figures.

5. Episode sensitivity. Please show the main, quantile, fed funds and return results excluding 1973–75 and 2008–09, along with influence diagnostics.

6. Claim calibration. Please revise the following claims:
- State the downside-risk claim variable by variable. It is strong for unemployment and weak for GDP and returns. Either quantify 'most' or remove it.
- Test location-scale against skewness effects, and rerun the GDP quantile and Blue Chip regressions with the forecast level included.
- Restrict the 'very little, if any' stickiness conclusion to Greenbook errors and Trend Tonality, since Blue Chip revisions are large and significant.
- Either test the 'information, not risk' interpretation of returns directly, for example by predicting cash-flow or earnings news, or soften it.
- Consider whether 'power of narratives' accurately describes a net-tone bag-of-words index.

7. Documentation. Please reconcile the following:
- The 1970 versus 1972 sample labels. The observation counts suggest a 1970 start.
- The Blue Chip start dates and matching rule. Please document survey and publication dates relative to the Greenbook.
- The 2Q versus 4Q sample differences (N=358 versus 318).
- The table notes that refer to absent columns.

Please also bring the 'not shown' results (subsamples, fed funds quantiles, Minutes, Shock in the return regressions) into the paper or an appendix.

We believe a revision along these lines would make this a solid and credible contribution, and we look forward to seeing it.

## Revision path

1. Rebuild inference. Match HAC lags and block-bootstrap lengths to the actual overlap in both the monthly (pre-1981) and eight-per-year regimes. Add persistence-robust inference (for example IVX, Bonferroni-type bounds or a wild bootstrap) for the return regressions. Report residual autocorrelation diagnostics.

2. Run horse races against public cycle predictors: term spread, credit spread, lagged outcomes, lagged forecast errors and the unemployment level. Run horse races against alternative text measures, including recession-word counts. Add the forecast level to the GDP quantile regressions. Add the Blue Chip forecast and the Greenbook–Blue Chip gap to the Blue Chip error regressions.

3. Separate noise averaging from the persistent-signal interpretation. Vary the EWMA decay, use lagged raw Tonality, and report the Trend/Tonality moments needed to check reliability ratios.

4. Establish measurement robustness:
- Predictive results with the Loughran–McDonald list, the unpruned Harvard list, or a frozen pre-specified list.
- Word-level contribution tables.
- Documented tokenization, stemming, stoplist and length normalization.
- A documented digitization and section-extraction pipeline with validation.
- Regime-specific (post-1974 and post-1981) estimates or regime dummies.
- A length or composition check on the 1991 break.

5. Fix the OOS exercise:
- One benchmark and window definition for all tables.
- Explicit handling of unrealized overlapping outcomes.
- Clark–West or Diebold–Mariano tests, including incremental-Tonality tests given D/P and Current Unemployment.
- A recomputed Campbell–Thompson gain using OOS R² and a stated γ.

6. Run episode checks: leave out 1973–75, 2008–09 and each recession in turn, and report influence diagnostics, prioritizing the tail, fed funds and return results.

7. Recalibrate claims:
- Make the downside-risk claim variable- and horizon-specific.
- Test location-scale against skewness and run a joint quantile-process test.
- Quantify the tail share or drop 'most'.
- Narrow the stickiness conclusion to Greenbook and Trend Tonality.
- Test or soften 'information, not risk', for example with a cash-flow or earnings-news test and by showing the Shock return regressions.
- Temper 'power of narratives' and 'up to four quarters out' where 2Q and Blue Chip GDP effects are weak.

8. Reconcile all sample labels, Blue Chip dates and matching rules, horizon definitions, observation counts and table notes. Move every 'not shown' or 'earlier draft' result into the paper or an online appendix.

## PRE assessments

### Econometrician: OK

Verdict: RESUBMIT
This is a predictive and descriptive paper, not a causal one. It builds a dictionary-based tone index from internal Fed forecast narratives and asks whether that index forecasts Greenbook and Blue Chip errors, fed funds surprises and stock returns. The data and idea are interesting, and the in-sample regressions are of the standard forecast-efficiency type. However, several headline inferences go beyond what the design supports. (1) The index, its smoothing parameter, the subsample break and the dictionary are chosen with full-sample knowledge or researcher discretion, so the real-time and out-of-sample claims are not clean. (2) Inference with overlapping horizons, mixed monthly and eight-per-year frequency and persistent regressors looks under-corrected, especially for stock returns. (3) Trend Tonality may simply proxy the business-cycle state, and no benchmark controls or alternative text measures are used to separate the 'narrative' interpretation from that. (4) The 'downside-risk/modal forecast' reading rests on quantile patterns that mostly show opposite-sign slopes at the two tails, plus mostly insignificant tests of Q50 against Q10. (5) The 'not sticky' and 'private information, not risk' conclusions are drawn from weak or null tests. (6) Several supporting results are only cited to an earlier draft, or are 'not shown'. The core finding that Trend Tonality has in-sample incremental predictive content for 4-quarter GDP and unemployment errors looks real. The stronger interpretive and market-relevance claims require substantial re-analysis with existing data, so the project remains the same paper but needs meaningful repair.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The measurement uses standard dictionary counts (Harvard IV, trimmed), tf-idf weighting with a rolling idf window, and EWMA smoothing. The rolling-window weighting and the trend/shock split are modest adaptations. Quantile regressions with a smooth block bootstrap are applied rather than developed. |
| empirical | MEDIUM | The paper brings a new and hard-to-access text source (Greenbook narratives, 1970–2009) to the question of whether narratives add information beyond point forecasts, and links this to Blue Chip errors, policy surprises and returns. These are new facts, though the inference limitations reduce how firmly they can be relied on. |
| theoretical | LOW | There is no formal model. The paper offers informal conceptual hypotheses (sticky vs modal forecasts) taken from existing literature, which are tested only through reduced-form regressions. |
| policy | LOW | The paper suggests that narratives carry information relevant to forecast users, but Greenbook text is confidential for five years, so it is not usable in real time by markets. The policy implications for forecast evaluation or central bank communication are not developed beyond the descriptive results, and the Minutes transmission result is not shown. |

Insight: MEDIUM — The paper offers a useful framing: narratives may encode tail/balance-of-risk information that modal point forecasts omit. It also separates slow-moving tone from high-frequency tone shocks and notes that sentiment changes its relationship to inflation forecasts over time. These are real illuminations. The explanatory step from predictive coefficients to 'downside risks' and 'private information not reflected in prices' is under-tested, which bounds the insight.
Repair scope: 2 — The needed work uses existing data and design: re-estimate with a fully recursive pipeline (dictionary and smoothing parameter frozen or pre-specified), correct inference for overlap and persistence, add cycle/benchmark controls and alternative text measures, add joint quantile tests, and bring unshown results into the paper. This is substantial but does not change the question or data.
Revision path: 1) Fix the dictionary and EWMA decay rate ex ante (or select them only on an initial window) and recompute standardization, break dates and all predictive regressions recursively. Report formal out-of-sample tests (Clark-West or Diebold-Mariano) against well-defined benchmarks, using one consistent R² definition across tables. 2) Redo inference for overlapping horizons and the monthly/eight-per-year frequency change, using lag lengths and bootstrap block lengths tied to the actual overlap in observations, and apply persistent-regressor-robust methods (IVX, Bonferroni, or wild bootstrap) to the return regressions. 3) Show that Trend Tonality adds to cycle-state and standard predictors (lagged errors and outcomes, term and credit spreads, unemployment level, recession indicators) and to alternative text measures (Loughran-McDonald, 'recession' counts, the full Harvard list), with subsample results in the paper. 4) For the risk/modal claims, test for conditional heteroskedasticity or skewness directly, report joint quantile-process tests, and soften the abstract's 'most of the power' language. 5) Strengthen or soften the stickiness conclusion, noting the economically sizable Blue Chip revision effects and the 2-quarter drop in Tonality's significance. 6) For equity returns, show subsample and crisis-excluded results, test the cash-flow-news channel directly, reconcile the OOS R² with the Campbell-Thompson computation, and show that the D/P specification does not wipe out OOS performance. 7) Reconcile the inconsistent sample dates and bring all 'not shown' and 'earlier draft' results into the paper or an appendix.

### Data_Scientist: OK

Verdict: RESUBMIT
The paper offers a distinctive dataset and a potentially important finding. Plausible evidence supports the core predictive pattern for Trend Tonality: significant coefficients across GDP, unemployment, Blue Chip, fed funds and return regressions, and an insignificant Shock component. However, the evidence is not yet robust enough to carry the headline claims. Measurement of Tonality is judgmental and underspecified, with no demonstrated robustness to the wordlist. Data-timing and documentation inconsistencies affect the Blue Chip and sample-period results. Inference for heavily overlapping, persistent series is under-addressed. A few episodes, especially 2008–09, could drive the tail and policy results. The downside-risk interpretation is overstated relative to the reported tests, and the out-of-sample support is thinly described. These problems appear repairable within the existing data and design, so the verdict is resubmit, not reject.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The measurement uses an existing Harvard-IV-based dictionary with judgmental pruning, tf-idf weights over a rolling corpus, and an EWMA trend/shock decomposition. The forecast-efficiency regressions and quantile regressions are standard. The only new ingredients are the rolling-window tf-idf and the trend/shock split, and these are bounded. |
| empirical | MEDIUM | Greenbook narrative text over four decades, linked to staff and Blue Chip forecast errors, fed funds surprises and stock returns, is a distinctive dataset. The question of whether narratives add to point forecasts is not covered by the point-forecast literature the paper cites. The novelty is bounded because the evidence is vulnerable to the measurement, inference and robustness concerns raised below, and a related Bank of England text study is cited. |
| theoretical | LOW | There is no formal model. The two hypotheses (sticky forecasts; modal versus mean forecasts) are informal and borrowed from existing literature. The risk-premium versus private-information reading of the return results is argued verbally. |
| policy | LOW | The implications for forecast evaluation and for preserving forecast narratives are sensible. However, the measure is non-public (available with a 5-year lag) and the results are in-sample or weakly out-of-sample, so the actionable policy content is limited. |

Insight: MEDIUM — The framing is useful. It separates narrative information from point forecasts, tests information-rigidity versus modal-forecast explanations, and links tone to downside risk and then to policy surprises and returns. The explanatory mechanism is only partly identified. The modal-forecast reading is not separated from heteroskedasticity or from Tonality proxying for cycle state, and the stickiness test is limited.
Repair scope: 2 — The repairs fit within the existing data and design. They include fully documenting and reconciling the construction and timing of the data, running robustness to the dictionary and text unit, redoing inference for overlapping and persistent series, adding influence and subsample analysis and omitted controls, and re-describing the out-of-sample exercise. The core question and data would stay the same, but the work is more than local rewording.
Revision path: (1) Fully specify and reconcile the data construction: text unit per period, tf-idf normalization and tokenization/matching, sample start dates, Blue Chip source and start dates, and Blue Chip versus Greenbook publication timing. Fix the table notes. (2) Show that results survive alternative dictionaries (Loughran–McDonald, a variable-specific signed list), a stemmed versus exact match, and length-robust scaling. Report which words drive the predictions. (3) Redo inference for overlapping horizons and persistent regressors with horizon-appropriate HAC or bootstrap, and handle pre-1981 monthly frequency. (4) Report subsample and leave-out-recession results, with 2008–09 excluded, and show the subsample coefficients now only cited from an earlier draft. (5) Add controls that proxy for cycle state (lagged realized growth and errors, term/credit spreads) and a Greenbook-minus-Blue-Chip forecast control for the Blue Chip regressions. (6) Rebuild the out-of-sample exercise with expanding-window estimation, no look-ahead in standardization, hyperparameters or break dates, and benchmarks against the staff forecast. (7) Narrow the downside-risk and real-time-value claims to what the tests support, and show results currently cited as 'not shown'.

### Theorist: OK

Verdict: RESUBMIT
The core empirical regularity is plausible: Trend Tonality has incremental predictive power for four-quarter GDP and unemployment forecast errors, robust to controls and present in Blue Chip errors. Several headline interpretations, however, outrun the evidence. These are the 'downside risk' and modal-forecast reading, the dismissal of sticky forecasts, and the private-information and non-risk interpretation of stock-return predictability. Inference is exposed to persistent regressors, overlapping horizons and episode-driven tails. The measurement may be sensitive to dictionary choice and document-length changes, and the paper omits obvious public predictors. Documentation of the data, samples and out-of-sample procedure is inconsistent, and several supporting results are not shown. These problems are repairable within the same paper, so the verdict is a resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The measure is a lightly edited Harvard-IV dictionary with tf-idf weighting, which is standard. The rolling idf window and the trend/shock decomposition are modest adaptations. Negation handling and other dictionaries are only mentioned, not used. |
| empirical | MEDIUM | The paper uses a long (1970–2009) series of internal Fed forecast narratives and links text tone to forecast errors, policy-rate errors and stock returns. This is new evidence on an under-studied object, and the results are interesting if they hold up. The identification of what the text adds is weak, as discussed in the issues. |
| theoretical | LOW | There is no formal model. The 'modal versus mean forecast' and 'sticky forecast' ideas are borrowed and applied informally, and the mapping from hypothesis to test is loose. |
| policy | LOW | The paper speaks to how forecast consumers might use narratives and notes the Minutes carry some of the sentiment. These implications are suggestive and rest on results that are not shown or are weakly identified. |

Insight: MEDIUM — The sticky-versus-modal framing and the decomposition into trend and shock components usefully organize the findings. The observation that the persistent tone component carries the information is informative. The explanatory arguments are weaker: the downside-risk interpretation and the private-information versus risk-premium argument are asserted more than identified.
Repair scope: 2 — The repairs fit within the existing data and design but require substantial new work. They include robust predictive-regression inference, public-predictor controls, alternative dictionaries and document-length checks, a sharper test of the modal/dispersion interpretation, reconciliation of the data inconsistencies, and moving the 'not shown' results into the paper.
Revision path: (1) Redo stock-return inference with persistence-robust methods (e.g., Stambaugh/IVX-type corrections or bootstrap) and reconcile the out-of-sample R² with the text; correct or explain the Campbell–Thompson figure. (2) Add standard public predictors (term spread, credit spreads, other leading indicators) to the macro and return regressions before claiming private information. (3) Test the modal/downside interpretation against a dispersion/skewness-plus-recession-state alternative, report which episodes drive the tails, and use block lengths matched to the overlap. (4) Show robustness to alternative dictionaries, to document length and structure, and to the 1991 break, and test the 'Great Moderation' reading. (5) Qualify the stickiness conclusion given Tables 7, 9 and 11. (6) Document the out-of-sample procedure and benchmark, fix the sample, horizon and lag inconsistencies, and include all 'not shown' results. (7) Align the abstract and title with what is actually shown.

## POST assessments

### Econometrician: OK

Verdict: RESUBMIT
This is a predictive, not causal, paper. Its core finding is credible: Trend Tonality has incremental in-sample and, at 4 quarters, out-of-sample power for GDP and unemployment errors, and the effect shows up in Blue Chip errors. The debate cut back several of my original concerns. Full-sample standardization is affine and does not matter for OLS or quantile fits with an intercept. The break date matters only for the Table 3 and Table 6 splits. The unemployment tail tests (Q50 vs Q90) are strongly significant. Stock-return OOS R² is non-positive only in the D/P columns, not with Current Unemployment alone. What survives is a set of claim-calibration and robustness gaps. The OOS benchmark and window are undefined, and there are no formal accuracy tests. The Campbell–Thompson 6.1% gain only reproduces with the 12-month in-sample R² at γ=1. Inference for overlapping, persistent regressors is under-corrected, especially pre-1981 and for 12-month returns. Cycle-state, noise-averaging and information readings of Trend Tonality are not separated. The 'most of the power is downside' claim is variable-specific and uncomputed. The 'information, not risk' conclusion is untested directly. Sample labels and Blue Chip dates are inconsistent. None of this undermines the central predictive contribution. The repairs fit within the existing data, so I recommend resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The measure is a hand-pruned Harvard-IV dictionary count with rolling tf-idf weights and an EWMA trend/shock split. The efficiency and quantile regressions are standard, and the quantile bootstrap is borrowed. The rolling 40-document idf window and the trend/shock decomposition are modest adaptations. They do not amount to a new method. |
| empirical | MEDIUM | The paper brings a hard-to-access 1970–2009 corpus of internal Fed forecast narratives to a new question: does narrative tone add to point forecasts? It links tone to Greenbook and Blue Chip errors, funds-rate surprises and returns. The 4-quarter GDP and unemployment results (adjusted R² rising 0.40→0.45–0.48 for GDP) are new and plausible facts. Their reliability is limited by inference, robustness and documentation gaps. |
| theoretical | LOW | There is no model. The sticky-forecast and modal-forecast hypotheses come from the existing literature and are tested only in reduced form. Their mapping to the quantile and revision regressions is loose. |
| policy | LOW | The paper argues for preserving and using forecast narratives. But Greenbook text is confidential for five years, so it cannot be used in real time. The Minutes-transmission claim is 'not shown', and the policy implications are not developed. |

Insight: MEDIUM — The paper usefully frames narrative tone as possibly carrying balance-of-risks information that a modal point forecast omits. It also shows that the slow-moving component of tone carries the signal, and it organises the findings around two testable rivals. The explanatory step is under-identified, though. Trend-only predictability is equally consistent with noise averaging or a cyclical-state proxy. The quantile pattern does not separate scale from skew effects. The information-versus-risk reading of returns is argued, not tested.
Repair scope: 2 — All repairs use the existing data and design, but together they are substantial work. They include a clean recursive pipeline with frozen dictionary and decay, defined OOS benchmarks and formal tests, overlap- and persistence-robust inference, public-predictor and alternative-dictionary horse races, episode-exclusion and regime checks, and direct tests of the quantile mechanism. Documentation must be reconciled and the 'not shown' results brought into the paper. The question and data stay the same.
Revision path: 1) Define one out-of-sample R² and benchmark across all tables. Run a fully recursive exercise with the dictionary and decay frozen, handling unrealized overlapping outcomes. Report Clark–West or Diebold–Mariano tests, including Tonality-incremental OOS tests in the return regressions. Recompute the Campbell–Thompson gain with OOS R² and a stated γ. 2) Redo inference with lags and block lengths tied to the actual overlap, including the pre-1981 monthly frequency. For the return regressions, add persistence-robust inference (IVX or Bonferroni-type bounds, or a wild bootstrap). 3) Show that Trend Tonality adds to cycle-state predictors (lagged errors and outcomes, term and credit spreads, unemployment level) and to alternative text measures (Loughran–McDonald, the unfiltered Harvard list). Report word-level contributions. Vary the EWMA decay to separate noise averaging from a persistent-state interpretation. 4) Report regime-specific (post-1974, post-1981) and leave-out-recession or 2008–09 results. Add the Greenbook forecast level to the quantile and Blue Chip regressions. 5) For the downside claim, make it variable- and horizon-specific. Test location-scale against skewness, add a joint quantile-process test, quantify the tail share or drop 'most', and use block lengths matched to the overlap. 6) For equity returns, test the cash-flow-news channel, show the Shock results, and calibrate the 'information, not risk' language to what is shown. Narrow the stickiness conclusion to Greenbook errors and Trend Tonality. 7) Reconcile the sample dates (1970 vs 1972), the Blue Chip sample and matching rule, the table notes and the horizon definitions. Bring the 'not shown' and 'earlier draft' results into the paper or an appendix.

### Data_Scientist: OK

Verdict: RESUBMIT
The central finding survives the debate. Trend Tonality, a smoothed dictionary-based tone index built from confidential Fed forecast narratives, has in-sample incremental predictive content for 4-quarter GDP and unemployment forecast errors. The 4Q GDP adjusted R² rises from 0.40 to 0.45–0.48, and the effect carries to Blue Chip errors. The data are distinctive and the forecast-efficiency framing is standard. The debate removed several overstated criticisms. Full-sample standardization is an affine rescaling and does not affect OLS or quantile fits with an intercept. The decay parameter is tied to Tonality's own one-step fit, not to outcomes. Unemployment tail evidence is strong (Q50=Q90 p ≤ 0.004). OOS R² with Current Unemployment alone equals baseline at the 6- and 12-month horizons. The remaining problems are material but fixable with existing data. (1) The dictionary was hand-pruned, omits core directional vocabulary, and has no robustness check on alternative lists. The text-extraction pipeline is undocumented, the series is spliced across regimes, and the 1991 break coincides with a fourfold change in document length. (2) Inference with overlapping horizons, a mixed monthly and eight-per-year sampling frequency, and an EWMA regressor is probably over-optimistic, especially for 12-month returns (t≈1.95). (3) Samples, Blue Chip timing and horizons are inconsistently documented. The '1972' labels conflict with N=358, which fits a 1970 start. Samples differ across the 2Q and 4Q horizons. (4) The OOS exercise has no stated benchmark in most tables and no formal tests, and the 6.1% Campbell–Thompson gain is irreproducible. (5) The Trend-versus-Shock finding is equally consistent with noise averaging, with a cyclical-state proxy, or with information. Public-predictor and cycle controls are missing. The abstract's 'most of the power from downside risk' is variable-specific and never quantified. The stickiness conclusion is too strong for Blue Chip. No leave-out-recession diagnostics are given. None of this makes the project a different paper, but it requires substantial re-analysis and rewording, so I recommend resubmission.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The tools are standard: dictionary counts, tf-idf and EWMA. The rolling-window idf and the trend/shock split are modest adaptations, and quantile regressions with a smooth block bootstrap are applied, not developed. |
| empirical | MEDIUM | The long series of confidential Greenbook narratives, tied to staff and private forecast errors, policy surprises and returns, is a distinctive source of new facts. Reliability is bounded by the measurement, inference and robustness gaps. |
| theoretical | LOW | There is no formal model. The hypotheses are informal and borrowed from the literature, and the mapping to quantile tests is loose. |
| policy | LOW | The implication that forecast narratives are worth preserving and using is sensible, but the measure is confidential for five years and the real-time evidence is thin. The Minutes transmission result is not shown. |

Insight: MEDIUM — The paper offers a useful lens: narratives may carry balance-of-risk information that modal point forecasts omit, and the persistent tone component carries the signal. The unemployment tail asymmetry is a real illuminating pattern. The step from coefficients to 'downside risk' and 'private information not in prices' is not identified. Noise averaging, a cyclical-state proxy and location-scale effects fit equally well, so the illumination is bounded.
Repair scope: 2 — The repairs use the existing data and design but are substantial: dictionary and text-processing robustness, a documented extraction pipeline, regime and subsample estimation, persistence-robust inference, leave-out-episode diagnostics, public-predictor and forecast-level controls, a properly specified OOS exercise with formal tests, reconciliation of sample and timing documentation, and narrower claims. The research question and data stay the same.
Revision path: 1) Document the data pipeline: digitization and extraction, text unit by era, tokenization and tf-idf normalization, Blue Chip survey and publication dates relative to the Greenbook, and correct sample start dates (1970 versus 1972) and the 2Q/4Q sample differences. Fix the table notes and bring the 'not shown' results into the paper. 2) Show robustness to dictionary choice (Loughran–McDonald, the unfiltered Harvard list, a frozen ex ante list) with word-level contribution tables, and to regime splicing (post-1974 and post-1981 estimates, regime dummies or regime-specific standardization) and to document length. 3) Redo inference with lag and block lengths matched to the actual overlap, including pre-1981 monthly data, and apply persistence-robust methods (IVX or a wild bootstrap) to the return regressions. 4) Add leave-out-recession and leave-out-2008–09 estimates and influence diagnostics. 5) Add public-predictor and cycle controls (lagged errors, term and credit spreads, unemployment level), the forecast level in the quantile and Blue Chip regressions, and a test that distinguishes noise averaging from persistent information (decay-rate variation, lagged Tonality instruments). 6) Define a single OOS statistic and benchmark, report Clark–West or Diebold–Mariano tests, and recompute the Campbell–Thompson gain with the OOS R² and a stated γ. 7) Make the downside-risk and stickiness claims variable by variable, test location, scale and skewness, quantify the tail share, and revise the abstract accordingly.

### Theorist: OK

Verdict: RESUBMIT
The core finding is credible: Trend Tonality has incremental in-sample predictive content for 4Q GDP and unemployment errors. It carries over to Blue Chip errors, and for unemployment the adverse-tail evidence is strong. Debate corrected several overstated critiques (look-ahead from standardization, the break date and the decay parameter is largely immaterial; the equity OOS deterioration is confined to the D/P specification; the downside claim is well supported for unemployment). Several consequential problems remain. These are the undocumented and untested OOS exercise, the unreproducible Campbell–Thompson number, the persistent-regressor and overlap inference, the unidentified 'information not risk' and 'narrative' interpretations, the Trend/Shock result that cannot separate noise averaging from a persistent signal, the unquantified 'most of the power' claim, the omitted forecast level in the quantile and Blue Chip regressions, and the inconsistent sample documentation. These are fixable within the same data and design, so the project is a resubmit and not a reject. I do not believe the central predictive contribution fails, but the interpretive layer needs substantial narrowing and further evidence.

| Novelty domain | Judgment | Explanation |
|---|---|---|
| methodological | LOW | The measure is a trimmed Harvard-IV dictionary, tf-idf with a rolling 40-document idf window, and an EWMA trend/shock split. The efficiency and quantile regressions are standard. The Trend/Shock split is a modest adaptation, and debate showed it cannot separate noise averaging from a persistent-signal story. |
| empirical | MEDIUM | The paper brings a long (1970–2009) series of previously confidential Greenbook narratives to bear on a question the point-forecast rationality literature ignores. It links tone to staff and Blue Chip errors, funds-rate surprises and equity returns. The in-sample 4Q GDP/unemployment association and the Trend-versus-Shock contrast are new facts. Their weight is bounded by the unresolved measurement, inference, documentation and episode-sensitivity concerns raised in debate. |
| theoretical | LOW | There is no formal model. The sticky-forecast and modal-forecast hypotheses are borrowed informally and mapped to reduced-form tests. Debate showed the quantile slopes also fit location-scale effects, so the mapping from hypothesis to test is loose. |
| policy | LOW | The implications for forecast evaluation and for preserving forecast narratives are sensible. But the measure was confidential for five years, and the real-time and Minutes-transmission support is thin or 'not shown'. Little actionable policy content is developed. |

Insight: MEDIUM — The framing is useful: narratives may carry balance-of-risks information that modal point forecasts omit, and it is informative that the persistent tone component carries the effect. The quantile pattern for unemployment is a concrete illumination. The explanatory step is thinner. The trend/shock result, the 'downside risk' reading and the 'information not risk' argument each admit simple alternatives (noise averaging, scale effects, cyclical-state proxy, suppressor pattern) that the paper does not test.
Repair scope: 2 — Needed work stays within the existing data and question. It includes persistence-robust inference, public-predictor and forecast-level controls, alternative dictionary and regime-robustness checks, a clean out-of-sample specification with formal tests, leave-out-episode analysis, reconciliation of sample labels, and narrowed claims. This is substantial re-analysis, not a new design.
Revision path: 1) Fully document the out-of-sample exercise: benchmark, window, handling of unrealized overlapping outcomes. Use one R² definition and report Clark–West/Diebold–Mariano tests, including an incremental test of Tonality given D/P and Current Unemployment. 2) Recompute the Campbell–Thompson gain from the out-of-sample R² with a stated γ. As printed, 6.1% matches the 12-month adjusted R² of 5.4% at γ=1, not the 6-month figures. 3) Redo inference for overlapping horizons and the monthly/eight-per-year switch, with lags and bootstrap block lengths tied to the actual overlap and persistence-robust methods for the 12-month return regression. 4) Add public cycle predictors (term and credit spreads, lagged errors and outcomes) and test the Trend/Shock result against noise averaging by varying the decay rate and using lagged raw Tonality. 5) Rerun the quantile and Blue Chip error regressions with the forecast level (and the Greenbook–Blue Chip gap) included. Add explicit location-scale and skewness tests and a quantified tail share. Report these variable by variable, since unemployment supports the adverse-tail claim and GDP and returns do not. 6) Show robustness to alternative dictionaries (Loughran–McDonald, unfiltered Harvard), word-level contributions, length normalization, regime-specific scaling and post-1974/post-1981 samples, and to exclusion of 1973–75 and 2008–09. 7) Reconcile sample labels (1970 versus 1972, Blue Chip start dates, horizon N differences), bring 'not shown' results into the paper, and narrow the stickiness, 'most of the power', 'information not risk' and 'power of narratives' language to what is shown.

## Current issue record

### I000001 / version 2

Originator: Econometrician; stance: MAINTAIN
The Tonality index depends on researcher discretion that is not shown to be outcome-neutral. The dictionary is a hand-pruned subset of the Harvard list (231 positive and 102 negative words), culled with undisclosed criteria and economists' help. It includes outcome-descriptive words ('recession', 'depression') and sign-ambiguous words ('upward', 'positive', 'negative', 'moderation', 'support'). The EWMA decay is described as chosen 'to maximize fit' (Appendix B), but footnote 9 says it is calibrated on Tonality's own one-step fit (0.77 vs 0.75 used), which is not outcome-based. These descriptions should be reconciled. Full-sample standardization and the full-sample Bai–Perron date do not affect the pooled predictive regressions, because OLS and quantile regressions with an intercept are affine-invariant and the break is used only in Tables 3 and 6. The only dictionary robustness reported is a 24% correlation with the Loughran–McDonald net score and a negation check. No predictive regressions use alternative or ex ante frozen word lists, so a specification-search channel remains.
The tone index relies on a hand-picked word list whose selection rules are not disclosed, and the paper does not show that the forecasting results survive other reasonable word lists. Some other 'full-sample' choices, such as rescaling the index, do not actually matter.
Severity: 5.2; confidence: 6.0
Late: False; later valid response opportunities: 2

### I000002 / version 2

Originator: Econometrician; stance: MAINTAIN
The OOS evidence is under-specified and used more strongly than it supports. (1) 'Out-of-sample R²' is not defined consistently: in Tables 4–7 and 9–11 it appears to be a level R² (0.41–0.80, e.g. 0.69 in Table 6 Panel B against an in-sample adjusted R² of about 0.02). In Table 12 it is relative to the historical mean. The OOS windows begin 64 meetings into the full sample even in subsample panels. (2) No Clark–West or Diebold–Mariano test is reported, and gains are small at 2Q (GDP 0.41→0.42; unemployment 0.64→0.64), though the 4Q GDP gain (0.34→0.39/0.41) is sizable and tracks the in-sample gain. (3) The handling of unrealized overlapping outcomes in recursive training samples is not described. (4) For returns, the baseline OOS R² is 1.8–4.8%. With Current Unemployment it is −2.1%, 2.8% and 4.7%. With Current Unemployment and D/P it is −3.5%, −0.7% and −0.2%. No Tonality+D/P or D/P-only OOS benchmark is reported, so the D/P result cannot be attributed to Tonality. (5) The Campbell–Thompson '6.1 percent' gain is not reproducible. It requires either R²=5.4% (the 12-month adjusted R²) with γ=1, or R²=4.1% with γ=0.75, and γ is not stated.
The 'it would have helped in real time' evidence is thin. The out-of-sample statistic is defined inconsistently, there are no significance tests, and the stock-return improvement is hard to interpret once other predictors are added. The headline 6.1% economic gain cannot be reproduced.
Severity: 5.6; confidence: 6.5
Late: False; later valid response opportunities: 2

### I000003 / version 1

Originator: Econometrician; stance: MAINTAIN
Inference does not appear to account adequately for overlapping horizons, a mixed monthly and eight-per-year sampling frequency, and highly persistent regressors. Standard errors use '(2k+1) lags' for k-quarter horizons but also an 'automatic' Newey-West bandwidth, and it is unclear how lags are set across the pre-1981 monthly and post-1981 eight-per-year regimes. For returns, NW lags of 1, 3 and 9 are used for 3-, 6- and 12-month horizons, whereas the pre-1981 monthly 12-month overlap implies up to 11 lags. The quantile regression bootstrap uses a fixed block length of 5. Trend Tonality is an EWMA and thus highly autocorrelated; return regressions on persistent predictors are subject to Stambaugh bias and HAC size distortion, and the 12-month coefficient is only marginal (about 5.75/2.95, p<0.10 in the baseline). No persistent-regressor-robust inference or residual autocorrelation diagnostics are provided.
Because the forecast periods overlap heavily and the tone trend moves slowly, the uncertainty in the estimates is probably understated, so some results that look significant may not be.
Severity: 5.8; confidence: 6.2
Late: False; later valid response opportunities: 4

### I000004 / version 1

Originator: Econometrician; stance: MAINTAIN
The interpretation that incremental predictive power comes from the 'narrative' is not separated from the alternative that Trend Tonality is a slow-moving proxy for the business-cycle state, to which point forecasts respond with a lag or persistent bias. Only the staff forecast, its revision, recent stock return and the uncertainty word count are controlled for. No lagged forecast errors, lagged outcomes, unemployment level, term spread, credit spread, or recession indicators are included, even though several relevant papers are in the reference list (Gilchrist-Zakrajsek, Rudebusch-Williams, Stock-Watson). Only Trend Tonality is significant while the high-frequency Tonality Shock is not, which is consistent with Trend Tonality tracking cyclical conditions. Without these benchmarks or alternative text measures, the claim that the narrative contains information beyond what simple cyclical indicators capture is unsupported.
The smoothed tone index may just be another way of measuring where the economy is in the cycle. The paper does not show that the words add anything beyond easy-to-get indicators such as the yield spread or last quarter's forecast error.
Severity: 6.5; confidence: 6.0
Late: False; later valid response opportunities: 4

### I000005 / version 3

Originator: Econometrician; stance: NARROW
The abstract's pooled claim that 'most of sentiment's forecasting power arises from signaling downside risks' is supported unevenly and is never quantified. For unemployment the adverse tail is Q90, and the Q50=Q90 tests are significant (Table 8b: 0.003/0.000/0.004/0.002; Table 10: 0.000/0.004). At 4Q the pattern is a location shift plus an adverse-tail effect (Trend slopes −0.82 at Q90, −0.25 at Q50, +0.05 at Q10). For GDP and equity returns the Q50=Q10 tests are mostly insignificant (Table 8a 0.127/0.049/0.211/0.191; Table 13 0.110/0.060/0.133). At 2Q the slopes change sign across quantiles, which is a two-sided widening that is not purely a scale effect (2Q unemployment Trend slopes −0.42/−0.27/−0.04/+0.06/+0.23), and the authors set aside the reverse-sign Q90 GDP result as an 'oddity'. The paper does not test location-scale against skewness or the modal-versus-mean story. There is no joint quantile-process test, no decomposition of the OLS effect into location and tail shares, and the bootstrap block length of 5 is short relative to the 7–11 meeting overlap of 4Q errors.
The 'tone mostly warns of bad outcomes' reading is well supported for unemployment, and plausible at four quarters. It is weak for GDP and stock returns, and the paper never measures how much of the effect really comes from the bad tail.
Severity: 3.8; confidence: 5.5
Late: True; later valid response opportunities: 0

### I000006 / version 2

Originator: Econometrician; stance: MAINTAIN
The conclusion that 'very little, if any' of Tonality's power reflects stickiness is well supported only for Trend Tonality in Greenbook errors. There, adding revision and controls changes the coefficient modestly (2Q GDP 0.47 to 0.39; 4Q 1.10 to 0.96; 2Q unemployment −0.16 to −0.14), and the staff revision coefficients are insignificant, though low-powered (2Q GDP 0.32, s.e. 0.25). Elsewhere the conclusion is overstated. For raw Tonality at 2Q, GDP falls from 0.26 to 0.15 and loses significance. For Blue Chip, revision coefficients are large and significant (unemployment about 0.74–0.84; fed funds 0.59–1.04) and cut the Trend coefficient by roughly 19–29% (unemployment) and 32–40% (fed funds). The authors' own reading of a revision coefficient near 1 is that revisions are half the optimal size. The 4-quarter staff revision is built from a 3-quarter outlook (footnote 10), so it is a noisy proxy. The unqualified conclusion should be narrowed to Greenbook errors and Trend Tonality.
Stickiness is probably not the main story for the Fed staff's own forecast errors and the smoothed tone index. For private-sector forecasts the data show a meaningful role for slow updating, so 'very little, if any' is too strong there.
Severity: 3.5; confidence: 5.8
Late: True; later valid response opportunities: 0

### I000007 / version 2

Originator: Econometrician; stance: NARROW
The inference that Tonality is 'private information about non-modal outcomes' not impounded in prices, and that the return predictability 'would not seem to reflect compensation for risk', is argued from the sign of the risk premium and not tested. No evidence is given that Tonality predicts subsequent earnings or cash-flow news. No result excludes the 1973–75 and 2008–09 episodes, even though the quantile results (Table 13) concentrate the effect in the lower return tail. The rise in the Trend Tonality coefficient when Current Unemployment is added (1.74→2.28 at 3 months) is the expected suppressor pattern for two negatively correlated regressors (−0.24) with positive coefficients. It does not distinguish risk from information. The Trend-versus-Shock split also does not discriminate between a slow-moving state variable, a noise-averaged signal and new information. Shock carries weight on the current document, and its return regressions are 'not shown'. Inference for 12-month returns (5.75, s.e. 2.95) rests on Newey–West with 9 lags and a persistent EWMA regressor. OOS R² is non-positive in the D/P specification, which the paper does not interpret.
The paper shows that tone correlates with later stock returns, but not why. The claim that markets missed information, and that this is not compensation for risk, is argued and not directly tested. A few crisis periods could also be doing most of the work.
Severity: 4.8; confidence: 5.8
Late: True; later valid response opportunities: 0

### I000008 / version 1

Originator: Econometrician; stance: MAINTAIN
Several supporting claims are not shown or are internally inconsistent in the text. Subsample results for GDP and unemployment (and the claim of stability across the 1991 break) are referenced to 'an earlier FEDS Working Paper'. The monetary-policy quantile results and the Minutes-Tonality predictive results are 'not shown'. Sample dates conflict: Blue Chip data are said to run from 1992 in the appendix but 1980–2009 in Table 9, 1978 in Table 10 and 1986 in Table 11; Table 6 uses 'December 1992' while the text uses October 1991; main-text samples start in 1970 or 1972 with the same observation count (358). Table 12's observation count (358) is the same for all horizons. The Blue Chip forecasts are nearly identical to the Greenbook on current unemployment (99% correlation), so the Blue Chip results are not independent evidence of value 'to the public'. Tonality was confidential for five years, so statements such as that Tonality 'would have also have value for consumers of private sector forecasts' are conditional on access.
Some of the claims in the introduction and conclusion rely on results that are not in the paper, and the sample periods are described inconsistently, which makes the results hard to check and the 'value to the public' claim too strong.
Severity: 4.0; confidence: 7.2
Late: False; later valid response opportunities: 4

### I000009 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Blue Chip alignment and provenance are internally inconsistent, so the claim that Blue Chip forecasters had all data available to the Greenbook is unsupported. Section V.A says Blue Chip forecasts published less than a month after the Greenbook are used. Appendix B instead matches a Greenbook dated on or before the 15th to the same-month Blue Chip release, with a forecast-period adjustment when the next month falls in the next quarter. Publication or survey dates are not documented, so same-month Blue Chip forecasts may pre-date the Greenbook's information set. Appendix B also says the Blue Chip series run from 1992, while Tables 9, 10 and 11 use samples starting in 1980, 1978 and 1986. Tonality's power to predict Blue Chip errors (and fed funds errors) may therefore reflect a timing or information advantage and not narrative content, and the exact sample cannot be verified.
The paper says private forecasters had all the same data, but the matching rule and data dates described in different places do not agree. The Blue Chip results may partly reflect that timing gap.
Severity: 5.2; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000010 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The Tonality measure rests on a hand-pruned dictionary and underspecified text processing, and robustness of the predictive results to it is not shown. The paper does not state whether tokens are matched exactly or stemmed; whether tf-idf vectors are length-normalized, even though document length rises about fourfold; or what the stoplist is. It is also inconsistent about the text unit: the main text says Part 1, while Appendix B says only the 'Recent Developments and Outlook' portion. The list includes sign-ambiguous words such as 'upward', 'moderation', 'support', 'positive' and 'negative' (the most prominent words per the word clouds), which carry opposite valence for inflation versus growth. The list was pruned by judgment with economists' help, which opens the possibility of outcome-informed choices. The Loughran–McDonald comparison shows only a 24% correlation in the net measure, but no predictive results are reported using that or any alternative list, and no word-level decomposition of the predictive power is given.
The key measure depends on a hand-chosen word list and unclear text-processing steps. The paper does not show that the findings hold with other reasonable choices.
Severity: 5.3; confidence: 6.4
Late: False; later valid response opportunities: 4

### I000011 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Statistical inference for overlapping, persistent series appears under-corrected. The regressions use meeting-frequency data (monthly before 1981, eight per year after) with 2- to 4-quarter-ahead outcomes, so adjacent observations share most of their outcome windows. Different Greenbooks in the same quarter share identical realized targets. Newey–West uses '2k+1' lags with unclear units, which may be too short for monthly pre-1981 data. The stock-return regressions use 1, 3 and 9 lags for 3-, 6- and 12-month returns, while the return windows span 2/4/8 meetings post-1981 and 3/6/12 meetings before, so 12-month overlap alone could exceed 9 lags pre-1981. The quantile regressions use a block bootstrap with block length 5. The key regressor, Trend Tonality (an EWMA), is highly persistent, so predictive regressions are exposed to Stambaugh-type small-sample bias and over-rejection. The 12-month return coefficient is significant only at the 10% level in the baseline. Many specifications across horizons, variables and decompositions are reported with no multiple-testing discipline.
Because forecasts and returns cover overlapping periods and the predictor moves slowly, the statistical significance is likely overstated. The corrections described may not be strong enough.
Severity: 6.0; confidence: 6.3
Late: False; later valid response opportunities: 4

### I000012 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The results may be driven by a few episodes and the effective sample is small. There are about six recessions in 1970–2009, the sample ends in December 2009 at the Great Recession, and 2008–09 combines extreme negative Tonality, large negative GDP and positive unemployment errors, a collapse of the fed funds rate to near zero (Table 11) and extreme equity returns. The downside-tail findings (Tables 8a, 8b, 13) are particularly sensitive. No leave-out-recession or leave-out-2008–09 results, influence diagnostics, or stable subsample results are shown. The full-sample coefficient stability across the estimated 1991 break is asserted by reference to an earlier draft and not shown.
A handful of recessions, especially 2008–09, could be producing most of the results. The paper does not show whether the findings hold without them.
Severity: 6.0; confidence: 5.4
Late: False; later valid response opportunities: 4

### I000013 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The attribution of predictive power to the narrative, as distinct from a proxy for the business-cycle state or for the Fed's information advantage, is not identified. Tonality is procyclical and persistent, and the text describes recent developments. Controls are limited to the one-lag staff revision, recent stock return and an uncertainty count. There are no controls for lagged realized growth or unemployment, lagged forecast errors, or other standard cycle predictors such as term or credit spreads. The sticky-forecast test only rules out one version of inefficiency. The Blue Chip error regressions do not control for the Greenbook point forecast (or the Greenbook–Blue Chip forecast gap), so Tonality could be capturing the Fed's point-forecast information, which footnote 15 acknowledges. The conclusion that Greenbook point forecasts should have been 'faded' rests on in-sample efficiency tests.
The tone score might simply be tracking where the economy is in the cycle, or the Fed's other information, and not the narrative itself. The paper does not control for these alternatives enough.
Severity: 5.8; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000014 / version 2

Originator: Data_Scientist; stance: MAINTAIN
The abstract and conclusion state in pooled form that 'most of sentiment's forecasting power arises from signaling downside risks'. The reported tests support this unevenly across variables. For unemployment the adverse tail is Q90, and Q50-versus-Q90 differences are significant (Table 8b: 0.003/0.000/0.004/0.002; Blue Chip Table 10: 0.000/0.004). For GDP the evidence is weak: Table 8a Q50=Q10 p = 0.127/0.049/0.211/0.191, Table 10 Blue Chip GDP Q50=Q10 p = 0.454/0.302, and Blue Chip GDP Trend slopes positive at every quantile as quoted in the ledger. For equity returns, Table 13 Q50=Q10 p = 0.110/0.060/0.133. 4Q fed funds errors show no asymmetry, and those quantile results are 'not shown'. The share of OLS or median predictive power attributable to the tails is never quantified, and a monotone slope pattern is also what a conditional-scale effect would produce. The claim should be made variable by variable, and 'most' should be computed or dropped.
The 'tone mainly warns of bad outcomes' claim is well supported for unemployment but only weakly for GDP, stock returns and the policy rate. The paper never measures how much of the predictive power comes from the bad tail, so 'most' is not established.
Severity: 4.0; confidence: 6.8
Late: True; later valid response opportunities: 0

### I000015 / version 3

Originator: Data_Scientist; stance: MAINTAIN
The real-time and out-of-sample claims are not adequately documented. (1) The OOS benchmark and window scheme in Tables 4–7, 9 and 11 are not defined; their notes give only the 64-meeting start. Table 12's note alone names the historical mean. Table 6 Panel B reports OOS R² of 0.69/0.80 against in-sample adjusted R² of 0.02/−0.005, so the OOS figures are not incremental fit over any stated benchmark, and there is no comparison with the staff forecast. (2) Incremental OOS gains are small at 2Q (GDP 0.41→0.42; unemployment 0.64→0.64) and no equal-accuracy test is reported. (3) The treatment of training windows whose multi-quarter outcomes were not yet realized is not described. (4) Residual look-ahead is modest: the idf corpus for the first 40 documents of each regime includes later documents, the dictionary was curated by judgment, and the full-sample break date drives the Table 6 splits. Full-sample standardization is an affine rescaling and is immaterial for OLS with an intercept. The footnote 9 decay is calibrated on Tonality alone. (5) For returns, OOS R² is 0.018/0.020/0.048 at baseline, −0.021/0.028/0.047 with Current Unemployment, and −0.035/−0.007/−0.002 with D/P. The Current Unemployment 6- and 12-month values equal the baseline, so only the D/P columns are non-positive. D/P is itself a weak OOS predictor, so no Tonality-specific conclusion follows, and no incremental OOS test of Tonality given controls is reported. (6) The Campbell–Thompson 6.1% gain is not verifiable. With S=0.26 and γ=1 it matches R²=5.4% (the 12-month adjusted R²). The 6-month adjusted R² of 4.1% gives about 4.6% and the 6-month OOS R² of 2.0% gives about 2.2%, and γ is not stated.
The 'it would have helped in real time' evidence is not laid out clearly enough to check. The benchmark is undefined, the added value is small and untested, and the 6.1% stock-return gain cannot be reproduced from the information given.
Severity: 4.2; confidence: 6.2
Late: True; later valid response opportunities: 0

### I000016 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The October 1991 'structural break' in the Tonality–forecast relationship is interpreted as an economic regime shift (the Great Moderation), but the document itself changed over the same period. Greenbook word count rises from about 3,000 to about 9,000 after 1990 (Figure 1), and the text sources change in 1974. Composition or length changes could alter the weighted counts and their relation to forecasts. This confound is not examined. The structural-change conclusion, including the sign flip on inflation, is also applied only to the Tonality-on-forecast regression. The predictive regressions in Tables 4, 5 and 7 are pooled across the break and subsample results are only cited from an earlier draft.
The change around 1991 may reflect the Greenbook growing longer and changing in format, not a change in the economy. The main predictive tables also mix the two periods.
Severity: 4.3; confidence: 4.8
Late: False; later valid response opportunities: 4

### I000017 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Table notes and sample descriptions contain inconsistencies that impede replication and verification, and several statements rely on results that are not shown. Examples: Tables 3–5 and 7 say the sample is January 1972–December 2009, while the text says the sample begins in 1970 and Table 6 Panel A uses 1970; Table 6's Panel B is labeled 1991–2009 but its note says 'after December 1992'; the notes to Tables 8a, 8b, 10 and 13 refer to columns '2, 4 and 6' containing Shock components that are not in the tables, and Table 13's note says 'Excess 6-Month S&P Returns' while reporting three horizons; Table 9's notes describe columns that do not match the 8-column layout. Results for fed funds quantile regressions, Minutes Tonality's predictive power, and subsample regressions are described as 'not shown'.
Several table notes and date ranges do not match the text, and some results are mentioned but not displayed. This makes it hard to verify what was done.
Severity: 3.0; confidence: 7.2
Late: False; later valid response opportunities: 4

### I000018 / version 2

Originator: Theorist; stance: MAINTAIN
The stock-return predictability inference and its 'information, not risk' interpretation are not adequately supported. (a) The regressor (Trend Tonality, an EWMA) is highly persistent and returns are overlapping 3-, 6- and 12-month windows, so Newey–West t-statistics with 1, 3 and 9 lags are exposed to Stambaugh bias and over-rejection. The 12-month coefficient is 5.75 with s.e. 2.95. (b) Tonality-only OOS R² is small and positive (0.018/0.020/0.048) but untested. With Current Unemployment the OOS values are −0.021/0.028/0.047, and with D/P they are −0.035/−0.007/−0.002. The latter is likely driven by D/P's known OOS weakness, but no incremental OOS test of Tonality given controls is reported, so the OOS evidence does not corroborate the claim that Tonality 'remains robust'. (c) The rise in the Tonality coefficient when Current Unemployment is added (1.74 to 2.28, etc.) is read as support for private information. It is the expected suppressor pattern for two negatively correlated regressors (−0.24) with positive coefficients, and is silent on risk versus information. (d) The Campbell–Thompson gain of 6.1% for 6-month returns is not reproducible. With S = 0.26 and γ = 1 it matches R² ≈ 5.4% (the 12-month adjusted R²), not the 6-month 4.1% (≈ 4.6%) or the 6-month OOS 2.0% (≈ 2.2%), and γ is not legibly reported. (e) Predictability concentrated in lower return quantiles may be driven by a few recession episodes.
The claim that tone predicts stock returns, and that this reflects information rather than risk, rests on statistics that can overstate predictability and on out-of-sample evidence that is small and untested. The headline economic-gain figure does not match the reported inputs.
Severity: 5.5; confidence: 6.3
Late: False; later valid response opportunities: 2

### I000019 / version 2

Originator: Theorist; stance: MAINTAIN
The quantile-regression evidence does not isolate the 'modal-forecast / downside-risk' mechanism, although it is more supportive for unemployment than for GDP or returns. For unemployment, Q50-vs-Q90 tests are significant (Table 8b: 0.003/0.000/0.004/0.002; Table 10 Q50-vs-Q10: 0.020/0.048). For GDP the evidence is mixed. 2Q Q90 slopes reverse sign (−0.23/−0.43), consistent with a location-plus-dispersion effect. Q50-vs-Q10 differences are mostly insignificant (0.127/0.049/0.211/0.191). At 4Q the Q50-vs-Q90 test is 0.273 for raw Tonality and 0.04 for Trend. The Blue Chip GDP slopes (Table 10) are positive at every quantile. The mean-versus-mode distinction is not tested directly, and shifts in conditional scale or skewness, or simply a recession-state proxy, produce similar patterns. The block bootstrap (length 5) may understate dependence for 4Q errors that overlap across about 8–12 meetings. The tail results may rest on a handful of recessions. The abstract's 'most of sentiment's forecasting power arises from signaling downside risks' is not quantified.
The quantile pattern is suggestive of downside risk, particularly for unemployment, but it does not show that the point forecast is a 'modal' forecast or that tone mainly flags bad outcomes. Many cross-quantile differences for GDP and stock returns are not statistically distinguishable.
Severity: 5.0; confidence: 6.2
Late: False; later valid response opportunities: 2

### I000020 / version 2

Originator: Theorist; stance: MAINTAIN
The conclusion that 'very little, if any' of Tonality's power reflects forecast stickiness is overstated, though less so for Greenbook errors than I first said. For Greenbook errors, the Trend Tonality coefficient is reduced only modestly in Table 7 (2Q GDP 0.47 to 0.39; 4Q 1.10 to 0.96; unemployment −0.16 to −0.14), but the raw-Tonality 2Q effects fall materially (GDP 0.26 to 0.15 and insignificant; unemployment −0.06 to −0.03). The staff revision has low power (0.32 with s.e. 0.25 for 2Q GDP). Recent Stock Return is significant at 1% in Table 7, so the staff forecast leaves public information unexploited. Staff unemployment forecast slopes above 1 (1.02–1.19) suggest conservatism, whereas GDP slopes are below 1, so the pattern is not uniform. For Blue Chip, revisions are large and significant (unemployment 0.74–0.84; fed funds 0.59–1.04) and cut the Trend coefficient by roughly a quarter to a third (e.g., fed funds 0.59 to 0.40).
Stickiness is not the main reason, especially for the smoothed tone in Greenbook errors, but the data, particularly the Blue Chip results, do not support a statement that it plays almost no role.
Severity: 3.8; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000021 / version 1

Originator: Theorist; stance: MAINTAIN
Tonality's incremental information is attributed to the 'narrative' or to private Fed information without controlling for standard public predictors of recessions and forecast errors (term spread, credit spreads, other leading indicators). Only the recent stock return is controlled in the macro regressions. Tonality is built from public data commentary, correlates with forecasts only partially (R² of 15–59%), and is dominated by its persistent trend, so it may just proxy for the public business-cycle state that forecasters under-weight. The paper's reference list includes Gilchrist–Zakrajšek, Rudebusch–Williams and Gürkaynak–Sack–Swanson, which are not used in the text, suggesting such controls were considered or are relevant. The authors do not examine what the text contains beyond the point forecast. The dictionary also contains outcome-descriptive words such as 'recession', 'sluggish' and 'stagnant', so the index may be reading content rather than tone.
Tone may simply be picking up well-known public warning signs of a downturn. Without those controls, the claim that the narrative contains distinct or private information is not established.
Severity: 5.5; confidence: 5.5
Late: False; later valid response opportunities: 4

### I000022 / version 2

Originator: Theorist; stance: MAINTAIN
The validity and stability of the Tonality measure are not established. (a) The dictionary was hand-culled from the Harvard list using knowledge of the forecasting context, and no predictive results with alternative lists are shown. The Loughran–McDonald net score correlates only 24% with this one, even though the positive and negative components correlate 78% and 81%. (b) The paper does not say whether term frequencies are length-normalized. Document length rises from about 2,000 to 9,000 words, mostly after 1990, with a 1974 restructuring. The estimated October 1991 break coincides with the length expansion, yet the sign flip in the inflation-forecast relationship (−0.165 to +0.496) is attributed to the Great Moderation without ruling out a measurement or style artifact. (c) The break date is estimated in-sample, but it is used only for the Table 3 and Table 6 splits, and the subsample predictive results are relegated to an earlier working paper. The full-sample standardization and the decay-parameter wording are not part of this concern.
It is unclear whether the tone index measures the same thing over time or partly reflects changes in document length and style. The reported 'Great Moderation' break may be an artifact.
Severity: 4.5; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000023 / version 1

Originator: Theorist; stance: MAINTAIN
Inference and out-of-sample evaluation in the macro regressions are under-documented and may be overstated. Regressions use meeting-frequency observations with 4-quarter overlaps and a persistent regressor, with Newey–West lags described both as '2k+1' and as 'automatic'. The out-of-sample R² benchmark and procedure (expanding or rolling, model versus what) are not defined. The values are hard to interpret: the Table 6 Panel B out-of-sample R² is 0.69–0.80 against an in-sample adjusted R² of about 0.02, and the 2-quarter GDP out-of-sample R² barely moves (0.41 to 0.42). The claim that the real-time improvement is 'on par' with in-sample is asserted for the 4-quarter case only. No comparison of out-of-sample errors (e.g., Clark–West tests) is provided.
The standard errors and the out-of-sample figures may be less reliable than they look, and the out-of-sample method is not explained well enough to judge how much real-time value the tone index adds.
Severity: 5.0; confidence: 5.7
Late: False; later valid response opportunities: 4

### I000024 / version 1

Originator: Theorist; stance: MAINTAIN
Several data and reporting inconsistencies obscure the evidence. The text says Blue Chip forecasts cover 1980–2009, Table 10 says 1978*–2009, Table 11 says 1986–2009, and Appendix B says Blue Chip Economic Indicators and Financial Forecasts run from 1992 to 2009. Appendix B says returns run '2, 4 and 6 meetings ahead' for 3, 6 and 12 months, while Section V.C uses the 8th meeting for 12 months. Table 6's notes mix 1991 and 1992 and 1970/1972 start dates. Table 13's notes describe 6-month returns while reporting three horizons, and the notes to Tables 8–10 mention shock components that do not appear. Several results are 'not shown': subsample results, Minutes predictability, quantile results for funds rates, and Tonality Shock in the return regressions.
The description of which sample and horizons were used differs across the text, tables and appendix, and several supporting results are not shown.
Severity: 3.5; confidence: 7.3
Late: False; later valid response opportunities: 4

### I000025 / version 1

Originator: Theorist; stance: MAINTAIN
Headline claims are broader than the evidence. The title and abstract speak of the 'power of narratives', but the object is a net-tone bag-of-words index with no analysis of narrative content. The abstract says tone predicts errors in FRB and private forecasts for GDP and unemployment 'up to four quarters out', but the Blue Chip GDP 2-quarter coefficient is insignificant (0.39, s.e. 0.24), the 2-quarter GDP and unemployment Tonality effects weaken under the Table 7 controls, and the inflation relationship is unstable. The conclusion that Tonality 'conveys policy-relevant information' rests on sign consistency of funds-rate errors with a Taylor-rule intuition without testing whether this passes through the predicted GDP and unemployment errors. The Minutes result is 'not shown'.
The paper shows that a tone index adds some predictive information, mainly at four quarters and in its slow-moving component, which is narrower than a general claim about the power of narratives.
Severity: 4.0; confidence: 6.5
Late: False; later valid response opportunities: 4

### I000026 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The text-acquisition and extraction pipeline is not documented, so measurement error in the Tonality counts cannot be assessed. The paper does not say how Greenbooks from 1970–2009 were digitized (scanned archives, OCR, born-digital), how errors were handled, how the 'Recent Developments and Outlook' section (pre-August 1974) or Part 1 was delimited, whether tables, boxes, footnotes or captions were included, or whether any documents were missing or partial. Appendix B states the text unit inconsistently (Part 1 versus a subsection of Part 1). Extraction quality plausibly differs by era (older typed or scanned documents versus later digital files), which would change dictionary hit rates and noise across the sample. The paper itself notes that positive-word proportions are considerably more variable before August 1974 (Figure 2), and that word counts range from about 2,000 to 9,000 (Figure 1). Without any validation, such as hand-checked counts, section-boundary audits or a comparison of word counts across extraction methods, era-specific measurement artifacts cannot be separated from true changes in tone.
The paper doesn't explain how old Fed documents were turned into machine-readable text or how the relevant section was cut out. Differences in scan quality or section choices over time could make the tone score noisier in some periods than in others.
Severity: 4.2; confidence: 4.2
Late: False; later valid response opportunities: 2

### I000027 / version 2

Originator: Data_Scientist; stance: MAINTAIN
Tonality is spliced across measurement regimes and then pooled with a single slope, which is not shown to be innocuous. Pre-August 1974 documents use a different text section and a separate idf corpus, so idf-weighted Tonality levels and variances may not be comparable to later documents. The idf corpus for the first 40 documents of each regime includes later documents. One series-wide standardization does not remove regime-specific scale differences. Trend Tonality is fitted separately before and after 1981 and the pieces are appended, so the trend is re-initialized at the splice. The different decays (0.825 monthly, 0.75 at eight meetings a year) correspond to roughly the same ~3.6-month calendar half-life, so they are not themselves a comparability problem. Predictive regressions in Tables 4–7 and 9–13 pool all periods with constant slopes. No post-1974 or post-1981 results, regime dummies or regime-specific scaling are shown. About 15% of observations (about 55 monthly documents before August 1974) come from the least comparable regime, and the 1973–75 recession falls in or next to it.
The tone score is stitched together from documents with different formats and word-weighting bases and then treated as one consistent series. If the pieces are not comparable, early recession-era observations could be affecting the results. The paper does not show results with the pieces separated.
Severity: 4.3; confidence: 5.0
Late: True; later valid response opportunities: 0

### I000028 / version 1

Originator: Data_Scientist; stance: MAINTAIN
Samples differ across horizons and tables in ways that are not explained, which confounds comparisons across horizons that the paper uses as evidence. The 2-quarter GDP, unemployment and return regressions have N=358, but the 4-quarter regressions have N=318 (40 fewer). Panel A of Table 6 shows 213 vs 173 for the same pre-1991 period, while Panel B (post-1991) has equal N=145 for both horizons. Table 7 loses three further observations (355/315). The text only says the sample begins in 1970 'shortly after the staff's quantitative quarterly forecast began to look forward more than two quarters'. Unexplained, this implies that the 4-quarter regressions omit roughly the earliest 40 meetings, and that the 2- vs 4-quarter R² and out-of-sample R² comparisons, and the claim that predictability is stronger at four quarters, are made on different samples. The out-of-sample start ('64 meetings into the sample') then also differs by horizon. Table 12 reports N=358 for the 12-month return horizon, the same as for the 3-month horizon. That implies the return and macro-outcome windows for the last 2009 Greenbooks extend past the stated December 2009 sample end, but the end date of the realized data is not stated.
The two-quarter and four-quarter results seem to use different sets of meetings, and the paper doesn't say why or where the outcome data end. So the comparison that tone matters more at four quarters may partly reflect different samples.
Severity: 3.8; confidence: 4.4
Late: False; later valid response opportunities: 2

### I000029 / version 1

Originator: Data_Scientist; stance: MAINTAIN
The trend/shock decomposition is a one-parameter linear filter, and the finding that 'Trend Tonality contains all the information' while the shock has none cannot distinguish a slow-moving economic signal from classical measurement error. The authors themselves say high-frequency Tonality movements 'might reflect noise in our proxy'. If Tonality equals latent sentiment plus document-level noise, an EWMA averages out the noise and will dominate the raw series in a horse race, with larger coefficients on Trend Tonality than on Tonality (as in Tables 4–5), regardless of any economic difference between trend and shock components. Trend_t also includes the current observation (weight 0.25), so the 'shock' is mechanically 0.75×(Tonality_t − Trend_{t−1}). It is not a surprise relative to an information set that excludes the current document. No test is offered (for example, varying the decay, using instruments such as lagged Tonality, or adding sampling-error diagnostics) that separates an attenuation explanation from a 'persistent component carries the narrative information' explanation. This matters because the paper uses the trend/shock split to motivate its interpretation of what the narrative conveys.
The finding that only the smoothed tone predicts could just mean smoothing removes noise from an imperfect measure. It need not mean slow-moving sentiment is special.
Severity: 3.8; confidence: 5.5
Late: False; later valid response opportunities: 2

### I000030 / version 2

Originator: Theorist; stance: NARROW
The quantile and Blue Chip error regressions (Tables 8a, 8b, 9, 10, 11, 13) regress forecast errors on Tonality without the forecast level. This imposes a unit coefficient on the forecast. The restriction is rejected for 4Q GDP (staff-forecast coefficient 0.69–0.80, P(Forecast=1)=0.01–0.07), where Trend Tonality is positively correlated with the forecast (0.29 at 2Q). The error-regression Tonality slope then equals β+(γ−1)·Cov(F,T)/Var(T), which mixes Tonality's information with a forecast-level effect. The direction fits the 4Q GDP Trend gap between OLS (1.10) and Q50 (0.90), although the median-versus-mean difference also contributes and the magnitude is unverified. For unemployment the restriction is not rejected (P(Forecast=1)=0.22–0.90) and the implied bias goes the other way, so the numerical gap there does not support the concern. The issue is therefore a specification and robustness gap for the GDP quantile results and the Blue Chip regressions. Forecast-level-dependent heteroskedasticity could also shape the cross-quantile slopes. The remedy is to rerun the quantile regressions with the forecast level included. For Blue Chip errors, include the Blue Chip forecast level and the Greenbook–Blue Chip gap.
For GDP and the private-forecaster tests, the paper asks whether tone predicts forecast errors but leaves out the forecast itself, even though its own tests show the GDP forecast is not exactly right on average. Part of what looks like a tone effect or a difference across quantiles could be a forecast-level effect. For unemployment this concern is much weaker.
Severity: 3.6; confidence: 4.5
Late: True; later valid response opportunities: 0

### I000031 / version 1

Originator: Theorist; stance: MAINTAIN
The Trend/Shock decomposition is presented as showing that the slow-moving component carries all the information (Table 4: Tonality 0.61, Trend 1.10, Shock 0.08), but the pattern does not discriminate between several explanations. (i) Classical measurement error: the paper itself says Trend is a 'less noisy measure' of sentiment, so averaging noisy per-document readings raises signal-to-noise and attenuates the raw and Shock coefficients. (ii) Trend as a proxy for the persistent cyclical state, to which point forecasts adjust slowly. (iii) Shock reflects news already incorporated into the point forecast (Table 1 shows revisions correlate more with raw Tonality), so efficiency implies no residual power. Under (i) and (iii) the finding says nothing about narrative content or private information, and (ii) is the cyclical-proxy concern. Because Trend places 75% of its weight on past documents, the test also mixes the current narrative with tone from earlier Greenbooks. No test separates these, such as using lagged raw readings, varying the decay, or controlling for the cyclical state. The inference 'only the persistent tone matters' is therefore an organizing description, not an identified mechanism.
The finding that only the smoothed tone predicts is read as informative, but smoothing also simply reduces noise in a rough word count. So the result does not tell us whether the narrative, the business-cycle state, or measurement quality is doing the work.
Severity: 3.5; confidence: 5.3
Late: False; later valid response opportunities: 2

## Availability and diagnostics


## Usage

Calls: 14; attempts: 16

Total tokens: 2050601

Estimated cost: unavailable

Full evidence, earlier versions, arguments and raw attempts are in result.json and the referenced artifacts.
